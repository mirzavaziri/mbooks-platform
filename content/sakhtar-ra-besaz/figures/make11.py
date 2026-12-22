# the picture of chapter 11: a vertex of the 4x4 rook graph and of the Shrikhande graph, its six neighbours on the grid, and the graph the neighbours span (two triangles, one hexagon)
import os,math
from itertools import combinations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE,GREY,GOLD='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c','#c9c2b0','#d9a52b'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
rook=lambda a,b:a!=b and (a[0]==b[0] or a[1]==b[1])
S=[(1,0),(0,1),(1,1),(3,0),(0,3),(3,3)]
shr=lambda a,b:((b[0]-a[0])%4,(b[1]-a[1])%4) in S
v0={'rook':(1,1),'shr':(0,0)}
def nb(kind):
    adj=rook if kind=='rook' else shr; v=v0[kind]; return [(i,j) for i in range(4) for j in range(4) if adj(v,(i,j))]
assert len(nb('rook'))==len(nb('shr'))==6
b=''
def grid(x0,kind,col):
    out=''; N=nb(kind); s=46
    for i in range(4):
        for j in range(4):
            x=x0+j*s; y=30+i*s; c=GOLD if (i,j)==v0[kind] else (col if (i,j) in N else '#fff')
            out+=f'<rect x="{x}" y="{y}" width="{s-4}" height="{s-4}" rx="5" fill="{c}" stroke="{GREY}" stroke-width="1.5"/>'
            out+=f'<text x="{x+(s-4)/2}" y="{y+(s-4)/2+5}" font-size="13" fill="{INK}" text-anchor="middle">{FA(i)},{FA(j)}</text>'
    return out
b+=grid(30,'rook',MOSS)+grid(300,'shr',BLUE)
# neighbourhood graphs
def ngraph(cx,kind,col,order):
    adj=rook if kind=='rook' else shr; out=''; P={}
    for t,c in enumerate(order):
        if kind=='rook':
            grp,k=divmod(t,3); ang=2*math.pi*k/3; P[c]=(cx-60+120*grp+38*math.sin(ang),300-38*math.cos(ang))
        else: ang=2*math.pi*t/6; P[c]=(cx+62*math.sin(ang),300-62*math.cos(ang))
    E=[(a,c) for a,c in combinations(order,2) if adj(a,c)]
    out+=''.join(f'<line x1="{P[a][0]:.1f}" y1="{P[a][1]:.1f}" x2="{P[c][0]:.1f}" y2="{P[c][1]:.1f}" stroke="{col}" stroke-width="3"/>' for a,c in E)
    out+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{x:.1f}" y="{y+5:.1f}" font-size="13" fill="{INK}" text-anchor="middle">{FA(c[0])},{FA(c[1])}</text>' for c,(x,y) in P.items())
    return out,E
r_order=[(1,0),(1,2),(1,3),(0,1),(2,1),(3,1)]; s_order=[(1,0),(1,1),(0,1),(3,0),(3,3),(0,3)]
assert sorted(r_order)==sorted(nb('rook')) and sorted(s_order)==sorted(nb('shr'))
o,E=ngraph(120,'rook',MOSS,r_order); b+=o; assert len(E)==6 and all(abs(r_order.index(a)//3-r_order.index(c)//3)==0 for a,c in E)
o,E=ngraph(390,'shr',BLUE,s_order); b+=o; assert sorted(tuple(sorted((s_order.index(a),s_order.index(c)))) for a,c in E)==sorted(tuple(sorted((t,(t+1)%6))) for t in range(6))
open(H+'/rook-shrikhande.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 380" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
