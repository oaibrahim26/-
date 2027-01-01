#!/usr/bin/env python3
"""python3 build.py [--stills 0.5,2.6] [--audio voice.wav] : scenes.json -> out/preview.mp4"""
import json,math,os,subprocess,sys,shutil,argparse,glob
ap=argparse.ArgumentParser();ap.add_argument('--stills');ap.add_argument('--audio');ap.add_argument('scenes',nargs='?',default='scenes.json');A=ap.parse_args()
if A.audio: A.audio=os.path.abspath(A.audio)
SF=os.path.abspath(A.scenes);NAME=os.path.splitext(os.path.basename(SF))[0]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(SF,encoding='utf-8'));os.makedirs('work',exist_ok=True);os.makedirs('out',exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
# duotone navy -> cream for every photo and video
DUO="format=gray,eq=contrast=1.12,format=rgb24,lutrgb=r='10+val*0.88':g='42+val*0.82':b='44+val*0.78'"
photos={}
for k,p in S['photos'].items():
    vf=[]
    if 'crop' in p: x,y,w,h=p['crop'];vf.append(f'crop={w}:{h}:{x}:{y}')
    vf+=["scale='min(1600,iw)':-2",DUO]
    pre=['-ss',str(p['frame'])] if 'frame' in p else []
    ff(*pre,'-i',p['src'],'-frames:v','1','-vf',','.join(vf),'-q:v','3',f'work/p_{k}.jpg');photos[k]=f'work/p_{k}.jpg'
videos={};missing=[]
for k,v in S['videos'].items():
    if os.path.exists(v['src']):
        d=f'work/v_{k}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
        need=max([x['end']-x['start'] for x in S['scenes'] if x.get('video')==k] or [1])
        ff('-ss',str(v.get('ss',0)),'-i',v['src'],'-t',str(need+.2),'-vf',f"fps={S['fps']},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,{DUO}",'-q:v','4',d+'/%04d.jpg')
        videos[k]={'dir':d,'n':len(glob.glob(d+'/*.jpg'))}
    else:
        missing.append(v['src']);videos[k]={'photo':v.get('fallbackPhoto')}
if S.get('logo') and not os.path.exists(S['logo']['src']):
    print('WARNING: logo file missing:',S['logo']['src']);del S['logo']
# Berlin district outlines -> SVG paths
g=json.load(open('data/berlin_bezirke.geojson'));rings=[]
for f in g['features']:
    gm=f['geometry'];polys=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]
    rings+=[p[0] for p in polys]
xs=[x for r in rings for x,y in r];ys=[y for r in rings for x,y in r];c=math.cos(math.radians(52.5))
sc=min(1300/((max(xs)-min(xs))*c),900/(max(ys)-min(ys)))
ox=960-(max(xs)-min(xs))*c*sc/2;oy=540-(max(ys)-min(ys))*sc/2
paths=['M'+'L'.join(f'{ox+(x-min(xs))*c*sc:.1f},{oy+(max(ys)-y)*sc:.1f}' for x,y in r)+'Z' for r in rings]
open('work/data.js','w',encoding='utf-8').write('const S='+json.dumps(S,ensure_ascii=False)+';const PH='+json.dumps(photos)+';const VID='+json.dumps(videos)+';const MAP='+json.dumps(paths)+';')
from playwright.sync_api import sync_playwright
fps=S['fps'];N=round(S['duration']*fps)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1920,'height':1080})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath('index.html'));pg.wait_for_function('window.ready===true',timeout=30000)
    times=[float(t) for t in A.stills.split(',')] if A.stills else [i/fps for i in range(N)]
    shutil.rmtree('work/frames',ignore_errors=True);os.makedirs('work/frames')
    for i,t in enumerate(times):
        pg.evaluate('t=>window.seek(t)',t)
        pg.screenshot(path=f'out/still_{t:.1f}.jpg' if A.stills else f'work/frames/{i:04d}.jpg',type='jpeg',quality=92)
    b.close()
    if errs: sys.exit('page errors: '+'; '.join(errs[:3]))
if not A.stills:
    au=['-i',A.audio] if A.audio else []
    ff('-framerate',str(fps),'-i','work/frames/%04d.jpg',*au,'-map','0:v',*(['-map','1:a','-af','apad','-c:a','aac','-b:a','192k'] if A.audio else []),'-t',str(S['duration']),'-c:v','libx264','-b:v','9M','-pix_fmt','yuv420p',f'out/{NAME}.mp4')
    secs=math.ceil(S['duration']);cols=6
    for old in glob.glob(f'out/{NAME}_sheet*.png'): os.remove(old)
    ff('-i',f'out/{NAME}.mp4','-vf',f'fps=1,scale=320:180,tile={cols}x8:padding=4:color=red',f'out/{NAME}_sheet%02d.png')
print('missing videos (fallback used):',missing)
