# the pictures of chapters 6 and 7; assignments and partitions are enumerated here
import os
from itertools import permutations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
def node(x,y,t,r=14,f=FILL): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{EDGE}" stroke-width="1.8"/><text x="{x:.1f}" y="{y+5:.1f}" font-size="14" fill="{INK}" text-anchor="middle" font-family="Yekan Bakh, Tahoma, sans-serif">{t}</text>'
# the workshop: the three assignments, panels right to left
W=[[1,1,0,0],[1,0,1,0],[0,1,1,1],[0,0,1,1]]
A=[p for p in permutations(range(4)) if all(W[i][p[i]] for i in range(4))]; assert len(A)==3
b=''; pw=230
for k,p in enumerate(A):
    ox=(2-k)*pw
    xs=lambda i:ox+40+i*50
    b+=f'<text x="{ox+pw/2-10}" y="22" font-size="15" fill="{INK}" text-anchor="middle" font-family="Yekan Bakh, Tahoma, sans-serif">تقسیم {FA(k+1)}</text>'
    for i in range(4):
        for j in range(4):
            if W[i][j]: b+=f'<path d="M{xs(3-i)} 60L{xs(3-j)} 170" stroke="{MOSS if p[i]==j else "#d8cfb4"}" stroke-width="{3.4 if p[i]==j else 1.4}"/>'
    for i in range(4): b+=node(xs(3-i),60,'ک'+FA(i+1),16)+node(xs(3-i),170,FA(i+1),16,'#e6f1ec')
    if k<2: b+=f'<path d="M{ox+4} 40V190" stroke="#e5dcc3" stroke-width="1"/>'
save('workshop',3*pw,200,b)
# C4 = 1-2-3-4-1: all partitions with no edge inside a block, grouped by the number of blocks
E=[(0,1),(1,2),(2,3),(3,0)]
def parts(xs):
    if not xs: yield []; return
    for q in parts(xs[1:]):
        for i in range(len(q)): yield q[:i]+[[xs[0]]+q[i]]+q[i+1:]
        yield [[xs[0]]]+q
ok=[p for p in parts([0,1,2,3]) if all(not(a in bl and c in bl) for bl in p for a,c in E)]
ok.sort(key=len); assert [len(p) for p in ok]==[2,3,3,4]
pos=[(0,0),(60,0),(60,60),(0,60)]; cols=[CLAY,MOSS,'#2b4a8f','#b8860b']; b=''; pw=150
for k,p in enumerate(ok):
    ox=(3-k)*pw+40; oy=50
    b+=f'<text x="{ox+30}" y="28" font-size="14" fill="{INK}" text-anchor="middle" font-family="Yekan Bakh, Tahoma, sans-serif">{FA(len(p))} بلوک</text>'
    for a,c in E: b+=f'<path d="M{ox+pos[a][0]} {oy+pos[a][1]}L{ox+pos[c][0]} {oy+pos[c][1]}" stroke="#b9ad8c" stroke-width="1.6"/>'
    for bi,bl in enumerate(p):
        for v in bl: b+=node(ox+pos[v][0],oy+pos[v][1],FA(v+1),13,'#fff').replace('fill="#fff" stroke="'+EDGE+'"',f'fill="#fff" stroke="{cols[bi]}"').replace('stroke-width="1.8"','stroke-width="4"')
save('c4-partitions',4*pw,140,b); print('figures 6,7 ok')
