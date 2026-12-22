# recomputes every number of chapter 9 (subspaces and Gaussian coefficients, echelon forms, unimodality, Maya diagrams and the triple product, Rogers-Ramanujan, Ramanujan's congruences, the box game) by brute force and compares it with the text; also re-checks the cited claims of the box-game, designated-summands, Guo-Krattenthaler and meta-counting papers
from itertools import combinations,product,permutations
from math import comb,gcd,prod
from functools import lru_cache
import re,os,random
from answers import chapter,compare,has
s=chapter('ch09.md'); ANS={}
sec=lambda a,b=None: s[s.index('## ۹.'+a):s.index('## ۹.'+b) if b else len(s)]
def gauss(n,k,q):
    if k<0 or k>n: return 0
    a=b=1
    for i in range(k): a*=q**(n-i)-1; b*=q**(i+1)-1
    return a//b
def box(n,k):     # coefficients of [n choose k]_q from partitions in the k x (n-k) box
    c=[0]*(k*(n-k)+1)
    def go(i,mx,t):
        if i==k: c[t]+=1; return
        for v in range(mx+1): go(i+1,v,t+v)
    go(0,n-k,0); return c
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): c[i+j]+=x*y
    return c
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def trim(a):
    a=a[:]
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def pdiv(a,b):
    a=a[:]; out=[0]*(len(a)-len(b)+1)
    for i in range(len(out)-1,-1,-1):
        c=a[i+len(b)-1]
        if c%b[-1]: return None
        c//=b[-1]; out[i]=c
        for j,x in enumerate(b): a[i+j]-=c*x
    return out if not any(a) else None
qint=lambda m:[1]*m
def gpoly(n,k):
    c=[1]
    for i in range(k):
        a,b=n-i,i+1; d=c+[0]*a
        for j in range(len(c)): d[j+a]-=c[j]
        for j in range(b,len(d)): d[j]+=d[j-b]
        while d and d[-1]==0: d.pop()
        c=d
    return c
# 9.1 the lamp table: all subspaces of F_2^n by brute force
def subspaces(n,q):
    z=frozenset([tuple([0]*n)]); S={z}; fr=[z]; V=list(product(range(q),repeat=n))
    while fr:
        nf=[]
        for W in fr:
            for v in V:
                if v not in W:
                    U=frozenset(tuple((w[i]+c*v[i])%q for i in range(n)) for w in W for c in range(q))
                    if U not in S: S.add(U); nf.append(U)
        fr=nf
    return S
dim=lambda W,q: round(__import__('math').log(len(W),q))
t=re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',sec('۱','۲'),re.M); assert len(t)==5
for n,a,b,c in t:
    n=int(n); L=subspaces(n,2); d=[dim(W,2) for W in L]
    assert int(a)==d.count(1)==2**n-1 and int(b)==d.count(2)==(2**n-1)*(2**(n-1)-1)//3 and int(c)==len(L)
    assert all(d.count(k)==gauss(n,k,2)==d.count(n-k) for k in range(n+1))
assert [7*6//6,15*14//6,31*30//6]==[7,35,155] and gauss(6,4,2)==651
ANS['ex-lamps-three']=gauss(6,3,2); assert 63*31*15//21==1395==sum(1 for W in subspaces(6,2) if len(W)==8)
L43=subspaces(4,3); ANS['ex-lamps-three-states']=sum(1 for W in L43 if len(W)==3); assert ANS['ex-lamps-three-states']==40==gauss(4,1,3)
# 9.2 Gaussian coefficients, echelon forms, q-binomial theorem
for n in range(8):
    for k in range(n+1):
        bx=box(n,k)
        for q in (2,3,5,7): assert sum(c*q**i for i,c in enumerate(bx))==gauss(n,k,q)
def rref(rows,q,n):
    A=[list(r) for r in rows]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(A)) if A[i][c]%q),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; inv=pow(A[r][c],q-2,q); A[r]=[x*inv%q for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]%q: f=A[i][c]; A[i]=[(x-f*y)%q for x,y in zip(A[i],A[r])]
        piv.append(c+1); r+=1
    return tuple(piv),tuple(map(tuple,A[:r]))
