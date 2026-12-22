# the pictures of chapters 4 and 5; posets and values are computed here, the same way as check/ch4.py and check/ch5.py
import os
from sympy import divisors,factorint,mobius
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE,GOLD='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f','#b8860b'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
Om=lambda n:sum(factorint(n).values())
def layout(n,W,top,step):
    D=divisors(n); R={}
    for d in D: R.setdefault(Om(d),[]).append(d)
    pos={}
    for r,L in R.items():
        L.sort()
        for i,d in enumerate(L): pos[d]=(W/2+(i-(len(L)-1)/2)*W/(len(L)+1.2),top+(max(R)-r)*step)
    cover=[(a,b) for a in D for b in D if b%a==0 and a!=b and factorint(b//a) and Om(b//a)==1]
    return D,pos,cover
# Hasse diagram of 60, four chains in colour, the middle rank as the antichain
D,pos,cover=layout(60,560,40,95)
chains=[[1,2,4,12,60],[3,6,30],[5,10,20],[15]]; col=[CLAY,BLUE,MOSS,GOLD]
inchain={}
for k,c in enumerate(chains):
    for a,b in zip(c,c[1:]): inchain[(a,b)]=col[k]
b=''
for a,c in cover: b+=f'<path d="M{pos[a][0]:.1f} {pos[a][1]:.1f}L{pos[c][0]:.1f} {pos[c][1]:.1f}" stroke="{inchain.get((a,c),"#b9ad8c")}" stroke-width="{4 if (a,c) in inchain else 1.6}"/>'
mid=[d for d in D if Om(d)==2]
b+=f'<rect x="40" y="{pos[4][1]-26}" width="480" height="52" rx="26" fill="none" stroke="{INK}" stroke-dasharray="6 5" stroke-width="1.6"/>'
for d in D:
    x,y=pos[d]; c=next(col[k] for k,ch in enumerate(chains) if d in ch)
    b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{FILL}" stroke="{c}" stroke-width="3"/><text x="{x:.1f}" y="{y+6:.1f}" font-size="16" fill="{INK}" text-anchor="middle">{d}</text>'
save('hasse-sixty',560,460,b)
# the menage board for n = 4: forbidden cells (i,i) and (i,i+1), joined in their cycle order
n=4; s=70; o=40; b=''
for i in range(n):
    for j in range(n): b+=f'<rect x="{o+j*s}" y="{o+i*s}" width="{s}" height="{s}" fill="#fffaf0" stroke="{EDGE}" stroke-width="1.2"/>'
cyc=[]
for i in range(n): cyc+= [(i,i),(i,(i+1)%n)]
cen=lambda c:(o+c[1]*s+s/2,o+c[0]*s+s/2)
for k,c in enumerate(cyc):
    x,y=cen(c); b+=f'<rect x="{x-s/2+4}" y="{y-s/2+4}" width="{s-8}" height="{s-8}" rx="8" fill="#f6d9d4"/>'
for k,c in enumerate(cyc):
    (x1,y1),(x2,y2)=cen(c),cen(cyc[(k+1)%len(cyc)])
    if abs(x1-x2)+abs(y1-y2)<2.5*s: b+=f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{CLAY}" stroke-width="2.4" stroke-dasharray="5 4"/>'
    else: b+=f'<path d="M{x1:.1f} {y1:.1f}C{x1+70:.1f} {y1+20:.1f} {x2+70:.1f} {y2-20:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{CLAY}" stroke-width="2.4" stroke-dasharray="5 4"/>'
for k,c in enumerate(cyc):
    x,y=cen(c); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="#fff" stroke="{CLAY}" stroke-width="2"/><text x="{x:.1f}" y="{y+5:.1f}" font-size="14" fill="{INK}" text-anchor="middle">{k+1}</text>'
save('menage-board',o*2+n*s+60,o*2+n*s,b)
# mu(1,d) on the divisors of 12
D,pos,cover=layout(12,420,40,100); b=''
for a,c in cover: b+=f'<path d="M{pos[a][0]:.1f} {pos[a][1]:.1f}L{pos[c][0]:.1f} {pos[c][1]:.1f}" stroke="#b9ad8c" stroke-width="1.8"/>'
for d in D:
    x,y=pos[d]; m=int(mobius(d)); c={1:MOSS,-1:CLAY,0:'#8a8a8a'}[m]
    lab=f'&#x2212;{-m}' if m<0 else str(m)
    b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{x:.1f}" y="{y+6:.1f}" font-size="16" fill="{INK}" text-anchor="middle">{d}</text>'
    b+=f'<rect x="{x+24:.1f}" y="{y-13:.1f}" width="34" height="26" rx="13" fill="{c}"/><text x="{x+41:.1f}" y="{y+5:.1f}" font-size="15" fill="#fff" text-anchor="middle" font-style="italic">{lab}</text>'
save('mobius-twelve',480,385,b); print('figures 4,5 ok')
