#!/usr/bin/env python3
"""copies the portraits this book uses (already 4:5, grey, 360x450, from content/shomordaniha/portraits or cropped from content/math-quotes/portraits) and writes people.json (picture, credit line, years, Latin name, link) for post_export.py"""
import os,json,shutil
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../../shomordaniha/portraits/'; Q=D+'/../../math-quotes/portraits/'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
yr=lambda y:'زاده‌ی '+FA(y[0]) if y[1] is None else FA(y[0])+'–'+FA(y[1])
# file: Persian name as written in the book, Latin name, years, Wikipedia page
OLD={'polya':('جورج پولیا','George Pólya',(1887,1985),'George_Pólya'),
'ulam':('استانیسلاو اولام','Stanisław Ulam',(1909,1984),'Stanislaw_Ulam'),
'halmos':('پال هالموس','Paul Halmos',(1916,2006),'Paul_Halmos')}
cr={x['file'][:-4]:x['credit_fa'] for x in json.load(open(S+'portraits.json'))}; out={}
for k,(fa,la,y,wp) in OLD.items(): shutil.copy(S+k+'.jpg',D); out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=cr[k])
qc=json.load(open(Q+'people.json'))
NEW={'riemann':('برنهارد ریمان','Bernhard Riemann',(1826,1866),'Bernhard_Riemann','bernhard-riemann'),
'renyi':('آلفرد رنی','Alfréd Rényi',(1921,1970),'Alfréd_Rényi','alfred-renyi')}
for k,(fa,la,y,wp,src) in NEW.items():
    im=Image.open(Q+src+'.jpg'); w,h=im.size; ch=min(h,round(w*5/4)); cw=round(ch*4/5); x0=(w-cw)//2; y0=min(10,h-ch)
    im.crop((x0,y0,x0+cw,y0+ch)).convert('L').resize((360,450),Image.LANCZOS).save(D+'/'+k+'.jpg',quality=88)
    qk=[q for q,v in qc.items() if v.get('image')==src]; assert len(qk)==1,(src,qk)
    out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=qc[qk[0]]['credit'])
json.dump(out,open(D+'/people.json','w'),ensure_ascii=False,indent=1); print(len(out),'people')
