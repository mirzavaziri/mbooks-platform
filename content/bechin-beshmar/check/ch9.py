# recomputes every number of chapter 9 (partitions) and the cited claims it relies on
from math import comb,prod
from collections import Counter
from functools import lru_cache
import sympy as sp
from sympy import factorint,divisors
from answers import chapter,compare,has
s=chapter('ch09.md'); ANS={}
def P(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in P(n-k,k): yield (k,)+r
p=lambda n:sum(1 for _ in P(n))
assert [p(n) for n in range(13)]==[1,1,2,3,5,7,11,15,22,30,42,56,77]
coins=lambda n:sum(1 for c in range(n//5+1) for b in range((n-5*c)//2+1))
assert coins(10)==10; ANS['ex-coins-twenty']=coins(20); assert 11+8+6+3+1==29
x=sp.symbols('x'); g=sp.series(1/((1-x)*(1-x**2)*(1-x**5)),x,0,21).removeO(); assert g.coeff(x,10)==10 and g.coeff(x,20)==29
conj=lambda l:tuple(sum(1 for v in l if v>i) for i in range(l[0])) if l else ()
assert conj((5,3,3,1))==(4,3,3,1,1)
for n in range(1,13):
    for k in range(1,n+1): assert sum(len(l)<=k for l in P(n))==sum(l[0]<=k for l in P(n))
    assert sum(all(v%2 for v in l) for l in P(n))==sum(len(set(l))==len(l) for l in P(n))
    assert sum(conj(l)==l for l in P(n))==sum(len(set(l))==len(l) and all(v%2 for v in l) for l in P(n))
assert sum(len(l)<=3 for l in P(8))==10
sc=[l for l in P(12) if conj(l)==l]; assert sorted(sc)==sorted([(6,2,1,1,1,1),(5,3,2,1,1),(4,4,2,2)]); ANS['ex-self-conjugate']=len(sc)
ANS['ex-two-parts']=sum(len(l)==3 for l in P(10)); assert ANS['ex-two-parts']==sum(len(l)<=3 for l in P(7))==8
assert all(sum(len(l)==2 for l in P(n))==n//2 for n in range(2,15))
odd7=sorted(l for l in P(7) if all(v%2 for v in l)); dist7=sorted(l for l in P(7) if len(set(l))==len(l))
assert odd7==sorted([(7,),(5,1,1),(3,3,1),(3,1,1,1,1),(1,)*7]) and dist7==sorted([(7,),(6,1),(5,2),(4,3),(4,2,1)])
def glaisher(l):
    r=[]
    for a,m in Counter(l).items():
        e=1
        while m:
            if m&1: r.append(e*a)
            m>>=1; e*=2
    return tuple(sorted(r,reverse=True))
assert glaisher((3,3,3,1,1))==(6,3,2)
for n in range(1,15):
    im={glaisher(l) for l in P(n) if all(v%2 for v in l)}; assert im=={l for l in P(n) if len(set(l))==len(l)}
ANS['ex-glaisher']=glaisher((5,5,5,5,3,1,1,1))[0]; assert glaisher((5,5,5,5,3,1,1,1))==(20,3,2,1)
nm3=[l for l in P(6) if all(v%3 for v in l)]; le2=[l for l in P(6) if max(Counter(l).values())<=2]; assert len(nm3)==len(le2)==7; ANS['ex-no-multiple-three']=7
assert all(sum(all(v%3 for v in l) for l in P(n))==sum(max(Counter(l).values())<=2 for l in P(n)) for n in range(1,15))
ANS['ex-distinct-ten']=sum(len(set(l))==len(l) for l in P(10))
# pentagonal numbers and Euler's recurrence
e=sp.Poly(sp.prod([1-x**k for k in range(1,30)]),x); ps={k*(3*k-1)//2:(-1)**k for k in range(-5,6)}
assert all(e.coeff_monomial(x**n)==ps.get(n,0) for n in range(30))
@lru_cache(None)
def pe(n):
    if n<0: return 0
    if n==0: return 1
    t=0; k=1
    while k*(3*k-1)//2<=n:
        sg=1 if k%2 else -1; t+=sg*(pe(n-k*(3*k-1)//2)+pe(n-k*(3*k+1)//2)); k+=1
    return t
assert all(pe(n)==p(n) for n in range(20)) and pe(100)==sp.npartitions(100)==190569292 and 11+7-2-1==15
ANS['ex-euler-rec']=pe(12); ANS['ex-p-thirty']=pe(30); assert pe(30)==5604 and pe(20)==627
D12=[l for l in P(12) if len(set(l))==len(l)]; assert len(D12)==15 and sum(len(l)%2==0 for l in D12)==7; ANS['ex-franklin']=15
def franklin(l):
    l=list(l); s_=l[-1]; r=1
    while r<len(l) and l[r]==l[r-1]-1: r+=1
    if s_<=r and not (r==len(l) and s_>=r-0): pass
    return None
# Franklin's move on 6+5+3 as in the text
l=[6,5,3]; s_=3; r=2; assert s_>r and sorted([v-1 for v in l[:r]]+l[r:]+[r],reverse=True)==[5,4,3,2]
# Gaussian coefficients as partitions in a box
q=sp.symbols('q')
def qb(n,k): return sp.Poly(sp.cancel(sp.prod([1-q**(n-i) for i in range(k)])/sp.prod([1-q**(i+1) for i in range(k)])),q).all_coeffs()[::-1]
for n in range(1,9):
    for k in range(n+1):
        box=Counter(sum(l) for m in range(k*(n-k)+1) for l in P(m) if len(l)<=k and (not l or l[0]<=n-k))
        assert qb(n,k)==[box[i] for i in range(k*(n-k)+1)]
        cf=qb(n,k); assert cf==cf[::-1]
        i=0
        while i+1<len(cf) and cf[i]<=cf[i+1]: i+=1
        assert all(cf[j]>=cf[j+1] for j in range(i,len(cf)-1))
assert qb(5,2)==[1,1,2,2,2,1,1]; ANS['ex-box-count']=qb(6,3)[4]; ANS['ex-box-total']=sum(qb(7,3)); assert ANS['ex-box-total']==35
v=sum(c*(-1)**i for i,c in enumerate(qb(4,2))); ANS['ex-box-minus']=v
inbox=[l for m in range(5) for l in P(m) if len(l)<=2 and (not l or l[0]<=2)]
comp=lambda l:tuple(t for t in (2-(l[1] if len(l)>1 else 0),2-(l[0] if l else 0)) if t>0)
assert len(inbox)==6 and sum(comp(l)==l for l in inbox)==2==v
# dominance order and the game
def dom(a,b): return all(sum(a[:i])>=sum(b[:i]) for i in range(1,max(len(a),len(b))+1))
assert dom((4,1,1),(3,2,1)) and not dom((4,1,1),(3,3)) and not dom((3,3),(4,1,1))
ANS['ex-dominance-six']=sum(dom((4,1,1),l) for l in P(6)); assert p(6)==11
def game(k,n):
    @lru_cache(None)
    def win(lam):
        lam=list(lam)
        for i in range(k):
            for j in range(i+1,k):
                mu=lam[:]; mu[i]-=1; mu[j]+=1
                if all(mu[r]>=mu[r+1] for r in range(k-1)) and mu[-1]>=0 and not win(tuple(mu)): return True
        return False
    return win(tuple([n]+[0]*(k-1)))
def reach(k,n):   # partitions reachable from (n) by moves = partitions with at most k parts
    st=[tuple([n]+[0]*(k-1))]; seen=set(st)
    while st:
        lam=list(st.pop())
        for i in range(k):
            for j in range(i+1,k):
                mu=lam[:]; mu[i]-=1; mu[j]+=1
                if all(mu[r]>=mu[r+1] for r in range(k-1)) and tuple(mu) not in seen: seen.add(tuple(mu)); st.append(tuple(mu))
    return len(seen)
assert all(reach(k,n)==sum(len(l)<=k for l in P(n)) for k in (2,3,4) for n in range(1,13))
assert [n for n in range(1,45) if game(2,n)]==[n for n in range(1,45) if n%4 in (2,3)]
assert [n for n in range(1,45) if game(3,n)]==[n for n in range(1,45) if n%3==2]
assert [n for n in range(1,45) if game(4,n)]==[2]
ANS['ex-game-two-rows']=11//2
w5=[n for n in range(1,40) if game(5,n)]; assert w5==[2,5,7,9,10,12,14,17,20,24,27]; ANS['ex-dominance-game']=len(w5)
# cited: designated summands
N=120
def mulN(a,b): return [sum(a[i]*b[n-i] for i in range(n+1) if a[i]) for n in range(N)]
def etaL(k):
    a=[1]+[0]*(N-1)
    for m in range(1,N//k+1): a=[a[i]-(a[i-k*m] if i>=k*m else 0) for i in range(N)]
    return a
def invL(a):
    b=[1]+[0]*(N-1)
    for n in range(1,N): b[n]=-sum(a[i]*b[n-i] for i in range(1,n+1))
    return b
Fc=mulN(etaL(6),invL(mulN(mulN(etaL(1),etaL(2)),etaL(3))))
assert Fc[:9]==[1,1,3,5,10,15,28,41,69] and all(Fc[n]==sum(prod(Counter(l).values()) for l in P(n)) for n in range(13))
def mul(a,b): return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(N)]
pw=[[1]+[0]*(N-1)]
for k in range(1,28): pw.append(mul(pw[-1],Fc))
for e_ in (1,2):
    for k in range(1,28): assert all(pw[k][3*n+2]%3**e_==0 for n in range((N-2)//3))==(k%3**e_ in (0,(-5)%3**e_))
# cited: Guo-Krattenthaler quotient for n=1,2
def qbin_list(n,k):
    a=[1]
    for i in range(k):
        a=a+[0]*(n-i); a=[a[j]-(a[j-(n-i)] if j>=n-i else 0) for j in range(len(a))]
        for j in range(i+1,len(a)): a[j]+=a[j-i-1]
        while a[-1]==0: a.pop()
    return a
def divide(a,m):
    a=a[:]
    for j in range(m,len(a)): a[j]+=a[j-m]
    assert all(v==0 for v in a[len(a)-m:]); return a[:len(a)-m]
for n in (1,2):
    a=qbin_list(30*n,5*n)
    for _ in range(2): a=[v-(a[j-1] if j else 0) for j,v in enumerate(a+[0])]
    Pn=divide(divide(a,10*n-1),15*n-1)
    while Pn[-1]==0: Pn.pop()
    Dg=len(Pn)-1; assert Dg==125*n*n-25*n+4 and Pn[1]==Pn[Dg-1]==-1 and all(v>=0 for i,v in enumerate(Pn) if i not in (1,Dg-1))
# cited: squarefree factorizations (n<700), multiplicative partitions of 8
def sqf(d): return all(v==1 for v in factorint(d).values())
@lru_cache(None)
def ordf(n,k):
    if k==0: return int(n==1)
    return sum(ordf(n//d,k-1) for d in divisors(n) if d>1 and sqf(d))
y=sp.symbols('y')
assert [ordf(12,k) for k in range(4)]==[0,0,2,3]
for n in range(2,700):
    f=factorint(n); Mx=max(f.values()); W=sum(f.values()); co=[ordf(n,k) for k in range(W+1)]
    assert all(c==0 for c in co[:Mx]) and co[Mx]>0
    Q=sp.Poly(sum(c*y**(i-Mx) for i,c in enumerate(co) if i>=Mx),y)
    if Q.degree()>0:
        rr=sp.real_roots(Q); assert len(rr)==Q.degree() and len(set(rr))==len(rr) and all(-1<r<0 for r in rr)
@lru_cache(None)
def unord(n,mn=2):
    if n==1: return ((),)
    return tuple((d,)+r for d in divisors(n) if d>=mn for r in unord(n//d,d))
assert sorted(unord(8))==[(2,2,2),(2,4),(8,)] and len(sp.real_roots(sp.Poly(1+y+y**2,y)))==0
# cited: equal-sum-product exceptional numbers and D(p^a)
def exceptional(n):
    return sum(1 for t in range(2,2*n+1) for f in unord(t) if len(f)>=2 and t-sum(v-1 for v in f)==n)==1
assert [n for n in range(2,450) if exceptional(n)]==[2,3,4,6,24,114,174,444]
from sympy.utilities.iterables import partitions
for pr in (2,3,5):
    for a in range(1,2*pr+6):
        vals=[sum(pr**i-1 for i,m in pt.items() for _ in range(m)) for pt in partitions(a)]
        assert (len(set(vals))==len(vals))==(a<=2*pr+3)
assert 7+5*1==3*4==12
compare(s,ANS); has(s,'=190569292$','$2,3,4,6,24,114,174,444$','$1,1,3,5,10,15,28,41,69$')
print('ok:',len(ANS),'numeric answers, partitions to 14, Glaisher, pentagonal, Gaussian boxes, dominance game k<=5, designated summands, GK n=1,2, squarefree n<700, equal-sum-product')
