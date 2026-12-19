# pictures of chapters 3 to 9; run: python3 make2.py . Every table, colour, arrow and position is computed.
import math,os
from itertools import permutations
H=os.path.dirname(os.path.abspath(__file__)); FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))
INK,BR,GR,BL,RD='#1f2a44','#6b5a2b','#1f6f5c','#2b4a8f','#c0392b'; PAL=['#fbeec2','#cfe3dc','#d3dcf0','#f3d0c8','#e4d5ee','#d9e7b8']
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
T=lambda x,y,s,z=16,c=INK,e='':f'<text x="{x:.1f}" y="{y+z*.34:.1f}" font-size="{z}" fill="{c}" text-anchor="middle" {e}>{s}</text>'
def table(x,y,c,names,op,col,big=0):
    n=len(names); b=''
    for i in range(n):
        b+=T(x+c*(i+1.5),y+c*.5,names[i],c*.5,INK,'font-weight="700"')+T(x+c*.5,y+c*(i+1.5),names[i],c*.5,INK,'font-weight="700"')
        for j in range(n):
            k=op(i,j); b+=f'<rect x="{x+c*(j+1)}" y="{y+c*(i+1)}" width="{c}" height="{c}" fill="{col(k)}" stroke="#fff" stroke-width="1.5"/>'+T(x+c*(j+1.5),y+c*(i+1.5),names[k],c*.46,INK,'font-style="italic"' if not names[k].isdigit() else '')
    return b+f'<path d="M{x+c} {y+6}V{y+c*(n+1)}M{x+6} {y+c}H{x+c*(n+1)}" stroke="{BR}" stroke-width="2"/>'
sup=lambda b,k:b if k==1 else f'{b}<tspan dy="-7" font-size="62%">{k}</tspan>'
def arrow(x1,y1,x2,y2,c=RD,w=2,a=9,e=''):
    L=math.hypot(x2-x1,y2-y1); u,v=(x2-x1)/L,(y2-y1)/L; bx,by=x2-u*a,y2-v*a
    return f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{c}" stroke-width="{w}" fill="none" {e}/><path d="M{x2:.1f} {y2:.1f}L{bx-v*a*.5:.1f} {by+u*a*.5:.1f}L{bx+v*a*.5:.1f} {by-u*a*.5:.1f}z" fill="{c}"/>'
# 3: two groups of four
save('two-groups-of-four',640,330,table(20,20,54,['e','a',sup('a',2),sup('a',3)],lambda i,j:(i+j)%4,lambda k:PAL[k])+table(350,20,54,['e','a','b','c'],lambda i,j:i^j,lambda k:PAL[k]))
# 3: steps on the clock
def ring(cx,cy,R,n): return [(cx+R*math.sin(2*math.pi*k/n),cy-R*math.cos(2*math.pi*k/n)) for k in range(n)]
b=''
for cx,st in ((160,5),(480,8)):
    P=ring(cx,160,112,12); O=ring(cx,160,136,12); b+=f'<circle cx="{cx}" cy="160" r="112" fill="none" stroke="#ddd" stroke-width="2"/>'; k=0; seen={0}
    while 1:
        m=(k+st)%12; (x1,y1),(x2,y2)=P[k],P[m]; L=math.hypot(x2-x1,y2-y1); u,v=(x2-x1)/L,(y2-y1)/L; b+=arrow(x1+u*8,y1+v*8,x2-u*8,y2-v*8,RD if st==8 else BL); k=m; seen.add(k)
        if k==0: break
    for i,(x,y) in enumerate(P): b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{GR if i in seen else "#fff"}" stroke="{GR}" stroke-width="2"/>'+T(*O[i],FA(i),17)
    b+=T(cx,322,'جهش '+FA(st),18,INK,'direction="rtl"')
