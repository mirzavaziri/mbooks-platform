# the picture of chapter 1: three words on the cards 1..12; the admissibility of each is checked with check/magic.py
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../check')
from magic import admissible
INK,EDGE,CLAY,MOSS,BLUE='#1f2a44','#6b5a2b','#c0392b','#1f6f5c','#2b4a8f'
COL={'A':CLAY,'B':MOSS,'C':BLUE}; FILL={'A':'#f6d9d4','B':'#d6ebe4','C':'#d9e1f2'}
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
rows=[('ABCABCABCABC',True,'residues mod 3'),('AAABABBBCCCC',True,'block word, cuts 4 and 8'),('AABBAACCCCCC',False,'2 + 5 = 3 + 4')]
b=''; W=46; X0=20
for r,(w,ok,label) in enumerate(rows):
    assert admissible([[i+1 for i in range(12) if w[i]==L] for L in 'ABC'])==ok
    y=20+r*92
    for i,L in enumerate(w):
        x=X0+i*W; hot=(not ok and i+1 in (2,3,4,5))
        b+=f'<rect x="{x}" y="{y}" width="{W-6}" height="52" rx="6" fill="{FILL[L]}" stroke="{INK if hot else COL[L]}" stroke-width="{3.2 if hot else 2}"/>'
        b+=f'<text x="{x+(W-6)/2}" y="{y+22}" font-size="17" fill="{INK}" text-anchor="middle">{i+1}</text><text x="{x+(W-6)/2}" y="{y+44}" font-size="15" font-style="italic" fill="{COL[L]}" text-anchor="middle">{L}</text>'
    b+=f'<text x="{X0+6*W-3}" y="{y+72}" font-size="15" font-style="italic" fill="{INK}" text-anchor="middle">{label}</text>'
save('magician-words',X0*2+12*W-6,300,b); print('figures 1 ok')
