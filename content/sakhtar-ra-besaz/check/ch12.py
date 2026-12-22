# recomputes every number of chapter 12 (planar graphs and Euler's formula, Kuratowski's theorem on all graphs with at most seven vertices, colourings and Kempe chains, Tait's edge colourings, outerplanar graphs and guards, rotation systems, the torus and the Heawood bound) by brute force and compares it with the text; also re-checks the cited claims of the Hajós, nice-graphs, corona and distinguishing-partitions papers
from itertools import combinations,permutations,product
from math import comb,factorial,isqrt,ceil,floor,prod
from fractions import Fraction as Fr
import os,random
import numpy as np
from answers import chapter,compare,has
from smallgraphs import allgraphs,from_edges,edges,deg,planar,kuratowski,blocks,_dmp
s=chapter('ch12.md'); ANS={}
random.seed(12)
bits=lambda x:bin(x).count('1')
# ---------- 12.1-12.3 planarity of all small graphs, Euler's formula on the embeddings, Kuratowski
rows=[]
for n in range(3,8):
    G=allgraphs(n); P=[A for A in G if planar(A)]
    rows.append((n,max(len(edges(A)) for A in P),len(G)-len(P)))
    for A in G:
        if planar(A):
            E=edges(A); assert len(E)<=3*n-6
            if not any(A[a]&A[b] for a,b in E): assert len(E)<=2*n-4
            for b in blocks(n,E):
                if len(b)>=3: V=len({x for e in b for x in e}); assert len(_dmp(b))==len(b)-V+2
            assert min(deg(A))<=5
        else: assert kuratowski(A) in ('K5','K33')
assert rows==[(3,3,0),(4,6,0),(5,9,1),(6,12,14),(7,15,222)]
has(s,'| $5$ | $9$ | $1$ |','| $6$ | $12$ | $14$ |','| $7$ | $15$ | $222$ |','$1044$')
assert len(allgraphs(7))==1044 and sum(1 for A in allgraphs(7) if planar(A))==822; ANS['ex-nonplanar-seven']=222
K5=from_edges(5,list(combinations(range(5),2))); K33=from_edges(6,[(a,b) for a in range(3) for b in range(3,6)])
assert not planar(K5) and not planar(K33) and len(edges(K33))==9 and 2*6-4==8
for e in edges(K5): assert planar(from_edges(5,[x for x in edges(K5) if x!=e]))
for e in edges(K33): assert planar(from_edges(6,[x for x in edges(K33) if x!=e]))
Q3=from_edges(8,[(a,b) for a,b in combinations(range(8),2) if bits(a^b)==1]); assert planar(Q3) and 8-12+6==2; ANS['ex-cube-faces']=6
ICO=[(0,1),(0,2),(0,3),(0,4),(0,5),(1,2),(1,5),(1,6),(1,10),(2,3),(2,6),(2,7),(3,4),(3,7),(3,8),(4,5),(4,8),(4,9),(5,9),(5,10),(6,7),(6,10),(6,11),(7,8),(7,11),(8,9),(8,11),(9,10),(9,11),(10,11)]
Ico=from_edges(12,ICO); assert planar(Ico) and set(deg(Ico))=={5} and len(ICO)==30 and len(_dmp(ICO))==20 and all(len(f)==3 for f in _dmp(ICO))
ANS['ex-triangulation-edges']=30; ANS['ex-degree-five-min']=12
assert all(5*n>6*n-12 for n in range(3,12))
# Petersen: girth 5, not planar, a K33 subdivision as in the solution, contraction to K5, no Hamilton cycle, not 3-edge-colourable
lab={**{str(i):i-1 for i in range(1,6)},**{f"{i}'":i+4 for i in range(1,6)}}
PE=[(lab[str(i)],lab[str(i%5+1)]) for i in range(1,6)]+[(lab[str(i)],lab[f"{i}'"]) for i in range(1,6)]+[(lab[f"{i}'"],lab[f"{(i+1)%5+1}'"]) for i in range(1,6)]
Pet=from_edges(10,PE); assert set(deg(Pet))=={3} and not planar(Pet) and 15*3>5*8
paths=[['1','2'],['1','5'],['1',"1'"],["3'","1'"],["3'","5'",'5'],["3'",'3','2'],["4'","1'"],["4'",'4','5'],["4'","2'",'2']]
inner=[x for p in paths for x in p[1:-1]]; assert len(inner)==len(set(inner)) and not set(inner)&{'1',"3'","4'",'2','5',"1'"}
assert {(p[0],p[-1]) for p in paths}=={(a,b) for a in ['1',"3'","4'"] for b in ['2','5',"1'"]} and len(set(inner)|{'1',"3'","4'",'2','5',"1'"})==10
for p in paths:
    for x,y in zip(p,p[1:]): assert Pet[lab[x]]>>lab[y]&1
