# recomputes every number of chapter 4 (addressings, Graham-Pollak, tree distance matrices, metric dimension, distance rulers) by brute force and compares it with the text
from itertools import combinations,product,permutations
from math import comb
from fractions import Fraction
import random,re,io,contextlib
import numpy as np
from answers import chapter,compare,has
from graphs import from_edges,edges,dist,circulant,all_graphs
s=chapter('ch04.md'); ANS={}
def dmat(A): return [dist(A,v) for v in range(len(A))]
def wd(a,b): return sum(1 for x,y in zip(a,b) if {x,y}=={'0','1'})
def is_addr(D,ad): return all(wd(ad[i],ad[j])==D[i][j] for i in range(len(D)) for j in range(len(D)))
def inertia(D):
    e=np.linalg.eigvalsh(np.array(D,dtype=float)); return int(sum(e>1e-9)),int(sum(e<-1e-9))
def prufer(seq):
    n=len(seq)+2; deg=[1]*n
    for x in seq: deg[x]+=1
    E=[]
    for x in seq:
        leaf=min(i for i in range(n) if deg[i]==1); E.append((leaf,x)); deg[leaf]-=1; deg[x]-=1
    u,v=[i for i in range(n) if deg[i]==1]; E.append((u,v)); return from_edges(n,E)
