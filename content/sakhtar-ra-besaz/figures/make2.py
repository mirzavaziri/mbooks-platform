# the picture of chapter 2: the divisors of 72 in a 4x3 grid, split into the three hooks of the product lemma
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
C=[1,2,4,8]; D=[1,3,9]          # the longer chain runs along a row, the shorter one up a column
p,q=len(D)-1,len(C)-1
X=lambda j:60+j*95; Y=lambda i:250-i*95
hooks=[]
for i in range(p+1):
    h=[(i,j) for j in range(q-i+1)]+[(l,q-i) for l in range(i+1,p+1)]
    hooks.append(h)
cells=sorted(c for h in hooks for c in h); assert cells==sorted((i,j) for i in range(p+1) for j in range(q+1))
val=lambda c:D[c[0]]*C[c[1]]
assert [[val(c) for c in h] for h in hooks]==[[1,2,4,8,24,72],[3,6,12,36],[9,18]]
b=''
for i in range(p+1):
    for j in range(q+1):
        if j<q: b+=f'<path d="M{X(j)} {Y(i)}L{X(j+1)} {Y(i)}" stroke="#ccc" stroke-width="1.5"/>'
        if i<p: b+=f'<path d="M{X(j)} {Y(i)}L{X(j)} {Y(i+1)}" stroke="#ccc" stroke-width="1.5"/>'
for h,col in zip(hooks,[CLAY,MOSS,BLUE]):
    b+='<path d="'+''.join(('M' if k==0 else 'L')+f'{X(c[1])} {Y(c[0])}' for k,c in enumerate(h))+f'" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
for i in range(p+1):
    for j in range(q+1):
        b+=f'<circle cx="{X(j)}" cy="{Y(i)}" r="22" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{X(j)}" y="{Y(i)+6}" font-size="18" fill="{INK}" text-anchor="middle">{val((i,j))}</text>'
save('hooks-72',410,300,b)
