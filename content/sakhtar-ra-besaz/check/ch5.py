# recomputes every number of chapter 5 (de Bruijn sequences, matrix tree theorem, BEST, Lyndon words, necklaces and graph binomial coefficients) by brute force and compares it with the text; also re-checks the cited claims of the two Guo-Krattenthaler papers
from itertools import product,combinations,permutations
from math import comb,factorial,gcd
from fractions import Fraction
from functools import lru_cache,reduce
import re,io,contextlib,os
import numpy as np
from sympy import mobius,divisors,totient
from answers import chapter,compare,has
s=chapter('ch05.md'); ANS={}
def run_code(i):
    code=re.findall(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S)[i]; buf=io.StringIO()
    with contextlib.redirect_stdout(buf): exec(code,{})
    return buf.getvalue().strip()
# 5.1 de Bruijn sequences by exhaustive search: cyclic sequences of length k^n written from 0^n
def debruijn_all(k,n,keep=False):
    L=k**n; found=[]; cnt=0
    def go(q,seen):
        nonlocal cnt
        if len(q)==L:
            ss=q+q[:n-1]
            if len({tuple(ss[i:i+n]) for i in range(L)})==L:
                cnt+=1
                if keep: found.append(''.join(map(str,q)))
            return
        for c in range(k):
            q.append(c); t=tuple(q[-n:])
            if t not in seen: seen.add(t); go(q,seen); seen.discard(t)
            q.pop()
    q=[0]*n; go(q,{tuple(q)}); return found if keep else cnt
db=lambda k,n: Fraction(factorial(k)**(k**(n-1)),k**n)
t51=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s[:s.index('## ۵.۲')],re.M); assert len(t51)==5
for n,codes,press,count in t51:
    n=int(n); assert int(codes)==2**n and int(press)==2**n+n-1 and int(count)==debruijn_all(2,n)==db(2,n)==2**(2**(n-1)-n)
has(s,'$0,0,1,4,11$','$16+3=19$')
assert debruijn_all(2,3,True)==['00010111','00011101']
w='00010111'; assert [ (w+w)[i:i+3] for i in range(8)]==['000','001','010','101','011','111','110','100']
assert ''.join(e[-1] for e in ['000','001','010','101','011','111','110','100'])=='01011100' and '01011100' in w+w
lk='0010211220'; assert [lk[i:i+2] for i in range(9)]==['00','01','10','02','21','11','12','22','20'] and len(lk)==3**2+1; ANS['ex-lock-three']=10
for m in range(1,4):    # A^m = J for the de Bruijn graph, diameter m
    for k in (2,3):
        V=list(product(range(k),repeat=m)); ix={v:i for i,v in enumerate(V)}; A=np.zeros((len(V),)*2,dtype=int)
        for v in V:
            for c in range(k): A[ix[v],ix[v[1:]+(c,)]]+=1
        assert (np.linalg.matrix_power(A,m)==1).all()
def prefer_one(n):
    q=[0]*n; seen={tuple(q)}
    while True:
        for c in (1,0):
            t=tuple(q[len(q)-n+1:]+[c]) if n>1 else (c,)
            if t not in seen: seen.add(t); q.append(c); break
        else: return q
for n in range(1,13):
    q=prefer_one(n); assert len(q)==2**n+n-1 and len({tuple(q[i:i+n]) for i in range(len(q)-n+1)})==2**n
ANS['ex-prefer-one']=len(prefer_one(5)); assert ANS['ex-prefer-one']==36
# 5.2 matrix tree theorem: determinants against enumeration
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return int(d)
def lap(n,E):
    L=[[0]*n for _ in range(n)]
    for a,b in E: L[a][a]+=1; L[b][b]+=1; L[a][b]-=1; L[b][a]-=1
    return L
def tau(n,E,r=0): L=lap(n,E); return det([[x for j,x in enumerate(row) if j!=r] for i,row in enumerate(L) if i!=r])
def brute_trees(n,E):
    c=0
    for T in combinations(E,n-1):
        p=list(range(n))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        ok=True
        for a,b in T:
            ra,rb=f(a),f(b)
            if ra==rb: ok=False; break
            p[ra]=rb
        c+=ok
    return c
K=lambda n:[(i,j) for i in range(n) for j in range(i+1,n)]
K4e=[e for e in K(4) if e!=(0,1)]
assert tau(4,K4e,2)==brute_trees(4,K4e)==8 and det([[2,0,-1],[0,2,-1],[-1,-1,3]])==8 and comb(5,3)-2==8
has(s,'$2\\cdot5-1\\cdot2=8$','\\binom53=10')
assert run_code(0)=='384 2000'
cube=[(a,b) for a in range(8) for b in range(a+1,8) if bin(a^b).count('1')==1]
pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
for n,E,ev in ((8,cube,[0,2,2,2,4,4,4,6]),(10,pet,[0]+[2]*5+[5]*4)):
    assert np.allclose(sorted(np.linalg.eigvalsh(np.array(lap(n,E)))),ev) and round(np.prod(ev[1:])/n)==tau(n,E)
