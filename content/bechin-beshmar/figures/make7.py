# the picture of chapter 12: the six necklaces of four black or white beads, with the size of each orbit
import os,math
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,MOSS='#1f2a44','#6b5a2b','#1f6f5c'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
reps=['0000','1000','1100','1010','1110','1111']
def orbit(w): return len({w[r:]+w[:r] for r in range(4)})
assert sum(orbit(w) for w in reps)==16 and [orbit(w) for w in reps]==[1,4,4,2,4,1]
b=''; W=100
for i,w in enumerate(reps):
    cx=W*(5-i)+50; cy=55
    b+=f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{MOSS}" stroke-width="2"/>'
    for j,c in enumerate(w):
        a=-math.pi/2+j*math.pi/2; x=cx+28*math.cos(a); y=cy+28*math.sin(a)
        b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{INK if c=="1" else "#fff"}" stroke="{EDGE}" stroke-width="1.8"/>'
    b+=f'<text x="{cx}" y="{cy+62}" font-size="16" fill="{INK}" text-anchor="middle" font-family="Yekan Bakh, Tahoma, sans-serif">{FA(orbit(w))}</text>'
open(f'{H}/necklaces-four.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 130">{b}</svg>'); print('necklaces ok')