grp=lambda v:v%5
assert {tuple(sorted((grp(a),grp(b)))) for a,b in PE if grp(a)!=grp(b)}==set(combinations(range(5),2))
def girth(A):
    n=len(A); g=99
    for v in range(n):
        d={v:0}; par={v:-1}; q=[v]
        for u in q:
            for w in range(n):
                if A[u]>>w&1:
                    if w not in d: d[w]=d[u]+1; par[w]=u; q.append(w)
                    elif par[u]!=w: g=min(g,d[u]+d[w]+1)
    return g
assert girth(Pet)==5
def ham(A):
    n=len(A)
    def go(p,seen):
        if len(p)==n: return A[p[-1]]>>p[0]&1
        return any(go(p+[w],seen|1<<w) for w in range(n) if A[p[-1]]>>w&1 and not seen>>w&1)
    return go([0],1)
assert not ham(Pet) and ham(Q3) and ham(Ico)
def edge_col3(A):
    E=edges(A); n=len(A); cnt=0; col={}
    def go(i):
        nonlocal cnt
        if i==len(E): cnt+=1; return
        a,b=E[i]
        for c in range(3):
            if all(col.get(e)!=c for e in E[:i] if a in e or b in e): col[E[i]]=c; go(i+1)
        col.pop(E[i],None)
    go(0); return cnt
assert edge_col3(Pet)==0; ANS['ex-cube-edge-colourings']=edge_col3(Q3); assert ANS['ex-cube-edge-colourings']==24
dirs=[[(a,b) for a,b in edges(Q3) if a^b==1<<t] for t in range(3)]; assert sum(1 for p in permutations(range(3)))==6
# ---------- 12.4 colourings
def colourings(A,k):
    n=len(A); col=[-1]*n
    def go(i):
        if i==n: return 1
        t=0
        for c in range(k):
            if all(col[w]!=c for w in range(i) if A[i]>>w&1): col[i]=c; t+=go(i+1)
        col[i]=-1; return t
    return go(0)
assert colourings(Ico,3)==0 and colourings(Ico,4)==240 and 240//24==10; ANS['ex-icosa-colourings']=240
for n in range(1,8):
    for A in allgraphs(n):
        if planar(A): assert colourings(A,4)>0
# Kempe chains: random proper 5-colourings of the icosahedron, every swap stays proper
def kempe(col,A,v,j):
    i=col[v]; comp={v}; st=[v]
    while st:
        u=st.pop()
        for w in range(len(A)):
            if A[u]>>w&1 and col[w] in (i,j) and w not in comp: comp.add(w); st.append(w)
    return [(j if x in comp and col[x]==i else i if x in comp else col[x]) for x in range(len(A))]
proper=lambda col,A:all(col[a]!=col[b] for a,b in edges(A))
for _ in range(200):
    col=[random.randrange(5) for _ in range(12)]
    while not proper(col,Ico): col=[random.randrange(5) for _ in range(12)]
    v=random.randrange(12); j=random.choice([c for c in range(5) if c!=col[v]]); assert proper(kempe(col,Ico,v,j),Ico)
