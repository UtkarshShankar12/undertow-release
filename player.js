const get = selector => document.querySelector(selector);
const audio = get('audio');
const seek = get('input');
const play = get('#play');
const sound = get('#sound');
const bars = peaks.map(value => {
  const bar = document.createElement('b');
  bar.style.height = value + '%';
  return get('#bars').appendChild(bar);
});
get('#strip').innerHTML = '<div><em>✳</em> OUT NOW <em>✳</em><span>UNDERTOW</span><em>✳</em> MIRA VALE <em>✳</em><span>DRIFT RECORDS</span></div>'.repeat(4);

let timer;
function notify(message) {
  clearTimeout(timer);
  const toast = get('[role=status]');
  toast.textContent = message;
  timer = setTimeout(() => toast.textContent = '', 3500);
}
function clock(t) {
  return Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2,'0');
}
function refresh() {
  const length = audio.duration || 85;
  seek.max = length;
  seek.value = audio.currentTime;
  seek.setAttribute('aria-valuetext', clock(audio.currentTime) + ' of ' + clock(length));
  get('output').textContent = clock(audio.currentTime);
  get('#duration').textContent = clock(length);
  bars.forEach((bar,i) => bar.classList.toggle('past', i / bars.length < audio.currentTime / length));
}
refresh();
audio.onloadedmetadata = audio.ontimeupdate = refresh;
seek.oninput = () => { audio.currentTime = Number(seek.value); refresh(); };
audio.onplay = audio.onpause = () => {
  document.body.classList.toggle('playing', !audio.paused);
  play.setAttribute('aria-label', audio.paused ? 'Play Undertow' : 'Pause Undertow');
};
play.onclick = () => {
  if (audio.paused) audio.play().catch(() => notify('Playback failed. Try the MP3 download.'));
  else audio.pause();
};
sound.onclick = () => {
  audio.muted = !audio.muted;
  sound.classList.toggle('muted', audio.muted);
  sound.setAttribute('aria-label', audio.muted ? 'Unmute' : 'Mute');
};
get('#share').onclick = async () => {
  const url = location.protocol === 'file:' ? 'https://raw.githack.com/UtkarshShankar12/undertow-release/main/index.html' : location.href.split('#')[0];
  try {
    if (navigator.share) await navigator.share({title:document.title,url});
    else { await navigator.clipboard.writeText(url); notify('Release link copied'); }
  } catch (err) {
    if (err.name !== 'AbortError') prompt('Copy release link',url);
  }
};

