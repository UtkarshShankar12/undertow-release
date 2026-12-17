# Undertow
[Preview the single via GitHack](https://raw.githack.com/UtkarshShankar12/undertow-release/main/index.html)

A one-page music release for a fictional artist, Mira Vale, on Drift Records. Includes an original instrumental, artwork, credits, sharing and direct MP3 and PNG downloads.

## Run locally
Open index.html directly or run `python -m http.server 8000` in this folder and visit http://localhost:8000. No build, API keys or streaming account required.

## Implementation
HTML audio drives a keyboard-accessible waveform and CSS vinyl animation. The animation respects reduced motion. The Share button uses native sharing or falls back to copying the URL. All media is local.

Codex helped create the site and synthesize the track in Python. OpenAI ImageGen created the artwork. The artist and studio are fictional. Baclinc and Schbang inspired the layout and moving typography.

To regenerate the music and waveform, install NumPy, SciPy and SoundFile 0.13+ with MP3 encoding support and run `python compose.py`. This replaces undertow.mp3 and wave.js. Playback needs none of these tools.

## Next
Move release metadata into one editable file and add a studio preview so artists can check their artwork and credits before publishing.

