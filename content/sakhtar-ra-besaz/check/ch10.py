# recomputes every number of chapter 10 (Lah numbers, the matrix calculus of Stirling-like triangles, Riordan arrays, Motzkin paths, continued fractions and Hankel determinants, Lucas' theorem and the Lucas property) by brute force and compares it with the text; also re-checks the cited claims of the Stirling-like, separable, chain-bases, A005773 and Lucas-property papers
from itertools import permutations,product,combinations
from math import comb,factorial,prod
from fractions import Fraction as Fr
import random,os,cmath
import mpmath
from answers import chapter,compare,has
s=chapter('ch10.md'); ANS={}
random.seed(10)
N=9
# ---------- Lah numbers by brute force: n people in k nonempty queues behind identical windows
def queues(n):
    cnt={}
    for p in permutations(range(n)):
        for cuts in range(1<<(n-1)):
            parts=[];cur=[p[0]]
            for i in range(1,n):
                if cuts>>(i-1)&1: parts.append(tuple(cur)); cur=[]
                cur.append(p[i])
            parts.append(tuple(cur)); key=frozenset(parts); cnt.setdefault(len(parts),set()).add(key)
    return {k:len(v) for k,v in cnt.items()}
Lah=lambda n,k: comb(n-1,k-1)*factorial(n)//factorial(k) if k>=1 else int(n==0)
for n in range(1,7):
    q=queues(n)
    for k in range(1,n+1): assert q[k]==Lah(n,k)
for n,row in [(3,[6,6,1]),(4,[24,36,12]),(5,[120,240,120]),(6,[720,1800,1200])]: assert [Lah(n,k) for k in (1,2,3)]==row
assert Lah(3,2)==6
def T(beta,N=N,alpha=lambda n,k:1,seed=(0,0)):
    a=[[0]*(N+1) for _ in range(N+1)]; a[seed[0]][seed[1]]=1
    for n in range(seed[0]+1,N+1):
        for k in range(min(n+seed[1]-seed[0],N)+1): a[n][k]=(alpha(n,k)*a[n-1][k-1] if k else 0)+beta(n,k)*a[n-1][k]
    return a
L=T(lambda n,k:n-1+k)
assert all(L[n][k]==Lah(n,k) for n in range(1,N+1) for k in range(1,n+1))
ANS['ex-lah-two']=Lah(5,2); assert Lah(5,2)==Lah(4,1)+6*Lah(4,2)==240
ANS['ex-lah-sum']=sum(Lah(4,k) for k in range(1,5)); assert ANS['ex-lah-sum']==73
# ---------- matrix calculus
def mm(A,B):
    n=len(A); return [[sum(A[i][j]*B[j][k] for j in range(n)) for k in range(n)] for i in range(n)]
I=[[int(i==j) for j in range(N+1)] for i in range(N+1)]
Dm=lambda A:[[(-1)**(i+j)*A[i][j] for j in range(len(A))] for i in range(len(A))]
c1=T(lambda n,k:n-1); S2=T(lambda n,k:k)
assert L==mm(c1,S2)
for _ in range(30):
    u=[None]+[random.randint(-5,5) for _ in range(N+1)]; v=[random.randint(-5,5) for _ in range(N+2)]
    E=T(lambda n,k:u[n]); H=T(lambda n,k:v[k])
    for n in range(N+1):        # pure regimes
        pol=[1]
        for i in range(1,n+1): pol=[(pol[j-1] if j else 0)+u[i]*(pol[j] if j<len(pol) else 0) for j in range(len(pol)+1)]
        assert pol==E[n][:n+1]
    def paths(n,k):
        if n==0: return int(k==0)
        return (paths(n-1,k-1) if k else 0)+v[k]*paths(n-1,k)
    assert all(H[n][k]==paths(n,k) for n in range(7) for k in range(n+1))
    P=T(lambda n,k:u[n]+v[k]); assert mm(E,H)==P
    Pi=T(lambda n,k:-v[n-1]-u[k+1]); assert mm(P,Pi)==I and mm(Pi,P)==I
    assert Dm(P)==T(lambda n,k:-u[n]-v[k])
    kap=random.randint(-3,3); u2=[None]+[v[n-1]+kap for n in range(1,N+2)]
    P2=T(lambda n,k:u2[n]+v[k]); assert mm(P2,Dm(P2))==I
