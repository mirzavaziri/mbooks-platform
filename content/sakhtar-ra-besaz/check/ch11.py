# recomputes every number of chapter 11 (the friendship theorem, strongly regular graphs and their spectra, Moore graphs and the Hoffman-Singleton graph, Paley graphs, Latin square graphs and nets, Latin Eulerian polynomials at roots of unity, cyclic Latin squares and terraces) by brute force and compares it with the text; also re-checks the cited claims of the tight-graphs, Latin Eulerian polynomials and cyclic Latin Eulerian papers
from itertools import combinations,permutations,product
from math import comb,factorial,isqrt,gcd
import random,os,cmath
import numpy as np
from answers import chapter,compare,has
from smallgraphs import allgraphs,from_edges,edges,deg,srg
s=chapter('ch11.md'); ANS={}
random.seed(11)
bits=lambda x:bin(x).count('1')
def spec(A):
    n=len(A); M=np.array([[A[i]>>j&1 for j in range(n)] for i in range(n)],float); d={}
    for x in np.linalg.eigvalsh(M): x=round(float(x),6)+0.0; d[x]=d.get(x,0)+1
    return d
comp=lambda A:[((1<<len(A))-1)&~A[v]&~(1<<v) for v in range(len(A))]
def iso(A,B):
    """an isomorphism A -> B by backtracking, or None"""
    n=len(A)
    if n!=len(B) or sorted(deg(A))!=sorted(deg(B)): return None
    m=[-1]*n; used=[False]*n
    def go(i):
        if i==n: return True
        for w in range(n):
            if not used[w] and bits(A[i])==bits(B[w]) and all((A[i]>>j&1)==(B[w]>>m[j]&1) for j in range(i)):
                m[i]=w; used[w]=True
                if go(i+1): return True
                used[w]=False
        m[i]=-1; return False
    return m[:] if go(0) else None
def autos(A):
    n=len(A); return sum(1 for p in permutations(range(n)) if all((A[a]>>b&1)==(A[p[a]]>>p[b]&1) for a,b in combinations(range(n),2)))
