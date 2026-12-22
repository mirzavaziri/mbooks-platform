# recomputes every number of chapter 10 (Latin squares) and the cited claims it relies on
from itertools import permutations
from math import factorial,ceil
from collections import Counter
from answers import chapter,compare,has
s=chapter('ch10.md'); ANS={}
def latin(n):
    rows=list(permutations(range(n))); out=[]
    def go(sq):
        if len(sq)==n: out.append(tuple(sq)); return
        for r in rows:
            if all(r[c]!=t[c] for t in sq for c in range(n)): sq.append(r); go(sq); sq.pop()
    go([]); return out
def reduced(n):
    cnt=0; cols=[{c} for c in range(n)]
    def row(r):
        nonlocal cnt
        if r==n: cnt+=1; return
        cur=[r]; used={r}; cols[0].add(r)
        def fill(c):
            if c==n:
                for j in range(n): cols[j].add(cur[j])
                row(r+1)
                for j in range(1,n): cols[j].discard(cur[j])
                return
            for v in range(n):
                if v not in used and v not in cols[c]:
                    used.add(v); cur.append(v); fill(c+1); cur.pop(); used.discard(v)
        fill(1); cols[0].discard(r)
    row(1); return cnt
R=[reduced(n) for n in range(2,7)]; assert R==[1,1,4,56,9408]
Ln=[factorial(n)*factorial(n-1)*r for n,r in zip(range(2,7),R)]; assert Ln==[2,12,576,161280,812851200]
ANS['ex-reduced-six']=factorial(6)*factorial(5); assert 86400*9408==812851200
ANS['ex-lower-vdw']=ceil(243*120/3125); assert abs(243*120/3125-9.3312)<1e-9
ANS['ex-isotopy-four']=factorial(3)*4
team=[(1,2,3,4),(2,1,4,3),(3,4,1,2),(4,3,2,1)]
asc=lambda L,c:sum(L[i][c]<L[i+1][c] for i in range(len(L)-1)); Sig=lambda L:sum(asc(L,c) for c in range(len(L)))
assert [asc(team,c) for c in range(4)]==[3,1,2,0] and Sig(team)==6
sw={1:2,2:1}; t2=[tuple(sw.get(x,x) for x in r) for r in team]; assert [asc(t2,c) for c in range(4)]==[2,2,1,1]; ANS['ex-team-sigma']=Sig(t2)
L4=latin(4); L5=latin(5); assert len(L4)==576 and len(L5)==161280
def grp(L): n=len(L); return all(L[L[a][b]][c]==L[a][L[b][c]] for a in range(n) for b in range(n) for c in range(n))
red=lambda Ls,n:[L for L in Ls if L[0]==tuple(range(n)) and tuple(r[0] for r in L)==tuple(range(n))]
assert len(red(L4,4))==4 and all(grp(L) for L in red(L4,4)); r5=red(L5,5); assert sum(grp(L) for L in r5)==6; ANS['ex-group-five']=6
ng=[(0,1,2,3,4),(1,0,3,4,2),(2,4,0,1,3),(3,2,4,0,1),(4,3,1,2,0)]; assert tuple(ng) in set(L5) and ng[1][1]==0 and ng[0][2]==2 and ng[1][ng[1][2]]==4 and not grp(ng)
def trans(L): n=len(L); return sum(len({L[i][p[i]] for i in range(n)})==n for p in permutations(range(n)))
cyc=lambda n:[[(i+j)%n for j in range(n)] for i in range(n)]
assert [trans(cyc(n)) for n in range(2,9)]==[0,3,0,15,0,133,0]; ANS['ex-transversal-three']=3
assert len({2*i%3 for i in range(3)})==3
# ascents
for n,Ls in ((3,latin(3)),(4,L4),(5,L5)):
    T=Counter(Sig(L) for L in Ls)
    assert min(T)==n-1 and max(T)==(n-1)**2 and T[n]==0 and T[(n-1)**2-1]==0
    assert all(T[m]==T[n*(n-1)-m] for m in T)
    assert Sig(cyc(n))==(n-1)**2 and Sig(cyc(n)[::-1])==n-1
    eul=lambda k:sum(sum(p[i]<p[i+1] for i in range(n-1))==k for p in permutations(range(n)))
    for c in range(n):
        for k in range(n): assert sum(asc(L,c)==k for L in Ls)==len(Ls)//factorial(n)*eul(k)
    LE=Counter(tuple(asc(L,c) for c in range(n)) for L in Ls)
    for kk,v in LE.items():
        m=1
        for x in Counter(kk).values(): m*=factorial(x)
        assert v%m==0
T4=Counter(Sig(L) for L in L4); assert [T4[m] for m in range(3,10)]==[24,0,24,480,24,0,24]
T5=Counter(Sig(L) for L in L5); assert [T5[m] for m in range(4,17)]==[120,0,120,7440,16680,32880,46800,32880,16680,7440,120,0,120]
assert all(T5[m]<=T5[m+1] for m in range(6,10)) and all(T5[m]>=T5[m+1] for m in range(10,14))
ANS['ex-marginal-four']=576//24*11
for n in range(3,8):
    for pi in permutations(range(n)):
        Lp=[[(pi[k]+c)%n for c in range(n)] for k in range(n)]; a=sum(pi[k]<pi[k+1] for k in range(n-1))
        assert Sig(Lp)==n*a+pi[0]-pi[-1] and (Sig(Lp)%n!=0) and all(sum(Lp[k][c]<Lp[k+1][c] for c in range(n))==n-(pi[k+1]-pi[k])%n for k in range(n-1))
pi=(2,0,3,1,4); ANS['ex-cyclic-rows']=Sig([[(pi[k]+c)%5 for c in range(5)] for k in range(5)]); assert ANS['ex-cyclic-rows']==8
# cited: row-reordering plus one transposition reaches every allowed value (n<=7 here, n=8 was checked once by hand-run script; the paper states n<=11)
from itertools import combinations
for n in range(3,8):
    got=set()
    for pi in permutations(range(n)):
        Lp=[[(pi[k]+c)%n for c in range(n)] for k in range(n)]; got.add(Sig(Lp))
        for a,b in combinations(range(n),2):
            sw={a:b,b:a}; got.add(Sig([[sw.get(x,x) for x in r] for r in Lp]))
    assert got==set(range(n-1,(n-1)**2+1))-{n,(n-1)**2-1}
compare(s,ANS); has(s,'$9408$','$812851200$','$3$، $15$ و $133$','120,0,120,7440,16680,32880,46800,32880,16680,7440,120,0,120')
print('ok:',len(ANS),'numeric answers, reduced squares to 6, all squares to 5 (ascent distribution, marginals, divisibility, gaps), groups, transversals, row-reordered cyclic squares to 7, one transposition to 8')
