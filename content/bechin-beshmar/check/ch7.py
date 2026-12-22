# recomputes every number of chapter 7 (Stirling numbers and relatives) and compares it with the text
from itertools import permutations,product
from math import comb,factorial
from functools import lru_cache
import sympy as sp, numpy as np
from answers import chapter,compare,has
s=chapter('ch07.md'); ANS={}
x,q,t=sp.symbols('x q t')
def setparts(xs):
    if not xs: yield []; return
    for p in setparts(xs[1:]):
        for i in range(len(p)): yield p[:i]+[[xs[0]]+p[i]]+p[i+1:]
        yield [[xs[0]]]+p
def cycles(p):
    seen=set();out=[]
    for i in range(len(p)):
        if i not in seen:
            c=[];j=i
            while j not in seen: seen.add(j);c.append(j);j=p[j]
            out.append(c)
    return out
S={(n,k):sum(len(p)==k for p in setparts(list(range(n)))) for n in range(8) for k in range(8)}
c={(n,k):sum(len(cycles(p))==k for p in permutations(range(n))) for n in range(8) for k in range(8)}
for n in range(1,8):
    for k in range(1,8): assert S[n,k]==S[n-1,k-1]+k*S[n-1,k] and c[n,k]==c[n-1,k-1]+(n-1)*c[n-1,k]
ff=lambda y,k:sp.prod([y-i for i in range(k)])
for n in range(8):
    assert sp.expand(x**n-sum(S[n,k]*ff(x,k) for k in range(n+1)))==0
    assert sp.expand(ff(x,n)-sum((-1)**(n-k)*c[n,k]*x**k for k in range(n+1)))==0
    assert sp.expand(sp.prod([x+i for i in range(n)])-sum(c[n,k]*x**k for k in range(n+1)))==0
assert sp.expand(ff(x,3))==x**3-3*x**2+2*x
MS=sp.Matrix(4,4,lambda n,k:S[n,k]); Mc=sp.Matrix(4,4,lambda n,k:(-1)**(n-k)*c[n,k] if k<=n else 0)
assert MS==sp.Matrix([[1,0,0,0],[0,1,0,0],[0,1,1,0],[0,1,3,1]]) and Mc==sp.Matrix([[1,0,0,0],[0,1,0,0],[0,-1,1,0],[0,2,-3,1]]) and MS*Mc==sp.eye(4)
ANS['ex-falling-four']=S[4,2]; assert [S[4,k] for k in range(1,5)]==[1,7,6,1]
m=sp.symbols('m'); assert sp.expand(sum(S[3,k]*ff(m+1,k+1)/(k+1) for k in range(1,4))-(m*(m+1)/2)**2)==0
ANS['ex-sum-power']=sum(i**3 for i in range(1,11)); assert ANS['ex-sum-power']==3025
# r-Stirling
def Sr(n,k,r): return sum(len(p)==k and all(sum(v<r for v in b)<=1 for b in p) for p in setparts(list(range(n))))
T2=[[Sr(n,k,2) for k in range(2,6)] for n in range(2,7)]
assert T2==[[1,0,0,0],[2,1,0,0],[4,5,1,0],[8,19,9,1],[16,65,55,14]]
assert Sr(4,2,2)==4; ANS['ex-r-two']=Sr(5,3,2); assert ANS['ex-r-two']==19==12+6+1
for r in range(0,4):
    for n in range(r,7):
        assert sp.expand((x+r)**(n-r)-sum(Sr(n,k,r)*ff(x,k-r) for k in range(r,n+1)))==0
        if n>r:
            for k in range(r,n+1): assert Sr(n,k,r)==(Sr(n-1,k-1,r) if k>r else 0)+k*Sr(n-1,k,r)
assert [Sr(n,2,2) for n in range(2,8)]==[2**(n-2) for n in range(2,8)]
assert sp.expand(4+5*x+x*(x-1)-(x+2)**2)==0
# Lah: ordered blocks
def lah_brute(n,k):
    tot=0
    for p in setparts(list(range(n))):
        if len(p)==k: tot+=np.prod([factorial(len(b)) for b in p])
    return int(tot)
