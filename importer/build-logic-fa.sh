#!/bin/bash
# «منطق؛ ضامن استدلال» (fa): logic/logic.author.md (from gen.py) -> content/logic-root -> export (+ settings, printed cover)
set -e
C=/root/mbooks-platform/content/logic-root
python3 - <<'P'
t=open('/root/review-s1/contents-move/logic/logic.author.md').read()
i=t.index('\n## ۰.۱ '); j=t.index('\n',i+1)+1
t=t[:j]+'\n*[این کتاب به انگلیسی](https://mbooks.arith.land/logic-root-en/)*\n\n'+t[j:]
open('/root/mbooks-platform/content/logic-root/logic.author.md','w').write(t)
P
cd /root/mbooks-platform
node api/dist/convert-author-md.js --in $C/logic.author.md --out /root/review-s1/contents-move/logic/export --title "منطق؛ ضامن استدلال" --authors "مجید میرزاوزیری" | tail -3
python3 - <<'P'
import json,os,shutil
D='/root/review-s1/contents-move/logic/export'
p=D+'/settings/book.json';s=json.load(open(p))
s['subtitle']='سری کتاب‌های ریشه، جلد اول'
s['description']='منطق؛ ضامن استدلال، جلد اول از سری کتاب‌های ریشه، نوشته‌ی مجید میرزاوزیری: ۷۵ معمای منطقی (راستگو و دروغگو، وزنه و ترازو، پیدا کردن پاسخ، کمترین و بیشترین) با حل کامل.'
s['cover']='logic-root-cover-v1'; s['coverInPage']=True; s['open']=True  # free to read, no login (owner, 2026-12-10)
json.dump(s,open(p,'w'),ensure_ascii=False,indent=2)
os.makedirs(D+'/covers',exist_ok=True); shutil.copy('/root/mbooks-platform/content/logic-root/cover/logic-root-cover-v1.jpg',D+'/covers/')
P