# ---------- 12.5 Tait on small cubic planar graphs: 4-colourings of faces <-> 3-edge-colourings
def tait_check(A):
    E=edges(A); F=_dmp(E); nf=len(F)
    fe={}
    for i,f in enumerate(F):
        for t in range(len(f)): fe.setdefault(frozenset((f[t],f[(t+1)%len(f)])),[]).append(i)
    assert all(len(v)==2 and v[0]!=v[1] for v in fe.values())
    dual=from_edges(nf,{tuple(sorted(v)) for v in fe.values()})
    fc=colourings(dual,4)>0; ec=edge_col3(A)>0; assert fc==ec
    # the map face colouring -> edge colouring by sums in Z2xZ2
    col=[-1]*nf
    def first(i):
        if i==nf: return True
        for c in range(4):
            if all(col[w]!=c for w in range(i) if dual[i]>>w&1):
                col[i]=c
                if first(i+1): return True
        col[i]=-1; return False
    first(0); ecol={e:col[v[0]]^col[v[1]] for e,v in fe.items()}
    assert all(len({ecol[frozenset(e)] for e in E if x in e})==3 and 0 not in {ecol[frozenset(e)] for e in E if x in e} for x in range(len(A)))
prism=from_edges(6,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)])
dodeca=from_edges(20,[(i,(i+1)%5) for i in range(5)]+[(i,5+2*i) for i in range(5)]+[(5+i,5+(i+1)%10) for i in range(10)]+[(6+2*i,15+i) for i in range(5)]+[(15+i,15+(i+1)%5) for i in range(5)])
for G in (from_edges(4,list(combinations(range(4),2))),prism,Q3,dodeca):
    assert set(deg(G))=={3} and planar(G); tait_check(G)
# ---------- 12.6 outerplanar graphs, guards
def outerplanar(A):
    n=len(A); return planar([x|1<<n for x in A]+[(1<<n)-1])
for n in range(2,8):
    for A in allgraphs(n):
        if outerplanar(A): assert len(edges(A))<=2*n-3 and min(deg(A))<=2 and colourings(A,3)>0
assert not outerplanar(from_edges(4,list(combinations(range(4),2)))) and not outerplanar(from_edges(5,[(a,b) for a in range(2) for b in range(2,5)]))
fan=from_edges(10,[(i,(i+1)%10) for i in range(10)]+[(0,j) for j in range(2,9)]); assert outerplanar(fan) and len(edges(fan))==17; ANS['ex-outer-edges']=17
ANS['ex-guards-twelve']=12//3
# ---------- 12.7 rotation systems, torus, Heawood
def faces(rot):
    seen=set(); F=[]
    for v in rot:
        for w in rot[v]:
            if (v,w) in seen: continue
            f=[]; a,b=v,w
            while (a,b) not in seen:
                seen.add((a,b)); f.append((a,b)); i=rot[b].index(a); a,b=b,rot[b][(i-1)%len(rot[b])]
            F.append(f)
    return F
def genus(rot): V=len(rot); E=sum(len(x) for x in rot.values())//2; return (2-V+E-len(faces(rot)))//2
K7={v:[(v+d)%7 for d in (1,3,2,6,4,5)] for v in range(7)}
assert genus(K7)==1 and len(faces(K7))==14 and all(len(f)==3 for f in faces(K7)); ANS['ex-k7-faces']=14
assert sorted({(1)%7,(3)%7,(-1+3)%7,(-1)%7,(-3)%7,(1-3)%7})==[1,2,3,4,5,6]
def min_genus(adj):
    vs=sorted(adj); g=None
    for c in product(*[[[adj[v][0]]+list(p) for p in permutations(adj[v][1:])] for v in vs]):
        x=genus(dict(zip(vs,c))); g=x if g is None else min(g,x)
    return g
adjof=lambda A:{v:[w for w in range(len(A)) if A[v]>>w&1] for v in range(len(A))}
assert min_genus(adjof(K5))==1 and min_genus(adjof(K33))==1 and min_genus(adjof(Pet))==1 and min_genus(adjof(Q3))==0
H=lambda g:(7+isqrt(1+48*g))//2
assert H(1)==7 and H(2)==8 and 9<97**.5<10; ANS['ex-heawood-two']=H(2)
for g in range(1,300):
    c=H(g); assert c*c-7*c-12*(g-1)<=0 and (c+1)**2-7*(c+1)-12*(g-1)>0
