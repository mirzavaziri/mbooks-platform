# recomputes every number of chapter 6 (classes of 0-1 matrices, Gale-Ryser, interchanges, line sums 2, rectangle-free matrices, the judge and the scale) by brute force and compares it with the text; also re-checks the cited claims of the weighings paper
from itertools import product,combinations,permutations
from math import comb,factorial,gcd,sqrt,pi,e,floor
from fractions import Fraction
from functools import lru_cache
from collections import defaultdict,deque
import re,io,contextlib,os
import numpy as np
from answers import chapter,compare,has
s=chapter('ch06.md'); ANS={}
def run_code(i):
    code=re.findall(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S)[i]; buf=io.StringIO()
    with contextlib.redirect_stdout(buf): exec(code,{})
    return buf.getvalue().strip()
def count(R,S):
    n=len(S)
    @lru_cache(None)
    def go(i,cols):
        if i==len(R): return int(not any(cols))
        return sum(go(i+1,tuple(c-(j in C) for j,c in enumerate(cols))) for C in combinations([j for j in range(n) if cols[j]],R[i])) if R[i]<=n else 0
    return go(0,tuple(S))
def mats(R,S):
    n=len(S); rows=[[r for r in product((0,1),repeat=n) if sum(r)==x] for x in R]
    return [M for M in product(*rows) if all(sum(M[i][j] for i in range(len(R)))==S[j] for j in range(n))]
conj=lambda R,L: [sum(1 for r in R if r>=k) for k in range(1,L+1)]
ps=lambda a:[sum(a[:i+1]) for i in range(len(a))]
dom=lambda b,a: all(x<=y for x,y in zip(ps(b),ps(a)))
# 6.1 the guard table
R0=(3,3,2,1,1); assert conj(R0,4)==[5,3,2,0]; has(s,'$R^*=(5,3,2)$','$R^*=(5,3,2,0)$')
t=re.findall(r'^\| \$(\d),(\d),(\d),(\d)\$ \| \$(\d+),(\d+),(\d+),(\d+)\$ \| \$(\d+)\$ \|$',s,re.M); assert len(t)==8
for row in t:
    S=tuple(map(int,row[:4])); assert list(map(int,row[4:8]))==ps(list(S)) and int(row[8])==count(R0,S)
    assert (int(row[8])>0)==dom(list(S),conj(R0,4))
assert mats(R0,(5,3,2,0))==[((1,1,1,0),(1,1,1,0),(1,1,0,0),(1,0,0,0),(1,0,0,0))]
assert dom([3,3,2,2],[4,3,2,1]) and dom([4,3,2,1],[5,3,2,0]) and not dom([4,4,1,1],[5,2,2,1]) and not dom([5,2,2,1],[4,4,1,1])
def parts(n,m=None):
    m=n if m is None else m
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
pad=lambda p,L:list(p)+[0]*(L-len(p))
for n in range(1,9):
    for p in parts(n): assert len(mats(p,conj(p,max(p))))==1           # ex-conjugate-unique
P6=list(parts(6)); assert len(P6)==11
inc=[(a,b) for a,b in combinations(P6,2) if not dom(pad(a,6),pad(b,6)) and not dom(pad(b,6),pad(a,6))]
assert sorted(inc)==sorted([((4,1,1),(3,3)),((3,1,1,1),(2,2,2))]); ANS['ex-dominance-pairs']=len(inc)
# 6.2 Gale-Ryser by exhaustion, the greedy filling, conjugation reverses dominance
def greedy(R,S):
    cap=list(R); M=[[0]*len(S) for _ in R]
    for j,c in enumerate(S):
        idx=sorted(range(len(R)),key=lambda i:(-cap[i],i))[:c]
        if any(cap[i]==0 for i in idx) or len(idx)<c: return None
        for i in idx: M[i][j]=1; cap[i]-=1
    return M if not any(cap) else None
for m in range(1,5):
    for n in range(1,5):
        for R in product(range(n+1),repeat=m):
            for S in product(range(m+1),repeat=n):
                if sum(R)!=sum(S) or list(S)!=sorted(S,reverse=True): continue
                ok=dom(list(S),conj(R,n)); assert ok==(count(R,S)>0)==(greedy(R,S) is not None)
