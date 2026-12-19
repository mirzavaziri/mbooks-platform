#!/usr/bin/env python3
"""make_portraits.py RAWDIR : RAWDIR/raw/<key>.img (downloaded from the source pages named in portraits.json, with meta.json: key -> file) and the pictures of the other books -> portraits/uni-<key>.jpg + portraits.json
Persons: 4:5, grey, at most 360x450, as in content/shomordaniha/portraits. Objects (crop None): colours kept, long side at most 480."""
import os,sys,json; sys.dont_write_bytecode=True
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]; C=H+'/..'; MQ=C+'/math-quotes/portraits/'; SH=C+'/shomordaniha/portraits/'; AK=C+'/amal-kon/portraits/'; BB=C+'/behtar-biamooz-en/pictures/'; OL=C+'/olympiad-tricks-en/pictures/'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in s)
PD='Public domain'; UP=('عکاس ناشناس','unknown photographer'); UA=('نقاش ناشناس','unknown artist'); UE=('طراح ناشناس','unknown engraver')
W=lambda u,y=None:(f'{u[0]} ({FA(y[0])})',f'{u[1]} ({y[1]})') if y else u
N=lambda a,y='':(a+(f' ({FA(y)})' if y else ''),a+(f' ({y})' if y else ''))
sh=lambda f:(SH+f,'keep')
# key: (source, crop = centre x, centre y, width | None = an object | 'keep' = ready made, (artist fa, artist en), licence)
P={
# of the other books, prepared and checked there
'polya':(SH+'polya.jpg','keep',N('ETH-Bibliothek Zürich, Portr_13887-19-AL'),PD),'halmos':(SH+'halmos.jpg','keep',N('George Bergman','1986'),'CC BY-SA 4.0'),
'ulam':(SH+'ulam.jpg','keep',('آزمایشگاه ملی Los Alamos (حدود ۱۹۴۵)','Los Alamos National Laboratory (about 1945)'),PD),'euler':(SH+'euler.jpg','keep',N('Jakob Emanuel Handmann','1753'),PD),
'gauss':(SH+'gauss.jpg','keep',N('Christian Albrecht Jensen','1840'),PD),'fermat':(SH+'fermat.jpg','keep',('نقاش ناشناس (قرن هفدهم)','unknown artist (17th century)'),PD),
'lucas':(SH+'lucas.jpg','keep',('عکاس ناشناس (قرن نوزدهم)','unknown photographer (19th century)'),PD),'mobius':(SH+'mobius.jpg','keep',('Adolf Neumann (گراوور)','Adolf Neumann (engraving)'),PD),
'pascal':(SH+'pascal.jpg','keep',('نقاش ناشناس (حدود ۱۶۹۰)، ورسای','unknown artist (about 1690), Versailles'),PD),'wittgenstein':(SH+'wittgenstein.jpg','keep',N('Moritz Nähr','1930'),PD),
'dirichlet':(SH+'dirichlet.jpg','keep',('نقاش ناشناس (پیش از ۱۸۵۹)','unknown artist (before 1859)'),PD),'erdos':(SH+'erdos.jpg','keep',N('Kmhkmh','1992'),'CC BY 3.0'),
'godel':(SH+'godel.jpg','keep',('عکاس ناشناس (حدود ۱۹۲۶)','unknown photographer (about 1926)'),PD),'cayley':(SH+'cayley.jpg','keep',('Herbert Barraud (پیش از ۱۸۸۳)','Herbert Barraud (before 1883)'),PD),
'catalan':(SH+'catalan.jpg','keep',('Émile Delperée (نقاشی، ۱۸۸۴)','Émile Delperée (painting, 1884)'),PD),
'lagrange':(AK+'lagrange.jpg','keep',UA,'CC0'),'hamilton':(AK+'hamilton.jpg','keep',UP,PD),'hilbert':(AK+'hilbert.jpg','keep',('عکاس ناشناس (پیش از ۱۹۱۲)','unknown photographer (before 1912)'),PD),
'sylvester':(AK+'sylvester.jpg','keep',UP,PD),'dalembert':(AK+'dalembert.jpg','keep',('از روی کار Maurice Quentin de La Tour','after Maurice Quentin de La Tour'),PD),
'lobachevsky':(AK+'lobachevsky.jpg','keep',N('Lev Kryukov','1839'),PD),'bell':(AK+'bell.jpg','keep',N('Carl Rudolph Gist','1931'),PD),'abel':(AK+'abel.jpg','keep',N('Johan Gørbitz'),PD),
'aristotle':(AK+'aristotle.jpg','keep',('نسخه‌ی رومی تندیس کار لوسیپوس','Roman copy of a statue by Lysippos'),PD),
'montmort':(BB+'bb-montmort.jpg','keep',('Alexis Simon Belle (حدود ۱۷۱۵)','Alexis Simon Belle (about 1715)'),PD),'wythoff':(BB+'bb-wythoff.jpg',(.5,.25,.5),N('Indisch Thee en Familiearchief'),PD),
# math-quotes
'peano':(MQ+'giuseppe-peano.jpg',(.5,.5,.85),W(UP,('حدود 1910','about 1910')),PD),'descartes':(MQ+'rene-descartes.jpg',(.5,.34,.52),('از روی کار Frans Hals (۱۶۴۹)','after Frans Hals (1649)'),PD),
'dedekind':(MQ+'richard-dedekind.jpg',(.55,.42,.8),W(UP,('دهه‌ی 1900','1900s')),PD),'leibniz':(MQ+'gottfried-wilhelm-leibniz.jpg',(.53,.36,.5),N('Christoph Bernhard Francke','1695'),PD),
'rota':(MQ+'gian-carlo-rota.jpg',(.62,.48,.62),N('Konrad Jacobs','1970'),'CC BY-SA 2.0 de'),'einstein':(MQ+'albert-einstein.jpg',(.5,.42,.78),N('Oren Jack Turner','1947'),PD),
'pythagoras':(MQ+'pythagoras.jpg',(.48,.38,.75),('سردیس رومی، عکاس ناشناس','Roman bust, unknown photographer'),PD),'hardy':(MQ+'g-h-hardy.jpg',(.47,.25,.42),W(UP,('حدود 1927','about 1927')),PD),
'lehmer':(MQ+'d-h-lehmer.jpg',(.5,.42,.8),N('George Bergman','1984'),'CC BY-SA 4.0'),'banach':(MQ+'stefan-banach.jpg',(.48,.46,.9),W(UP,('1945','1945')),PD),
'cantor':(MQ+'georg-cantor.jpg',(.5,.4,.75),W(UP,('حدود 1910','about 1910')),PD),'zermelo':(MQ+'ernst-zermelo.jpg',(.52,.45,.86),W(UP,('دهه‌ی 1900','1900s')),PD),
'jacobi':(MQ+'carl-gustav-jacob-jacobi.jpg',(.53,.4,.72),UA,PD),'kronecker':(MQ+'leopold-kronecker.jpg',(.55,.4,.75),W(UP,('1865','1865')),PD),
'landau':(MQ+'edmund-landau.jpg',(.55,.4,.72),UP,PD),'thom':(MQ+'rene-thom.jpg',(.46,.24,.45),N('Konrad Jacobs','1970'),'CC BY-SA 2.0 de'),
'dirac':(MQ+'paul-dirac.jpg',(.52,.45,.85),N('Nobel Foundation','1933'),PD),'smith':(MQ+'henry-john-stephen-smith.jpg',(.52,.38,.72),W(UP,('حدود 1860','about 1860')),PD),
'frege':(MQ+'gottlob-frege.jpg',(.5,.4,.72),W(UP,('حدود 1879','about 1879')),PD),'russell':(MQ+'bertrand-russell.jpg',(.46,.36,.72),N('Bassano Ltd','1936'),PD),
'plato':(MQ+'plato.jpg',(.5,.47,.95),('سردیس رومی، عکس از Marie-Lan Nguyen (۲۰۰۹)','Roman head, photograph by Marie-Lan Nguyen (2009)'),PD),
'anaxagoras':(MQ+'anaxagoras.jpg',(.5,.42,.8),('تصویر خیالی کار Eduard Lebiedzki (حدود ۱۸۸۸)','an imaginary portrait by Eduard Lebiedzki (about 1888)'),PD),
'viete':(MQ+'francois-viete.jpg',(.5,.42,.85),UE,PD),'khayyam':(MQ+'omar-khayyam.jpg',(.68,.2,.42),('تندیس، عکس از Alireza Javaheri (۲۰۱۱)','statue, photograph by Alireza Javaheri (2011)'),'CC BY 3.0'),
'euclid':(MQ+'euclid.jpg',(.55,.3,.42),('تصویر خیالی کار Jusepe de Ribera (حدود ۱۶۳۰)','an imaginary portrait by Jusepe de Ribera (about 1630)'),PD),
'renyi':(MQ+'alfred-renyi.jpg',(.6,.42,.55),N('Konrad Jacobs','1966'),'CC BY-SA 4.0'),
}
P.update(json.load(open(H+'/fetched.json')) if os.path.exists(H+'/fetched.json') else {})
import texts
USED=set(texts.GRAPHS[k][0] for k in texts.GRAPHS)
for b in texts.BOOKS.values():
    USED|=set(b.get('persons',{}).values())|{v[0] for n in('quotes','history','only_fa') for v in b.get(n,{}).values()}|{v for v in b.get('pic',{}).values() if v}|{v[3] for v in b.get('insert',[])}