for n,k,q in [(5,2,2),(4,2,3),(5,3,2),(4,1,3)]:
    seen={}
    for W in subspaces(n,q):
        if len(W)!=q**k: continue
        B=sorted(W); P,M=rref(B,q,n); assert len(P)==k
        assert all(rref(rows,q,n)[1]==M for rows in [random.sample(B,len(B)) for _ in range(3)])
        seen.setdefault(P,set()).add(M)
    assert len(seen)==comb(n,k)
    for P,Ms in seen.items():
        lam=[n-k-(c-i) for i,c in enumerate(P,1)]; assert all(lam[i]>=lam[i+1] for i in range(k-1)) and 0<=lam[-1] and lam[0]<=n-k and len(Ms)==q**sum(lam)
assert [5-2-(c-i) for i,c in enumerate((2,4),1)]==[2,1]
lam=[3-(c-i) for i,c in enumerate((1,3,4),1)]; assert lam==[3,2,2]; ANS['ex-pivot-stars']=sum(lam)
ANS['ex-ordered-bases']=(8-1)*(8-2)*(8-4)
assert sum(1 for M in product(range(2),repeat=9) if rref([M[0:3],M[3:6],M[6:9]],2,3)[0]==(1,2,3))==168
for n in range(8):      # q-binomial theorem, as polynomials in t whose coefficients are polynomials in q
    L=[[1]]
    for i in range(n):
        new=[[0]]*(len(L)+1)
        for j,c in enumerate(L): new[j]=padd(new[j],c); new[j+1]=padd(new[j+1],[0]*i+c)
        L=new
    for k in range(n+1): assert trim(L[k])==trim([0]*comb(k,2)+box(n,k))
assert box(3,2)==[1,1,1] and box(5,2)==[1,1,2,2,2,1,1]
assert sum(a*b for a,b in combinations([1,2,4,8],2))==2*gauss(4,2,2)==70; ANS['ex-q-binomial-two']=70
for n in range(1,9):
    for k in range(1,n+1):
        assert padd(box(n-1,k-1),[0]*k+box(n-1,k))==box(n,k) or trim(padd(box(n-1,k-1),[0]*k+box(n-1,k)))==box(n,k)
for m in range(5):
    for n in range(5):
        for k in range(m+n+1):
            r=[0]
            for j in range(k+1):
                if j<=m and k-j<=n: r=padd(r,[0]*((m-j)*(k-j))+pmul(box(m,j),box(n,k-j)))
            assert trim(r)==box(m+n,k)
assert all((pdiv(gpoly(n,k),qint(n)) is not None)==(gcd(n,k)==1) for n in range(2,30) for k in range(1,n))
# 9.3 unimodality
def unimodal(a):
    i=0
    while i+1<len(a) and a[i]<=a[i+1]: i+=1
    while i+1<len(a) and a[i]>=a[i+1]: i+=1
    return i==len(a)-1
assert all(box(n,k)==gpoly(n,k) for n in range(13) for k in range(n+1)) and all(unimodal(gpoly(n,k)) and gpoly(n,k)==gpoly(n,k)[::-1] for n in range(40) for k in range(n+1))
b84=box(8,4); assert b84==[1,1,2,3,5,5,7,7,8,7,7,5,5,3,2,1,1]; has(s,'1,1,2,3,5,5,7,7,8,7,7,5,5,3,2,1,1'); ANS['ex-middle-coefficient']=max(b84)
assert b84[8]==8 and len([p for p in [(4,4),(4,3,1),(4,2,2),(4,2,1,1),(3,3,2),(3,3,1,1),(3,2,2,1),(2,2,2,2)] if sum(p)==8])==8
import numpy as np
for N in range(1,7):      # DU - UD = (N-2k) I, and U injective below the middle
    for k in range(N):
        A=[frozenset(c) for c in combinations(range(N),k)]; B=[frozenset(c) for c in combinations(range(N),k+1)]
        U=np.array([[1 if a<b else 0 for a in A] for b in B]); C=[frozenset(c) for c in combinations(range(N),k-1)] if k>0 else []
        UD=(np.array([[1 if c<a else 0 for c in C] for a in A])@np.array([[1 if c<a else 0 for a in A] for c in C])) if C else np.zeros((len(A),len(A)),int)
        assert (U.T@U-UD==(N-2*k)*np.eye(len(A),dtype=int)).all()
        if 2*k<N: assert np.linalg.matrix_rank(U)==len(A)
