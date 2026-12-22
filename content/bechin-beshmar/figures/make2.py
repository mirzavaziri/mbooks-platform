# the pictures of chapters 2 and 3; colourings and memberships are computed from the same data as check/ch2.py and check/ch3.py
import math,os
from itertools import combinations
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,CLAY,BLUE='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#c0392b','#2b4a8f'
def save(n,w,h,b): open(f'{H}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>')
def node(x,y,t,r=15): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{FILL}" stroke="{EDGE}" stroke-width="2"/><text x="{x:.1f}" y="{y+6:.1f}" font-size="17" font-style="italic" fill="{INK}" text-anchor="middle">{t}</text>'
def ring(n,cx,cy,R,start=0): return [(cx+R*math.sin(2*math.pi*i/n+start),cy-R*math.cos(2*math.pi*i/n+start)) for i in range(n)]
dist=lambda a,b,n:min((a-b)%n,(b-a)%n)
# chapter 2: the pentagon colouring of K5 (red = neighbours on the circle)
P=ring(5,160,150,110); b=''
for a,c in combinations(range(5),2):
    red=dist(a,c,5)==1; b+=f'<path d="M{P[a][0]:.1f} {P[a][1]:.1f}L{P[c][0]:.1f} {P[c][1]:.1f}" stroke="{CLAY if red else BLUE}" stroke-width="{3.2 if red else 2.2}"{"" if red else " stroke-dasharray=\"8 5\""}/>'
b+=''.join(node(x,y,i+1) for i,(x,y) in enumerate(P)); save('pentagon',320,290,b)
# the K8 colouring without red triangle or blue K4: red = distance 1 or 4
P=ring(8,170,170,130); b=''
for a,c in combinations(range(8),2):
    if dist(a,c,8) in (1,4): b+=f'<path d="M{P[a][0]:.1f} {P[a][1]:.1f}L{P[c][0]:.1f} {P[c][1]:.1f}" stroke="{CLAY}" stroke-width="3"/>'
b+=''.join(node(x,y,i) for i,(x,y) in enumerate(P)); save('k8-ramsey',340,340,b)
# chapter 3: the five clubs and six students; the four clubs on the left share only students 1, 2, 3
C=[('شطرنج',{1,2}),('نجوم',{2,3}),('موسیقی',{1,3}),('رباتیک',{1,2,3}),('تئاتر',{3,4,5,6})]
cx=lambda i:570-i*125; sx=lambda j:585-(j-1)*105; b=''  # right to left, like the table
for i,(nm,S) in enumerate(C):
    for j in S: b+=f'<path d="M{cx(i)} 70L{sx(j)} 210" stroke="{CLAY if i<4 else EDGE}" stroke-width="{2.6 if i<4 else 1.8}"/>'
b+=f'<rect x="{cx(3)-55}" y="22" width="{cx(0)-cx(3)+110}" height="76" rx="14" fill="none" stroke="{CLAY}" stroke-dasharray="7 5" stroke-width="1.8"/>'
for i,(nm,S) in enumerate(C): b+=f'<rect x="{cx(i)-48}" y="48" width="96" height="34" rx="8" fill="{"#f6d9d4" if i<4 else "#e6f1ec"}" stroke="{EDGE}" stroke-width="1.6"/><text x="{cx(i)}" y="71" font-size="16" font-family="Yekan Bakh, Tahoma, sans-serif" fill="{INK}" text-anchor="middle">{nm}</text>'
for j in range(1,7): b+=node(sx(j),222,j,17)
save('clubs',640,260,b); print('figures 2,3 ok')