def trees(n): return [from_edges(1,[])] if n==1 else [from_edges(2,[(0,1)])] if n==2 else [prufer(q) for q in product(range(n),repeat=n-2)]
def det_int(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return int(d)
def cof(M):
    n=len(M); return sum((-1)**(i+j)*det_int([r[:j]+r[j+1:] for k,r in enumerate(M) if k!=i]) for i in range(n) for j in range(n)) if n>1 else 1
# 4.1 addressings: path, trees from their edges, the triangle needs a star, the star addressing of K_n
has(s,'$00$ و $10$ و $11$')
for n in range(2,8):
    for A in random.Random(n).sample(trees(n),min(30,n**(n-2))):
        D=dmat(A); E=edges(A); ad=[]
        for v in range(n):
            w=''
            for a,b in E:      # the side of edge ab that contains vertex 0 gets 0
                B=from_edges(n,[e for e in E if e!=(a,b)]); w+='0' if dist(B,0)[v]>=0 else '1'
            ad.append(w)
        assert is_addr(D,ad)
assert not any(is_addr([[0,1,1],[1,0,1],[1,1,0]],ad) for L in range(1,4) for ad in product([''.join(w) for w in product('01',repeat=L)],repeat=3))
def star_addr(n): return [''.join('1' if j<i else '0' if j==i else '*' for j in range(n-1)) for i in range(n)]
for n in range(2,10): assert is_addr([[int(i!=j) for j in range(n)] for i in range(n)],star_addr(n))
assert star_addr(4)==['0**','10*','110','111']
has(s,'$0{*}{*}$','$10{*}$','$110$','$111$')
C6=dmat(circulant(6,[1])); assert is_addr(C6,['000','100','110','111','011','001']) and max(map(max,C6))==3; ANS['ex-address-c6']=3
# K_{2,3} is not an isometric subgraph of a cube: two vertices at distance 2 in Q_N have exactly two common neighbours
for N in range(2,6):
    for x in range(1<<N):
        for y in range(1<<N):
            if bin(x^y).count('1')==2: assert sum(bin(z^x).count('1')==1 and bin(z^y).count('1')==1 for z in range(1<<N))==2
# 4.2 Graham-Pollak: K_4 is not a union of two bicliques; brute force over all edge partitions of K_n into bicliques for n<=5
def bicliques(n):
    out=set()
    for lab in product((0,1,2),repeat=n):
        A=[v for v in range(n) if lab[v]==1]; B=[v for v in range(n) if lab[v]==2]
        if A and B: out.add(frozenset(tuple(sorted((a,b))) for a in A for b in B))
    return list(out)
def min_partition(n):
    E=frozenset(combinations(range(n),2)); BC=bicliques(n)
    for N in range(1,n):
        def go(left,k):
            if not left: return True
            if k==0: return False
            e=min(left)
            return any(go(left-b,k-1) for b in BC if e in b and b<=left)
        if go(E,N): return N
for n in range(2,6): assert min_partition(n)==n-1
assert [len(b) for b in bicliques(4) if len(b)==4]==[4]*3 and sorted({len(b) for b in bicliques(4)})==[1,2,3,4]
for n in range(2,10): assert inertia([[int(i!=j) for j in range(n)] for i in range(n)])==(1,n-1)
assert inertia(dmat(circulant(5,[1])))==(1,4)
C5=dmat(circulant(5,[1])); assert is_addr(C5,['0000','0001','0011','011*','1**0']); has(s,'0000,\\ 0001,\\ 0011,\\ 011{*},\\ 1{*}{*}0')
for m in range(1,11): assert inertia(dmat(circulant(2*m+1,[1])))==(1,2*m)
for m in range(2,11): assert inertia(dmat(circulant(2*m,[1])))[1]<=m and max(map(max,dmat(circulant(2*m,[1]))))==m
assert inertia(dmat(circulant(7,[1])))==(1,6); ANS['ex-c7-eigen']=6
# 4.3 tree distance determinants for all labelled trees with at most 8 vertices
sec3=s[s.index('## ۴.۳'):s.index('## ۴.۴')]; table=re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(-?\d+)\$ \|$',sec3,re.M)
assert [int(a) for a,b,c in table]==[2,3,4,5,6,7]
for n in range(1,9):
    T=trees(n); dets=set(); cofs=set()
    for A in T if n<=7 else random.Random(8).sample(T,300):
        D=dmat(A); dets.add(round(np.linalg.det(np.array(D,dtype=float))));
        if n<=6: cofs.add(cof(D)); assert det_int(D)==(-1)**(n-1)*(n-1)*2**(n-2)
        if n>=2: assert inertia(D)==(1,n-1)
    assert dets=={(-1)**(n-1)*(n-1)*2**(n-2) if n>1 else 0}
    if n<=6: assert cofs=={(-2)**(n-1)}
    for a,b,c in table:
        if int(a)==n: assert int(b)==len(T)==n**(n-2) and int(c)==(-1)**(n-1)*(n-1)*2**(n-2)
for _ in range(50):      # the rank-one lemma det(M+tJ)=det M + t cof M
    R=random.Random(_); k=R.randint(1,5); M=[[R.randint(-3,3) for _ in range(k)] for _ in range(k)]; t=R.randint(-4,4)
    assert det_int([[x+t for x in r] for r in M])==det_int(M)+t*cof(M)
star=dmat(from_edges(5,[(0,i) for i in range(1,5)])); assert det_int(star)==32 and det_int([r[1:] for r in star[1:]])==-48; ANS['ex-star-det']=32
W5=from_edges(6,[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)]); assert det_int(dmat(W5))==-5 and det_int(C6)==0
has(s,'دترمینان $-5$')
for n in range(2,8):     # the inverse of a tree distance matrix
    for A in random.Random(n).sample(trees(n),min(20,n**(n-2))):
        D=np.array(dmat(A),dtype=float); dg=np.array([bin(x).count('1') for x in A]); L=np.diag(dg)-np.array([[A[i]>>j&1 for j in range(n)] for i in range(n)])
        tau=2-dg; assert np.allclose(np.linalg.inv(D),-L/2+np.outer(tau,tau)/(2*(n-1)))
# 4.4 metric dimension: the program printed in the text, cycles, complete bipartite graphs, trees, unique bases
code=re.search(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S).group(1); buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(code,{})
assert buf.getvalue().strip()=='(2, 12) (3, 20)'
def bases(A):
    D=dmat(A); n=len(A)
    for k in range(1,n+1):
        B=[S for S in combinations(range(n),k) if len({tuple(D[v][x] for x in S) for v in range(n)})==n]
        if B: return k,B
