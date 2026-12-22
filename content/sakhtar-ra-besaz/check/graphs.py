# small graph tools shared by the check programs; a graph is a list of neighbour bitmasks on vertices 0..n-1
from itertools import combinations
def from_edges(n,E):
    A=[0]*n
    for a,b in E: A[a]|=1<<b; A[b]|=1<<a
    return A
def edges(A): return [(a,b) for a in range(len(A)) for b in range(a+1,len(A)) if A[a]>>b&1]
def deg(A): return [bin(x).count('1') for x in A]
def triangles(A): return sum(bin(A[a]&A[b]).count('1') for a,b in edges(A))//3
def dist(A,s):
    n=len(A); d=[-1]*n; d[s]=0; fr=1<<s; seen=fr; k=0
    while fr:
        k+=1; nx=0
        for v in range(n):
            if fr>>v&1: nx|=A[v]
        nx&=~seen; seen|=nx
        for v in range(n):
            if nx>>v&1: d[v]=k
        fr=nx
    return d
def ecc(A): return [max(dist(A,s)) if min(dist(A,s))>=0 else None for s in range(len(A))]
def circulant(n,J): return from_edges(n,{tuple(sorted((i,(i+j)%n))) for i in range(n) for j in J})
def has_K(A,r,within=None):
    """is there a clique of size r (inside the vertex mask `within`)?"""
    n=len(A); m=(1<<n)-1 if within is None else within
    def go(cand,k):
        if k==0: return True
        while cand:
            v=cand.bit_length()-1; cand&=~(1<<v)
            if go(cand&A[v],k-1): return True
        return False
    return go(m,r)
def has_C4_with(A,a,b):
    """after adding edge ab: is there a 4-cycle through ab?  a-b-x-y-a with x~b, y~a, x~y"""
    for x in range(len(A)):
        if A[b]>>x&1 and x!=a:
            if A[x]&A[a]&~(1<<b): return True
    return False
def extremal(n,bad):
    """the largest number of edges of a graph on n vertices with no forbidden subgraph; bad(A,a,b) says whether the new edge ab creates one"""
    P=list(combinations(range(n),2)); best=[0]; A=[0]*n
    def go(i,e):
        if e+len(P)-i<=best[0]: return
        if i==len(P): best[0]=e; return
        a,b=P[i]; A[a]|=1<<b; A[b]|=1<<a
        if not bad(A,a,b): go(i+1,e+1)
        A[a]&=~(1<<b); A[b]&=~(1<<a); go(i+1,e)
    go(0,0); return best[0]
def all_graphs(n):
    P=list(combinations(range(n),2))
    for m in range(1<<len(P)): yield from_edges(n,[P[i] for i in range(len(P)) if m>>i&1])
tri_new=lambda A,a,b: A[a]&A[b]!=0
k4_new=lambda A,a,b: has_K(A,2,A[a]&A[b])
c4_new=lambda A,a,b: has_C4_with(A,a,b)