lah=lambda n,k:comb(n-1,k-1)*factorial(n)//factorial(k)
for n in range(1,7):
    for k in range(1,n+1):
        assert lah(n,k)==lah_brute(n,k) and (n==1 or lah(n,k)==(lah(n-1,k-1) if k>1 else 0)+(n+k-1)*(lah(n-1,k) if k<n else 0))
assert lah(4,2)==36==3*12; ANS['ex-lah-sum']=sum(lah(4,k) for k in range(1,5)); assert [lah(4,k) for k in range(1,5)]==[24,36,12,1]
# graphical Stirling and chromatic polynomials
def gS(n,E,k): return sum(len(p)==k and all(not(a in b and d in b) for b in p for (a,d) in E) for p in setparts(list(range(n))))
def chrom(n,E,y): return sum(all(col[a]!=col[d] for a,d in E) for col in product(range(y),repeat=n))
C4=[(0,1),(1,2),(2,3),(3,0)]; assert [gS(4,C4,k) for k in (2,3,4)]==[1,2,1]
assert sp.expand(ff(x,2)+2*ff(x,3)+ff(x,4)-((x-1)**4+(x-1)))==0 and chrom(4,C4,3)==18==6+12
P4=[(0,1),(1,2),(2,3)]; assert [gS(4,P4,k) for k in (1,2,3,4)]==[0,1,3,1]
ANS['ex-path-stirling']=chrom(4,P4,3); assert ANS['ex-path-stirling']==24==6+3*6
C5=[(i,(i+1)%5) for i in range(5)]; ANS['ex-cycle-five']=gS(5,C5,3); assert ANS['ex-cycle-five']==5
import random; random.seed(7)
for _ in range(30):
    n=random.randint(2,6); E=[(a,b) for a in range(n) for b in range(a+1,n) if random.random()<.4]
    for y in range(4): assert chrom(n,E,y)==sum(gS(n,E,k)*ff(y,k) for k in range(n+1))
    if E:   # deletion-contraction
        (u,v)=E[0]; rest=E[1:]; mp=lambda w:u if w==v else (w if w<v else w-1); mu=mp(u)
        Ec={tuple(sorted((mp(a),mp(b)))) for a,b in rest if mp(a)!=mp(b)}
        for k in range(n+1): assert gS(n,E,k)==gS(n,rest,k)-gS(n-1,sorted(Ec),k)
    r=random.randint(0,min(3,n)); K=[(a,b) for a in range(r) for b in range(a+1,r)]
    for k in range(n+1): assert gS(n,K,k)==Sr(n,k,r) and gS(n,[],k)==S[n,k]
# Stirling-like triangles: the table, Eulerian, Gaussian
des=lambda p:sum(p[i]>p[i+1] for i in range(len(p)-1))
A={(n,k):sum(des(p)==k for p in permutations(range(1,n+1))) for n in range(1,7) for k in range(6)}
assert A[3,1]==4 and sorted(''.join(map(str,p)) for p in permutations((1,2,3)) if des(p)==1)==['132','213','231','312']
for n in range(2,7):
    for k in range(n): assert A[n,k]==(n-k)*(A[n-1,k-1] if k>0 else 0)+(k+1)*A[n-1,k]
ANS['ex-euler-four']=A[4,1]; assert A[4,1]==11==3+8
def gauss(n,k):
    if k<0 or k>n: return 0
    if n==0: return 1
    return sp.expand(gauss(n-1,k-1)+q**k*gauss(n-1,k))
