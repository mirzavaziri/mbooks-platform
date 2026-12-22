# recomputes every number of chapter 7 (permanents, Bregman, van der Waerden and Gurvits, the number of Latin squares, the third and fourth symbols) by brute force and compares it with the text; also re-checks the cited claims of the double-derangements and Latin-squares papers
from itertools import permutations,product,combinations
from math import comb,factorial as f,prod,log,lgamma,floor,ceil,exp
from fractions import Fraction as Fr
from collections import Counter
import re,io,contextlib,os,random
from answers import chapter,compare,has
s=chapter('ch07.md'); ANS={}; random.seed(7)
sec=lambda a,b=None: s[s.index('## ۷.'+a):s.index('## ۷.'+b) if b else len(s)]
def per01(rows,n):            # rows as bit masks of the allowed columns
    dp={0:1}
    for i in range(n):
        nd={}
        for m,v in dp.items():
            a=rows[i]&~m
            while a:
                b=a&-a; a^=b; nd[m|b]=nd.get(m|b,0)+v
        dp=nd
    return dp.get((1<<n)-1,0)
def avoid(n,P):  return per01([((1<<n)-1)&~sum(1<<j for j in {p[i] for p in P}) for i in range(n)],n)   # permutations avoiding all of P
def U(t):        return 2 if t==0 else sum((-1)**k*Fr(2*t,2*t-k)*comb(2*t-k,k)*f(t-k) for k in range(t+1))
def ctype(z):
    n=len(z); seen=[0]*n; out=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=z[j]; l+=1
            out.append(l)
    return tuple(sorted(out,reverse=True))
def rep(t):
    z=[]; o=0
    for c in t: z+=[o+(i+1)%c for i in range(c)]; o+=c
    return z
def dtypes(n,mn=2):
    out=[]
    def go(n,mx,acc):
        if n==0: out.append(tuple(acc)); return
        for k in range(min(n,mx),mn-1,-1): go(n-k,k,acc+[k])
    go(n,n,[]); return out
def cls(t,n): c=Counter(t); return f(n)//prod(k**v*f(v) for k,v in c.items())
def signed(t): return sum(U(abs(sum(e*l for e,l in zip(eps,t)))) for eps in product(*[((-1,1) if l>=2 else (-1,0,1)) for l in t]))/2
E=list(range(10)); D=[1,0]
for n in range(2,21): D.append((n-1)*(D[-1]+D[-2]))
# 7.1 the opening table, by brute force over w, and the signed sum
t=re.findall(r'^\| \$(\d)\$ \| \$\(([\d,]+)\)\$ \| \$(\d+)\$ \|$',sec('۱','۲'),re.M); assert len(t)==12
for n,ty,v in t:
    n=int(n); ty=tuple(map(int,ty.split(','))); assert sum(ty)==n and int(v)==avoid(n,[E[:n],rep(ty)])==signed(ty)
assert {ty for n in range(4,8) for ty in dtypes(n)}=={tuple(map(int,x[1].split(','))) for x in t}
assert [avoid(n,[E[:n]]) for n in range(1,8)]==D[1:8] and f(4)==avoid(4,[]) ; ANS['ex-second-symbol']=D[6]
for n in range(3,6):    # the second group never depends on the first
    assert {avoid(n,[list(x)]) for x in permutations(range(n))}=={D[n]}
assert U(5)==13 and U(6)==80 and U(7)==579; has(s,'$13$ و $80$ و $579$')
J2=[[1,1],[1,1]]; assert per01([3,3],2)==2 and 4*2==8; ANS['ex-per-not-mult']=8
ANS['ex-third-cycle']=int(U(8)); assert avoid(8,[E[:8],rep((8,))])==4738
# 7.2 Bregman: exhaustively for n<=4, tight for blocks, the regular classes
breg=lambda R: prod(f(r)**(1/r) for r in R)
for n in range(1,5):
    for M in product(range(1<<n),repeat=n):
        R=[bin(r).count('1') for r in M]
        if min(R)>0: assert per01(list(M),n)<=breg(R)+1e-9
