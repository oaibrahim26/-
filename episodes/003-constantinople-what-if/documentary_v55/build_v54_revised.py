#!/usr/bin/env python3
"""EP003 documentary V54: independent review at V4 93–126; not a master."""
from pathlib import Path
import csv,hashlib,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
import arabic_reshaper,imageio_ffmpeg
from bidi.algorithm import get_display
root=Path(__file__).resolve().parent.parent;out=Path(__file__).resolve().parent;tmp=out/'render_work';tmp.mkdir(exist_ok=True)
r={x['beat_id']:x for x in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig'))}
shots=[('S1-06',5.333333333,'منمنمة لاحقة • توضيح'),('S1-07',6.666666667,'عملة • معاينة'),('S1-09',5,'تصور تخيلي'),('S2-01',5,'خريطة توضيحية'),('S2-02',5.5,'مدفع من متحف'),('S1-05',5.5,'أسلحة من المتحف')]
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
logo=Image.open(root.parent.parent/'public/brand/ruwaq-logo-teal-v2.png').convert('RGB');logo=ImageOps.grayscale(logo).resize((120,120),Image.Resampling.LANCZOS)
for i,(k,dur,label) in enumerate(shots):
 x=r[k];src=Image.open((root/'beat_v4'/x['asset_file']).resolve()).convert('RGB');small=(src.width<1920 or src.height<1080)
 if small:
  img=Image.new('RGB',(2040,1148),'#d9ddda');paper=ImageOps.grayscale(src);paper.thumbnail((850,850),Image.Resampling.LANCZOS);paper=ImageEnhance.Contrast(paper).enhance(1.25);px=(2040-paper.width)//2;py=(1148-paper.height)//2;d=ImageDraw.Draw(img);d.rectangle((px-20,py-20,px+paper.width+20,py+paper.height+20),fill='#eeeae3');img.paste(paper,(px,py))
 else:
  img=ImageOps.fit(src,(2040,1148),method=Image.Resampling.LANCZOS);img=ImageEnhance.Contrast(ImageOps.grayscale(img)).enhance(1.25).convert('RGB')
 img.paste(logo,(55,55));d=ImageDraw.Draw(img);text=get_display(arabic_reshaper.reshape(label));d.text((1940,68),text,font=ImageFont.truetype(font,30),fill='#fff' if not small else '#442127',stroke_width=2 if not small else 0,stroke_fill='#222',anchor='ra');img.save(tmp/f'{i:02}.jpg',quality=92)
with (tmp/'list.ffconcat').open('w') as f:
 f.write('ffconcat version 1.0\n')
 for i,(_,duration,_) in enumerate(shots): f.write(f"file '{i:02}.jpg'\nduration {duration}\n")
 f.write("file '05.jpg'\n")
with (out/'REVISED_V54_SHOTS.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['v4_start_s','v4_end_s','beat_id','asset_file','creator','license','source','limits','sha256','sha_matches_register'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();at=93
 for k,duration,_ in shots:
  x=r[k];p=(root/'beat_v4'/x['asset_file']).resolve();h=hashlib.sha256(p.read_bytes()).hexdigest();w.writerow(dict(v4_start_s=round(at,6),v4_end_s=round(at+duration,6),beat_id=k,asset_file=x['asset_file'],creator=x['creator'],license=x['license'],source=x['source'],limits=x['limits'],sha256=h,sha_matches_register=h==x['sha256']));at+=duration
ff=imageio_ffmpeg.get_ffmpeg_exe();v4=root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3';video=out/'EP003_BODY_93_126_V54_REVISED.mp4'
flt="[0:v]fps=24,zoompan=z='1.0+0.022*mod(on,240)/240':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,noise=alls=3:allf=t+u,format=yuv420p[v];[1:a]atrim=start=93:duration=33,asetpts=PTS-STARTPTS[vo];[2:a][3:a]amix=inputs=2:normalize=0,atrim=start=45.14:duration=18.125,asetpts=PTS-STARTPTS[b1];[4:a][5:a]amix=inputs=2:normalize=0,atrim=duration=14.875,asetpts=PTS-STARTPTS[b2];[b1][b2]concat=n=2:v=0:a=1[bed];[vo][bed]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.8:LRA=7[a]"
subprocess.run([ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(tmp/'list.ffconcat'),'-i',str(v4),'-i',str(root/'batch_v44/music.wav'),'-i',str(root/'batch_v44/paper.wav'),'-i',str(root/'batch_v45/music.wav'),'-i',str(root/'batch_v45/paper.wav'),'-filter_complex',flt,'-map','[v]','-map','[a]','-t','33','-c:v','libx264','-threads','4','-preset','veryfast','-crf','22','-c:a','aac','-b:a','192k','-movflags','+faststart',str(video)],check=True)
