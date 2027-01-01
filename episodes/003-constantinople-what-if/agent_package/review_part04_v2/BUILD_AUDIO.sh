#!/bin/sh
set -eu
# V4 177.8–235.84; approved end. Preserve audio until the boundary.
ffmpeg -y -v error -ss 177.8 -t 58.04 -i voice/AGENT_VO_V4.mp3 -t 58.04 -i ../batch_v44/music.wav -filter_complex '[0:a]aresample=48000,asplit=2[voice][side];[1:a]aresample=48000,afade=t=in:st=0:d=0.5,afade=t=out:st=56.54:d=1.5,volume=0.75[music];[music][side]sidechaincompress=threshold=0.035:ratio=3:attack=30:release=350[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[aout]' -map '[aout]' -c:a pcm_s24le mix_part04_v2.wav
ffmpeg -y -v error -i mix_part04_v2.wav -af 'aresample=192000,volume=1.1dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000' -c:a pcm_s24le mix_part04_v2_master.wav
python3 build.py --audio mix_part04_v2_master.wav scenes_part04_trimmed.json
