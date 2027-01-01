#!/bin/sh
set -eu
# V4 302.22–366.62, 64.4 s. 2s music overlap avoids a hard loop.
ffmpeg -y -v error -ss 302.22 -t 64.4 -i voice/AGENT_VO_V4.mp3 -i ../batch_v44/music.wav -filter_complex '[0:a]aresample=48000,asplit=2[voice][side];[1:a]aresample=48000,asplit=2[m1][m2];[m1]atrim=start=0:end=63.333333,asetpts=PTS-STARTPTS[a];[m2]atrim=start=0:end=8,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=2:c1=tri:c2=tri,atrim=duration=64.4,afade=t=in:st=0:d=0.5,afade=t=out:st=62.9:d=1.5,volume=0.75[music];[music][side]sidechaincompress=threshold=0.035:ratio=3:attack=30:release=350[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[aout]' -map '[aout]' -c:a pcm_s24le mix_part06.wav
ffmpeg -y -v error -i mix_part06.wav -af 'aresample=192000,volume=0.78dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000' -c:a pcm_s24le mix_part06_master.wav
python3 build.py --audio mix_part06_master.wav scenes_part06.json