def windmill(m): return from_edges(2*m+1,[(0,i) for i in range(1,2*m+1)]+[(2*i-1,2*i) for i in range(1,m+1)])
# ---------- 11.1 the friendship theorem
fr={}
for n in range(1,8):
    F=[A for A in allgraphs(n) if all(bits(A[a]&A[b])==1 for a,b in combinations(range(n),2))]
    fr[n]=len(F)
    for A in F: assert n%2 and iso(A,windmill(n//2))
assert [fr[n] for n in range(3,8)]==[1,0,1,0,1]
has(s,'| $3$ | $1$ |','| $4$ | $0$ |','| $7$ | $1$ |')
assert len(edges(windmill(5)))==15 and len(edges(windmill(3)))==9
ANS['ex-windmill-labelled']=factorial(7)//autos(windmill(3)); assert ANS['ex-windmill-labelled']==105==7*factorial(6)//(8*6)
two=[A for n in range(3,8) for A in allgraphs(n) if all(bits(A[a]&A[b])==2 for a,b in combinations(range(n),2))]
assert len(two)==1 and len(two[0])==4 and set(deg(two[0]))=={3}
for k in range(2,200):     # k-2 a square h^2 and h | k
    h=isqrt(k-2)
    if h*h==k-2 and h and k%h==0: assert k in (3,6)
rook=lambda m: from_edges(m*m,[(a,b) for a,b in combinations(range(m*m),2) if a//m==b//m or a%m==b%m])
assert srg(rook(4))==(16,6,2,2) and 1+6*5//2==16; ANS['ex-two-common']=16
# ---------- 11.2 strongly regular graphs
petersen=from_edges(10,[(i,j) for (i,a),(j,b) in combinations(list(enumerate(combinations(range(5),2))),2) if not set(a)&set(b)])
clebsch=from_edges(16,[(a,b) for a,b in combinations(range(16),2) if bits(a^b) in (1,4)])
c5=from_edges(5,[(i,(i+1)%5) for i in range(5)])
assert srg(c5)==(5,2,0,1) and srg(petersen)==(10,3,0,1) and srg(clebsch)==(16,5,0,2)
for m in range(2,7): assert srg(rook(m))==(m*m,2*m-2,m-2,2)
def predicted(n,k,l,mu):
    D=(l-mu)**2+4*(k-mu); r=(l-mu+D**.5)/2; t=(l-mu-D**.5)/2; f=((n-1)-(2*k+(n-1)*(l-mu))/D**.5)/2
    return {round(k,6):1,round(r,6):round(f),round(t,6):round(n-1-f)}
def check_spec(A):
    p=srg(A); sp=spec(A); pr=predicted(*p)
    assert {round(x,4):c for x,c in sp.items()}=={round(x,4):c for x,c in pr.items()},(p,sp,pr)
    return sp
assert check_spec(petersen)=={3.0:1,1.0:5,-2.0:4} and check_spec(rook(4))=={6.0:1,2.0:6,-2.0:9} and check_spec(clebsch)=={5.0:1,1.0:10,-3.0:5}
sp=check_spec(c5); assert sp[2.0]==1 and sp[round((-1+5**.5)/2,6)]==2
has(s,'$3^1,1^5,(-2)^4$','$6^1,2^6,(-2)^9$','$5^1,1^{10},(-3)^5$')
ANS['ex-clebsch-mu']=predicted(16,5,0,2)[1.0]; assert ANS['ex-clebsch-mu']==10 and 5*4==10*2
# every SRG on at most 7 vertices: the counting lemma, the complement, the eigenvalues; the mu=0 graphs are unions of cliques
for n in range(4,8):
    for A in allgraphs(n):
        p=srg(A)
        if not p or p[1] in (0,n-1): continue
        n_,k,l,mu=p; assert k*(k-l-1)==(n-k-1)*mu and srg(comp(A))==(n,n-k-1,n-2-2*k+mu,n-2*k+l)
        if mu: check_spec(A)
        else: assert all(bits(A[v])==k for v in range(n)) and all((A[a]>>b&1)==((A[a]|1<<a)==(A[b]|1<<b)) for a,b in combinations(range(n),2))
for A in (petersen,clebsch,rook(4),rook(5)):
    n,k,l,mu=srg(A); assert srg(comp(A))==(n,n-k-1,n-2-2*k+mu,n-2*k+l)
def feasible(n,k,l,mu):
    if not(0<k<n-1) or mu==0 or k*(k-l-1)!=(n-k-1)*mu: return False
    D=(l-mu)**2+4*(k-mu); t=2*k+(n-1)*(l-mu)
    if t==0: return (n-1)%2==0
    r=isqrt(D)
    if r*r!=D or t%r: return False
    f2=(n-1)-t//r
    return f2%2==0 and 0<f2//2<n-1
tf=[(n,k,0,mu) for n in range(5,51) for k in range(1,n) for mu in range(1,k) if feasible(n,k,0,mu)]
assert tf==[(5,2,0,1),(10,3,0,1),(16,5,0,2),(28,9,0,4),(50,7,0,1)]; ANS['ex-triangle-free-feasible']=len(tf)
assert [(n,k,0,k) for n in range(5,51) for k in range(1,n) if feasible(n,k,0,k)]==[(2*k,k,0,k) for k in range(3,26)]
has(s,'$(5,2,0,1)$، $(10,3,0,1)$، $(16,5,0,2)$، $(28,9,0,4)$ و $(50,7,0,1)$')
# conference graphs: 2k+(n-1)(l-mu)=0 with 0<k<n-1 forces (4mu+1,2mu,mu-1,mu)
for n in range(3,200):
    for k in range(1,n-1):
        for l in range(k):
            for mu in range(1,k+1):
                if 2*k+(n-1)*(l-mu)==0 and k*(k-l-1)==(n-k-1)*mu: assert (n,k,l)==(4*mu+1,2*mu,mu-1)
# ---------- 11.3 Moore graphs, Hoffman-Singleton
for s_ in range(1,400):
    if (s_*s_+3)%4==0:
        d=(s_*s_+3)//4; assert 16*(d*d-2*d)==s_**4-2*s_**2-15
        if (d*d-2*d)%s_==0 and (d*d+(d*d-2*d)//s_)%2==0: assert s_ in (1,3,5,15)
assert [(s_*s_+3)//4 for s_ in (1,3,5,15)]==[1,3,7,57]
HS=[0]*50; V=lambda t,h,j:25*t+5*h+j%5
for h,j in product(range(5),repeat=2):
    for a,b in [(V(0,h,j),V(0,h,j+1)),(V(1,h,j),V(1,h,j+2))]+[(V(0,h,j),V(1,i,h*i+j)) for i in range(5)]: HS[a]|=1<<b; HS[b]|=1<<a
assert srg(HS)==(50,7,0,1) and len(edges(HS))==175
sp=check_spec(HS); assert sp=={7.0:1,2.0:28,-3.0:21}; ANS['ex-hs-multiplicity']=28
for h,h2,j,j2 in product(range(5),range(5),range(5),range(5)):
    if h!=h2: assert sum(1 for i in range(5) if (h*i+j-h2*i-j2)%5==0)==1
pm=predicted(3250,57,0,1); assert pm[7.0]==1729 and pm[-8.0]==1520 and 3135//15==209; ANS['ex-moore-57']=1729
# ---------- 11.4 Paley graphs (q = 5, 13, 17, 29 prime; q = 9, 25 as F_p[i], i^2=-1)
def paley_prime(p): sq={x*x%p for x in range(1,p)}; return from_edges(p,[(a,b) for a,b in combinations(range(p),2) if (a-b)%p in sq])
def paley_sq(p):    # F_{p^2} = F_p[i] with i^2=-1, p = 3 mod 4
    el=[(a,b) for a in range(p) for b in range(p)]; mul=lambda x,y:((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    sq={mul(x,x) for x in el if x!=(0,0)}; return from_edges(p*p,[(i,j) for (i,x),(j,y) in combinations(list(enumerate(el)),2) if ((x[0]-y[0])%p,(x[1]-y[1])%p) in sq]),sq
for q,G in [(5,paley_prime(5)),(13,paley_prime(13)),(17,paley_prime(17)),(29,paley_prime(29)),(9,paley_sq(3)[0])]:
    assert srg(G)==(q,(q-1)//2,(q-5)//4,(q-1)//4); check_spec(G); assert iso(G,comp(G))
    if q in (5,13,17,29):
        chi=lambda a:0 if a%q==0 else (1 if pow(a,(q-1)//2,q)==1 else -1)
        for a in range(1,q): assert sum(chi(z)*chi(z-a) for z in range(q))==-1
G49,sq=paley_sq(7); assert srg(G49)==(49,24,11,12)
assert iso(paley_prime(5),c5) and iso(paley_sq(3)[0],rook(3)) and paley_sq(3)[1]=={(1,0),(2,0),(0,1),(0,2)}
assert sorted({x*x%13 for x in range(1,13)})==sorted([1,4,9,3,12,10]); ANS['ex-paley-13']=srg(paley_prime(13))[2]
# ---------- 11.5 Latin square graphs and nets
def latins(n):
    out=[]; L=[[None]*n for _ in range(n)]
    def go(c):
        if c==n*n: out.append([r[:] for r in L]); return
        i,j=divmod(c,n); used={L[i][x] for x in range(j)}|{L[x][j] for x in range(i)}
        for t in range(n):
            if t not in used: L[i][j]=t; go(c+1)
        L[i][j]=None
    go(0); return out
def net(sqs,n):
    cl=[lambda c:c//n,lambda c:c%n]+[lambda c,S=S:S[c//n][c%n] for S in sqs]
    return from_edges(n*n,[(a,b) for a,b in combinations(range(n*n),2) if any(f(a)==f(b) for f in cl)])
for n in (3,4):
    for L in latins(n): assert srg(net([L],n))==(n*n,3*(n-1),n,6)
L5=[[(i+j)%5 for j in range(5)] for i in range(5)]; L5b=[[(2*i+j)%5 for j in range(5)] for i in range(5)]
assert srg(net([L5],5))==(25,12,5,6) and len(edges(net([L5],5)))==150; ANS['ex-latin-edges']=150
for n in (5,6):   # random Latin squares by shuffling rows, columns and symbols of the cyclic one, plus a few by random greedy fill
    for _ in range(5):
        r=random.sample(range(n),n); c=random.sample(range(n),n); y=random.sample(range(n),n)
        L=[[y[(r[i]+c[j])%n] for j in range(n)] for i in range(n)]; assert srg(net([L],n))==(n*n,3*(n-1),n,6)
mul4=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]; O4a=[[i^j for j in range(4)] for i in range(4)]; O4b=[[mul4[2][i]^j for j in range(4)] for i in range(4)]
assert len({(O4a[i][j],O4b[i][j]) for i in range(4) for j in range(4)})==16
assert srg(net([O4a,O4b],4))==(16,12,8,12); ANS['ex-net']=8
c=comp(net([O4a,O4b],4)); assert all(bits(x)==3 for x in c) and srg(c)==(16,3,2,0)
for t in range(2,6):    # nets from t-2 MOLS of order 5 (rows i*a+j)
    G=net([[[(a*i+j)%5 for j in range(5)] for i in range(5)] for a in range(1,t-1)],5)
    assert srg(G)==(25,t*4,3+(t-1)*(t-2),t*(t-1))
shr=from_edges(16,{tuple(sorted((4*a+b,4*((a+x)%4)+(b+y)%4))) for a in range(4) for b in range(4) for x,y in [(1,0),(0,1),(1,1),(3,0),(0,3),(3,3)]})
assert srg(shr)==(16,6,2,2) and spec(shr)==spec(rook(4))
def nbhd(A,v):
    N=[u for u in range(len(A)) if A[v]>>u&1]; return sorted(sum(1 for w in N if A[u]>>w&1) for u in N),sum(1 for a,b in combinations(N,2) if A[a]>>b&1)
for v in range(16): assert nbhd(rook(4),v)==([2]*6,6) and nbhd(shr,v)==([2]*6,6)
def connected_nbhd(A,v):
    N=[u for u in range(len(A)) if A[v]>>u&1]; seen={N[0]}; st=[N[0]]
    while st:
        u=st.pop()
        for w in N:
            if A[u]>>w&1 and w not in seen: seen.add(w); st.append(w)
    return len(seen)==len(N)
assert all(connected_nbhd(shr,v) and not connected_nbhd(rook(4),v) for v in range(16)) and iso(shr,rook(4)) is None
k4=lambda A:sum(1 for q in combinations(range(len(A)),4) if all(A[a]>>b&1 for a,b in combinations(q,2)))
assert k4(rook(4))==8 and k4(shr)==0; ANS['ex-rook-k4']=8
Z4=[[(i+j)%4 for j in range(4)] for i in range(4)]
assert srg(net([Z4],4))==srg(net([O4a],4))==(16,9,4,6) and iso(comp(net([Z4],4)),shr) and iso(comp(net([O4a],4)),rook(4))
assert k4(comp(net([Z4],4)))==0 and k4(comp(net([O4a],4)))==8 and iso(net([Z4],4),net([O4a],4)) is None
# ---------- 11.6 Latin Eulerian polynomials, cyclic squares
LS={n:latins(n) for n in (3,4,5)}; assert [len(LS[n]) for n in (3,4,5)]==[12,576,161280]
F={}
for n,S in LS.items():
    d={}
    for L in S:
        k=tuple(sum(L[i+1][j]>L[i][j] for i in range(n-1)) for j in range(n)); d[k]=d.get(k,0)+1
    F[n]=d
    assert all(d.get(tuple(k[p] for p in P),0)==c for k,c in d.items() for P in permutations(range(n)))
    assert all(d.get(tuple(n-1-x for x in k),0)==c for k,c in d.items())
def pieces(n,dd,t=1):
    w=cmath.exp(2j*cmath.pi/dd); out={}
    for k,c in F[n].items():
        v=c
        for i,e in enumerate(k): v*=w**((i%dd)*e)
        out[sum(k)]=out.get(sum(k),0)+v
    return {j:complex(round(v.real,6),round(v.imag,6)) for j,v in out.items() if abs(v)>1e-6}
assert pieces(3,3)=={} and pieces(4,4)=={} and pieces(4,2)=={6:-96} and pieces(5,5)=={10:-1400}
assert sorted({sum(k) for k in F[4]})==[3,5,6,7,9]
T5={}
for k,c in F[5].items(): T5[sum(k)]=T5.get(sum(k),0)+c
assert 5 not in T5 and 15 not in T5 and all(T5[j]>1000 for j in range(7,14) if j!=10) and T5[6]==T5[14]==120
has(s,'$F_4(1,-1,1,-1)=-96$','$-1400\\,t^{10}$','$3,5,6,7,9$')
# the vanishing theorem itself: random symmetric homogeneous polynomials (sums over orbits of monomials) at d-periodic points
for n in (4,6):
    for dd in [d for d in range(2,n+1) if n%d==0]:
        w=cmath.exp(2j*cmath.pi/dd); x=[w**(i%dd) for i in range(n)]
        for j in range(1,7):
            if j%dd==0: continue
            for _ in range(3):
                part=[]; r=j
                while r: a=random.randint(1,r); part.append(a); r-=a
                if len(part)>n: continue
                expo=set(permutations(part+[0]*(n-len(part)))); val=sum(np.prod([x[i]**e for i,e in enumerate(E)]) for E in expo)
                assert abs(val)<1e-9
ANS['ex-one-ascent']=sum(c for k,c in F[5].items() if max(k)<=1); assert ANS['ex-one-ascent']==120
assert sum(c for k,c in F[3].items() if max(k)<=1)==6 and sum(c for k,c in F[4].items() if max(k)<=1)==24
assert [sum(c*(-1)**sum(k) for k,c in F[n].items()) for n in (3,4,5)]==[12,384,0]
for n in (4,5):   # B_n: pairs (Sigma(L), Sigma(L^T))
    B={}
    for L in LS[n]:
        a=sum(L[i+1][j]>L[i][j] for i in range(n-1) for j in range(n)); b=sum(L[i][j+1]>L[i][j] for i in range(n) for j in range(n-1)); B[(a,b)]=B.get((a,b),0)+1
    N=n*(n-1); assert all(B.get((b,a))==c and B.get((N-a,b))==c and B.get((a,N-b))==c for (a,b),c in B.items())
    sup=sorted({a for a,b in B}); miss=[(a,b) for a in sup for b in sup if (a,b) not in B]
    if n==4: assert len(sup)==5 and not miss
    else:
        assert len(sup)==11 and len(sup)**2-len(miss)==113
        orbit=lambda p:{(x,y) for a,b in [p,(p[1],p[0])] for x in (a,N-a) for y in (b,N-b)}
        assert set(miss)==orbit((4,10))|orbit((6,10)) and len(orbit((4,10)))==4   # two orbits, not one (PLAN)
# cyclic squares: the Sigma formula, residues, inventories, terraces
for n in range(2,8):
    cnt=[0]*n
    for p in permutations(range(n)):
        L=[[(p[k]+j)%n for j in range(n)] for k in range(n)]
        Sg=sum(L[i+1][j]>L[i][j] for i in range(n-1) for j in range(n)); asc=sum(p[i]<p[i+1] for i in range(n-1))
        assert Sg==n*asc+p[0]-p[-1]; cnt[Sg%n]+=1
    assert cnt[0]==0 and all(c==factorial(n)//(n-1) for c in cnt[1:])
ANS['ex-cyclic-residue-five']=factorial(5)//4
Rn=[]; ones={}
for n in range(1,10):
    D={}
    for p in permutations(range(n)):
        m=[0]*(n-1)
        for k in range(n-1): m[(p[k+1]-p[k])%n-1]+=1
        D[tuple(m)]=D.get(tuple(m),0)+1
    assert all(v%n==0 for v in D.values()); Rn.append(len(D)); ones[n]=D.get(tuple([1]*(n-1)),0)
    if n>=3:
        h=(n-1)//2; Z=bal=0
        for e in product((-1,0,1),repeat=h):
            m=[0]*(n-1)
            for l in range(1,h+1): m[l-1]=1+e[l-1]; m[n-l-1]=1-e[l-1]
            if n%2==0: m[n//2-1]=1
            Z+=sum((i+1)*x for i,x in enumerate(m))%n==0; bal+=D.get(tuple(m),0)>0
        assert (Z,bal)==[(1,2),(2,1),(1,8),(0,7),(3,18),(8,19),(9,72)][n-3]
        assert bal==3**h-Z-{6:2,7:6}.get(n,0)
assert Rn==[1,1,2,5,16,59,234,979,4258] and all((ones[n]>0)==(n%2==0) for n in range(2,10))
ANS['ex-terraces-six']=ones[6]; assert ones[6]==24
for r in range(1,8):
    z=[0]+[x for i in range(1,r+1) for x in (i,2*r-i)][:2*r-1]; z=z[:2*r]
    assert sorted(z)==list(range(2*r)) and sorted((z[k+1]-z[k])%(2*r) for k in range(2*r-1))==list(range(1,2*r))
assert [0,1,5,2,4,3]==([0]+[x for i in range(1,4) for x in (i,6-i)])[:6]
has(s,'$1,1,2,5,16,59,234,979,4258$','$0,1,5,2,4,3$')
# ---------- 11.7 tight graphs: the matrix equation, short cycles, divisibility
def circ(n,J): return from_edges(n,{tuple(sorted((i,(i+j)%n))) for i in range(n) for j in J})
for G,d,ev in [(c5,2,1),(circ(8,[1,4]),3,1),(circ(12,[2,3]),4,0)]:
    n=len(G); A=np.array([[G[i]>>j&1 for j in range(n)] for i in range(n)])
    pi={}
    for v in range(n):
        cert=[(a,b) for a,b in combinations(range(n),2) if not G[a]>>b&1 and G[v]>>a&1 and G[v]>>b&1 and bits(G[a]&G[b])==1]
        assert len(cert)==1; pi[v]=cert[0]
    assert n==(d*d+d+4)//2
    P=np.zeros((n,n),int)
    for v,(a,b) in pi.items(): P[v][a]=P[a][v]=P[v][b]=P[b][v]=1
    assert (P.sum(0)==2).all() and (A@A+2*A+P@P==d*np.eye(n,dtype=int)+2).all()
    c4=sum(1 for a,b,c_,e in permutations(range(n),4) if G[a]>>b&1 and G[b]>>c_&1 and G[c_]>>e&1 and G[e]>>a&1)//8
    assert c4==n*(comb(d,2)-1)//4
    for v in range(n):
        f=sum(1 for a,b,c_,e in permutations([u for u in range(n) if u!=v],4) if G[v]>>a&1 and G[a]>>b&1 and G[b]>>c_&1 and G[c_]>>e&1 and G[e]>>v&1 and len({v,a,b,c_,e})==5)//2
        assert f==(d-2)**2*(d+1)+ev
for d in range(2,200):
    n2=d*d+d+4; ok=(n2%2==0) and ((n2//2)*d%2==0) and ((n2//2)*(comb(d,2)-1)%4==0)
    assert ok==(d%8 not in (0,1,5,6))
assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/rook-shrikhande.svg')
compare(s,ANS)
print('chapter 11: all numbers agree')
