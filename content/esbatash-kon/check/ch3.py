# recomputes every number of chapter 3 (Langford sequences of posets) by exhaustive search and compares it with the text
from math import comb
from answers import chapter,compare,has
from langpos import *
s=chapter('ch03.md'); ANS={}
def L(P,**kw): return fast(list(range(len(P))),dvals(P),comp_matrix(P),**kw)
def spider(*legs):
    n=sum(legs)+1; rel=[]; v=1
    for l in legs:
        for i in range(l): rel.append((v+i,v+i+1) if i<l-1 else (v+i,0))
        v+=l
    return poset(n,rel)
import time; T0=time.time()
# 3.1 classical Langford sequences n<=11 (the chapter's program agrees with the bitmask search for n<=9)
CH=[L(chain(n),count=True) for n in range(1,12)]; assert CH==[0,0,2,2,0,0,52,300,0,0,35584]
for n in range(1,7): has(s,f'| ${n}$ | ${CH[n-1]}$ | ${n+6}$ | '+(f'${CH[n+5]}$' if n<6 else '?')+' |')
def langford(n):
    w=[0]*(2*n)
    def fill(used):
        if 0 not in w: return 1
        i=w.index(0); t=0
        for k in range(1,n+1):
            j=i+k+1
            if k not in used and j<2*n and w[j]==0: w[i]=w[j]=k; t+=fill(used|{k}); w[i]=w[j]=0
        return t
    return fill(frozenset())
assert [langford(n) for n in range(1,10)]==CH[:9]
ANS['ex-chain-seven']=CH[6]; assert CH[6]//2==26
# the example D(54): divisors as exponent pairs (2^i 3^j)
E,D54=product_chains(2,4); val=[2**i*3**j for i,j in E]; ix={v:k for k,v in enumerate(val)}
w=[ix[v] for v in [3,6,18,3,2,54,6,2,9,18,27,1,9,1,54,27]]; assert is_lang(w,dvals(D54),comp_matrix(D54))
assert [val[x] for x in w[3:9]]==[3,2,54,6,2,9] and w.index(ix[27])==10 and [val[x] for x in w[11:15]]==[1,9,1,54]
ANS['ex-tau-sum']=sum(dvals(D54)); assert ANS['ex-tau-sum']==comb(3,2)*comb(5,2)
# Catalan multisets
for n in range(1,8): assert len({tuple(sorted(dvals(list(P)))) for P in natural_posets(n)})==comb(2*n,n)//(n+1)
ANS['ex-naive-catalan']=14
# spiders: the table and the theorem for p<=q<=8
for p in range(1,7):
    qs=[q for q in range(p,9) if L(spider(p,q)) is not None]
    assert qs==[q for q in range(p,9) if ((p%4) in (0,1))!=((q%4) in (0,1))]
    has(s,f'| ${p}$ | ${",".join(map(str,qs))}$ |')
assert not parity_ok(spider(1,1))
# 3.2 the example after the Hall-type theorem, the standard example S_3, the small table
P5=poset(5,[(0,4),(1,4),(2,3),(3,4)])
assert parity_ok(P5) and packing_ok(P5) and max_ok(P5) and not hall_ok(P5) and L(P5) is None
d5=dvals(P5); c5=comp_matrix(P5); assert not lhd(2,3,P5,d5,c5) and d5[:4]==[1,1,1,2]
ANS['ex-hall-rhs']=2
S3=poset(6,[(i,3+j) for i in range(3) for j in range(3) if i!=j]); assert not packing_ok(S3) and 3*(3+2)==15
SMALL={}
for n in range(3,8):
    C=[P for P in posets_up_to_iso(n) if connected(P)]; par=[P for P in C if parity_ok(P)]
    SMALL[n]=(len(C),len(par),sum(packing_ok(P) and max_ok(P) for P in par),sum(hall_ok(P) for P in par),[P for P in par if L(P) is not None])
    has(s,f'| ${n}$ | ${len(C)}$ | ${len(par)}$ | ${len(SMALL[n][4])}$ |')
assert [SMALL[n][2] for n in range(3,8)]==[1,2,7,35,229] and [SMALL[n][3] for n in range(3,8)]==[1,2,6,23,132]
has(s,'$1,2,7,35,229$','$1,2,6,23,132$')
five=[P for P in posets_up_to_iso(5) if connected(P) and parity_ok(P) and hall_ok(P) and L(P) is None]
assert sorted(map(tuple,five))==sorted([(1,3,5,15,31),(1,3,7,11,31)])
W32=poset(6,[(i,j) for i in range(2) for j in range(2,4)]+[(i,j) for i in range(2,4) for j in range(4,6)]); assert dvals(W32)[4]==5 and not packing_ok(W32)
ANS['ex-weak-order']=2*7; ANS['ex-min-count']=6
# 3.3 Simpson for defect 5, lengths 9..13; S(1,2)+C_k for k<=8; trees n<=10; holes in chains k<=8; S(2,4); S(1,1,3)
for k in range(9,14):
    D=chain(k); dd={x:x+4 for x in range(k)}
    assert (fast(list(range(k)),dd,comp_matrix(D)) is not None)==(k%4 in (0,1))
