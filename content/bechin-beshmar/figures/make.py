# the pictures of chapter 1; trees, removal steps and circle drawings are computed, never typed by hand
import math,os
from itertools import combinations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,GREY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#7a7a7a'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
def node(x,y,t,r=15,fill=FILL,col=INK,fs=17): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{EDGE}" stroke-width="2"/><text x="{x:.1f}" y="{y+6:.1f}" font-size="{fs}" font-style="italic" fill="{col}" text-anchor="middle">{t}</text>'
def line(a,b,col=EDGE,w=2.4): return f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{col}" stroke-width="{w}"/>'
def is_tree(n,es):
    p=list(range(n+1))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in es:
        if f(a)==f(b): return False
        p[f(a)]=f(b)
    return True
def deg(es,v): return sum(v in e for e in es)

# 1. the sample graph of section 1.1
P={1:(150,60),2:(60,190),3:(240,190),4:(150,300)}; P[4]=(330,60)
E=[(1,2),(1,3),(1,4),(2,3)]
b=''.join(line(P[a],P[c]) for a,c in E)
for v,(x,y) in P.items(): b+=node(x,y,v,18)+f'<text x="{x+(26 if v!=2 else -26):.1f}" y="{y-20:.1f}" font-size="15" fill="{MOSS}" text-anchor="middle">{deg(E,v)}</text>'
save('sample-graph',400,240,b)

# 2. the sixteen trees on [4]: paths first, then stars
T=[es for es in combinations(list(combinations(range(1,5),2)),3) if is_tree(4,es)]; assert len(T)==16
T.sort(key=lambda es:(max(deg(es,v) for v in range(1,5)),es))
Q={1:(0,0),2:(1,0),3:(1,1),4:(0,1)}
b=''
for k,es in enumerate(T):
    ox,oy=20+(k%4)*165,20+(k//4)*150; s=95; pos={v:(ox+20+Q[v][0]*s,oy+20+Q[v][1]*s) for v in Q}
    star=max(deg(es,v) for v in Q)==3
    b+=f'<rect x="{ox}" y="{oy}" width="135" height="135" rx="10" fill="{"#e6f1ec" if star else "#fdf7e3"}" stroke="#ddd"/>'
    b+=''.join(line(pos[a],pos[c]) for a,c in es)+''.join(node(*pos[v],v,13,fs=15) for v in Q)
save('four-trees',680,620,b)

# 3. the Prüfer example: the tree, with the step in which every vertex is removed
E=[(1,5),(2,5),(4,5),(3,4),(4,6),(6,7)]
def prufer(n,es):
    es=set(es); alive=set(range(1,n+1)); code=[]; step={}
    while len(alive)>2:
        x=min(v for v in alive if sum(v in e for e in es)==1); e=next(e for e in es if x in e); y=e[0]+e[1]-x
        code.append(y); step[x]=len(code); es.remove(e); alive.remove(x)
    return code,step
code,step=prufer(7,E); assert code==[5,5,4,4,6]
P={1:(70,70),2:(70,230),5:(190,150),4:(330,150),3:(330,40),6:(470,150),7:(600,150)}
b=''.join(line(P[a],P[c]) for a,c in E)
for v,(x,y) in P.items():
    b+=node(x,y,v,19,fill=FILL if v in step else '#cfe3dc')
    if v in step: b+=f'<circle cx="{x+20:.1f}" cy="{y+22:.1f}" r="11" fill="{CLAY}"/><text x="{x+20:.1f}" y="{y+27:.1f}" font-size="13" fill="#fff" text-anchor="middle">{step[v]}</text>'
save('prufer-steps',670,280,b)

# 4. three circles: the four drawings come from the rooted unlabelled trees on 4 vertices
def rooted(m):  # canonical strings of rooted unlabelled trees with m vertices
    if m==1: return ['()']
    out=set()
    def parts(rest,mx,acc):
        if rest==0: out.add('('+''.join(sorted(acc))+')'); return
        for k in range(min(rest,mx),0,-1):
            for t in rooted(k): parts(rest-k,k,acc+[t])
    parts(m-1,m-1,[]); return sorted(out)
R=rooted(4); assert len(R)==4
def kids(s):
    s=s[1:-1]; out=[]; d=0; st=0
    for i,c in enumerate(s):
        d+=1 if c=='(' else -1
        if d==0: out.append(s[st:i+1]); st=i+1
    return out
def width(s): k=kids(s); return 1 if not k else sum(width(c) for c in k)+.25*(len(k)-1)+.5
def circles(s,x,y,u,depth=0):  # draws the children of s side by side inside the box of width width(s)*u centred at x
    o=''; k=kids(s); tot=sum(width(c) for c in k)+.25*(len(k)-1); cx=x-tot*u/2
    for c in k:
        w=width(c); r=w*u/2; cc=cx+r
        o+=f'<circle cx="{cc:.1f}" cy="{y:.1f}" r="{r-3:.1f}" fill="none" stroke="{[CLAY,MOSS,"#2b4a8f"][depth%3]}" stroke-width="2.4"/>'+circles(c,cc,y,u,depth+1); cx+=(w+.25)*u
    return o
def tree(s,x,y,dx=34,dy=42,root=True):
    o=''; k=kids(s); n=len(k); xs=[x+(i-(n-1)/2)*dx*max(1,width(c)) for i,c in enumerate(k)]
    for c,xx in zip(k,xs): o+=line((x,y),(xx,y+dy))+tree(c,xx,y+dy,dx*.8,dy,False)
    return o+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if root else 6}" fill="{INK if root else FILL}" stroke="{EDGE}" stroke-width="2"/>'
order=sorted(R,key=lambda s:(-len(kids(s)),-len(kids(kids(s)[0])),s)); b=''
for i,s in enumerate(order):
    ox=95+(3-i)*190; u=150/max(width(s),2.2)
    b+=f'<rect x="{ox-85}" y="10" width="170" height="330" rx="12" fill="#fdfbf3" stroke="#ddd"/>'+circles(s,ox,105,u)+tree(s,ox,205)
save('three-circles',760,350,b)
print('figures ok')