for n in range(1,9):
    for a in parts(n):
        for b in parts(n): assert dom(pad(b,n),pad(a,n))==dom(pad(conj(a,n),n),pad(conj(b,n),n))
assert conj((4,3,3,1),4)==[4,3,3,1] and ps([4,4,2,1])==[4,8,10,11] and ps([4,3,3,1])==[4,7,10,11] and count((4,3,3,1),(4,4,2,1))==0; ANS['ex-gale-fail']=2
assert greedy(R0,(3,3,2,2))==[[1,1,1,0],[1,1,1,0],[1,1,0,0],[0,0,0,1],[0,0,0,1]]
ANS['ex-greedy-fill']=count((2,)*5,(2,)*5)
def tour_ok(sc):
    n=len(sc); P=list(combinations(range(n),2))
    for w in product((0,1),repeat=len(P)):
        c=[0]*n
        for (a,b),x in zip(P,w): c[a if x else b]+=1
        if sorted(c)==sorted(sc): return True
    return False
assert not tour_ok((0,1,1,4,4)) and tour_ok((0,1,2,3,4)) and tour_ok((1,1,2,3,3)) and sum((0,1,1,4,4))==10
# 6.3 interchanges: the interchange graph is connected; distances; the 4x4 class with sums 2
def nbrs(M):
    m,n=len(M),len(M[0])
    for i,j in combinations(range(m),2):
        for k,l in combinations(range(n),2):
            if M[i][k]==M[j][l]!=M[i][l]==M[j][k]:
                N=[list(r) for r in M]
                for a,b in ((i,k),(j,l),(i,l),(j,k)): N[a][b]^=1
                yield tuple(map(tuple,N))
def bfs(M):
    D={M:0}; Q=deque([M])
    while Q:
        x=Q.popleft()
        for y in nbrs(x):
            if y not in D: D[y]=D[x]+1; Q.append(y)
    return D
for R,S in [((2,2,1,1),(2,2,1,1)),((3,2,2,1),(2,2,2,2)),((2,2,2,2),(2,2,2,2)),(R0,(3,3,2,2)),(R0,(4,3,2,1)),((1,)*5,(1,)*5)]:
    A=mats(R,S); assert len(bfs(A[0]))==len(A)
perm=lambda p:tuple(tuple(int(p[i]==j) for j in range(len(p))) for i in range(len(p)))
D3=bfs(perm((0,1,2))); assert D3[perm((1,2,0))]==2 and sum(a!=b for x,y in zip(perm((0,1,2)),perm((1,2,0))) for a,b in zip(x,y))==6
D4=bfs(perm((0,1,2,3))); assert D4[perm((1,2,3,0))]==3 and sum(a!=b for x,y in zip(perm((0,1,2,3)),perm((1,2,3,0))) for a,b in zip(x,y))==8
D5=bfs(perm(tuple(range(5)))); ANS['ex-swap-cycle']=D5[perm((1,2,3,4,0))]
A44=mats((2,)*4,(2,)*4); deg=[len(list(nbrs(M))) for M in A44]; assert len(A44)==90 and sorted(set(deg))==[12,16] and sum(deg)==1152; ANS['ex-swap-graph']=sum(deg)//2
# 6.4 line sums 2
t4=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \|$',s[s.index('## ۶.۴'):s.index('## ۶.۵')],re.M); assert len(t4)==6
for n,a in t4: assert int(a)==count((2,)*int(n),(2,)*int(n))
def hamcycles(m):    # cycles through all m rows and m columns of K_{m,m}
    c=0
    for cols in permutations(range(m)):
        for rows in permutations(range(1,m)):
            seq=[0]+list(rows); E={frozenset((('r',seq[i]),('c',cols[i]))) for i in range(m)}|{frozenset((('c',cols[i]),('r',seq[(i+1)%m]))) for i in range(m)}
            if len(E)==2*m: c+=1
    return c//2
for m in range(2,5): assert hamcycles(m)==factorial(m)*factorial(m-1)//2
def term(n,p): 
    d=1
    for m in set(p): d*=(2*m)**p.count(m)*factorial(p.count(m))
    return Fraction(factorial(n)**2,d)