save('clock-steps',640,345,b)
# 3: two mirrors, angle 35 degrees
ox,oy,A=90,290,35; pt=lambda r,d:(ox+r*math.cos(math.radians(d)),oy-r*math.sin(math.radians(d))); p0=-0+12; p1=-p0+2*30; p2=2*(30+A)-p1; assert abs(p2-p0-2*A)<1e-9
b=f'<path d="M{ox} {oy}L{pt(420,30)[0]:.1f} {pt(420,30)[1]:.1f}" stroke="{BL}" stroke-width="3"/><path d="M{ox} {oy}L{pt(330,30+A)[0]:.1f} {pt(330,30+A)[1]:.1f}" stroke="{BL}" stroke-width="3"/>'
b+=T(*pt(446,30),'آینه‌ی اول',16,BL,'direction="rtl"')+T(*pt(350,30+A),'آینه‌ی دوم',16,BL,'direction="rtl"')
r=265
for a,c in ((p0,p1),(p1,p2)): (x1,y1),(x2,y2)=pt(r,a),pt(r,c); L=math.hypot(x2-x1,y2-y1); u,v=(x2-x1)/L*11,(y2-y1)/L*11; b+=arrow(x1+u,y1+v,x2-u,y2-v,'#888',1.8,9,'stroke-dasharray="6 5"')
R2=190; a,c=pt(R2,p0),pt(R2,p2); b+=f'<path d="M{a[0]:.1f} {a[1]:.1f}A{R2} {R2} 0 0 0 {c[0]:.1f} {c[1]:.1f}" stroke="{RD}" stroke-width="2.4" fill="none"/>'; t=pt(R2+9,p2-1.2);q=pt(R2-8,p2-3.5);q2=pt(R2+7,p2-3.5); b+=f'<path d="M{c[0]:.1f} {c[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{q2[0]:.1f} {q2[1]:.1f}z" fill="{RD}"/>'
for an,ra in ((30+A/2,62),): 
    s,f=pt(48,30),pt(48,30+A); b+=f'<path d="M{s[0]:.1f} {s[1]:.1f}A48 48 0 0 0 {f[0]:.1f} {f[1]:.1f}" stroke="{BL}" fill="none" stroke-width="1.6"/>'+T(*pt(64,an),'θ',19,BL,'font-style="italic"')
b+=T(*pt(R2-26,p0+11),'2θ',20,RD,'font-style="italic"')
for a,nm,co in ((p0,'P',INK),(p1,"P′",'#888'),(p2,'P″',RD)): x,y=pt(r,a); lx,ly=pt(r+24,a); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{co}"/>'+T(lx,ly,nm,20,co,'font-style="italic"')
save('two-mirrors',560,320,b)
# the second mirror and its label lie above the first frame
import os as _os
_f=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'two-mirrors.svg'); _s=open(_f).read(); open(_f,'w').write(_s.replace('viewBox="0 0 560 320"','viewBox="0 -42 560 362"'))
# 4: subgroup lattices
def lat(pos,ed): 
    b=''.join(f'<path d="M{pos[a][0]} {pos[a][1]}L{pos[c][0]} {pos[c][1]}" stroke="#999" stroke-width="1.8"/>' for a,c in ed)
    for k,(x,y,s,w) in pos.items(): b+=f'<rect x="{x-w/2}" y="{y-17}" width="{w}" height="34" rx="9" fill="{PAL[0]}" stroke="{BR}" stroke-width="1.5"/>'+T(x,y,s,17)
    return b