for k in range(1,9):
    n=4+k; P=poset(n,[(1,2),(2,0),(3,0),(0,4)]+[(3+i,4+i) for i in range(1,k)])
    assert parity_ok(P)==(k%4 in (0,3))
    if parity_ok(P): assert L(P) is not None
assert sum(dvals(spider(1,2)))==8 and 2*4+3==11; ANS['ex-ordinal-parity']=len([k for k in range(1,13) if k%4 in (0,3)])
TR={}
for n in range(3,11):
    par=dn=up=0
    for p in rooted_trees(n):
        Dn=tree_poset(p,True); Up=tree_poset(p,False)
        if not parity_ok(Dn): continue
        par+=1; dn+=L(Dn) is not None; ul=L(Up) is not None; up+=ul
        if ul: assert sum(1 for v in range(n) if v not in p)<=2   # chains and trees with two leaves
    has(s,f'| ${n}$ | ${par}$ | ${dn}$ | ${up}$ |')
for k in range(1,9):
    D=chain(k); H=[h+1 for h in range(2*k+1) if fast(list(range(k)),dvals(D),comp_matrix(D),length=2*k+1,hole=h) is not None]
    assert H==[h for h in range(1,2*k+2) if (h%2==1 and k%4 in (0,3)) or (h%2==0 and k%4 in (1,2))]
    if k==3: ANS['ex-hole-three']=len(H)
D2=chain(2); assert fast([0,1],dvals(D2),comp_matrix(D2),length=5,hole=1,count=True)==1
S24=spider(2,4); ANS['ex-spider-count']=L(S24,count=True)
S113=spider(1,1,3); assert parity_ok(S113) and hall_ok(S113) and L(S113) is None
# 3.4 divisor lattices: the exceptional cases, the antichain weights, the coatoms of 30, p^aq^2 for a=3,4
for ms in [(3,2),(3,3),(4,4)]:
    E,D=product_chains(*ms); assert L(D) is None
E,D=product_chains(4,4); assert hall_ok(D) and packing_ok(D) and max_ok(D) and parity_ok(D)
tau=lambda i,j:(i+1)*(j+1)
assert sum(tau(i,j)+2 for i,j in [(3,3),(4,2),(5,1)])==49 and 2*6*4==48
assert sum(tau(6-j,2+j)+2 for j in range(5))==125 and 2*49==98
for A in range(2,9):
    for B in range(2,9):
        for C in range(2,9): assert A*B+B*C+C*A-A*B*C-6<0
for B in range(4,40):
    for A in range(B,60):
        ex=sum((A-j)*(j+1) for j in range(B))+2*B-2*A*B
        assert 6*ex==B*(3*A*(B-3)-2*(B*B-1)+12)
        if B>=8 or A>{4:6,5:6,6:6,7:7}.get(B,0): assert ex>0
ANS['ex-coatoms-30']=3*(4+2)
for ms in [(4,3),(5,3)]:
    E,D=product_chains(*ms); assert L(D) is not None
# the t-block construction for every admissible m<=200, and the full sequences of D(p^aq) for m=4,7,8,11,12,15,16
def tblock(m):
    e=lambda k:[0,2,-4,-2][k%4]; pos={}
    if m%4==0:
        c=m+4
        for k in range(1,m+1): pos[('t',k)]=(c+e(k)-k,c+e(k)+k+1)
        pos[('b',3)]=(1,5); pos[('b',1)]=(m+2,m+4); pos[('b',2)]=(2*m+3,2*m+6)
    else:
        c=m+2
        for k in range(1,m-2): pos[('t',k)]=(c+e(k)-k,c+e(k)+k+1)
        pos.update({('t',m-2):(1,2*m-2),('t',m):(2,2*m+3),('t',m-1):(6,2*m+5),('b',1):(m,m+2),('b',2):(2*m+1,2*m+4),('b',3):(2*m+2,2*m+6)})
    w=[None]*(2*m+6)
    for x,(i,j) in pos.items(): assert w[i-1] is None and w[j-1] is None; w[i-1]=w[j-1]=x
    return w
def pq_check(m,w):
    d=lambda x:x[1]*(2 if x[0]=='t' else 1); le=lambda x,y:x==y or (x[0]=='b' and (y[0]=='t' and x[1]<=y[1] or y[0]=='b' and x[1]<y[1])) or (x[0]=='t'==y[0] and x[1]<y[1])
    P={}
    for k,x in enumerate(w): P.setdefault(x,[]).append(k)
    for x,(i,j) in P.items():
        assert j-i-1==d(x) and all(le(x,w[k]) or le(w[k],x) for k in range(i+1,j)),(m,x)
