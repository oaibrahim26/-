#!/usr/bin/env python3
"""Review assembly: decode draft picture; discard draft audio; mix locked V4 once with stems."""
from pathlib import Path
import subprocess,csv
from PIL import Image,ImageDraw,ImageFont
from bidi.algorithm import get_display
import arabic_reshaper,imageio_ffmpeg
root=Path(__file__).resolve().parent.parent; out=Path(__file__).resolve().parent
ff=imageio_ffmpeg.get_ffmpeg_exe()
files=[('batch_v43','EP003_OPENING_BATCH_V43_DRAFT.mp4',1149),('batch_v44','EP003_S1_BATCH_V44_DRAFT.mp4',1518),('batch_v45','EP003_S2_BATCH_V45_DRAFT.mp4',1777),('batch_v46','EP003_S3_BATCH_V46_DRAFT.mp4',1280),('batch_v47','EP003_S4_BATCH_V47_DRAFT.mp4',1434),('batch_v48','EP003_S5_BATCH_V48_DRAFT.mp4',1372),('batch_v49','EP003_S6_BATCH_V49_DRAFT.mp4',1572),('batch_v50','EP003_S7_BATCH_V50_DRAFT.mp4',1400)]
assert sum(x[2] for x in files)==11502
# Paper card with honest source pointer and disclosure. All details go into accompanying source description.
im=Image.new('RGB',(1920,1080),'#DEE4E4');d=ImageDraw.Draw(im);d.rectangle((74,70,90,1010),fill='#442127');d.line((130,140,1790,140),fill='#9c8c86',width=3)
def ar(y,s,size):
 t=get_display(arabic_reshaper.reshape(s));d.text((960,y),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size),fill='#442127',anchor='mm')
ar(270,'رِواق • القسطنطينية: ماذا لو؟',65);ar(430,'إنتاج: عمر • بمساعدة الوكلاء',48);ar(560,'استُخدم الذكاء الاصطناعي في الصوت والصور والإنتاج',38);ar(680,'المصادر والتراخيص التفصيلية في الوصف المرفق',40)
d.text((960,795),'Britannica  •  Wikimedia Commons  •  Muse',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',31),fill='#442127',anchor='mm');im.save(out/'CREDITS_V51.png')
# Compose audio from original VO and raw music/paper stems, no batch AAC.
args=[ff,'-y','-hide_banner','-loglevel','error','-i',str(root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3')]
for folder,_,_ in files:
 for name in ['music.wav','paper.wav']:args+=['-i',str(root/folder/name)]
filters=[]
for i,(_,_,frames) in enumerate(files):
 dur=frames/24
 filters.append(f'[{1+2*i}:a][{2+2*i}:a]amix=inputs=2:normalize=0:duration=shortest,atrim=duration={dur:.9f},asetpts=PTS-STARTPTS[b{i}]')
filters.append(''.join(f'[b{i}]' for i in range(8))+'concat=n=8:v=0:a=1[bed]')
filters.append('[0:a]asetpts=PTS-STARTPTS,apad=whole_dur=481.25[vo]')
filters.append('[bed]apad=whole_dur=481.25[bedpad]')
filters.append('[vo][bedpad]amix=inputs=2:normalize=0:duration=longest,atrim=duration=481.25,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[a]')
args+=['-filter_complex',';'.join(filters),'-map','[a]','-c:a','pcm_s16le',str(out/'MASTER_AUDIO_V51.wav')]
subprocess.run(args,check=True)
# Decode and re-encode picture only; frame-precise boundaries. A two-second card follows 479.25s.
args=[ff,'-y','-hide_banner','-loglevel','error','-filter_complex_threads','1']
for folder,name,_ in files:args+=['-threads','1','-i',str(root/folder/name)]
args+=['-loop','1','-framerate','24','-t','2','-i',str(out/'CREDITS_V51.png'),'-i',str(out/'MASTER_AUDIO_V51.wav')]
filters=[]
for i,(_,_,frames) in enumerate(files): filters.append(f'[{i}:v]trim=end_frame={frames},setpts=PTS-STARTPTS,setsar=1[v{i}]')
filters.append('[8:v]trim=end_frame=48,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v8]')
filters.append(''.join(f'[v{i}]' for i in range(9))+'concat=n=9:v=1:a=0[v]')
args+=['-filter_complex',';'.join(filters),'-map','[v]','-map','9:a','-frames:v','11550','-c:v','libx264','-threads','4','-preset','veryfast','-crf','26','-pix_fmt','yuv420p','-af','volume=0.7dB,alimiter=limit=0.82:level=0:latency=1','-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'EP003_FULL_REVIEW_V51.mp4')]
subprocess.run(args,check=True)
