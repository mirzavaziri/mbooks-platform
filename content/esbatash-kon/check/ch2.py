# recomputes every number of chapter 2 (one lie and a list of k guesses) by direct search and compares it with the text
import math,re
from itertools import combinations,product
from answers import chapter,compare,has
from lie import *
s=chapter('ch02.md'); ANS={}
# 2.1 the table N<=16, k=1,2,3 by the search of the chapter's program (sizes) and on sets for N<=7
W={k:win_sizes(k,R=15,amax=1100) for k in range(1,7)}
Q={k:[q_game(N,k,W[k]) for N in range(1,17)] for k in (1,2,3)}
for N in range(1,17): has(s,f'| ${N}$ | ${Q[1][N-1]}$ | ${Q[2][N-1]}$ | ${Q[3][N-1]}$ |')
for k in (1,2,3):
    for N in range(1,8): assert exact_sets(N,k)==Q[k][N-1],(N,k)
# the guess N(q+1)<=k2^q fails within the table exactly for k=1 and N=3,5,9
assert [(k,N) for k in (1,2,3) for N in range(1,17) if q_volume(N,k)!=Q[k][N-1]]==[(1,3),(1,5),(1,9)]
assert [q_game(100,k,W[k]) for k in (1,2,3,4)]==[11,9,9,8] and [math.ceil(math.log2(100/k)) for k in (1,2,3,4)]==[7,6,6,5]
ANS['ex-no-lie']=math.ceil(math.log2(1000/3)); ANS['ex-two-cards']=Q[1][1]; ANS['ex-hundred-two']=q_game(100,2,W[2])
assert q_volume(100,1)==11 and 100*11>2**10 and 100*12<=2**11
# 2.2 weights, the volume bound for N=100, the example (4,12), the lemma of worthless questions (k=1: the overpayment stays N-1 for two questions)
assert 4*5+12==32 and q_volume(100,2)==9 and q_volume(3,1)==4 and q_game(3,1,W[1])==5
ANS['ex-weight']=5*5+3; assert P(5,3,4,2) and W[2](5,3,4)
ANS['ex-volume-1024']=q_volume(1024,1)
for N in range(2,8):
    v=overpay_sets(N,1); assert v((1<<N)-1,0,0)==v((1<<N)-1,0,1)==v((1<<N)-1,0,2)==N-1
# 2.3 the theorem on winnable states against the direct search, k<=6, r<=13, a0<=600
for k in range(1,7):
    A=cap(k,13,600)
    for r in range(14):
        for a0 in range(601):
            s0=k*2**r-a0*(r+1); want=s0 if (a0%2==0 or s0>=r-1) else -1
            if want<0: want=-1
            assert A[r][a0]==want,(k,r,a0)
for k in range(1,7):
    for N in range(1,1001): assert q_game(N,k,W[k])==q_formula(N,k)
assert not P(3,0,4,1) and 3*5==15
# the rule: from every winnable state both children are winnable (k<=4, r<=10, a0<=120)
for k in range(1,5):
    for r in range(1,11):
        for a0 in range(121):
            for a1 in range(0,200,7):
                if a0+a1<=k or not W[k](a0,a1,r): continue
                x0,y0=(a0+1)//2,a0//2; SY=k*2**(r-1)-x0*r; SN=k*2**(r-1)-y0*r
                lo,hi=max(0,a1+x0-SN),min(a1,SY-y0); assert lo<=hi
                for x1 in (lo,hi): assert W[k](x0,x1+y0,r-1) and W[k](y0,a1-x1+x0,r-1)
