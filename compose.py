"""Render the Undertow instrumental and its seek bar. Run from the project root."""
import numpy as np
import soundfile as sf
from scipy.signal import butter,sosfilt
import json

rate=44100
beat=60/96
rng=np.random.default_rng(42)
mix=np.zeros((rate*85,2))
def add(start,wave,pan=0):
    i=round(start*rate)
    n=min(len(wave),len(mix)-i)
    if n>0:
        mix[i:i+n]+=wave[:n,None]*np.sqrt([1-pan,1+pan])

def tone(pos,note,length,amp,kind,pan=0):
    t=np.arange(int(rate*length))/rate
    x=2*np.pi*440*2**((note-69)/12)*t
    if kind=='pad':
        y=(np.sin(x)+.5*np.sin(x*1.003)+.25*np.sin(2*x))*np.minimum(1,t*3)*np.minimum(1,(length-t)*1.4)
    elif kind=='bass':
        y=(np.sin(x)+.24*np.sin(x*2))*np.minimum(1,t*70)*np.minimum(1,(length-t)*6)
    else:
        y=np.sin(x+.75*np.sin(2*x)*np.exp(-6*t))*np.exp(-2.2*t)*np.minimum(1,t*160)
        for k in range(1,5):
            add((pos+.75*k)*beat,amp*y*.44**k,(-1)**k*.7)
    add(pos*beat,y*amp*np.minimum(1,(length-t)*60),pan)

chords=[[38,53,57,60,64],[34,53,57,60,62],[41,52,57,60,67],[36,52,55,62,64]]
for bar in range(32):
    b=4*bar
    root,*notes=chords[bar%4]
    for j,n in enumerate(notes):
        tone(b+j*.04,n,3.1,.057,'pad',(-1)**j*.55)
    for j,k in enumerate([0,2,1,3,2,1,3,1]):
        if bar<28 and (bar>=4 or j%2==0):
            tone(b+j*.5+.035*(j%2),notes[k]+12,2,.045+rng.random()*.035,'pluck',.36*(-1)**j)
    if 4<=bar<30:
        for p,d in [(0,1.35),(1.5,.42),(2,.9),(3.25,.65)]:
            tone(b+p,root+(12 if p==1.5 else 0),d*beat,.19,'bass')
    if 8<=bar<28 and bar!=19:
        t=np.arange(round(rate*.45))/rate
        for p in [0,1.5,2.75 if bar%2 else 2.5]:
            add((b+p)*beat,.56*np.sin(2*np.pi*(49*t+3.8*(1-np.exp(-40*t))))*np.exp(-10*t))
        for p in [1,3]:
            add((b+p+.015)*beat,(.12*rng.normal(size=len(t))+.15*np.sin(1190*t))*np.exp(-19*t))
        for j in range(8):
            noise=np.diff(rng.normal(size=len(t)+1))
            add((b+j*.5+.04*(j%2))*beat,noise*np.exp(-t*48)*(.017+.017*(j%2)),.3)
    if bar>=12:
        for p,n in [[(0,81),(1.5,79),(2,77)],[(.5,76),(2,74)],[(0,72),(1,77),(2.5,81)],[(0,79),(2,76),(3,72)]][bar%4]:
            tone(b+p,n+(12 if 20<=bar<24 else 0),3,.145,'pluck')
t=np.arange(len(mix))/rate
surf=sosfilt(butter(2,[450,3800],fs=rate,btype='band',output='sos'),rng.normal(size=mix.shape),axis=0)
mix+=surf*(.015+.013*np.sin(t*1.25))[:,None]
mix=np.tanh(mix*1.55)*np.minimum(1,t[:,None]*2)*np.clip((85-t[:,None])/6,0,1)
sf.write('undertow.mp3',mix,rate)
peaks=np.array([np.sqrt(np.mean(x*x)) for x in np.array_split(mix,110)])
open('wave.js','w').write('const peaks = '+json.dumps(np.round(100*peaks/peaks.max()).astype(int).tolist())+';\n')
