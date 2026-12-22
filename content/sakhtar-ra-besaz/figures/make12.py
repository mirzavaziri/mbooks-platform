# the pictures of chapter 12: K5 and K33 with one crossing each; K7 on the torus as the triangular lattice with labels a+3b mod 7
import os,math
from itertools import combinations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE,GREY,GOLD='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c','#c9c2b0','#d9a52b'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
SVG=lambda w,h,b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'
node=lambda x,y,r=11,f=FILL:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{EDGE}" stroke-width="2"/>'
def seg(p,q,col=EDGE,w=2.4): return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{col}" stroke-width="{w}"/>'
def cross(p,q,r,s):
    o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return o(p,q,r)*o(p,q,s)<0 and o(r,s,p)*o(r,s,q)<0
# 1. K5: triangle A B C, D inside, E below; E-A drawn as an arc around the left, E-D (red) crosses B-C
P={'A':(170,40),'B':(80,190),'C':(260,190),'D':(170,135),'E':(170,250)}
straight=[('A','B'),('A','C'),('B','C'),('A','D'),('B','D'),('C','D'),('E','B'),('E','C')]
b=''.join(seg(P[x],P[y]) for x,y in straight)
b+=f'<path d="M{P["E"][0]} {P["E"][1]} C -20 300, 0 -30, {P["A"][0]} {P["A"][1]}" fill="none" stroke="{EDGE}" stroke-width="2.4"/>'
b+=seg(P['E'],P['D'],ROSE,3)
assert sorted(tuple(sorted(e)) for e in straight+[('E','A'),('E','D')])==sorted(combinations('ABCDE',2))
assert sum(1 for e,f in combinations(straight+[('E','D')],2) if not set(e)&set(f) and cross(P[e[0]],P[e[1]],P[f[0]],P[f[1]]))==1
b+=''.join(node(x,y) for x,y in P.values())
# 2. K33: hexagon a1 b1 a2 b2 a3 b3, diagonals a1-b2 and a3-b1 (red) inside, a2-b3 outside as an arc
cx,cy,R=440,150,95; names=['a1','b1','a2','b2','a3','b3']
Q={nm:(cx+R*math.sin(2*math.pi*i/6),cy-R*math.cos(2*math.pi*i/6)) for i,nm in enumerate(names)}
hexe=[(names[i],names[(i+1)%6]) for i in range(6)]
b+=''.join(seg(Q[x],Q[y]) for x,y in hexe)+seg(Q['a1'],Q['b2'])+seg(Q['a3'],Q['b1'],ROSE,3)
a2,b3=Q['a2'],Q['b3']
b+=f'<path d="M{a2[0]:.1f} {a2[1]:.1f} C {cx+40} {cy+215}, {cx-215} {cy+150}, {b3[0]:.1f} {b3[1]:.1f}" fill="none" stroke="{EDGE}" stroke-width="2.4"/>'
allE=hexe+[('a1','b2'),('a3','b1'),('a2','b3')]
assert sorted(tuple(sorted(e)) for e in allE)==sorted(tuple(sorted((a,b_))) for a in ('a1','a2','a3') for b_ in ('b1','b2','b3'))
assert sum(1 for e,f in combinations(hexe+[('a1','b2'),('a3','b1')],2) if not set(e)&set(f) and cross(Q[e[0]],Q[e[1]],Q[f[0]],Q[f[1]]))==1
b+=''.join(node(x,y,11,FILL if nm[0]=='a' else '#cfe3dc') for nm,(x,y) in Q.items())
open(H+'/k5-k33.svg','w').write(SVG(560,290,b))
# 3. K7 on the torus
s=56; X=lambda a,b_:60+(a+b_/2+1.2)*s; Y=lambda a,b_:330-(b_+2.3)*s*math.sqrt(3)/2
lab=lambda a,b_:(a+3*b_)%7
pts=[(a,b_) for b_ in range(-2,4) for a in range(-2,7) if 20<X(a,b_)<580]
D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
for a,b_ in pts: assert sorted(lab(a+x,b_+y) for x,y in D)==sorted(v for v in range(7) if v!=lab(a,b_))
basis=[(1,2),(3,-1)]; assert all(lab(*v)==0 for v in basis) and abs(1*(-1)-2*3)==7
b=''
corner=[(0,0),(1,2),(4,1),(3,-1)]
b+='<polygon points="'+' '.join(f'{X(a,b_):.1f},{Y(a,b_):.1f}' for a,b_ in corner)+f'" fill="#f3e2b0" stroke="{GOLD}" stroke-width="3"/>'
S=set(pts)
for a,b_ in pts:
    for x,y in D[:3]:
        if (a+x,b_+y) in S: b+=seg((X(a,b_),Y(a,b_)),(X(a+x,b_+y),Y(a+x,b_+y)),GREY,1.6)
col=['#fbeec2','#cfe3dc','#d6def0','#f2d3d6','#e8e0c8','#dcd0ec','#f6e0c2']
for a,b_ in pts:
    b+=node(X(a,b_),Y(a,b_),15,col[lab(a,b_)])+f'<text x="{X(a,b_):.1f}" y="{Y(a,b_)+5.5:.1f}" font-size="16" fill="{INK}" text-anchor="middle">{FA(lab(a,b_))}</text>'
open(H+'/k7-torus.svg','w').write(SVG(600,340,b))