for n in range(3,13):
    k,B=bases(circulant(n,[1])); assert k==2 and len(B)==(comb(n,2) if n%2 else comb(n,2)-n//2)
ANS['ex-dim-cycle-pairs']=bases(circulant(10,[1]))[1].__len__(); assert ANS['ex-dim-cycle-pairs']==40
for n in range(2,8): assert bases(from_edges(n,[]) if n==1 else [((1<<n)-1)&~(1<<i) for i in range(n)])[0]==n-1
for a in range(2,5):
    for b in range(2,5): assert bases(from_edges(a+b,[(i,a+j) for i in range(a) for j in range(b)]))[0]==a+b-2
for n in range(2,7):     # dim 1 exactly for paths; no unique metric basis below six vertices
    for A in all_graphs(n):
        if min(dist(A,0))<0: continue
        k,B=bases(A); path=sorted(bin(x).count('1') for x in A)==[1,1]+[2]*(n-2) and len(edges(A))==n-1
        assert (k==1)==path
        if n<=5: assert len(B)>1
uniq6=[A for A in all_graphs(6) if min(dist(A,0))>=0 and len(bases(A)[1])==1]; assert uniq6
def slater(A):
    n=len(A); dg=[bin(x).count('1') for x in A]; L=sum(d==1 for d in dg); ex=0
    for w in range(n):
        if dg[w]<3: continue
        has_leg=False
        for x in range(n):
            if A[w]>>x&1:
                prev,cur=w,x
                while dg[cur]==2: prev,cur=cur,[y for y in range(n) if A[cur]>>y&1 and y!=prev][0]
                if dg[cur]==1: has_leg=True
        ex+=has_leg
    return L-ex
for n in range(4,8):
    for A in random.Random(n).sample(trees(n),min(400,n**(n-2))):
        if max(bin(x).count('1') for x in A)>2: assert bases(A)[0]==slater(A)
Tq=from_edges(10,[(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7),(7,8),(7,9)])
Tq=from_edges(10,[(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7),(7,8),(7,9)]); assert bases(Tq)[0]==slater(Tq)==3; ANS['ex-dim-tree']=3
# 4.5 rulers: l(k), the perfect spider, the parity theorem, t(k) constructions, cycles, cubes
def ell(k):
    best=0
    for L in range(1,comb(k,2)+1):
        if any(set(abs(a-b) for a,b in combinations((0,)+S+(L,),2))>=set(range(1,L+1)) for S in combinations(range(1,L),k-2)): best=L
    return best
lt=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s[s.index('## ۴.۵'):],re.M); assert len(lt)==7
for k,c,l in lt: assert int(c)==comb(int(k),2) and int(l)==ell(int(k))
assert sorted(abs(a-b) for a,b in combinations((0,1,4,6),2))==[1,2,3,4,5,6]
assert set(abs(a-b) for a,b in combinations((0,1,2,6,9),2))==set(range(1,10))
def spider(P):
    dd=lambda p,q: abs(p[1]-q[1]) if p[0]==q[0] or p[1]*q[1]==0 else p[1]+q[1]
    return sorted(dd(p,q) for p,q in combinations(P,2))
def spdiam(P):
    h={}
    for l,a in P: h[l]=max(h.get(l,0),a)
    v=sorted(h.values()); return v[-1]+v[-2]
