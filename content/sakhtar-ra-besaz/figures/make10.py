# the picture of chapter 10: the only family of non-intersecting Motzkin paths from A_i=(-i,0) to B_i=(i,0), i=0,1,2
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE,GREY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c','#c9c2b0'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s)).replace('-','−')
SVG=lambda w,h,b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'
s=80; X=lambda x:280+x*s; Y=lambda y:260-y*s
b=''
for x in range(-3,4):
    for y in range(0,3): b+=f'<circle cx="{X(x)}" cy="{Y(y)}" r="3.5" fill="{GREY}"/>'
b+=f'<line x1="{X(-3)-20}" y1="{Y(0)}" x2="{X(3)+20}" y2="{Y(0)}" stroke="{GREY}" stroke-width="1.5"/>'
b+=f'<line x1="{X(0)}" y1="{Y(0)+14}" x2="{X(0)}" y2="{Y(2)-30}" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="5 5"/>'
def lab(x,y,L,i,col,mid=True):
    a=' text-anchor="end"' if mid else ''
    return f'<text x="{x+(4 if mid else 0)}" y="{y}" font-size="20" fill="{col}"{a} font-style="italic">{L}</text><text x="{x+(5 if mid else 13)}" y="{y+6}" font-size="13" fill="{col}">{FA(i)}</text>'
for i,col in enumerate((MOSS,BLUE,ROSE)):
    pts=[(-i+j,j) for j in range(i+1)]+[(j,i-j) for j in range(1,i+1)]
    if i: b+='<polyline points="'+' '.join(f'{X(x)},{Y(y)}' for x,y in pts)+f'" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
    for x,y in pts: b+=f'<circle cx="{X(x)}" cy="{Y(y)}" r="7" fill="{col}"/>'
    b+=lab(X(-i),Y(0)+38,'A',i,col)+lab(X(i),Y(0)+(38 if i else 66),'B',i,col)
    for j in range(1,i+1): b+=lab(X(i-j)+s/2+14,Y(j)+s/2-6,'λ',j,col,False)
open(H+'/lgv-paths.svg','w').write(SVG(560,350,b))
