#!/usr/bin/env python3
"""build.py DUMPDIR : DUMPDIR/load.py (books() of the production dump) + portraits/portraits.json + texts.py -> <slug>/patch.json for every textbook
A block is named by its id in the Persian edition; the English block is the one at the same place (the ids differ by a few)."""
import sys,os,json,re; sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[sys.argv[1],H]
from load import books
from texts import *
B=books(); PIC=json.load(open(H+'/portraits/portraits.json')); LOG=[]
DIG=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c in '0123456789' else c for c in s)
def yfa(y):
    if y.startswith('born '): return 'زاده‌ی '+DIG(y[5:])
    return DIG(y.replace('c. ','حدود ').replace(' BC',' پ.م.').replace(' AD',' م.'))
def pair(fa,en):
    """fa id -> en id, by place; None when the block has no partner"""
    by=lambda b:{s['id']:sorted([x for x in b['blocks'] if x['section']==s['id']],key=lambda x:x['order']) for s in b['sections']}
    F,E=by(B[fa]),by(B[en]); out={}; es=[s['id'] for s in B[en]['sections']]; num=lambda b:{s['num']:s['id'] for s in b['sections'] if s['num']}
    NF,NE=num(B[fa]),num(B[en]); tr={v:NE.get(k) for k,v in NF.items()}
    for s,l in F.items():
        m=E.get(tr.get(s) or s) or []
        if [x['type'] for x in l]==[x['type'] for x in m]: out.update({x['id']:y['id'] for x,y in zip(l,m)})
        else:
            for t in('person','quote','history'):
                a,b=[x for x in l if x['type']==t],[x for x in m if x['type']==t]
                if len(a)==len(b): out.update({x['id']:y['id'] for x,y in zip(a,b)})
    return out
class Book:
    def __init__(s,slug,lang):
        s.slug,s.lang=slug,lang; s.f={x['id']:x for x in B[slug]['blocks']}; s.P=dict(slug=slug,replace=[],set=[],insert=[],pictures=[],settings={}); s.new={}
        s.have={(a['filename'] or '') for a in B[slug]['assets'] or [] if not a.get('deleted_at')}; s.ids={a['id'] for a in B[slug]['assets'] or [] if not a.get('deleted_at')}
    def there(s,im):
        n=(im or '').replace('local:',''); return bool(n) and (n in s.have or n in s.P['pictures'] or n in s.ids or n in{h.rsplit('.',1)[0] for h in s.have} or any(h.rsplit('.',1)[0].lower()==n.lower() for h in s.have))
    def set(s,i,k,v):
        cur=s.f[i]['fields'].get(k)
        if v is None or cur==v: return
        s.P['set'].append(dict(id=i,field=k,value=v,was=cur)); s.new.setdefault(i,{})[k]=v
    def pic(s,i,key,subject=None):
        p=PIC['uni-'+key]; old=s.f.get(i,{}).get('fields',{}).get('image')
        c=p['credit_'+s.lang]; c=(subject+'. '+c) if subject else c
        # a picture that this book already has under the name in shomordaniha/portraits
        own=key+'.jpg' if s.slug.startswith('shomordaniha') and key+'.jpg' in s.have else None
        f='local:'+own if own else f'local:uni-{key}.jpg'
        if not own and p['file'] not in s.P['pictures']: s.P['pictures'].append(p['file'])
        return f,c
    def image(s,i,key,subject=None):
        f,c=s.pic(i,key,subject); s.set(i,'image',f); s.set(i,'credit',c)
    def cut(s,i,field,old,new=''):
        n=s.f[i]['fields'][field].count(old); assert n==1,(s.slug,i,n,old); s.P['replace'].append(dict(id=i,field=field,old=old,new=new,times=1)); s.new.setdefault(i,{})[field]=s.f[i]['fields'][field].replace(old,new)
    def insert(s,after,id,type,fields):
        assert after in s.f and id not in s.f; s.P['insert'].append(dict(after=after,id=id,type=type,fields=fields)); s.new[id]=dict(fields,__sec=s.f[after]['section'],__type=type)
    def setting(s,**k):
        for a,v in k.items():
            if B[s.slug]['data'].get(a)!=v: s.P['settings'][a]=v
    def done(s):
        seen={}; ref=set()
        for x in list(s.f.values())+[dict(id=i,section=v['__sec'],type=v['__type'],fields={}) for i,v in s.new.items() if '__sec' in v]:
            f={**x['fields'],**s.new.get(x['id'],{})}
            if x['type'] not in('person','history','quote'): continue
            im=f.get('image')
            if im:
                k=(x['section'],im)
                if k in seen: LOG.append(f'REPEAT {s.slug} {k} {seen[k]} {x["id"]}')
                seen[k]=x['id']
                if not s.there(im): LOG.append(f'MISSING FILE {s.slug} {x["id"]} {im}')
            if s.lang=='fa' and (x['id'] in s.new):
                for k in('years','credit','name','bio','body','author'):
                    t=re.sub(r'\$[^$]*\$|CC BY[^،]*|CC0|Portr_\S+|Bild \S+|Cmichel67|\]\{[^}]*\}|YBC 7289|Plimpton 322','',str(s.new[x['id']].get(k) or ''))
                    if re.search('[0-9]',t): LOG.append(f'LATIN DIGIT {s.slug} {x["id"]} {k}: {t[:90]}')
            if x['type'] in('person','quote','history'): s.stat=getattr(s,'stat',{}); a=s.stat.setdefault(x['type'],[0,0,0]); a[0]+=1; a[1]+=s.there(x['fields'].get('image')); a[2]+=s.there(im); 
            if not im and not(x['type']=='quote' and not f.get('author')): LOG.append(f'NO PICTURE {s.slug} {x["type"]} {x["section"]} {x["id"]} {f.get("name") or f.get("author") or (f.get("body") or "")[:50]}')
            if im and not f.get('credit') and not s.slug.startswith('lmsl'): LOG.append(f'NO CREDIT {s.slug} {x["type"]} {x["id"]} {f.get("name") or f.get("author") or ""} {im}')
        os.makedirs(f'{H}/{s.slug}',exist_ok=True); P={k:v for k,v in s.P.items() if v or k=='slug'}
        json.dump(P,open(f'{H}/{s.slug}/patch.json','w'),ensure_ascii=False,indent=1)
        print(s.slug,{k:(len(v) if k!='settings' else list(v)) for k,v in P.items() if k!='slug'},'notes, with picture before, after:',s.stat)
