#!/usr/bin/env python3
"""copies the portraits this book uses from content/shomordaniha/portraits (already 4:5, grey, 360x450) and writes people.json (picture, credit line, years, Latin name, link) for post_export.py"""
import os,json,shutil
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../../shomordaniha/portraits/'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
yr=lambda y:'زاده‌ی '+FA(y[0]) if y[1] is None else FA(y[0])+'–'+FA(y[1])
# file: Persian name as written in the book, Latin name, years, Wikipedia page
OLD={'cayley':('آرتور کیلی','Arthur Cayley',(1821,1895),'Arthur_Cayley'),
'polya':('جورج پولیا','George Pólya',(1887,1985),'George_Pólya'),
'erdos':('پال اردوش','Paul Erdős',(1913,1996),'Paul_Erdős'),
'halmos':('پال هالموس','Paul Halmos',(1916,2006),'Paul_Halmos'),
'poincare':('هانری پوانکاره','Henri Poincaré',(1854,1912),'Henri_Poincaré'),
'littlewood':('جان لیتلوود','John Edensor Littlewood',(1885,1977),'John_Edensor_Littlewood'),
'ulam':('استانیسلاو اولام','Stanisław Ulam',(1909,1984),'Stanislaw_Ulam'),
'knuth':('دونالد کنوث','Donald Knuth',(1938,None),'Donald_Knuth'),
'euler':('لئونارد اویلر','Leonhard Euler',(1707,1783),'Leonhard_Euler'),
'pascal':('بلز پاسکال','Blaise Pascal',(1623,1662),'Blaise_Pascal'),
'gauss':('کارل فریدریش گاوس','Carl Friedrich Gauss',(1777,1855),'Carl_Friedrich_Gauss')}
cr={x['file'][:-4]:x['credit_fa'] for x in json.load(open(S+'portraits.json'))}; out={}
for k,(fa,la,y,wp) in OLD.items(): shutil.copy(S+k+'.jpg',D); out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=cr[k])
# portraits that only the quotations book has (content/math-quotes/portraits, its own credit lines): cropped to 4:5 from the top, grey, 360x450
Q=D+'/../../math-quotes/portraits/'; qc=json.load(open(Q+'people.json'))
NEW={'rota':('جیان‌کارلو روتا','Gian-Carlo Rota',(1932,1999),'Gian-Carlo_Rota','gian-carlo-rota','Gian-Carlo Rota'),
'hardy':('گادفری هارولد هاردی','Godfrey Harold Hardy',(1877,1947),'G._H._Hardy','g-h-hardy','Godfrey Harold Hardy'),
'jacobi':('کارل گوستاو یاکوب ژاکوبی','Carl Gustav Jacob Jacobi',(1804,1851),'Carl_Gustav_Jacob_Jacobi','carl-gustav-jacob-jacobi','Carl Gustav Jacob Jacobi'),
'sylvester':('جیمز جوزف سیلوستر','James Joseph Sylvester',(1814,1897),'James_Joseph_Sylvester','james-joseph-sylvester','James Joseph Sylvester'),
'tait':('پیتر گاتری تایت','Peter Guthrie Tait',(1831,1901),'Peter_Guthrie_Tait','peter-guthrie-tait','Peter Guthrie Tait')}
from PIL import Image
for k,(fa,la,y,wp,src,qk) in NEW.items():
    im=Image.open(Q+src+'.jpg'); w,h=im.size; ch=min(h,round(w*5/4)); cw=round(ch*4/5); x0=(w-cw)//2; y0=min(10,h-ch)
    im.crop((x0,y0,x0+cw,y0+ch)).convert('L').resize((360,450),Image.LANCZOS).save(D+'/'+k+'.jpg',quality=88)
    out[fa]=dict(image=k,latin=la,years=yr(y),url='https://en.wikipedia.org/wiki/'+wp,credit=qc[qk]['credit'])
json.dump(out,open(D+'/people.json','w'),ensure_ascii=False,indent=1); print(len(out),'people')
