#!/usr/bin/env python3
"""EP003 rough opening: generate three paper cards and combine with locked V4.
Requires Pillow, arabic_reshaper, python-bidi, imageio-ffmpeg. For review, not publication.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from bidi.algorithm import get_display
import arabic_reshaper
import random, subprocess, os, sys
from pathlib import Path
import imageio_ffmpeg

root=Path(__file__).resolve().parent.parent
out=root/'preview_v41';out.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ar(s):return get_display(arabic_reshaper.reshape(s))
def txt(d,xy,s,size,color='#442127',arabic=False,anchor=None,strong=False):
 d.text(xy,ar(s) if arabic else s,font=ImageFont.truetype(bold if strong else font,size),fill=color,anchor=anchor)
def cover(im,w,h):
 scale=max(w/im.width,h/im.height); im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS); x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
def make(i,img,title,subtitle,credit,kind):
 random.seed(703)
 paper=Image.new('RGB',(1920,1080),'#DEE4E4');d=ImageDraw.Draw(paper)
 for _ in range(15500):
  x=random.randrange(1920);y=random.randrange(1080); c=random.choice(['#d9dfdf','#e3e8e8','#dce2e2']);d.point((x,y),fill=c)
 d.rectangle((74,70,90,1010),fill='#442127');d.line((125,129,1798,129),fill='#9c8c86',width=2)
 txt(d,(151,79),'RUWAQ / 003',25,strong=True);txt(d,(1760,80),'01 / '+str(i+1).zfill(2),23,anchor='ra')
 d.rectangle((129,955,1790,957),fill='#b9c0bf');txt(d,(149,981),credit,19,color='#41494a')
 txt(d,(1760,245),title,60,arabic=True,anchor='ra',strong=True)
 txt(d,(1760,370),subtitle,31,arabic=True,anchor='ra',color='#5e6a68')
 d.rectangle((1510,440,1756,449),fill='#442127')
 d.ellipse((1575,535,1735,695),outline='#442127',width=4)
 txt(d,(1655,615),['21','1453','53'][i],50,anchor='mm',strong=True)
 image=Image.open(root/img).convert('RGB')
 if kind=='portrait': image.thumbnail((500,676),Image.Resampling.LANCZOS)
 elif kind=='walls': image=cover(image,1000,650)
 else: image.thumbnail((1000,650),Image.Resampling.LANCZOS)
 w,h=image.size;x=200+(1000-w)//2;y=195+(680-h)//2
 d.rectangle((x+14,y+18,x+w+14,y+h+18),fill='#bac3c2');d.rectangle((x-16,y-16,x+w+16,y+h+16),fill='#f4f1e8');paper.paste(image,(x,y))
 d=ImageDraw.Draw(paper);d.rectangle((x+30,y-22,x+170,y+5),fill='#9d8680');d.rectangle((x+w-178,y+h-5,x+w-35,y+h+21),fill='#9d8680')
 paper.save(out/f'card_{i+1}.png')
make(0,'visuals/licensed_v7/MEHMED_BELLINI.jpg','سلطان شاب','لوحة لاحقة للحصار', 'Gentile Bellini, 1480 | National Gallery / PD-Art', 'portrait')
make(1,'visuals/licensed_v6/WALL_RADDATO_37905571151.jpg','مدينة عتيقة','الأسوار في صورة حديثة','Photo: Carole Raddato / CC BY-SA 2.0 | Wikimedia Commons', 'walls')
make(2,'visuals/generated_v15/S0-03_calendar.png','أيام الحصار','تقويم تخيلي • فرق التاريخين','Illustration: AI-generated | Dates: Encyclopaedia Britannica', 'calendar')
ff=imageio_ffmpeg.get_ffmpeg_exe(); audio=root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3'; dest=out/'EP003_OPENING_REVIEW_V41.mp4'
# 68+72+62 = 202 frames / 24 fps. Cuts are rough alignment estimates, not verified timings.
cmd=[ff,'-y','-hide_banner','-loglevel','error']
for n in (1,2,3):cmd+=['-loop','1','-framerate','24','-i',str(out/f'card_{n}.png')]
cmd+=['-i',str(audio),'-filter_complex','[0:v]trim=duration=2.833333,setpts=PTS-STARTPTS[v0];[1:v]trim=duration=3,setpts=PTS-STARTPTS[v1];[2:v]trim=duration=2.583333,setpts=PTS-STARTPTS[v2];[v0][v1][v2]concat=n=3:v=1:a=0,format=yuv420p[v]','-map','[v]','-map','3:a:0','-t','8.416667','-c:v','libx264','-preset','veryfast','-crf','20','-r','24','-c:a','aac','-b:a','160k','-movflags','+faststart',str(dest)]
subprocess.run(cmd,check=True)
print(dest)