S6=[(4,1),(1,3),(1,4),(1,6),(2,5),(3,9)]; assert spider(S6)==list(range(1,16)) and spdiam(S6)==15
S7=[(1,1),(1,3),(1,9),(3,4),(3,7),(3,8),(2,11)]; d7=spider(S7); assert set(d7)==set(range(1,21)) and spdiam(S7)==20 and [x for x in set(d7) if d7.count(x)>1]==[8]
S8=[(0,0),(2,2),(1,6),(1,7),(5,10),(1,11),(4,12),(5,13)]; d8=spider(S8); assert set(d8)>=set(range(1,26)) and spdiam(S8)==25
S14=[(2,1),(3,2),(2,3),(2,4),(1,6),(1,10)]; d14=spider(S14); assert set(d14)==set(range(1,15)) and spdiam(S14)==14 and [x for x in set(d14) if d14.count(x)>1]==[3]; ANS['ex-ruler-fourteen']=3
adm=[k for k in range(2,30) if any(s_*(k-s_)==-(-k*(k-1)//4) for s_ in range(k+1))]; assert adm==[2,3,4,6,9,11,16,18,25,27]
assert all((k in adm)==any(k==t*t or k==t*t+2 for t in range(7)) for k in range(2,30))
assert 5 not in adm and 7 not in adm and 8 not in adm and comb(7,2)-1==20 and comb(8,2)-1==27
for n in (13,):
    dif=lambda S: {(a-b)%n for a in S for b in S if a!=b}
    assert any(len(dif(S))==12 for S in combinations(range(n),4)) and not any(len(dif(S))==12 for S in combinations(range(n),3)) and len(dif((0,1,3,9)))==12
ANS['ex-ruler-cycle']=4
C21=[min((a-b)%21,(b-a)%21) for a,b in combinations((0,1,4,14,16),2)]; assert sorted(C21)==list(range(1,11)); ANS['ex-singer']=10
assert sorted(b-a for a,b in combinations((0,1,4,14,16),2))==sorted([1,4,14,16,3,13,15,10,12,2])
for q,n,S in ((5,31,(1,5,11,24,25,27)),(7,57,(0,1,3,13,32,36,43,52))):   # more Singer sets: k-1 a prime power
    assert sorted(min((a-b)%n,(b-a)%n) for a,b in combinations(S,2))==list(range(1,comb(q+1,2)+1))
hd=lambda a,b: bin(a^b).count('1')
assert sorted(hd(int(a,2),int(b,2)) for a,b in combinations(['000','100','111'],2))==[1,2,3]
assert sorted(hd(int(a,2),int(b,2)) for a,b in combinations(['0000','1000','1110','1111'],2))==[1,1,2,3,3,4]; ANS['ex-ruler-cube']=3
# 4.6 the hypercube claims of the paper: the orbit counts, the perfect rulers in Q15 and Q36, rho(Q_d)=kappa(d) except d=10 for d<=15
def orbits(d,k):
    V=range(1<<d); P=list(permutations(range(d))); seen=set(); c=0
    ap=lambda x,p,t: sum(((x>>i)&1)<<p[i] for i in range(d))^t
    for S in combinations(V,k):
        if S in seen: continue
        c+=1
        for p in P:
            for t in V: seen.add(tuple(sorted(ap(x,p,t) for x in S)))
    return c
assert [orbits(d,k) for d,k in [(2,2),(3,2),(3,3),(3,4),(4,3),(4,4),(4,5)]]==[2,3,3,6,6,19,27]
def coldists(k,cols): return sorted(sum((i in T)!=(j in T) for T in cols) for i,j in combinations(range(k),2))
assert coldists(6,[{1,j} for j,c in {2:1,3:8,4:2,5:4}.items() for _ in range(c)])==list(range(1,16))
c9={(5,8):2,(1,3,8):2,(3,7,8):1,(4,5,6):12,(4,5,8):6,(1,4,5,6):2,(1,4,5,8):5,(4,5,6,7):4,(4,5,6,8):1,(2,4,5,6,7):1}
assert sum(c9.values())==36 and coldists(9,[set(T) for T,c in c9.items() for _ in range(c)])==list(range(1,37))
def cube_ruler(k,d,R):
    for _ in range(40):
        X=[[R.randint(0,1) for _ in range(d)] for _ in range(k)]
        sc=lambda: len({sum(a!=b for a,b in zip(X[i],X[j])) for i,j in combinations(range(k),2)}&set(range(1,d+1)))
        v=sc()
        for _ in range(20000):
            i,r=R.randrange(k),R.randrange(d); X[i][r]^=1; w=sc()
            if w>=v: v=w
            else: X[i][r]^=1
            if v==d: return True
    return False
kap=lambda d: min(k for k in range(2,99) if comb(k,2)>=d)
R=random.Random(1)
for d in range(1,16):
    if d!=10: assert cube_ruler(kap(d),d,R)
assert kap(10)==5 and 5 not in adm and cube_ruler(6,10,R)
lab=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../labs/lab-ruler.body.html').read()
assert 'var SP=[[13],[6,5,9,1],[9,11,8],[13,13,13,13,13,13]]' in lab
import json
EX=json.loads(re.search(r'var EX=(\[.*?\]);',lab).group(1)); SP=[[13],[6,5,9,1],[9,11,8],[13]*6]
for i,(P,want) in enumerate(zip(EX,(13,15,20,25))):
    Q=[(l,a) if a else (0,0) for l,a in P]; Q=[(l+1,a) if a else (0,0) for l,a in P]
    assert all(a<=SP[i][l-1] for l,a in Q if a) and set(spider(Q))>=set(range(1,want+1))
assert sorted(abs(a-b) for a,b in combinations((0,1,6,9,11,13),2))[-1]==13

# the two labs of chapter 4: the book addressings are addressings of minimum length, the metric dimensions shown
import json as _j
labA=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../labs/lab-address.body.html').read()
for blk in re.findall(r'\{n:(\d+),N:(\d+),E:(\[.*?\]\]),ex:(\[.*?\])\}',labA):
    n,N=int(blk[0]),int(blk[1]); A=from_edges(n,_j.loads(blk[2])); ad=_j.loads(blk[3]); D=dmat(A)
    assert len(ad)==n and all(len(w)==N for w in ad) and is_addr(D,ad)
    assert N==max(max(map(max,D)),inertia(D)[0],inertia(D)[1]) or (n,N)==(6,3)
assert len(re.findall(r'ex:\[',labA))==4
for n,E,k in ((6,[(i,(i+1)%6) for i in range(6)],2),(10,[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5,7),(6,8),(7,9),(8,5),(9,6)],3),(5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)],3),(10,[(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7),(7,8),(7,9)],3)):
    assert bases(from_edges(n,E))[0]==k
