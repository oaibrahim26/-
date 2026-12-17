#!/usr/bin/env python3
"""Review-only 12 fps collage on 24 fps canvas. Requires Pillow, arabic-reshaper,
python-bidi and imageio-ffmpeg. Audio layers are original procedural synthesis.
"""
from pathlib import Path
import math, random, wave, struct, subprocess, os
from PIL import Image, ImageDraw, ImageFont
from bidi.algorithm import get_display
import arabic_reshaper, imageio_ffmpeg

root=Path(__file__).resolve().parent.parent; out=Path(__file__).resolve().parent
W,H=1920,1080; burg='#442127'; font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ff=imageio_ffmpeg.get_ffmpeg_exe()
def shaped(x):return get_display(arabic_reshaper.reshape(x))
def text(d,xy,s,size,fill=burg,arabic=False,anchor=None,strong=False):d.text(xy,shaped(s) if arabic else s,font=ImageFont.truetype(bold if strong else font,size),fill=fill,anchor=anchor)
def picture(name,maxw,maxh):
 im=Image.open(root/name).convert('RGBA');im.thumbnail((maxw,maxh),Image.Resampling.LANCZOS)
 paper=Image.new('RGBA',(im.width+32,im.height+32),(247,244,235,255));paper.alpha_composite(im,(16,16));return paper
photos=[picture('visuals/licensed_v7/MEHMED_BELLINI.jpg',500,676),picture('visuals/licensed_v6/WALL_RADDATO_37905571151.jpg',1000,650),picture('visuals/generated_v15/S0-03_calendar.png',1000,650)]
credits=['Gentile Bellini, 1480 | National Gallery / PD-Art','Photo: Carole Raddato / CC BY-SA 2.0 | Wikimedia Commons','AI-generated illustration | Dates: Encyclopaedia Britannica']
# 12fps event starts snapped to frames 0, 34 and 70. 8.5s, 102 source frames.
bg=Image.new('RGB',(W,H),'#DEE4E4');d=ImageDraw.Draw(bg);random.seed(81)
for _ in range(14000):
 x=random.randrange(W);y=random.randrange(H);d.point((x,y),fill=random.choice(['#d9dfdf','#e4e8e8','#dce2e2']))
d.rectangle((74,70,90,1010),fill=burg);d.line((125,129,1798,129),fill='#9c8c86',width=2);d.line((129,956,1790,956),fill='#bbc2c1',width=2)
text(d,(150,80),'RUWAQ / 003',25,strong=True)
# Original synthetic music: 3-note ambient chord with slow modulation, no sampled sources.
sr=24000;N=int(8.5*sr)
with wave.open(str(out/'original_music_CC0.wav'),'wb') as a, wave.open(str(out/'original_paper_CC0.wav'),'wb') as b:
 for f in (a,b):f.setparams((1,2,sr,N,'NONE','not compressed'))
 rng=random.Random(591);music=bytearray();paper=bytearray();prev=0.
 for n in range(N):
  t=n/sr;env=min(1,t/1.2,max(0,(8.5-t)/.9)); chord=sum(math.sin(2*math.pi*f*t+0.22*math.sin(t*.55)) for f in (146.832,174.614,220.0))/3
  s=.031*env*chord;noise=rng.uniform(-1,1);prev=.69*prev+.31*noise
  e=sum(math.exp(-((t-on)/.055)**2) for on in (.06,2.86,5.88));fx=.038*prev*e
  music.extend(struct.pack('<h',round(max(-1,min(1,s))*32767)));paper.extend(struct.pack('<h',round(max(-1,min(1,fx))*32767)))
 a.writeframes(music);b.writeframes(paper)
# Render compositions at 12 unique frames/s; text/photograph enter independently.
cmd=[ff,'-y','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size','1920x1080','-framerate','12','-i','pipe:0','-i',str(root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3'),'-i',str(out/'original_music_CC0.wav'),'-i',str(out/'original_paper_CC0.wav'),'-filter_complex',"[0:v]fps=24,zoompan=z='1+0.025*on/204':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=24,format=yuv420p[v];[1:a][2:a][3:a]amix=inputs=3:duration=first:normalize=0,atrim=duration=8.5,loudnorm=I=-14:TP=-1.5:LRA=7[a]",'-map','[v]','-map','[a]','-t','8.5','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'EP003_OPENING_REVIEW_V42.mp4')]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for frame in range(102):
 t=frame/12; idx=0 if frame<34 else 1 if frame<70 else 2; local=frame-[0,34,70][idx]; im=bg.copy().convert('RGBA');d=ImageDraw.Draw(im)
 progress=min(1,local/7);shift=round((1-progress)*75); alpha=round(255*min(1,(local+1)/5));
 photo=photos[idx].copy();photo.putalpha(photo.getchannel('A').point(lambda v:v*alpha//255));x=200+(1000-photo.width)//2+shift;y=197+(680-photo.height)//2
 shadow=Image.new('RGBA',photo.size,(90,95,92,42));im.alpha_composite(shadow,(x+10,y+14));im.alpha_composite(photo,(x,y));d=ImageDraw.Draw(im)
 d.rectangle((x+34,y-8,x+165,y+15),fill='#a58b83');d.rectangle((x+photo.width-180,y+photo.height-15,x+photo.width-40,y+photo.height+8),fill='#a58b83')
 text(d,(1760,80),'01 / '+str(idx+1).zfill(2),23,anchor='ra');text(d,(149,981),credits[idx],19,fill='#41494a')
 title=['سلطان','مدينة',('ثلاثة' if t<7.88 else 'الحصار')][idx]; word_frame=(frame-95 if idx==2 and t>=7.88 else local); drop=round(55*max(0,1-word_frame/4));text(d,(1760,245-drop),title,66,arabic=True,anchor='ra',strong=True)
 subs=['لوحة لاحقة للحصار','الأسوار في صورة حديثة','تقويم تخيلي • فرق التاريخين'];text(d,(1760,365),subs[idx],30,fill='#5e6a68',arabic=True,anchor='ra');d.rectangle((1510,438,1756,447),fill=burg)
 if (idx==0 and t>=1.42) or (idx==1 and t>=5.0) or (idx==2 and t>=6.75):
  d.ellipse((1575,535,1735,695),outline=burg,width=4);text(d,(1655,615),['21','1000','53'][idx],50,anchor='mm',strong=True)
 p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close();code=p.wait()
if code: raise SystemExit(code)
print('wrote',out/'EP003_OPENING_REVIEW_V42.mp4')
