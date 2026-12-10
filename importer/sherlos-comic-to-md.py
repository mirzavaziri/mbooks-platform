#!/usr/bin/env python3
"""Sherlos comic (bazaar content 5, prod captions) → content/sherlos-comic-fa (book-md-to-export.py layout).
Import it as --type textbook-fa (not fiction-fa): a fiction page draws pictures at a third of the
column, too small to read the lettered panels."""
import json, os, re
from PIL import Image
FA=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
E_=json.load(open('/root/review-s1/contents-move/sherlos-prod.json'))
C='/root/mbooks-platform/content/sherlos-comic-fa'
SRC='/root/EducationMarket/backend/database/seeders/data/sherlos_images'
# panels whose empty caption strips/bubbles now carry their text (lettering/letter.py):
# the figure uses the lettered image, its alt holds the whole text, and the text is not
# repeated as paragraphs under it
LET={p['anchor']:p for p in json.load(open(C+'/lettering/spec.json'))}
md=['[یادداشت برای بارگذاری‌کننده، منتشر نشود]','کمیک «ماجراهای شرلوز هلمک»، از بخش محتواهای بازار (متن گفت‌وگوها همان متن بازبینی‌شده‌ی سایت است). شناسه‌ها scm-EE-PPx.','[پایان یادداشت]','']
fig=[];comicmap={}
for e in E_:
    ee='%02d'%e['order_index']
    anchor=e['book_url'].split('#')[1]
    comicmap[anchor]='scm-%s-00'%ee
    md.append('## '+e['title']); md.append('')
    md.append('⟦scm-%s-00⟧*ایده‌ی ریاضی: %s*⟦/⟧'%(ee,e['math_idea'] or ''))
    md.append('')
    for pi,p in enumerate(e['panels'],1):
        name='scm-%s-p%d.jpg'%(ee,pi)
        dst=C+'/figures/'+name
        if not os.path.exists(dst):
            im=Image.open(SRC+'/'+os.path.basename(p['image_path'])).convert('RGB');im.thumbnail((1000,1000));im.save(dst,'JPEG',quality=82,optimize=True)
        caps=p.get('captions') or []
        if not caps: caps=[{'type':'narration','text':'…'}]
        aid0='scm-%s-%02da'%(ee,pi)
        if aid0 in LET:
            assert [re.sub(r'\s+',' ',c['text']).strip() for c in caps]==[c['text'] for c in LET[aid0]['captions']], aid0
            alt='تصویر %s از «%s»: '%(str(pi).translate(FA),e['title'])+' '.join((c['speaker']+': ' if c['speaker'] else '')+c['text'] for c in LET[aid0]['captions'])
            fig.append('%s\tfigures/%s\t%s'%(aid0,LET[aid0]['out'],alt))
            md.append('⟦%s⟧⟦/⟧'%aid0); md.append('')
            continue
        for ci,c in enumerate(caps):
            aid='scm-%s-%02d%s'%(ee,pi,'abcdefgh'[ci])
            if ci==0:
                alt='تصویر %s از «%s»'%(str(pi).translate(FA),e['title'])
                fig.append('%s\tfigures/%s\t%s'%(aid,name,alt))
            t=re.sub(r'\s+',' ',c['text']).strip()
            if c['type']=='dialogue' and c.get('speaker'): t='**%s:** %s'%(c['speaker'],t)
            elif c['type']=='narration': t='*%s*'%t
            md.append('⟦%s⟧%s⟦/⟧'%(aid,t)); md.append('')
    md.append('⟦scm-%s-99⟧*[داستان کامل این پرونده در کتاب](%s)* · *[This case in English](https://mbooks.arith.land/sherlos-en/#%s)*⟦/⟧'%(ee,e['book_url'],anchor)); md.append('')
open(C+'/sherlos-comic-fa-mbooks.md','w').write('\n'.join(md))
open(C+'/figures.tsv','w').write('\n'.join(fig)+'\n')
json.dump({'title':'ماجراهای شرلوز هلمک، کمیک','subtitle':'به همراه دکتر وان جاتسون','authors':['مجید میرزاوزیری'],
 'description':'کمیک ماجراهای شرلوز هلمک به همراه دکتر وان جاتسون: هشت قسمت مصور از پرونده‌های معمایی ریاضی، نوشته‌ی مجید میرزاوزیری. خواندن آن رایگان است.',
 'lang':'fa','direction':'rtl','open':True,'_figures':'figures.tsv','_cover':'cover/sherlos-comic-fa-cover-v1.jpg','cover':'sherlos-comic-fa-cover-v1','coverInPage':True},open(C+'/settings.json','w'),ensure_ascii=False,indent=1)
json.dump(comicmap,open(C+'/comic-map.json','w'),ensure_ascii=False,indent=1)
print(len(fig),'panels',comicmap)
