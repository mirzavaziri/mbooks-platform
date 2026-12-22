# tools shared by check/ch11.py and check/ch12.py: all graphs on n<=7 vertices up to isomorphism, eigenvalues, planarity (Demoucron-Malgrange-Pertuiset on each block) with the faces of the embedding, and the reduction of a non-planar graph to K5 or K3,3
from itertools import permutations,product,combinations
from math import factorial
def canon(A):
    """a certificate of the graph A (list of neighbour bitmasks): equal for isomorphic graphs only"""
    n=len(A); col=[0]*n
    for _ in range(n):
        sig=[(col[v],tuple(sorted(col[u] for u in range(n) if A[v]>>u&1))) for v in range(n)]
        keys=sorted(set(sig)); new=[keys.index(x) for x in sig]
        if new==col: break
        col=new
    cells=[[v for v in range(n) if col[v]==c] for c in range(max(col)+1 if n else 0)]
    best=None
    for ps in product(*[permutations(c) for c in cells]):
        order=[v for p in ps for v in p]; pos={v:i for i,v in enumerate(order)}
        code=tuple(sorted((pos[a],pos[b]) if pos[a]<pos[b] else (pos[b],pos[a]) for a in range(n) for b in range(a+1,n) if A[a]>>b&1))
        code=(tuple(len(c) for c in cells),code)
        if best is None or code<best: best=code
    return best
_cache={}
def allgraphs(n):
    """one graph from each isomorphism class on n vertices"""
    if n in _cache: return _cache[n]
    if n==0: return [[]]
    out={}
    for G in allgraphs(n-1):
        for m in range(1<<(n-1)):
            A=[G[v]|((m>>v&1)<<(n-1)) for v in range(n-1)]+[m]
            out.setdefault(canon(A),A)
    _cache[n]=list(out.values()); return _cache[n]
def from_edges(n,E):
    A=[0]*n
    for a,b in E: A[a]|=1<<b; A[b]|=1<<a
    return A
def edges(A): return [(a,b) for a in range(len(A)) for b in range(a+1,len(A)) if A[a]>>b&1]
def deg(A): return [bin(x).count('1') for x in A]
def isomorphic(A,B): return len(A)==len(B) and canon(A)==canon(B)
def srg(A):
    """(n,k,lambda,mu) if A is strongly regular (not complete, not empty), else None"""
    n=len(A); d=set(deg(A))
    if len(d)!=1: return None
    k=d.pop(); L=set(); M=set()
    for a in range(n):
        for b in range(a+1,n): (L if A[a]>>b&1 else M).add(bin(A[a]&A[b]).count('1'))
    if len(L)>1 or len(M)!=1: return None
    return (n,k,L.pop() if L else 0,M.pop())
# ---------- planarity
def blocks(n,E):
    adj={v:[] for v in range(n)}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    disc=[-1]*n; low=[0]*n; t=[0]; st=[]; out=[]
    def dfs(u,p):
        disc[u]=low[u]=t[0]; t[0]+=1
        for w in adj[u]:
            if w==p: continue
            if disc[w]<0:
                st.append((u,w)); dfs(w,u); low[u]=min(low[u],low[w])
                if low[w]>=disc[u]:
                    b=[]
                    while True:
                        e=st.pop(); b.append(e)
                        if e==(u,w): break
                    out.append(b)
            elif disc[w]<disc[u]: st.append((u,w)); low[u]=min(low[u],disc[w])
    for v in range(n):
        if disc[v]<0: dfs(v,-1)
    return out
