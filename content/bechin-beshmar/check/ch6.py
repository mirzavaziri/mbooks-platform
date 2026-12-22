# recomputes every number of chapter 6 (permanents and rook polynomials) and compares it with the text
from itertools import permutations,combinations
from math import comb,factorial,prod
import random
from answers import chapter,compare,has
s=chapter('ch06.md'); ANS={}
def per(A): n=len(A); return sum(prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def ryser(A): n=len(A); return (-1)**n*sum((-1)**len(S)*prod(sum(A[i][j] for j in S) for i in range(n)) for k in range(n+1) for S in combinations(range(n),k))
W=[[1,1,0,0],[1,0,1,0],[0,1,1,1],[0,0,1,1]]; assert per(W)==ryser(W)==3
assert sorted(p for p in permutations(range(4)) if all(W[i][p[i]] for i in range(4)))==[(0,2,1,3),(1,0,2,3),(1,0,3,2)]
A3=[[1,1,0],[1,1,1],[0,1,1]]; ANS['ex-per-three']=per(A3); assert per(A3)==ryser(A3)==3
assert [prod(sum(A3[i][j] for j in S) for i in range(3)) for S in [(0,1,2),(0,1),(0,2),(1,2),(0,),(1,),(2,)]]==[12,4,2,4,0,1,0]
random.seed(6)
for _ in range(100):
    n=random.randint(1,6); M=[[random.randint(-2,3) for _ in range(n)] for _ in range(n)]; assert per(M)==ryser(M)
    i,k=random.sample(range(n),2) if n>1 else (0,0); M2=[r[:] for r in M]; M2[i],M2[k]=M2[k],M2[i]; assert per(M2)==per(M)
assert per([[1,1],[1,1]])==2 and per([[1,1],[0,0]])==0
for n in range(1,7):
    J=[[1]*n for _ in range(n)]; assert per(J)==factorial(n)==sum((-1)**(n-k)*comb(n,k)*k**n for k in range(n+1))
    assert per([[int(i!=j) for j in range(n)] for i in range(n)])==round(factorial(n)*sum((-1)**k/factorial(k) for k in range(n+1)))
T=lambda n:[[int(abs(i-j)<=1) for j in range(n)] for i in range(n)]
ANS['ex-per-tridiagonal']=per(T(8)); assert [per(T(n)) for n in range(1,9)]==[1,2,3,5,8,13,21,34]
band=[[int(abs(i-j)<=2) for j in range(10)] for i in range(10)]
ANS['ex-per-workshop']=ryser(band); assert ANS['ex-per-workshop']==sum(all(abs(p[i]-i)<=2 for i in range(10)) for p in permutations(range(10)))
assert 20*2**20<3*10**7 and factorial(20)>2*10**18
# rook polynomials
def rooks(cells,n): return [sum(len({c[0] for c in S})==k and len({c[1] for c in S})==k for S in combinations(cells,k)) for k in range(n+1)]
def strip(r):
    while len(r)>1 and r[-1]==0: r=r[:-1]
    return r
def mul(a,b): c=[0]*(len(a)+len(b)-1); [c.__setitem__(i+j,c[i+j]+x*y) for i,x in enumerate(a) for j,y in enumerate(b)]; return c
assert strip(rooks([(0,0)],1))==[1,1] and strip(rooks([(0,0),(0,1),(1,0),(1,1)],2))==[1,4,2]
for _ in range(60):   # deletion of a cell, product for disjoint boards
    n=random.randint(2,5); cells=[(i,j) for i in range(n) for j in range(n) if random.random()<.5]
    if not cells: continue
    c=random.choice(cells); rest=[x for x in cells if x!=c]; Bc=[x for x in cells if x[0]!=c[0] and x[1]!=c[1]]
    a=rooks(cells,n); b=rooks(rest,n); d=[0]+rooks(Bc,n)[:n]; assert a==[x+y for x,y in zip(b,d)]
    avoid=sum(all((i,p[i]) not in cells for i in range(n)) for p in permutations(range(n)))
    assert avoid==sum((-1)**k*a[k]*factorial(n-k) for k in range(n+1))==per([[int((i,j) not in cells) for j in range(n)] for i in range(n)])
two=[(0,0),(0,1),(1,0),(1,1),(2,2)]; r=strip(rooks(two,4)); assert r==[1,5,6,2]==mul([1,4,2],[1,1])
assert sum((-1)**k*r[k]*factorial(4-k) for k in range(4))==4==sum(p[0] in (2,3) and p[1] in (2,3) and p[2]!=2 for p in permutations(range(4)))
st=strip(rooks([(0,0),(1,0),(1,1)],2)); ANS['ex-rook-staircase']=st[1]; assert st==[1,3,1]
cells6=[(i,j) for i in range(6) for j in (i,5-i)]; r6=rooks(cells6,6); assert r6==mul(mul([1,4,2],[1,4,2]),[1,4,2])==[1,12,54,112,108,48,8]
ANS['ex-rook-two-diag']=sum((-1)**k*r6[k]*factorial(6-k) for k in range(7)); assert ANS['ex-rook-two-diag']==80==sum(all(p[i]!=i and p[i]!=5-i for i in range(6)) for p in permutations(range(6)))
# van der Waerden and Bregman
import math
assert 24*(3/4)**4<8<9<10<6**(4/3)<11 and abs(24*(3/4)**4-7.59)<.01 and abs(6**(4/3)-10.90)<.01
ANS['ex-vdw-bound']=math.ceil(720*(5/6)**6); assert ANS['ex-vdw-bound']==242 and abs(720*(5/6)**6-241.1)<.05
ANS['ex-bregman-bound']=math.floor(24**1.5); assert abs(24**1.5-117.6)<.05
def avoid(n,*ps):
    forb=[{p[i] for p in ps} for i in range(n)]; dp={0:1}
    for i in range(n):
        nd={}
        for m,c in dp.items():
            for j in range(n):
                if not m>>j&1 and j not in forb[i]: nd[m|1<<j]=nd.get(m|1<<j,0)+c
        dp=nd
    return sum(dp.values())
third6={avoid(6,tuple(range(6)),z) for z in permutations(range(6)) if all(z[i]!=i for i in range(6))}; assert third6=={80,82}
for n in range(3,9):   # van der Waerden and Bregman on random regular 0-1 matrices (sums of disjoint permutations)
    for _ in range(5):
        k=random.randint(1,n-1); rows=[list(range(n))]
        while len(rows)<k:
            p=list(range(n)); random.shuffle(p)
            if all(p[i]!=r[i] for r in rows for i in range(n)): rows.append(p)
        M=[[int(any(r[i]==j for r in rows)) for j in range(n)] for i in range(n)]; v=ryser(M)
        assert factorial(n)*(k/n)**n-1e-9<=v<=math.factorial(k)**(n/k)+1e-9
# three-line Latin rectangles and the fourth symbol for n = 7, exhaustively up to relabelling
def L3(n): return factorial(n)*sum(avoid(n,tuple(range(n)),z) for z in permutations(range(n)) if all(z[i]!=i for i in range(n)))
assert [L3(n) for n in (3,4,5,6)]==[12,576,66240,15321600]
def parts(n,mn=2):
    if n==0: yield []; return
    for k in range(mn,n+1):
        for r in parts(n-k,k): yield [k]+r
def rep(t):
    z=[0]*sum(t); s0=0
    for l in t:
        for i in range(l): z[s0+i]=s0+(i+1)%l
        s0+=l
    return tuple(z)
four7=set()
for t in parts(7):
    z=rep(t)
    for w in permutations(range(7)):
        if all(w[i]!=i and w[i]!=z[i] for i in range(7)): four7.add(avoid(7,tuple(range(7)),z,w))
assert four7=={144,148}
compare(s,ANS); has(s,'$2177$','$15321600$','$144$ یا $148$','$80$ یا $82$')
print('ok:',len(ANS),'numeric answers, Ryser and permanents, rook polynomials, van der Waerden/Bregman, 3-line rectangles, fourth symbol for n=7 exhaustive')