def orbits(perms,X,k):
    seen=set(); c=0
    for S in combinations(X,k):
        S=frozenset(S)
        if S in seen: continue
        c+=1
        for g in perms: seen.add(frozenset(g[x] for x in S))
    return c
def grid_group(r,c):
    cells=[(i,j) for i in range(r) for j in range(c)]; G=[]
    for rp in permutations(range(r)):
        for cps in product(list(permutations(range(c))),repeat=r):
            G.append({(i,j):(rp[i],cps[i][j]) for (i,j) in cells})
    return cells,G
for r,c in [(2,3),(2,2),(3,2)]:
    cells,G=grid_group(r,c); assert [orbits(G,cells,m) for m in range(r*c+1)]==box(r+c,r)
cells,G=grid_group(2,3); ANS['ex-grid-orbits']=orbits(G,cells,3)
V3=list(product((0,1),repeat=3)); cube=[]
for pm in permutations(range(3)):
    for fl in product((0,1),repeat=3): cube.append({v:tuple(v[pm[i]]^fl[i] for i in range(3)) for v in V3})
co=[orbits(cube,V3,m) for m in range(9)]; assert co==[1,1,3,3,6,3,3,1,1] and unimodal(co); ANS['ex-cube-orbits']=sum(co)
N4=[[1 if i in b else 0 for i in range(4)] for b in combinations(range(4),2)]; M=np.array(N4); assert (M.T@M==2*np.eye(4,dtype=int)+np.ones((4,4),int)).all()
# 9.4 Maya diagrams and the triple product
LOW=-40
def energy_charge(S):     # S: set of integers >= LOW, everything below LOW is in S
    A=[x for x in S if x>0]; B=[-t for t in range(LOW,1) if t not in S]
    return sum(A)+sum(B),len(A)-len(B),A,B
def lam_of(S,k):
    srt=sorted(S,reverse=True); return [x for x in [s_-(k-i) for i,s_ in enumerate(srt)] if x]
for _ in range(300):
    S=set(range(LOW,random.randint(-5,5)))
    for __ in range(random.randint(0,8)):
        cand=[y for y in S if y>LOW+5 and y+1 not in S and y<12]
        if cand:
            x=random.choice(cand); y=x+1; E0,K0,_,_=energy_charge(S); S.remove(x); S.add(y); E1,K1,_,_=energy_charge(S); assert K1==K0 and (E1-E0==1)
    E,k,A,B=energy_charge(S); lm=lam_of(S,k); assert all(lm[i]>=lm[i+1] for i in range(len(lm)-1)) and E==k*(k+1)//2+sum(lm)
S=set(range(LOW,0))|{1,4}; E,k,A,B=energy_charge(S); assert (E,k,sorted(A),B)==(5,1,[1,4],[0]) and lam_of(S,1)==[3,1]
S=set(range(LOW,-1))|{0,2,5}; E,k,A,B=energy_charge(S); assert (k,sorted(A),B,lam_of(S,1))==(1,[2,5],[1],[4,2,1]); ANS['ex-maya-read']=E; assert E==8
M_=30
def series_triple():      # coefficients of q^m (m<M_) as dicts z^k -> coefficient, of prod (1-q^n)(1+z q^n)(1+z^-1 q^(n-1))
    P=[{} for _ in range(M_)]; P[0]={0:1}
    def mulf(P,f):    # f: list of (power of q, power of z, coefficient)
        R=[{} for _ in range(M_)]
        for m,d in enumerate(P):
            for zk,c in d.items():
                for a,b,e in f:
                    if m+a<M_: R[m+a][zk+b]=R[m+a].get(zk+b,0)+c*e
        return R
    for n in range(1,M_+1): P=mulf(P,[(0,0,1),(n,0,-1)]); P=mulf(P,[(0,0,1),(n,1,1)]); P=mulf(P,[(0,0,1),(n-1,-1,1)])
    return [{k:v for k,v in d.items() if v} for d in P]
