# the pictures of chapters 8 and 9; the walks and partitions are enumerated here
import os
from itertools import product
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{b}</svg>')
# the nine Motzkin paths of length 4, three per row, read right to left
W=[w for w in product((1,0,-1),repeat=4) if sum(w)==0 and all(sum(w[:i])>=0 for i in range(5))]
assert len(W)==9
W.sort(key=lambda w:(-sum(x!=0 for x in w),[-x for x in w]))
b=''; cw,ch,u=150,80,26
for k,w in enumerate(W):
    ox=(2-k%3)*cw+15; oy=(k//3)*ch+10; base=oy+ch-22
    b+=f'<path d="M{ox} {base}H{ox+4*u}" stroke="#9ec3d6" stroke-width="3"/>'
    for i in range(5): b+=f'<path d="M{ox+i*u} {base-2*u+4}V{base}" stroke="#eee6cf" stroke-width="1"/>'
    pts=[(ox,base)]; h=0
    for i,s in enumerate(w): h+=s; pts.append((ox+(i+1)*u,base-h*u*0.8))
    b+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+f'" fill="none" stroke="{MOSS}" stroke-width="3" stroke-linejoin="round"/>'
    for x,y in pts: b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{FILL}" stroke="{EDGE}" stroke-width="1.5"/>'
save('motzkin-four',3*cw+10,3*ch+10,b)
# Ferrers diagram of 5+3+3+1 (left) and its conjugate (right); rows right-aligned for a right-to-left page
lam=[5,3,3,1]; con=[sum(1 for x in lam if x>i) for i in range(lam[0])]; assert con==[4,3,3,1,1]
def ferrers(p,ox,col):
    s=''; c=26
    for i,r in enumerate(p):
        for j in range(r): s+=f'<rect x="{ox-(j+1)*c}" y="{10+i*c}" width="{c-3}" height="{c-3}" rx="3" fill="{col}" stroke="{EDGE}" stroke-width="1.2"/>'
    return s
b=ferrers(con,170,'#e6f1ec')+ferrers(lam,400,FILL)+f'<path d="M210 70H250" stroke="{INK}" stroke-width="2"/><path d="M210 70l8 -5v10z" fill="{INK}"/><path d="M250 70l-8 -5v10z" fill="{INK}"/>'
save('ferrers',410,150,b); print('figures 8,9 ok')
