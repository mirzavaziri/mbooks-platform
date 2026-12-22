# the text: references, labels, digits, dashes, sentences
import re,os,glob
D=os.path.dirname(os.path.abspath(__file__))+'/../src/'; S={os.path.basename(f):open(f).read() for f in sorted(glob.glob(D+'*.md'))}; al=re.sub('<!--.*?-->','','\n'.join(S.values()),flags=re.S)
code=re.sub(r'```.*?```','',al,flags=re.S); heads=re.findall(r'^::: .*?#([A-Za-z0-9-]+)',code,re.M); assert len(heads)==len(set(heads)),[h for h in heads if heads.count(h)>1]
bad=set(re.findall(r'(?<![\w.])@([a-zA-Z0-9-]+)',code))-set(heads); assert not bad,bad
bare=[re.sub(r'^(thm|lem|prp|prop|cor|def|rem|exm|prin|ex|fig)-','',h) for h in heads]; assert len(bare)==len(set(bare)),sorted({h for h in bare if bare.count(h)>1})
txt=re.sub(r'\$\$.*?\$\$|\$[^$]*\$|https?:\S+','X',code,flags=re.S); txt=re.sub(r'^:::.*$|^---.*$|^پرونده:.*$|^!?\s*#.*$','',txt,flags=re.M)
for n,l in enumerate(txt.split('\n')):
    if re.search(r'(?<![A-Za-z0-9@#-])[0-9]+(?![A-Za-z0-9-])',l): print('latin digit:',l[:110])
    if '—' in l and not l.startswith('- **'): print('dash:',l[:110])
    if re.search(r' [،.:؛؟]|[ي ك]{0}ي|ك|،،|\.\.(?!\.)',l): print('spacing:',l[:140])
for f,s in S.items(): assert s.count('$')%2==0,f
ex=len(re.findall('^::: تمرین',al,re.M)); pas=len(re.findall('^--- پاسخ',al,re.M)); print(ex,'exercises',pas,'solutions',len(re.findall('^--- جواب عددی',al,re.M)),'numeric',len(al.split()),'words')
