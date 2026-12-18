#!/usr/bin/env python3
"""crops the originals in raw/ to 4:5, grey, 360x450, as in content/shomordaniha/portraits, and writes people.json (picture, credit line, years, Latin name, link) for build.py"""
import os,json,shutil
from PIL import Image,ImageOps
D=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(D+'/port.json')); S=D+'/../../shomordaniha/portraits/'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
# key: crop (centre x, y, width), Persian name, Latin name, years, page, artist for the credit line
N={'galois':((.5,.42,.9),'اواریست گالوا','Évariste Galois',(1811,1832),'Évariste_Galois','نقاش ناشناس، حدود ۱۸۲۶'),
'abel':((.48,.38,.78),'نیلس هنریک آبل','Niels Henrik Abel',(1802,1829),'Niels_Henrik_Abel','Johan Gørbitz'),
'lagrange':((.44,.38,.66),'ژوزف لویی لاگرانژ','Joseph-Louis Lagrange',(1736,1813),'Joseph-Louis_Lagrange','نگارگر ناشناس'),
'cauchy':((.52,.38,.68),'اوگوستن لویی کوشی','Augustin-Louis Cauchy',(1789,1857),'Augustin-Louis_Cauchy','Jean Roller، حدود ۱۸۴۰'),
'hamilton':((.53,.42,.66),'ویلیام روان همیلتون','William Rowan Hamilton',(1805,1865),'William_Rowan_Hamilton','عکاس ناشناس'),
'conway':((.58,.5,.78),'جان هورتون کانوی','John Horton Conway',(1937,2020),'John_Horton_Conway','Thane Plambeck، ۲۰۰۵'),
'noether':((.51,.23,.5),'امی نوتر','Emmy Noether',(1882,1935),'Emmy_Noether','عکاس ناشناس، پیش از ۱۹۱۰'),
'escher':((.56,.48,.86),'ماوریتس کورنلیس اشر','M. C. Escher',(1898,1972),'M._C._Escher','Hans Peters، Anefo، ۱۹۷۱'),
'rubik':((.54,.25,.44),'ارنو روبیک','Ernő Rubik',(1944,None),'Ernő_Rubik','Babak Mansouri، ۲۰۱۴'),
'loyd':((.52,.36,.78),'سم لوید','Sam Loyd',(1841,1911),'Sam_Loyd','عکاس ناشناس'),
'hilbert':((.52,.42,.82),'داوید هیلبرت','David Hilbert',(1862,1943),'David_Hilbert','عکاس ناشناس، پیش از ۱۹۱۲'),
'sylvester':((.52,.36,.8),'جیمز جوزف سیلوستر','James Joseph Sylvester',(1814,1897),'James_Joseph_Sylvester','عکاس ناشناس'),
'dalembert':((.5,.32,.62),'ژان لو رون دالامبر',"Jean le Rond d'Alembert",(1717,1783),"Jean_le_Rond_d'Alembert",'از روی کار Maurice Quentin de La Tour'),
'lobachevsky':((.55,.27,.58),'نیکلای لباچفسکی','Nikolai Lobachevsky',(1792,1856),'Nikolai_Lobachevsky','Lev Kryukov'),
'aristotle':((.48,.38,.66),'ارسطو','Aristotle','۳۸۴–۳۲۲ پیش از میلاد','Aristotle','نسخه‌ی رومی تندیس کار لوسیپوس'),
'bell':((.5,.36,.66),'اریک تمپل بل','Eric Temple Bell',(1883,1960),'Eric_Temple_Bell','Carl Rudolph Gist، ۱۹۳۱'),
'baker':((.44,.24,.46),'هنری فردریک بیکر','H. F. Baker',(1866,1956),'H._F._Baker','عکاس ناشناس')}
OLD={'cayley':('آرتور کیلی','Arthur Cayley',(1821,1895),'Arthur_Cayley'),'halmos':('پال هالموس','Paul Halmos',(1916,2006),'Paul_Halmos'),'fermat':('پیر دو فرما','Pierre de Fermat',(1607,1665),'Pierre_de_Fermat'),'poincare':('آنری پوانکاره','Henri Poincaré',(1854,1912),'Henri_Poincaré')}
yr=lambda y:y if isinstance(y,str) else 'زاده‌ی '+FA(y[0]) if y[1] is None else FA(y[0])+'–'+FA(y[1])
out={}
for k,((cx,cy,w),fa,la,y,wp,art) in N.items():
    im=ImageOps.grayscale(Image.open(f'{D}/raw/{k}.img').convert('RGB')); iw,ih=im.size; cw=w*iw; ch=min(cw*1.25,ih); cw=ch/1.25
    a,b=min(max(cx*iw-cw/2,0),iw-cw),min(max(cy*ih-ch/2,0),ih-ch)
    ImageOps.autocontrast(im.crop((int(a),int(b),int(a+cw),int(b+ch))).resize((360,450),Image.LANCZOS),cutoff=.3).save(f'{D}/{k}.jpg',quality=80,optimize=True,progressive=True)
    lic={'Public domain':'مالکیت عمومی'}.get(P[k]['lic'],P[k]['lic']); out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=f'ویکی‌مدیا کامنز، {art}، {lic}')
cr={x['file'][:-4]:x['credit_fa'] for x in json.load(open(S+'portraits.json'))}
for k,(fa,la,y,wp) in OLD.items(): shutil.copy(S+k+'.jpg',D); out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=cr[k])
json.dump(out,open(D+'/people.json','w'),ensure_ascii=False,indent=1); print(len(out),'people')