# the ruler labelings paper: K_3 example, L(K_k)=l(k), cycles, K_5^+ and K_6^+, deficiency of small graphs, the K_20 ruler
def ruler_L(n,E):
    m=len(E); best=None
    for N in range(m,n-2,-1):
        for f in permutations(range(N+1),n):
            if {abs(f[a]-f[b]) for a,b in E}==set(range(1,N+1)): return N
    return best
assert {abs(a-b) for a,b in combinations((0,1,2),2)}=={1,2}
for k in range(2,6): assert ruler_L(k,list(combinations(range(k),2)))==ell(k)
for n in range(3,9): assert comb(1,1) and ruler_L(n,[(i,(i+1)%n) for i in range(n)])==n-(n%4 in (1,2))
def plus_labelings(k,N):
    out=[]
    for A in combinations(range(N+1),k):
        dA={b-a for a,b in combinations(A,2)}
        for p in range(N+1):
            if p in A: continue
            for a in A:
                if dA|{abs(p-a)}==set(range(1,N+1)): out.append((A,p,a))
    return out
L5=plus_labelings(5,11); assert ((0,2,7,8,11),1,11) in L5 and all(p not in (0,11) for A,p,a in L5) and len(L5)>0
assert not plus_labelings(5,12) and ell(5)==9
assert not plus_labelings(6,16) and not plus_labelings(6,15) and plus_labelings(6,14) and ell(6)==13
def canon(n,E):
    return min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)) for p in permutations(range(n)))
for n in range(2,6):
    seen=set(); dK=comb(n,2)-ell(n)
    for m in range(1,1<<comb(n,2)):
        E=[e for i,e in enumerate(combinations(range(n),2)) if m>>i&1]; c=canon(n,E)
        if c in seen: continue
        seen.add(c); L=ruler_L(n,E)
        if L is not None: assert len(E)-L<=dK
K20=(0,1,2,3,7,14,21,28,43,58,73,88,103,111,119,127,135,136,137,138); assert len(K20)==20 and {b-a for a,b in combinations(K20,2)}==set(range(1,139))
compare(s,ANS)
print('chapter 4: all numbers agree')
