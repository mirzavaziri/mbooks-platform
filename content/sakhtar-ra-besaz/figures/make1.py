# the pictures of chapter 1; every graph is built from the same rule as in check/ch1.py
import math,os
from itertools import combinations,product
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
def node(x,y,t,r=15,fill=FILL,fs=16): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{EDGE}" stroke-width="2"/><text x="{x:.1f}" y="{y+5.5:.1f}" font-size="{fs}" font-style="italic" fill="{INK}" text-anchor="middle">{t}</text>'
def line(a,b,col=EDGE,w=2.2,dash=''): return f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{col}" stroke-width="{w}"{dash}/>'
def ring(n,cx,cy,R,start=0): return [(cx+R*math.sin(2*math.pi*i/n+start),cy-R*math.cos(2*math.pi*i/n+start)) for i in range(n)]
# 1. Turán graph T(7,3): classes of sizes 3, 2, 2 on three sides
cls=[[1,2,3],[4,5],[6,7]]; P={}
for c,(cx,cy) in zip(cls,[(80,150),(330,60),(330,240)]):
    for k,v in enumerate(c): P[v]=(cx,cy+(k-(len(c)-1)/2)*70) if cx==80 else (cx+(k-(len(c)-1)/2)*90,cy)
col={v:[CLAY,MOSS,BLUE][i] for i,c in enumerate(cls) for v in c}
b=''.join(line(P[a],P[c],w=1.8) for a,c in combinations(range(1,8),2) if not any(a in x and c in x for x in cls))
assert sum(1 for a,c in combinations(range(1,8),2) if not any(a in x and c in x for x in cls))==16
b+=''.join(node(x,y,v,16,fill='#fff')+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="none" stroke="{col[v]}" stroke-width="3"/>' for v,(x,y) in P.items())
save('turan-7-3',430,300,b)
# 2. Petersen: outer 1..5, inner 1'..5', inner star i'~(i+2)'
O=ring(5,160,160,125); I=ring(5,160,160,58); b=''
for i in range(5):
    b+=line(O[i],O[(i+1)%5],w=2.6)+line(O[i],I[i],col=MOSS,w=2)+line(I[i],I[(i+2)%5],col=BLUE,w=2.4)
b+=''.join(node(x,y,i+1) for i,(x,y) in enumerate(O))+''.join(node(x,y,f"{i+1}'",14,fs=14) for i,(x,y) in enumerate(I))
save('petersen',320,310,b)
# 3. ER_2: the seven points of the Fano plane, joined when orthogonal over F_2
pts=[p for p in product((0,1),repeat=3) if any(p)]
E=[(a,c) for a,c in combinations(range(7),2) if sum(x*y for x,y in zip(pts[a],pts[c]))%2==0]; assert len(E)==9
absolute=[i for i,p in enumerate(pts) if sum(p)%2==0]; assert len(absolute)==3
Q=ring(7,190,170,135); b=''.join(line(Q[a],Q[c],w=2.4) for a,c in E)
for i,(x,y) in enumerate(Q):
    t=''.join(map(str,pts[i])); ab=i in absolute
    b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25" fill="{"#f6d9d4" if ab else FILL}" stroke="{CLAY if ab else EDGE}" stroke-width="{3 if ab else 2}"/><text x="{x:.1f}" y="{y+5:.1f}" font-size="14" fill="{INK}" text-anchor="middle">{t}</text>'
save('polarity-er2',380,340,b)
# 4. the three tight graphs at the bound: C5, the Wagner graph C8(1,4), C12(2,3)
def circ(n,J,cx,cy,R):
    P=ring(n,cx,cy,R); o=''.join(line(P[i],P[(i+j)%n],col=[EDGE,MOSS,BLUE][k],w=2) for k,j in enumerate(J) for i in range(n) if not(2*j==n and i>=n//2))
    return o+''.join(node(x,y,i,12,fs=12) for i,(x,y) in enumerate(P))
b=circ(5,[1],110,120,75)+circ(8,[1,4],320,120,85)+circ(12,[2,3],560,120,95)
for x,t in ((110,'C5'),(320,'C8(1,4)'),(560,'C12(2,3)')): b+=f'<text x="{x}" y="250" font-size="16" font-style="italic" fill="{INK}" text-anchor="middle">{t}</text>'
save('tight-graphs',680,265,b); print('figures 1 ok')
