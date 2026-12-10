#!/bin/bash
# "Logic" (The Root Series, vol. 1), English edition: en/en-1..5.md -> author.md -> export (+ en settings, fonts, cover)
set -e
D=/root/review-s1/contents-move/logic
C=/root/mbooks-platform/content/logic-root-en
cat $D/en/en-{1,2,3,4,5}.md > $C/logic-en.author.md
python3 - <<'P'
p='/root/mbooks-platform/content/logic-root-en/logic-en.author.md'
t=open(p).read()
i=t.index('\n## 0.1 '); j=t.index('\n',i+1)+1
t=t[:j]+'\n*[This book in Persian](https://mbooks.arith.land/logic-root/)*\n\nThis English edition was translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic). Where a puzzle depended on the Persian language or on the layout of the printed page, the English adapts it, and every puzzle and solution has been checked again in English.\n\n© Madjid Mirzavaziri. All rights reserved.\n\n'+t[j:]
open(p,'w').write(t)
P
cd /root/mbooks-platform
node api/dist/convert-author-md.js --in $C/logic-en.author.md --out $D/export-en --title "Logic" --authors "Madjid Mirzavaziri" | tail -4
python3 - <<'P'
import json,shutil,os
D='/root/review-s1/contents-move/logic/export-en'
p=D+'/settings/book.json';s=json.load(open(p))
s.update({'title':'Logic','subtitle':'The Root Series, Volume 1','authors':['Madjid Mirzavaziri'],
 'affiliation':'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
 'description':'Logic, volume 1 of The Root Series, by Madjid Mirzavaziri: seventy-five logic puzzles (truth-tellers and liars, weights and balances, finding the wanted answer, least and most), each with a full solution.',
 'lang':'en','direction':'ltr','bodyFont':'EB Garamond','cover':'logic-root-en-cover-v1','coverInPage':True,'open':True,
 'fonts':[{'name':'EB Garamond','weight':400,'asset':'EBGaramond-Regular'},{'name':'EB Garamond','weight':400,'style':'italic','asset':'EBGaramond-Italic'},{'name':'EB Garamond','weight':700,'asset':'EBGaramond-Bold'},{'name':'EB Garamond','weight':700,'style':'italic','asset':'EBGaramond-BoldItalic'}]})
json.dump(s,open(p,'w'),ensure_ascii=False,indent=2)
for k in ('fonts','covers'): os.makedirs(D+'/'+k,exist_ok=True)
for f in os.listdir('/root/review-s1/hmq-en/mbooks/fonts'):
    if f.startswith('EBGaramond'): shutil.copy('/root/review-s1/hmq-en/mbooks/fonts/'+f,D+'/fonts/'+f)
shutil.copy('/root/mbooks-platform/content/logic-root-en/cover/logic-root-en-cover-v1.jpg',D+'/covers/')
P