for fa,en in PAIRS:
    f=Book(fa,'fa'); e=Book(en,'en'); M=pair(fa,en); D=BOOKS[fa]
    for i,key in D.get('persons',{}).items():
        latin,wiki=WHO[key][:2]; x=f.f[i]['fields']; url='https://en.wikipedia.org/wiki/'+wiki.replace(' ','_')
        for b,j in((f,i),(e,M[i])):
            y=b.f[j]['fields']
            if not y.get('url'): b.set(j,'url',url)
            if b is f and not y.get('latin'): b.set(j,'latin',latin)
            k=D.get('pic',{}).get(i,key)
            if k and not (y.get('image') and y.get('credit')) and 'uni-'+k in PIC: b.image(j,k)
    for i,(nfa,yfa_,bfa,ben) in D.get('bios',{}).items():
        for b,j,n,y,t in((f,i,nfa,yfa(yfa_),bfa),(e,M[i],None,yfa_,ben)): b.set(j,'name',n); b.set(j,'years',y); b.set(j,'bio',t)
    for i,(key,nfa) in D.get('quotes',{}).items():
        k=D.get('pic',{}).get(i,key); y=YEARS[key]
        for b,j in((f,i),(e,M[i])):
            q=b.f[j]['fields']
            if not(q.get('image') and q.get('credit')) and k and 'uni-'+k in PIC: b.image(j,k)
            b.set(j,'years',yfa(y)+(' میلادی' if key=='hafez' else '') if b is f else (q.get('years') if q.get('years') and not re.search('[A-Z]..',q['years']) and fa!='logic-sets-numbers-fa' else y))
        if nfa: f.set(i,'author',nfa)
    for i,(key,sfa,sen) in D.get('history',{}).items():
        if 'uni-'+key not in PIC: LOG.append(f'NOT FETCHED {fa} {i} {key}'); continue
        f.image(i,key,sfa); e.image(M[i],key,sen)
    for i,(sfa,sen) in D.get('credit',{}).items():  # the picture is there, its credit stood in the text
        for b,j,(old,c) in((f,i,sfa),(e,M[i],sen)): 
            if old: b.cut(j,'body',old)
            b.set(j,'credit',c)
    for i in D.get('moved',{}):  # the credit stood as the last line of the text
        for b,j in((f,i),(e,M[i])):
            m=re.search(r'\n\n\*(?:تصویر|Picture): (.*?)\.?\*$',b.f[j]['fields']['body'])
            if m: b.cut(j,'body',m.group(0)); b.set(j,'credit',m.group(1))
    for i,(key,sfa) in D.get('only_fa',{}).items(): f.image(i,key,sfa)
    for i,k,a,b_ in D.get('text',[]):
        if a: f.cut(i,k,*a)
        if b_: e.cut(M[i],k,*b_)
    for i,v,w in D.get('value',[]):
        for k,t in v.items(): f.set(i,k,t)
        for k,t in w.items(): e.set(M[i],k,t)
    for after,id,type,key,ffa,fen in D.get('insert',[]):
        for b,j,t in((f,after,ffa),(e,M[after],fen)):
            t=dict(t); s=t.pop('subject',None)
            if 'uni-'+key in PIC: t['image'],t['credit']=b.pic(None,key,s)
            else: LOG.append(f'NOT FETCHED {fa} {id} {key}')
            if type=='person': t['url']='https://en.wikipedia.org/wiki/'+WHO[key][1].replace(' ','_'); b is f and t.update(latin=WHO[key][0])
            b.insert(j,id,type,t)
    f.setting(align='justify'); e.setting(align='justify')
    if D.get('desc') and not B[fa]['data'].get('description'): f.setting(description=D['desc'])
    f.done(); e.done()
g=Book('counting-in-graphs','en')
for i,(key,s) in GRAPHS.items():
    if 'uni-'+key not in PIC: LOG.append(f'NOT FETCHED counting-in-graphs {i} {key}'); continue
    assert not g.there(g.f[i]['fields'].get('image')),i; g.image(i,key,s)
g.done()
print('\n'.join(LOG)); open(sys.argv[1]+'/report.txt','w').write('\n'.join(LOG))
