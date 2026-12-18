# the pictures of chapter 1; every position is computed from the motions, never typed by hand
import math,os
H=os.path.dirname(os.path.abspath(__file__))
M={'e':(1,2,3),'r':(2,3,1),'r²':(3,1,2),'s₁':(1,3,2),'s₂':(3,2,1),'s₃':(2,1,3)}
COL={'A':'#c0392b','B':'#1f6f5c','C':'#2b4a8f'}
def tri(cx,cy,R,perm,flip,label=None,sub=None):
    P=[(cx+R*math.cos(math.radians(a)),cy-R*math.sin(math.radians(a))) for a in (90,210,330)]  # places 1,2,3 anticlockwise
    at={perm[i]-1:'ABC'[i] for i in range(3)}
    s='<polygon points="%s" fill="%s" stroke="#6b5a2b" stroke-width="2.2" stroke-linejoin="round"/>'%(' '.join('%.1f,%.1f'%p for p in P),'#cfe3dc' if flip else '#fbeec2')
    for i,(x,y) in enumerate(P):
        ix,iy=cx+(x-cx)*.58,cy+(y-cy)*.58; ox,oy=cx+(x-cx)*1.24,cy+(y-cy)*1.24
        s+='<text x="%.1f" y="%.1f" font-size="21" font-weight="700" fill="%s" text-anchor="middle">%s</text>'%(ix,iy+7,COL[at[i]],at[i])
        s+='<text x="%.1f" y="%.1f" font-size="14" fill="#7a7a7a" text-anchor="middle">%d</text>'%(ox,oy+5,i+1)
    if label: s+='<text x="%.1f" y="%.1f" font-size="22" font-style="italic" fill="#1f2a44" text-anchor="middle">%s</text>'%(cx,cy+R*1.24,label)
    return s
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
b=''
for k,(n,p) in enumerate(M.items()):
    b+=tri(110+(k%3)*200,95+(k//3)*215,68,p,k>2,n)
save('six-motions',620,420,b)
mul=lambda x,y:tuple(x[y[i]-1] for i in range(3))
def arrow(x1,x2,y,t): return f'<path d="M{x1} {y}H{x2-9}" stroke="#444" stroke-width="2"/><path d="M{x2} {y}l-11 -6v12z" fill="#444"/><text x="{(x1+x2)/2}" y="{y-10}" font-size="21" font-style="italic" text-anchor="middle" fill="#1f2a44">{t}</text>'
b=''
for k,(a,c) in enumerate((('s₁','r'),('r','s₁'))):
    y=95+k*205; f=mul(M[c],M[a]); nm=[n for n,p in M.items() if p==f][0]
    b+=tri(90,y,62,M['e'],False)+arrow(165,245,y,a)+tri(320,y,62,M[a],a[0]=='s')+arrow(395,475,y,c)+tri(550,y,62,f,nm[0]=='s')+f'<text x="650" y="{y+8}" font-size="23" font-style="italic" fill="#1f2a44" text-anchor="middle">= {nm}</text>'
save('two-orders',700,385,b)
b='<rect x="60" y="60" width="180" height="180" fill="#fbeec2" stroke="#6b5a2b" stroke-width="2.2"/><g stroke="#2b4a8f" stroke-width="1.8" stroke-dasharray="7 6"><path d="M150 30V270M30 150H270M35 35L265 265M265 35L35 265"/></g>'
for x,y,t in ((48,82,1),(48,230,2),(252,230,3),(252,82,4)): b+=f'<text x="{x-8 if x<100 else x+8}" y="{y+4}" font-size="16" fill="#555" text-anchor="middle">{t}</text>'
b+='<rect x="370" y="90" width="240" height="120" fill="#cfe3dc" stroke="#1f6f5c" stroke-width="2.2"/><g stroke="#2b4a8f" stroke-width="1.8" stroke-dasharray="7 6"><path d="M490 55V245M335 150H645"/></g>'
for x,y,t in ((358,84,1),(358,228,2),(622,228,3),(622,84,4)): b+=f'<text x="{x}" y="{y}" font-size="16" fill="#555" text-anchor="middle">{t}</text>'
save('square-rectangle',680,300,b)