for m in range(7,201):
    if m%4 in (0,3) and m>=7 and not (m==4): pq_check(m,tblock(m))
assert len(tblock(8))==22; ANS['ex-t-block-eight']=22
def full_pq(m):
    if m>=12:
        k=m-3; D=chain(k); dd={x:x+4 for x in range(k)}; w1=fast(list(range(k)),dd,comp_matrix(D))
        return [('b',x+4) for x in w1]+tblock(m)
    return [('t',int(x[:-1])) if "'" in x else ('b',int(x)) for x in PAPER[m].split()]
PAPER={7:"7 5 6 2 7' 4 2 5 7 6 4 3 5' 6' 3' 3 4' 2' 1 7' 1 3' 2' 5' 1' 4' 6' 1'",
8:"8 6 7 2 8' 5 2 4 6 8 7 5 4 3 7' 6' 4' 3 1 5' 1 8' 2' 1' 3' 4' 1' 2' 6' 7' 5' 3'",
11:"11 9 10 6 4 8 1 7 1 4 6 9 11 10 8 7 5 3 11' 10' 8' 3 5 9' 3' 4' 6' 5' 7' 2 2' 3' 2 1' 4' 2' 1' 8' 5' 6' 10' 11' 9' 7'"}
for m in (7,8,11,12,15,16): pq_check(m,full_pq(m))
PAPER[4]="4 2 3 4' 2 4 3 1' 3' 2' 1' 1 4' 1 2' 3'"; pq_check(4,full_pq(4))
ANS['ex-zones-five']=7+10+11
# 3.5 the twins and D(324)
names='abcdefg'; I={c:k for k,c in enumerate(names)}
base=[('b','c'),('c','g'),('e','f'),('f','g'),('d','e')]
P=poset(7,[(I[x],I[y]) for x,y in base+[('a','e'),('b','d')]]); Q=poset(7,[(I[x],I[y]) for x,y in base+[('a','d'),('b','e')]])
assert dvals(P)==dvals(Q)==[1,1,2,2,4,5,7] and canon(P)!=canon(Q)
def allseq(P):
    out=[]; n=len(P); d=dvals(P); c=comp_matrix(P)
    def rec(w,used,pl):
        if None not in w: out.append(''.join(names[x] for x in w)); return
        i=w.index(None)
        for x in range(n):
            j=i+d[x]+1
            if x in used or j>=2*n or w[j] is not None or any(not c[x][y] and not (jy<i or iy>j) for y,iy,jy in pl): continue
            w[i]=w[j]=x; rec(w,used|{x},pl+[(x,i,j)]); w[i]=w[j]=None
    rec([None]*(2*n),frozenset(),[]); return sorted(out)
SQ=['bcbgceafadegdf','cgbcbdefdgaeaf','cgbcbfaeagdfed']; SQ=sorted(SQ+[x[::-1] for x in SQ])
assert allseq(P)==allseq(Q)==SQ
E,D=product_chains(3,5); val=[2**i*3**j for i,j in E]; ix={v:k for k,v in enumerate(val)}
assert L(D,count=True)==2
w324=[ix[v] for v in [162,81,3,324,27,3,9,81,54,27,9,162,108,2,18,6,2,54,36,324,6,18,12,4,1,108,1,4,36,12]]
assert is_lang(w324,dvals(D),comp_matrix(D))
# 4 above 3 instead of 2: change the cover 2|4 into 3|4 and close
covers=[(ix[a],ix[b]) for a in val for b in val if b%a==0 and a!=b and any(b==a*p for p in (2,3))]
alt=[c for c in covers if c!=(ix[2],ix[4])]+[(ix[3],ix[4])]; A=poset(15,alt)
assert dvals(A)==dvals(D) and is_lang(w324,dvals(A),comp_matrix(A)) and canon(A)!=canon(D) and L(A,count=True)==2
for x,y in [(54,1),(108,3),(324,2)]: pass
E,D108=product_chains(3,4); assert L(D108,count=True)==10 and L(D54,count=True)==12
ANS['ex-skolem-four']=fast(list(range(4)),[x-1 for x in dvals(chain(4))],comp_matrix(chain(4)),count=True)
assert [fast(list(range(n)),[x-1 for x in dvals(chain(n))],comp_matrix(chain(n)),count=True) for n in (5,6,7)]==[10,0,0]
assert is_lang([0,0,3,1,2,1,3,2],[x-1 for x in dvals(chain(4))],comp_matrix(chain(4)))
compare(s,ANS); print('chapter 3 ok:',len(ANS),'numeric answers')