def aform(n): return factorial(n)**2*sum(Fraction((-1)**k,2**k*factorial(k))*Fraction(comb(2*n-2*k,n-k),4**(n-k)) for k in range(n+1))
for n in range(2,10): assert sum(term(n,p) for p in parts(n) if min(p)>=2)==aform(n)
for n in range(2,8): assert aform(n)==count((2,)*n,(2,)*n)
assert term(4,(4,))==72 and term(4,(2,2))==18 and term(5,(5,))==1440 and term(5,(3,2))==600; ANS['ex-two-regular-five']=int(aform(5))
assert run_code(0).split('\n')==['[1, 6, 90, 2040, 67950, 3110940]']*2
assert count((3,)*5,(3,)*5)==2040 and count((3,)*4,(3,)*4)==24; ANS['ex-three-four']=24
assert count((4,)*3,(2,)*6)==factorial(6)//8; ANS['ex-two-regular-rect']=count((4,)*3,(2,)*6)
assert [round(float(aform(n)/factorial(n)**2*sqrt(e*pi*n)),2) for n in (10,50)]==[0.96,0.99]
# 6.5 rectangle-free matrices
def z(n):
    subs=sorted(range(1<<n),key=lambda x:-bin(x).count('1')); best=[0]
    def go(i,start,chosen,tot):
        if i==n: best[0]=max(best[0],tot); return
        for idx in range(start,len(subs)):
            S=subs[idx]; c=bin(S).count('1')
            if tot+c*(n-i)<=best[0]: break
            if all(bin(S&T).count('1')<=1 for T in chosen): go(i+1,idx+(c>=2),chosen+[S],tot+c)
    go(0,0,[],0); return best[0]
kst=lambda n: floor(n/2*(1+sqrt(4*n-3))+1e-9)
tz=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',s[s.index('## ۶.۵'):s.index('## ۶.۶')],re.M); assert len(tz)==7
for n,a,b in tz: assert int(a)==z(int(n)) and int(b)==kst(int(n))
def rectfree(rows): return all(len(a&b)<=1 for a,b in combinations(rows,2))
fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]; assert rectfree(fano) and sum(map(len,fano))==21 and all(sum(1 for L in fano if {a,b}<=L)==1 for a,b in combinations(range(7),2))
s13=[{(i+x)%13 for x in (0,1,3,9)} for i in range(13)]; assert rectfree(s13) and kst(13)==52; ANS['ex-singer-thirteen']=sum(map(len,s13))
assert sorted({(a-b)%13 for a in (0,1,3,9) for b in (0,1,3,9) if a!=b})==list(range(1,13))
assert rectfree([{0,1},{0,2},{1,2}]); ANS['ex-rect-three']=z(3); ANS['ex-kst-eight']=kst(8)
assert 7*3+6==27<=28 and z(8)==24
# 6.6 the judge: consistent hypotheses counted over coin types
def consistent(T,g,f):
    k=len(T[0]); n=sum(f); sg=lambda x:(x>0)-(x<0)
    target=tuple(sg(sum(f[t]*T[t][j] for t in range(len(T)))) for j in range(k)); dp={(0,(0,)*k):1}
    for t,v in enumerate(T):
        c=g[t]+f[t]
        if not c: continue
        nd=defaultdict(int)
        for (m,sv),w in dp.items():
            for a in range(min(c,n-m)+1): nd[(m+a,tuple(sv[j]+a*v[j] for j in range(k)))]+=w*comb(c,a)
        dp=nd
    return sum(w for (m,sv),w in dp.items() if m==n and tuple(map(sg,sv))==target)
def comps(n,parts):
    if parts==1: yield (n,); return
    for a in range(n,-1,-1):
        for r in comps(n-a,parts-1): yield (a,)+r
def provable(r,s_,k):
    T=list(product((-1,0,1),repeat=k)); m=len(T); vs=lambda c:tuple(sum(c[t]*T[t][j] for t in range(m)) for j in range(k))
    byF=defaultdict(list)
    for f in comps(s_,m): byF[vs(f)].append(f)
    for g in comps(r,m):
        for f in byF.get(tuple(-x for x in vs(g)),()):
            if any(g[t] and f[t] for t in range(m)) or not any(vs(f)): continue
            if consistent(T,g,f)==1: return True
    return False
