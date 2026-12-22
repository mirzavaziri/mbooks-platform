# the pictures of chapter 9: a reduced echelon matrix and its partition in a box, and a Maya diagram with its partition
import os
H=os.path.dirname(os.path.abspath(__file__))
INK,EDGE,FILL,MOSS,BLUE,ROSE,GREY='#1f2a44','#6b5a2b','#fbeec2','#1f6f5c','#2b4a8f','#b5525c','#c9c2b0'
FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s)).replace('-','−')
SVG=lambda w,h,b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'
# 1. the echelon matrix with pivots in columns 2 and 4 of F_q^5, and the partition (2,1) in the 2x3 box
n,k,piv=5,2,[2,4]
rows=[]
for i,c in enumerate(piv,1):
    r=[]
    for j in range(1,n+1):
        r.append('1' if j==c else '0' if j<c or j in piv else '*')
    rows.append(r)
lam=[n-k-(c-i) for i,c in enumerate(piv,1)]; assert lam==[2,1] and sum(x=='*' for r in rows for x in r)==3
b=''; s=56; x0,y0=40,70
for j in range(n): b+=f'<text x="{x0+j*s+s/2}" y="{y0-18}" font-size="17" fill="{GREY}" text-anchor="middle">{FA(j+1)}</text>'
for i,r in enumerate(rows):
    for j,v in enumerate(r):
        col=BLUE if v=='1' else ROSE if v=='*' else INK
        b+=f'<rect x="{x0+j*s+3}" y="{y0+i*s+3}" width="{s-6}" height="{s-6}" rx="7" fill="{FILL if v!="0" else "#fff"}" stroke="{EDGE if v!="0" else GREY}" stroke-width="2"/>'
        b+=f'<text x="{x0+j*s+s/2}" y="{y0+i*s+s/2+8}" font-size="{34 if v=="*" else 24}" fill="{col}" text-anchor="middle" font-weight="{"bold" if v!="0" else "normal"}">{FA(v) if v!="*" else "∗"}</text>'
bx=x0+n*s+90
for i in range(k):
    for j in range(n-k):
        on=j<lam[i]
        b+=f'<rect x="{bx+j*s}" y="{y0+i*s}" width="{s}" height="{s}" fill="{ROSE if on else "#fff"}" fill-opacity="{0.75 if on else 1}" stroke="{EDGE}" stroke-width="2"/>'
b+=f'<text x="{bx+(n-k)*s/2}" y="{y0+k*s+40}" font-size="19" fill="{INK}" text-anchor="middle">λ = ({FA(lam[0])}، {FA(lam[1])})</text>'
b+=f'<line x1="{x0+n*s+20}" y1="{y0+s}" x2="{bx-20}" y2="{y0+s}" stroke="{GREY}" stroke-width="3" marker-end="url(#ar)"/>'
b='<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c9c2b0"/></marker></defs>'+b
open(f'{H}/echelon-box.svg','w').write(SVG(bx+(n-k)*s+30,y0+k*s+70,b))
# 2. a Maya diagram of charge 1: S = {4, 1, -1, -2, ...}, partition (3, 1)
S={4,1}|set(range(-30,0)); kk=1
srt=sorted([x for x in S if x>=-6],reverse=True)
lam=[s_-(kk-i) for i,s_ in enumerate(srt)]; lam=[x for x in lam if x]; assert lam==[3,1]
b=""; s=58; x0=80; cy=90; lo,hi=-5,6
b+=f'<line x1="{x0-20}" y1="{cy}" x2="{x0+(hi-lo)*s+20}" y2="{cy}" stroke="{GREY}" stroke-width="2"/>'
zx=x0+(0-lo)*s+s/2
b+=f'<line x1="{zx}" y1="{cy-45}" x2="{zx}" y2="{cy+45}" stroke="{EDGE}" stroke-width="2" stroke-dasharray="5 4"/>'
for t in range(lo,hi+1):
    cx=x0+(t-lo)*s; on=t in S
    b+=f'<circle cx="{cx}" cy="{cy}" r="18" fill="{MOSS if on else "#fff"}" stroke="{EDGE}" stroke-width="2"/>'
    b+=f'<text x="{cx}" y="{cy+48}" font-size="17" fill="{INK}" text-anchor="middle" direction="ltr">{FA(t)}</text>'
b+=f'<text x="{x0-30}" y="{cy+6}" font-size="22" fill="{INK}" text-anchor="end">…</text>'
open(f'{H}/maya-diagram.svg','w').write(SVG(x0+(hi-lo)*s+50,cy+75,b))
