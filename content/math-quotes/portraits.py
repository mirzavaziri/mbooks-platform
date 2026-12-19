"""portraits.py PORTDIR: free portraits -> portraits/<key>.jpg (grey, small) + people.json"""
import json,os,sys,re,unicodedata
from PIL import Image,ImageOps
S=sys.argv[1]; P=json.load(open(S+'/port.json')); D=os.path.dirname(os.path.abspath(__file__))+'/portraits'; os.makedirs(D,exist_ok=True); out={}
BAD=set(json.load(open(D+'/bad.json'))) if os.path.exists(D+'/bad.json') else set()
CROP={'l-e-j-brouwer':(.5,0,1,1),'alfréd-rényi':(.5,0,1,1)}
LIC={'Public domain':'مالکیت عمومی','CC0':'CC0'}
for n,r in P.items():
    e={'url':'https://en.wikipedia.org/wiki/'+r['title'].replace(' ','_')}; f=S+'/raw/'+r.get('key','-')
    if r.get('missing'): continue
    if r.get('lic') and os.path.exists(f) and r['key'] not in BAD and 'fair' not in r['lic'].lower():
        im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); w,h=im.size
        if h>1.5*w: im=im.crop((0,0,w,int(1.4*w)))
        if r['key'] in CROP: a,b,c,d_=CROP[r['key']]; w,h=im.size; im=im.crop((int(a*w),int(b*h),int(c*w),int(d_*h)))
        key=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',r['key'].replace('ł','l')).encode('ascii','ignore').decode())
        im.thumbnail((360,480)); im.save(f"{D}/{key}.jpg",quality=82)
        a=re.sub(r'Unknown author.*','',r['artist']).strip(); e.update(image=key,credit='ویکی‌مدیا کامنز، '+(a[:70]+'، ' if a else '')+LIC.get(r['lic'],r['lic']))
    out[n]=e
json.dump(out,open(D+'/people.json','w'),ensure_ascii=False,indent=1); print(len(out),sum('image' in e for e in out.values()))
