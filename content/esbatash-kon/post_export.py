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
b.update(align='justify',description='اثباتش کن!، نوشته‌ی مجید میرزاوزیری: کتاب درس مباحثی در ترکیبیات برای دوره‌ی دکتری. هر فصل از یک معما و جدول حالت‌های کوچک آغاز می‌کند، قضیه‌ی اصلی یک مقاله‌ی پژوهشی را با اثبات کامل می‌آورد و به پرسش‌های باز آن می‌رسد.')
json.dump(b,open(f,'w'),ensure_ascii=False,indent=1)