assert brute_trees(8,cube)==384
for n in range(2,8): assert tau(n,K(n))==n**(n-2) and all(tau(n,K(n),r)==n**(n-2) for r in range(n))
def Kmn(m,n): return [(i,m+j) for i in range(m) for j in range(n)]
for m in range(1,5):
    for n in range(1,5): assert tau(m+n,Kmn(m,n))==m**(n-1)*n**(m-1)
ANS['ex-tree-kmn']=tau(6,Kmn(3,3)); assert ANS['ex-tree-kmn']==81
luc=[2,1]
for _ in range(30): luc.append(luc[-1]+luc[-2])
def wheel(n): return [(i,(i+1)%n) for i in range(n)]+[(n,i) for i in range(n)]
for n in range(3,11): assert tau(n+1,wheel(n))==luc[2*n]-2
assert brute_trees(6,wheel(5))==121 and luc[10]==123; ANS['ex-wheel-trees']=tau(6,wheel(5))
for n in range(3,9): assert tau(n,[(i,(i+1)%n) for i in range(n)])==n
def dtau(N,arcs,r):     # in-trees by the directed matrix tree theorem and by enumeration
    L=[[0]*N for _ in range(N)]
    for a,b in arcs:
        if a!=b: L[a][a]+=1; L[a][b]-=1
    d=det([[x for j,x in enumerate(row) if j!=r] for i,row in enumerate(L) if i!=r]) if N>1 else 1
    out=[[e for e in arcs if e[0]==v and e[1]!=v] for v in range(N)]; c=0
    for ch in product(*[out[v] for v in range(N) if v!=r]):
        f={a:b for a,b in ch}; ok=True
        for v in f:
            seen=set(); x=v
            while x!=r:
                if x in seen: ok=False; break
                seen.add(x); x=f[x]
            if not ok: break
        c+=ok
    assert c==d; return d
ANS['ex-in-trees']=dtau(3,[(0,1),(1,2),(2,0),(0,2)],2); assert ANS['ex-in-trees']==2
import random
for t in range(40):
    R=random.Random(t); N=R.randint(2,5); arcs=[(R.randrange(N),R.randrange(N)) for _ in range(R.randint(N,9))]
    for r in range(N): dtau(N,arcs,r)
# 5.3 BEST: Eulerian circuits counted directly, the de Bruijn graph spectrum, K_n*
def ec(N,arcs):
    E=len(arcs); out=[[i for i,(a,b) in enumerate(arcs) if a==v] for v in range(N)]; cnt=0
    def go(v,used,k):
        nonlocal cnt
        if k==E: cnt+=1; return
        for i in out[v]:
            if not used>>i&1: go(arcs[i][1],used|1<<i,k+1)
    go(arcs[0][1],1,1); return cnt          # circuits that begin with arc 0, i.e. cyclic circuits
def dbgraph(k,m):
    V=list(product(range(k),repeat=m)); ix={v:i for i,v in enumerate(V)}
    return len(V),[(ix[w[:m]],ix[w[1:]]) for w in product(range(k),repeat=m+1)]
for k,m in ((2,1),(2,2),(2,3),(3,1),(2,4)):
    N,arcs=dbgraph(k,m); t=[dtau(N,arcs,r) for r in range(N)] if N<=8 else [dtau(N,arcs,0)]
    assert len(set(t))==1 and t[0]==k**(k**m-m-1) and ec(N,arcs)==t[0]*factorial(k-1)**N==db(k,m+1)
    L=k*np.eye(N)-np.array([[sum(1 for a,b in arcs if a==i and b==j) for j in range(N)] for i in range(N)])
    ev=sorted(np.linalg.eigvals(L).real); assert np.allclose(ev,[0]+[k]*(N-1))
assert debruijn_all(3,2)==24==db(3,2) and debruijn_all(3,3)==373248==db(3,3) and debruijn_all(4,2)==db(4,2)
has(s,'$\\frac{6^3}{9}=24$','$\\frac{6^9}{27}=373248$'); ANS['ex-debruijn-three-two']=int(db(3,2))
for k in range(1,6): assert db(k,1)==factorial(k-1)==debruijn_all(k,1)
for n in (3,4):
    arcs=[(a,b) for a in range(n) for b in range(n) if a!=b]
    assert ec(n,arcs)==n**(n-2)*factorial(n-2)**n