assert [provable(n,n,1) for n in range(1,5)]==[True,True,False,False]
assert [provable(n,n,2) for n in range(1,7)]==[True]*4+[False]*2
assert provable(4,4,2) and not provable(4,5,2) and provable(1,5,1)
def halving(n,k):    # Proposition halving as types, coins 0..n-1 genuine and n..2n-1 counterfeit
    P=[[0]*k for _ in range(2*n)]; m=0
    for j in range(k):
        rem=n-m
        if rem<=0: break
        p,mp=(rem,0 if rem==1 else rem-2) if rem<=m+2 else (m+1,m)
        for t in range(mp): P[t][j]=1; P[n+t][j]=-1
        for t in range(p): P[n+m+t][j]=1; P[m+t][j]=-1
        m+=p
    return P if m==n else None
def check_design(P,n):
    T=sorted(set(map(tuple,P))); g=[sum(1 for c in range(n) if tuple(P[c])==t) for t in T]; f=[sum(1 for c in range(n,2*n) if tuple(P[c])==t) for t in T]
    assert all(sum(P[c][j] for c in range(2*n))==0 for j in range(len(P[0])))
    return consistent(T,g,f)
for k in range(1,4):
    for n in range(1,2**k+1): assert check_design(halving(n,k),n)==1
    assert halving(2**k+1,k) is None
H7=halving(7,3); assert [[c for c in range(14) if H7[c][2]==1],[c for c in range(14) if H7[c][2]==-1]]==[[0,1,10,11,12,13],[3,4,5,6,7,8]]
ANS['ex-seven-coins']=3
TB=[(1,-1,0),(0,1,-1),(-1,-1,1),(1,1,-1),(0,-1,1),(-1,1,0)]; gT=[3,5,4,0,0,0]; fT=[0,0,0,4,5,3]
assert [sum((gT[t]+fT[t])*TB[t][j] for t in range(6)) for j in range(3)]==[0,0,0] and [sum(fT[t]*TB[t][j] for t in range(6)) for j in range(3)]==[1,2,1]
assert [sum(gT[t]+fT[t] for t in range(6) if TB[t][j]==1) for j in range(3)]==[7,12,9]; has(s,'$7$ و $12$ و $9$')
ANS['ex-twelve-pairs']=consistent(TB,gT,fT)
U=[(1,-1,-1,1),(0,1,-1,0),(0,-1,1,-1),(-1,0,1,1)]; mu=[4,13,10,5]
assert sum(mu)==32 and consistent(U+[tuple(-x for x in u) for u in U],mu+[0]*4,[0]*4+mu)==1
for n,T3,c in [(9,[(-1,-1,1),(-1,1,0),(1,0,-1)],[3,2,4]),(10,[(-1,0,1),(-1,1,0),(1,-1,-1)],[3,3,4]),(12,[(-1,-1,1),(-1,1,0),(1,0,-1)],[4,3,5])]:
    assert sum(c)==n and consistent(T3+[tuple(-x for x in u) for u in T3],c+[0]*3,[0]*3+c)==1    # three weighings for 9, 10 and 12 pairs
def admissible(k):
    best=0; found=[]
    for E in product((-1,0,1),repeat=k*k):
        M=np.array(E).reshape(k,k); d=round(np.linalg.det(M))
        if abs(d)!=1: continue
        P=-np.rint(np.linalg.inv(M)).astype(int)
        if (P>=0).all(): found.append((M,P))
    return found
for k,v in ((1,1),(2,3),(3,9)):
    A=admissible(k); assert max(P.sum() for M,P in A)==v
    if k==3:
        assert len(A)==240
        for M,P in A:    # the theorem itself, design by design
            c=[int(x) for x in P.sum(1)]; T=[tuple(int(x) for x in M[:,i]) for i in range(k)]
            T2=T+[tuple(-x for x in t) for t in T]; assert consistent(T2,c+[0]*k,[0]*k+c)==1
