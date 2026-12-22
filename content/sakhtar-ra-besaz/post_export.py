# adds portraits, Latin names, years and credit lines (portraits/people.json) to persons and quotations
import sys,json,glob,os
D=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(D+'/portraits/people.json')); n=0; seen=set()
for f in glob.glob(sys.argv[1]+'/blocks/*.json'):
    b=json.load(open(f)); F=b['fields']
    if b['type'] in('person','quote'):
        k=F.get('name') or F.get('author'); p=P[k]; seen.add(k); n+=1; F.update(image='local:'+p['image'],credit=p['credit'],years=p['years'])
        if b['type']=='person': F.update(latin=p['latin'],url=p['url'])
        json.dump(b,open(f,'w'),ensure_ascii=False,indent=1)
print(n,'margin portraits; not used:',sorted(set(P)-seen))
f=sys.argv[1]+'/settings/book.json'; b=json.load(open(f))
b.update(align='justify',description='ساختار را بساز!، نوشته‌ی مجید میرزاوزیری: کتاب درس آنالیز ترکیبی برای دوره‌ی کارشناسی ارشد، با شکل، آزمایشگاه تعاملی و تمرین‌های همراه با راه‌حل.')
json.dump(b,open(f,'w'),ensure_ascii=False,indent=1)
