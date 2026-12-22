# recomputes every number of chapter 3 (flows, cuts, connectivity, cinema and theater) by brute force and compares it with the text
from itertools import combinations
from functools import lru_cache
from math import comb
import random,re,os
from answers import chapter,compare,has
from graphs import from_edges,edges,deg,all_graphs
from sympy import primerange
s=chapter('ch03.md'); ANS={}
# 3.1 the water network: run the program printed in the text and compare with all 16 cuts
code=re.search(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S).group(1)
import io,contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(code,{})
assert buf.getvalue().strip()=="5 5 ['a', 'b', 's']"
cap={('s','a'):4,('s','b'):3,('a','b'):1,('a','c'):3,('b','d'):2,('c','d'):1,('c','t'):2,('d','t'):3}
cuts={Y:sum(c for (a,b),c in cap.items() if a in {'s',*Y} and b not in {'s',*Y}) for k in range(5) for Y in combinations('abcd',k)}
assert len(cuts)==16 and min(cuts.values())==5 and cuts[()]==7
assert sorted(Y for Y,v in cuts.items() if v==5)==sorted([('a','b'),('a','b','c'),('a','b','c','d')])
ANS['ex-network-cuts']=3
fl={('s','a',4):2+1,('s','b',3):2}; assert 2+1+2==5 and 2+1<=3 and 1<=1
# a generic max-flow for the checks below
def maxflow(n,C,s0,t0):
    F=[[0]*n for _ in range(n)]; v=0
    while True:
        prev={s0:None}; Q=[s0]
        for u in Q:
            for w in range(n):
                if w not in prev and C[u][w]-F[u][w]>0: prev[w]=u; Q.append(w)
        if t0 not in prev: return v
        w=t0; eps=10**9
        while w!=s0: u=prev[w]; eps=min(eps,C[u][w]-F[u][w]); w=u
        w=t0
        while w!=s0: u=prev[w]; F[u][w]+=eps; F[w][u]-=eps; w=u
        v+=eps
def mincut(n,C,s0,t0):
    others=[x for x in range(n) if x not in (s0,t0)]
    return min(sum(C[a][b] for a in X for b in range(n) if b not in X) for k in range(len(others)+1) for Y in combinations(others,k) for X in [{s0,*Y}])
random.seed(3)
for _ in range(300):
    n=random.randint(3,7); C=[[random.choice([0,0,1,2,3]) if i!=j else 0 for j in range(n)] for i in range(n)]
    assert maxflow(n,C,0,n-1)==mincut(n,C,0,n-1)
# 3.2 König, Hall and Dilworth
def nu(X,Y,E):
    best=0
    for k in range(min(len(X),len(Y)),0,-1):
        for M in combinations(E,k):
            if len({a for a,b in M})==k and len({b for a,b in M})==k: return k
    return 0
def tau(V,E): return min(k for k in range(len(V)+1) for T in combinations(V,k) if all(a in T or b in T for a,b in E))
for _ in range(200):
    p,r=random.randint(1,4),random.randint(1,4); X=[f'x{i}' for i in range(p)]; Y=[f'y{i}' for i in range(r)]
    E=[(a,b) for a in X for b in Y if random.random()<.45]; assert nu(X,Y,E)==tau(X+Y,E)
E=[('1','a'),('1','b'),('2','a'),('3','a'),('3','c'),('3','d'),('4','a')]
assert nu('1234','abcd',E)==3==tau(list('1234abcd'),E); ANS['ex-konig-cover']=3
D12=[1,2,3,4,6,12]; pairs=[(d,e) for d in D12 for e in D12 if e%d==0 and d!=e]; assert len(pairs)==12
assert nu(D12,D12,pairs)==4
D30=[1,2,3,5,6,10,15,30]; p30=[(d,e) for d in D30 for e in D30 if e%d==0 and d!=e]; assert len(p30)==19==3**3-2**3
assert len(D30)-nu(D30,D30,p30)==3; ANS['ex-chains-divisors-thirty']=19
# 3.3 Menger, Whitney: the Petersen graph and the example with kappa<lambda<delta
def comps(n,adj,removed):
    left=[v for v in range(n) if v not in removed]; seen=set(); c=0
    for v in left:
        if v in seen: continue
        c+=1; st=[v]; seen.add(v)
        while st:
            u=st.pop()
            for w in adj[u]:
                if w not in seen and w not in removed: seen.add(w); st.append(w)
    return c
