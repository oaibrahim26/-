#!/usr/bin/env python3
"""python3 check.py scenes_partXX.json assets_manifest.csv  -> يجب أن يطبع OK قبل أي رندر"""
import json,sys,csv,os
S=json.load(open(sys.argv[1],encoding='utf-8'));err=[]
lic={os.path.basename(r['file']):r for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig'))}
BAN={'berlin_night_street_04.mp4','neukolln_street_07.mp4','neukolln_street_05.mp4','checkpoint_charlie_01.mp4','courthouse_exterior_01.mp4','courthouse_exterior_01.jpg','film_grain_02.jpg','europe_map_03.jpg','empty_courtroom_02.jpg'}
items={**{'photo '+k:v for k,v in S['photos'].items()},**{'video '+k:v for k,v in S['videos'].items()}}
for k,v in items.items():
    f=os.path.basename(v['src'])
    if f in BAN: err.append(f'{k}: ملف ممنوع {f}')
    if f not in lic and not v.get('credit'): err.append(f'{k}: {f} بدون رخصة مسجلة (manifest أو حقل credit)')
    if not os.path.exists(v['src']): err.append(f'{k}: الملف غير موجود {v["src"]}')
t=0;last=[]
for c in S['scenes']:
    i=c['id']
    if abs(c['start']-t)>0.01: err.append(f'{i}: فجوة أو تداخل في التوقيت عند {c["start"]}')
    t=c['end']
    if c['end']-c['start']>6: err.append(f'{i}: المشهد أطول من 6 ثواني')
    used=[x[0] for x in c.get('cards',[])]
    for n in used:
        if n not in S['photos']: err.append(f'{i}: صورة غير معرفة {n}')
    if len(set(used))!=len(used): err.append(f'{i}: صورة مكررة داخل المشهد')
    if used and set(used)==set(last): err.append(f'{i}: نفس مجموعة صور المشهد السابق')
    last=used or last
    if c.get('video') and c['video'] not in S['videos']: err.append(f'{i}: فيديو غير معرف')
    for w in c.get('words',[])+c.get('strips',[]):
        if not c['start']<=w['at']<c['end']: err.append(f'{i}: توقيت "{w["text"]}" خارج المشهد')
        if len(w['text'])>45: err.append(f'{i}: نص طويل "{w["text"]}"')
        if not 150<=w['x']<=1770 or not 80<=w['y']<=940: err.append(f'{i}: "{w["text"]}" خارج المنطقة الآمنة')
if abs(t-S['duration'])>0.01: err.append('duration لا يساوي نهاية آخر مشهد')
print('\n'.join(err) if err else 'OK');sys.exit(bool(err))
