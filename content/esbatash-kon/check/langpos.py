# shared by ch3.py and the figure of chapter 3: Langford sequences of posets, searched by backtracking
from itertools import combinations
def poset(n,rel):
    """rel: pairs (x,y) meaning x<y; returns down[x] as bitmasks of the reflexive transitive closure"""
    down=[1<<x for x in range(n)]
    for x,y in rel: down[y]|=1<<x
    ch=True
    while ch:
        ch=False
        for y in range(n):
            m=down[y]; z=m
            for x in range(n):
                if m>>x&1: z|=down[x]
            if z!=m: down[y]=z; ch=True
    return down
def comp_matrix(down):
    n=len(down); return [[bool(down[x]>>y&1 or down[y]>>x&1) for y in range(n)] for x in range(n)]
def dvals(down): return [bin(m).count('1') for m in down]
def search(X,d,cmp,count=False,limit=None,length=None,hole=None):
    """words over X (two copies each) in which the copies of x enclose d[x] entries and every enclosed entry is comparable
    with x (closed windows of incomparable letters disjoint); optional hole: one blank position (0-based) that is skipped.
    Returns the number of words if count, else the first word or None."""
    L=length or 2*len(X); w=[None]*L
    if hole is not None: w[hole]='_'
    placed=[]; used=set(); out=[0,None]
    def rec():
        try: i=w.index(None)
        except ValueError:
            out[0]+=1
            if not count: out[1]=list(w); return True
            return limit is not None and out[0]>=limit
        for x in X:
            if x in used: continue
            j=i+d[x]+1
            if j>=L or w[j] is not None: continue
            if any(not cmp[x][y] and not (jy<i or iy>j) for y,iy,jy in placed): continue
            w[i]=x; w[j]=x; used.add(x); placed.append((x,i,j))
            if rec(): return True
            placed.pop(); used.discard(x); w[i]=None; w[j]=None
        return False
    rec()
    return out[0] if count else out[1]
def is_lang(word,d,cmp):
    pos={}
    for k,x in enumerate(word):
        if x=='_': continue
        pos.setdefault(x,[]).append(k)
    for x,(i,j) in pos.items():
        if j-i-1!=d[x]: return False
        if any(word[k]!='_' and not cmp[x][word[k]] for k in range(i+1,j)): return False
    return all(len(v)==2 for v in pos.values())
def chain(n): return poset(n,[(i,i+1) for i in range(n-1)])
def product_chains(*ms):
    """divisor lattice C_{m1} x C_{m2} x ...; elements are exponent tuples"""
    from itertools import product
    E=list(product(*[range(m) for m in ms])); idx={e:i for i,e in enumerate(E)}
    rel=[(idx[e],idx[f]) for e in E for f in E if e!=f and all(a<=b for a,b in zip(e,f)) and sum(f)-sum(e)==1]
    return E,poset(len(E),rel)
def fits(z,K,down,d,cmp,memo=None):
    """the recursive definition: z fits under the chain K"""
    n=len(down); NK=[w for w in range(n) if w!=z and w not in K and cmp[w][z] and all(cmp[w][k] for k in K)]
    tot=0
    for w in NK:
        eps=1 if (down[z]>>w&1 and d[w]+2<=d[z] and fits(w,K|{z},down,d,cmp)) else 0
        tot+=1+eps
    return d[z]<=tot
def lhd(z,x,down,d,cmp): return z!=x and down[x]>>z&1 and d[z]+2<=d[x] and fits(z,frozenset([x]),down,d,cmp)
def antichains(down,cmp):
    n=len(down); out=[]
    def rec(start,A):
        if A: out.append(list(A))
        for v in range(start,n):
            if all(not cmp[v][a] for a in A): A.append(v); rec(v+1,A); A.pop()
    rec(0,[]); return out
def hall_ok(down):
    n=len(down); d=dvals(down); cmp=comp_matrix(down); L=[[lhd(z,x,down,d,cmp) for x in range(n)] for z in range(n)]
    for A in antichains(down,cmp):
        rhs=0
        for z in range(n):
            if z in A: continue
            c=[x for x in A if cmp[z][x]]
            rhs+=0 if not c else 2 if (len(c)>=2 or L[z][c[0]]) else 1
        if sum(d[x] for x in A)>rhs: return False
    return True
def parity_ok(down): return sum(dvals(down))%2==0
def packing_ok(down):
    d=dvals(down); cmp=comp_matrix(down); n=len(down)
    return all(sum(d[x]+2 for x in A)<=2*n for A in antichains(down,cmp))
