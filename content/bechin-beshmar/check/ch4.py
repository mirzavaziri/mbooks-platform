# recomputes every number of chapter 4 (chains and antichains) and compares it with the text
from itertools import permutations,combinations
from math import comb,factorial
from collections import Counter
import bisect
from sympy import divisors,factorint,isprime
from answers import chapter,compare,has
s=chapter('ch04.md'); ANS={}
Om=lambda n:sum(factorint(n).values())
def antichains(P,lt):
    # all antichains of P (lt strict order), as a list of tuples
    n=len(P); out=[]
    def go(i,ch):
        if i==n: out.append(tuple(P[j] for j in ch)); return
        go(i+1,ch)
        if all(not(lt(P[i],P[j]) or lt(P[j],P[i])) for j in ch): go(i+1,ch+[i])
    go(0,[]); return out
def width_count(P,lt):
    A=antichains(P,lt); w=max(map(len,A)); return w,[a for a in A if len(a)==w],len(A)
def height(P,lt):
    ell={}
    for x in sorted(P,key=lambda x:sum(lt(y,x) for y in P)): ell[x]=1+max([ell[y] for y in P if lt(y,x)],default=0)
    return max(ell.values()),ell
def min_chains(P,lt):   # n minus a maximum matching in the split graph (proof of Dilworth)
    mt={}
    def aug(x,seen):
        for y in P:
            if lt(x,y) and y not in seen:
                seen.add(y)
                if y not in mt or aug(mt[y],seen): mt[y]=x; return True
        return False
    return len(P)-sum(aug(x,set()) for x in P)
dv=lambda a,b:a!=b and b%a==0
D60=divisors(60); w,M,_=width_count(D60,dv); assert w==4 and M==[(4,6,10,15)] and min_chains(D60,dv)==4
ch=[[1,2,4,12,60],[3,6,30],[5,10,20],[15]]; assert sorted(sum(ch,[]))==D60 and all(b%a==0 for c in ch for a,b in zip(c,c[1:]))
h,ell=height(D60,dv); ANS['ex-height-sixty']=h; assert h==5 and all(ell[d]==Om(d)+1 for d in D60)
w,M,_=width_count(list(range(1,11)),dv); ANS['ex-one-to-ten']=len(M); assert w==5 and len(M)==4
for n in range(1,9): assert width_count(list(range(1,2*n+1)),dv)[0]==n
P20=list(range(1,21)); h,ell=height(P20,dv); ANS['ex-mirsky-ell']=h; assert h==5 and ell[12]==4
G=[(a,b) for a in range(1,4) for b in range(1,5)]; le=lambda p,q:p!=q and p[0]<=q[0] and p[1]<=q[1]
w,_,_=width_count(G,le); ANS['ex-dilworth-rect']=w; assert w==3==min_chains(G,le)
# Dilworth and Mirsky on random posets
import random; random.seed(4)
for _ in range(60):
    n=random.randint(1,8); rel={(i,j) for i in range(n) for j in range(i+1,n) if random.random()<.35}
    changed=True
    while changed:
        changed=False
        for (a,b) in list(rel):
            for (c,d) in list(rel):
                if b==c and (a,d) not in rel: rel.add((a,d)); changed=True
    lt=lambda x,y:(x,y) in rel; P=list(range(n))
    assert width_count(P,lt)[0]==min_chains(P,lt)
    hh,ell=height(P,lt); assert len(set(ell.values()))==hh
# Erdős–Szekeres
def lis(p):
    t=[]
    for v in p:
        i=bisect.bisect_left(t,v)
        if i==len(t): t.append(v)
        else: t[i]=v
    return len(t)
mono=lambda p:max(lis(p),lis([-v for v in p]))
assert mono([7,8,9,4,5,6,1,2,3])==3 and mono([4,5,6,1,2,3])==3 and lis([4,5,6,1,2,3])==3 and lis([-v for v in [4,5,6,1,2,3]])==2
for n in range(1,5):
    assert all(mono(p)>n for p in permutations(range(n*n+1))) if n<=2 else True
ANS['ex-no-inc-three']=sum(lis(p)<3 for p in permutations(range(1,5)))
good=sorted(''.join(map(str,p)) for p in permutations(range(1,5)) if mono(p)<3); ANS['ex-no-mono-three']=len(good); assert good==['2143','2413','3142','3412']
ANS['ex-mono-nine']=sum(mono(p)<4 for p in permutations(range(9))); assert ANS['ex-mono-nine']==1764==42**2 and factorial(9)//(5*4*3*4*3*2*3*2*1)==42
# Boolean lattice
sub=lambda a,b:a!=b and a&b==a
for n in range(1,6):
    w,M,tot=width_count(list(range(1<<n)),sub); assert w==comb(n,n//2) and len(M)==(1 if n%2==0 else 2) and (n>4 or tot==[3,6,20,168][n-1])
assert [width_count(list(range(1<<n)),sub)[0] for n in range(1,6)]==[1,2,3,6,10]
ANS['ex-sperner-five']=width_count(list(range(32)),sub)[0]
singles=[1,2,4,8]; ANS['ex-lym-mixed']=max(len(a) for a in antichains(list(range(16)),sub) if set(singles)<=set(a))-4
assert all(sum(1/comb(n,bin(x).count('1')) for x in a)<=1+1e-12 for n in (3,4) for a in antichains(list(range(1<<n)),sub))
# symmetric chains of B_4: 6 chains, 2 of them single
ANS['ex-symmetric-four']=comb(4,2)-comb(4,1); assert comb(4,2)==6 and 1+3+2==6
B3=[[0,1,3,7],[2,6],[4,5]]; assert sorted(sum(B3,[]))==list(range(8)) and all(sub(a,b) and bin(b).count('1')==bin(a).count('1')+1 for c in B3 for a,b in zip(c,c[1:]))
D720=divisors(720); w,M,_=width_count(D720,dv); ANS['ex-divisor-width']=w
assert w==6==sum(1 for d in D720 if Om(d)==3)==sum(1 for d in D720 if Om(d)==4)==min_chains(D720,dv)
# research boxes: 24 and 3r, primes in maximum antichains of {2..20}
w,M,_=width_count(divisors(24),dv); assert len(M)==6==len(antichains(divisors(15),dv))
w,M,_=width_count(list(range(2,21)),dv); F=[11,13,17,19]
assert w==10 and all(set(F)<=set(a) and not any(p in a for p in (2,3,5)) for a in M) and 2*sum(7 in a for a in M)==len(M)
assert [len(antichains(list(range(1<<n)),sub)) for n in range(0,5)]==[2,3,6,20,168]
compare(s,ANS); has(s,'$0.67035\\ldots$','$1764=42^2$','$2,3,6,20,168$')
print('ok:',len(ANS),'numeric answers, divisors of 60 and 720, Dilworth/Mirsky on random posets, Erdős–Szekeres, Sperner/LYM, primes in antichains of {2..20}')
