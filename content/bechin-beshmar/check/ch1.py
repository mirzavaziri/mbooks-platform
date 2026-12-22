# recomputes every number of chapter 1 by brute force and compares it with the text
import re,os
from itertools import combinations,permutations,product
from math import comb,factorial,prod
from collections import Counter
s=open(os.path.dirname(os.path.abspath(__file__))+'/../src/ch01.md').read()
def has(*xs):
    for x in xs: assert str(x) in s,x
def forest_ok(n,es,V=None):
    p={v:v for v in (V or range(1,n+1))}
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in es:
        if f(a)==f(b): return None
        p[f(a)]=f(b)
    return [f(v) for v in sorted(p)]
def trees(n): return [es for es in combinations(list(combinations(range(1,n+1),2)),n-1) if forest_ok(n,es)]
def deg(es,n): d=Counter(v for e in es for v in e); return [d[v] for v in range(1,n+1)]
T={n:trees(n) for n in range(2,8)}
# 1.1 sample graph, graph counts, party
G=[(1,2),(1,3),(1,4),(2,3)]; assert deg(G,4)==[3,2,2,1] and sum(deg(G,4))==8==2*len(G)
graphs=lambda n:2**comb(n,2)
assert [graphs(n) for n in range(1,7)]==[1,2,8,64,1024,32768] and graphs(7)==2097152; has(2097152,32768)
assert comb(7,2)==21 and (7*3)%2==1
E2=[(i,i%7+1) for i in range(1,8)]+[(1,4),(2,5),(3,6)]; assert deg(E2,7)==[3]*6+[2] and len(set(map(frozenset,E2)))==10
ANS={}
three=list(combinations(list(combinations(range(1,5),2)),3)); tri=[es for es in three if len({v for e in es for v in e})==3]
assert len(three)==20 and len(tri)==4; ANS['ex-three-edges']=len(three)-len(tri); assert ANS['ex-three-edges']==len(T[4])
P5=list(combinations(range(5),2))
ANS['ex-even-graphs']=sum(all(x%2==0 for x in Counter(v for i,e in enumerate(P5) if m>>i&1 for v in e).values()) for m in range(1<<10)); assert ANS['ex-even-graphs']==2**comb(4,2)
ANS['ex-cherries']=sum(1 for e,f in combinations(G,2) if set(e)&set(f)); assert ANS['ex-cherries']==sum(comb(d,2) for d in deg(G,4))
# 1.2 trees
assert [len(T[n]) for n in range(2,8)]==[1,3,16,125,1296,16807]==[n**(n-2) for n in range(2,8)]
assert sum(max(deg(t,4))==2 for t in T[4])==12==factorial(4)//2 and sum(max(deg(t,4))==3 for t in T[4])==4
ANS['ex-paths']=sum(max(deg(t,6))==2 for t in T[6]); assert ANS['ex-paths']==360
ANS['ex-forks']=sum(sorted(deg(t,5))==[1,1,1,2,3] for t in T[5]); assert ANS['ex-forks']==60 and 60+60+5==125
# leaf formula on all trees up to 7, and the example (one vertex of degree 4, two of degree 3)
for n in range(2,8):
    for t in T[n]: d=deg(t,n); assert d.count(1)==2+sum(x-2 for x in d if x>=3)
ANS['ex-leaf-count']=2+2+1+1
X=[(1,2),(1,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9)]; assert forest_ok(9,X) and sorted(x for x in deg(X,9) if x>2)==[3,3,4] and deg(X,9).count(1)==ANS['ex-leaf-count']==6
def graceful(es,n):
    for lab in permutations(range(n)):
        if sorted(abs(lab[a-1]-lab[b-1]) for a,b in es)==list(range(1,n)): return True
    return False