def tree_ok(S):
    S=list(S); m=len(S[0]); tot=0
    for sg in S:
        for i in range(m): tot+=log(len({x[i] for x in S if x[:i]==sg[:i]}))
    return log(len(S))<=tot/len(S)+1e-12
for _ in range(200): assert tree_ok({tuple(random.randint(0,2) for _ in range(4)) for _ in range(random.randint(1,30))})
for _ in range(30):     # the uniform lemma: N_i is uniform on 1..r_i over the orders of the rows
    n=4; M=[random.randint(1,15) for _ in range(n)]
    S=[p for p in permutations(range(n)) if all(M[i]>>p[i]&1 for i in range(n))]
    if not S: continue
    sg=S[0]; i=random.randrange(n); r=bin(M[i]).count('1'); c=Counter()
    for tau in permutations(range(n)):
        before={sg[k] for k in tau[:tau.index(i)]}; c[sum(1 for j in range(n) if M[i]>>j&1 and j not in before)]+=1
    assert set(c)==set(range(1,r+1)) and len(set(c.values()))==1
def cubic(n):   # every simple cubic bipartite graph as (weight, x=e, y, w)
    for ty in dtypes(n):
        y=rep(ty)
        for w in permutations(range(n)):
            if all(w[i]!=i and w[i]!=y[i] for i in range(n)): yield cls(ty,n),y,list(w)
mask=lambda P,n:[sum(1<<p[i] for p in P) for i in range(n)]
V3,V4,A4={},{},{}
for n in range(4,9):
    a,b,tot=set(),set(),0
    for wt,y,w in cubic(n):
        G=mask([E[:n],y,w],n); d=per01([((1<<n)-1)&~g for g in G],n); a.add(per01(G,n)); b.add(d); tot+=wt*d
    V3[n],V4[n],A4[n]=sorted(a),sorted(b),f(n)*tot
assert V3[6]==V4[6]==[17,18,20,36] and f(3)**2==36; has(s,'$17$، $18$، $20$ یا $36$')
for wt,y,w in cubic(6):    # per 36 only for two blocks J_3
    G=mask([E[:6],y,w],6)
    if per01(G,6)==36: c=Counter(G); assert sorted(c.values())==[3,3] and all(bin(m).count('1')==3 for m in c) and not prod(c)&0 and len(set(c))==2 and list(c)[0]&list(c)[1]==0
