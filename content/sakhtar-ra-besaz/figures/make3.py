# the picture of chapter 3: the water network of Arithland with its capacities and a minimum cut
import os,math
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
P={'s':(40,150),'a':(160,60),'b':(160,240),'c':(300,60),'d':(300,240),'t':(420,150)}
cap={('s','a'):4,('s','b'):3,('a','b'):1,('a','c'):3,('b','d'):2,('c','d'):1,('c','t'):2,('d','t'):3}
b='<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="'+EDGE+'"/></marker></defs>'
for (u,v),c in cap.items():
    (x1,y1),(x2,y2)=P[u],P[v]; L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L
    a=(x1+ux*20,y1+uy*20); e=(x2-ux*22,y2-uy*22)
    b+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{e[0]:.1f} {e[1]:.1f}" stroke="{EDGE}" stroke-width="2.4" marker-end="url(#ar)"/>'
    mx,my=(x1+x2)/2,(y1+y2)/2; nx,ny=-uy,ux
    b+=f'<circle cx="{mx+nx*14:.1f}" cy="{my+ny*14:.1f}" r="11" fill="#fff" stroke="{BLUE}" stroke-width="1.4"/><text x="{mx+nx*14:.1f}" y="{my+ny*14+5:.1f}" font-size="15" fill="{BLUE}" text-anchor="middle">{c}</text>'
b+=f'<path d="M230 15L230 285" stroke="{CLAY}" stroke-width="2.4" stroke-dasharray="8 6"/>'
for v,(x,y) in P.items():
    b+=f'<circle cx="{x}" cy="{y}" r="18" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{x}" y="{y+6}" font-size="18" font-style="italic" fill="{INK}" text-anchor="middle">{v}</text>'
save('network',460,300,b)
