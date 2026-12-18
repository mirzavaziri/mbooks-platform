# recomputes every table entry and number of chapter 1
import re,os
from itertools import product
s=open(os.path.dirname(os.path.abspath(__file__))+'/../amal-kon.md').read()
M={'e':(1,2,3),'r':(2,3,1),'r^2':(3,1,2),'s_1':(1,3,2),'s_2':(3,2,1),'s_3':(2,1,3)}; I={v:k for k,v in M.items()}
mul=lambda x,y:I[tuple(M[x][M[y][i]-1] for i in range(3))]
rows=[[c.strip().strip('$') for c in l.strip('|').split('|')] for l in s.split('\n') if l.startswith('| $')]
head=rows[0][1:]; assert head==list(M)
for R in rows[1:]:
    for y,v in zip(head,R[1:]): assert mul(R[0],y)==v,(R[0],y,v)
assert len(rows)==7
def word(w):
    a='e'
    for t in re.findall(r'r\^2|s_\d|r|e',w.replace(' ','')): a=mul(a,t)
    return a
n=0
for m in re.finditer(r'\$([rse_\d\^ ]+(?:=[rse_\d\^ ]+)+)\$',s):
    p=m.group(1).split('=')
    if all(re.fullmatch(r'(?:r\^2|s_\d|r|e| )+',x) for x in p): assert len({word(x) for x in p})==1,m.group(0); n+=1
assert sum(mul(x,y)==mul(y,x) for x,y in product(M,M))==18
def out(n):
    d=s0=list(range(n)); k=0
    while 1:
        d=[c for p in zip(d[:n//2],d[n//2:]) for c in p]; k+=1
        if d==s0: return k
assert (out(8),out(52))==(3,8)
def ngon(n): # bijections of corners keeping neighbours
    from itertools import permutations
    return sum(all((p[i]-p[(i+1)%n])%n in (1,n-1) for i in range(n)) for p in permutations(range(n)))
assert [ngon(n) for n in (3,4,5,6)]==[6,8,10,12]
x='s_1'; a='e'
for _ in range(1405): a=mul(mul('s_1','r'),a)
assert a=='s_2'
refs=set(re.findall(r'@([a-z0-9-]+)',s)); labs=set(re.findall(r'#([a-z0-9-]+)',s)); assert refs<=labs,refs-labs
assert '—' not in re.sub(r'^- \*\*.*$|<!--.*?-->','',s,flags=re.M|re.S)
print('ok: table,',n,'equalities, counts, labels')