ANS['ex-best-complete']=ec(4,[(a,b) for a in range(4) for b in range(4) if a!=b]); assert ANS['ex-best-complete']==256
# 5.4 Lyndon words: table, lemmas, factorization, Duval, FKM
def lyndon(w): return len(w)>0 and all(w<w[i:]+w[:i] for i in range(1,len(w)))
def Lk(k,n): return sum(mobius(n//d)*k**d for d in divisors(n))//n
tl=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s[s.index('## ۵.۴'):s.index('## ۵.۵')],re.M); assert len(tl)==8
for n,a,b in tl:
    n=int(n)
    for k,v in ((2,a),(3,b)): assert int(v)==Lk(k,n)==sum(lyndon(''.join(map(str,w))) for w in product(range(k),repeat=n))
assert [''.join(w) for n in (1,2,4) for w in product('01',repeat=n) if lyndon(''.join(w))]==['0','1','01','0001','0011','0111']
for n in range(1,9):     # the suffix lemma and the product lemma, exhaustively over three letters
    for w in map(''.join,product('012',repeat=n)): assert lyndon(w)==all(w<w[i:] for i in range(1,n))
LY=[w for n in range(1,6) for w in map(''.join,product('012',repeat=n)) if lyndon(w)]
for u in LY:
    for v in LY:
        if u<v: assert lyndon(u+v)
def cfl(w):
    out=[]
    while w:
        m=min(w[i:] for i in range(len(w))); out.insert(0,m); w=w[:-len(m)]
    return out
for n in range(1,10):
    for w in map(''.join,product('01',repeat=n)):
        F=cfl(w); assert ''.join(F)==w and all(map(lyndon,F)) and all(F[i]>=F[i+1] for i in range(len(F)-1))
code=re.findall(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S)[1]; g={}; exec(code.split('for w in')[0],g)
for n in range(1,11):
    for w in map(''.join,product('012' if n<8 else '01',repeat=n)): assert g['duval'](w)==cfl(w)
assert run_code(1).split('\n')==["1101011 ['1', '1', '01011']","0101100100 ['01011', '001', '0', '0']","0010110010 ['001011', '001', '0']"]
has(s,'$1101011=1\\cdot1\\cdot01011$','$0101100100=01011\\cdot001\\cdot0\\cdot0$','$001011\\cdot001\\cdot0$')
ANS['ex-cfl-factor']=len(cfl('0010110010')); assert min('001011001'[i:] for i in range(9))=='001'
ser=[1]+[0]*12          # the product formula: prod (1-x^n)^(-L_k(n)) = 1/(1-kx), up to x^12, k=2,3
for k in (2,3):
    P=[1]+[0]*12
    for n in range(1,13):
        for _ in range(Lk(k,n)):
            for i in range(n,13): P[i]+=P[i-n]
    assert P==[k**i for i in range(13)] and all(sum(d*Lk(k,d) for d in divisors(n))==k**n for n in range(1,13))
ANS['ex-lyndon-six-three']=Lk(3,6); assert (729-27-9+3)//6==116==ANS['ex-lyndon-six-three']
def fkm(k,n): return ''.join(w for w in sorted(''.join(map(str,x)) for d in divisors(n) for x in product(range(k),repeat=d) if lyndon(''.join(map(str,x)))))
def is_db(q,k,n): ss=q+q[:n-1]; return len(q)==k**n and len({ss[i:i+n] for i in range(len(q))})==k**n
for k,N in ((2,10),(3,5),(4,3)):
    for n in range(1,N+1): assert is_db(fkm(k,n),k,n)
for k,n in ((2,1),(2,2),(2,3),(2,4),(3,2),(2,5)): assert fkm(k,n)==min(debruijn_all(k,n,True))
assert fkm(2,4)=='0000100110101111' and fkm(3,2)=='001021122' and lk[:-1]==fkm(3,2)
LY32=[''.join(map(str,x)) for d in (1,2) for x in product(range(3),repeat=d) if lyndon(''.join(map(str,x)))]; ANS['ex-fkm-three']=len(LY32); assert sorted(LY32)==['0','01','02','1','12','2']
# 5.5 necklaces with given beads, graph binomial coefficients, cyclic sieving
def Nnk(n,k): return sum(totient(d)*comb(n//d,k//d) for d in divisors(gcd(n,k)) if n>0)//n if k else 1
def orbits(n,k,group):
    seen=set(); c=0
    for S in combinations(range(n),k):
        if S in seen: continue
        c+=1
        for g in group: seen.add(tuple(sorted(g[x] for x in S)))
    return c
rot=lambda n:[[(x+r)%n for x in range(n)] for r in range(n)]
dih=lambda n:rot(n)+[[(r-x)%n for x in range(n)] for r in range(n)]
rev=lambda n:[list(range(n)),list(range(n-1,-1,-1))]
tn=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s[s.index('## ۵.۵'):],re.M); assert len(tn)==7
for k,c,v in tn: assert int(c)==comb(6,int(k)) and int(v)==Nnk(6,int(k))==orbits(6,int(k),rot(6))
for n in range(1,13):
    for k in range(n+1):
        o=orbits(n,k,rot(n)); assert o==Nnk(n,k)
        assert o==sum(1 for S in combinations(range(n),k) if (sum(S)-comb(k,2))%n==0)
        p=orbits(n,k,rev(n)); assert 2*p==(comb(n,k) if n%2==0 and k%2 else comb(n,k)+comb(n//2,k//2))
        assert orbits(n,k,[[x for x in range(n)]])==comb(n,k)
assert sorted(S for S in combinations(range(6),3) if sum(S)%6==3)==[(0,1,2),(0,4,5),(1,3,5),(2,3,4)]
ANS['ex-necklace-eight-four']=Nnk(8,4); assert (70+6+4)//8==10==orbits(8,4,rot(8))
ANS['ex-bracelet-six-three']=orbits(6,3,dih(6)); assert ANS['ex-bracelet-six-three']==3
assert [sum(1 for S in combinations(range(6),3) if all(tuple(sorted(g[x] for x in S))==S for _ in [0])) for g in dih(6)[6:]]==[4,0,4,0,4,0]
ANS['ex-path-seven-three']=orbits(7,3,rev(7)); assert ANS['ex-path-seven-three']==19
ANS['ex-sieve-seven']=sum(1 for S in combinations(range(7),3) if sum(S)%7==3); assert ANS['ex-sieve-seven']==Nnk(7,3)==5
def multi_orbits(content):
    n=sum(content); seen=set(); c=0
    for w in set(permutations(sum(([i]*a for i,a in enumerate(content)),[]))):
        if w in seen: continue
        c+=1
        for r in range(n): seen.add(w[r:]+w[:r])
    return c
ANS['ex-content-necklace']=multi_orbits((2,2,2)); assert (90+6)//6==16==ANS['ex-content-necklace']
# 5.6 the papers: q-polynomials
def padd(a,b):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,x in enumerate(b): r[i]+=x
    return r
@lru_cache(None)
def qb(N,k):
    if k<0 or k>N: return (0,)
    if k==0 or k==N: return (1,)
    return tuple(padd(list(qb(N-1,k-1)),[0]*k+list(qb(N-1,k))))
def subs(p,d):
    r=[0]*((len(p)-1)*d+1)
    for i,x in enumerate(p): r[i*d]=x
    return r
def div_qint(p,n):
    a=[0]*(len(p)+1)
    for i,x in enumerate(p): a[i]+=x; a[i+1]-=x
    out=[0]*len(a)
    for i in range(len(a)): out[i]=a[i]+(out[i-n] if i>=n else 0)
    D=len(a)-1-n
    return None if any(out[i] for i in range(D+1,len(out))) else out[:D+1]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
for n in range(1,13):       # the Gaussian polynomial carries both counts (Proposition 6.1 of the paper)
    for k in range(n+1):
        G=list(qb(n,k)); assert sum(G)==comb(n,k)
        assert sum(G[t] for t in range(0,len(G),n))==Nnk(n,k) and sum(G[t] for t in range(0,len(G),2))==orbits(n,k,rev(n))
for n in range(2,31):       # Fr_{n,i}/[n]_q is a polynomial with nonnegative coefficients for 1<=i<n<=30, and counts aperiodic necklaces at q=1
    for i in range(1,n):
        F=[0]
        for d in divisors(gcd(n,i)):
            if mobius(d): F=padd(F,[mobius(d)*x for x in subs(list(qb(n//d,i//d)),d)])
        r=div_qint(F,n); assert r is not None and min(r)>=0
        if n<=12: assert sum(r)==sum(1 for S in combinations(range(n),i) if min(tuple(sorted((x+t)%n for x in S)) for t in range(n))==S and len({tuple(sorted((x+t)%n for x in S)) for t in range(n)})==n)
def unimodal(c):
    i=0
    while i+1<len(c) and c[i]<=c[i+1]: i+=1
    while i+1<len(c) and c[i]>=c[i+1]: i+=1
    return i>=len(c)-1
def comps(n,k):
    if k==1: yield (n,); return
    for a in range(n-k+1,0,-1):
        for r in comps(n-a,k-1):
            if r[0]<=a: yield (a,)+r
nneck=0
for n in range(3,17):       # Stucky's parity-unimodality and the low-degree theorem for every gcd-1 composition with n<=16
    for k in range(2,n+1):
        for al in comps(n,k):
            if reduce(gcd,al)!=1: continue
            P=[1]; N=0
            for a in al: N+=a; P=pmul(P,list(qb(N,a)))
            C=div_qint(P,n); nneck+=1
            assert C is not None and min(C)>=0 and len(C)-1==(n*n-sum(a*a for a in al))//2-(n-1) and C==C[::-1]
            assert unimodal(C[0::2]) and unimodal(C[1::2])
            if al!=(n-1,1): assert all(C[t]>=C[t-2] for t in range(2,min(max(al),len(C)-1)+1))
            if n<=10: assert sum(C)==multi_orbits(al)
assert div_qint(list(qb(7,3)),7)==[1,0,1,1,1,0,1]; has(s,'$1,0,1,1,1,0,1$','$1,1,1,1$','$0,1,0$')
cat=0
for x in range(2,60):
    for y in range(2,60-x):
        if gcd(x,y)==1:
            C=div_qint(list(qb(x+y,x)),x+y); cat+=1; assert min(C)>=0 and unimodal(C[0::2]) and unimodal(C[1::2])
assert cat==970; has(s,'$970$')
lab=open(os.path.dirname(os.path.abspath(__file__))+'/../labs/lab-lock.body.html').read()
assert 'var M=[[2,3],[2,4],[3,2],[3,3]]' in lab
lab2=open(os.path.dirname(os.path.abspath(__file__))+'/../labs/lab-lyndon.body.html').read()
for w in re.search(r'var EX=\[(.*?)\]',lab2).group(1).replace('"','').split(','): assert len(cfl(w))>=1
# the k-combinations paper (Creat. Math. Inform. 2015): its examples and corollaries, by brute force over automorphisms
def autg(n,E):
    E={frozenset(e) for e in E}
    return [p for p in permutations(range(n)) if {frozenset((p[a],p[b])) for a,b in map(tuple,E)}==E]
def gbin(n,E,k,H=None):
    A=autg(n,E); seen=set(); c=0
    for S in combinations(range(n) if H is None else H,k):
        if S in seen: continue
        c+=1
        for p in A: seen.add(tuple(sorted(p[x] for x in S)))
    return c
gpoly=lambda n,E,H=None:[gbin(n,E,k,H) for k in range(len(H) if H else n,-1,-1)]
for n in range(3,7): assert [gbin(n,[(0,i) for i in range(1,n)],k) for k in range(n+1)]==[1]+[2]*(n-1)+[1]   # Example 2.1 holds for k<n only
assert gbin(8,cube,2)==3
for n in range(3,10):
    for k in range(1,n+1):
        r=comb(n//2-1,k//2) if (n%2==0 and k%2) else comb(n//2,k//2)
        assert 2*n*gbin(n,[(i,(i+1)%n) for i in range(n)],k)==Nnk(n,k)*n+n*r
G45=[(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,6),(6,3)]; G46=[(0,1),(0,2),(1,2),(1,3),(2,4),(3,4)]
assert gpoly(7,G45)==[1,5,12,18,18,12,5,1]==pmul(gpoly(7,G45,[0,1]),gpoly(7,G45,[2,3,4,5,6]))==pmul([1,1],gpoly(7,G45,[0,1,2,3,4,6]))
assert gpoly(7,G45,[2,3,4,5,6])==[1,4,7,7,4,1] and gpoly(7,G45,[0,1,2,3,4,6])==[1,4,8,10,8,4,1]
assert gpoly(5,G46)==[1,3,6,6,3,1] and pmul(gpoly(5,G46,[3,4]),gpoly(5,G46,[0,1,2]))!=gpoly(5,G46)
assert gbin(6,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3)],1,[0,1,2])==2
assert len(autg(4,[(0,1),(1,2),(2,3)]))==len(autg(4,[(0,1),(1,2)]))==2 and gbin(4,[(0,1),(1,2),(2,3)],1)==2!=gbin(4,[(0,1),(1,2)],1)   # Proposition 2.2 needs the same action, not only isomorphic groups
has(s,'k-Combinations of an unlabelled graph','$a^2+ab+b^2$ در','$a^5+4a^4b+7a^3b^2$ $+\\,7a^2b^3+4ab^4+b^5$')
compare(s,ANS)
print('chapter 5: all numbers agree')
