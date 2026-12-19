"""build.py OUT [--plain]: the book as import-ready JSON. --plain leaves out the proposed corrections, notes and new quotations."""
import sys,json,os,re,shutil
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0,D)
from apply import load,apply
from fixes import REMOVE,NOTE
from new import NEW
OUT=sys.argv[1]; plain='--plain' in sys.argv
L=load(); 
if not plain: L,bad=apply(L); assert not bad,bad
P=json.load(open('portraits/people.json')) if os.path.exists('portraits/people.json') else {}
fa=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'); la=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
iso=lambda s:'\u2066'+s+'\u2069' if s else s
def math(s): return re.sub(r'\$[^$]+\$',lambda m:m[0].translate(la),s)
for i,q in enumerate(L): q['i']=i; q['note']='' if plain else NOTE.get(i,''); q['rm']=not plain and i in REMOVE
for q in L:
    if not q['who_en']: q['who_en'],q['who_fa'],q['anon']='Euclid of Alexandria','اقلیدس',True; q['life_en']='Born: about 325 BC; Died: about 265 BC in Alexandria, Egypt.'; q['notes']=[]
def last(n):
    n=re.sub(r'\s*\(.*?\)|,.*','',n); w=n.split()
    for x in('von Neumann','von Kármán'): 
        if n.endswith(x): return x.split()[-1]
    return w[-1]
groups=[]
for q in L:
    if q['rm']: continue
    if groups and groups[-1]['fa']==q['who_fa']: groups[-1]['q'].append(q)
    else: groups.append({'fa':q['who_fa'],'q':[q]})
L2=lambda g:(g['q'][0]['letter'])
LET={'Arago':'A'}
for g in groups:
    n=g['q'][0]['who_en']; k=last(n)
    sp={'John von Neumann':'V',"Jean Le Rond d'Alembert":'D','Augustus De Morgan':'D','Anaxagoras of Clazomenae':'A','Archimedes of Syracuse':'A','Democritus of Abdera':'D','Euclid of Alexandria':'E','William of Ockham':'O','Nicomachus of Gerasa':'N','Proclus Diadochus':'P','Pythagoras of Samos':'P','Saint Albertus Magnus':'A','William Thomson (Lord Kelvin)':'T','Gottfried Wilhelm von Leibniz':'L','Galileo Galilei':'G','Leonhard Euler':'E'}
    g['L']=sp.get(n,{'É':'E'}.get(k[0],k[0])).upper(); g['k']=k
KEYS={'Neumann':'Von','Alexandria':'Euclid','Clazomenae':'Anaxagoras','Syracuse':'Archimedes','Abdera':'Democritus','Ockham':'Ockham','Gerasa':'Nicomachus','Diadochus':'Proclus','Samos':'Pythagoras','Magnus':'Albertus',"d'Alembert":'DAlembert','Morgan':'DeMorgan'}
if not plain:
    for n in NEW:
        q=dict(ctx_en='',ctx_fa='',notes=[],note='',i='n',new=True); q.update(n); k={'Lovelace':'Lovelace'}.get(n['who_fa'],n['who_en'].split()[-1]); k='Lovelace' if 'Lovelace' in n['who_en'] else k
        g={'fa':n['who_fa'],'q':[q],'L':k[0],'k':k}
        at=next((j for j,h in enumerate(groups) if (h['L'],KEYS.get(h['k'],h['k']).lower())>(g['L'],k.lower())),len(groups)); groups.insert(at,g)
seq=[g['L'] for g in groups]; assert seq==sorted(seq),[(a,g['fa']) for a,b,g in zip(seq,seq[1:],groups) if a>b]
shutil.rmtree(OUT,ignore_errors=True)
for d in('sections','blocks','settings'): os.makedirs(f'{OUT}/{d}')
nb=0; ns=0
def sec(id,ch,title,num):
    global ns; ns+=1
    json.dump(dict(id=id,chapter=ch,title=title,num=num,order=ns*10,status='draft',notes=''),open(f'{OUT}/sections/{id}.json','w'),ensure_ascii=False,indent=1)