def _dmp(E):
    """E: edges of a 2-connected graph with >=3 vertices; returns its faces (cycles) or None if not planar"""
    adj={}
    for a,b in E: adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    # a first cycle
    start=next(iter(adj)); par={start:None}; stack=[start]; cyc=None
    while stack and cyc is None:
        u=stack.pop()
        for w in adj[u]:
            if w==par[u]: continue
            if w in par:
                pu=[u]
                while pu[-1] is not None: pu.append(par[pu[-1]])
                pw=[w]
                while pw[-1] is not None: pw.append(par[pw[-1]])
                pu=pu[:-1]; pw=pw[:-1]; common=next(x for x in pu if x in pw)
                cyc=pu[:pu.index(common)+1]+pw[:pw.index(common)][::-1]; break
            par[w]=u; stack.append(w)
    Hv=set(cyc); He={frozenset((cyc[i],cyc[(i+1)%len(cyc)])) for i in range(len(cyc))}; faces=[cyc[:],cyc[::-1]]
    allE={frozenset(e) for e in E}
    while He!=allE:
        frags=[]
        for e in allE-He:
            a,b=tuple(e)
            if a in Hv and b in Hv: frags.append(({a,b},[a,b]))
        rest=set(adj)-Hv; seen=set()
        for s in rest:
            if s in seen: continue
            comp={s}; q=[s]
            while q:
                u=q.pop()
                for w in adj[u]:
                    if w in rest and w not in comp: comp.add(w); q.append(w)
            seen|=comp; contacts={w for u in comp for w in adj[u] if w in Hv}
            a=min(contacts); b=next(c for c in sorted(contacts) if c!=a)
            # a path a -> comp -> b
            pr={}; q=[u for u in adj[a] if u in comp]
            for u in q: pr[u]=a
            i=0; end=None
            while end is None:
                u=q[i]; i+=1
                if b in adj[u]: end=u; break
                for w in adj[u]:
                    if w in comp and w not in pr: pr[w]=u; q.append(w)
            path=[b,end]
            while path[-1]!=a: path.append(pr[path[-1]])
            frags.append((contacts,path[::-1]))
        adm=[[i for i,f in enumerate(faces) if c<=set(f)] for c,_ in frags]
        if any(not x for x in adm): return None
        j=next((i for i,x in enumerate(adm) if len(x)==1),0); f=faces.pop(adm[j][0]); P=frags[j][1]; a,b=P[0],P[-1]
        i1,i2=f.index(a),f.index(b); L=len(f)
        arc1=[f[(i1+t)%L] for t in range((i2-i1)%L+1)]; arc2=[f[(i2+t)%L] for t in range((i1-i2)%L+1)]
        faces+= [arc1+P[1:-1][::-1],arc2+P[1:-1]]
        Hv|=set(P); He|={frozenset((P[t],P[t+1])) for t in range(len(P)-1)}
    V=len(adj); assert len(faces)==len(E)-V+2
    darts=sorted((f[t],f[(t+1)%len(f)]) for f in faces for t in range(len(f)))
    assert darts==sorted([(a,b) for a,b in E]+[(b,a) for a,b in E])
    return faces
def planar(A):
    E=edges(A)
    for b in blocks(len(A),E):
        if len(b)>=3 and _dmp(b) is None: return False
    return True
def kuratowski(A):
    """for a non-planar graph: delete edges while it stays non-planar, drop isolated vertices, smooth degree-2 vertices; returns 'K5' or 'K33' (or None)"""
    n=len(A); E=edges(A)
    for e in list(E):
        F=[x for x in E if x!=e]
        if not planar(from_edges(n,F)): E=F
    adj={}
    for a,b in E: adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    ch=True
    while ch:
        ch=False
        for v in list(adj):
            if len(adj[v])==2:
                x,y=adj[v]
                if y in adj[x]: return None
                adj[x].discard(v); adj[y].discard(v); adj[x].add(y); adj[y].add(x); del adj[v]; ch=True; break
    V=list(adj); m=sum(len(s) for s in adj.values())//2
    if len(V)==5 and m==10: return 'K5'
    if len(V)==6 and m==9 and all(len(adj[v])==3 for v in V):
        a=V[0]; side=adj[a]; other=set(V)-side
        if all(adj[u]==side for u in other) and all(adj[u]==other for u in side): return 'K33'
    return None
