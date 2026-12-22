# the picture of chapter 11: the Fano plane with the labels of the text (triples 124, 235, ..., 713), found by search
import os,math
from itertools import permutations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
T={frozenset(map(int,t)) for t in '124 235 346 457 561 672 713'.split()}
A,B,C=(150,20),(20,245),(280,245); mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
G=((A[0]+B[0]+C[0])/3,(A[1]+B[1]+C[1])/3)
P=[A,B,C,mid(B,C),mid(A,C),mid(A,B),G]   # positions 0..6
lines=[(0,5,1),(1,3,2),(2,4,0),(0,6,3),(1,6,4),(2,6,5),(3,4,5)]
for perm in permutations(range(1,8)):
    if {frozenset(perm[i] for i in l) for l in lines}==T: break
else: raise SystemExit('no labelling')
b=''
for l in lines[:6]:
    p,q=P[l[0]],P[l[2]]; b+=f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="{MOSS}" stroke-width="2.5"/>'
r=math.dist(G,P[3]); b+=f'<circle cx="{G[0]:.1f}" cy="{G[1]:.1f}" r="{r:.1f}" fill="none" stroke="{MOSS}" stroke-width="2.5"/>'
for i,(x,y) in enumerate(P): b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{FILL}" stroke="{EDGE}" stroke-width="1.8"/><text x="{x:.1f}" y="{y+5:.1f}" font-size="15" fill="{INK}" text-anchor="middle" font-family="Yekan Bakh, Tahoma, sans-serif">{FA(perm[i])}</text>'
open(f'{H}/fano.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 265">{b}</svg>'); print('fano ok',perm)