assert mm(L,Dm(L))==I and Dm(L)[4][2]==36; ANS['ex-lah-inverse']=Dm(L)[4][2]
assert mm(S2,T(lambda n,k:-(n-1)))==I
Q=T(lambda n,k:(n-1)**2+k*k); assert Q[5][:6]==[0,1700,2900,840,60,1] and mm(Q,Dm(Q))==I
ANS['ex-square-weights']=Q[5][1]
for f in (lambda i:2*i+1,lambda i:i*i-3,lambda i:7):
    A=T(lambda n,k:f(n-k)); assert all(A[n][k]==comb(n,k)*prod(f(i) for i in range(1,n-k+1)) for n in range(N+1) for k in range(n+1))
ANS['ex-height-weights']=T(lambda n,k:2*(n-k)+1)[4][2]; assert ANS['ex-height-weights']==90
E1=T(lambda n,k:n); assert mm(E1,T(lambda n,k:k-1))==L and E1[3][:4]==[6,11,6,1]
assert all(E1[n][k]==c1[n+1][k+1] for n in range(N) for k in range(n+1))
has(s,'0,1700,2900,840,60,1','$6,11,6,1$')
# Stirling-like paper: Lemma 4.1 (the operations on the linear family), the invariant ab, Theorem 4.5
def lin(a,b,c,seed=(0,0),M=N): return T(lambda n,k:a*n+b*k+c,M,seed=seed)
def shift(A,m,r): return [[A[m+i][r+j] for j in range(N-4)] for i in range(N-4)]
def inv(A):
    n=len(A); X=[[Fr(int(i==j)) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i):
            X[i][j]=-sum(A[i][l]*X[l][j] for l in range(j,i))
    return [[int(x) for x in r] for r in X]
cut=lambda A,m=N-4:[r[:m] for r in A[:m]]
for a,b,c in product(range(-2,3),range(-2,3),range(-4,5)):
    A=lin(a,b,c)
    assert inv(cut(A))==cut(lin(-b,-a,b-a-c))
    assert Dm(A)==lin(-a,-b,-c)
    assert shift(lin(a,b,c,(1,0)),1,0)==cut(lin(a,b,c+a)) and shift(lin(a,b,c,(0,1)),0,1)==cut(lin(a,b,c+b))
    for g in [(-b,-a,b-a-c),(-a,-b,-c),(a,b,c+a),(a,b,c+b)]: assert g[0]*g[1]==a*b
for a in range(-3,4):
    G=lin(a,-a,0); assert all(G[n][k]==a**(n-k)*factorial(n)//factorial(k) for n in range(N+1) for k in range(n+1))
    for c,c2 in product(range(-3,4),repeat=2): assert mm(lin(a,-a,c),lin(a,-a,c2))==lin(a,-a,c+c2+a)
# ---------- Riordan arrays and Motzkin paths
def ser_mul(a,b,M=N+3): return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(M)]
def riordan(g,f,M=N+3):
    D=[[0]*M for _ in range(M)]; p=g[:M]
    for k in range(M):
        for n in range(M): D[n][k]=p[n]
        p=ser_mul(p,f,M)
    return D
def prefixes(n):
    h=[0]*(n+1)
    for w in product((1,0,-1),repeat=n):
        y=0;ok=True
        for st in w:
            y+=st
            if y<0: ok=False;break
        if ok: h[y]+=1
    return h
Mot=[sum(1 for w in product((1,0,-1),repeat=n) if all(sum(w[:i+1])>=0 for i in range(n)) and sum(w)==0) for n in range(N+3)]
assert Mot[:6]==[1,1,2,4,9,21]; ANS['ex-motzkin-four']=Mot[4]
xM=[0]+Mot[:-1]; D=riordan(Mot,xM)
for n in range(9): assert prefixes(n)==D[n][:n+1]
assert D[3][:4]==[4,5,3,1] and D[4][:5]==[9,12,9,4,1] and D[5][:6]==[21,30,25,14,5,1]
assert [sum(D[n]) for n in range(6)]==[1,2,5,13,35,96]; ANS['ex-motzkin-prefix']=sum(D[5])
for n in range(N+1):
    for k in range(n+1): assert D[n+1][k+1]==D[n][k]+D[n][k+1]+D[n][k+2]
    assert D[n+1][0]==D[n][0]+D[n][1]
Pas=riordan([1]*(N+3),[0]+[1]*(N+2)); assert all(Pas[n][k]==comb(n,k) for n in range(N+3) for k in range(N+3))
for n in range(N+1):
    for k in range(n+1): assert Pas[n+1][k+1]==Pas[n][k]+Pas[n][k+1]
Pi=riordan([(-1)**n for n in range(N+3)],[0]+[(-1)**n for n in range(N+2)]); assert mm(Pas,Pi)==[[int(i==j) for j in range(N+3)] for i in range(N+3)]
assert all(Pi[n][k]==(-1)**(n-k)*comb(n,k) for n in range(N+3) for k in range(n+1))
Cat=[comb(2*n,n)//(n+1) for n in range(N+3)]; DC=riordan(Cat,[0]+Cat[:-1])
assert DC[4][1]==14; ANS['ex-ballot']=DC[4][1]
assert Fr(2,5)*comb(7,3)==14 and comb(7,3)==35
for n in range(N+1):
    for k in range(n+1): assert DC[n+1][k+1]==sum(DC[n][k:])
# Riordan product rule and inverse on random arrays
for _ in range(5):
    g=[1]+[random.randint(-3,3) for _ in range(N+2)]; f=[0,1]+[random.randint(-3,3) for _ in range(N+1)]
    h=[2]+[random.randint(-3,3) for _ in range(N+2)]; l=[0,-1]+[random.randint(-3,3) for _ in range(N+1)]
    def compose(a,b):   # a(b) with b(0)=0
        r=[0]*(N+3); p=[1]+[0]*(N+2)
        for c in a: r=[x+c*y for x,y in zip(r,p)]; p=ser_mul(p,b)
        return r
    assert mm(riordan(g,f),riordan(h,l))==riordan(ser_mul(g,compose(h,f)),compose(l,f))
# ---------- continued fractions, LGV, Hankel determinants
def det(A):
    A=[[Fr(x) for x in r] for r in A]; n=len(A); d=Fr(1)
    for i in range(n):
        p=next((r for r in range(i,n) if A[r][i]!=0),None)
        if p is None: return 0
        if p!=i: A[i],A[p]=A[p],A[i]; d=-d
        d*=A[i][i]
        for r in range(i+1,n):
            m=A[r][i]/A[i][i]
            for c in range(i,n): A[r][c]-=m*A[i][c]
    return d
def moments(b,lam,M):
    out=[]
    for n in range(M):
        cur={0:1}
        for _ in range(n):
            nx={}
            for h,w in cur.items():
                for dh,ww in ((1,1),(0,b[h]),(-1,lam[h] if h else 0)):
                    if h+dh>=0 and ww: nx[h+dh]=nx.get(h+dh,0)+w*ww
            cur=nx
        out.append(cur.get(0,0))
    return out
def cf(b,lam,M):    # the J-fraction as a power series, truncated
    G=[1]+[0]*(M-1)
    for k in range(M,-1,-1):
        den=[1]+[0]*(M-1); den[1]-=b[k] if M>1 else 0
        x2G=[0,0]+[lam[k+1]*c for c in G[:M-2]]; den=[a-c for a,c in zip(den,x2G)]
        inv_=[Fr(1)]+[Fr(0)]*(M-1)
        for n in range(1,M): inv_[n]=-sum(den[i]*inv_[n-i] for i in range(1,n+1))
        G=inv_
    return [int(x) for x in G]
for _ in range(4):
    b=[random.randint(-2,3) for _ in range(30)]; lam=[0]+[random.randint(1,3) for _ in range(30)]
    mu=moments(b,lam,12); assert mu==cf(b,lam,12)
    for n in range(1,6): assert det([[mu[i+j] for j in range(n)] for i in range(n)])==prod(lam[i]**(n-i) for i in range(1,n))
assert moments([0]*30,[1]*30,12)==[Cat[n//2] if n%2==0 else 0 for n in range(12)] and moments([1]*30,[1]*30,12)==Mot[:12]
def bell(n):
    B=[1]
    for m in range(n): B.append(sum(comb(m,i)*B[i] for i in range(m+1)))
    return B
Bl=bell(16); assert moments([k+1 for k in range(30)],list(range(30)),14)==Bl[:14]
for n in range(1,7): assert det([[Bl[i+j] for j in range(n)] for i in range(n)])==prod(factorial(k) for k in range(n))
ANS['ex-bell-hankel']=int(det([[Bl[i+j] for j in range(4)] for i in range(4)])); assert ANS['ex-bell-hankel']==12
assert Mot[0]*Mot[2]-Mot[1]**2==1
Cat=[comb(2*n,n)//(n+1) for n in range(30)]; sh=[int(det([[Cat[i+j+1] for j in range(n)] for i in range(n)])) for n in range(1,9)]
assert sh==[1]*8 and moments([2]*30,[1]*30,14)==Cat[1:15]; ANS['ex-catalan-shifted']=sh[-1]
# LGV for n=3 on the Motzkin lattice: enumerate non-intersecting families directly
def mpaths(x0,x1):
    out=[]
    def go(x,y,pts):
        if x==x1:
            if y==0: out.append(pts)
            return
        for d in (1,0,-1):
            if y+d>=0: go(x+1,y+d,pts+[(x+1,y+d)])
    go(x0,0,[(x0,0)]); return out
fam=0
for sg in permutations(range(3)):
    for P in product(*[mpaths(-i,sg[i]) for i in range(3)]):
        if all(not(set(P[i])&set(P[j])) for i,j in combinations(range(3),2)): fam+=1; assert sg==(0,1,2) and P[2]==[(-2,0),(-1,1),(0,2),(1,1),(2,0)]
assert fam==1
for _ in range(20):   # Desnanot-Jacobi
    n=random.randint(3,6); A=[[random.randint(-4,4) for _ in range(n)] for _ in range(n)]
    sub=lambda R,C:[[A[i][j] for j in range(n) if j not in C] for i in range(n) if i not in R]
    assert det(A)*det(sub({0,n-1},{0,n-1}))==det(sub({0},{0}))*det(sub({n-1},{n-1}))-det(sub({0},{n-1}))*det(sub({n-1},{0}))
# A005773: Hankel period 6 to n=40, a_n = Motzkin prefixes of length n-1, the shifted determinants and endpoint totals
MP=[sum(prefixes(n)) for n in range(12)]
Mot=[1,1]
for n in range(2,90): Mot.append(((2*n+1)*Mot[-1]+3*(n-1)*Mot[-2])//(n+2))
def mp(n):
    cur={0:1}
    for _ in range(n):
        nx={}
        for h,w in cur.items():
            for d in (1,0,-1):
                if h+d>=0: nx[h+d]=nx.get(h+d,0)+w
        cur=nx
    return sum(cur.values())
a=[1]+[mp(n-1) for n in range(1,90)]
assert a[:10]==[1,1,2,5,13,35,96,267,750,2123] and MP==a[1:13]
per={0:0,1:1,2:1,3:0,4:-1,5:-1}
for n in range(1,41): assert det([[a[i+j] for j in range(n)] for i in range(n)])==per[n%6]
for n in range(1,31):
    assert det([[a[i+j+1] for j in range(n)] for i in range(n)])==1
    d2=det([[a[i+j+2] for j in range(n)] for i in range(n)]); assert d2==round(2*mpmath.cos((n-1)*mpmath.pi/3))
    d3=det([[a[i+j+3] for j in range(n)] for i in range(n)]); assert d3==[2*n+1,2*n+3,2*n+2][n%3]
    assert det([[MP[i+j] for j in range(min(n,6))] for i in range(min(n,6))])==1
for n in range(1,80): assert a[n+1]==3*a[n]-Mot[n-1]
for n in range(1,12):    # ground-level flats in two colours: 3^n paths, endpoint totals mod 3
    cur={0:1}
    for _ in range(n):
        nx={}
        for h,w in cur.items():
            for d,m in ((1,1),(0,2 if h==0 else 1),(-1,1)):
                if h+d>=0: nx[h+d]=nx.get(h+d,0)+w*m
        cur=nx
    E=[sum(w for h,w in cur.items() if h%3==r) for r in range(3)]
    assert sum(E)==3**n and E==[3**(n-1)+a[n],3**(n-1),3**(n-1)-a[n]]
d4=[int(det([[a[i+j+4] for j in range(n)] for i in range(n)])) if n else 1 for n in range(31)]
assert d4[1]==13
for n in range(31):   # Theorem 2.32 of the Riordan-arrays paper: 2n/3+1, 2n^2+19n/3+14/3, 2n^2+17n/3+11/3 and their negatives
    f=[Fr(2*n,3)+1,2*n*n+Fr(19*n+14,3),2*n*n+Fr(17*n+11,3)][n%3]
    assert d4[n]==(f if n%6<3 else -f)
has(s,'$2n+1$، $2n+3$ و $2n+2$','$3^{n-1}+a_n$، $3^{n-1}$ و $3^{n-1}-a_n$','$1,1,0,-1,-1,0$')
# ---------- Lucas' theorem and the Lucas property
def dig(n,p):
    o=[]
    while n: o.append(n%p); n//=p
    return o
PR=[p for p in range(2,400) if all(p%d for d in range(2,int(p**.5)+1))]
for p in PR[:6]:
    for m in range(80):
        for n in range(m+1):
            md,nd=dig(m,p),dig(n,p); nd+= [0]*(len(md)-len(nd))
            assert comb(m,n)%p==prod(comb(x,y) for x,y in zip(md,nd))%p
assert dig(10,3)==[1,0,1] and dig(4,3)==[1,1] and comb(10,4)==210 and 210%3==0
assert dig(123,5)==[3,4,4] and dig(41,5)==[1,3,1] and 4*4*3==48 and comb(123,41)%5==3; ANS['ex-lucas-mod-five']=3
def lucas_ok(a,M):
    for p in PR:
        if p>M: break
        for n in range(1,M+1):
            if a(n)%p!=prod(a(d) for d in dig(n,p))%p: return False
    return True
seven=[lambda n:1,lambda n:(-1)**n,lambda n:2**n,lambda n:(-2)**n,lambda n:int(n==0),
       lambda n:comb(n,n//2) if n%2==0 else 0,lambda n:(-1)**(n//2)*comb(n,n//2) if n%2==0 else 0]
for f in seven: assert lucas_ok(f,300) and all(abs(f(n))<=2**n for n in range(300))
assert lucas_ok(lambda n:comb(2*n,n),200)
fib=[1,1]
for _ in range(20): fib.append(fib[-1]+fib[-2])
assert fib[5]==8 and dig(5,2)==[1,0,1] and fib[1]*fib[0]*fib[1]==1 and not lucas_ok(lambda n:fib[n],6)
Pn=lambda n:prod(p for p in PR+[q for q in range(400,1001) if all(q%d for d in range(2,int(q**.5)+1))] if p<=n)
bad=[n for n in range(1,1001) if not Pn(n)>2**(n+1)]; ANS['ex-primorial']=max(bad)+1
assert ANS['ex-primorial']==29 and Pn(28)==223092870 and 223092870<2**29
has(s,'$P_{28}=223092870<2^{29}$')
# ---------- separable triangles (paper claims)
def Ufun(P,Q,M):
    U=[0,1]
    for _ in range(M): U.append(P*U[-1]-Q*U[-2])
    return U
def sep(u,v,M):
    A=[[0]*(M+1) for _ in range(M+1)]; A[0][0]=1
    for n in range(1,M+1):
        for k in range(n+1): A[n][k]=(u[n-k]*A[n-1][k-1] if k else 0)+v[k]*A[n-1][k]
    return A
for P,Q,t in [(2,1,1),(1,-1,0),(1,-1,1),(3,2,1),(5,4,2),(3,1,0),(2,-3,5)]:
    U=Ufun(P,Q,20); u=[U[j+1]-(P-t)*U[j] for j in range(15)]; v=[U[i+1]-t*U[i] for i in range(15)]
    A=sep(u,v,10); fac=lambda n:prod(U[1:n+1])
    assert all(A[n][k]*fac(k)*fac(n-k)==fac(n) for n in range(11) for k in range(n+1))
import sympy
x=sympy.symbols('x')
for P,Q in [(2,1),(3,1),(3,2),(4,4),(5,6),(4,3)]:
    for s_ in (1,2,3):
        U=Ufun(P,Q,30); w=[U[k+s_] for k in range(20)]; A=sep(w,w,12)
        for n in range(1,13):
            pol=sympy.Poly(sum(A[n][k]*x**k for k in range(n+1)),x)
            assert sympy.polys.polytools.count_roots(pol,-sympy.oo,0)==pol.degree()
E2=sep([k+1 for k in range(20)],[k+1 for k in range(20)],8)   # Eulerian numbers A(n+1,k)
def eul(n,k): return sum(1 for p in permutations(range(n)) if sum(p[i]>p[i+1] for i in range(n-1))==k)
assert all(E2[n][k]==eul(n+1,k) for n in range(6) for k in range(n+1))
qq=sympy.symbols('q'); t_=sympy.symbols('t')
qint=lambda m:sum(qq**i for i in range(m))
for n in range(1,6):
    w=[qint(k+1) for k in range(10)]; A=sep(w,w,n)
    B=sympy.expand(sum(qq**comb(k+1,2)*A[n][k]*t_**k for k in range(n+1)))
    perm=0
    for p in permutations(range(n+1)):
        des=[i+1 for i in range(n) if p[i]>p[i+1]]; perm+=t_**len(des)*qq**sum(des)
    assert sympy.expand(B-perm)==0
mpmath.mp.dps=60
for q_,s_ in [(2,1),(2,2),(3,1),(Fr(3,2),1)]:
    w=[sum(Fr(q_)**i for i in range(k+s_)) for k in range(14)]; A=sep(w,w,10)
    for n in range(1,11):
        co=[Fr(q_)**(comb(k+1,2)+(s_-1)*k)*A[n][k] for k in range(n+1)]
        r=mpmath.polyroots([mpmath.mpf(c.numerator)/c.denominator for c in co[::-1]],maxsteps=400,extraprec=400)
        r=sorted(r,key=lambda z:abs(z)); assert all(abs(mpmath.im(z))<1e-20 and mpmath.re(z)<0 for z in r)
        assert all(abs(r[i+1])>q_*abs(r[i]) for i in range(n-1))
# ---------- chain bases: the Gram matrix of k! S(n,k) S(m,k)
S2=T(lambda n,k:k,12)
Gm=lambda n,m:sum(factorial(k)*S2[n][k]*S2[m][k] for k in range(13))
ss,tt=sympy.symbols('s t'); ser=sympy.series(sympy.exp((sympy.exp(ss)-1)*(sympy.exp(tt)-1)),ss,0,9).removeO()
for n in range(9):
    cn=sympy.series(sympy.expand(ser).coeff(ss,n),tt,0,9).removeO()
    for m in range(9): assert sympy.Rational(Gm(n,m),factorial(n)*factorial(m))==cn.coeff(tt,m)
for n in range(1,9): assert det([[Gm(i,j) for j in range(n)] for i in range(n)])==prod(factorial(k) for k in range(n))
assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/lgv-paths.svg')
compare(s,ANS)
print('chapter 10: all numbers agree')
