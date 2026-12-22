# recomputes every number of chapter 2 (Ramsey) by brute force and compares it with the text
from itertools import combinations
from math import comb,factorial
import numpy as np
from answers import chapter,compare,has
s=chapter('ch02.md'); ANS={}
def mono_counts(n):   # number of monochromatic triangles for every 2-colouring of K_n, as one numpy array
    E=list(combinations(range(n),2)); idx={e:i for i,e in enumerate(E)}; m=np.arange(1<<len(E),dtype=np.uint32); tot=np.zeros(len(m),dtype=np.uint8)
    for a,b,c in combinations(range(n),3):
        x,y,z=((m>>idx[e])&1 for e in ((a,b),(b,c),(a,c))); tot+=((x==y)&(y==z)).astype(np.uint8)
    return tot
M5=mono_counts(5); ANS['ex-k5-good']=int((M5==0).sum()); assert ANS['ex-k5-good']==factorial(4)//2==12
M6=mono_counts(6); assert M6.min()==2 and comb(6,3)==20 and max(r*(5-r) for r in range(6))==6
M7=mono_counts(7); ANS['ex-goodman-seven']=int(M7.min()); assert ANS['ex-goodman-seven']==4 and max(r*(6-r) for r in range(7))==9 and comb(7,3)-62//2==4
# the pentagon colouring and the two-triangle colouring of K6
dist=lambda a,b,n:min((a-b)%n,(b-a)%n)
def tris(n,red): return [t for t in combinations(range(n),3) if len({red(*e) for e in combinations(t,2)})==1]
assert tris(5,lambda a,b:dist(a,b,5)==1)==[]
two=lambda a,b:(a<3)==(b<3); assert len(tris(6,two))==2
assert max(len(S) for k in range(1,7) for S in combinations(range(6),k) if all(two(*e) for e in combinations(S,2)))==3
# R(3,4)=9: the K8 colouring, and the numbers in the proofs
red8=lambda a,b:dist(a,b,8) in (1,4)
assert not any(all(red8(*e) for e in combinations(S,2)) for S in combinations(range(8),3)) and not any(not any(red8(*e) for e in combinations(S,2)) for S in combinations(range(8),4))
assert comb(8,3)==56 and comb(8,4)==70 and 3+5==8 and (9*3)%2==1 and comb(5,2)==10
rb=lambda s,t:comb(s+t-2,s-1); assert rb(3,3)==6 and rb(3,4)==10
for k in range(2,12): assert comb(2*k-2,k-1)<4**k
ANS['ex-r35-bound']=5+9; ANS['ex-r44-bound']=9+9
Q={(x*x)%17 for x in range(1,17)}; assert Q=={1,2,4,8,9,13,15,16} and 16 in Q
redp=lambda a,b:(a-b)%17 in Q
assert comb(17,4)==2380 and not any(len({redp(*e) for e in combinations(S,2)})==1 for S in combinations(range(17),4))
# Erdős
def largest(k):
    n=k
    while comb(n+1,k)*2**(1-comb(k,2))<1: n+=1
    return n
ANS['ex-erdos-small']=largest(4); assert ANS['ex-erdos-small']==6 and comb(6,4)==15 and comb(7,4)==35
ANS['ex-r1010']=largest(10); assert ANS['ex-r1010']==100 and largest(20)==5817 and 1-comb(10,2)==-44
assert 2**2.5/6<1 and all(2**(1+k/2)/factorial(k)<1 for k in range(3,30))
assert comb(6,3)/4==5
# three colours and Schur
assert 16>3*5 and 15==3*5
def schur_free(cols,N):
    c={x:i for i,S in enumerate(cols) for x in S}; assert sorted(c)==list(range(1,N+1))
    return not any(c[x]==c[y]==c[x+y] for x in range(1,N+1) for y in range(x,N+1-x))
assert schur_free([{1,4},{2,3}],4) and schur_free([{1,4,10,13},{2,3,11,12},{5,6,7,8,9}],13)
def schur(k):
    N=0
    while True:
        N+=1; col={}
        def bt(i):
            if i>N: return True
            for c in range(k):
                if all(not(col[j]==c and col[i-j]==c) for j in range(1,i//2+1)):
                    col[i]=c
                    if bt(i+1): return True
            return False
        if not bt(1): return N-1
ANS['ex-schur-13']=schur(3); assert schur(2)==4 and ANS['ex-schur-13']==13
# the Concerts paper: the computed h(k) respect the proved bounds
for k,h in ((5,5),(6,10),(7,21)): assert 1<=comb(k,k//2)-h<=k*(k//2)
compare(s,ANS); has(s,'$h(5)=5$','$h(7)=21$','$n=5817$')
print('ok:',len(ANS),'numeric answers, all colourings of K5, K6, K7, K8 and Paley 17 checked, Erdős bounds, Schur numbers')
