# recomputes the numbers and claims of chapters 2 to 10 with plain permutation groups
from math import gcd, lcm, factorial, comb
from itertools import permutations, product, combinations
from fractions import Fraction
mul=lambda a,b:tuple(a[i] for i in b)               # first b, then a
inv=lambda a:tuple(sorted(range(len(a)),key=a.__getitem__))
def gen(g):
    e=tuple(range(len(g[0]))); S={e}; F=[e]
    while F:
        F=[y for y in {mul(x,h) for x in F for h in g} if y not in S]; S|=set(F)
    return frozenset(S)
def order(a):
    e=tuple(range(len(a))); k,x=1,a
    while x!=e: x=mul(x,a); k+=1
    return k
def cyc(n,*cs):
    p=list(range(n+1))
    for c in cs:
        for i,x in enumerate(c): p[x]=c[(i+1)%len(c)]
    return tuple(p)
def subgroups(G):
    S={gen([a]) for a in G}; new=set(S)
    while new:
        new={gen(list(H)+[a]) for H in new for a in G if a not in H}-S; S|=new
    return S
def classes(G): 
    L=list(G); seen=set(); out=[]
    for a in L:
        if a not in seen:
            c={mul(mul(g,a),inv(g)) for g in L}; seen|=c; out.append(c)
    return out