path=lambda n:[(i,i+1) for i in range(1,n)]
for n in range(2,12):
    lab=[(k//2 if k%2==0 else n-1-k//2) for k in range(n)]; assert sorted(abs(lab[i]-lab[i+1]) for i in range(n-1))==list(range(1,n))
assert [0,3,1,2]==[(k//2 if k%2==0 else 3-k//2) for k in range(4)]
# 1.3 Prüfer
def prufer(es,V):
    es=set(es); alive=set(V); code=[]; rows=[]
    while len(alive)>2:
        leaves=sorted(v for v in alive if sum(v in e for e in es)==1); x=leaves[0]; e=next(e for e in es if x in e); y=e[0]+e[1]-x
        rows.append((leaves,x,y)); code.append(y); es.remove(e); alive.remove(x)
    return code,rows
def decode(a,V):
    V=sorted(V); a=list(a); used=set(); out=[]; rows=[]
    for i in range(len(a)):
        b=min(v for v in V if v not in used and v not in a[i:]); rows.append(([v for v in V if v not in used],a[i:],b)); out.append((b,a[i])); used.add(b)
    r=[v for v in V if v not in used]; out.append(tuple(r)); return out,rows
EX=[(1,5),(2,5),(4,5),(3,4),(4,6),(6,7)]; code,rows=prufer(EX,range(1,8))
assert code==[5,5,4,4,6] and [r[0] for r in rows]==[[1,2,3,7],[2,3,7],[3,5,7],[5,7],[4,7]] and [r[1] for r in rows]==[1,2,3,5,4]
assert all(code.count(v)==d-1 for v,d in zip(range(1,8),deg(EX,7)))
tr,rows=decode([6,1,6,2],range(1,7)); assert [r[2] for r in rows]==[3,4,1,5] and tr==[(3,6),(4,1),(1,6),(5,2),(2,6)]
assert prufer(tr,range(1,7))[0]==[6,1,6,2]
for n in range(3,8):   # the bijection, both ways, for all trees up to 7 vertices
    codes={tuple(prufer(t,range(1,n+1))[0]) for t in T[n]}; assert len(codes)==n**(n-2)
    for t in T[n]:
        c=prufer(t,range(1,n+1))[0]; assert {frozenset(e) for e in decode(c,range(1,n+1))[0]}=={frozenset(e) for e in t}
        assert all(c.count(v)==d-1 for v,d in zip(range(1,n+1),deg(t,n)))
assert sum(deg(t,7)==[1,1,1,3,3,2,1] for t in T[7])==30==factorial(5)//(2*2)
assert prufer(path(6),range(1,7))[0]==[2,3,4,5] and prufer([(1,v) for v in range(2,7)],range(1,7))[0]==[1,1,1,1]
ANS['ex-leaf-one']=sum(deg(t,6)[0]==1 for t in T[6]); assert ANS['ex-leaf-one']==5**4
ANS['ex-degree-k']=sum(deg(t,6)[0]==3 for t in T[6]); assert ANS['ex-degree-k']==comb(4,2)*5**2
for n in range(3,8):
    for k in range(1,n): assert sum(deg(t,n)[0]==k for t in T[n])==comb(n-2,k-1)*(n-1)**(n-k-1)
ANS['ex-three-leaves']=sum(deg(t,6).count(1)==3 for t in T[6]); assert ANS['ex-three-leaves']==comb(6,3)*36==720 and 3**4-3*2**4+3==36
ANS['ex-minus-edge']=sum((1,2) not in t for t in T[5]); assert ANS['ex-minus-edge']==3*25
for n in range(3,8): assert sum((1,2) not in t for t in T[n])==(n-2)*n**(n-3)
# multinomial remark: sum over trees of x^(deg-1) equals (x1+..+xn)^(n-2), checked at a few integer points
for n in range(3,7):
    for x in [(1,2,3,4,5,6)[:n],(2,)*n,(1,0,3,1,2,5)[:n]]: assert sum(prod(x[v]**(d-1) for v,d in enumerate(deg(t,n))) for t in T[n])==sum(x)**(n-2)
# 1.4 Pitman: building plans counted both ways, by brute force on the merge process
def plans(n,k=1):   # sequences of choices: vertex u, then the centre of another region
    def go(cent,regions,left):   # regions: dict root->set
        if left==0: return 1
        tot=0
        for u in range(1,n+1):
            ru=next(r for r,S in regions.items() if u in S)
            for r in regions:
                if r!=ru:
                    R2={a:set(S) for a,S in regions.items() if a!=r}; R2[ru]|=regions[r]; tot+=go(None,R2,left-1)
        return tot
    return go(None,{v:{v} for v in range(1,n+1)},n-k)
for n in range(2,6): assert plans(n)==n**(n-1)*factorial(n-1)==len(T[n])*factorial(n)
assert plans(3)==18==3*3*2==6*3
def rooted_forests(n,k):
    tot=0
    for es in combinations(list(combinations(range(1,n+1),2)),n-k):
        c=forest_ok(n,es)
        if c: tot+=prod(Counter(c).values())
    return tot
for n in range(1,6):
    for k in range(1,n+1):
        assert rooted_forests(n,k)==comb(n-1,k-1)*n**(n-k)
        if k<n: assert plans(n,k)==rooted_forests(n,k)*factorial(n-k)
    assert sum(rooted_forests(n,k) for k in range(1,n+1))==(n+1)**(n-1)
assert rooted_forests(3,2)==6 and [rooted_forests(4,k) for k in range(1,5)]==[64,48,12,1]; ANS['ex-forests-four']=48
ANS['ex-given-roots']=sum(1 for es in combinations(list(combinations(range(1,5),2)),2) if (c:=forest_ok(4,es)) and c[0]!=c[1]); assert ANS['ex-given-roots']==2*4
for n in range(2,6):
    for k in range(1,n):
        assert sum(1 for es in combinations(list(combinations(range(1,n+1),2)),n-k) if (c:=forest_ok(n,es)) and len(set(c[:k]))==k)==k*n**(n-k-1)
# 1.5 circles: rooted unlabelled trees by canonical strings, free trees by the minimum over roots, coloured drawings = rooted forests
from functools import lru_cache
@lru_cache(None)
def rooted(m):
    if m==1: return ('()',)
    out=set()
    def parts(rest,mx,acc):
        if rest==0: out.add('('+''.join(sorted(acc))+')'); return
        for k in range(min(rest,mx),0,-1):
            for t in rooted(k): parts(rest-k,k,acc+[t])
    parts(m-1,m-1,[]); return tuple(sorted(out))
RU=[len(rooted(m)) for m in range(1,11)]; assert RU==[1,1,2,4,9,20,48,115,286,719]; ANS['ex-rooted-program']=RU[7]
circles=[RU[n] for n in range(1,7)]; assert circles==[1,2,4,9,20,48]; ANS['ex-four-circles']=circles[3]
def canon(es,root,V):
    adj={v:[] for v in V}
    for a,b in es: adj[a].append(b); adj[b].append(a)
    def c(v,p): return '('+''.join(sorted(c(w,v) for w in adj[v] if w!=p))+')'
    return c(root,None)
def free(m): return {min(canon(t,r,range(1,m+1)) for r in range(1,m+1)) for t in T[m]}
assert [len(free(m)) for m in range(2,8)]==[1,1,2,3,6,11]; ANS['ex-sphere']=len(free(6))
assert {canon(t,r,range(1,5)) for t in T[4] for r in range(1,5)}==set(rooted(4)) and len(free(4))==2
assert [(n+1)**(n-1) for n in range(1,7)]==[1,3,16,125,1296,16807]
for m in range(2,8): assert all(graceful(t,m) for t in [next(t for t in T[m] if min(canon(t,r,range(1,m+1)) for r in range(1,m+1))==f) for f in free(m)])   # the graceful tree conjecture holds for every tree up to 7 vertices
# coloured drawings of three circles per uncoloured drawing: n!/|Aut|, through the rooted forests on [3]
cnt=Counter()
for k in range(1,4):
    for es in combinations(list(combinations(range(1,4),2)),3-k):
        c=forest_ok(3,es)
        if not c: continue
        comps={}
        for v,r in zip(range(1,4),c): comps.setdefault(r,[]).append(v)
        for roots in product(*comps.values()):
            sub=lambda S:[e for e in es if e[0] in S]
            cnt['('+''.join(sorted(canon(sub(S),r,S) for S,r in zip(comps.values(),roots)))+')']+=1
assert sum(cnt.values())==16 and sorted(cnt.values())==[1,3,6,6] and cnt['((()()))']==3; ANS['ex-coloured-three']=3
# numeric answers written in the text
got=dict(re.findall(r'::: تمرین #([a-z0-9-]+)[^\n]*\n(?:(?!:::\n).*\n)*?--- جواب عددی: (\d+)',s))
assert set(got)==set(ANS),(set(got)^set(ANS))
for k,v in ANS.items(): assert int(got[k])==v,(k,got[k],v)
has('$1,1,2,4,9,20,48,115,286,719$','$5^4=625$','$20\\times36=720$','$3\\times25=75$','$\\frac{5!}{2!\\,2!\\,1!}=30$')
refs=set(re.findall(r'@([a-z0-9-]+)',s)); labs=set(re.findall(r'#([a-z0-9-]+)',s)); assert refs<=labs,refs-labs
assert '—' not in re.sub(r'^- \*\*.*$|<!--.*?-->','',s,flags=re.M|re.S)
print('ok:',len(ANS),'numeric answers, trees to 7 vertices, Prüfer both ways, Pitman counts, forests, circles')
