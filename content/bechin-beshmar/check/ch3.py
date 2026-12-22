# recomputes every number of chapter 3 (Hall) by brute force and compares it with the text
from itertools import combinations,permutations,product
from math import comb,factorial,prod
import random
from answers import chapter,compare,has
s=chapter('ch03.md'); ANS={}
def sdrs(F): return [x for x in product(*F) if len(set(x))==len(x)]
def hall(F): return all(len(set().union(*(F[i] for i in J)))>=len(J) for k in range(1,len(F)+1) for J in combinations(range(len(F)),k))
clubs=[{1,2},{2,3},{1,3},{1,2,3},{3,4,5,6}]
assert sdrs(clubs)==[] and not hall(clubs) and len(set().union(*clubs[:4]))==3
fixed=clubs[:3]+[{1,2,3,4}]+clubs[4:]; assert hall(fixed) and (1,2,3,4,5) in sdrs(fixed); ANS['ex-count-sdr']=len(sdrs(fixed)); assert ANS['ex-count-sdr']==4
assert sdrs([{1,2},{2,3},{1,3}])==[(1,2,3),(2,3,1)] and sdrs([{1},{1}])==[]
assert 2**50-1>10**15
for n in range(2,6): assert (len(sdrs([set(e) for e in combinations(range(1,n+1),2)]))>0)==(comb(n,2)<=n)==(n<=3)
assert (1,3,2) in sdrs([{1,2},{1,3},{2,3}])
# Hall's theorem itself and the deficiency version, on random small families; M. Hall's count bound
random.seed(1)
for _ in range(400):
    m=random.randint(1,5); F=[set(random.sample(range(1,7),random.randint(0,4))) for _ in range(m)]
    assert (len(sdrs(F))>0)==hall(F)
    d=max(len(J)-len(set().union(*(F[i] for i in J))) for k in range(0,m+1) for J in combinations(range(m),k))
    best=max(k for k in range(m+1) if any(sdrs([F[i] for i in J]) for J in combinations(range(m),k)) or k==0)
    assert best==m-d
    t=min(len(A) for A in F)
    if hall(F) and t<=m: assert len(sdrs(F))>=factorial(t)
assert sdrs([{1,2}]*3)==[] and all(len({1,2})>=1 for _ in range(1)) and len({1,2}|{1,2})>=2
# cards: 13 piles of 4 from a shuffled deck always have a system of distinct ranks
for _ in range(30):
    deck=[r for r in range(13) for _ in range(4)]; random.shuffle(deck); piles=[set(deck[4*i:4*i+4]) for i in range(13)]
    mt={}
    def aug(i,seen):
        for r in piles[i]:
            if r not in seen:
                seen.add(r)
                if r not in mt or aug(mt[r],seen): mt[r]=i; return True
        return False
    assert all(aug(i,set()) for i in range(13))
# König: independent ones and covering lines, by brute force
def indep(A): m,n=len(A),len(A[0]); return max(k for k in range(min(m,n)+1) if k==0 or any(any(all(A[r][c] for r,c in zip(R,C)) for C in permutations(range(n),k)) for R in combinations(range(m),k)))
def cover(A): m,n=len(A),len(A[0]); return min(len(R)+len(C) for a in range(m+1) for R in combinations(range(m),a) for b in range(n+1) for C in combinations(range(n),b) if all(r in R or c in C for r in range(m) for c in range(n) if A[r][c]))
K1=[[1,1,0,0],[1,1,0,0],[1,1,1,1],[1,1,0,0]]; assert indep(K1)==cover(K1)==3 and all(K1[r][c] for r,c in ((0,0),(1,1),(2,2)))
K2=[[0,1,1,0,0],[1,0,0,1,0],[0,1,1,0,0],[0,1,1,0,0],[1,0,0,1,1]]; ANS['ex-konig-small']=indep(K2); assert ANS['ex-konig-small']==cover(K2)==4
assert all(K2[r-1][c-1] for r,c in ((1,2),(3,3),(2,1),(5,4)))
for _ in range(60):
    A=[[random.random()<.4 for _ in range(4)] for _ in range(4)]; assert indep(A)==cover(A)
# Birkhoff
B=[[1,1,0],[0,1,1],[1,0,1]]; perms=[p for p in permutations(range(3)) if all(B[i][p[i]] for i in range(3))]
assert sorted(perms)==[(0,1,2),(1,2,0)]
dec=[{p,q} for p,q in combinations(perms,2) if all(B[i][j]==(p[i]==j)+(q[i]==j) for i in range(3) for j in range(3))]; ANS['ex-birkhoff-count']=len(dec); assert len(dec)==1
# Latin squares and rectangles
def latin(n,rows=None,start=None):
    rows=rows or n; cnt=0
    def go(R):
        nonlocal cnt
        if len(R)==rows: cnt+=1; return
        for p in permutations(range(1,n+1)):
            if all(p[j]!=r[j] for r in R for j in range(n)): go(R+[p])
    go(start or []); return cnt