g=gauss(4,2); assert sp.expand(g-(1+q**2)*(1+q+q**2))==0 and sp.Poly(g,q).all_coeffs()[::-1]==[1,1,2,1,1]
assert sorted(a+b-3 for a in range(1,5) for b in range(a+1,5))==[0,1,2,2,3,4]
ANS['ex-gauss-q']=sp.Poly(g,q).coeff_monomial(q**2)
@lru_cache(None)
def S8(n,k): return 1 if n==k==0 else 0 if n==0 or k==0 else S8(n-1,k-1)+k*S8(n-1,k)   # the recurrence, checked by brute force up to 7 above
M=sp.Matrix(9,9,lambda n,k:S8(n,k)); Mi=M.inv()
@lru_cache(None)
def c8(n,k): return 1 if n==k==0 else 0 if n==0 or k==0 else c8(n-1,k-1)+(n-1)*c8(n-1,k)
assert all(Mi[n,k]==(-1)**(n-k)*c8(n,k) for n in range(9) for k in range(n+1))
ANS['ex-triangle-inverse']=Mi[8,2]; assert Mi[8,2]==13068
# section 7.5: factorizations of 72, Touchard, des-maj real roots, chain bases Gram identity
def facts(n,mn=2):
    if n==1: yield (); return
    for d in range(mn,n+1):
        if n%d==0:
            for r in facts(n//d,d): yield (d,)+r
assert [sum(len(f)==k for f in facts(72)) for k in range(1,6)]==[1,5,6,3,1]
assert all(sum(len(f)==k for f in facts(30*7))==S[4,k] for k in range(1,5)) and [sum(len(f)==k for f in facts(32)) for k in range(1,6)]==[1,2,2,1,1]
B=[sum(S8(n,k) for k in range(n+1)) for n in range(9)]
for p in (2,3,5,7):
    Bp=[sum(sum(len(pp)==k for pp in setparts(list(range(n)))) for k in range(n+1)) for n in range(p+2)]
    assert (Bp[p]-Bp[0]-Bp[1])%p==0 and (Bp[p+1]-Bp[1]-Bp[2])%p==0
assert B[5]==52 and 52%5==2
from collections import Counter
for N in range(2,8):
    cnt=Counter()
    for p in permutations(range(N)):
        D=[i+1 for i in range(N-1) if p[i]>p[i+1]]; cnt[(len(D),sum(D))]+=1
    for qq in (0.3,0.5,1.0,2.0,3.0):
        co=[0.0]*N
        for (d,mj),v in cnt.items(): co[d]+=v*qq**mj
        r=np.roots(co[::-1]); assert max(abs(r.imag),default=0)<1e-6*max(1,max(abs(r),default=1))
ss,tt=sp.symbols('s tt'); G=sp.exp((sp.exp(ss)-1)*(sp.exp(tt)-1)); ser=sp.expand(sp.series(sp.expand(sp.series(G,ss,0,4).removeO()),tt,0,4).removeO())
for n in range(4):
    for mm in range(4): assert sp.simplify(ser.coeff(ss,n).coeff(tt,mm)*factorial(n)*factorial(mm)-sum(factorial(k)*S[n,k]*S[mm,k] for k in range(4)))==0
# graphical first kind: complete graph gives c(n,k), path gives C(k, n-k)
def gc(n,E,k):
    adj={frozenset(e) for e in E}
    return sum(len(cycles(p))==k and all(len(cy)==1 or all(frozenset((cy[i],cy[(i+1)%len(cy)])) in adj for i in range(len(cy))) for cy in cycles(p)) for p in permutations(range(n)))
for n in range(1,7):
    Kn=[(a,b) for a in range(n) for b in range(a+1,n)]; Pn=[(i,i+1) for i in range(n-1)]
    for k in range(1,n+1): assert gc(n,Kn,k)==c[n,k] and gc(n,Pn,k)==comb(k,n-k)
compare(s,ANS); has(s,'=13068$','$B_5=52\\equiv2=B_0+B_1$','(x-1)^4+(x-1)$')
print('ok:',len(ANS),'numeric answers, Stirling bases and inverse matrices, r-Stirling and Broder, Lah, graphical Stirling and chromatic polynomials, Eulerian and Gaussian, factorizations, Touchard, des-maj roots, Gram identity')