g8=next(g for g in range(10) if 28<=3*(6+2*g)); assert g8==2; ANS['ex-genus-k8']=2
# lab presets: every preset of lab-rotation is a rotation system of the right genus
import re,json
L=open(os.path.dirname(os.path.abspath(__file__))+'/../labs/lab-rotation.body.html').read()
pre=json.loads(re.search(r'var PRE=(\{.*?\});',L).group(1))
for k,(rot,g) in pre.items():
    rot={int(v):w for v,w in rot.items()}; assert genus(rot)==g,(k,genus(rot),g)
    assert all(v in rot[w] for v in rot for w in rot[v])
# ---------- 12.8 papers
# Hajós: Walecki's decomposition of K_{2k+1} and its rainbow path; Example 5.6 of the paper
for k in range(1,11):
    m=2*k; cyc=[]
    for i in range(k):
        seq=['inf',i]
        for t in range(1,k): seq+= [(i+t)%m,(i-t)%m]
        seq.append((i+k)%m); assert len(seq)==2*k+1 and len(set(seq))==2*k+1; cyc.append(seq)
    E=[frozenset((c[t],c[(t+1)%len(c)])) for c in cyc for t in range(len(c))]
    assert len(E)==len(set(E))==comb(2*k+1,2)
    assert all(frozenset((i,i+1)) in {frozenset((c[t],c[(t+1)%len(c)])) for t in range(len(c))} for i,c in enumerate(cyc))
ex56=["11 31 32 43 42 41 44 21 34 13 24 23 14 33 22 12","11 42 23 12 33 13 32 21 22 31 34 41 24 14 43 44","11 32 23 44 13 12 31 42 33 24 21 14 41 22 43 34","11 21 42 13 23 22 32 12 43 24 34 33 44 31 14","11 22 13 14 34 23 33 32 41 12 21 31 24"]
Hh={(1,2),(1,3),(2,3)}; Cg={(1,2),(2,3),(3,4),(1,4)}
adj56=lambda x,y:(tuple(sorted((x[1],y[1]))) in Cg) or (x[1]==y[1] and tuple(sorted((x[0],y[0]))) in Hh)
V56=[(h,t) for h in range(1,5) for t in range(1,5)]; E56={frozenset((x,y)) for x,y in combinations(V56,2) if adj56(x,y)}
used=[]
for c in ex56:
    vs=[(int(w[0]),int(w[1])) for w in c.split()]; assert len(vs)==len(set(vs))
    used+=[frozenset((vs[t],vs[(t+1)%len(vs)])) for t in range(len(vs))]
assert len(used)==len(set(used)) and set(used)==E56 and max(sum(1 for e in E56 if v in e) for v in V56)==10
# nice graphs: stable partition types
def types(A):
    n=len(A); out=set()
    def go(i,bl):
        if i==n: out.add(tuple(sorted((bits(b) for b in bl),reverse=True))); return
        for j,b in enumerate(bl):
            if not A[i]&b: bl[j]|=1<<i; go(i+1,bl); bl[j]&=~(1<<i)
        bl.append(1<<i); go(i+1,bl); bl.pop()
    go(0,[]); return out
def transfers(t):
    t=list(t)+[0]; out=set()
    for a in range(len(t)):
        for b in range(len(t)):
            if t[a]>=t[b]+2:
                u=t[:]; u[a]-=1; u[b]+=1; out.add(tuple(sorted([x for x in u if x],reverse=True)))
    return out
nice_T=lambda T:all(u in T for t in T for u in transfers(t))
nice=lambda A:nice_T(types(A))
def claw_free(A):
    n=len(A)
    return not any(all(A[c]>>x&1 for x in L) and not any(A[x]>>y&1 for x,y in combinations(L,2)) for c in range(n) for L in combinations([x for x in range(n) if x!=c],3))
