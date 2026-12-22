# recomputes every number of chapter 2 (families of sets) by brute force and compares it with the text
from itertools import combinations,permutations,product
from math import comb,factorial,log
from answers import chapter,compare,has
from graphs import from_edges,all_graphs,edges
s=chapter('ch02.md'); ANS={}
def antichains(P,leq):
    """all antichains of a finite poset given as a list and a relation"""
    out=[]
    def go(i,cur):
        out.append(tuple(cur))
        for j in range(i,len(P)):
            if all(not leq(P[j],c) and not leq(c,P[j]) for c in cur): cur.append(P[j]); go(j+1,cur); cur.pop()
    go(0,[]); return out
sub=lambda a,b:a&b==a
# 2.1 concerts: s(n), the equality case of Sperner, the exercises
S=lambda n:min(k for k in range(1,20) if comb(k,k//2)>=n)
for lo,hi,v in ((2,2,2),(3,3,3),(4,6,4),(7,10,5),(11,20,6),(21,35,7)):
    assert all(S(n)==v for n in range(lo,hi+1)) and S(hi+1)!=v
for k in range(1,6):
    A=antichains(list(range(1<<k)),sub); w=max(map(len,A)); assert w==comb(k,k//2)
    big=[set(map(lambda x:bin(x).count('1'),a)) for a in A if len(a)==w]
    assert big==([{k//2}] if k%2==0 else [{k//2},{k//2+1}]) or sorted(map(sorted,big))==sorted(map(sorted,[{k//2},{k//2+1}]))
    assert len(big)==(1 if k%2==0 else 2)
ANS['ex-five-concerts']=10; ANS['ex-sperner-count']=factorial(3)*factorial(4); assert ANS['ex-sperner-count']==144
# no three-element chain in B_4: at most 10 sets
B4=list(range(16)); best=0
for F in range(1<<16):
    if bin(F).count('1')<=best: continue
    X=[x for x in B4 if F>>x&1]
    if not any(sub(a,b) and sub(b,c) for a,b,c in combinations(X,3) if a!=b!=c): best=bin(F).count('1')
assert best==comb(4,2)+comb(4,1)==10; ANS['ex-k-families']=10
# 2.2 intersecting families: EKR table, Hilton-Milner, the exercises
def maxfam(n,k,need_empty_core=False):
    Sx=[frozenset(c) for c in combinations(range(n),k)]; best=[0]
    def go(R,P,core):
        if len(R)+len(P)<=best[0]: return
        if not P:
            if not need_empty_core or not core: best[0]=len(R)
            return
        v=P[0]; go(R+[v],[u for u in P[1:] if u&v],core&v); go(R,P[1:],core)
    go([],Sx,frozenset(range(n))); return best[0]
for n,k in ((4,2),(5,2),(6,3),(7,3),(8,3)):
    v=maxfam(n,k); assert v==comb(n-1,k-1); has(s,f'| $({n},{k})$ | ${v}$ | ${v}$ |')
for n,k in ((6,2),(7,3),(8,3)): assert maxfam(n,k,True)==comb(n-1,k-1)-comb(n-k-1,k-1)+1
has(s,'$15-3+1=13$','$21-6+1=16$'); ANS['ex-ekr-seven']=15; ANS['ex-hm-construction']=13
fano=[{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}]; assert all(a&b for a,b in combinations(fano,2))
P2=[frozenset(c) for c in combinations(range(4),2)]
fam=[F for F in combinations(P2,3) if all(a&b for a,b in combinations(F,2))]; assert len(fam)==8
assert sum(1 for F in fam if frozenset.intersection(*F))==4; ANS['ex-ekr-four']=8
B=[frozenset(c) for c in combinations(range(7),3)]; Bb=frozenset({1,2,3})
hm=[Bb]+[A for A in B if 0 in A and A&Bb]; assert len(hm)==13 and all(a&b for a,b in combinations(hm,2))
# Katona's circle claim: at most k arcs of one circle (n>=2k)
for n,k in ((4,2),(6,3),(7,3),(8,3),(8,4)):
    arcs=[frozenset((i+j)%n for j in range(k)) for i in range(n)]
    assert max(len(F) for r in range(1,n+1) for F in combinations(arcs,r) if all(a&b for a,b in combinations(F,2)))==k
# 2.3 Bollobás: the six pairs in [4], a=1,b=3, and critical graphs
L=[frozenset(c) for c in combinations(range(4),2)]
assert all((not A&(frozenset(range(4))-A)) and all(A&(frozenset(range(4))-C) for C in L if C!=A) for A in L)
ANS['ex-bollobas-uneven']=comb(4,1)
def tau(n,E):
    return min(len(T) for r in range(n+1) for T in combinations(range(n),r) if all(u in T or v in T for u,v in E))
mx=0
for n in range(2,7):
    for A in all_graphs(n):
        E=edges(A)
        if not E or any(A[v]==0 for v in range(n)) or tau(n,E)!=2: continue
        if all(tau(n,[f for f in E if f!=e])==1 for e in E):
            mx=max(mx,len(E)); assert len(E)==2 and n==4 or len(E)==3 and n==3
assert mx==3; ANS['ex-critical-graphs']=3
# 2.4 shadows: the table, Kruskal-Katona and colex, the cascade, Lovász
def shadow(F): return {B for A in F for B in combinations(A,len(A)-1)}
def cascade(m,k):
    out=[]
    while m>0 and k>0:
        a=k
        while comb(a+1,k)<=m: a+=1
        out.append((a,k)); m-=comb(a,k); k-=1
    return out
KK=lambda m,k:sum(comb(a,j-1) for a,j in cascade(m,k))
assert shadow([(0,1,2),(0,1,3)])=={(0,1),(0,2),(1,2),(0,3),(1,3)}
for n,k in ((6,2),(6,3),(5,3)):
    Sx=list(combinations(range(n),k)); colex=sorted(Sx,key=lambda A:sorted(A,reverse=True))
    for m in range(1,len(Sx)+1):
        mn=min(len(shadow(F)) for F in combinations(Sx,m))
        assert mn==KK(m,k)==len(shadow(colex[:m]))
        if (n,k)==(6,3) and m<=10: has(s,f'${m}$ | ${mn}$')
assert [''.join(str(x+1) for x in A) for A in sorted(combinations(range(5),3),key=lambda A:sorted(A,reverse=True))[:8]]==['123','124','134','234','125','135','235','145']
assert cascade(7,3)==[(4,3),(3,2)] and cascade(12,3)==[(5,3),(2,2),(1,1)]
ANS['ex-shadow-seven']=KK(7,3); assert KK(7,3)==9; ANS['ex-cascade']=KK(12,3); assert KK(12,3)==13
ANS['ex-upper-shadow']=KK(5,3); assert KK(5,3)==8
def cx(x,k):
    r=1.0
    for i in range(k): r*=(x-i)/(i+1)
    return r
for k in (2,3):
    for m in range(1,comb(6,k)+1):
        lo,hi=k,7.0
        for _ in range(60):
            mid=(lo+hi)/2
            if cx(mid,k)<m: lo=mid
            else: hi=mid
        assert KK(m,k)>=cx(hi,k-1)-1e-9
        if m<=comb(2*k-1,k): assert KK(m,k)>=m
# 2.5 symmetric chains: the hooks, 12, 72, 360, the product of two chains, 48 and 240
from sympy import factorint,divisors
Om=lambda d:sum(factorint(d).values())
def ranks(n): R=Om(n); return [sum(1 for d in divisors(n) if Om(d)==j) for j in range(R+1)]
def width(n): return max(len(a) for a in antichains(divisors(n),lambda a,b:b%a==0))
assert ranks(72)==[1,2,3,3,2,1] and width(72)==3 and ranks(360)==[1,3,5,6,5,3,1] and width(360)==6
r=ranks(360); assert [r[j]-(r[j-1] if j else 0) for j in range(4)]==[1,2,2,1]
ANS['ex-width-360']=6
for n in (12,24,30,60,72,90,120,180,360,720,840):
    r=ranks(n); R=len(r)-1; assert r==r[::-1] and all(r[j]<=r[j+1] for j in range(R//2)) and width(n)==r[R//2]
for p in range(4):
    for q in range(p,5):
        P=[(i,j) for i in range(p+1) for j in range(q+1)]
        assert len(antichains(P,lambda a,b:a[0]<=b[0] and a[1]<=b[1]))==comb(p+q+2,p+1)
ANS['ex-hooks-count']=comb(5,2)
def nmax(n):
    A=antichains(divisors(n),lambda a,b:b%a==0); w=max(map(len,A)); return sum(1 for a in A if len(a)==w)
assert nmax(48)==10==len(antichains(divisors(3*25),lambda a,b:b%a==0)); ANS['ex-max-ac-48']=10
assert nmax(240)==20==len(antichains(divisors(30),lambda a,b:b%a==0))
r4=[comb(4,j) for j in range(5)]; assert [r4[j]-(r4[j-1] if j else 0) for j in range(3)]==[1,3,2]
# the dominated case of the divisor-antichain theorem, for many n
from sympy import primerange
for n in range(2,400):
    f=factorint(n); O=sum(f.values()); p,L=max(f.items(),key=lambda x:x[1]); m=n//p**L; Om_m=O-L
    if L>Om_m:
        rr=next(x for x in primerange(2,100) if m%x and x!=p)
        assert nmax(n)==len(antichains(divisors(m*rr**(L-Om_m-1)),lambda a,b:b%a==0)),n
    else:
        R=ranks(n); assert nmax(n)==sum(1 for v in R if v==max(R)),n
# 2.6 concerts in two rooms: h(5)=5, k=6 with 10 musicians, the cyclic construction, no schedule for k<=4
def schedule(F,k):
    N=len(F)
    if N<2: return False
    need={(x,y):[t for t in range(k) if F[y]>>t&1 and not F[x]>>t&1] for x in range(N) for y in range(N) if x!=y}
    opts=[]
    for t in range(k):
        o=[]
        for m in range(1,1<<(N-1)):          # musician N-1 always in room 0, room 1 nonempty
            o.append([m>>x&1 for x in range(N)])
        opts.append(o)
    last={pr:max(v) for pr,v in need.items()}; byt=[[pr for pr in need if last[pr]==t] for t in range(k)]; cur=[None]*k
    def go(t):
        if t==k: return True
        for cl in opts[t]:
            cur[t]=cl
            if all(any(cur[u][x]==cur[u][y] for u in need[(x,y)]) for (x,y) in byt[t]) and go(t+1): return True
        return False
    return go(0)
def canon(F,k,P): return min(tuple(sorted(sum(1<<p[i] for i in range(k) if A>>i&1) for A in F)) for p in P)
def h(k):
    P=list(permutations(range(k))); best=0; Sx=list(range(1,(1<<k)-1))
    for N in range(2,comb(k,k//2)+1):
        seen=set()
        for F in combinations(Sx,N):
            if any(sub(a,b) or sub(b,a) for a,b in combinations(F,2)): continue
            c=canon(F,k,P)
            if c in seen: continue
            seen.add(c)
            if schedule(list(c),k): best=N; break
    return best
assert h(2)==h(3)==h(4)==0 and h(5)==5
L3=[sum(1<<i for i in c) for c in combinations(range(6),3)]
F6=[0b111,0b1011,0b10011,0b1101,0b110001,0b100110,0b101010,0b11100,0b110100,0b111000]
assert all(x in L3 for x in F6) and len(set(F6))==10 and schedule(F6,6)
for k in (5,6,7,8):
    m=k//2; z=[sum(1<<((t+j)%k) for j in range(2,m+2)) for t in range(k)]
    Lm=[sum(1<<i for i in c) for c in combinations(range(k),m)]
    def Nt(x,t):
        if x>>t&1: return {(x&~(1<<t))|(1<<a) for a in range(k) if not x>>a&1}
        return {(x&~(1<<b))|(1<<t) for b in range(k) if x>>b&1}
    D=set().union(*(Nt(z[t],t) for t in range(k))); F=[x for x in Lm if x not in D]
    assert len(D)<=k*m and all(zt in F for zt in z)
    assert all(any(F[y]>>t&1 and not F[x]>>t&1 and ((F[x]==z[t])==(F[y]==z[t])) for t in range(k)) for x in range(len(F)) for y in range(len(F)) if x!=y)
# balanced separators of K_n: the least even k with C(k,k/2)>=n, by search over balanced codes
def bsep1K(n):
    for k in range(2,9,2):
        L=[c for c in combinations(range(k),k//2)]
        if len(L)<n: continue
        def go(i,cur,col):
            if len(cur)==n: return all(c==n//2 for c in col)
            if any(c>n//2 for c in col): return False
            for j in range(i,len(L)):
                c2=list(col)
                for t in L[j]: c2[t]+=1
                if go(j+1,cur+[L[j]],c2): return True
            return False
        if go(0,[],[0]*k): return k
for n in range(2,13,2): assert bsep1K(n)==min(k for k in range(2,20,2) if comb(k,k//2)>=n)
compare(s,ANS)
print('chapter 2: all numbers agree')
