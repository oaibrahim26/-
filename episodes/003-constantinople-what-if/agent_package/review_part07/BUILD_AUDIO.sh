#!/bin/sh
set -eu
# V4 366.62–417.70 s; 51.08 s. Single music bed, ducked and faded.
ffmpeg -y -v error -ss 366.62 -t 51.08 -i voice/AGENT_VO_V4.mp3 -t 51.08 -i ../batch_v44/music.wav -filter_complex '[0:a]aresample=48000,asplit=2[voice][side];[1:a]aresample=48000,afade=t=in:st=0:d=0.5,afade=t=out:st=49.58:d=1.5,volume=0.75[music];[music][side]sidechaincompress=threshold=0.035:ratio=3:attack=30:release=350[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[aout]' -map '[aout]' -c:a pcm_s24le mix_part07.wav
ffmpeg -y -v error -i mix_part07.wav -af 'aresample=192000,volume=1.16dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000' -c:a pcm_s24le mix_part07_master.wav
python3 build.py --audio mix_part07_master.wav scenes_part07.json