def equitable(A,k):
    n=len(A); return any(len(t)<=k and (max(t)-(min(t) if len(t)==k else 0))<=1 for t in types(A))
chi=lambda A:min(len(t) for t in types(A))
for n in range(1,8):
    for A in allgraphs(n):
        T=types(A); ni=nice_T(T)
        if claw_free(A): assert ni
        if ni: assert all(equitable(A,k) for k in range(chi(A),n+1))
smallest=[(n,A) for n in range(1,6) for A in allgraphs(n) if nice(A) and not claw_free(A)]
assert {n for n,A in smallest}=={5} and len(smallest)==6   # six such graphs on 5 vertices; the paper's Example 5.3 names the one with fewest edges
few=min(len(edges(A)) for n,A in smallest); low=[A for n,A in smallest if len(edges(A))==few]
assert len(low)==1 and sorted(deg(low[0]))==[0,1,1,1,3]
CT=from_edges(7,[(0,1),(0,2),(0,3),(4,5),(5,6),(4,6)]); assert not nice(CT) and all(equitable(CT,k) for k in range(chi(CT),8))
def thr(j):   # T_j: start with a vertex, alternately add an isolated and a dominating vertex
    A=[0]
    for t in range(2*j):
        n=len(A); A=A+[0] if t%2==0 else [x|1<<n for x in A]+[(1<<n)-1]
    return A
assert all(nice(thr(j)) for j in (2,3))
# coronas
def corona(A): n=len(A); return [x|1<<(v+n) for v,x in enumerate(A)]+[1<<v for v in range(n)]
def parts(m,mx=None):
    mx=m if mx is None else mx
    if m==0: yield (); return
    for a in range(min(m,mx),0,-1):
        for r in parts(m-a,a): yield (a,)+r
def contains(sp,q): return len(q)<=len(sp) and all(x<=y for x,y in zip(q,sp))
def corona_types(T,n): return {sp for sp in parts(2*n) if sp[0]<=n and any(contains(sp,q) for q in T)}
for n in range(1,5):
    for A in allgraphs(n): assert types(corona(A))==corona_types(types(A),n)
for n in range(1,8):
    for A in allgraphs(n): assert nice_T(corona_types(types(A),n))
claw=from_edges(4,[(0,1),(0,2),(0,3)]); assert not nice(claw) and nice_T(corona_types(types(claw),4))
def multi_types(q):
    out=set()
    for ps in product(*[list(parts(x)) for x in q]): out.add(tuple(sorted(sum(ps,()),reverse=True)))
    return out
K5111=multi_types((5,1,1,1)); CT8=corona_types(K5111,8)
Kq=lambda q:from_edges(sum(q),[(a,b) for a,b in combinations(range(sum(q)),2) if next(i for i in range(len(q)) if a<sum(q[:i+1]))!=next(i for i in range(len(q)) if b<sum(q[:i+1]))])
assert types(Kq((5,1,1,1)))==K5111 and (5,4,4,3) in CT8 and (4,4,4,4) not in CT8 and not nice_T(CT8)
def crit(q):
    q=sorted(q,reverse=True); m=len(q); n=sum(q)
    A1=q[0]>=q[-1]+2 and m*(q[0]-1)>=2*n; A2=m>=2 and q[1]>=q[-1]+2 and (m-1)*(q[1]-1)>=n
    tail=q[2:]; B=len(q)>=4 and tail[0]>=3 and tuple(tail) not in ((3,)+(2,)*(len(tail)-1),(4,3))
    return not(A1 or A2 or B)
bad=[]
for n in range(1,10):
    for q in parts(n):
        if len(q)<2: continue
        ni=nice_T(corona_types(multi_types(q),n)); assert ni==crit(q),(q,ni)
        if not ni: bad.append(q)
