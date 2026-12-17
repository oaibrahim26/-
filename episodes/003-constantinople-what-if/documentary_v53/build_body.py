#!/usr/bin/env python3
"""Documentary body trial, V4 63–93 sec; images modern, no event claimed."""
from pathlib import Path
import csv,hashlib,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
import arabic_reshaper,imageio_ffmpeg
from bidi.algorithm import get_display
root=Path(__file__).resolve().parent.parent;out=Path(__file__).resolve().parent;tmp=out/'render_work';tmp.mkdir(exist_ok=True)
rows={x['beat_id']:x for x in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig'))}
shots=[('S1-03',8),('S1-04',6),('S0-06',6),('S1-05',10)]
logo=Image.open(root.parent.parent/'public/brand/ruwaq-logo-teal-v2.png').convert('RGB');logo=ImageOps.grayscale(logo);logo=ImageOps.autocontrast(logo);logo=logo.resize((135,135),Image.Resampling.LANCZOS)
for i,(k,dur) in enumerate(shots):
 r=rows[k];im=Image.open((root/'beat_v4'/r['asset_file']).resolve()).convert('RGB');im=ImageOps.fit(im,(2040,1148),method=Image.Resampling.LANCZOS);im=ImageOps.grayscale(im);im=ImageEnhance.Contrast(im).enhance(1.3).convert('RGB');im.paste(logo,(55,55));d=ImageDraw.Draw(im)
 # Brief contextual caption at upper right, not a lower-third.
 text='صورة حديثة' if k!='S1-05' else 'صورة من المتحف'
 text=get_display(arabic_reshaper.reshape(text));d.text((1965,65),text,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30),fill='#fff',stroke_width=2,stroke_fill='#222',anchor='ra');im.save(tmp/f'{i:02}.jpg',quality=94)
with (tmp/'list.ffconcat').open('w') as f:
 f.write('ffconcat version 1.0\n')
 for i,(_,dur) in enumerate(shots):f.write(f"file '{i:02}.jpg'\nduration {dur}\n")
 f.write("file '03.jpg'\n")
with (out/'SHOT_SOURCES_V53.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['v4_start_s','v4_end_s','beat_id','creator','license','source','limits','sha_match'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();at=63
 for k,dur in shots:
  r=rows[k];p=(root/'beat_v4'/r['asset_file']).resolve();w.writerow(dict(v4_start_s=at,v4_end_s=at+dur,beat_id=k,creator=r['creator'],license=r['license'],source=r['source'],limits=r['limits'],sha_match=hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']));at+=dur
ff=imageio_ffmpeg.get_ffmpeg_exe();v4=root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3';outmp4=out/'EP003_BODY_63_93_V53_REVIEW.mp4'
flt="[0:v]fps=24,zoompan=z='1.0+0.025*mod(on,240)/240':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,noise=alls=4:allf=t+u,format=yuv420p[v];[1:a]atrim=start=63:duration=30,asetpts=PTS-STARTPTS[vo];[2:a]atrim=start=15.14:duration=30,asetpts=PTS-STARTPTS[m];[3:a]atrim=start=15.14:duration=30,asetpts=PTS-STARTPTS[p];[vo][m][p]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.8:LRA=7[a]"
subprocess.run([ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(tmp/'list.ffconcat'),'-i',str(v4),'-i',str(root/'batch_v44/music.wav'),'-i',str(root/'batch_v44/paper.wav'),'-filter_complex',flt,'-map','[v]','-map','[a]','-t','30','-c:v','libx264','-threads','4','-preset','veryfast','-crf','22','-c:a','aac','-b:a','192k','-movflags','+faststart',str(outmp4)],check=True)
