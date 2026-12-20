#!/usr/bin/env python3
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
from bidi.algorithm import get_display
import arabic_reshaper,imageio_ffmpeg,subprocess,csv,hashlib
root=Path(__file__).resolve().parent.parent; out=Path(__file__).resolve().parent; work=out/'work';work.mkdir(exist_ok=True); ff=imageio_ffmpeg.get_ffmpeg_exe(); repo=root.parent.parent
reg={r['beat_id']:r for r in csv.DictReader((root/'beat_v4/EP003_BEAT_ASSET_REGISTER_V38_WORKING.csv').open(encoding='utf-8-sig'))}
ids=['S7-03','S7-06','S7-07','S7-08','S7-09','S7-10','S7-13','S7-14']; frames=[159]*7+[165]; assert sum(frames)==1278
logo=Image.open(repo/'public/brand/ruwaq-logo-teal-v2.png').convert('L').resize((120,120)); font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
with (out/'SHOT_SOURCES_V60.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['start_s','end_s','frames','beat_id','asset_file','creator','license','source','limits','sha256','sha_matches_register'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();at=426
 for i,(k,n) in enumerate(zip(ids,frames)):
  x=reg[k];p=(root/'beat_v4'/x['asset_file']).resolve(); h=hashlib.sha256(p.read_bytes()).hexdigest();w.writerow(dict(start_s=f'{at:.6f}',end_s=f'{at+n/24:.6f}',frames=n,beat_id=k,asset_file=x['asset_file'],creator=x['creator'],license=x['license'],source=x['source'],limits=x['limits'],sha256=h,sha_matches_register=h==x['sha256']));at+=n/24
  s=Image.open(p).convert('RGB');small=s.width<1920 or s.height<1080
  if small:
   im=Image.new('RGB',(2040,1148),'#d9ddda');pic=ImageOps.grayscale(s);pic.thumbnail((1300,850));px=(2040-pic.width)//2;py=(1148-pic.height)//2;ImageDraw.Draw(im).rectangle((px-20,py-20,px+pic.width+20,py+pic.height+20),fill='#eeeae3');im.paste(pic,(px,py))
  else:im=ImageEnhance.Contrast(ImageOps.grayscale(ImageOps.fit(s,(2040,1148)))).enhance(1.25).convert('RGB')
  im.paste(logo,(55,55)); text=get_display(arabic_reshaper.reshape('تصور تخيلي'));ImageDraw.Draw(im).text((1940,68),text,font=ImageFont.truetype(font,30),fill='#442127' if small else 'white',stroke_width=0 if small else 2,stroke_fill='#222',anchor='ra'); im.save(work/f'{i:02}.jpg',quality=92)
 w.writerow(dict(start_s='479.250000',end_s='481.250000',frames=48,beat_id='CREDITS',asset_file='CREDITS.png',creator='رواق',license='بطاقة عمل للمراجعة',source='مصادر مفصلة في الجدول والتقارير',limits='ثانيتان فقط؛ تتطلب تدقيق الحقوق والإسناد',sha256='',sha_matches_register='N/A'))
im=Image.new('RGB',(1920,1080),'#dee4e4');d=ImageDraw.Draw(im);d.rectangle((74,70,90,1010),fill='#442127')
for y,s,size in [(270,'رِواق • القسطنطينية: ماذا لو؟',60),(430,'إنتاج: عمر • بمساعدة الوكلاء',48),(560,'استُخدم الذكاء الاصطناعي في الصوت والصور والإنتاج',38),(680,'المصادر والتراخيص التفصيلية في الملف المرفق',40)]: d.text((960,y),get_display(arabic_reshaper.reshape(s)),font=ImageFont.truetype(font,size),fill='#442127',anchor='mm')
im.save(out/'CREDITS.png')
# Exact 1278 picture frames then 48 frames of credits. Audio is mixed separately.
with (work/'stills.ffconcat').open('w') as f:
 f.write('ffconcat version 1.0\n')
 for i,n in enumerate(frames):f.write(f"file '{i:02}.jpg'\nduration {n/24:.9f}\n")
 f.write("file '07.jpg'\n")
a=[ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(work/'stills.ffconcat'),'-loop','1','-framerate','24','-i',str(out/'CREDITS.png')]
fl="[0:v]fps=24,zoompan=z='1.0+0.022*mod(on,180)/180':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,noise=alls=3:allf=t+u,format=yuv420p,trim=end_frame=1278,setpts=PTS-STARTPTS[v0];[1:v]trim=end_frame=48,setpts=PTS-STARTPTS,format=yuv420p[v1];[v0][v1]concat=n=2:v=1:a=0[v]"
a+=['-filter_complex',fl,'-map','[v]','-frames:v','1326','-c:v','libx264','-threads','4','-preset','veryfast','-crf','24',str(work/'ending_video.mp4')];subprocess.run(a,check=True)
# One uninterrupted V4 decode and continuous source beds (original timing from V51).
files=[('batch_v43',1149),('batch_v44',1518),('batch_v45',1777),('batch_v46',1280),('batch_v47',1434),('batch_v48',1372),('batch_v49',1572),('batch_v50',1400)]
a=[ff,'-y','-hide_banner','-loglevel','error','-i',str(root/'voice_v4/RUWAQ_EP003_SILENCE_INSERT_V4.mp3')]
for folder,_ in files:
 for name in ['music.wav','paper.wav']: a+=['-i',str(root/folder/name)]
filters=[]
for i,(_,n) in enumerate(files):filters.append(f'[{1+2*i}:a][{2+2*i}:a]amix=inputs=2:normalize=0:duration=shortest,atrim=duration={n/24:.9f},asetpts=PTS-STARTPTS[b{i}]')
filters+=[''.join(f'[b{i}]' for i in range(8))+'concat=n=8:v=0:a=1,apad=whole_dur=481.25[bed]','[0:a]asetpts=PTS-STARTPTS,apad=whole_dur=481.25[vo]','[vo][bed]amix=inputs=2:normalize=0:duration=longest,atrim=duration=481.25,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000[a]']
a+=['-filter_complex',';'.join(filters),'-map','[a]','-c:a','pcm_s16le',str(work/'master.wav')];subprocess.run(a,check=True)
# Prior approved direction, picture only, frame-precise. Never concatenate compressed audio.
pics=[(repo/'google_drive/EP003_OPENING_DOCUMENTARY_V52_REVIEW.mp4',1512),(repo/'google_drive/EP003_BODY_63_93_V53_REVIEW.mp4',720),(root/'documentary_v55/EP003_BODY_93_126_V54_REVISED.mp4',792),(root/'documentary_v55/EP003_BODY_126_186_V55_REVIEW.mp4',1440),(root/'documentary_v56/EP003_BODY_186_246_V56_REVIEW.mp4',1440),(root/'documentary_v57/EP003_BODY_246_306_V57_FINAL_REVIEW.mp4',1440),(root/'documentary_v58/EP003_BODY_306_366_V58_FINAL_REVIEW.mp4',1440),(root/'documentary_v59/EP003_BODY_366_426_V59_FINAL_REVIEW.mp4',1440),(work/'ending_video.mp4',1326)]
a=[ff,'-y','-hide_banner','-loglevel','error','-filter_complex_threads','1']
for p,_ in pics:a+=['-threads','1','-i',str(p)]
a+=['-i',str(work/'master.wav')]; filters=[]
for i,(_,n) in enumerate(pics): filters.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(9))+'concat=n=9:v=1:a=0[v]')
a+=['-filter_complex',';'.join(filters),'-map','[v]','-map','9:a','-frames:v','11550','-c:v','libx264','-threads','4','-preset','veryfast','-b:v','1100k','-maxrate','1800k','-bufsize','3600k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'EP003_FULL_V60_REVIEW.mp4')];subprocess.run(a,check=True)
# Delivery post-processing applied after the assembly above: no batch AAC is used.
# Full: input picture EP003_FULL_V60_REVIEW.mp4 and work/master.wav, map picture/PCM;
# audio filter aresample=192000,volume=1.0dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000;
# encode AAC 160k to EP003_FULL_V60_FINAL_REVIEW.mp4 while copying H.264 picture.
# Ending: input work/ending_video.mp4 and work/master.wav sought to 426s; same filter
# with volume=1.7dB, duration 55.25 seconds, copying picture, AAC 160k.
afilter='aresample=192000,volume=1.0dB,alimiter=limit=0.83:level=false:latency=1,aresample=48000'
subprocess.run([ff,'-y','-v','error','-i',str(out/'EP003_FULL_V60_REVIEW.mp4'),'-i',str(work/'master.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af',afilter,'-c:a','aac','-b:a','160k','-movflags','+faststart',str(out/'EP003_FULL_V60_FINAL_REVIEW.mp4')],check=True)
subprocess.run([ff,'-y','-v','error','-i',str(work/'ending_video.mp4'),'-ss','426','-i',str(work/'master.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af',afilter.replace('volume=1.0dB','volume=1.7dB'),'-c:a','aac','-b:a','160k','-t','55.25','-movflags','+faststart',str(out/'EP003_ENDING_V60_FINAL_REVIEW.mp4')],check=True)
