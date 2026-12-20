#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
import arabic_reshaper,imageio_ffmpeg
from bidi.algorithm import get_display
root=Path(__file__).resolve().parent.parent;out=Path(__file__).resolve().parent;tmp=out/'render_work_next';tmp.mkdir(exist_ok=True)
r={x['beat_id']:x for x in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig'))}
shots=[('S5-02',7,'صورة حديثة'),('S5-04',7,'خريطة توضيحية'),('S5-05',7,'نقش تاريخي'),('S5-06',8,'تشمل ما بعد ١٤٥٣'),('S5-07',7,'صورة حديثة'),('S5-08',8,'لوحة تاريخية'),('S5-09',7,'تصور تخيلي'),('S6-03',9,'تصور تخيلي')]
assert sum(x[1] for x in shots)==60
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';logo=Image.open(root.parent.parent/'public/brand/ruwaq-logo-teal-v2.png').convert('L').resize((120,120))
with (out/'SHOT_SOURCES_V58.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['v4_start_s','v4_end_s','duration_s','beat_id','asset_file','creator','license','source','limits','sha256','sha_matches_register']);w.writeheader();at=306
 for i,(k,dur,label) in enumerate(shots):
  x=r[k];p=(root/'beat_v4'/x['asset_file']).resolve();h=hashlib.sha256(p.read_bytes()).hexdigest();w.writerow(dict(v4_start_s=at,v4_end_s=at+dur,duration_s=dur,beat_id=k,asset_file=x['asset_file'],creator=x['creator'],license=x['license'],source=x['source'],limits=x['limits'],sha256=h,sha_matches_register=h==x['sha256']));at+=dur
  src=Image.open(p).convert('RGB');small=src.width<1920 or src.height<1080 or k in ('S5-02','S5-04','S5-05','S5-06','S5-07','S5-09','S6-03')
  if small:
   im=Image.new('RGB',(2040,1148),'#d9ddda');pic=ImageOps.grayscale(src);pic.thumbnail((1300,850),Image.Resampling.LANCZOS);px=(2040-pic.width)//2;py=(1148-pic.height)//2;d=ImageDraw.Draw(im);d.rectangle((px-20,py-20,px+pic.width+20,py+pic.height+20),fill='#eeeae3');im.paste(pic,(px,py))
  else:im=ImageEnhance.Contrast(ImageOps.grayscale(ImageOps.fit(src,(2040,1148),method=Image.Resampling.LANCZOS))).enhance(1.25).convert('RGB')
  im.paste(logo,(55,55));d=ImageDraw.Draw(im);text=get_display(arabic_reshaper.reshape(label));d.text((1940,68),text,font=ImageFont.truetype(font,30),fill='#fff' if not small else '#442127',stroke_width=2 if not small else 0,stroke_fill='#222',anchor='ra');im.save(tmp/f'{i:02}.jpg',quality=92)
with (tmp/'list.ffconcat').open('w') as f:
 f.write('ffconcat version 1.0\n')
 for i,(_,dur,_) in enumerate(shots):f.write(f"file '{i:02}.jpg'\nduration {dur}\n")
 f.write("file '07.jpg'\n")
ff=imageio_ffmpeg.get_ffmpeg_exe();v4=root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3'
flt="[0:v]fps=24,zoompan=z='1.0+0.022*mod(on,180)/180':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,noise=alls=3:allf=t+u,format=yuv420p[v];[1:a]atrim=start=306:duration=60,asetpts=PTS-STARTPTS[vo];[2:a][3:a]amix=inputs=2:normalize=0,atrim=start=7.625:duration=49.541666667,asetpts=PTS-STARTPTS[b1];[4:a][5:a]amix=inputs=2:normalize=0,atrim=duration=10.458333333,asetpts=PTS-STARTPTS[b2];[b1][b2]concat=n=2:v=0:a=1[bed];[vo][bed]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.8:LRA=7[a]"
subprocess.run([ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(tmp/'list.ffconcat'),'-i',str(v4),'-i',str(root/'batch_v48/music.wav'),'-i',str(root/'batch_v48/paper.wav'),'-i',str(root/'batch_v49/music.wav'),'-i',str(root/'batch_v49/paper.wav'),'-filter_complex',flt,'-map','[v]','-map','[a]','-t','60','-c:v','libx264','-threads','4','-preset','veryfast','-crf','22','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'EP003_BODY_306_366_V58_REVIEW.mp4')],check=True)
# Review only: AAC is re-encoded after a measured adjustment, not for mastering.
source=out/'EP003_BODY_306_366_V58_REVIEW.mp4'
subprocess.run([ff,'-v','error','-y','-i',str(source),'-map','0:v','-map','0:a','-c:v','copy','-af','volume=0.5dB,aresample=192000,alimiter=limit=0.84:level=false,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'EP003_BODY_306_366_V58_FINAL_REVIEW.mp4')],check=True)
