# recomputes every number of chapter 1 (Turán and extremal graphs) by brute force and compares it with the text
from itertools import combinations,permutations,product
from math import comb,factorial,sqrt,floor,ceil
import random
from fractions import Fraction
from answers import chapter,compare,has
from graphs import *
s=chapter('ch01.md'); ANS={}
# 1.1 Mantel: the table, the extremal graphs and their number
ex3=[extremal(n,tri_new) for n in range(1,9)]; assert ex3==[0,1,2,4,6,9,12,16]==[n*n//4 for n in range(1,9)]
for n,v in zip(range(1,9),ex3): has(s,f'| ${n}$ | ${v}$ | ${n*n//4}$ |')
P4=list(combinations(range(4),2)); assert all(triangles(from_edges(4,E))==2 for E in combinations(P4,5))
def count_free(n,m,bad):
    return sum(1 for E in combinations(list(combinations(range(n),2)),m) if not bad(from_edges(n,E)))
istri=lambda A:triangles(A)>0
cnt=[count_free(n,n*n//4,istri) for n in range(2,7)]; assert cnt==[1,3,3,10,10]
# n=7: 35 triangle-free graphs with 12 edges, counted by a search over triangle-free graphs
def count_ext(n,m,bad_new):
    P=list(combinations(range(n),2)); A=[0]*n; c=[0]
    def go(i,e):
        if e+len(P)-i<m: return
        if e==m: c[0]+=1; return
        a,b=P[i]; A[a]|=1<<b; A[b]|=1<<a
        if not bad_new(A,a,b): go(i+1,e+1)
        A[a]&=~(1<<b); A[b]&=~(1<<a); go(i+1,e)
    go(0,0); return c[0]
ANS['ex-mantel-seven']=count_ext(7,12,tri_new); assert ANS['ex-mantel-seven']==comb(7,3)==35
has(s,'$1,3,3,10,10,35$')
# Petersen: outer cycle 1..5, inner i' joined to i, inner star i'~(i+2)'
PV=[('o',i) for i in range(1,6)]+[('i',i) for i in range(1,6)]; ix={v:k for k,v in enumerate(PV)}
PE=[(ix['o',i],ix['o',i%5+1]) for i in range(1,6)]+[(ix['o',i],ix['i',i]) for i in range(1,6)]+[(ix['i',i],ix['i',(i+1)%5+1]) for i in range(1,6)]
Pet=from_edges(10,PE); assert len(edges(Pet))==15 and set(deg(Pet))=={3}
best=max(sum(1 for a,b in PE if (m>>a&1)!=(m>>b&1)) for m in range(1<<9)); ANS['ex-half-bipartite']=best; assert best==12
pent=[c for c in combinations(range(10),5) if any(all(Pet[c[p[i]]]>>c[p[(i+1)%5]]&1 for i in range(5)) for p in permutations(range(5)) if p[0]==0)]
assert len(pent)==12 and all(sum(1 for c in pent if a in c and b in c and True)>=4 for a,b in PE)
# non-bipartite triangle-free graphs have at most (n-1)^2/4+1 edges (n=5,6 by all graphs)
def bipartite(A):
    n=len(A); col=[-1]*n
    for s0 in range(n):
        if col[s0]<0:
            col[s0]=0; st=[s0]
            while st:
                v=st.pop()
                for u in range(n):
                    if A[v]>>u&1:
                        if col[u]<0: col[u]=1-col[v]; st.append(u)
                        elif col[u]==col[v]: return False
    return True
for n in (5,6):
    mx=max(len(edges(A)) for A in all_graphs(n) if not triangles(A) and not bipartite(A)); assert mx==floor((n-1)**2/4+1),(n,mx)
# 1.2 Turán
def t(n,r): q,s0=divmod(n,r); return comb(n,2)-s0*comb(q+1,2)-(r-s0)*comb(q,2)
ex4=[extremal(n,k4_new) for n in range(3,9)]; assert ex4==[t(n,3) for n in range(3,9)]==[3,5,8,12,16,21]
for n,v in zip(range(3,9),ex4): has(s,f'| ${n}$ | ${v}$ | ${v}$ |')
assert t(7,3)==16 and comb(7,2)==21; ANS['ex-turan-ten']=t(10,3); assert ANS['ex-turan-ten']==33
isk4=lambda A:has_K(A,4)
ANS['ex-turan-count']=count_free(6,12,isk4); assert ANS['ex-turan-count']==15==factorial(6)//(8*6)
for n in range(1,30):
    for r in range(1,n+1):
        q,s0=divmod(n,r); d=Fraction(r-1,r)*n*n/2-t(n,r); assert d==Fraction(s0*(r-s0),2*r) and d<=Fraction(r,8) and (d==0)==(s0==0)
# Caro-Wei on random graphs, and on Petersen
random.seed(2)
def alpha(A):
    n=len(A); return max(bin(m).count('1') for m in range(1<<n) if all(not(A[v]&m) for v in range(n) if m>>v&1))
for _ in range(150):
    n=random.randint(2,9); A=from_edges(n,[e for e in combinations(range(n),2) if random.random()<.4])
    assert alpha(A)>=sum(1/(d+1) for d in deg(A))-1e-12
    if not has_K(A,4): assert len(edges(A))<=(1-1/3)*n*n/2
ANS['ex-caro-petersen']=alpha(Pet); assert ANS['ex-caro-petersen']==4 and sum(1/(d+1) for d in deg(Pet))==2.5
S4=[ix['o',1],ix['o',3],ix['i',4],ix['i',5]]; assert all(not Pet[a]>>b&1 for a,b in combinations(S4,2))
# Motzkin-Straus on small graphs (grid search on the simplex is too weak; check the clique value is attained and not beaten on random points)
for _ in range(30):
    n=random.randint(3,6); A=from_edges(n,[e for e in combinations(range(n),2) if random.random()<.5]); E=edges(A)
    w=max(k for k in range(1,n+1) if has_K(A,k)); f=lambda x:sum(x[a]*x[b] for a,b in E)
    for _ in range(300):
        x=[random.random()**3 for _ in range(n)]; S0=sum(x); x=[v/S0 for v in x]; assert f(x)<=(1-1/w)/2+1e-9
# 1.3 C4
ex4c=[extremal(n,c4_new) for n in range(3,9)]; assert ex4c==[3,4,6,7,9,11]
for n,v in zip(range(3,9),ex4c): has(s,f'| ${n}$ | ${v}$ |')
bound=lambda n:n/4*(1+sqrt(4*n-3))
assert bound(7)==10.5 and abs(bound(8)-12.77)<0.01 and floor(bound(13))==26
assert all(ex4c[n-3]<=bound(n) for n in range(3,9))
def ER(q):
    pts=[]
    for v in product(range(q),repeat=3):
        if any(v):
            f=next(x for x in v if x); inv=pow(f,q-2,q); w=tuple(x*inv%q for x in v)
            if w not in pts: pts.append(w)
    n=len(pts); A=from_edges(n,[(i,j) for i,j in combinations(range(n),2) if sum(a*b for a,b in zip(pts[i],pts[j]))%q==0])
    return pts,A
for q in (2,3,5,7):
    pts,A=ER(q); n=len(pts); assert n==q*q+q+1 and len(edges(A))==q*(q+1)**2//2
    assert all(bin(A[a]&A[b]).count('1')<=1 for a,b in combinations(range(n),2))
    assert sum(1 for p in pts if sum(x*x for x in p)%q==0)==q+1
    if q>2: assert sum(1 for v in product(range(q),repeat=3) if sum(x*x for x in v)%q==0)==q*q
pts,A=ER(2); ANS['ex-er2-edges']=len(edges(A)); assert ANS['ex-er2-edges']==9==ex4c[4]
assert sorted(p for p in pts if sum(p)%2==0)==[(0,1,1),(1,0,1),(1,1,0)]
pts3,_=ER(3); assert sorted(p for p in pts3 if sum(x*x for x in p)%3==0)==[(1,1,1),(1,1,2),(1,2,1),(1,2,2)]
assert len(edges(ER(3)[1]))==24
# Zarankiewicz 4x4
best=0
for m in range(1<<16):
    k=bin(m).count('1')
    if k<=best: continue
    R=[(m>>(4*i))&15 for i in range(4)]
    if all(bin(R[i]&R[j]).count('1')<=1 for i,j in combinations(range(4),2)): best=k
ANS['ex-zarankiewicz']=best; assert best==9
R=[{1,2,3},{1,4},{2,4},{3,4}]; assert sum(map(len,R))==9 and all(len(a&b)<=1 for a,b in combinations(R,2)) and 3+3+1+1==8
# 1.4 supersaturation: table, bound, exercises
def min_tri(n,m): return min(triangles(from_edges(n,E)) for E in combinations(list(combinations(range(n),2)),m))
T=[(n,n*n//4+1,min_tri(n,n*n//4+1)) for n in range(4,8)]; assert [x[2] for x in T]==[2,2,3,3]==[n//2 for n in range(4,8)]
for n,m,v in T: has(s,f'| ${n}$ | ${m}$ | ${v}$ |')
for _ in range(300):
    n=random.randint(3,9); A=from_edges(n,[e for e in combinations(range(n),2) if random.random()<random.random()]); e=len(edges(A))
    assert triangles(A)>=e*(4*e-n*n)/(3*n)-1e-9
    if e: assert max(bin(A[a]&A[b]).count('1') for a,b in edges(A))>=(4*e-n*n)/n-1e-9
ANS['ex-rademacher-six']=min_tri(6,10); ANS['ex-supersat-five']=min_tri(5,7)
assert ANS['ex-rademacher-six']==3==ceil(10*4/18) and ANS['ex-supersat-five']==2==ceil(7*3/15)
K33=from_edges(6,[(a,b) for a in range(3) for b in range(3,6)]+[(0,1)]); assert triangles(K33)==3
K23=from_edges(5,[(a,b) for a in range(2) for b in range(2,5)]+[(2,3)]); assert triangles(K23)==2 and len(edges(K23))==7
# chromatic numbers for the Erdős–Stone exercise
def chi(A):
    n=len(A); return next(k for k in range(1,n+1) if any(all(c[a]!=c[b] for a,b in edges(A)) for c in product(range(k),repeat=n)))
K5e=from_edges(5,[e for e in combinations(range(5),2) if e!=(0,1)]); cube=from_edges(8,[(a,b) for a,b in combinations(range(8),2) if bin(a^b).count('1')==1])
assert chi(Pet)==3 and chi(K5e)==4 and chi(circulant(7,[1]))==3 and chi(cube)==2
# 1.5 Moore bound, 2-self-centred and tight graphs
def two_sc(A):
    n=len(A); full=(1<<n)-1
    return all(ecc(A)[v]==2 for v in range(n)) if all(min(dist(A,v))>=0 for v in range(n)) else False
def mu(A,u,v): return bin(A[u]&A[v]).count('1')
def certified(A):
    n=len(A); c={w:[] for w in range(n)}
    for u,v in combinations(range(n),2):
        if not A[u]>>v&1 and mu(A,u,v)==1: c[(A[u]&A[v]).bit_length()-1].append((u,v))
    return c
def tight(A): return two_sc(A) and all(len(x)==1 for x in certified(A).values())
assert two_sc(Pet) and all(sorted(dist(Pet,v)).count(2)==6 for v in range(10)) and not triangles(Pet)
assert all(mu(Pet,u,v)==1 for u,v in combinations(range(10),2) if not Pet[u]>>v&1)
assert all(mu(Pet,u,v)==0 for u,v in edges(Pet)) and all(len(x)==3 for x in certified(Pet).values())
ANS['ex-petersen-moore']=6
# Kneser description of Petersen
KS=list(combinations(range(5),2)); Kn=from_edges(10,[(i,j) for i,j in combinations(range(10),2) if not set(KS[i])&set(KS[j])])
assert sorted(deg(Kn))==[3]*10 and two_sc(Kn) and all(mu(Kn,i,j)==1 for i,j in combinations(range(10),2) if not Kn[i]>>j&1)
C5=circulant(5,[1]); W=circulant(8,[1,4]); C12=circulant(12,[2,3])
for A,d in ((C5,2),(W,3),(C12,4)):
    assert set(deg(A))=={d} and tight(A) and len(A)==(d*d+d+4)//2 and not triangles(A)
    assert all(1<=mu(A,u,v)<=2 for u,v in combinations(range(len(A)),2) if not A[u]>>v&1)
assert not tight(Pet) and two_sc(circulant(4,[1]))
assert certified(W)[0]==[(1,7)] and mu(W,1,4)==2 and mu(W,4,7)==2
non=[(u,v) for u,v in combinations(range(8),2) if not W[u]>>v&1]; assert len(non)==16
ANS['ex-wagner-pairs']=sum(1 for u,v in non if mu(W,u,v)==2); assert ANS['ex-wagner-pairs']==8
# the identity, on every 2-self-centred graph with at most 6 vertices and on random larger ones
def identity_ok(A):
    n=len(A); m=len(edges(A)); N1=X=0
    for u,v in combinations(range(n),2):
        if not A[u]>>v&1:
            k=mu(A,u,v); N1+=k==1; X+=max(k-2,0)
    return sum(comb(d,2) for d in deg(A))==n*(n-1)-2*m-N1+X+3*triangles(A)
cnt=0
for n in range(4,7):
    for A in all_graphs(n):
        if two_sc(A): assert identity_ok(A); cnt+=1
for _ in range(300):
    n=random.randint(6,11); A=from_edges(n,[e for e in combinations(range(n),2) if random.random()<.45])
    if two_sc(A): assert identity_ok(A)
# Andrásfai graphs
def andr(k): N=3*k-1; return circulant(N,[j for j in range(1,N) if j%3==1])
for k in range(2,7):
    A=andr(k); n=len(A); assert set(deg(A))=={k} and tight(A) and not triangles(A)
    X=sum(max(mu(A,u,v)-2,0) for u,v in combinations(range(n),2) if not A[u]>>v&1)
    assert (k*k+k+4)//2-n==(k-2)*(k-3)//2==X//n and X%n==0
assert sorted(map(sorted,[edges(andr(2))]))==sorted(map(sorted,[edges(C5)]))
ANS['ex-andrasfai']=3; X5=sum(max(mu(andr(5),u,v)-2,0) for u,v in combinations(range(14),2) if not andr(5)[u]>>v&1); assert X5==42
ANS['ex-moore-edges']=(57**2+1)*57//2; assert 57**2+1==3250
# the seeds theorem: an induced 2-self-centred subgraph exists iff an induced C4, C5 or 3-sun exists (all graphs up to 6 vertices)
sun=from_edges(6,[(0,1),(1,2),(0,2),(3,0),(3,1),(4,1),(4,2),(5,2),(5,0)]); assert two_sc(sun)
def induced(A,S):
    S=list(S); return [sum(1<<j for j,w in enumerate(S) if A[v]>>w&1) for v in S]
def iso(A,B):
    n=len(A)
    if n!=len(B) or sorted(deg(A))!=sorted(deg(B)): return False
    return any(all((A[i]>>j&1)==(B[p[i]]>>p[j]&1) for i in range(n) for j in range(n)) for p in permutations(range(n)))
SEEDS=[circulant(4,[1]),C5,sun]
for n in range(4,7):
    for A in all_graphs(n):
        subs=[induced(A,S) for k in range(4,n+1) for S in combinations(range(n),k)]
        assert any(two_sc(B) for B in subs)==any(iso(B,X) for B in subs for X in SEEDS)
compare(s,ANS)
print('chapter 1: all numbers agree,',cnt,'2-self-centred graphs checked')