NONE=sorted(USED-set(P))
if __name__=='__main__':
    meta=json.load(open(R+'/meta.json')); pool=json.load(open(R+'/pool.json')); src={}
    for x in json.load(open(SH+'portraits.json')): src[SH+x['file']]=x['source']
    for k,v in json.load(open(AK+'port.json')).items(): src[AK+k+'.jpg']='https://commons.wikimedia.org/wiki/'+(v.get('file') or v.get('title') or '').replace(' ','_')
    out={}; BBS={k:'https://commons.wikimedia.org/wiki/'+v for k,v in dict(euclid='',montmort='File:Remond_de_Montmort.jpg',wythoff='File:Willem_Wijthoff_(cropped).jpg',carroll='',rhind='').items() if v}
    print('no picture prepared for',NONE)
    if 'switchboard' in meta: meta['switchboard']['file']='File:Photograph of Women Working at a Bell System Telephone Switchboard - NARA - 1633445.jpg'  # the same photograph
    for k,(f,c,a,l) in P.items():
        if k not in USED: continue
        raw=f.startswith('raw'); p=f'{R}/{f}.img' if raw else f; to=f'{H}/portraits/uni-{k}.jpg'; im=Image.open(p)
        if im.mode in('RGBA','LA','P'): im=im.convert('RGBA'); b=Image.new('RGBA',im.size,'white'); b.alpha_composite(im); im=b
        im=ImageOps.exif_transpose(im).convert('RGB'); iw,ih=im.size
        if c is None or c=='box':
            im.thumbnail((480,480),Image.LANCZOS)
        elif c=='keep': im=ImageOps.grayscale(im)
        elif len(c)==4: im=im.crop((int(c[0]*iw),int(c[1]*ih),int(c[2]*iw),int(c[3]*ih))); im.thumbnail((480,480),Image.LANCZOS)
        else:
            cx,cy,w=c; cw=w*iw; ch=min(cw*1.25,ih); cw=ch/1.25; x,y=min(max(cx*iw-cw/2,0),iw-cw),min(max(cy*ih-ch/2,0),ih-ch)
            im=ImageOps.grayscale(im).crop((int(x),int(y),int(x+cw),int(y+ch))); t=min(360,max(220,int(cw))); im=ImageOps.autocontrast(im.resize((t,int(t*1.25)),Image.LANCZOS),cutoff=.3)
        im.save(to,quality=80,optimize=True,progressive=True)
        s=src.get(f) or BBS.get(k) or 'https://commons.wikimedia.org/wiki/'+((meta[k]['file'] if raw else pool.get(os.path.basename(f)[:-4],{}).get('file','')).replace(' ','_'))
        out['uni-'+k]=dict(file=f'uni-{k}.jpg',source=s,author=a[1],licence=l,credit_fa=f"ویکی‌مدیا کامنز، {a[0]}، {'مالکیت عمومی' if l==PD else l}",credit_en=f'Wikimedia Commons, {a[1]}, {l}')
    json.dump(out,open(H+'/portraits/portraits.json','w'),ensure_ascii=False,indent=1); print(len(out)); print([k for k,v in out.items() if v['source'].endswith('/wiki/')])
