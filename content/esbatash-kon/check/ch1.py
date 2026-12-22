# recomputes every number of chapter 1 (the magician's trick with overlapping boxes) by brute force and compares it with the text
import random,re
from itertools import combinations,product,permutations
from math import comb,factorial
from collections import Counter
from answers import chapter,compare,has
from magic import *
s=chapter('ch01.md'); ANS={}
# 1.1 the olympiad trick: disjoint nonempty boxes, sums across different pairs of boxes pairwise disjoint
def olympiad(n):
    c=0
    for w in product(range(3),repeat=n):
        B=[[i+1 for i in range(n) if w[i]==k] for k in range(3)]
        if not all(B): continue
        S=[{a+b for a in B[i] for b in B[j]} for i,j in ((0,1),(0,2),(1,2))]
        if all(not(S[p]&S[q]) for p,q in combinations(range(3),2)): c+=1
    return c
OL={n:olympiad(n) for n in range(3,11)}; assert OL[3]==6 and all(OL[n]==12 for n in range(4,11))
for n,v in OL.items(): has(s,f'| ${n}$ | ${v}$ |')
ANS['ex-olympiad-families']=OL[3]
# the two families for n=100: residues mod 3 and {1},{n},rest
def olympiad_ok(B):
    S=[{a+b for a in B[i] for b in B[j]} for i,j in ((0,1),(0,2),(1,2))]; return all(not(S[p]&S[q]) for p,q in combinations(range(3),2))
assert olympiad_ok([[x for x in range(1,101) if x%3==k] for k in range(3)]) and olympiad_ok([[1],[100],list(range(2,100))])
# the overlapping trick: T(n) for n<=100 by the search, the table with differences, the formula from n=13 on
TY={n:Counter() for n in list(range(4,41))+[100]}
TT=search(100,leaf=lambda C,n:TY[n].update([kind(C)]),levels=TY)
for n in range(13,101): assert TT[n]==T(n),n
assert all(TT[n]!=T(n) for n in range(1,13)) and TT[1]==0 and TT[2]==6 and T(1)<0 and T(2)<0
d1=lambda n:TT[n]-TT[n-1]; d2=lambda n:d1(n)-d1(n-1)
for n in range(3,19): has(s,f'| ${n}$ | ${TT[n]}$ | ${d1(n)}$ | ${d2(n)}$ |')
assert all(d2(n)==(78 if n%2 else 54) for n in range(15,101)) and d2(13)==d2(14)==66
has(s,'$3354$','$3366$','$T(100)=318306$','$T(40)=48126$')
ANS['ex-overlap-small']=TT[3]; assert TT[3]==3**3-3
ANS['ex-guess-program']=TT[40]
# the guessing: delta from the second differences, beta and gamma from n=15,16
assert 78-66==-4*(-3) and 33*15**2-117*15+9+3==TT[15] and 33*16**2-117*16+9-3==TT[16]
# 1.2 host sets: Theorems for r-1 and r-2 copies against a direct search for a perfect matching
def host_direct(U,D):
    r=len(U); H=set()
    for j in range(r):
        boxes=[i for i in range(r) if i!=j]
        if any(all(D[k] in U[boxes[p[k]]] for k in range(r-1)) for p in permutations(range(r-1))): H.add(j)
    return H
def host_r1(C,D):
    c=[k for k in range(len(C)) if set(D)<=set(C[k])]; return {c[0]} if c else set(range(len(C)))
def host_r2(lab,D,r):
    es=[lab[x] for x in D]; inter=set.intersection(*[set(e) for e in es])
    if all(e==es[0] for e in es): return set()
    if len(inter)==1: return inter
    heavy=[e for e in set(es) if es.count(e)==r-2]
    return set(heavy[0]) if heavy else set(range(r))
random.seed(5); trials=0
for r in (3,4,5):
    for _ in range(60):
        n=random.randint(r,8); w=[random.randrange(r) for _ in range(n)]
        C=[[x for x in range(1,n+1) if w[x-1]==k] for k in range(r)]; U=[set(range(1,n+1))-set(c) for c in C]
        for D in combinations(range(1,n+1),r-1): assert host_direct(U,D)==host_r1(C,D); trials+=1