assert bad[0]==(5,1,1,1) and all(sum(q)>=8 for q in bad)
# distinguishing partitions
def subgroup_closure(gens,m):
    G={tuple(range(m))}; fr=list(G)
    while fr:
        x=fr.pop();
        for g in gens:
            y=tuple(g[i] for i in x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
def dist_poly(group,m):
    """coefficients of P(x)=number of distinguishing colourings with x colours, by Moebius inversion on the subgroup lattice"""
    els=list(group); subs=set()
    for a in els:
        for b in els: subs.add(subgroup_closure([a,b],m))
    subs=sorted(subs,key=len); triv=subs[0]; assert len(triv)==1
    mu={triv:1}
    for K in subs[1:]: mu[K]=-sum(mu[L] for L in subs if len(L)<len(K) and L<=K)
    def orbits(K):
        seen=set(); c=0
        for i in range(m):
            if i not in seen:
                c+=1; st=[i]
                while st:
                    u=st.pop()
                    for g in K:
                        if g[u] not in seen: seen.add(g[u]); st.append(g[u])
        return c
    P=[0]*(m+1)
    for K in subs: P[orbits(K)]+=mu[K]
    return P
def dihedral(m): r=tuple((i+1)%m for i in range(m)); f=tuple((-i)%m for i in range(m)); return subgroup_closure([r,f],m)
def brute_dist(group,m,x):
    return sum(1 for c in product(range(x),repeat=m) if all(g==tuple(range(m)) or any(c[g[i]]!=c[i] for i in range(m)) for g in group))
for m in range(3,7):
    P=dist_poly(dihedral(m),m)
    for x in range(m+2): assert sum(P[i]*x**i for i in range(m+1))==brute_dist(dihedral(m),m,x)
rad=lambda m:prod(p for p in range(2,m+1) if m%p==0 and all(p%d for d in range(2,p)))
moeb=lambda d:0 if any(d%(p*p)==0 for p in range(2,d+1)) else (-1)**sum(1 for p in range(2,d+1) if d%p==0 and all(p%q for q in range(2,p)))
for m in range(3,25):
    P=dist_poly(dihedral(m),m); q0=m//rad(m); r0=ceil(q0/2)
    assert all(P[i]==0 for i in range(r0)) and P[r0]!=0
    if q0>=2: assert P[r0]==(-m*moeb(rad(m)) if q0%2 else -m//2*moeb(rad(m)))
aut4=subgroup_closure([(3,2,1,0)],4); P4=dist_poly(aut4,4); assert P4==[0,0,-1,0,1]
def stirling_dist(group,m):
    row=[0]*(m+1)
    def go(i,bl):
        if i==m:
            if all(g==tuple(range(m)) or any(g[x]!=x and not any(x in b and g[x] in b for b in bl) for x in range(m)) for g in group): row[len(bl)]+=1
            return
        for b in bl: b.add(i); go(i+1,bl); b.discard(i)
        bl.append({i}); go(i+1,bl); bl.pop()
    go(0,[]); return row
r4=stirling_dist(aut4,4); assert r4[1:]==[0,6,6,1] and sum(r4)==13
has(s,'$0,6,6,1$','$x^4-x^2$')
def factor(n):
    f={}; p=2
    while n>1:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    return f
sqf=lambda d:all(d%(p*p) for p in range(2,isqrt(d)+1))
def sf(n,k):
    if k==0: return int(n==1)
    return sum(sf(n//d,k-1) for d in range(2,n+1) if n%d==0 and sqf(d))
for n in range(2,201):
    f=factor(n); C=[];
    for p,a in f.items(): C+= [p]*a
    m=len(C)
    if m>7: continue
    Y=[g for g in permutations(range(m)) if all(C[g[i]]==C[i] for i in range(m))]
    row=stirling_dist(Y,m)
    for k in range(1,m+1): assert row[k]*factorial(k)==prod(factorial(a) for a in f.values())*sf(n,k)
def uk(n,k,mn=2):
    if k==0: return int(n==1)
    return sum(uk(n//d,k-1,d) for d in range(mn,n+1) if n%d==0 and sqf(d))
assert [uk(36,k) for k in (1,2,3,4)]==[0,1,1,1]
for f in ('k5-k33.svg','k7-torus.svg'): assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/'+f)
compare(s,ANS)
print('chapter 12: all numbers agree')
