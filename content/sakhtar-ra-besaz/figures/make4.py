# the picture of chapter 4: the spider with legs 6, 5, 9, 1 and its perfect distance ruler on six vertices
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
O=(240,150); g=26
legs={1:(6,(-1,0)),2:(5,(0,-1)),3:(9,(1,0)),4:(1,(0,1))}
ruler={(4,1),(1,3),(1,4),(1,6),(2,5),(3,9)}
P={(0,0):O}
for l,(L,(dx,dy)) in legs.items():
    for a in range(1,L+1): P[(l,a)]=(O[0]+dx*a*g*(1 if dx else .9),O[1]+dy*a*g*.9)
b=''
for l,(L,_) in legs.items():
    x,y=P[(l,L)]; b+=f'<path d="M{O[0]} {O[1]}L{x:.1f} {y:.1f}" stroke="{EDGE}" stroke-width="2.4"/>'
for k,(x,y) in P.items():
    if k in ruler:
        b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{MOSS}" stroke="{INK}" stroke-width="1.4"/>'
        l,a=k; ox,oy=(0,-15) if l in (1,3) else (17,5)
        b+=f'<text x="{x+ox:.1f}" y="{y+oy:.1f}" font-size="15" fill="{INK}" text-anchor="middle">{a}</text>'
    else: b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if k!=(0,0) else 8}" fill="{FILL}" stroke="{EDGE}" stroke-width="1.6"/>'
b+=f'<text x="{O[0]-14}" y="{O[1]+20}" font-size="15" font-style="italic" fill="{INK}" text-anchor="middle">o</text>'
save('spider-ruler',500,190,b)