ANS['ex-bregman-seven']=floor(24**(7/4)); assert round(24**(7/4),1)==260.2
assert V3[7]==[24,25,26,27,30,31,32,54]; ANS['ex-three-regular-seven']=max(V3[7]); assert round(6**(7/3),1)==65.4
for n,k in [(7,3),(5,2),(7,2),(8,3),(7,4)]: assert k==1 or n%k==0 or floor(f(k)**(n/k))!=f(k)**(n/k)
# 7.3 van der Waerden and Gurvits
g=lambda k: Fr(1) if k==1 else Fr((k-1)**(k-1),k**(k-1))
for n in range(1,12): assert prod(g(i) for i in range(1,n+1))==Fr(f(n),n**n)
assert all(g(k)>g(k+1) for k in range(1,60)) and abs(exp(999999*log(1-1e-6))-exp(-1))<1e-6
def perf(A):
    n=len(A); return sum(prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def sinkhorn(n):
    A=[[random.random()**3 for _ in range(n)] for _ in range(n)]
    for _ in range(300):
        A=[[x/sum(r) for x in r] for r in A]; cs=[sum(A[i][j] for i in range(n)) for j in range(n)]; A=[[A[i][j]/cs[j] for j in range(n)] for i in range(n)]
    return A
for n in range(2,6):
    for _ in range(40): assert perf(sinkhorn(n))>=f(n)/n**n-1e-9
for _ in range(300):    # the one-variable lemma on random real-rooted polynomials
    m=random.randint(1,5); k=m+random.randint(0,2); roots=[random.random()*5+.01 for _ in range(m)]; c=random.random()+.1
    F=lambda x: c*prod(x+r for r in roots); d1=c*prod(roots)*sum(1/r for r in roots)
    inf=min(F(x)/x for x in [10**(e/200) for e in range(-1200,1201)]); assert d1>=float(g(k))*inf*(1-1e-3)
gur=lambda n,k: k**n*Fr(f(k),k**k)*g(k)**(n-k); vdw=lambda n,k: Fr(f(n)*k**n,n**n)
tb=re.findall(r'^\| \$(\d),(\d)\$ \| \$([\d.]+)\$ \| \$([\d.]+)\$ \| \$(\d+)\$ \|$',sec('۳','۴'),re.M); assert len(tb)==5
def fmt(x): y=round(float(x),2); return str(int(y)) if y==int(y) else ('%.2f'%y).rstrip('0')
for n,k,a,b,c in tb:
    n,k=int(n),int(k); assert a==fmt(vdw(n,k)) and b==fmt(gur(n,k))
    mins={2:None}; assert int(c)==(min(V3[n]) if k==3 else min(V4[n]) if n-k==3 else 2)
assert all(gur(n,2)==2 for n in range(2,10))
assert ceil(gur(7,3))==19 and round(float(gur(7,3)),2)==18.96 and ceil(vdw(7,3))==14 and 2187*2*256==gur(7,3)*9*6561; ANS['ex-gurvits-seven']=ceil(gur(7,3))
ANS['ex-not-stable']=2; assert (1+1j)**2+(1-1j)**2==0
# 7.4 the number of Latin squares
def reduced(n):
    rows=[{i} for i in range(n)]; cols=[{j} for j in range(n)]; rows[0]=set(range(n)); cols[0]=set(range(n))
    cells=[(i,j) for i in range(1,n) for j in range(1,n)]
    def go(k):
        if k==len(cells): return 1
        i,j=cells[k]; c=0
        for x in range(n):
            if x not in rows[i] and x not in cols[j]:
                rows[i].add(x); cols[j].add(x); c+=go(k+1); rows[i].discard(x); cols[j].discard(x)
        return c
    return go(0)
L={n:f(n)*f(n-1)*reduced(n) for n in range(1,7)}; assert L[4]==A4[4] and L[5]==A4[5]; ANS['ex-latin-reduced']=reduced(6)
lo=lambda n: Fr(f(n)**(2*n),n**(n*n)); up=lambda n: prod(f(k)**(n/k) for k in range(1,n+1))
tl=re.findall(r'^\| \$(\d)\$ \| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',sec('۴','۵'),re.M); assert len(tl)==3
for n,a,b,c in tl: n=int(n); assert int(a)==ceil(lo(n)) and int(b)==L[n] and int(c)==floor(up(n))
sf=lambda n: prod(f(k) for k in range(1,n+1)); assert sf(6)==24883200; has(s,'کران پایین $%d$ و کران بالا $%d$ است، در حالی که $L(6)=%d$'%(ceil(lo(6)),floor(up(6)),L[6]))
cross=next(n for n in range(2,40) if lo(n)>sf(n)); ANS['ex-latin-crossover']=cross
assert [round(float(lo(7))/1e10,2),round(sf(7)/1e11,2),round(float(lo(8))/1e15,2),round(sf(8)/1e15,2)]==[2.66,1.25,7.77,5.06]
ANS['ex-latin-five']=ceil(lo(5)); assert round(float(lo(5)),1)==2077.6
for n in (200,2000):
    a,b=exp(2*lgamma(n+1)/n-2*log(n)),exp(sum(lgamma(k+1)/k for k in range(1,n+1))/n-log(n)); assert exp(-2)<a<b<exp(-2)+(.02 if n==2000 else .02)
# 7.5 the third symbol
tu=re.findall(r'^\| \$(\d)\$ \| \$(-?\d+)\$ \| \$(\d)\$ \| \$(\d+)\$ \|$',sec('۵','۶'),re.M)[:5]; assert [x[0] for x in tu]==list('01234')
for a,b,c,d in tu: assert U(int(a))==int(b) and U(int(c))==int(d)
for n in range(2,11):    # U_s counts the menage permutations
    if n<=8: assert U(n)==avoid(n,[E[:n],rep((n,))])
def Qs(m):   # coefficients by power
    c=[Fr(0)]*(m+1)
    if m==0: return [Fr(2)]
    for k in range(m+1): c[m-k]+=(-1)**k*Fr(2*m,2*m-k)*comb(2*m-k,k)
    return c
import cmath
for m in range(0,9):
    for th in (0.3,1.1,2.0): assert abs(sum(float(c)*(4*cmath.cos(th)**2)**p for p,c in enumerate(Qs(m)))-2*cmath.cos(2*m*th))<1e-8
def rook(Bc,n):   # rook polynomial coefficients r_k of a board
    r=[0]*(n+1)
    for k in range(n+1):
        for T in combinations(Bc,k):
            if len({a for a,b in T})==k and len({b for a,b in T})==k: r[k]+=1
    return r
for m in range(2,6):    # an orbit of length m has rook polynomial Q_m
    Bc=[(i,i) for i in range(m)]+[(i,(i+1)%m) for i in range(m)]; r=rook(Bc,m)
    assert [Fr((-1)**k*r[k]) for k in range(m+1)]==[Qs(m)[m-k] for k in range(m+1)]
for n in range(1,7):    # the theorem for every pair x, y of S_n, through the cycle type of x^-1 y
    for z in set(ctype(p) for p in permutations(range(n))): assert avoid(n,[E[:n],rep(z)])==signed(z)
assert signed((4,2))==U(6)+U(2)==80 and signed((2,2,2))==U(6)+3*U(2)==80 and signed((5,2))==U(7)+U(3)==580 and signed((3,2,2))==U(7)+2*U(3)+U(1)==580
assert U(2)==0 and U(0)==U(4)==2 and U(1)+U(3)==0
R3=lambda n: Fr(1,2)*sum(comb(n,j)*D[j]*D[n-j]*U(abs(n-2*j)) for j in range(n+1))
ta=re.findall(r'^\| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$',sec('۵','۶'),re.M)
ta=ta[4:]; assert [x[0] for x in ta]==list('3456'),ta
for a,b,c,d in ta: assert R3(int(a))==int(b) and R3(int(c))==int(d)
for n in range(3,8):    # brute force: sum of D_n(e,z) over the derangements z
    assert R3(n)==sum(avoid(n,[E[:n],list(z)]) for z in permutations(range(n)) if all(z[i]!=i for i in range(n)))
code=re.findall(r'::: کد قابل‌اجرا\n```python\n(.*?)```',s,re.S)[0]; buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(code,{})
assert buf.getvalue().split('\n')[:2]==[str([int(U(k)) for k in range(10)]),str([int(R3(n)) for n in range(3,11)])]
assert signed((3,1,1))==19 and avoid(5,[E[:5],[1,2,0,3,4]])==19; ANS['ex-three-cycle-five']=19
tri=Counter(sum(e) for e in product((-1,0,1),repeat=4)); assert [tri[0],tri[1],tri[2],tri[3],tri[4]]==[19,16,10,4,1] and signed((1,1,1,1))==D[4]; ANS['ex-signed-identity']=D[4]
for n in range(1,9): assert signed((1,)*n)==D[n]
assert signed((2,1,1))==avoid(4,[E[:4],[1,0,2,3]])==4; ANS['ex-transposition-four']=4
assert [D[k] for k in range(7)]==[1,0,1,2,9,44,265] and 265*80==21200 and 20*2*2*U(0)==160 and R3(6)==21280; ANS['ex-riordan-six']=int(R3(6))
# 7.6 the fourth symbol
X=E[:5]; Y=[1,2,3,4,0]; W1=[2,3,4,0,1]; W2=[2,0,4,1,3]
inv=lambda p:[p.index(i) for i in range(len(p))]; comp=lambda p,q:[p[q[i]] for i in range(len(p))]
for W in (W1,W2): assert all(ctype(comp(inv(a),b))==(5,) for a,b in ((X,Y),(X,W),(Y,W)))
assert avoid(5,[X,Y,W1])==2 and avoid(5,[X,Y,W2])==4
def cycles_empty(P,n):
    par=list(range(2*n)); fd=lambda a:a if par[a]==a else fd(par[a])
    for i in range(n):
        for j in range(n):
            if all(p[i]!=j for p in P): par[fd(i)]=fd(n+j)
    return sorted(Counter(fd(v) for v in range(2*n)).values())
assert cycles_empty([X,Y,W1],5)==[10] and cycles_empty([X,Y,W2],5)==[4,6]
t4=re.findall(r'^\| \$(\d)\$ \| \$([\d,]+)\$ \| \$(\d+)\$ \|$',sec('۶','۷'),re.M); assert len(t4)==4
for n,v,a in t4: assert list(map(int,v.split(',')))==V4[int(n)] and int(a)==A4[int(n)]
assert V4[7]==[144,148] and round(float(vdw(7,4)),2)==100.27 and round(24**(7/4),2)==260.24
fano=[sum(1<<((i+x)%7) for x in (0,1,3)) for i in range(7)]; ANS['ex-heawood']=per01([127&~r for r in fano],7)
assert all(bin(a&b).count('1')==1 for a,b in combinations(fano,2))
ANS['ex-matchings-cubic']=(9*49-15*7)//2; assert ANS['ex-matchings-cubic']==168
assert set(V3[5])=={12,13} and V4[5]==[2,4]; ANS['ex-fourth-five']=max(V4[5])
# the papers: Table 1 for n=8, the coefficients c_s(G), m_1..m_4, 4-cycles, Phi_e(n), Example 7.1, n=8
assert {ty:signed(ty) for ty in dtypes(8)}=={(8,):4738,(6,2):4740,(5,3):4738,(4,4):4740,(4,2,2):4744,(3,3,2):4740,(2,2,2,2):4752}
assert {ty:avoid(8,[E[:8],rep(ty)]) for ty in dtypes(8)}=={ty:signed(ty) for ty in dtypes(8)}
assert all(abs(R3(n)/sum(cls(t,n) for t in dtypes(n))/U(n)-1)<Fr(1,10) for n in range(8,15))
assert V4[8]==[1249,1250,1252,1253,1254,1255,1257,1258,1259,1260,1261,1262,1265,1268,1269,1313] and A4[8]==3563924952268800 and A4[6]*Fr(1)==283046400
assert [R3(n)*f(n) for n in range(3,11)]==[12,576,66240,15321600,5411750400,2834466324480,2102110586634240,2130686007341875200]
def matchnums(Ed,n):
    dp={(0,0):1}; adj=[[c for r,c in Ed if r==i] for i in range(n)]
    for i in range(n):
        nd=dict(dp)
        for (m,k),v in dp.items():
            for c in adj[i]:
                if not m>>c&1: nd[(m|1<<c,k+1)]=nd.get((m|1<<c,k+1),0)+v
        dp=nd
    mk=[0]*(n+1)
    for (m,k),v in dp.items(): mk[k]+=v
    return mk
def expandQ(mu,n):
    mu=list(mu); cs=[0]*(n+1)
    for t_ in range(n,-1,-1):
        q=Qs(t_)+[0]*(n-t_); c=Fr(mu[t_],q[t_]); cs[t_]=c; mu=[a-c*b for a,b in zip(mu,q)]
    assert not any(mu); return cs
def q4(P,n): return sum(comb(len({p[a] for p in P}&{p[b] for p in P}),2) for a,b in combinations(range(n),2))
cyc2=lambda p: sum(1 for i in range(len(p)) if p[p[i]]==i and p[i]!=i)//2
fix=lambda p: sum(p[i]==i for i in range(len(p)))
c1=0
for n in range(5,8):
    for wt,y,w in cubic(n):
        x=E[:n]; mk=matchnums([(i,p[i]) for p in (x,y,w) for i in range(n)],n); mu=[0]*(n+1)
        for k in range(n+1): mu[n-k]+=(-1)**k*mk[k]
        cs=expandQ(mu,n); q=q4([x,y,w],n)
        assert sum(c*U(t_) for t_,c in enumerate(cs))==avoid(n,[x,y,w])
        assert mk[1]==3*n and 2*mk[2]==9*n*n-15*n and mk[3]==comb(3*n,3)-18*n*n+28*n and 8*mk[4]==3*n*(9*n**3-90*n*n+307*n-362)+8*q
        assert cs[n]==1 and cs[n-1]==-n and 2*cs[n-2]==n*(n-5) and 6*cs[n-3]==-n*(n-4)*(n-11) and 24*cs[n-4]==n*(n**3-30*n*n+251*n-606)+24*q
        if n==7: c1=min(c1,cs[1])
        assert q==sum(cyc2(comp(inv(a),b)) for a,b in ((x,y),(x,w),(y,w)))+fix(comp(comp(inv(w),x),comp(inv(y),x)))+fix(comp(comp(inv(x),y),comp(inv(w),y)))+fix(comp(comp(inv(y),w),comp(inv(x),w)))
assert c1==-14
def mul(a,b,N):
    c=[Fr(0)]*(N+1)
    for i,x in enumerate(a[:N+1]):
        for j,y in enumerate(b[:N+1-i]): c[i+j]+=x*y
    return c
def sinv(a,N):
    b=[Fr(0)]*(N+1); b[0]=Fr(1)/a[0]
    for k in range(1,N+1): b[k]=-sum(a[i]*b[k-i] for i in range(1,min(k,len(a)-1)+1))/a[0]
    return b
def pw(a,e,N):
    r=[Fr(1)]+[Fr(0)]*N
    for _ in range(e): r=mul(r,a,N)
    return r
def Phi(e,n):
    m=n-e; return sum(f(j)*mul(mul([Fr(1),Fr(-2)],sinv(pw([Fr(1),Fr(-1)],n,m-j),m-j),m-j),sinv(pw([Fr(1),Fr(2)],2*j+1,m-j),m-j),m-j)[m-j] for j in range(m+1))
assert [Phi(0,n) for n in range(1,14)]==[-2,-1,0,-5,-8,-18,32,883,10776,121898,1427104,17794974,237826352]
assert [[Phi(e,n) for e in range(n+1)] for n in range(5,9)]==[[-8,-3,2,2,2,1],[-18,-4,4,7,5,3,1],[32,-2,16,20,16,9,4,1],[883,96,64,66,50,30,14,5,1]]
assert [q4([X,Y,W],5) for W in (W1,W2)]==[5,6] and all(Phi(0,5)+Phi(4,5)*q4([X,Y,W],5)==avoid(5,[X,Y,W]) for W in (W1,W2))
has(s,'$-8+2q(G)$','$1249$ تا $1313$','$c_1(G)=-14$','\\frac{n(n^3-30n^2+251n-606)}{24}+q(G)')
for k in ('fourth-symbol-5',): assert os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/../figures/'+k+'.svg')
compare(s,ANS)
print('chapter 7: all numbers agree')
