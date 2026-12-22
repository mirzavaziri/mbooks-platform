# recomputes every number of chapter 5 (inclusion–exclusion and Möbius) and compares it with the text
from itertools import permutations,combinations,product
from math import comb,factorial
from sympy import divisors,mobius,factorint
from answers import chapter,compare,has
s=chapter('ch05.md'); ANS={}
def avoid(n,*ps): return sum(all(w[i]!=p[i] for p in ps for i in range(n)) for w in permutations(range(n)))
def ctype(z):
    seen=set();t=[]
    for i in range(len(z)):
        if i not in seen:
            c=0;j=i
            while j not in seen: seen.add(j);j=z[j];c+=1
            t.append(c)
    return tuple(sorted(t,reverse=True))
T4={}
for z in permutations(range(4)): T4.setdefault(ctype(z),set()).add(avoid(4,tuple(range(4)),z))
assert T4=={(1,1,1,1):{9},(2,1,1):{4},(3,1):{3},(2,2):{4},(4,):{2}}
fixed=lambda p:sum(p[i]==i for i in range(len(p)))
def e_formula(n,r): S=[factorial(n)//factorial(k) for k in range(n+1)]; return sum((-1)**(k-r)*comb(k,r)*S[k] for k in range(r,n+1))
for n in range(1,7):
    for r in range(n+1): assert e_formula(n,r)==sum(fixed(p)==r for p in permutations(range(n)))
assert e_formula(4,1)==8 and 24-24+12-4==8
ANS['ex-two-fixed']=e_formula(5,2); assert ANS['ex-two-fixed']==20==60-60+30-10
S5=[factorial(5)//factorial(k) for k in range(6)]; part=[sum((-1)**k*S5[k] for k in range(t+1)) for t in range(6)]
assert part==[120,0,60,40,45,44] and all((p>=44) if t%2==0 else (p<=44) for t,p in enumerate(part))
# Bonferroni on random set systems
import random; random.seed(5)
for _ in range(200):
    m=random.randint(1,5); X=[frozenset(i for i in range(m) if random.random()<.4) for _ in range(random.randint(1,12))]
    S=[sum(1 for x in X for T in combinations(range(m),k) if set(T)<=x) for k in range(m+1)]; e0=sum(1 for x in X if not x)
    for t in range(m+1):
        v=sum((-1)**k*S[k] for k in range(t+1)); assert (v<=e0) if t%2 else (v>=e0)
ANS['ex-guard-swap']=avoid(4,(0,1,2,3),(1,0,2,3))
ANS['ex-surjections']=sum((-1)**i*comb(3,i)*(3-i)**5 for i in range(4)); assert ANS['ex-surjections']==len({f for f in product(range(3),repeat=5) if set(f)=={0,1,2}})==243-96+3
# rook numbers, Kaplansky, Touchard, the ménage problem
def circ(m,k): return sum(all((b-a)%m not in (1,m-1) for a,b in combinations(S,2)) for S in combinations(range(m),k))
def line(m,k): return sum(all(abs(b-a)>1 for a,b in combinations(S,2)) for S in combinations(range(m),k))
for m in range(1,11):
    for k in range(0,m): assert line(m,k)==comb(m-k+1,k) and (m<3 or k==0 or circ(m,k)*(m-k)==m*comb(m-k,k)) and (m<3 or k==0 or circ(m,k)==comb(m-k,k)+comb(m-k-1,k-1))
ANS['ex-circle-six']=circ(6,2); assert circ(6,2)==9 and circ(6,3)==2
def U(n): return 2 if n==0 else sum((-1)**k*2*n*comb(2*n-k,k)*factorial(n-k)//(2*n-k) for k in range(n+1))
shift=lambda n:tuple((i+1)%n for i in range(n))
for n in range(2,8): assert U(n)==avoid(n,tuple(range(n)),shift(n))
def board_rooks(cells,n): return [sum(len({c[0] for c in S})==k and len({c[1] for c in S})==k for S in combinations(cells,k)) for k in range(n+1)]
cells4=[(i,i) for i in range(4)]+[(i,(i+1)%4) for i in range(4)]; r4=board_rooks(cells4,4); assert r4==[1,8,20,16,2]
ANS['ex-menage-four']=sum((-1)**k*r4[k]*factorial(4-k) for k in range(5)); assert ANS['ex-menage-four']==2==U(4)
assert [U(n) for n in range(3,8)]==[1,2,13,80,579] and [2*factorial(n)*U(n) for n in range(3,8)]==[12,96,3120,115200,5836320]
def menage(n):
    c=0
    for st in (0,1):
        for wo in permutations(range(n)):
            for me in permutations(range(n)):
                seat={('w',wo[i]):(st+2*i)%(2*n) for i in range(n)}; seat.update({('m',me[i]):(st+2*i+1)%(2*n) for i in range(n)})
                c+=all((seat[('w',k)]-seat[('m',k)])%(2*n) not in (1,2*n-1) for k in range(n))
    return c
ANS['ex-menage-three']=menage(3); assert [menage(n) for n in (3,4)]==[12,96]
celL=[(i,i) for i in range(5)]+[(i,i+1) for i in range(4)]; rL=board_rooks(celL,5); assert rL==[comb(10-k,k) for k in range(6)]==[1,9,28,35,15,1]
ANS['ex-rook-line']=sum((-1)**k*rL[k]*factorial(5-k) for k in range(6)); assert ANS['ex-rook-line']==16==sum(all(w[i]!=i and w[i]!=i+1 for i in range(5)) for w in permutations(range(5)))
# Möbius functions computed from the definition
def mu_table(P,le):
    mu={}
    for x in P:
        up=sorted([y for y in P if le(x,y)],key=lambda y:sum(le(z,y) for z in P))
        for y in up: mu[x,y]=1 if y==x else -sum(mu[x,z] for z in up if le(z,y) and z!=y)
    return mu
dle=lambda a,b:b%a==0
m12=mu_table(divisors(12),dle); assert [m12[1,d] for d in divisors(12)]==[1,-1,-1,0,1,0]
for n in (12,60,72,210,360):
    mt=mu_table(divisors(n),dle); assert all(v==mobius(b//a) for (a,b),v in mt.items())
    # inversion in both directions
    assert all(sum(mt[z,b] for z in divisors(n) if a<=z and z%a==0 and b%z==0)==(a==b) for a in divisors(n) for b in divisors(n) if b%a==0)
m60=mu_table(divisors(60),dle); ANS['ex-mobius-sixty']=m60[2,30]; assert m60[1,60]==0 and m60[2,30]==1
sle=lambda a,b:a&b==a; mb=mu_table(list(range(16)),sle); assert all(v==(-1)**bin(b&~a).count('1') for (a,b),v in mb.items())
ch=list(range(6)); mc=mu_table(ch,lambda a,b:a<=b); assert all(v==(1 if b==a else -1 if b==a+1 else 0) for (a,b),v in mc.items())
pent={('0','0'),('0','a'),('0','b'),('0','c'),('0','1'),('a','a'),('a','b'),('a','1'),('b','b'),('b','1'),('c','c'),('c','1'),('1','1')}
mp=mu_table(['0','a','b','c','1'],lambda x,y:(x,y) in pent); ANS['ex-mobius-pentagon']=mp['0','1']; assert mp['0','b']==0 and mp['0','1']==1
# necklaces, connected graphs, the partition lattice
def A(n,q=2): return sum(mobius(n//d)*q**d for d in divisors(n))
def aperiodic(n,q=2): return sum(1 for w in product(range(q),repeat=n) if len({w[i:]+w[:i] for i in range(n)})==n)
assert A(6)==54==aperiodic(6) and 2**6-2**3-2**2+2==54 and A(6)//6==9
ANS['ex-aperiodic-four']=A(4)//4; assert A(4)==12==aperiodic(4) and sorted({min(w[i:]+w[:i] for i in range(4)) for w in product('ab',repeat=4) if len({w[i:]+w[:i] for i in range(4)})==4})==[('a','a','a','b'),('a','a','b','b'),('a','b','b','b')]
ANS['ex-necklace-three']=A(7,3)//7; assert A(7,3)==3**7-3==aperiodic(7,3) and ANS['ex-necklace-three']==312
def conn(n):
    E=list(combinations(range(n),2)); c=0
    for m in range(1<<len(E)):
        par=list(range(n))
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for k,(a,b) in enumerate(E):
            if m>>k&1: par[f(a)]=f(b)
        c+=len({f(x) for x in range(n)})==1
    return c
C=[conn(n) for n in range(1,6)]; assert C==[1,1,4,38,728]
for n in range(1,6): assert 2**comb(n,2)==sum(comb(n-1,k-1)*C[k-1]*2**comb(n-k,2) for k in range(1,n+1))
ANS['ex-connected-four']=C[3]; assert 64==8+6+12+38
def setparts(xs):
    if not xs: yield []; return
    for p in setparts(xs[1:]):
        for i in range(len(p)): yield p[:i]+[[xs[0]]+p[i]]+p[i+1:]
        yield [[xs[0]]]+p
for n in range(1,6):
    P=[frozenset(frozenset(b) for b in p) for p in setparts(list(range(n)))]
    ref=lambda a,b:all(any(x<=y for y in b) for x in a)
    bot=frozenset(frozenset([i]) for i in range(n)); top=frozenset([frozenset(range(n))])
    mt=mu_table(P,ref); assert mt[bot,top]==(-1)**(n-1)*factorial(n-1)
# research boxes: double derangements by sign sums, the factorization poset of 12
def dd_formula(lengths): return sum(U(abs(sum(e*l for e,l in zip(eps,lengths)))) for eps in product((1,-1),repeat=len(lengths)))//2
for n in range(2,8):
    for z in permutations(range(n)):
        t=ctype(z)
        if 1 not in t and n<=6: assert dd_formula(t)==avoid(n,tuple(range(n)),z)
assert dd_formula((2,2))==4 and dd_formula((6,))==dd_formula((4,2))==dd_formula((2,2,2))==80
def facts(n,mn=2):
    if n==1: yield (); return
    for d in range(mn,n+1):
        if n%d==0:
            for r in facts(n//d,d): yield (d,)+r
def coarse(x):
    out=set()
    def go(i,g):
        if i==len(x): out.add(tuple(sorted(eval('*'.join(map(str,b))) for b in g))); return
        for b in g: b.append(x[i]); go(i+1,g); b.pop()
        g.append([x[i]]); go(i+1,g); g.pop()
    go(0,[]); return out
F12=list(facts(12)); assert sorted(F12)==sorted([(12,),(2,6),(3,4),(2,2,3)])
mu={}
for x in sorted(F12,key=len): mu[x]=1 if x==(12,) else -sum(mu[y] for y in coarse(x) if y!=x)
assert [mu[(12,)],mu[(2,6)],mu[(3,4)],mu[(2,2,3)]]==[1,-1,-1,1] and sum(map(abs,mu.values()))==4
compare(s,ANS); has(s,'$115200$','$5836320$','$728$','$-6$')
print('ok:',len(ANS),'numeric answers, guards table, exactly-r and Bonferroni, rook numbers and Touchard, ménage seatings, Möbius functions, necklaces, connected graphs, double derangements, factorizations of 12')
