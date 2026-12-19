import html,sys,base64,re
from apply import load,apply
from fixes import *
from new import NEW
L=load();N,_=apply(L);e=html.escape
fa=lambda s:str(s).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
pg=lambda i:fa(L[i]['page']-5)
F='/root/EducationMarket/mbooks/vendor/fonts/'
import os
fn=[f for f in os.listdir(F) if 'ekan' in f]; pick=lambda k:base64.b64encode(open(F+next(f for f in sorted(fn) if k in f),'rb').read()).decode()
def who(i): return e(N[i]['who_fa'] or 'اقلیدس')
def mark(s,subs):
    s=e(s)
    for x in subs:
        if x.strip(): s=s.replace(e(x),'<mark>'+e(x)+'</mark>',1)
    return s.replace('\n','<br>')
o=[]
n=0
def card(b):
    global n;n+=1;o.append(f'<div class=c><b class=n>{fa(n)}</b>{b}</div>')
o.append('<h2>۱. ترجمه‌هایی که معنی دیگری می‌دادند</h2><p>متن انگلیسی، ترجمه‌ی چاپ‌شده و ترجمه‌ی پیشنهادی کنار هم آمده است. قسمت تغییرکرده رنگی است.</p>')
for k,i,R,why in FIX:
    if k!='T':continue
    f=next((r[0] for r in R if r[0]=='fa'),'ctx_fa')
    card(f'<h3>{who(i)} <small>صفحه‌ی {pg(i)}</small></h3><p dir=ltr class=en>{e(L[i]["en"] if f=="fa" else L[i]["ctx_en"] or L[i]["source"])}</p><p class=o>{mark(L[i][f],[r[1] for r in R if r[0]==f])}</p><p class=w>{mark(N[i][f],[r[2] for r in R if r[0]==f])}</p>'+(f'<p class=y>{e(why)}</p>' if why else ''))
o.append('<h2>۲. نقل‌قول‌هایی که گوینده‌شان کس دیگری است</h2><p>پیشنهاد می‌کنم این‌ها مثل جمله‌ی لاگرانژ دوم حذف شوند.</p>')
for i,y in REMOVE.items(): card(f'<h3>{e(L[i]["who_fa"])} <small>صفحه‌ی {pg(i)}</small></h3><p dir=ltr class=en>{e(L[i]["en"])}</p><p>{e(L[i]["fa"])}</p><p class=y>{e(y)}</p>')
o.append('<h2>۳. نقل‌قول‌هایی که انتسابشان قطعی نیست</h2><p>پیشنهاد می‌کنم بمانند و یک یادداشت کوتاه کنارشان بیاید.</p>')
for i,y in NOTE.items(): card(f'<h3>{who(i)} <small>صفحه‌ی {pg(i)}</small></h3><p>{e(N[i]["fa"])}</p><p class=w>یادداشت: {e(y)}</p>')
o.append('<h2>۴. نام‌ها</h2>')
card('<p>'+'<br>'.join(f'{e(a)} ← <mark>{e(b)}</mark>' for a,b in NAMES)+'</p>')
o.append('<h2>۵. غلط‌های چاپی و نشانی منابع</h2>')
for k,i,R,why in FIX:
    if k!='M':continue
    card(f'<h3>{who(i)} <small>صفحه‌ی {pg(i)}</small></h3>'+''.join(f'<p class=r><bdi>{e(a.strip())}</bdi> ← <mark><bdi>{e(b.strip())}</bdi></mark></p>' for f,a,b in R)+(f'<p class=y>{e(why)}</p>' if why else ''))
o.append('<h2>۶. نقل‌قول‌های تازه</h2><p>این افراد در کتاب نیستند. متن هر جمله را با منبعش مقایسه کرده‌ام.</p>')
for q in NEW: card(f'<h3>{e(q["who_fa"])}</h3><p dir=ltr class=en><b>{e(q["who_en"])}</b>: {e(q["en"])}</p><p>{e(q["fa"])}</p><p dir=ltr class="en s">{e(q["source"].replace("*",""))}</p>')
h=f'''<!doctype html><html lang=fa dir=rtl><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1"><title>پیشنهادهای اصلاح نقل‌قول‌های ریاضی</title><style>@font-face{{font-family:Y;src:url(data:font/woff2;base64,{pick("Reg")})}}body{{font:17px/1.9 Y,sans-serif;max-width:46rem;margin:auto;padding:1rem;color:#1c2438;background:#f8f8f6}}.c{{background:#fff;border-radius:10px;padding:.7rem 1rem;margin:.8rem 0;border:1px solid #dde3df}}h3{{margin:0;font-size:1rem;display:inline}}small{{color:#667;font-weight:400}}p{{margin:.35rem 0}}.en{{text-align:left;color:#445;font-size:.93em}}.o{{color:#8a3b2c}}.o mark{{background:#f7dcd5;color:inherit}}.w{{color:#1d5a3c}}mark{{background:#d5efdf;color:inherit}}.y{{font-size:.9em;color:#667}}.n{{color:#a86a1c;margin-inline-end:.5rem}}</style><h1>پیشنهادهای اصلاح کتاب «نقل‌قول‌های ریاضی»</h1><p>هر پیشنهاد شماره دارد. کافی است شماره‌ی آن‌هایی را که نمی‌پسندید بگویید.</p>{"".join(o)}</html>'''
h=re.sub(r'\$([^$<]{1,40})\$',lambda m:'<bdi>'+m[1].replace('^{','<sup>').replace('}','</sup>')+'</bdi>' if '{' in m[1] else '<bdi>'+m[1]+'</bdi>',h)
open(sys.argv[1],'w').write(h);print(n,{k:sum(x[0]==k for x in FIX) for k in 'TM'},len(REMOVE),len(NOTE),len(NEW),len(h))
