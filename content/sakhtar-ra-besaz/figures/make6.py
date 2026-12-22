# the picture of chapter 6: the guard table whose rows are filled from the left (the Ferrers diagram of 3,3,2,1,1), with its row and column sums
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
R=[3,3,2,1,1]; n=4; S=[sum(1 for r in R if r>j) for j in range(n)]
c=52; x0,y0=120,40; b=''
for i,r in enumerate(R):
    for j in range(n):
        x=x0+(n-1-j)*c; y=y0+i*c   # right to left, as the table is read in Persian
        b+=f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{MOSS if j<r else FILL}" stroke="{EDGE}" stroke-width="2"/>'
        if j<r: b+=f'<text x="{x+c/2}" y="{y+c/2+7}" font-size="20" fill="#fff" text-anchor="middle">1</text>'
        else: b+=f'<text x="{x+c/2}" y="{y+c/2+7}" font-size="20" fill="{INK}" text-anchor="middle">0</text>'
    b+=f'<text x="{x0-24}" y="{y0+i*c+c/2+7}" font-size="20" fill="{BLUE}" text-anchor="middle">{FA(r)}</text>'
for j in range(n):
    b+=f'<text x="{x0+(n-1-j)*c+c/2}" y="{y0+len(R)*c+30}" font-size="20" fill="{BLUE}" text-anchor="middle">{FA(S[j])}</text>'
open(f'{H}/ferrers-33211.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x0+n*c+40} {y0+len(R)*c+50}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
