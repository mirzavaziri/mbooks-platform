# shared by ch2.py and the figure of chapter 2: the game of one lie and a list of k guesses, searched directly
from functools import lru_cache
import math
def cap(k,R,amax):
    """A[r][a0]: the largest a1 for which (a0,a1) is won with r questions, -1 if none; found by trying every split of the
    untouched set, the once-contradicted ones being shared as well as possible (fewer candidates never hurt)"""
    A=[[k-a0 if a0<=k else -1 for a0 in range(amax+1)]]
    for r in range(1,R+1):
        B=A[-1]; row=[]
        for a0 in range(amax+1):
            best=k-a0 if a0<=k else -1
            for x0 in range(a0+1):
                y0=a0-x0; u,v=B[x0]-y0,B[y0]-x0
                if u>=0 and v>=0: best=max(best,u+v)
            row.append(best)
        A.append(row)
    return A
def win_sizes(k,R=16,amax=1100):
    A=cap(k,R,amax)
    return lambda a0,a1,r: a1<=A[r][a0]
def q_game(N,k,won=None):
    won=won or win_sizes(k); q=0
    while not won(N,0,q): q+=1
    return q
def q_formula(N,k):
    q=0
    while not (N*(q+1)<=k*2**q and (N%2==0 or N*(q+1)+(q-1)<=k*2**q)): q+=1
    return q
def q_volume(N,k):
    q=0
    while N*(q+1)>k*2**q: q+=1
    return q
def P(a0,a1,r,k):
    s=k*2**r-a0*(r+1); return a1<=s and (a0%2==0 or s>=r-1)
def M(k,q,won=None):
    won=won or win_sizes(k); m=0
    while won(m+1,0,q): m+=1
    return m
# the game on sets, for small N: A0, A1 are bitmasks; the overpayment of the best play with r questions
def overpay_sets(N,k):
    full=(1<<N)-1
    def cover(S):   # least L such that k numbers cover the candidates with overpayment <= L (each written s covers [s-L,s])
        xs=[i for i in range(N) if S>>i&1]
        if not xs: return 0
        for L in range(N):
            c=0; i=0
            while i<len(xs):
                c+=1; e=xs[i]+L
                while i<len(xs) and xs[i]<=e: i+=1
            if c<=k: return L
    @lru_cache(None)
    def val(A0,A1,r):
        if r==0: return cover(A0|A1)
        best=cover(A0|A1); alive=A0|A1
        Q=alive
        sub=Q
        while True:   # only the living part of a question matters
            y=(A0&sub, (A1&sub)|(A0&~sub)); n=(A0&~sub, (A1&~sub)|(A0&sub))
            v=max(val(y[0],y[1]&full&~0,r-1),val(n[0],n[1],r-1)); best=min(best,v)
            if sub==0: break
            sub=(sub-1)&Q
        return best
    return val
def exact_sets(N,k,intervals=False):
    """least q to bring [N] into a list of k with arbitrary (or interval) questions, searched on sets"""
    @lru_cache(None)
    def won(A0,A1,r):
        if bin(A0|A1).count('1')<=k: return True
        if r==0: return False
        alive=A0|A1
        if intervals: Qs=[sum(1<<i for i in range(a,b+1)) for a in range(N) for b in range(a,N)]
        else:
            Qs=[]; sub=alive
            while True:
                Qs.append(sub)
                if sub==0: break
                sub=(sub-1)&alive
        for Q in Qs:
            if won(A0&Q,(A1&Q)|(A0&~Q),r-1) and won(A0&~Q,(A1&~Q)|(A0&Q),r-1): return True
        return False
    q=0
    while not won((1<<N)-1,0,q): q+=1
    return q
def thr_cap(k,Q,fmax):
    """R[q][l][f]: the largest r for which the threshold position (l,f,r) is won with q questions (-1 if none), found by
    trying every threshold: inside the untouched block, among the left or among the right once-contradicted candidates"""
    NEG=-1
    R=[[[ (k-l-f if l+f<=k else NEG) for f in range(fmax+1)] for l in range(fmax+1)]]
    for q in range(1,Q+1):
        B=k*2**(q-1); P=R[-1]; row=[]
        for l in range(fmax+1):
            rr=[]
            for f in range(fmax+1):
                best=k-l-f if l+f<=k else NEG
                if f==0: rr.append(best); continue
                for f1 in range(1,f):
                    f2=f-f1
                    if f2<=P[l][f1] and P[f1][f2]>best: best=P[f1][f2]
                for l1 in range(1,l+1):
                    if l1+f<=B and P[l-l1][f]>best: best=P[l-l1][f]
                if B-f>=1 and P[l][f]>=0: best=max(best,P[l][f]+B-f)
                rr.append(best)
            row.append(rr)
        R.append(row)
    return R
def Mthr(k,q,R):
    m=0
    while m+1<len(R[q][0]) and R[q][0][m+1]>=0: m+=1
    return m
def delta_rec(k,fmax,lmax):
    """the debts of Definition (the paper's recursion), for comparison"""
    from functools import lru_cache
    @lru_cache(None)
    def D(f,l):
        if f+l<=k: return l
        q=1
        while True:
            B=k*2**(q-1); cand=[]
            for f1 in range(1,f):
                f2=f-f1
                if f1*q+f2+D(f1,l)<=B: cand.append(B-f2*q-D(f2,f1))
            if l>=1 and B>f: cand.append(B-f*q-D(f,l-min(l,B-f)))
            Rq=max(cand) if cand else None
            if Rq is not None and Rq>=0: return k*2**q-f*(q+1)-Rq
            q+=1
    return D
