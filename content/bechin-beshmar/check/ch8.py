# recomputes every number of chapter 8 (generating functions and recursions) and the cited claims it relies on
from itertools import product
from math import comb,factorial
from fractions import Fraction
import sympy as sp
from answers import chapter,compare,has
s=chapter('ch08.md'); ANS={}
def walks(n):
    out=[]
    for w in product((1,0,-1),repeat=n):
        h=0
        for st in w:
            h+=st
            if h<0: break
        else: out.append((w,h))
    return out
Wk=[walks(n) for n in range(11)]
M=[sum(h==0 for _,h in Wk[n]) for n in range(11)]; Wt=[len(Wk[n]) for n in range(11)]
assert M==[1,1,2,4,9,21,51,127,323,835,2188] and Wt[:9]==[1,2,5,13,35,96,267,750,2123]
assert sorted(''.join('UFD'[1-x] for x in w) for w,h in Wk[3] if h==0)==sorted(['UFD','FUD','UDF','FFF'])
for n in range(1,11):   # theorem meander-three and the exercise on 3j+1
    assert sum(h%3==0 for _,h in Wk[n])==Wt[n-1]==sum(h%3==1 for _,h in Wk[n])
ANS['ex-height-one']=sum(h%3==2 for _,h in Wk[8]); assert ANS['ex-height-one']==623==2123-1500
C=lambda n:comb(2*n,n)//(n+1)
assert all(M[n]==sum(comb(n,2*k)*C(k) for k in range(n//2+1)) for n in range(11))
ANS['ex-motzkin-five']=M[5]; ANS['ex-motzkin-sum']=M[8]; assert 1+10+5*2==21 and 1+28+140+140+14==323
x,u,t=sp.symbols('x u t')
inv=sp.series(1/(1-x-x**2),x,0,8).removeO(); ANS['ex-series-inverse']=inv.coeff(x,5)
Mx=(1-x-sp.sqrt(1-2*x-3*x**2))/(2*x**2); ser=sp.series(Mx,x,0,10).removeO()
assert [ser.coeff(x,n) for n in range(10)]==M[:10] and sp.expand(sp.series(1+x*Mx+x**2*Mx**2-Mx,x,0,10).removeO())==0
assert all(M[n]==M[n-1]+sum(M[k]*M[n-2-k] for k in range(n-1)) for n in range(2,11)); ANS['ex-motzkin-rec']=M[9]
assert sum(M[k]*M[7-k] for k in range(8))==512
w=[1]; [w.append(3*w[-1]-M[n-1]) for n in range(1,10)]; assert w==Wt[:10]; ANS['ex-meander-total']=w[4]
for n in range(1,7):   # equation (1) coefficientwise
    for h in range(n+1):
        a=lambda m,hh:sum(1 for _,g in Wk[m] if g==hh) if 0<=hh<=m else 0
        assert a(n,h)==a(n-1,h-1)+a(n-1,h)+a(n-1,h+1)
# Lagrange inversion
def lag(phi,n,k): return Fraction(k,n)*sp.series(phi**n,t,0,n-k+1).removeO().coeff(t,n-k)
for n in range(1,8):
    assert lag(sp.exp(t),n,1)==Fraction(n**(n-1),factorial(n)) and lag((1+t)**2,n,1)==C(n)
    assert lag((1+t)**3,n,1)==comb(3*n,n)//(2*n+1) and lag(1+t+t**2,n,1)==M[n-1]
    if n>=2: assert lag(sp.exp(t),n,2)*factorial(n)/2==(n-1)*n**(n-2)
ANS['ex-ternary']=comb(12,4)//9; ANS['ex-forest-lagrange']=4*5**3; assert ANS['ex-ternary']==55 and comb(4,1)*5**3==500
T=0
for _ in range(8): T=sp.series(x*(1+T)**3,x,0,7).removeO()
assert [T.coeff(x,n) for n in range(1,6)]==[1,3,12,55,273]
# exponential formula
G=sum(2**comb(n,2)*x**n/sp.factorial(n) for n in range(8)); L=sp.series(sp.log(G),x,0,7).removeO()
conn=[L.coeff(x,n)*sp.factorial(n) for n in range(1,7)]; assert conn==[1,1,4,38,728,26704]; ANS['ex-connected-graphs-four']=conn[3]
from itertools import combinations
def connected(n,E):
    seen={0}; st=[0]
    while st:
        v=st.pop()
        for a,b in E:
            for p,q in ((a,b),(b,a)):
                if p==v and q not in seen: seen.add(q); st.append(q)
    return len(seen)==n
pairs=list(combinations(range(4),2)); assert sum(connected(4,[pairs[i] for i in range(6) if m>>i&1]) for m in range(64))==38==64-(16+3+6+1)
E2=sp.series(sp.exp(x+x**2/2),x,0,8).removeO(); inv_=[E2.coeff(x,n)*sp.factorial(n) for n in range(8)]; assert inv_==[1,1,2,4,10,26,76,232]
from itertools import permutations
assert sum(all(p[p[i]]==i for i in range(6)) for p in permutations(range(6)))==76; ANS['ex-involution']=76
Bell=sp.series(sp.exp(sp.exp(x)-1),x,0,7).removeO(); assert [Bell.coeff(x,n)*sp.factorial(n) for n in range(7)]==[1,1,2,5,15,52,203]
D=sp.series(sp.exp(-x)/(1-x),x,0,7).removeO(); assert [D.coeff(x,n)*sp.factorial(n) for n in range(7)]==[1,0,1,2,9,44,265]
# Hankel determinants, super Catalan
def det(rows): return sp.Matrix(rows).det()
assert det([[1,1,2],[1,2,5],[2,5,14]])==1
for n in range(1,11):
    assert det([[C(i+j) for j in range(n)] for i in range(n)])==1 and det([[C(i+j+1) for j in range(n)] for i in range(n)])==1
    assert det([[sum(comb(i+j,2*k)*C(k) for k in range(20)) for j in range(n)] for i in range(n)])==1
ANS['ex-hankel-catalan']=1
S=lambda m,n:Fraction(factorial(2*m)*factorial(2*n),factorial(m)*factorial(n)*factorial(m+n))
tab=[[1,2,6,20,70],[2,2,4,10,28],[6,4,6,12,28],[20,10,12,20,40]]
assert all(S(m,n)==tab[m][n] for m in range(4) for n in range(5))
for m in range(12):
    for n in range(12): assert 4*S(m,n)==S(m+1,n)+S(m,n+1) and S(m,n).denominator==1
    assert S(0,m)==comb(2*m,m) and S(1,m)==2*C(m)
    assert S(m,m+2)==comb(2*m+2,m+1)+4*C(m) and S(m,m+4)==64*C(m)+2*(2*m+3)*C(m+1)
ANS['ex-super-two-four']=int(S(2,4)); assert 4*28-84==28
ANS['ex-lucas-central']=comb(20,10)%3; assert comb(20,10)==184756==3*61585+1 and comb(2,1)**2%3==1
# cited: A005773 Hankel determinants with period 6 (On Two Determinant Conjectures of OEIS A005773)
c=[1]+[sum(comb(n,k)*comb(k,k//2) for k in range(n+1)) for n in range(0,75)]
assert c[:9]==[1,1,2,5,13,35,96,267,750] and c[1:10]==Wt[:9]
def bareiss(A):
    A=[r[:] for r in A]; n=len(A); sg=1; pv=1
    for k in range(n-1):
        if A[k][k]==0:
            for i in range(k+1,n):
                if A[i][k]: A[k],A[i]=A[i],A[k]; sg=-sg; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n): A[i][j]=(A[i][j]*A[k][k]-A[i][k]*A[k][j])//pv
        pv=A[k][k]
    return sg*A[-1][-1]
for n in range(1,37): assert bareiss([[c[i+j] for j in range(n)] for i in range(n)])=={1:1,2:1,0:0,3:0,4:-1,5:-1}[n%6]
# cited: the canonical Catalan expansion of S(m,m+t) and q-factorizations (Meta-counting and super Catalan numbers near the diagonal)
for tt in range(2,12):
    J=tt//2-1; p=lambda i:sum(comb(tt-i-3-2*j,i-2*j) for j in range(i//2+1) if tt-i-3-2*j>=0)
    Lt=lambda m:4*m+2*tt-2*(-1)**(tt//2) if tt%2==0 else 8*m+4*(tt-1)-4*tt*(-1)**((tt-1)//2)
    assert all(S(m,m+tt)==sum((-1)**i*4**(tt-2*i-1)*p(i)*C(m+i) for i in range(J))+Lt(m)*C(m+J) for m in range(20))
# cited: the seven Lucas sequences have the Lucas property (Integer sequences with the Lucas property and slow growth)
cb=lambda n:comb(n,n//2) if n%2==0 else 0
seven=[lambda n:1,lambda n:(-1)**n,lambda n:2**n,lambda n:(-2)**n,lambda n:int(n==0),cb,lambda n:(-1)**(n//2)*cb(n)]
def dig(n,p):
    d=[]
    while n: d.append(n%p); n//=p
    return d or [0]
for f in seven:
    for p in (2,3,5,7,11):
        for n in range(200):
            pr=1
            for d in dig(n,p): pr*=f(d)
            assert (f(n)-pr)%p==0
compare(s,ANS); has(s,'$1,1,4,38,728,26704$','$1,1,2,5,13,35,96,\\dots$','$2123$','$p(n)$' if False else '$M_n$')
print('ok:',len(ANS),'numeric answers, walks to 10 and the mod-3 theorem, Motzkin, Lagrange, exponential formula, Hankel, super Catalan, A005773 Hankel to 36, Lucas sequences')