def S4():          # the exhaustive search for k=4, vectorised
    vals=np.array([-1,0,1]); best=0
    for start in range(0,3**16,3**8):
        x=np.arange(start,start+3**8); M=np.empty((len(x),4,4),dtype=np.int64)
        for p in range(16): M[:,p//4,p%4]=vals[x%3]; x=x//3
        d=np.rint(np.linalg.det(M.astype(float))); M=M[np.abs(d)==1]
        if not len(M): continue
        P=-np.rint(np.linalg.inv(M.astype(float))); P=P[(P>=0).all(axis=(1,2))]
        if len(P): best=max(best,int(P.sum(axis=(1,2)).max()))
    return best
assert S4()==27
tw=re.findall(r'^\| \$(\d)\$ \| (?:دست‌کم )?\$(\d+)\$ \| \$(\d+)\$ \|$',s[s.index('## ۶.۶'):],re.M); assert [tuple(map(int,x)) for x in tw]==[(1,1,2),(2,3,4),(3,9,8),(4,27,16),(5,87,32)]
M5=np.array([[-1,-1,1,1,0],[-1,1,0,0,1],[1,-1,-1,0,1],[0,1,1,-1,-1],[-1,1,-1,1,-1]])
assert abs(round(np.linalg.det(M5)))==1 and (np.rint(-np.linalg.inv(M5))==[[4,2,8,7,3],[3,1,6,5,2],[2,1,5,4,2],[4,2,9,8,3],[1,0,2,2,1]]).all() and np.rint(-np.linalg.inv(M5)).sum()==87
has(s,'-1&-1&1&1&0\\\\-1&1&0&0&1\\\\1&-1&-1&0&1\\\\0&1&1&-1&-1\\\\-1&1&-1&1&-1')
def border(M,P,a,b):
    a=np.array(a); b=np.array(b); p=P@a; q=b@P; v=int(b@P@a)
    if (p<0).any() or (q<0).any() or v not in (0,-1,-2): return None
    M2=np.block([[M,a[:,None]],[b[None,:],np.array([[-1-v]])]]); P2=np.block([[P+np.outer(p,q),p[:,None]],[q[None,:],np.array([[1]])]])
    assert abs(round(np.linalg.det(M2)))==1 and round(np.linalg.det(M2))==-round(np.linalg.det(M)) and (np.rint(-np.linalg.inv(M2))==P2).all() and P2.sum()==P.sum()+(p.sum()+1)*(q.sum()+1)
    return M2,P2
M2=np.array([[-1,1],[0,-1]]); P2=np.array([[1,1],[0,1]]); assert (np.rint(-np.linalg.inv(M2))==P2).all()
M3,P3=border(M2,P2,(0,1),(1,-1)); assert M3.tolist()==[[-1,1,0],[0,-1,1],[1,-1,-1]] and P3.tolist()==[[2,1,1],[1,1,1],[1,0,1]]; ANS['ex-sign-three']=int(P3.sum())
for M,P in admissible(2):
    for a in product((-1,0,1),repeat=2):
        for b in product((-1,0,1),repeat=2): border(M,P,a,b)
def beam(K,B=300):    # the beam search over bordering, as in the paper; candidates scored by the lemma, the kept ones rebuilt and re-checked by border()
    cur=[(np.array([[-1]]),np.array([[1]]))]; out=[1]
    for k in range(1,K):
        V=np.array(list(product((-1,0,1),repeat=k))); cand={}
        for M,P in cur:
            p=V@P.T; q=V@P; iA=np.where((p>=0).all(1))[0]; iB=np.where((q>=0).all(1))[0]
            BPA=V[iB]@P@V[iA].T; x=p[iA].sum(1); y=q[iB].sum(1)
            for ib,ia in zip(*np.where((BPA<=0)&(BPA>=-2))):
                cand.setdefault(P.sum()+(x[ia]+1)*(y[ib]+1),[]).append((M,P,V[iA[ia]],V[iB[ib]]))
        cur=[]; seen=set()
        for val in sorted(cand,reverse=True):
            for M,P,a,b in cand[val]:
                if len(cur)>=B: break
                M2,P2=border(M,P,a,b)
                if M2.tobytes() not in seen: seen.add(M2.tobytes()); cur.append((M2,P2))
        out.append(int(cur[0][1].sum()))
    return out
assert beam(6)==[1,3,9,27,87,347]; has(s,'$21470$','$347$')
lab=open(os.path.dirname(os.path.abspath(__file__))+'/../labs/lab-judge.body.html').read()
assert 'var G=[[3,[1,2,0]],[5,[0,1,2]],[4,[2,2,1]]],Fk=[[4,[1,1,2]],[5,[0,2,1]],[3,[2,1,0]]]' in lab
compare(s,ANS)
print('chapter 6: all numbers agree')