z='ℤ<tspan dy="5" font-size="11">12</tspan>'; B=lambda n:f'⟨{n}⟩'
pos={1:(160,40,z,60),2:(80,120,B(2),60),3:(240,120,B(3),60),4:(80,205,B(4),60),6:(240,205,B(6),60),12:(160,285,'{0}',60)}
ed=[(1,2),(1,3),(2,4),(2,6),(3,6),(4,12),(6,12)]; assert ed==[(a,c) for a in pos for c in pos if c%a==0 and c!=a and not any(d not in(a,c) and d%a==0 and c%d==0 for d in pos)]
S=lambda i:f's<tspan dy="5" font-size="11">{i}</tspan>'
p2={'G':(520,40,'D<tspan dy="5" font-size="11">3</tspan>',60),'r':(385,205,'⟨r⟩',60),1:(475,205,f'⟨{S(1)}<tspan dy="-5">⟩</tspan>',60),2:(555,205,f'⟨{S(2)}<tspan dy="-5">⟩</tspan>',60),3:(635,205,f'⟨{S(3)}<tspan dy="-5">⟩</tspan>',60),'e':(520,285,'{e}',60)}
save('subgroup-lattices',680,320,lat(pos,ed)+lat(p2,[('G',k) for k in ('r',1,2,3)]+[('e',k) for k in ('r',1,2,3)]))
# 5: arrows and cycles of (1 3 4)(2 5)
sg={1:3,2:5,3:4,4:1,5:2,6:6}; b=''
for i in range(1,7):
    x=50+(i-1)*50; y=sg[i]; b+=T(x,50,FA(i),20,INK,'font-weight="700"')+T(x,270,FA(i),20,INK,'font-weight="700"')+arrow(x,68,50+(y-1)*50,252,BL if i in (1,3,4) else RD if i in (2,5) else '#888')
def wheel(cx,cy,R,l,c):
    n=len(l); P=ring(cx,cy,R,n); o=''
    for i in range(n):
        (x1,y1),(x2,y2)=P[i],P[(i+1)%n]; s=.0; L=math.hypot(x2-x1,y2-y1); u,v=(x2-x1)/L,(y2-y1)/L; off=9 if n==2 else 0
        o+=arrow(x1+u*20-v*off,y1+v*20+u*off,x2-u*20-v*off,y2-v*20+u*off,c)
    for (x,y),k in zip(P,l): o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{PAL[0]}" stroke="{c}" stroke-width="2"/>'+T(x,y,FA(k),18)
    return o
b+=wheel(460,165,72,[1,3,4],BL)+wheel(590,160,62,[2,5],RD)+f'<circle cx="670" cy="160" r="17" fill="{PAL[0]}" stroke="#888" stroke-width="2"/>'+T(670,160,FA(6),18)+'<path d="M657 145C640 105 700 105 685 141" stroke="#888" stroke-width="2" fill="none"/><path d="M683 146l-3 -11 10 3z" fill="#888"/>'
save('permutation-arrows',710,310,b)
# 5: crossings of 1 2 3 4 -> 3 1 4 2
q=[3,1,4,2]; inv=sum(q[i]>q[j] for i in range(4) for j in range(i+1,4)); b=''
X=lambda i:90+(i-1)*110
for i,y in enumerate(q,1): b+=T(X(i),32,FA(i),21,INK,'font-weight="700"')+T(X(i),268,FA(i),21,INK,'font-weight="700"')+arrow(X(i),50,X(y),250,[BL,GR,RD,'#8a5a00'][i-1],2.4)
for i in range(4):
    for j in range(i+1,4):
        if q[i]>q[j]: t=(j-i)/((j-i)+(q[i]-q[j])); b+=f'<circle cx="{X(i+1)+t*(X(q[i])-X(i+1)):.1f}" cy="{50+200*t:.1f}" r="9" fill="none" stroke="{INK}" stroke-width="2"/>'