normal=lambda H,G:all(mul(mul(g,h),inv(g)) in H for g in G for h in H)
sgn=lambda p:(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
S=lambda n:gen([cyc(n,(1,2)),cyc(n,tuple(range(1,n+1)))])
A=lambda n:frozenset(p for p in S(n) if sgn(p)==1)
D=lambda n:gen([tuple((i+1)%n for i in range(n)),tuple(-i%n for i in range(n))])
phi=lambda n:sum(gcd(i,n)==1 for i in range(1,n+1))
U=lambda n:[a for a in range(1,n) if gcd(a,n)==1]
mo=lambda a,n:next(k for k in range(1,n+1) if pow(a,k,n)==1)
def part(n,m=None):
    m=m or n
    return 1 if n==0 else sum(part(n-k,k) if n-k else 1 for k in range(1,min(n,m)+1))
def chk(c,*w): assert c,w
# 4
Z=lambda n:gen([tuple((i+1)%n for i in range(n))])
chk(len(subgroups(Z(12)))==6 and len(subgroups(Z(36)))==9 and len(subgroups(S(3)))==6)
chk(len(subgroups(gen([cyc(4,(1,2)),cyc(4,(3,4))])))==5); chk(gcd(gcd(30,42),70)==2 and (gcd(30,42),gcd(42,70),gcd(30,70))==(6,14,10))
rho=tuple((i+1)%4 for i in range(4)); s=tuple(-i%4 for i in range(4)); r2=mul(rho,rho)
chk(mul(s,rho)==mul(inv(rho),s)); chk([len(gen(x)) for x in ([rho],[r2,s],[rho,s])]==[4,4,8])
chk(phi(30)==8 and [a for a in range(30) if gcd(a,30)==1]==[1,7,11,13,17,19,23,29]); chk(all(sum(phi(d) for d in range(1,n+1) if n%d==0)==n for n in range(1,99)))
cycU=lambda n:[a for a in U(n) if mo(a,n)==phi(n)]
chk(not cycU(8) and not cycU(12) and 2 in cycU(9) and 3 in cycU(10) and 3 in cycU(14)); chk([pow(2,k,9) for k in range(1,7)]==[2,4,8,7,5,1] and [pow(3,k,14) for k in range(1,7)]==[3,9,13,11,5,1])
chk(lcm(12,30)==60 and lcm(16,36)//16==9 and next(x for x in range(1,101) if pow(2,x,101)==3)==69)
p=1000003; chk(all(p%d for d in range(2,1001)) and pow(pow(2,271828,p),314159,p)==pow(pow(2,314159,p),271828,p))
# 5
chk(mul(cyc(4,(1,2,3)),cyc(4,(3,4)))==cyc(4,(1,2,3,4)) and mul(cyc(4,(3,4)),cyc(4,(1,2,3)))==cyc(4,(1,2,4,3)))
x=cyc(5,(1,2)); 
for c in ((2,3),(3,4),(4,5)): x=mul(x,cyc(5,c))
chk(x==cyc(5,(1,2,3,4,5))); chk((0,4,1,7,2,5,3,6)==cyc(7,(1,4,2),(3,7,6))); chk((0,3,5,4,1,2,6)==cyc(6,(1,3,4),(2,5)))
chk(inv(cyc(7,(1,5,3,2),(4,6,7)))==cyc(7,(1,2,3,5),(4,7,6)))
chk(max(map(order,S(7)))==12); chk(sum(order(q)==2 for q in S(5))==25)
def maxlcm(n,m=2,l=1): return max([l]+[maxlcm(n-k,k,lcm(l,k)) for k in range(m,n+1)])
chk(maxlcm(7)==12 and maxlcm(10)==30); from collections import Counter
typ=lambda p:tuple(sorted(len(o) for o in {frozenset(orb(p,i)) for i in range(1,len(p))}))
def orb(p,i):
    o=[i]
    while p[o[-1]]!=i:o.append(p[o[-1]])
    return o
T=Counter(map(typ,S(4))); chk(T=={(1,1,1,1):1,(1,1,2):6,(1,3):8,(4,):6,(2,2):3},T); chk(Counter(map(typ,S(5)))[(1,1,3)]==20)
chk(abs(1-sum(1/k for k in range(51,101))-.3118)<.001)
chk(sgn(cyc(9,(1,2,3,4),(5,6,7),(8,9)))==1 and comb(10,2)==45 and comb(15,2)==105)
t=cyc(5,(1,4),(2,5,3)); chk(mul(mul(t,cyc(5,(1,2,3),(4,5))),inv(t))==cyc(5,(4,5,2),(1,3))); chk([t[i] for i in range(1,6)]==[4,5,2,1,3])
chk(mul(cyc(4,(1,2)),cyc(4,(2,3)))==cyc(4,(1,2,3))==mul(cyc(4,(1,3)),cyc(4,(1,2)))); chk(mul(cyc(4,(1,2,3)),cyc(4,(2,3,4)))==mul(cyc(4,(1,2)),cyc(4,(3,4))))
# 6
chk(sorted(map(len,subgroups(A(4))))==[1,2,2,2,3,3,3,3,4,12]); chk(pow(7,2026,100)==49 and mo(7,100)==4 and phi(100)==40 and pow(3,1000,17)==16 and mo(10,13)==6)
r=cyc(3,(1,2,3)); s1,s2,s3=cyc(3,(2,3)),cyc(3,(1,3)),cyc(3,(1,2)); rr=mul(r,r); e=mul(r,rr)
chk({mul(r,s1)}=={s3} and mul(rr,s1)==s2 and mul(s1,r)==s2 and mul(s1,s2)==r and mul(s2,s1)==rr and mul(mul(r,s1),inv(r))==s2 and mul(s1,mul(s1,e))==e)
chk(mul(s1,r)==s2 and mul(s2,s1)==rr)
# 7
G=D(4); chk(normal({inv(r2),mul(r2,r2)},G) and not normal({s,mul(s,s)},G)); H=gen([r2,s]); chk(normal(H,G) and normal(gen([s]),H)); chk(all(mul(a,a) in gen([r2]) for a in G))
V=gen([cyc(4,(1,2),(3,4)),cyc(4,(1,3),(2,4))]); chk(normal(V,S(4))); chk(mul(cyc(4,(1,2),(3,4)),cyc(4,(1,3),(2,4)))==cyc(4,(1,4),(2,3)))
chk(next(k for k in range(1,25) if 14*k%8==0)==4 and sum(60%d==0 for d in range(1,61))==12)
chk(sorted(len(H) for H in subgroups(S(3)) if normal(H,S(3)))==[1,3,6])
# 8
hom=lambda m,n:sum(m*c%n==0 for c in range(n)); chk(hom(12,18)==6 and hom(20,30)==10)
chk(max(map(order,S(4)))==4 and max(map(order,D(12)))==12 and len(D(12))==24)
M=lambda p:[m for m in product(range(p),repeat=4) if (m[0]*m[3]-m[1]*m[2])%p]
chk([len(M(q)) for q in (2,3,5)]==[6,48,480])
# 9
chk(lcm(6//gcd(6,4),15//gcd(15,10))==3); chk(sum(all(2*a%n==0 for a,n in zip(v,(2,2,4))) for v in product(range(2),range(2),range(4)))-1==7)
chk((part(3)*part(2),part(2)**2,part(5))==(6,4,7)); chk(23%3==2 and 23%5==3 and 23%7==2)
chk({(3*a+4*b)%12 for a in range(4) for b in range(3)}==set(range(12))); chk(gcd(gcd(9,6),12)==3)
D6=D(6); c3=mul(*[mul(tuple((i+1)%6 for i in range(6)),tuple((i+1)%6 for i in range(6)))]*1,tuple((i+1)%6 for i in range(6))); T6=frozenset(g for g in D6 if {g[0],g[2],g[4]}=={0,2,4}); chk(len(T6)==6 and c3 not in T6 and all(mul(c3,g)==mul(g,c3) for g in D6))
# 10
r8=tuple((i+1)%8 for i in range(8)); s8=tuple(-i%8 for i in range(8)); w=tuple(range(8))
for a in [r8]*3+[s8]+[r8]*5+[s8]+[r8]: w=mul(w,a)
q=tuple(range(8))
for _ in range(7): q=mul(q,r8)
chk(w==q); chk(sum(order(a)==2 for a in D(10))==11)
Q=gen([(1,2,3,0,5,6,7,4),(4,7,6,5,2,1,0,3)]); chk(len(Q)==8 and Counter(map(order,Q))=={1:1,2:1,4:6} and len(subgroups(Q))==6 and all(normal(H,Q) for H in subgroups(Q)))
chk(Counter(map(order,D(4)))[2]==5); chk(sorted(map(len,classes(D(4))))==sorted(map(len,classes(Q)))==[1,1,2,2,2])
chk(len(classes(S(5)))==7); A5=A(5); cl=sorted(map(len,classes(A5))); chk(cl==[1,12,12,15,20]); sums=sorted({1+sum(c) for k in range(1,4) for c in combinations(cl[1:],k)}); chk(sums==[13,16,21,25,28,33,36,40,45,48] and not any(60%v==0 for v in sums),sums)
SL=[m for m in M(3) if (m[0]*m[3]-m[1]*m[2])%3==1]; mm=lambda a,b:((a[0]*b[0]+a[1]*b[2])%3,(a[0]*b[1]+a[1]*b[3])%3,(a[2]*b[0]+a[3]*b[2])%3,(a[2]*b[1]+a[3]*b[3])%3)
I=(1,0,0,1); chk(len(SL)==24); o3=[m for m in SL if m!=I and mm(m,mm(m,m))==I]; chk(len(o3)==8 and set(o3)=={m for m in SL if m!=I and (m[0]+m[3])%3==2}); chk([m for m in SL if m!=I and mm(m,m)==I]==[(2,0,0,2)])
com=lambda a,b:mul(mul(a,b),mul(inv(a),inv(b))); chk(all(gen([com(a,b) for a in S(n) for b in S(n)])==A(n) for n in (3,4))); chk(com(cyc(3,(1,2)),cyc(3,(1,3)))==cyc(3,(1,2,3)))
chk(gen([com(a,b) for a in D(4) for b in D(4)])==gen([r2])); chk(Fraction(sum(mul(a,b)==mul(b,a) for a in D(4) for b in D(4)),64)==Fraction(5,8))
L5=list(S(5)); mv=lambda p:{i for i in range(6) if p[i]!=i}; n=0
for a in L5:
    for b in L5:
        if len(mv(a)&mv(b))==1: chk(typ(com(a,b))==(1,1,3)); x=(mv(a)&mv(b)).pop(); chk(com(a,b)==cyc(5,(x,inv(a)[x],b[x])) or com(a,b)==cyc(5,(x,a[x],b[x]))); n+=1; chk(com(a,b)==cyc(5,(x,a[x],b[x])),a,b)
print('ok: chapters 4 to 10,',n,'commutator pairs')
