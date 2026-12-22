# the picture of chapter 7: two 5x5 tables with three symbols (x = e, y = 23451, w = 34512 or 31524); the empty cells are coloured by the cycle they lie on
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
n=5; X=[0,1,2,3,4]; Y=[1,2,3,4,0]
def board(W,x0):
    P=[X,Y,W]; sym={(i,P[m][i]):m+1 for m in range(3) for i in range(n)}
    par=list(range(2*n)); f=lambda a:a if par[a]==a else f(par[a])
    for i in range(n):
        for j in range(n):
            if (i,j) not in sym: par[f(i)]=f(n+j)
    roots=sorted({f(i) for i in range(n)}); col={r:[MOSS,ROSE][k] for k,r in enumerate(roots)}
    c=50; b=''
    for i in range(n):
        for j in range(n):
            x=x0+j*c; y=30+i*c; s=sym.get((i,j))
            b+=f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{FILL if s else col[f(i)]}" stroke="{EDGE}" stroke-width="2"/>'
            if s: b+=f'<text x="{x+c/2}" y="{y+c/2+8}" font-size="22" fill="{INK}" text-anchor="middle">{FA(s)}</text>'
    return b,len(roots)
L,a=board([2,3,4,0,1],20); R,b=board([2,0,4,1,3],320)
assert (a,b)==(1,2)
open(f'{H}/fourth-symbol-5.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 300" font-family="Georgia, \'Times New Roman\', serif">{L}{R}</svg>')
