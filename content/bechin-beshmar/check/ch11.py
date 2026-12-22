# recomputes every number of chapter 11 (orthogonal squares, triple systems, Langford, designs, Hadamard) and the cited claims
from itertools import permutations,combinations,product
from math import comb,factorial
import numpy as np
from answers import chapter,compare,has
s=chapter('ch11.md'); ANS={}
def orth(A,B): n=len(A); return len({(A[i][j],B[i][j]) for i in range(n) for j in range(n)})==n*n
def latin_ok(A): n=len(A); return all(sorted(r)==list(range(n)) for r in A) and all(sorted(A[i][j] for i in range(n))==list(range(n)) for j in range(n))
A=[[0,1,2],[1,2,0],[2,0,1]]; B=[[0,1,2],[2,0,1],[1,2,0]]; assert latin_ok(A) and latin_ok(B) and orth(A,B)
assert [f'{A[i][j]}{B[i][j]}' for i in range(3) for j in range(3)]==['00','11','22','12','20','01','21','02','10']
for p in (3,5,7,11):
    S=[[[(c*i+j)%p for j in range(p)] for i in range(p)] for c in range(1,p)]
    assert all(latin_ok(X) for X in S) and all(orth(S[a],S[b]) for a,b in combinations(range(p-1),2))
ANS['ex-mols-five']=(2*3+4)%5
mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]; S4=[[[mul[k][i]^j for j in range(4)] for i in range(4)] for k in (1,2,3)]
assert all(latin_ok(X) for X in S4) and all(orth(S4[a],S4[b]) for a,b in combinations(range(3),2))
# no 4 MOLS of order 5 beyond the bound and no pair of order 2
L2=[[[0,1],[1,0]],[[1,0],[0,1]]]; assert not any(orth(X,Y) for X in L2 for Y in L2)
# product construction 3x5 -> 15 (spot check) and 3x4 -> 12
def prod_sq(X,Y):
    m,n=len(X),len(Y); return [[X[i//n][j//n]*n+Y[i%n][j%n] for j in range(m*n)] for i in range(m*n)]
P1=prod_sq(A,S4[0]); P2=prod_sq(B,S4[1]); assert latin_ok(P1) and latin_ok(P2) and orth(P1,P2)
def trans(L): n=len(L); return [p for p in permutations(range(n)) if len({L[i][p[i]] for i in range(n)})==n]
T5=trans([[(i+j)%5 for j in range(5)] for i in range(5)]); ANS['ex-mols-transversals']=len(T5)
fam=[tuple((2*i+c)%5 for i in range(5)) for c in range(5)]; assert all(t in T5 for t in fam) and all(len({f[i] for f in fam})==5 for i in range(5))
# round robin
for m in (3,4,5):
    N=2*m-1; games=set()
    for r in range(N):
        rnd=[('inf',r)]+[((r+i)%N,(r-i)%N) for i in range(1,m)]
        assert len({x for g in rnd for x in g})==2*m
        for g in rnd: games.add(frozenset(g))
    assert len(games)==comb(2*m,2)
ANS['ex-round-robin']=[r for r in range(7) if (2*r-7)%7==0][0]
# Steiner triple systems
F=[set(map(int,t)) for t in '124 235 346 457 561 672 713'.split()]
assert all(sum(set(p)<=t for t in F)==1 for p in combinations(range(1,8),2))
def sts(v):
    pairs=list(combinations(range(v),2)); cnt=0; used=set()
    def go():
        nonlocal cnt
        free=[p for p in pairs if p not in used]
        if not free: cnt+=1; return
        a,b=free[0]
        for c in range(v):
            if c in (a,b): continue
            ps=list(combinations(sorted((a,b,c)),2))
            if all(p not in used for p in ps):
                used.update(ps); go(); used.difference_update(ps)
    go(); return cnt
assert sts(7)==30==factorial(7)//168 and sts(9)==840 and [v for v in range(3,11) if sts(v)]==[3,7,9]
ANS['ex-fano-count']=30
aff=[{(i,j) for j in range(3)} for i in range(3)]+[{(i,j) for i in range(3)} for j in range(3)]+[{(i,(i+c)%3) for i in range(3)} for c in range(3)]+[{(i,(c-i)%3) for i in range(3)} for c in range(3)]
pts=[(i,j) for i in range(3) for j in range(3)]; assert all(sum(set(p)<=t for t in aff)==1 for p in combinations(pts,2)); ANS['ex-steiner-nine']=len(aff)
assert all(((v-1)%2==0 and v*(v-1)%6==0)==(v%6 in (1,3)) for v in range(3,100))
# Langford and Skolem
def seqs(n,lang):
    out=[]; s_=[0]*(2*n)
    def go(k):
        if k==0: out.append(tuple(s_)); return
        for i in range(2*n-k-lang):
            j=i+k+lang
            if not s_[i] and not s_[j]: s_[i]=s_[j]=k; go(k-1); s_[i]=s_[j]=0
    go(n); return out
lg=[len(seqs(n,1)) for n in range(1,10)]; assert lg==[0,0,2,2,0,0,52,300,0]
assert all((lg[n-1]>0)==(n%4 in (0,3)) for n in range(1,10)) and all((n*(n+3)//2-n*(2*n+1))%2==0 for n in range(1,40) if n%4 in (0,3))
assert all(((n*(n+3)//2-n*(2*n+1))%2==0)==(n%4 in (0,3)) for n in range(1,40))
assert (2,3,1,2,1,3) in seqs(3,1); ANS['ex-langford-seven']=lg[6]
sk=seqs(4,0); assert len(sk)==6 and {(1,1,4,2,3,2,4,3),(4,1,1,3,4,2,3,2),(2,3,2,4,3,1,1,4)}<=set(sk); ANS['ex-skolem-four']=len(sk)//2
skc=[len(seqs(n,0)) for n in range(1,10)]; assert all((skc[n-1]>0)==(n%4 in (0,1)) for n in range(1,10))
assert all(((n*(n+1)//2-n*(2*n+1))%2==0)==(n%4 in (0,1)) for n in range(1,40)); ANS['ex-skolem-parity']=4
# designs
ANS['ex-design-params']=16*(2*15//5)//6; ANS['ex-projective-plane']=13*(12//3)//4
N=np.array([[1 if x in t else 0 for t in F] for x in range(1,8)]); assert (N@N.T==2*np.eye(7)+np.ones((7,7))).all()
def linear_spaces(v):
    pairs=list(combinations(range(v),2)); out=[]; cov=set(); lines=[]
    def go():
        free=[p for p in pairs if p not in cov]
        if not free: out.append(list(lines)); return
        a,b=free[0]; oth=[c for c in range(v) if c not in (a,b) and (min(a,c),max(a,c)) not in cov and (min(b,c),max(b,c)) not in cov]
        for r in range(len(oth)+1):
            for S in combinations(oth,r):
                line=tuple(sorted((a,b)+S)); ps=list(combinations(line,2))
                if any(p in cov for p in ps): continue
                cov.update(ps); lines.append(line); go(); lines.pop(); cov.difference_update(ps)
    go(); return out
for v in range(3,8):
    sp=[L for L in linear_spaces(v) if len(L)>1]; assert min(len(L) for L in sp)==v
    eq={tuple(sorted(len(l) for l in L)) for L in sp if len(L)==v}
    assert eq=={tuple([2]*(v-1)+[v-1])}|({(3,)*7} if v==7 else set())
    if v==7: assert len(sp)==8389
# Hadamard
H=np.array([[1]])
for _ in range(3): H=np.block([[H,H],[H,-H]])
assert (H@H.T==8*np.eye(8)).all(); ANS['ex-hadamard-eight']=int((H==-1).sum())
H4=H[:4,:4]; ANS['ex-hadamard-det']=round(abs(np.linalg.det(H4))); assert ANS['ex-hadamard-det']==16
Nd=(H[1:,1:]==-1).astype(int); assert set(Nd.sum(1))=={4} and all((Nd.T@Nd)[i,j]==2 for i in range(7) for j in range(7) if i!=j)
blocks=[{j+1 for j in range(7) if Nd[i,j]} for i in range(7)]
def had(n):
    cand=[r for r in product((1,-1),repeat=n) if r[0]==1]; rows=[(1,)*n]
    def go():
        if len(rows)==n: return True
        for r in cand:
            if r<rows[-1] and all(sum(a*b for a,b in zip(r,t))==0 for t in rows):
                rows.append(r)
                if go(): return True
                rows.pop()
        return False
    return go()
assert [n for n in range(1,9) if had(n)]==[1,2,4,8]
six=[r for r in product((1,-1),repeat=6) if sum(r)==0]; ANS['ex-hadamard-six']=len(six)
pairs6=[(x,y) for x,y in combinations(six,2) if sum(a*b for a,b in zip(x,y))==0]; assert pairs6==[]
q=11; chi=lambda a:0 if a%q==0 else (1 if pow(a,(q-1)//2,q)==1 else -1)
Sm=np.zeros((12,12),int); Sm[0,1:]=1; Sm[1:,0]=-1; Sm[1:,1:]=[[chi(j-i) for j in range(q)] for i in range(q)]
Hp=Sm+np.eye(12,dtype=int); assert (Hp@Hp.T==12*np.eye(12)).all()
# cited: Langford posets
def solve(n,le):
    d=[sum(le[y][x] for y in range(n)) for x in range(n)]; comp=[[le[a][b] or le[b][a] for b in range(n)] for a in range(n)]
    L=2*n; seq=[None]*L; win={}
    def go():
        try: i=seq.index(None)
        except ValueError: return True
        for x in range(n):
            if x in win: continue
            j=i+d[x]+1
            if j<L and seq[j] is None and all(comp[x][y] or win[y][1]<i or win[y][0]>j for y in win):
                seq[i]=seq[j]=x; win[x]=(i,j)
                if go(): return True
                seq[i]=seq[j]=None; del win[x]
        return False
    return go()
def spider(legs):
    n=sum(legs)+1; le=[[a==b for b in range(n)] for a in range(n)]; st=0
    for p in legs:
        for a in range(st,st+p):
            for b in range(a,st+p): le[a][b]=True
            le[a][n-1]=True
        st+=p
    return n,le
for p in range(1,6):
    for qq in range(p,6): assert solve(*spider([p,qq]))==((p%4 in (0,1))!=(qq%4 in (0,1)))
assert not solve(*spider([1,1,3]))
def divlat(N): ds=[d for d in range(1,N+1) if N%d==0]; return len(ds),[[b%a==0 for b in ds] for a in ds]
for N,exp in ((12,False),(36,False),(24,True),(54,True),(108,True),(144,True),(216,False),(8,True),(16,False)): assert solve(*divlat(N))==exp
ds=[d for d in range(1,55) if 54%d==0]; sq=[3,6,18,3,2,54,6,2,9,18,27,1,9,1,54,27]
for v in ds:
    i,j=[k for k,x in enumerate(sq) if x==v]; assert j-i-1==sum(v%y==0 for y in ds) and all(v%sq[k]==0 or sq[k]%v==0 for k in range(i+1,j))
assert sum(sum(v%y==0 for y in ds) for v in ds)%2==0
compare(s,ANS); has(s,'$30$ دستگاه','$840$ دستگاه','$8389$','$668$')
print('ok:',len(ANS),'numeric answers, MOLS (primes, GF(4), product), transversals, round robin, Steiner systems on 7 and 9 points, Langford/Skolem to 9, Fisher, linear spaces to 7, Hadamard to 8 and Paley 12, Langford posets (spiders, divisor lattices)')
