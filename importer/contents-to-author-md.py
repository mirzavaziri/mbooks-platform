#!/usr/bin/env python3
"""Author-md (docs/author-guide.md ::: markup) for the logic book and the glossary, from the bazaar seeder data."""
import json, os, re, sys
from PIL import Image
D='/root/EducationMarket/backend/database/seeders/data'
W='/root/review-s1/contents-move'
FA=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def fa(n): return str(n).translate(FA)

# ---------- logic ----------
L=json.load(open(f'{D}/logicbook_puzzles.json'))
out=[]
for c in L:
    n=c['chapter_number']
    out.append(f"# {c['title']}\n")
    intro=(c.get('intro_text') or '').strip()
    if n==0: intro=intro.split('\nفهرست')[0].strip()
    intro=intro.replace('1392','۱۳۹۲')
    if intro:
        if c['puzzles']:
            out.append(f"## {fa(n)}.۰ سرآغاز\n")
            for q in intro.split('\n'):
                q=q.strip()
                if not q: continue
                who,_,txt=q.partition(':')
                out.append(f"::: حاشیه-نقل‌قول\n{txt.strip()}\nگوینده: {who.strip()}\n:::\n" if txt else q+'\n')
        else:
            out.append(f"## {fa(n)}.۱ {c['title']}\n")
            out.append(intro+'\n')
    for i,p in enumerate(c['puzzles'],1):
        out.append(f"## {fa(n)}.{fa(i)} معمای {fa(i)}\n")
        ans=re.sub(r'^\s*حل\s*[.:]\s*','',p['answer'].strip())
        out.append(f"::: تمرین\n{p['statement'].strip()}\n--- پاسخ\n{ans}\n:::\n")
open(f'{W}/logic/logic.author.md','w').write('\n'.join(out))

# ---------- glossary ----------
G=sorted(json.load(open(f'{D}/glossary_terms.json')),key=lambda t:t['order_index'])
os.makedirs(f'{W}/glossary/figures',exist_ok=True)
out=[];letters=[]
for t in G:
    if t['letter'] not in letters: letters.append(t['letter'])
ci={l:i+1 for i,l in enumerate(letters)}
cur=None;k=0
out.append("# درباره‌ی این دانش‌نامه\n\n## ۰.۱ درباره‌ی این دانش‌نامه\n\nدر این دانش‌نامه‌ی تصویری "+fa(len(G))+" واژه‌ی ریاضی به ترتیب الفبای فارسی آمده است. کنار هر واژه یک تصویر و توضیحی ساده هست تا بچه‌های دبستانی معنای آن را با زبان خودشان بفهمند.\n")
for t in G:
    if t['letter']!=cur:
        cur=t['letter'];k=0;out.append(f"# {cur}\n")
    k+=1
    base='gl-'+t['slug']
    src=f"{D}/glossary_images/{t['image_filename']}"
    dst=f"{W}/glossary/figures/{base}.jpg"
    if os.path.exists(src) and not os.path.exists(dst):
        im=Image.open(src)
        if im.mode in('RGBA','LA','P'):
            im=im.convert('RGBA');bg=Image.new('RGB',im.size,'white');bg.paste(im,mask=im.split()[-1]);im=bg
        im=im.convert('RGB');im.thumbnail((800,800));im.save(dst,'JPEG',quality=82,optimize=True)
    elif not os.path.exists(src): sys.stderr.write('missing image '+src+'\n')
    out.append(f"## {fa(ci[cur])}.{fa(k)} {t['term_fa']}\n")
    out.append(f"::: شکل\nپرونده: {base}.jpg\n{t['term_fa']} ({t['term_en']})\n:::\n")
    out.append(t['description'].strip()+'\n')
open(f'{W}/glossary/glossary.author.md','w').write('\n'.join(out))
print('logic chapters',len(L),'puzzles',sum(len(c['puzzles']) for c in L),'| glossary terms',len(G),'letters',len(letters))
