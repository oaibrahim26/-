#!/usr/bin/env python3
"""Documentary opening: original V4 timing; generated editorial layout; source register."""
from pathlib import Path
import csv,hashlib,subprocess,random
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
from bidi.algorithm import get_display
import arabic_reshaper,imageio_ffmpeg
root=Path(__file__).resolve().parent.parent; out=Path(__file__).resolve().parent; temp=out/'render_work';temp.mkdir(exist_ok=True)
rows={r['beat_id']:r for r in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig'))}
# Two distinct assets per cut. No borrowed footage or screenshots from the stylistic reference.
pairs=[('S0-01','S1-07'),('S0-02','S1-02'),('S0-06','S1-06'),('S0-04','S2-08'),('S0-05','S1-05'),('S2-01','S2-02'),('S2-06','S2-03'),('S2-07','S2-04'),('S0-07','S2-05'),('S0-08','S2-09'),('S0-09','S2-10'),('S0-10','S2-11'),('S0-11','S2-12'),('S0-12','S2-13'),('S3-01','S2-14'),('S1-01','S3-02'),('S1-03','S3-03'),('S1-04','S3-04'),('S1-08','S3-05'),('S1-09','S1-10')]
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';rng=random.Random(52)
def ar(draw,xy,s,size=34,fill='#442127',anchor='ra',strong=False):
 draw.text(xy,get_display(arabic_reshaper.reshape(s)),font=ImageFont.truetype(bold if strong else font,size),fill=fill,anchor=anchor)
def make_photo(key,size,angle):
 r=rows[key];p=(root/'beat_v4'/r['asset_file']).resolve(); image=Image.open(p).convert('RGB');image=ImageOps.fit(image,size,method=Image.Resampling.LANCZOS);image=ImageOps.grayscale(image);image=ImageEnhance.Contrast(image).enhance(1.18);image=ImageOps.colorize(image,black='#28282a',white='#e4e0d8').convert('RGBA');sheet=Image.new('RGBA',(size[0]+28,size[1]+55),'#e7e3d9');sheet.alpha_composite(image,(14,14));d=ImageDraw.Draw(sheet);d.text((17,size[1]+21),key+'   /   VISUAL REFERENCE',font=ImageFont.truetype(font,15),fill='#514b49');return sheet.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
def background():
 im=Image.new('RGB',(1920,1080),'#d8dbd8');d=ImageDraw.Draw(im)
 for _ in range(18000):
  x=rng.randrange(1920);y=rng.randrange(1080);c=rng.choice(['#cbd0cd','#d2d6d3','#dce0dd','#e1e4e0']);d.point((x,y),fill=c)
 return im.convert('RGBA')
def tape(im,x,y,w=168):
 # Drawn masking tape, not a claim of actual archival material.
 d=ImageDraw.Draw(im,'RGBA');d.polygon([(x,y+8),(x+w,y),(x+w-7,y+50),(x-4,y+47)],fill=(232,222,201,185));d.line((x+6,y+10,x+w-9,y+6),fill=(250,247,235,100),width=2)
# 20 quick 3-second cuts. Made-up editorial clippings intentionally never called newspapers of 1453.
for i,(a,b) in enumerate(pairs):
 im=background();d=ImageDraw.Draw(im);d.rectangle((0,0,1920,110),fill='#442127');ar(d,(1830,34),'ملف رواق  /  ١٤٥٣',34,fill='#efeee8',strong=True);d.text((115,35),'RUWAQ  /  ARCHIVE STUDY',font=ImageFont.truetype(bold,23),fill='#eee9e3')
 # Graphic article strip: original text, no fake historical newspaper.
 d.rectangle((88,165,590,910),fill='#e8e5dd',outline='#b9b5aa',width=3); ar(d,(555,200),'القسطنطينية',52,strong=True);ar(d,(555,280),'المدينة والحصار',35);d.line((125,365,550,365),fill='#6b5b58',width=3)
 for k in range(14):
  y=400+k*30;w=370-(k%4)*23;d.line((135,y,135+w,y),fill='#a7a39c',width=4)
 ar(d,(556,855),'لوحة تحريرية توضيحية',23,fill='#625f5b');
 p=make_photo(a,(790,560),(-3 if i%2==0 else 2));q=make_photo(b,(580,395),(4 if i%2==0 else -4));im.alpha_composite(p,(620+(i%3)*18,180+(i%2)*22));im.alpha_composite(q,(1160,480));tape(im,860,171);tape(im,1350,459,150)
 d=ImageDraw.Draw(im);d.rectangle((78,954,1842,1002),fill='#442127');ar(d,(1800,960),'صور حديثة ولوحات ورموز  •  تفاصيل المصادر في السجل',25,fill='#f2efea');d.text((100,963),f'{i*3:02d} SEC   /   {a}   +   {b}',font=ImageFont.truetype(font,21),fill='#eee9e3')
 im.convert('RGB').save(temp/f'{i:02d}.jpg',quality=90)
# title board uses same underlying source set; V4 remains continuous underneath.
im=background();d=ImageDraw.Draw(im);d.rectangle((75,105,1840,945),fill='#c8cbc7',outline='#442127',width=6)
for j,k in enumerate(['S0-01','S1-02','S1-01']):
 photo=make_photo(k,(420,295),[-4,2,-2][j]);im.alpha_composite(photo,(115+j*590,170));tape(im,250+j*590,165,120)
d=ImageDraw.Draw(im);d.rectangle((170,515,1745,775),fill='#eceae4');ar(d,(1675,540),'القسطنطينية',110,strong=True);ar(d,(1675,690),'ماذا لو صمدت؟',67,strong=True)
d.line((260,875,1660,875),fill='#442127',width=6)
for x,t in [(300,'1453'),(950,'53 DAYS'),(1570,'WHAT IF')]:d.ellipse((x-8,867,x+8,883),fill='#442127');d.text((x,915),t,fill='#442127',font=ImageFont.truetype(bold,23),anchor='mm')
im.convert('RGB').save(temp/'20.jpg',quality=93)
with (temp/'slides.ffconcat').open('w') as f:
 f.write('ffconcat version 1.0\n')
 for i in range(21):f.write(f"file '{i:02d}.jpg'\nduration 3\n")
 f.write("file '20.jpg'\n")
with (out/'SHOT_SOURCES_V52.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['start_s','end_s','beat_id','asset_file','creator','license','source','limits','actual_sha256','sha_matches_register'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for i,pair in enumerate(pairs):
  for k in pair:
   r=rows[k];sha=hashlib.sha256((root/'beat_v4'/r['asset_file']).resolve().read_bytes()).hexdigest();w.writerow(dict(start_s=i*3,end_s=(i+1)*3,beat_id=k,asset_file=r['asset_file'],creator=r['creator'],license=r['license'],source=r['source'],limits=r['limits'],actual_sha256=sha,sha_matches_register=(sha==r['sha256'])))
ff=imageio_ffmpeg.get_ffmpeg_exe();v4=root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3';outmp4=out/'EP003_OPENING_DOCUMENTARY_V52_REVIEW.mp4'
# Single 0–63s VO excerpt; raw generated music/paper (not previously encoded draft audio).
filters="[2:a][3:a]amix=inputs=2:normalize=0,atrim=duration=47.875,asetpts=PTS-STARTPTS[a0];[4:a][5:a]amix=inputs=2:normalize=0,atrim=duration=15.125,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[bed];[1:a]atrim=duration=63,asetpts=PTS-STARTPTS[vo];[vo][bed]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.8:LRA=7[a];[0:v]fps=24,zoompan=z='1.02+0.025*mod(on,72)/72':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,noise=alls=3:allf=t+u,format=yuv420p[v]"
args=[ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(temp/'slides.ffconcat'),'-i',str(v4),'-i',str(root/'batch_v43/music.wav'),'-i',str(root/'batch_v43/paper.wav'),'-i',str(root/'batch_v44/music.wav'),'-i',str(root/'batch_v44/paper.wav'),'-filter_complex',filters,'-map','[v]','-map','[a]','-t','63','-c:v','libx264','-threads','4','-preset','veryfast','-crf','22','-c:a','aac','-b:a','192k','-movflags','+faststart',str(outmp4)]
subprocess.run(args,check=True);print(outmp4)