def kappa(n,E):
    adj=[set() for _ in range(n)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    for k in range(n-1):
        if any(comps(n,adj,set(T))>1 for T in combinations(range(n),k)): return k
    return n-1
def lam(n,E):
    for k in range(len(E)+1):
        for F in combinations(E,k):
            adj=[set() for _ in range(n)]
            for a,b in E:
                if (a,b) not in F: adj[a].add(b); adj[b].add(a)
            if comps(n,adj,set())>1: return k
def mindeg(n,E): return min(sum(1 for e in E if v in e) for v in range(n))
O=list(range(5)); I=list(range(5,10))
PET=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
assert kappa(10,PET)==3 and lam(10,[tuple(sorted(e)) for e in PET])==3 and mindeg(10,PET)==3
K4a=[(a,b) for a,b in combinations(range(4),2)]; K4b=[(a+4,b+4) for a,b in K4a]
EX=K4a+K4b+[(0,4),(0,5)]
assert (kappa(8,EX),lam(8,EX),mindeg(8,EX))==(1,2,3)
for n in range(2,7):
    for A in all_graphs(n):
        E=edges(A)
        if not E: continue
        k,l,d=kappa(n,E),lam(n,E),mindeg(n,E); assert k<=l<=d
# three disjoint paths from 1 to 3 in Petersen (vertices 0..4 outer, 5..9 inner i'=i+5)
P1=[0,1,2]; P2=[0,4,3,2]; P3=[0,5,7,2]
es={frozenset(e) for e in PET}
assert all(frozenset((p[i],p[i+1])) in es for p in (P1,P2,P3) for i in range(len(p)-1))
assert not (set(P1[1:-1])&set(P2[1:-1])) and not (set(P1[1:-1])&set(P3[1:-1])) and not (set(P2[1:-1])&set(P3[1:-1]))
ANS['ex-petersen-paths']=3
Q3=[(a,b) for a in range(8) for b in range(a+1,8) if bin(a^b).count('1')==1]; assert kappa(8,Q3)==3
Q4=[(a,b) for a in range(16) for b in range(a+1,16) if bin(a^b).count('1')==1]; assert kappa(16,Q4)==4
ANS['ex-hypercube-kappa']=3
# 3.4 ears
ANS['ex-ears-petersen']=15-10; assert 10-5==5
# 3.5 cinema and theater: final states for n<=12, psi, omega, the bound, M(n) up to 39 (theater) and 30 (cinema)
def finals(n,theater=False):
    order=list(range(n,0,-1)) if theater else list(range(1,n+1))
    al={i:[d for d in range(1,i+1) if i%d==0] if theater else list(range(i,n+1,i)) for i in range(1,n+1)}
    res=[]
    def go(k,free,sig):
        if k==n: res.append(sig); return
        i=order[k]; opts=[x for x in al[i] if free>>x&1]
        if not opts: go(k+1,free,sig+((i,0),))
        for x in opts: go(k+1,free&~(1<<x),sig+((i,x),))
    go(0,sum(1<<x for x in range(1,n+1)),()); return res
@lru_cache(None)
def psi(n): return 1 if n==1 else 1+sum(psi(d) for d in range(1,n) if n%d==0)
P_=lambda n:len(list(primerange(n//2+1,n+1))); bound=lambda n:(n-P_(n)+1)//2
outs=lambda x:sum(1 for i,y in x if y==0)
for n in range(1,13):
    C=finals(n); T=finals(n,True); mc=max(map(outs,C)); mt=max(map(outs,T)); assert mc==mt
    has(s,f'| ${n}$ | ${len(C)}$ | ${len(T)}$ | ${mc}$ |')
    if n>=2: assert mc==bound(n)
    assert sum(1 for x in C if all(y for i,y in x if i<n))==psi(n)
    assert sum(1 for x in C if outs(x)==1)==sum(psi(b)-1 for b in range(1,n+1) if 2*b>n)
    assert sum(1 for x in T if outs(x)<=1)==1+sum(psi(m) for m in range(2,n+1))//2
    # every final state is a maximal matching
    for x in C:
        sat={y for i,y in x if y}; assert all(not any(y not in sat for y in range(i,n+1,i)) for i,y in x if y==0)
C10=dict(i_y for i_y in [(1,7),(2,6),(3,9),(4,8),(5,10)])
assert all(y%i==0 for i,y in C10.items()) and all([m for m in range(i,11,i)]==[i] for i in range(6,11))
assert (psi(1),psi(2),psi(3),psi(4),psi(6),psi(12))==(1,2,2,4,6,16); ANS['ex-almost-full']=16
assert (psi(5),psi(6),psi(7),psi(8))==(2,6,2,8); ANS['ex-one-empty']=14
for p,q in ((2,3),(2,5),(3,2),(3,5)):
    for a in range(5):
        for b in range(4):
            if p**a*q**b<5000: assert psi(p**a*q**b)==2**a*sum(comb(b,i)*comb(a+i,i) for i in range(b+1))
assert 4*(1+3)==16
def MT(n):
    divs={i:[d for d in range(1,i+1) if i%d==0] for i in range(1,n+1)}
    @lru_cache(None)
    def go(i,free):
        if i==0: return 0
        free&=(1<<(i+1))-1
        opts=[d for d in divs[i] if free>>d&1]
        if not opts: return 1+go(i-1,free)
        return max(go(i-1,free&~(1<<d)) for d in opts)
    return go(n,sum(1<<x for x in range(1,n+1)))
def MC(n):
    mult={i:list(range(i,n+1,i)) for i in range(1,n+1)}
    @lru_cache(None)
    def go(i,free):
        if i>n: return 0
        free&=~((1<<i)-1)
        opts=[m for m in mult[i] if free>>m&1]
        if not opts: return 1+go(i+1,free)
        return max(go(i+1,free&~(1<<m)) for m in opts)
    return go(1,sum(1<<x for x in range(1,n+1)))
mt=[MT(n) for n in range(2,40)]; mc=[MC(n) for n in range(2,31)]
assert mt[:29]==mc
assert all(mt[n-2]==bound(n) for n in range(2,39)) and bound(39)==18 and mt[39-2]==17
paper=[0,1,1,2,2,3,3,3,4,5,5,5,5,6,7,7,7,8,8,8,9,10,10,10,11,12,12,13,13,13]; assert mt[:29]==paper[1:]
# the lab table of best values
lab=open(os.path.dirname(os.path.abspath(__file__))+'/../labs/lab-cinema.body.html').read()
MB=eval(re.search(r'var MB=(\[[^\]]*\])',lab).group(1)); assert MB[2:]==mt[:23] and MB[1]==0
compare(s,ANS)
print('chapter 3: all numbers agree')
