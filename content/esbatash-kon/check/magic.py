# shared by ch1.py and figures/make1.py: admissible triples of the magician's trick, by a bitmask search
import sys
from itertools import combinations,product,permutations
sys.setrecursionlimit(10000)
def restricted(Z,h=2): return {sum(t) for t in combinations(sorted(Z),h)}
def admissible(C,h=2):
    S=[restricted(c,h) for c in C]; return all(not(S[i]&S[j]) for i,j in combinations(range(len(C)),2))
def search(N,r=3,h=None,leaf=None,levels=None):
    """counts, for every n<=N, the ordered r-tuples of classes partitioning [n], none equal to [n], whose h-fold restricted sumsets are pairwise disjoint (h=r-1 by default); leaf(classes,n) is called for every n in levels (default: n=N)"""
    levels=set(levels or [N])
    h=h or r-1; res=[0]*(N+1); C=[[] for _ in range(r)]; M=[0]*r; S=[0]*r
    def go(x):
        n=x-1
        if n>=1 and all(len(c)<n for c in C):
            res[n]+=1
            if leaf and n in levels: leaf(C,n)
        if x>N: return
        for c in range(r):
            if h==2: new=M[c]<<x
            else:
                new=0
                for t in combinations(C[c],h-1): new|=1<<(x+sum(t))
            if any(S[d]&new for d in range(r) if d!=c): continue
            om,os_=M[c],S[c]; M[c]|=1<<x; S[c]|=new; C[c].append(x)
            go(x+1)
            C[c].pop(); M[c],S[c]=om,os_
    go(1); return res
def T(n): return 33*n*n-117*n+9-3*(-1)**n
def kind(C):
    s=sorted(len(c) for c in C)
    if s[1]<=1: return 'A'
    if s[0]<=1: return 'B'
    if s[1]==2: return 'C2'
    if s[0]==2: return 'C1'
    return 'C0'