L={n:latin(n) for n in (2,3,4)}; assert L=={2:2,3:12,4:576}
def reduced(n):
    cnt=0; first=tuple(range(1,n+1))
    def go(R):
        nonlocal cnt
        if len(R)==n: cnt+=1; return
        for p in permutations(range(1,n+1)):
            if p[0]==len(R)+1 and all(p[j]!=r[j] for r in R for j in range(n)): go(R+[p])
    go([first]); return cnt
ANS['ex-latin-count']=reduced(4); assert ANS['ex-latin-count']==4 and reduced(5)==56 and 56*factorial(5)*factorial(4)==161280 and 4*24*6==576
bound=lambda n:prod(factorial(k) for k in range(1,n+1)); assert [bound(n) for n in (2,3,4,5)]==[2,12,288,34560]
D4=sum(all(p[i]!=i for i in range(4)) for p in permutations(range(4))); assert D4==9
ANS['ex-two-rows']=latin(4,2); assert ANS['ex-two-rows']==24*9==216
ex=[(1,2,3,4),(2,1,4,3)]; ANS['ex-complete-count']=latin(4,4,ex); assert ANS['ex-complete-count']==4
assert [{1,2,3,4}-{r[j] for r in ex} for j in range(4)]==[{3,4},{3,4},{1,2},{1,2}] and latin(4,4,ex+[(3,4,1,2)])==1
assert latin(4,4,ex+[(3,4,1,2),(4,3,2,1)])==1
# Evans: the n filled cells that block a completion (n=3,4)
for n in (3,4):
    fixed={(0,j):j+1 for j in range(n-1)}; fixed[(1,n-1)]=n
    ok=False
    for sq in permutations(permutations(range(1,n+1)),n):
        if all(len({sq[i][j] for i in range(n)})==n for j in range(n)) and all(sq[i][j]==v for (i,j),v in fixed.items()): ok=True;break
    assert not ok
# the cinema of section 3.5
def cinema(n):
    tot=[0]*(n+1)
    def go(i,free,out):
        if i>n: tot[out]+=1; return
        o=[x for x in range(i,n+1,i) if x in free]
        if not o: go(i+1,free,out+1)
        for x in o: go(i+1,free-{x},out)
    go(1,frozenset(range(1,n+1)),0); return tot
C=[cinema(n) for n in range(1,11)]
assert [sum(c) for c in C]==[1,2,3,6,8,21,26,56,102,246] and [c[1] if len(c)>1 else 0 for c in C]==[0,1,2,4,5,9,10,14,17,21]
assert all(c[0]==1 for c in C) and all(sum(all(p[i]%(i+1)==0 for i in range(n)) for p in permutations(range(1,n+1)))==1 for n in range(1,8))
ANS['ex-cinema-four']=C[3][1]
# the paper's psi (almost full seatings) and one seat empty: omega(n) = sum over n/2 < d <= n of (psi(d) - 1); the paper's -n + sum psi(i) fails from n = 4 on
def psi(n): return 1+sum(psi(d) for d in range(1,n) if n%d==0) if n>1 else 1
assert [sum(psi(d)-1 for d in range(n//2+1,n+1)) for n in range(1,11)]==[c[1] if len(c)>1 else 0 for c in C]
assert [-n+sum(psi(i) for i in range(1,n+1)) for n in (4,6)]==[5,11]; assert C[3]==[1,4,1,0,0]
# Langford
def langford(n):
    out=[]
    def go(seq,k):
        if k==0: out.append(tuple(seq)); return
        for i in range(2*n-k-1):
            if seq[i] is None and seq[i+k+1] is None:
                seq[i]=seq[i+k+1]=k; go(seq,k-1); seq[i]=seq[i+k+1]=None
    go([None]*(2*n),n); return out
assert (2,3,1,2,1,3) in langford(3) and langford(1)==[] and langford(2)==[]
ANS['ex-langford-four']=len(langford(4)); assert sorted(langford(4))==sorted([(4,1,3,1,2,4,3,2),(2,3,4,2,1,3,1,4)])
import re
rows=[tuple(map(int,r)) for r in re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s,flags=re.M)]
assert rows[:4]==[(2,2,2),(3,12,12),(4,288,576),(5,34560,161280)] and rows[4:]==[(n,sum(C[n-1]),C[n-1][1] if n>1 else 0) for n in range(1,11)],rows
compare(s,ANS); has(s,'$24\\times9=216$','$24\\times6\\times4=576$','$161280$','$34560$')
print('ok:',len(ANS),'numeric answers, clubs, Hall and König on random families, cards, Latin squares to 5, Evans, cinema to 10, Langford')