TP=series_triple()
for m in range(M_): assert TP[m]=={k:1 for k in range(-M_,M_) if k*(k+1)//2==m}
def euler(Mx):
    c=[1]+[0]*Mx
    for n in range(1,Mx+1):
        for i in range(Mx,n-1,-1): c[i]-=c[i-n]
    return c
E_=euler(200); assert all(E_[m]==sum((-1)**k for k in range(-20,21) if k*(3*k-1)//2==m) for m in range(201)); ANS['ex-pentagonal-coef']=E_[22]
cube_=pmul(pmul(E_[:120],E_[:120]),E_[:120])[:120]; assert all(cube_[m]==sum((-1)**k*(2*k+1) for k in range(20) if k*(k+1)//2==m) for m in range(120)); ANS['ex-jacobi-cube']=cube_[10]
G_=[1]+[0]*99
for n in range(1,51):
    G_=pmul(G_,[1]+[0]*(2*n-1)+[-1])[:100]
    inv=[1 if i%(2*n-1)==0 else 0 for i in range(100)]; G_=pmul(G_,inv)[:100]
assert all(G_[m]==(1 if any(k*(k+1)//2==m for k in range(20)) else 0) for m in range(100))
# 9.5 Rogers-Ramanujan
def parts(n,ok):
    p=[1]+[0]*n
    for a in range(1,n+1):
        if ok(a):
            for m in range(a,n+1): p[m]+=p[m-a]
    return p
def gap2(n,mn):
    out=[]
    def go(rem,mx,acc):
        if rem==0: out.append(tuple(acc)); return
        for v in range(min(rem,mx),mn-1,-1): go(rem-v,v-2,acc+[v])
    go(n,n,[]); return out
R1=parts(60,lambda a:a%5 in(1,4)); R2=parts(60,lambda a:a%5 in(2,3))
assert all(len(gap2(n,1))==R1[n] and len(gap2(n,2))==R2[n] for n in range(61))
tr=re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',sec('۵','۶'),re.M); assert len(tr)==6
for n,a,b in tr: assert int(a)==len(gap2(int(n),1)) and int(b)==R1[int(n)]
assert sorted(gap2(9,1))==sorted([(9,),(8,1),(7,2),(6,3),(5,3,1)])
def plist(n,ok):
    out=[]
    def go(rem,mx,acc):
        if rem==0: out.append(acc); return
        for v in range(min(rem,mx),0,-1):
            if ok(v): go(rem-v,v,acc+[v])
    go(n,n,[]); return out
assert sorted(map(tuple,plist(9,lambda a:a%5 in(1,4))))==sorted([(9,),(6,1,1,1),(4,4,1),(4,1,1,1,1,1),(1,)*9])
assert sorted(gap2(10,2))==sorted([(10,),(8,2),(7,3),(6,4)]) and sorted(map(tuple,plist(10,lambda a:a in(2,3,7,8))))==sorted([(8,2),(7,3),(3,3,2,2),(2,2,2,2,2)])
ANS['ex-rr-second']=len(gap2(10,2)); ANS['ex-rr-thirty']=len(gap2(30,1)); assert R1[30]==117
for n in range(1,8):        # q^{n^2}/(q)_n counts exactly n parts with gaps >= 2
    c=[0]*61
    for p_ in gap2(0,1): pass
    for m in range(61): c[m]=sum(1 for p_ in gap2(m,1) if len(p_)==n)
    atmost=parts(60,lambda a:a<=n); assert all(c[m]==(atmost[m-n*n] if m>=n*n else 0) for m in range(61))
mu=[11-5,6-3,3-1]; assert mu==[6,3,2]; ANS['ex-rr-staircase']=sum(mu)
# 9.6 Ramanujan's congruences and designated summands
P=parts(600,lambda a:True)
assert (P[4],P[9],P[14])==(5,30,135) and all(P[5*n+4]%5==0 for n in range(119)) and all(P[7*n+5]%7==0 for n in range(85)) and all(P[11*n+6]%11==0 for n in range(54))
ANS['ex-p-twentyfour']=P[24]; ANS['ex-p-nineteen']=P[19]; assert P[24]==1575 and P[19]==490
assert all(24*(1+j*(3*j-1)//2+k*(k+1)//2)==(6*j-1)**2+3*(2*k+1)**2+20 for j in range(-9,10) for k in range(10))
assert {(x*x+3*y*y)%5 for x in range(5) for y in range(5) if (x*x+3*y*y)%5==0 and (x%5 or y%5)}==set()
NN=302
def smul(a,b,Mo):
    c=[0]*NN
    for i,x in enumerate(a):
        if x:
            for j in range(NN-i): c[i+j]=(c[i+j]+x*b[j])%Mo if Mo else c[i+j]+x*b[j]
    return c
PDs=[1]+[0]*(NN-1)
for t_ in range(1,NN):
    fac=[0]*NN; fac[0]=1
    for m in range(1,NN):
        if t_*m<NN: fac[t_*m]=m
    PDs=smul(PDs,fac,0)
assert PDs[:9]==[1,1,3,5,10,15,28,41,69] and all(PDs[3*n+2]%3==0 for n in range(100)); ANS['ex-designated-product']=PDs[5]
alt=[1]+[0]*(NN-1)
for t_ in range(1,NN):
    for e_,sg in [(6,1),(1,-1),(2,-1),(3,-1)]:
        if sg==1: alt=[alt[i]-(alt[i-6*t_] if i>=6*t_ else 0) for i in range(NN)]
        else:
            for i in range(e_*t_,NN): alt[i]+=alt[i-e_*t_]
assert alt==PDs
A3=smul(smul(PDs,PDs,0),PDs,0); assert all(A3[3*n+1]%3==0 and A3[3*n+2]%3==0 for n in range(100))
def classify(e,kmax):
    Mo=3**e; good=[]; Pw=[1]+[0]*(NN-1); Fm=[x%Mo for x in PDs]
    for k in range(1,kmax+1):
        Pw=smul(Pw,Fm,Mo)
        if all(Pw[3*n+2]%Mo==0 for n in range((NN-2)//3)): good.append(k)
    return good
for e in (1,2,3,4): Mo=3**e; assert classify(e,2*Mo)==[k for k in range(1,2*Mo+1) if k%Mo in (0,(-5)%Mo)]
assert classify(5,243)==[243]
A2=smul(PDs,PDs,0); assert all(A2[24*n+23]%64==0 for n in range(12)) and all(A2[18*n+15]%32==0 for n in range(16))
# 9.7 the box game
def grundy_k(k,Nmax):
    d=k-1; unit=lambda i:[1 if t==i-1 else 0 for t in range(d)] if 1<=i<=d else [0]*d
    V=[tuple(unit(i-1)[t]-unit(i)[t]-unit(j-1)[t]+unit(j)[t] for t in range(d)) for i in range(1,k+1) for j in range(i+1,k+1)]
    pts=[]
    def gen(t,acc,w):
        if t==d: pts.append(tuple(acc)); return
        x=0
        while w+(t+1)*x<=Nmax: gen(t+1,acc+[x],w+(t+1)*x); x+=1
    gen(0,[],0); pts.sort(key=lambda x: sum((i+1)*(k-i-1)*x[i] for i in range(d))); g={}
    for x in pts:
        st={g[y] for v in V for y in [tuple(a+b for a,b in zip(x,v))] if min(y)>=0}; m=0
        while m in st: m+=1
        g[x]=m
    return g
first=lambda k,N,g=None: (lambda g: [n for n in range(1,N+1) if g[tuple([n]+[0]*(k-2))]])(grundy_k(k,N))
g2=grundy_k(2,60); assert all(g2[(a,)]==(a//2)%2 for (a,) in g2) and first(2,40)==[n for n in range(1,41) if n%4 in (2,3)]
T=[[0,0,1],[0,1,2],[1,2,2]]; g3=grundy_k(3,90); assert all(g3[(a,b)]==T[a%3][b%3] for (a,b) in g3) and first(3,60)==[n for n in range(1,61) if n%3==2]
assert all(len({T[(a+i)%3][(a+d+i)%3] for i in range(3)})==3 for a in range(3) for d in range(3))
def brute_game(n,k):     # Sprague-Grundy values on actual partitions with at most k rows (k=None: unbounded)
    @lru_cache(None)
    def g(lam):
        lam=list(lam); out=set(); r=len(lam)
        for i in range(r):
            for j in range(i+1,(r+1 if k is None or r<k else r)):
                mu=lam+[0] if j==r else lam[:]; mu[i]-=1; mu[j]+=1
                if all(mu[t]>=mu[t+1] for t in range(len(mu)-1)): out.add(g(tuple(x for x in mu if x)))
        m=0
        while m in out: m+=1
        return m
    return g
for n in range(1,25):
    gg=brute_game(n,3)
    def allparts(n,mx,r):
        if n==0: yield (); return
        if r==0: return
        for v in range(min(n,mx),0,-1):
            for rest in allparts(n-v,v,r-1): yield (v,)+rest
    for lam in allparts(n,n,3):
        l3=list(lam)+[0]*(3-len(lam)); assert gg(lam)==T[(l3[0]-l3[1])%3][(l3[1]-l3[2])%3]
assert brute_game(7,3)((5,2))==T[3%3][2%3]==1; ANS['ex-three-rows-value']=1; assert brute_game(7,3)((5,1,1))==0
unb=[n for n in range(1,31) if brute_game(n,None)((n,))]; assert unb==[2,5,7,9,13,14,16,17,22,24]; ANS['ex-unbounded-rows']=sum(1 for n in unb if n<=20)
g4=grundy_k(4,60)
def F4(a,b,c):
    m=min(a,c); t=abs(a-c); return 2*(b%2)+(m+(b if t<=2 else 0)+(1 if t==2 else 0))%2
EXC={(0,(1,2)):2,(0,(2,1)):2,(1,(0,0)):0,(1,(0,1)):1,(1,(1,0)):1,(1,(0,3)):1,(1,(3,0)):1,(1,(1,2)):3,(1,(2,1)):3,(1,(2,3)):4,(1,(3,2)):4}
assert all(g4[x]==EXC.get((x[1]%2,(x[0],x[2])),F4(*x)) for x in g4) and max(g4.values())==4 and g4[(2,1,3)]==4 and len(EXC)==11
assert all(g4[(n,0,0)]==(1 if n==2 else 0) for n in range(1,61)) and all(g4[x]==g4[x[::-1]] for x in g4 if x[::-1] in g4)
W5=[2,5,7,9,10,12,14,17,20,24,27,53,58,63,73,78,83,88,98,113,151,156,161,166,171,176,181,186]
assert first(5,100)==[n for n in W5 if n<=100] and len(W5)==28
assert first(6,60)==[2,5,14,17,21,29,33,36,38,41,46,49,57]
has(s,'$28$ مقدار','$186$','$(6,4,3,0)$','یازده کلاس استثنایی')
# 9.8 Guo-Krattenthaler and parity-unimodality
gkq=lambda m: pdiv(pdiv(gpoly(6*m,m),qint(2*m-1)),qint(3*m-1))
for n in (1,2):
    Pn=gkq(5*n); neg=[i for i,x in enumerate(Pn) if x<0]; assert neg==[1,125*n*n-25*n+3] and all(Pn[i]==-1 for i in neg)
def pu(Pm):
    Q=Pm[:]; Q[1]+=1; Q[-2]+=1; ev,od=Q[0::2],Q[1::2]
    return unimodal(ev) and unimodal(od) and ev==ev[::-1] and od==od[::-1]
for m in range(9,41):
    if m%5 in (2,3): continue
    Pm=gkq(m); assert len(Pm)-1==5*m*m-5*m+4 and [i for i,x in enumerate(Pm) if x<0]==[1,len(Pm)-2] and pu(Pm)
assert not pu(gkq(5)) and sum(x<0 for x in gkq(4))>2 and sum(x<0 for x in gkq(6))>2 and sum(x<0 for x in gkq(5))==2
# meta-counting: q-binomial quotients and free actions
def field(p,e,mod):
    els=[tuple(t) for t in product(range(p),repeat=e)]
    add=lambda x,y: tuple((a+b)%p for a,b in zip(x,y))
    def mul(x,y):
        r=[0]*(2*e-1)
        for i,a in enumerate(x):
            for j,b in enumerate(y): r[i+j]=(r[i+j]+a*b)%p
        for i in range(2*e-2,e-1,-1):
            c=r[i]; r[i]=0
            for t_ in range(e): r[i-e+t_]=(r[i-e+t_]+c*mod[t_])%p
        return tuple(r[:e])
    return els,add,mul
def cyc(perm):
    seen=set(); out=[]
    for x in range(len(perm)):
        if x not in seen:
            L=0; y=x
            while y not in seen: seen.add(y); y=perm[y]; L+=1
            out.append(L)
    return out
def free_ks(perms,n):
    bad=set()
    for Pm in perms:
        if any(Pm[i]!=i for i in range(n)):
            sm={0}
            for L in cyc(Pm): sm|={a+L for a in sm}
            bad|=sm
    return {k for k in range(n+1) if k not in bad}
for p_,e_,mod in [(3,1,[0]),(7,1,[0]),(11,1,[0]),(19,1,[0]),(23,1,[0]),(3,3,[1,1,0]),(31,1,[0]),(43,1,[0]),(47,1,[0]),(59,1,[0]),(67,1,[0]),(71,1,[0]),(79,1,[0]),(83,1,[0])]:
    els,add,mul=field(p_,e_,mod); idx={x:i for i,x in enumerate(els)}; z=els[0]; r=len(els)
    sq={mul(x,x) for x in els if x!=z}; G=[[idx[add(mul(a,x),b)] for x in els] for a in sq for b in els]; assert len(G)==comb(r,2)
    two=set()      # sharply 2-homogeneous
    for g in G: two.add(frozenset((g[0],g[1])))
    assert len(two)==comb(r,2)
    fr=free_ks(G,r); g2_=gpoly(r,2); assert {k for k in range(2,r-1) if pdiv(gpoly(r,k),g2_) is not None}=={k for k in range(2,r-1) if k in fr}
els,add,mul=field(2,5,[1,0,1,0,0]); idx={x:i for i,x in enumerate(els)}; z=els[0]; one=(1,0,0,0,0)
def pw(x,m):
    r_=one
    for _ in range(m): r_=mul(r_,x)
    return r_
G=[[idx[add(mul(a,pw(x,2**s_)),b)] for x in els] for a in els if a!=z for b in els for s_ in range(5)]; assert len(G)==32*31*5
fr=free_ks(G,32); assert sorted(k for k in range(4,29) if k in fr)==[9,13,19,23] and sorted(k for k in range(4,29) if pdiv(gpoly(32,k),gpoly(32,3)) is not None)==[9,23]
assert pdiv(gpoly(8,4),gpoly(8,3)) is None
has(s,'$k=9,23$','$k=9,13,19,23$','$r\\le83$')
for f_ in ('echelon-box','maya-diagram'): assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+f'/../figures/{f_}.svg')
compare(s,ANS)
print('chapter 9: all numbers agree')