def max_ok(down):
    n=len(down)
    maxi=[y for y in range(n) if not any(down[z]>>y&1 for z in range(n) if z!=y)]
    return all(any(down[y]>>z&1 and any(down[z]>>w&1 for w in range(n) if w!=z) for z in range(n) if z!=y) for y in maxi)
def connected(down):
    n=len(down); cmp=comp_matrix(down); seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in range(n):
            if cmp[x][y] and y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def fast(X,d,cmp,count=False,limit=None,length=None,hole=None,first=None):
    """the same search with bitmasks and a forward check (every unplaced letter must still find two empty positions at
    its distance); returns the number of words or the first word"""
    L=length or 2*len(X); X=list(X); idx={x:k for k,x in enumerate(X)}; m=len(X)
    D=[d[x]+1 for x in X]; INC=[[k2 for k2 in range(m) if k2!=k and not cmp[X[k]][X[k2]]] for k in range(m)]
    E=(1<<L)-1
    if hole is not None: E&=~(1<<hole)
    F=[0]*m; un=set(range(m)); w=[None]*L; out=[0,None]
    if hole is not None: w[hole]='_'
    def rec(E):
        if not E:
            out[0]+=1
            if not count: out[1]=list(w); return True
            return limit is not None and out[0]>=limit
        for k in un:
            if not E&(E>>D[k]): return False
        i=(E&-E).bit_length()-1
        for k in list(un):
            j=i+D[k]
            if j>=L or not E>>j&1: continue
            Wm=((1<<(j+1))-1)^((1<<i)-1)
            if Wm&F[k]: continue
            if first is not None and i==0 and X[k]!=first: continue
            saved=[]
            for k2 in INC[k]:
                if k2 in un: saved.append((k2,F[k2])); F[k2]|=Wm
            un.discard(k); w[i]=w[j]=X[k]
            if rec(E&~(1<<i)&~(1<<j)): return True
            un.add(k); w[i]=w[j]=None
            for k2,f in saved: F[k2]=f
        return False
    rec(E)
    return out[0] if count else out[1]
def natural_posets(n):
    """all naturally labelled posets on n elements (element k is added with an order ideal of 0..k-1 below it), as down masks"""
    out=[]
    def rec(down):
        k=len(down)
        if k==n: out.append(tuple(down)); return
        # order ideals of the current poset: subsets closed under going down
        ideals=[0]
        for x in range(k):
            ideals+= [I|down[x] for I in ideals if not I>>x&1 and (I|down[x])!=I]
        for I in set(ideals): rec(down+[I|1<<k])
    rec([]); return out
def canon(down):
    """a canonical form up to isomorphism: the least relation matrix over the orders that respect a refined invariant"""
    from itertools import permutations,product
    n=len(down); up=[sum(1 for y in range(n) if down[y]>>x&1) for x in range(n)]; d=dvals(down)
    inv=[(d[x],up[x]) for x in range(n)]
    for _ in range(2):
        inv=[(inv[x],tuple(sorted(inv[y] for y in range(n) if y!=x and down[x]>>y&1)),tuple(sorted(inv[y] for y in range(n) if y!=x and down[y]>>x&1))) for x in range(n)]
    keys=sorted(set(inv)); groups=[[x for x in range(n) if inv[x]==k] for k in keys]
    best=None
    for ps in product(*[permutations(g) for g in groups]):
        order=[x for p in ps for x in p]; pos={x:i for i,x in enumerate(order)}
        m=tuple(sorted((pos[y],pos[x]) for x in range(n) for y in range(n) if x!=y and down[x]>>y&1))
        if best is None or m<best: best=m
    return (tuple(keys),best)
def posets_up_to_iso(n):
    seen={}
    for P in natural_posets(n):
        c=canon(list(P))
        if c not in seen: seen[c]=list(P)
    return list(seen.values())
def rooted_trees(n):
    """rooted unlabelled trees with n vertices, as parent arrays (vertex 0 the root)"""
    from functools import lru_cache
    @lru_cache(None)
    def T(n):   # canonical forms: tuple of sorted children forms
        if n==1: return [()]
        res=set()
        def parts(rem,maxf,acc):
            if rem==0: res.add(tuple(sorted(acc))); return
            for k in range(1,rem+1):
                for f in T(k):
                    if (k,f)<=maxf: parts(rem-k,(k,f),acc+[(k,f)])
        parts(n-1,(n,()),[])
        return sorted(res)
    out=[]
    for f in T(n):
        par=[None]
        def build(form,p):
            for k,g in form:
                par.append(p); v=len(par)-1; build(g,v)
        build(f,0); out.append(par)
    return out
def tree_poset(par,down_tree=True):
    n=len(par); rel=[(v,par[v]) if down_tree else (par[v],v) for v in range(1,n)]
    return poset(n,rel)