def blk(s,t,**f):
    global nb; nb+=1
    json.dump(dict(id=f'q{nb:04d}',section=s,type=t,order=nb*10,fields=f),open(f'{OUT}/blocks/q{nb:04d}.json','w'),ensure_ascii=False,indent=1)
front=open('front.txt').read().split('**مقدمه**'); sec('s-0','مقدمه','مقدمه',None)
ded=[l.strip('* \n') for l in front[0].split('**تقدیم به**')[1].split('\n\n') if l.strip('* \n')]
blk('s-0','paragraph',text='**تقدیم به '+' '.join(ded)+'**')
for p in front[1].strip().split('\n\n'): blk('s-0','paragraph',text=p.strip())
letters=sorted({g['L'] for g in groups}); c=0; cur=''; seen=set()
for g in groups:
    if g['L']!=cur: cur=g['L']; c+=1; m=0
    m+=1; sid=f's{c}-{m}'; q0=g['q'][0]; en=q0['who_en']
    sec(sid,'حرف '+cur,g['fa'],f'{c}.{m}')
    p=P.get(en); life=q0['life_en']; f=dict(name=g['fa'],latin=re.sub(r' \(.*\)$','',en),bio=iso(life))
    if p: f.update(url=p['url'],**({'image':'local:'+p['image'],'credit':p['credit']} if p.get('image') else {}))
    blk(sid,'person',**f)
    for j,q in enumerate(g['q'],1):
        en_t=q['en'].replace('\n\n','\n'); ctx=f" [{q['ctx_en']}]" if q['ctx_en'] else ''; src=math(q['source'])
        ls=en_t.split('\n'); body=('<br>'.join(ls))
        aid='quo-'+re.sub('[^a-z]','',g['k'].lower().replace("é",'e'))+f'-{j}'
        while aid in seen: aid+='b'
        seen.add(aid)
        head='' if q.get('anon') else f"**{re.sub(r' \(Yitz.*','',q['who_en'])}**{ctx}: "
        notes=[iso(x) for x in [src] if x]+[iso(n['text']) if re.match(r'^[\x00-\u024f“”’–…]+$',n['text']) else n['text'] for n in q['notes']]
        marks=''.join(f'⟦fn:{k+1}⟧' for k in range(len(notes)))
        blk(sid,'paragraph',ltr=True,anchor=aid,text=head+math(body))
        cf=f" [{q['ctx_fa']}]" if q['ctx_fa'] else ''; fh='' if q.get('anon') else f"**{g['fa']}**{cf}: "
        ft=math(q['fa']).replace('\n','<br>')
        if not plain: ft=re.sub('”([^“”]*)“',r'«\1»',ft)
        blk(sid,'paragraph',text=fh+ft+(f" (ویراستار: {q['note']})" if q['note'] else '')+marks,**({'notes':notes} if notes else {}))
json.dump(dict(title='نقل‌قول‌های ریاضی',subtitle='Mathematics Quotes',authors=['کیمیا نارنجانی','مجید میرزاوزیری'],lang='fa',direction='rtl',align='justify',open=True,description='نقل‌قول‌های ریاضی، گردآوری و ترجمه‌ی کیمیا نارنجانی و مجید میرزاوزیری: ۴۲۵ نقل‌قول از ۱۵۱ ریاضی‌دان، دانشمند و فیلسوف به انگلیسی و فارسی، همراه با منبع‌ها.',glossary=[]),open(f'{OUT}/settings/book.json','w'),ensure_ascii=False,indent=1)
print('people',len(groups),'quotes',sum(len(g['q']) for g in groups),'blocks',nb,'letters',''.join(letters),'portraits',sum(1 for g in groups if P.get(g['q'][0]['who_en'],{}).get('image')))
