# recomputes every number of chapter 8 (factorizations, incidence algebra, Weisner, crosscut, bond lattice, Birkhoff, divisor topologies, the Mobius function of factorizations) by brute force and compares it with the text; also re-checks the cited claims of the factorization, divisor-topology and pivot papers
from itertools import combinations,product,permutations
from math import comb,factorial as f,prod,gcd
from fractions import Fraction as Fr
from collections import Counter
from functools import lru_cache
import re,os
from answers import chapter,compare,has
s=chapter('ch08.md'); ANS={}
sec=lambda a,b=None: s[s.index('## ۸.'+a):s.index('## ۸.'+b) if b else len(s)]
lcm=lambda a,b:a*b//gcd(a,b)
def bottom(n):
    out=[];d=2
    while n>1:
        while n%d==0: out.append(d); n//=d
        d+=1
    return tuple(sorted(out,reverse=True))
def facts(n):
    out=[]
    def go(n,mn,acc):
        if n==1: out.append(tuple(sorted(acc,reverse=True))); return
        for d in range(mn,n+1):
            if n%d==0 and (d==n or d*d<=n): go(n//d,d,acc+[d])
    go(n,2,[]); return out
def setparts(lst):
    if not lst: yield []; return
    a=lst[0]
    for p in setparts(lst[1:]):
        for i in range(len(p)): yield p[:i]+[[a]+p[i]]+p[i+1:]
        yield [[a]]+p
srt=lambda x: tuple(sorted(x,reverse=True))
@lru_cache(None)
def coars(x): return frozenset(srt(prod(b) for b in p) for p in setparts(list(x)))
@lru_cache(None)
def mu(x):        # mu(x, n) in F(n), straight from the definition (x sorted)
    return 1 if len(x)==1 else -sum(mu(y) for y in coars(x) if y!=x)
leq=lambda y,z: z in coars(y)
# 8.1 the opening table
t=re.findall(r'^\| \$(\d+)\$ \| \$([\d,]+)\$ \| \$(\d+)\$ \| \$(-?\d+)\$ \|$',sec('۱','۲'),re.M); assert len(t)==10
for n,cards,k,m in t:
    n=int(n); assert tuple(map(int,cards.split(',')))==bottom(n)[::-1] and int(k)==len(facts(n)) and int(m)==mu(bottom(n))
F60=facts(60); assert len(F60)==11 and len(set(F60))==11
for n,c in [(60,3),(120,4),(210,6)]: assert abs(mu(bottom(n)))==c
ANS['ex-factor-count']=len(facts(48)); assert {len(x) for x in facts(48)}=={1,2,3,4,5}
B=[1,1,2,5,15,52]; ANS['ex-squarefree-factor']=len(facts(2310)); assert len(facts(2310))==B[5]
# 8.2 incidence algebra, Philip Hall, products
def poset_mobius(E,le):
    mu_={}
    for x in E:
        up=sorted([y for y in E if le(x,y)],key=lambda y:sum(le(z,y) for z in E))
        for y in up: mu_[x,y]=1 if y==x else -sum(mu_[x,z] for z in up if le(z,y) and z!=y and (x,z) in mu_)
    return mu_
def chains(E,le,x,y):    # c_k(x,y)
    lt=lambda a,b: a!=b and le(a,b); c=Counter()
    def go(z,k):
        if z==y: c[k]+=1; return
        for w in E:
            if lt(z,w) and le(w,y): go(w,k+1)
    if x==y: c[0]=1
    else: go(x,0)
    return c
F12=facts(12); assert chains(F12,leq,(3,2,2),(12,))==Counter({1:1,2:2}) and mu((3,2,2))==1
for n in (24,36,60,72):    # Hall's theorem on the factorization posets
    F=facts(n)
    for x in F: assert mu(x)==sum((-1)**k*v for k,v in chains(F,leq,x,(n,)).items())
D60=[d for d in range(1,61) if 60%d==0]; ANS['ex-zeta-cube']=sum(1 for a in D60 for b in D60 if b%a==0); assert ANS['ex-zeta-cube']==6*3*3
nt=lambda n: (lambda b: 0 if len(set(b))<len(b) else (-1)**len(b))(bottom(n))
Md=poset_mobius(D60,lambda a,b:b%a==0)
assert all(Md[a,b]==nt(b//a) for a in D60 for b in D60 if b%a==0)
for n in range(1,200):     # (mu*mu)(1,n)
    D=[d for d in range(1,n+1) if n%d==0]; c=Counter(bottom(n))
    assert sum(nt(d)*nt(n//d) for d in D)==(0 if any(v>2 for v in c.values()) else (-2)**sum(1 for v in c.values() if v==1))
def part(n): return [frozenset(frozenset(b) for b in p) for p in setparts(list(range(n)))]
ref=lambda a,b: all(any(x<=y for y in b) for x in a)
bot=lambda n: frozenset(frozenset([i]) for i in range(n)); top=lambda n: frozenset([frozenset(range(n))])
P4=part(4); c4=chains(P4,ref,bot(4),top(4)); assert [c4[k] for k in range(1,5)]==[1,13,18,0]; ANS['ex-hall-partitions']=c4[3]
assert sum(1 for p in P4 if len(p)==3)==6 and sum(1 for p in P4 if sorted(map(len,p))==[1,3])==4 and sum(1 for p in P4 if sorted(map(len,p))==[2,2])==3
# product theorem on a random product of two posets
A=[(i,j) for i in range(3) for j in range(4)]; leA=lambda a,b: a[0]<=b[0] and a[1]<=b[1]
MA=poset_mobius(A,leA); assert all(MA[a,b]==(1 if b[0]==a[0] else -1 if b[0]==a[0]+1 else 0)*(1 if b[1]==a[1] else -1 if b[1]==a[1]+1 else 0) for (a,b) in MA)
# 8.3 lattices, Weisner, partitions, subspaces, crosscut
def islattice(E,le):
    for a,b in combinations(E,2):
        ub=[z for z in E if le(a,z) and le(b,z)]
        if len([z for z in ub if not any(w!=z and le(w,z) for w in ub)])!=1: return False
        lb=[z for z in E if le(z,a) and le(z,b)]
        if len([z for z in lb if not any(w!=z and le(z,w) for w in lb)])!=1: return False
    return True
assert not islattice(facts(24),leq) and all(islattice(facts(n),leq) for n in (12,16,36,30,210))
assert all(islattice(facts(n),leq) for n in range(2,24))
ub=[z for z in facts(24) if leq((6,2,2),z) and leq((4,3,2),z)]; assert sorted(ub)==sorted([(12,2),(6,4),(24,)])
MP={n:poset_mobius(part(n),ref)[bot(n),top(n)] for n in range(1,6)}; assert all(MP[n]==(-1)**(n-1)*f(n-1) for n in MP); ANS['ex-pi-five']=MP[5]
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
    return sorted(S,key=len)
for n,q in [(1,2),(2,2),(3,2),(4,2),(2,3),(3,3)]:
    L=subspaces(n,q); M=poset_mobius(L,lambda a,b:a<=b); assert M[L[0],L[-1]]==(-1)**n*q**comb(n,2)
    a=[W for W in L if len(W)==q][0]; hyp=[W for W in L if len(W)==q**(n-1)]
    assert sum(1 for W in hyp if not a<=W)==q**(n-1) and len(hyp)==(q**n-1)//(q-1)
L3=subspaces(3,2); c=chains(L3,lambda a,b:a<=b,L3[0],L3[-1]); assert [c[1],c[2],c[3]]==[1,14,21] and -1+14-21==-8; ANS['ex-subspace-three']=8
def weisner_check(E,le,join):
    M=poset_mobius(E,le); z=[x for x in E if all(le(x,y) for y in E)][0]; o=[x for x in E if all(le(y,x) for y in E)][0]
    for a in E:
        if a!=z: assert sum(M[z,x] for x in E if join(x,a)==o)==0
def pjoin(a,b):
    blocks=[set(x) for x in a]
    for y in b:
        hit=[x for x in blocks if x&y]; new=set(y).union(*hit); blocks=[x for x in blocks if not x&y]+[new]
    return frozenset(frozenset(x) for x in blocks)
weisner_check(part(4),ref,pjoin); weisner_check(D60,lambda a,b:b%a==0,lcm)
L32=subspaces(3,2)
def vsum(a,b): return [W for W in L32 if a<=W and b<=W and len(W)==min(len(U) for U in L32 if a<=U and b<=U)][0]
weisner_check(L32,lambda a,b:a<=b,vsum)
def crosscut(E,le,join):
    M=poset_mobius(E,le); z=[x for x in E if all(le(x,y) for y in E)][0]
    at=[x for x in E if x!=z and all(y==z or y==x or not le(y,x) for y in E)]
    for y in E:
        h=0
        for k in range(len(at)+1):
            for S in combinations(at,k):
                j=z
                for a in S: j=join(j,a)
                if j==y: h+=(-1)**k
        assert h==M[z,y]
crosscut(part(4),ref,pjoin); crosscut(D60,lambda a,b:b%a==0,lcm); crosscut(L32,lambda a,b:a<=b,vsum)
def comps(n,S):
    par=list(range(n)); fd=lambda a: a if par[a]==a else fd(par[a])
    for u,v in S: par[fd(u)]=fd(v)
    return len({fd(i) for i in range(n)})
K4=list(combinations(range(4),2)); cc=Counter(len(S) for k in range(7) for S in combinations(K4,k) if comps(4,S)==1)
assert [cc[3],cc[4],cc[5],cc[6]]==[16,15,6,1] and -16+15-6+1==-6; ANS['ex-connected-k4']=sum(cc.values())
for n in range(2,6):
    Kn=list(combinations(range(n),2)); assert sum((-1)**len(S) for k in range(len(Kn)+1) for S in combinations(Kn,k) if comps(n,S)==1)==MP[n]
# 8.4 bond lattice and chromatic polynomial
def chi_brute(n,E,t): return sum(1 for c in product(range(t),repeat=n) if all(c[u]!=c[v] for u,v in E))
def connected_part(n,E,p):
    return all(comps_sub(B,E) for B in p)
def comps_sub(B,E):
    B=list(B); S=[(u,v) for u,v in E if u in B and v in B]; idx={b:i for i,b in enumerate(B)}
    return comps(len(B),[(idx[u],idx[v]) for u,v in S])==1
def bond(n,E): return [p for p in part(n) if connected_part(n,E,p)]
def chi_bond(n,E):
    L=bond(n,E); M=poset_mobius(L,ref); z=bot(n); cf=Counter()
    for p in L: cf[len(p)]+=M[z,p]
    return cf
def chi_whitney(n,E):
    cf=Counter()
    for k in range(len(E)+1):
        for S in combinations(E,k): cf[comps(n,S)]+=(-1)**k
    return cf
ev=lambda cf,t: sum(v*t**k for k,v in cf.items())
C4=[(0,1),(1,2),(2,3),(3,0)]; LC4=bond(4,C4); assert len(LC4)==12
Mc=poset_mobius(LC4,ref); assert Mc[bot(4),top(4)]==-3 and chi_bond(4,C4)==Counter({4:1,3:-4,2:6,1:-3})
Dm=[(0,1),(0,2),(0,3),(1,2),(1,3)]
for n,E in [(4,C4),(4,Dm),(4,K4),(5,[(0,1),(1,2),(2,3),(3,4),(4,0),(0,2)]),(5,[(0,1),(1,2),(2,3)])]:
    for tt in range(5): assert ev(chi_bond(n,E),tt)==ev(chi_whitney(n,E),tt)==chi_brute(n,E,tt)
assert all(ev(chi_bond(4,Dm),tt)==tt*(tt-1)*(tt-2)**2 for tt in range(6)); ANS['ex-whitney-diamond']=chi_brute(4,Dm,3)
PET=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
assert len(PET)==15 and all(sum(1 for e in PET if v in e)==3 for v in range(10))
tri=lambda n,E: sum(1 for a,b,c in combinations(range(n),3) if {(a,b),(b,c),(a,c)}<={tuple(sorted(e)) for e in E})
wp=chi_whitney(10,PET); assert wp[9]==-15 and wp[8]==comb(15,2)-tri(10,PET)==105; ANS['ex-whitney-coefficients']=wp[8]
for n,E in [(4,K4),(4,Dm),(5,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(0,4)])]:
    w=chi_whitney(n,E); assert w[n-1]==-len(E) and w[n-2]==comb(len(E),2)-tri(n,E)
ANS['ex-petersen-three']=ev(wp,3); assert ev(wp,3)==chi_brute(10,PET,3)==120
C5=[(i,(i+1)%5) for i in range(5)]; ANS['ex-bond-cycle']=len(bond(5,C5)); assert len(bond(5,C5))==1+sum(comb(5,k) for k in range(2,6))
assert all(chi_bond(n,list(combinations(range(n),2)))==Counter({k:sum(prod(MP[len(b)] for b in p) for p in part(n) if len(p)==k) for k in range(1,n+1)}) for n in range(1,6))
# 8.5 distributive lattices, Birkhoff, divisor topologies
P3=part(3); x,y,z=[p for p in P3 if len(p)==2]
meet=lambda a,b: frozenset(frozenset(u&v) for u in a for v in b if u&v)
assert pjoin(y,z)==top(3) and meet(x,pjoin(y,z))==x and meet(x,y)==meet(x,z)==bot(3)
def downsets(n,le):
    return [frozenset(i for i in range(n) if m>>i&1) for m in range(1<<n) if all(not(m>>j&1) or all(m>>i&1 for i in range(n) if le(i,j)) for j in range(n))]
import random; random.seed(8)
for _ in range(25):       # Birkhoff and the Mobius function of O(P) on random posets
    n=random.randint(1,6); R={(i,j) for i in range(n) for j in range(i+1,n) if random.random()<.35}
    le=lambda i,j,R=R: i==j or (i,j) in R
    for _k in range(n):
        R|={(i,k) for (i,j) in list(R) for (j2,k) in list(R) if j==j2}
    O=downsets(n,le); M=poset_mobius(O,lambda a,b:a<=b)
    for (I,K),v in M.items():
        D=K-I; anti=all(not le(i,j) for i in D for j in D if i!=j); assert v==((-1)**len(D) if anti else 0)
    J=[a for a in O if a and len([b for b in O if b<a and not any(b<c<a for c in O)])==1]
    assert len(J)==n and sorted(len(a) for a in J)==sorted(sum(1 for i in range(n) if le(i,j)) for j in range(n))
M3=['0','a','b','c','1']; le3=lambda u,v: u==v or u=='0' or v=='1'; ANS['ex-diamond-mobius']=poset_mobius(M3,le3)['0','1']
def divs(m): return [d for d in range(1,m+1) if m%d==0]
def closed(S): return all(gcd(a,b) in S and lcm(a,b) in S for a in S for b in S)
def topologies(m):
    D=divs(m); mid=D[1:-1]
    return [S for k in range(1<<len(mid)) for S in [frozenset({1,m}|{mid[i] for i in range(len(mid)) if k>>i&1})] if closed(S)]
isprime=lambda p: p>1 and all(p%i for i in range(2,p))
def full(S,m):
    reach={1}
    for _ in range(len(bottom(m))): reach={d*p for d in reach for p in divs(m) if isprime(p) and d*p in S}
    return m in reach
assert closed({1,3,4,12}) and not closed({1,2,3,12}) and full({1,2,4,12},12) and not full({1,3,4,12},12)
td=re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',sec('۵','۶'),re.M); assert len(td)==5
for m,a,b in td: T=topologies(int(m)); assert int(a)==len(T) and int(b)==sum(full(S,int(m)) for S in T)
assert [len(topologies(2**a)) for a in range(1,7)]==[2**(a-1) for a in range(1,7)] and len(topologies(18))==12; ANS['ex-divtop-eighteen']=len(topologies(18))
assert sorted(map(sorted,topologies(8)))==sorted([[1,8],[1,2,8],[1,4,8],[1,2,4,8]])
def preorders(N):     # P[j] = bit mask of the points below or equal to j; points are added one at a time
    res=[()]
    for w in range(N):
        new=[]
        for P in res:
            n=len(P); up=[sum(1<<j for j in range(n) if P[j]>>i&1) for i in range(n)]
            dn=[D for D in range(1<<n) if all((P[i]&~D)==0 for i in range(n) if D>>i&1)]
            ups=[U for U in range(1<<n) if all((up[i]&~U)==0 for i in range(n) if U>>i&1)]
            for D in dn:
                for U in ups:
                    if all((P[j]&D)==D for j in range(n) if U>>j&1): new.append(tuple([P[j]|((1<<w) if U>>j&1 else 0) for j in range(n)]+[D|1<<w]))
        res=new
    return res
PR={N:preorders(N) for N in range(7)}; T=[len(PR[N]) for N in range(7)]
assert T==[1,1,4,29,355,6942,209527]; ANS['ex-topologies-four']=T[4]; assert len(topologies(210))==T[4] and len(topologies(30))==T[3]
anti=lambda P: all(not(P[i]>>j&1 and P[j]>>i&1) for i in range(len(P)) for j in range(len(P)) if i!=j)
assert sum(anti(P) for P in PR[3])==19
for m,chs in [(12,[2,1]),(36,[2,2]),(72,[3,2]),(60,[2,1,1]),(24,[3,1])]:   # Theorem: topologies = preorders extending the chains
    o=0; base=[]
    for c in chs: base+=[(o+i,o+i+1) for i in range(c-1)]; o+=c
    N=sum(chs); ext=[P for P in PR[N] if all(P[j]>>i&1 for i,j in base)]
    T_=topologies(m); assert len(ext)==len(T_) and sum(anti(P) for P in ext)==sum(full(S,m) for S in T_)
# 8.6 the Mobius function of factorizations
assert mu((6,5,5,3,3,2,2))==92 and mu(bottom(4*9*25*7))==90 and 2**3*3**3*5**2==5400; ANS['ex-ninety-two']=92
def predicted(x,n):
    c=Counter(bottom(n)); q=[p for p,v in c.items() if v==1][0]; un=Counter(d for d in x if d%q)
    return (-1)**(len(x)-1)*f(len(x)-1)//prod(f(v) for v in un.values())
@lru_cache(None)
def H(m): return 1 if m==1 else sum(H(d) for d in range(1,m) if m%d==0)
cnt=0
for n in range(2,401):
    c=Counter(bottom(n))
    if 1 not in c.values(): continue
    for x in facts(n): assert mu(x)==predicted(x,n)
    if len(bottom(n))>=2:
        q=[p for p,v in c.items() if v==1][0]; assert sum(abs(mu(x)) for x in facts(n))==2*H(n//q); cnt+=1
assert cnt==289; has(s,'$289$ عدد مرکب')
a_=lambda n: sum(abs(mu(x)) for x in facts(n)); assert [a_(16),a_(81),a_(36),a_(64)]==[4,4,10,10]
ANS['ex-sixty-value']=mu((10,3,2)); assert ANS['ex-sixty-value']==2
assert H(12)==8 and a_(60)==16 and sorted(abs(mu(x)) for x in F60 if len(x)==3)==[1,2,2,2] and mu((5,3,2,2))==-3; ANS['ex-sixty-sum']=a_(60)
S5=[sum(1 for p in part(5) if len(p)==k) for k in range(1,6)]; assert S5==[1,15,25,10,1] and H(210)==75
ANS['ex-squarefree-sum']=a_(2310); assert a_(2310)==2*H(210)==sum(S5[k-1]*f(k-1) for k in range(1,6))==150
# the paper's Table 1 and the prime powers
PR4=[2,3,5,7]; num=lambda e: prod(p**k for p,k in zip(PR4,e))
tab={(2,2):-1,(3,2):2,(4,2):-3,(5,2):4,(6,2):-5,(7,2):7,(8,2):-9,(3,3):-3,(4,3):5,(5,3):-8,(6,3):13,(4,4):-8,(5,4):13,(6,4):-22,(5,5):-18,(2,2,2):-16,(3,2,2):31,(4,2,2):-52,(3,3,2):-72,(2,2,2,2):-312}
for e,v in tab.items():
    m_=mu(bottom(num(e))); assert m_==v and (m_==0 or (m_>0)==(sum(e)%2==1))
assert [mu(bottom(2**k)) for k in range(1,11)]==[1,-1]+[0]*8
has(s,'$-1,2,-3,4,-5,7,-9$','$-312$','همه‌ی بیست مقدار')
# the figure
assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/factor-sixty.svg') and os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/divisor-twelve.svg')
# 8.7 divisor topologies along an exponent (the transfer matrix of the q-analogue paper)
def Qk(k):
    D=divs(k); return [S for msk in range(1,1<<len(D)) for S in [frozenset(D[i] for i in range(len(D)) if msk>>i&1)] if closed(S)]
def rel(e,g): return all(gcd(a,b) in e and lcm(a,b) in g for a in e for b in g)
def tm(k,alpha):
    q=Qk(k); N=len(q); Z=[[rel(q[i],q[j]) for j in range(N)] for i in range(N)]; v=[k in e for e in q]
    for _ in range(alpha-1): v=[v[i]+sum(v[j] for j in range(N) if Z[i][j]) for i in range(N)]
    v=[sum(v[j] for j in range(N) if Z[i][j]) for i in range(N)]
    return sum(v[i] for i in range(N) if 1 in q[i])
def cmax(k):
    q=Qk(k); N=len(q); L=2*len(bottom(k))+1
    @lru_cache(None)
    def ch(i,l): return 1 if l==1 else sum(ch(j,l-1) for j in range(N) if j!=i and rel(q[i],q[j]))
    return sum(ch(i,L) for i in range(N))
TAB1={3:(1,[4,12,33,86,216,528]),9:(2,[12,49,172,551,1658,4764]),27:(5,[33,172,736,2795,9778,32191]),81:(14,[86,551,2795,12299,49062,181957]),15:(8,[29,129,478,1592,4936,14528]),45:(52,[129,780,3687,15075,55888,192897]),105:(216,[355,2295,11326,47777,181452,638582])}
for k,(c,row) in TAB1.items():
    assert cmax(k)==c and [tm(k,a) for a in range(1,7)]==row
    for a in range(1,7):
        if len(divs(2**a*k))<=14: assert len(topologies(2**a*k))==row[a-1]
assert all(tm(3,a)==2**a*Fr(a*a+13*a+18,16) for a in range(1,10)) and all(tm(9,a)==2**a*Fr(a**4+34*a**3+347*a*a+1106*a+816,384) for a in range(1,9))
assert all(tm(15,a)==2**a*Fr(a**4+30*a**3+263*a*a+690*a+408,96) for a in range(1,8))
has(s,'\\frac{2^\\alpha}{384}\\big(\\alpha^4+34\\alpha^3\\\\&\\quad+347\\alpha^2+1106\\alpha+816\\big)','\\frac{\\alpha^2+13\\alpha+18}{16}','$1$، $8$ و $216$')
# the q-analogue D_n(q): the paper's formula over preorders, and a direct count for F_2^3
qi=lambda i,q: sum(q**j for j in range(i)); qf=lambda i,q: prod(qi(j,q) for j in range(1,i+1))
def cls(P):
    n=len(P); seen=set(); out=[]
    for i in range(n):
        if i not in seen: B=[j for j in range(n) if P[i]>>j&1 and P[j]>>i&1]; seen|=set(B); out.append(len(B))
    return out
def Dn(n,q,T0=False):
    tot=Fr(0)
    for P in PR[n]:
        c=cls(P)
        if T0 and max(c)>1: continue
        tot+=q**sum(1 for i,j in combinations(range(n),2) if not P[j]>>i&1 and not P[i]>>j&1)*prod(Fr(f(b),qf(b,q)) for b in c)
    return Fr(qf(n,q),f(n))*tot
assert [Dn(n,1) for n in range(1,6)]==T[1:6] and [Dn(n,2) for n in range(1,6)]==[1,7,218,30286,18489827] and [Dn(n,3) for n in range(1,5)]==[1,11,1054,905636]
assert [Dn(n,2,True) for n in range(1,6)]==[1,6,175,23415,14066808] and all(Dn(2,q)==Fr(q*q+3*q+4,2) for q in (2,3,4,5))
def distributive_count(n,q):
    L=subspaces(n,q); z,V=L[0],L[-1]; mid=L[1:-1]
    plus=lambda a,b: frozenset(tuple((x[i]+y[i])%q for i in range(n)) for x in a for y in b)
    tot=fl=0
    for msk in range(1<<len(mid)):
        S=[z,V]+[mid[i] for i in range(len(mid)) if msk>>i&1]; Ss=set(S)
        if not all(plus(a,b) in Ss and a&b in Ss for a in S for b in S): continue
        if not all(a&plus(b,c)==plus(a&b,a&c) for a in S for b in S for c in S): continue
        tot+=1; ch={z}
        for d in range(1,n+1): ch={W for W in S if len(W)==q**d and any(U<W for U in ch)}
        fl+=bool(ch)
    return tot,fl
assert distributive_count(2,2)==(7,6) and distributive_count(2,3)==(11,10) and distributive_count(3,2)==(218,175)
has(s,'$D_3(2)=218$','$175$','D_2(q)=\\frac{q^2+3q+4}2')
# the pivot paper: marked counts, its Table 1, the congruence, Theorem 6.1, the second-moment identity
res=lambda P,k: tuple(P[i]&((1<<k)-1) for i in range(k))
def tcount(sig,n): return sum(1 for P in PR[len(sig)+n] if res(P,len(sig))==sig)
C2=(1,3); R21=(1,3,4); VV=(1,3,5); LL=(1,2,7); C3=(1,3,7)
l=[tcount(C2,n) for n in range(5)]; r=[tcount(R21,n) for n in range(4)]
assert l==[1,8,100,1940,57454] and r==[1,15,331,10767] and [tcount(VV,n) for n in range(4)]==r and [tcount(LL,n) for n in range(4)]==r
c3=[tcount(C3,n) for n in range(4)]; assert c3==[1,13,249,7091]
assert [T[n+1]+l[n] for n in range(5)]==[2,12,129,2295,64396] and [T[n+1]+2*l[n]+c3[n] for n in range(4)]==[4,33,478,11326]
assert all((l[n+1]-2*l[n])%3==0 and (l[n+1]-2*l[n])//3-r[n]==c3[n] for n in range(4)) and all((l[n]-(-1)**n)%3==0 for n in range(5))
assert len(topologies(12))==T[2]+l[1] and len(topologies(60))==T[3]+l[2] and len(topologies(24))==T[2]+2*l[1]+c3[1] and len(topologies(120))==T[3]+2*l[2]+c3[2]
for N in range(1,6):     # 3 * sum (u_x - d_x)^2 = 2 (N+1) * sum C(P) over the partial orders on N points
    lhs=rhs=0
    for P in PR[N]:
        if not anti(P): continue
        d=[bin(P[x]).count('1')-1 for x in range(N)]; u=[sum(1 for y in range(N) if y!=x and P[y]>>x&1) for x in range(N)]
        lhs+=3*sum((u[x]-d[x])**2 for x in range(N)); rhs+=2*(N+1)*sum(d)
    assert lhs==rhs
has(s,'$1,15,331,10767$','$\\ell(n)\\equiv(-1)^n$')
# the 2022 paper (J. Algebraic Systems 10(1) 111-119): semi-divisor topologies, the tau recursion and its inversion by mu*mu
def semi(m):
    D=divs(m); return [S for k in range(1<<len(D)) for S in [frozenset(D[i] for i in range(len(D)) if k>>i&1)] if closed(S)]
tau=lambda n: len(divs(n))
def mumu(n): return prod({1:-2,2:1}.get(e,0) for e in Counter(bottom(n)).values()) if n>1 else 1
ms=[m for m in range(1,121) if len(divs(m))<=16]; SD={m:len(semi(m)) for m in ms}; TD={m:len(topologies(m)) if m>1 else 1 for m in ms}
assert all(SD[m]==1+sum(tau(m//d)*TD[d] for d in divs(m)) for m in ms) and all(TD[m]==sum(mumu(m//d)*(SD[d]-1) for d in divs(m)) for m in ms)
assert all(sum(tau(n//d)*mumu(d) for d in divs(n))==(n==1) for n in range(1,200)) and SD[12]==38 and TD[12]==12 and SD[6]==13
assert all(SD[2**a*3]==2**a*(a*a+9*a+16)//4 and TD[2**a*3]==2**a*(a*a+13*a+18)//16 for a in range(1,6)) and all(SD[2**a]==2**(a+1) for a in range(1,7))
has(s,'جلد ۱۰، شماره‌ی ۱، صفحه‌های ۱۱۱ تا ۱۱۹','|\\Delta\'(12)|=38','2^\\alpha\\frac{\\alpha^2+9\\alpha+16}{4}')
compare(s,ANS)
print('chapter 8: all numbers agree')