for r in (4,5):
    E=list(combinations(range(r),2))
    for _ in range(60):
        n=random.randint(r,8); lab={x:random.choice(E) for x in range(1,n+1)}; U=[{x for x in lab if k not in lab[x]} for k in range(r)]
        for D in combinations(range(1,n+1),r-1): assert host_direct(U,D)==host_r2(lab,D,r); trials+=1
# the worked example: cards 1,2 miss boxes 1,2 and card 3 misses boxes 1,3 (r=4), host {1}; and the exercise: card 3 misses 3,4, host {1,2}
lab={1:(0,1),2:(0,1),3:(0,2)}; U=[{x for x in lab if k not in lab[x]} for k in range(4)]; assert host_direct(U,(1,2,3))=={0}
lab={1:(0,1),2:(0,1),3:(2,3)}; U=[{x for x in lab if k not in lab[x]} for k in range(4)]; assert host_direct(U,(1,2,3))=={0,1}
# the examples of 1.2
assert restricted({1,2,5})=={3,6,7} and restricted({1,2,5},3)=={8}
assert admissible([{1,2,3},{4,5},{6}]) and restricted({4,5})=={9} and not admissible([{1,4},{2,3},{5,6}])
# r=4 with three copies: the table, all admissible for n<=6, 144 failures for n=7, the trivial family
T4=search(10,r=4); assert T4[1:11]==[0,12,60,252,1020,4092,16236,63336,236928,840132]
assert all(T4[n]==4**n-4 for n in range(1,7)) and 4**7-4-T4[7]==144
ANS['ex-four-boxes-small']=T4[6]; ANS['ex-four-boxes-seven']=4**7-4-T4[7]
f7=Counter()
for w in product(range(4),repeat=7):
    C=[[i+1 for i in range(7) if w[i]==k] for k in range(4)]
    if all(len(c)<7 for c in C) and not admissible(C,3): f7[tuple(sorted(map(len,C),reverse=True))]+=1
assert f7=={(4,3,0,0):72,(3,3,1,0):72}
def triv(n,r=4):
    t=0
    for z in product(range(n+1),repeat=r):
        if sum(z)==n and max(z)<n and sum(1 for x in z if x<=r-2)>=r-1:
            m=factorial(n)
            for x in z: m//=factorial(x)
            t+=m
    return t