# the spine of the figure
assert (100*10,2*2**9)==(1000,1024)
# the exceptions N<=1000, the corollary, the Fermat quotients
EXC={k:[N for N in range(1,1001) if q_game(N,k,W[k])>q_volume(N,k)] for k in range(1,7)}
for k,L in EXC.items(): has(s,'| $%d$ | $%s$ |'%(k,', '.join(map(str,L))))
for k in range(1,7):
    C=[]
    for q in range(2,40):
        a=0
        while (q+1)%2**(a+1)==0: a+=1
        b=(q+1)>>a; rho=(k*2**(q-a))%b
        if rho%2 and 2**a*rho<=q-2: C.append((k*2**(q-a)-rho)//b)
    assert [N for N in C if N<=1000]==EXC[k],k
    assert all(M(k,q,W[k])==k*2**q//(q+1)-(1 if (k*2**q//(q+1)) in C else 0) for q in range(2,12))
assert [(2**(p-1)-1)//p for p in (5,7,11,13,17)]==[3,9,93,315,3855] and all((2**(p-1)-1)%p==0 for p in (5,7,11,13,17))
assert 21 in EXC[4] and q_volume(21,4)==5 and q_game(21,4,W[4])==6; ANS['ex-parity-21']=6
ANS['ex-fermat-13']=(2**12-1)//13; assert 315 in EXC[1]
# the cube: q_k(2^n)=n+r for k<2n, N=1024 needs 14, a shortened Hamming code of length 14 (14 distinct nonzero columns)
for n in range(1,11):
    for k in range(1,2*n):
        r=0
        while k*2**r<n+r+1: r+=1
        assert q_formula(2**n,k)==n+r and (k>6 or q_game(2**n,k,W[k])==n+r)
assert q_game(1024,1,W[1])==14 and len({c for c in range(1,16)})>=14
ANS['ex-cube-64']=q_game(64,2,W[2])
assert q_game(9,2,W[2])==5 and q_game(5,1,W[1])==6
# the rule example: (100,0), k=2, r=9
assert 2*2**8-50*9==62 and 50*9+50==500; ANS['ex-rule-step']=500
# 2.4 the table of M_k(q), the overpayment against a search on sets, the examples
MM={k:[M(k,q,W[k]) for q in range(13)] for k in (1,2,3)}
for q in range(13): has(s,f'| ${q}$ | ${MM[1][q]}$ | ${MM[2][q]}$ | ${MM[3][q]}$ |')
for k in (1,2):
    for N in range(2,9):
        v=overpay_sets(N,k)
        for q in range(6): assert v((1<<N)-1,0,q)==math.ceil(N/M(k,q,W[k]))-1,(N,k,q)
assert math.ceil(8*3/4)-1==5 and overpay_sets(8,1)((1<<8)-1,0,2)==7
assert [math.ceil(1024/M(k,10,W[k]))-1 for k in (1,2,3)]==[11,5,3]
ANS['ex-overpay-100']=math.ceil(100/M(1,8,W[1]))-1; ANS['ex-overpay-nolie']=math.ceil(100/(2*2**4))-1
assert math.ceil(100/M(2,4,W[2]))-1==16
# interval questions: a search over interval strategies, N<=8, k<=3
for k in (1,2,3):
    for N in range(1,9): assert exact_sets(N,k,intervals=True)==q_formula(N,k)
# threshold questions: the direct search of all thresholds, and the paper's recursion of debts
R1=thr_cap(1,11,150); R2=thr_cap(2,9,100)
T1=[Mthr(1,q,R1) for q in range(12)]; T2=[Mthr(2,q,R2) for q in range(10)]
for q in range(5,12): has(s,f'| ${q}$ | ${MM[1][q]}$ | ${T1[q]}$ | '+(f'${T2[q]}$' if q<10 else '?')+' |')
D=delta_rec(1,10,800)
for q in range(1,11):
    for l in range(30):
        for f in range(1,30):
            if f+l<=1: continue
            r=R1[q][l][f]
            assert (r<0 and f*(q+1)+D(f,l)>2**q) or (r>=0 and f*(q+1)+r+D(f,l)<=2**q<f*(q+1)+r+1+D(f,l)),(q,l,f)
Z=sorted({2*n-bin(n).count('1') for n in range(1000)})
assert all(D(1,l)==min(z for z in Z if z>=l) for l in range(701))
assert Z[:10]==[0,1,3,4,7,8,10,11,15,16] and D(1,5)==7; ANS['ex-mersenne-20']=D(1,20)
nu=lambda m:(m&-m).bit_length()-1
Z2=sorted({8*m-2*bin(m).count('1') for m in range(200)}|{8*m-2*bin(m).count('1')+nu(m+1)+3 for m in range(200)})
assert all(D(2,l)==min(z for z in Z2 if z>=l) for l in range(400))
# for k=1 and N<=60: one more threshold question exactly for 8, 13..16, 23..28, 41..50
qthr=lambda N:min(q for q in range(12) if T1[q]>=N)
assert [N for N in range(1,61) if qthr(N)!=q_formula(N,1)]==[8]+list(range(13,17))+list(range(23,29))+list(range(41,51))
assert all(qthr(N)-q_formula(N,1)<=1 for N in range(1,61))
assert round(T1[7]/MM[1][7],2)==0.75 and round(T1[11]/170,2)==0.84
assert [round(2**q/T1[q]-q,2) for q in range(8,12)]==[3.64,3.8,3.47,3.42]
has(s,'$3.64$','$3.80$','$3.47$','$3.42$')
# 2.5 two lies: the volume bound for N=100; codes with distance 3: A(5,3)=4, A(6,3)>=8
ANS['ex-two-lies-volume']=min(q for q in range(40) if 100*(1+q+math.comb(q,2))<=2**q)
def dist3(C): return all(bin(a^b).count('1')>=3 for a,b in combinations(C,2))
def A3(n):
    best=0
    def grow(C,start):
        nonlocal best
        best=max(best,len(C))
        for w in range(start,2**n):
            if all(bin(w^c).count('1')>=3 for c in C): grow(C+[w],w+1)
    grow([0],1); return best
assert A3(5)==4 and A3(6)==8; ANS['ex-code-five']=6; assert q_game(5,1,W[1])==6
compare(s,ANS); print('chapter 2 ok:',len(ANS),'numeric answers')
