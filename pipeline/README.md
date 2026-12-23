Reel #5 pipeline (example to copy and edit)
1. Put Hind-Bold.ttf and Hind-SemiBold.ttf (github.com/google/fonts, ofl/hind) next to scene.html.
2. Edit text/timings in scene.html (use ElevenLabs word timings) and event times/duration in render.py and sfx.py.
3. python3 render.py preview  -> check p*.png ; python3 render.py full ; python3 sfx.py
4. ffmpeg -i silent.mp4 -i voice.mp3 -i sfx.wav -filter_complex "[1:a]loudnorm=I=-16:TP=-1.5[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.85,volume=-1.5dB[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -t DURATION -movflags +faststart out.mp4
