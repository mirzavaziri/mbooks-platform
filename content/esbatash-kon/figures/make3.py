# the picture of chapter 3: the Langford sequence of the spider S(2,4) built from two chains with holes; checked with check/langpos.py
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../check')
from langpos import poset,dvals,comp_matrix,is_lang
INK,CLAY,MOSS,BLUE='#1f2a44','#c0392b','#1f6f5c','#2b4a8f'
# elements: 0 = t, 1,2 = a1<a2, 3..6 = b1<..<b4
P=poset(7,[(1,2),(2,0),(3,4),(4,5),(5,6),(6,0)]); d=dvals(P); c=comp_matrix(P)
w=[2,0,1,2,1,3,6,3,5,0,4,6,5,4]; assert is_lang(w,d,c)
NAME={0:'t',1:'a₁',2:'a₂',3:'b₁',4:'b₂',5:'b₃',6:'b₄'}; COL={0:CLAY,1:MOSS,2:MOSS,3:BLUE,4:BLUE,5:BLUE,6:BLUE}
W=52; X0=24; Y=210; b=''
for x in range(7):
    i,j=[k for k in range(14) if w[k]==x]; x1,x2=X0+i*W+W/2-3,X0+j*W+W/2-3; h=18+8*(j-i)
    b+=f'<path d="M{x1},{Y-4} C{x1},{Y-4-h} {x2},{Y-4-h} {x2},{Y-4}" fill="none" stroke="{COL[x]}" stroke-width="2"/>'
for k,x in enumerate(w):
    xx=X0+k*W; b+=f'<rect x="{xx}" y="{Y}" width="{W-6}" height="44" rx="6" fill="#f3ecd9" stroke="{COL[x]}" stroke-width="2"/>'
    b+=f'<text x="{xx+(W-6)/2}" y="{Y+29}" font-size="19" font-style="italic" fill="{COL[x]}" text-anchor="middle">{NAME[x]}</text>'
    b+=f'<text x="{xx+(W-6)/2}" y="{Y+66}" font-size="14" fill="{INK}" text-anchor="middle">{k+1}</text>'
open(f'{H}/spider-arcs.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {X0*2+14*W} {Y+80}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'); print('figures 3 ok')
