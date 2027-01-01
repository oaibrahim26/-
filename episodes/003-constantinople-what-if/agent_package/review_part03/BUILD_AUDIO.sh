#!/bin/sh
set -eu
# V4 absolute 110.9–177.8; documentary music repeated because source is 63.33s.
ffmpeg -y -v error -ss 110.9 -t 66.9 -i voice/AGENT_VO_V4.mp3 -stream_loop -1 -t 66.9 -i ../batch_v44/music.wav -filter_complex '[0:a]aresample=48000,asplit=2[voice][side];[1:a]aresample=48000,volume=0.75[music];[music][side]sidechaincompress=threshold=0.035:ratio=3:attack=30:release=350[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[a]' -map '[a]' -c:a pcm_s24le mix_part03.wav
ffmpeg -y -v error -i mix_part03.wav -af 'aresample=192000,volume=1.1dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000' -c:a pcm_s24le mix_part03_master.wav
python3 build.py --audio mix_part03_master.wav scenes_part03.json
