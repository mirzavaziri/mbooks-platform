# the pictures of chapter 8: the eleven factorizations of 60 with mu(x,60), and the divisors of 12 with two divisor topologies
import os
from math import prod
from itertools import combinations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE,GREY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c','#c9c2b0'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
SVG=lambda w,h,b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'
# 1. F(60)
def setparts(l):
    if not l: yield []; return
    for p in setparts(l[1:]):
        for i in range(len(p)): yield p[:i]+[[l[0]]+p[i]]+p[i+1:]
        yield [[l[0]]]+p
srt=lambda x: tuple(sorted(x,reverse=True))
co=lambda x: {srt(prod(b) for b in p) for p in setparts(list(x))}
levels=[[(5,3,2,2)],[(15,2,2),(10,3,2),(6,5,2),(5,4,3)],[(30,2),(20,3),(15,4),(12,5),(10,6)],[(60,)]]
allf=[x for L in levels for x in L]
mu={}
for x in reversed(allf): mu[x]=1 if len(x)==1 else -sum(mu[y] for y in co(x) if y!=x)
assert mu[(5,3,2,2)]==-3 and sum(abs(v) for v in mu.values())==16
W,Hh=760,470; pos={}
for r,L in enumerate(levels):
    y=Hh-60-r*120
    for i,x in enumerate(L): pos[x]=(W/2+(i-(len(L)-1)/2)*148,y)
b=''
for x in allf:
    for y in allf:
        if len(y)==len(x)-1 and y in co(x):
            (x1,y1),(x2,y2)=pos[x],pos[y]; b+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{GREY}" stroke-width="2"/>'
for x,(cx,cy) in pos.items():
    lab='×'.join(FA(d) for d in x); w=15*len(lab)+24
    b+=f'<rect x="{cx-w/2}" y="{cy-17}" width="{w}" height="34" rx="8" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/>'
    b+=f'<text x="{cx}" y="{cy+7}" font-size="19" fill="{INK}" text-anchor="middle" direction="ltr">{lab}</text>'
    v=mu[x]; col=MOSS if v>0 else ROSE
    b+=f'<text x="{cx}" y="{cy-25}" font-size="17" fill="{col}" text-anchor="middle" direction="ltr" font-weight="bold">{("+" if v>0 else "−")+FA(abs(v))}</text>'
open(f'{H}/factor-sixty.svg','w').write(SVG(W,Hh,b))
# 2. the divisors of 12 and two topologies
D=[1,2,3,4,6,12]; P={1:(0,0),2:(-1,1),3:(1,1),4:(-2,2),6:(0,2),12:(-1,3)}
cover=[(a,c) for a in D for c in D if c!=a and c%a==0 and all(not(c%m==0 and m%a==0) for m in D if m not in (a,c))]
def panel(x0,top,chain):
    b=''; at=lambda d:(x0+P[d][0]*70,400-P[d][1]*105)
    for a,c in cover:
        (x1,y1),(x2,y2)=at(a),at(c); on=(a,c) in chain
        b+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE if on else GREY}" stroke-width="{6 if on else 2}"/>'
    for d in D:
        cx,cy=at(d); inn=d in top
        b+=f'<circle cx="{cx}" cy="{cy}" r="22" fill="{MOSS if inn else FILL}" stroke="{EDGE}" stroke-width="2"/>'
        b+=f'<text x="{cx}" y="{cy+7}" font-size="19" fill="{"#fff" if inn else INK}" text-anchor="middle">{FA(d)}</text>'
    return b
b=panel(170,{1,3,4,12},[])+panel(470,{1,2,4,12},[(1,2),(2,4),(4,12)])
open(f'{H}/divisor-twelve.svg','w').write(SVG(620,440,b))
