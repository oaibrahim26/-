#!/usr/bin/env python3
"""EP003 S0 draft: Pillow/arabic-reshaper/python-bidi/imageio-ffmpeg."""
from pathlib import Path
import csv,math,random,struct,subprocess,wave
from PIL import Image,ImageDraw,ImageFont
from bidi.algorithm import get_display
import arabic_reshaper,imageio_ffmpeg
root=Path(__file__).resolve().parent.parent; out=Path(__file__).resolve().parent
W,H=1920,1080; sr=24000; duration=48.0
regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; burg='#442127'
rows=[x for x in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig')) if x['beat_id'].startswith('S0-')]
starts=[float(r['estimated_v4_start_s']) for r in rows]
titles=['سلطان','مدينة','الحصار','فجر واحد','سقوط القسطنطينية','ماذا لو صمدت؟','مدينة بيزنطية؟','عودة إمبراطورية؟','تأجيل السقوط؟','ثلاثة أبواب','ما الأرجح؟','لا ما يعجبنا']
notes=['لوحة لاحقة للحصار','الأسوار في صورة حديثة','تقويم تخيلي • فرق التاريخين','فجر تخيلي','تاريخ موثق • صورة رمزية','سؤال افتراضي • صورة حديثة','سيناريو افتراضي','سيناريو افتراضي','سيناريو افتراضي','الحصار • الدولة • التجارة','الترجيح لا اليقين','تمييز الوقائع والافتراض']
photos=[]
for r in rows:
 im=Image.open((root/'beat_v4'/r['asset_file']).resolve()).convert('RGBA');im.thumbnail((1000,650),Image.Resampling.LANCZOS)
 p=Image.new('RGBA',(im.width+32,im.height+32),(247,244,235,255));p.alpha_composite(im,(16,16));photos.append(p)
bg=Image.new('RGB',(W,H),'#DEE4E4');d=ImageDraw.Draw(bg);rng=random.Random(81)
for _ in range(14000):d.point((rng.randrange(W),rng.randrange(H)),fill=rng.choice(['#d9dfdf','#e4e8e8','#dce2e2']))
d.rectangle((74,70,90,1010),fill=burg);d.line((125,129,1798,129),fill='#9c8c86',width=2);d.line((129,956,1790,956),fill='#bbc2c1',width=2)
def text(d,xy,s,size,fill=burg,ar=False,anchor=None,strong=False):
 if ar:s=get_display(arabic_reshaper.reshape(s))
 d.text(xy,s,font=ImageFont.truetype(bold if strong else regular,size),fill=fill,anchor=anchor)
text(d,(150,80),'RUWAQ / 003',25,strong=True)
N=int(duration*sr)
with wave.open(str(out/'music.wav'),'wb') as m,wave.open(str(out/'paper.wav'),'wb') as p:
 for f in (m,p):f.setparams((1,2,sr,N,'NONE','not compressed'))
 rng=random.Random(591);prev=0;music=bytearray();paper=bytearray()
 for n in range(N):
  t=n/sr;env=min(1,t/1.2,max(0,(duration-t)/1.5)); quiet=0.20 if 20.0<t<21.08 or 24.5<t<25.42 else 1
  chord=sum(math.sin(2*math.pi*f*t+.22*math.sin(t*.55)) for f in (146.832,174.614,220.0))/3
  noise=rng.uniform(-1,1);prev=.69*prev+.31*noise;e=sum(math.exp(-((t-on)/.055)**2) for on in starts)
  music.extend(struct.pack('<h',round(.031*env*quiet*chord*32767)));paper.extend(struct.pack('<h',round(.038*prev*e*32767)))
 m.writeframes(music);p.writeframes(paper)
ff=imageio_ffmpeg.get_ffmpeg_exe();output=out/'EP003_OPENING_BATCH_V43_DRAFT.mp4'
cmd=[ff,'-y','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size','1920x1080','-framerate','12','-i','pipe:0','-i',str(root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3'),'-i',str(out/'music.wav'),'-i',str(out/'paper.wav'),'-filter_complex',"[0:v]fps=24,zoompan=z='1+0.02*mod(on,144)/144':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=24,format=yuv420p[v];[1:a][2:a][3:a]amix=inputs=3:duration=first:normalize=0,atrim=duration=48,loudnorm=I=-14:TP=-1.5:LRA=7[a]",'-map','[v]','-map','[a]','-t','48','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',str(output)]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for frame in range(int(duration*12)):
 t=frame/12;idx=max(i for i,s in enumerate(starts) if s<=t);local=frame-math.ceil(starts[idx]*12);r=rows[idx]
 im=bg.copy().convert('RGBA');photo=photos[idx].copy();shift=round(75*(1-min(1,local/7)));alpha=round(255*min(1,(local+1)/5));photo.putalpha(photo.getchannel('A').point(lambda v:v*alpha//255))
 x=200+(1000-photo.width)//2+shift;y=197+(680-photo.height)//2;im.alpha_composite(Image.new('RGBA',photo.size,(90,95,92,42)),(x+10,y+14));im.alpha_composite(photo,(x,y));d=ImageDraw.Draw(im)
 d.rectangle((x+34,y-8,x+165,y+15),fill='#a58b83');d.rectangle((x+photo.width-180,y+photo.height-15,x+photo.width-40,y+photo.height+8),fill='#a58b83')
 text(d,(1760,80),f"01 / {idx+1:02d}",23,anchor='ra');credit=f"{r['asset_id']} | {r['creator'][:43]} | source & license: QC";text(d,(149,981),credit,18,fill='#41494a')
 drop=round(55*max(0,1-local/4));text(d,(1760,245-drop),titles[idx],55,ar=True,anchor='ra',strong=True);text(d,(1760,365),notes[idx],27,fill='#5e6a68',ar=True,anchor='ra');d.rectangle((1510,438,1756,447),fill=burg)
 if (idx==0 and t>=1.42) or (idx==1 and t>=5.0) or (idx==2 and t>=6.75):
  d.ellipse((1575,535,1735,695),outline=burg,width=4);text(d,(1655,615),['21','1000','53'][idx],50,anchor='mm',strong=True)
 p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close();code=p.wait()
if code:raise SystemExit(code)
print(output)
