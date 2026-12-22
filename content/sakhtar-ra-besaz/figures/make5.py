# the picture of chapter 5: the binary de Bruijn graph whose vertices are the words of length 2 and whose edges are the words of length 3
import os,math
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
P={'00':(90,150),'01':(250,50),'10':(250,250),'11':(410,150)}; R=22
b='<defs><marker id="ar5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="'+EDGE+'"/></marker></defs>'
def arc(u,v,bend,lab,off=14):
    (x1,y1),(x2,y2)=P[u],P[v]; mx,my=(x1+x2)/2,(y1+y2)/2; L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L,(x2-x1)/L
    cx,cy=mx+nx*bend,my+ny*bend
    def cut(px,py,qx,qy,r): d=math.hypot(qx-px,qy-py); return px+(qx-px)*r/d,py+(qy-py)*r/d
    a=cut(x1,y1,cx,cy,R); e=cut(x2,y2,cx,cy,R+3)
    lx,ly=(a[0]+2*cx+e[0])/4+nx*off,(a[1]+2*cy+e[1])/4+ny*off
    return f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{cx:.1f} {cy:.1f} {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{EDGE}" stroke-width="2.2" marker-end="url(#ar5)"/><text x="{lx:.1f}" y="{ly+5:.1f}" font-size="15" fill="{BLUE}" text-anchor="middle">{lab}</text>'
for u,v,bd in [('00','01',-25),('01','11',-25),('11','10',-25),('10','00',-25),('01','10',-45),('10','01',-45)]:
    b+=arc(u,v,bd,u+v[1],-16 if bd==-25 else -20)
for v,dx in (('00',-1),('11',1)):
    x,y=P[v]; b+=f'<path d="M{x+dx*14:.1f} {y-17:.1f}C{x+dx*70:.1f} {y-55:.1f} {x+dx*70:.1f} {y+55:.1f} {x+dx*16:.1f} {y+18:.1f}" fill="none" stroke="{EDGE}" stroke-width="2.2" marker-end="url(#ar5)"/><text x="{x+dx*76:.1f}" y="{y+5}" font-size="15" fill="{BLUE}" text-anchor="middle">{v+v[1]}</text>'
for v,(x,y) in P.items():
    b+=f'<circle cx="{x}" cy="{y}" r="{R}" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{x}" y="{y+6}" font-size="18" fill="{INK}" text-anchor="middle">{v}</text>'
save('debruijn-2-3',500,300,b)