TV={n:triv(n) for n in range(4,11)}
for n in range(4,11): has(s,f'| ${n}$ | ${T4[n]}$ | ${TV[n]}$ |')
poly=lambda n:4*(sum(factorial(n)//(factorial(i)*factorial(j)*factorial(k)*factorial(n-i-j-k)) for i in range(3) for j in range(3) for k in range(3))-1)
assert all(poly(n)==triv(n) for n in range(9,14)); ANS['ex-four-lower']=TV[9]
# leading coefficient 1/2: the degree-6 part of poly is 4*n^6/8
assert abs(poly(2000)/2000**6-0.5)<0.01
# 1.3 words: the step lemma example, the four forms, cuts and transposed cuts
assert not admissible([{1,2,5,6},{3,4},set()]) and 2+5==3+4
def two_class(S):
    """unordered partitions of S into two classes with at least two elements and disjoint restricted sumsets (class P holds min S)"""
    S=sorted(S); out=[]
    def go(i,P,Q,SP,SQ):
        if i==len(S):
            if len(P)>=2 and len(Q)>=2: out.append((tuple(P),tuple(Q)))
            return
        x=S[i]
        for side in (0,1):
            if i==0 and side==1: continue
            A,B,SA,SB=(P,Q,SP,SQ) if side==0 else (Q,P,SQ,SP)
            new={x+y for y in A}
            if new&SB: continue
            A.append(x); go(i+1,*( (P,Q,SP|new,SQ) if side==0 else (P,Q,SP,SQ|new) )); A.pop()
    go(0,[],[],set(),set()); return out
def cuts(S):
    e=sorted(S); N=len(e); out=set()
    for k in range(2,N-1): out.add((tuple(e[:k]),tuple(e[k:])))
    for k in range(2,N-1):
        P=e[:k-1]+[e[k]]; Q=[e[k-1]]+e[k+1:]
        if len(P)>=2 and len(Q)>=2: out.add((tuple(sorted(P)),tuple(sorted(Q))))
    return out
for N in range(4,17):
    got=set(two_class(range(1,N+1))); assert got==cuts(range(1,N+1)) and len(got)==2*(N-3)
assert set(two_class(range(1,6)))=={((1,2),(3,4,5)),((1,2,3),(4,5)),((1,3),(2,4,5)),((1,2,4),(3,5))}
ANS['ex-interval-eight']=len(two_class(range(1,9)))
def word(P,N): return ''.join('X' if x in P else 'Y' for x in range(1,N+1))
W8={word(P,8) for P,Q in two_class(range(1,9))}; assert W8=={'XXYYYYYY','XXXYYYYY','XXXXYYYY','XXXXXYYY','XXXXXXYY','XYXYYYYY','XXYXYYYY','XXXYXYYY','XXXXYXYY','XXXXXYXY'}
# the hole theorem for 10<=m<=30, every s, and the total 2m-4 of exceptions
def exceptions(m,s):
    E=[]
    if 2<=s<=m-3: E.append(set(range(1,s))|{s+3})
    if 4<=s<=m-1: E.append(set(range(1,s))-{s-3})
    if s==4: E.append({1,5})
    if s==m-3: E.append(set(range(1,m+1))-{s}-{m-4,m})
    if s==5: E.append(set(range(1,m+1))-{s}-{2,4})
    if s==m-4: E.append(set(range(1,m+1))-{s}-{m-3,m-1})
    return E
for m in range(10,31):
    tot=0
    for s0 in range(1,m+1):
        S=[x for x in range(1,m+1) if x!=s0]; got=set(two_class(S)); cu=cuts(S)
        norm=lambda P:tuple(sorted(P)) if min(S) in P else tuple(sorted(set(S)-set(P)))
        ex={(norm(P),tuple(sorted(set(S)-set(norm(P))))) for P in exceptions(m,s0)}
        assert got==cu|ex and not(cu&ex) and len(ex)==len(exceptions(m,s0)),(m,s0); tot+=len(ex)
        if 2<=s0<=m-1: assert len(got)==2*(m-1)-6+len(ex)
    assert tot==2*m-4
P={1,2,3,7}; Q=set(range(1,11))-{4}-P; assert ((1,2,3,7),tuple(sorted(Q))) in two_class([x for x in range(1,11) if x!=4])
assert max(restricted(P))==10 and restricted(Q)=={11}|set(range(13,20)) and [(a,12-a) for a in range(1,6) if 12-a<=10]==[(2,10),(3,9),(4,8),(5,7)]
# 1.3 and 1.4 the five types: for 14<=n<=40 and n=100, and the small cases of type B
form=lambda n:{'A':3*n*(n+1),'B':12*(n*n-2*n-5),'C2':180,'C1':6*(n*n+10*n-105),'C0':12*n*n-156*n+516+6*(n%2)}
for N in list(range(14,41))+[100]: assert dict(TY[N])==form(N),N
assert all(TY[n]['A']==form(n)['A'] for n in range(4,41)); ANS['ex-type-a-ten']=TY[10]['A']
B=[TY[n]['B'] for n in range(4,10)]; assert B==[12,96,228,378,516,696] and [form(n)['B'] for n in range(4,10)]==[36,120,228,360,516,696]
ANS['ex-type-b-small']=sum(1 for n in range(4,10) if TY[n]['B']==form(n)['B'])
has(s,*[f'${x}$' for x in (30300,117540,65370,104916)])
assert [form(100)[t] for t in ('A','B','C2','C1','C0')]==[30300,117540,180,65370,104916]
# type C2: the thirteen pairs of pairs with sums at most 8, and 13+13+4=30
def c2ok(a,n):
    (p,q)=a; R=set(range(1,n+1))-set(p)-set(q); return sum(p)!=sum(q) and sum(p) not in restricted(R) and sum(q) not in restricted(R)
pairs=[(p,q) for p,q in combinations(list(combinations(range(1,8),2)),2) if not set(p)&set(q) and sum(p)<=8 and sum(q)<=8]
good=sorted(tuple(sorted((p,q))) for p,q in pairs if c2ok((p,q),20))
assert good==sorted(tuple(sorted((p,q))) for p,q in pairs if c2ok((p,q),14)) and len(good)==13
txt=''.join(re.findall(r'سیزده جفت جفت این اثبات عبارت‌اند از:\n\$\$(.*?)\$\$',s,re.S))
listed=sorted(tuple(sorted(((int(a),int(b)),(int(c),int(d))))) for a,b,c,d in re.findall(r'\\\{(\d+),(\d+)\\\}\\\{(\d+),(\d+)\\\}',txt))
assert listed==good,(listed,good)
for n in (14,20):
    mixed=[(p,q) for p in combinations(range(1,n+1),2) for q in combinations(range(1,n+1),2) if p<q and not set(p)&set(q) and sum(p)<=8 and sum(q)>=2*n-6 and c2ok((p,q),n)]
    assert sorted((sum(p),sum(q)) for p,q in mixed)==[(3,2*n-2),(3,2*n-1),(4,2*n-2),(4,2*n-1)]
# type C1: N_sigma(n) for 14<=n<=24
def c1_sigma(N):
    K=Counter()
    def leaf(C,n):
        if kind(C)=='C1':
            two=[c for c in C if len(c)==2][0]; K[sum(two)]+=1
    search(N,leaf=leaf); return {k:v//6 for k,v in K.items()}
for N in range(14,25):
    Ns=c1_sigma(N)
    for sg in range(3,2*N):
        exp=(lambda g:2*N-14 if g in (3,4) else {5:0,6:3,7:2,8:5,9:10}.get(g,g))(sg if sg<=N+1 else 2*N+2-sg)
        assert Ns.get(sg,0)==exp,(N,sg)
    assert sum(Ns.values())==N*N+10*N-105
# type C0 and the block words
for N in range(14,41): assert TY[N]['C0']==6*(2*(N-7)*(N-8)+4*N-26+N%2)
def block_words(n):
    out=[]
    for p in range(3,n-2):
        for q in range(p+3,n-2):
            for t1,t2 in product((0,1),repeat=2):
                w=['A']*p+['B']*(q-p)+['C']*(n-q)
                if t1: w[p-1],w[p]=w[p],w[p-1]
                if t2: w[q-1],w[q]=w[q],w[q-1]
                out.append(''.join(w))
    return out
for n in range(12,25):
    bw=block_words(n); assert len(set(bw))==len(bw)==2*(n-7)*(n-8)==4*comb(n-7,2)
    assert all(admissible([[i+1 for i in range(n) if w[i]==L] for L in 'ABC']) and all(w.count(L)>=3 for L in 'ABC') for w in bw)
ANS['ex-block-twelve']=len(block_words(12)); assert 'AABABCBCCCCC' in block_words(12)
A,B_,C_={1,2,3,5},{4,6,7,8},set(range(9,13)); assert max(restricted(A))==8 and min(restricted(B_))==10 and max(restricted(B_))==15 and min(restricted(C_))==19
assert block_words(12).count('AAABABBBCCCC')==1
assert admissible([{1,2,4},{3,5,7},{6,8,9,10,11,12}])
for n in range(9,101): assert admissible([[x for x in range(1,n+1) if x%3==k] for k in range(3)])
for r in range(3,7):
    for n in range(r,3*r+3): assert admissible([[x for x in range(1,n+1) if x%r==k] for k in range(r)],r-1)
# the four C2 partitions of the exercise for n=14
assert all(c2ok((p,q),14) for p in ((1,2),(1,3)) for q in ((13,14),(12,14)))
# T(101) and the five contributions
ANS['ex-n-hundred']=T(101); assert T(101)==324828==sum(form(101).values())
assert [form(101)[t] for t in ('A','B','C2','C1','C0')]==[30906,119928,180,66636,107178]
# the restricted sumset lower bound 2k-3 with equality for progressions (small sets)
for k in range(2,7):
    for Z in combinations(range(1,12),k): assert len(restricted(Z))>=2*k-3
    assert len(restricted(range(1,k+1)))==2*k-3
compare(s,ANS)
print('chapter 1: all numbers agree;',trials,'host sets compared; T(n) searched up to 100')