assert inv==3; save('crossings',510,300,b)
# 5: fifteen
def board(x,l):
    o=f'<rect x="{x-8}" y="12" width="256" height="256" rx="10" fill="{BR}"/>'
    for i,k in enumerate(l):
        a,c=x+(i%4)*60,20+(i//4)*60
        if k: o+=f'<rect x="{a+2}" y="{c+2}" width="56" height="56" rx="7" fill="{PAL[3] if x>200 and k in(14,15) else PAL[0]}"/>'+T(a+30,c+30,FA(k),24,INK,'font-weight="700"')
    return o
g=list(range(1,16))+[0]; h=g[:]; h[13],h[14]=15,14; save('fifteen',600,280,board(20,g)+board(340,h))
# 6: cosets on the clock
P=ring(170,170,120,12);O=ring(170,170,146,12); b=f'<circle cx="170" cy="170" r="120" fill="none" stroke="#ddd" stroke-width="2"/>'; C=[RD,BL,GR,'#8a5a00']
for k in range(4): b+=f'<polygon points="{" ".join("%.1f,%.1f"%P[k+4*j] for j in range(3))}" fill="{C[k]}" fill-opacity="{.16 if k==0 else .04}" stroke="{C[k]}" stroke-width="2.4"/>'
for i,(x,y) in enumerate(P): b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{C[i%4]}"/>'+T(*O[i],FA(i),18)
for k in range(4): s='، '.join(FA(k+4*j) for j in range(3)); b+=f'<circle cx="530" cy="{90+k*52}" r="9" fill="{C[k]}"/>'+T(440,90+k*52,'{'+s+'}',20,C[k],'direction="rtl"')
save('cosets',570,345,b)
# 7: table of D4 in the cosets of {e, rho^2}
R=tuple((i+1)%4 for i in range(4)); s=tuple(-i%4 for i in range(4)); m=lambda a,c:tuple(a[i] for i in c); rp=[(0,1,2,3)]
for _ in range(3): rp.append(m(R,rp[-1]))
E=[rp[0],rp[2],rp[1],rp[3],s,m(rp[2],s),m(rp[1],s),m(rp[3],s)]; N=['e',sup('ρ',2),'ρ',sup('ρ',3),'s',sup('ρ',2)+'<tspan dy="7">s</tspan>','ρs',sup('ρ',3)+'<tspan dy="7">s</tspan>']
op=lambda i,j:E.index(m(E[i],E[j])); assert all(op(i,j)//2==op(i^1,j)//2==op(i,j^1)//2==(i//2)^(j//2) for i in range(8) for j in range(8))
b=table(14,14,46,N,op,lambda k:PAL[k//2]); b+=f'<path d="{"".join(f"M{14+46*(1+2*k)} 60V428M60 {14+46*(1+2*k)}H428" for k in range(1,4))}" stroke="{BR}" stroke-width="2.4"/>'
save('quotient-table',440,440,b)
# 8: first isomorphism picture: Z12 -> Z4, layers are the cosets of the kernel
b=''
for k in range(4):
    y=50+k*62; b+=f'<rect x="40" y="{y-24}" width="250" height="48" rx="22" fill="{PAL[k]}" stroke="{BR}" stroke-width="1.4"/>'
    for j in range(3): b+=T(95+j*70,y,FA(k+4*j),21)
    b+=arrow(305,y,455,y,'#777')+f'<circle cx="492" cy="{y}" r="22" fill="{PAL[k]}" stroke="{BR}" stroke-width="1.8"/>'+T(492,y,FA(k),21,INK,'font-weight="700"')
b+=T(165,300,'ℤ₁₂',22)+T(492,300,'ℤ₄',22)+T(380,300,'f',22,INK,'font-style="italic"')
save('first-iso',560,325,b)
# 9: hexagon and two triangles
P=ring(190,170,135,6); b=f'<polygon points="{" ".join("%.1f,%.1f"%p for p in P)}" fill="#fff" stroke="{BR}" stroke-width="2.6"/>'
for k,c in ((0,RD),(1,BL)): b+=f'<polygon points="{" ".join("%.1f,%.1f"%P[k+2*j] for j in range(3))}" fill="{c}" fill-opacity=".13" stroke="{c}" stroke-width="2.4"/>'
for i,(x,y) in enumerate(ring(190,170,157,6)): b+=T(x,y,FA(i+1),19,[RD,BL][i%2],'font-weight="700"')
save('hexagon-two-triangles',380,345,b)
