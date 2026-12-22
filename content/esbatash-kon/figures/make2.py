# the picture of chapter 2: the questioning rule for N=100, k=2, nine questions; every row is recomputed with check/lie.py
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../check')
from lie import win_sizes
INK,CLAY,MOSS,BLUE='#1f2a44','#c0392b','#1f6f5c','#2b4a8f'
k=2; W=win_sizes(k,R=10,amax=120); a0,a1,r=100,0,9; rows=[]
while a0+a1>k:
    x0,y0=(a0+1)//2,a0//2; SY=k*2**(r-1)-x0*r; SN=k*2**(r-1)-y0*r; x1=max(0,a1+x0-SN); assert x1<=min(a1,SY-y0)
    Y,Nn=(x0,x1+y0),(y0,a1-x1+x0); wY,wN=Y[0]*r+Y[1],Nn[0]*r+Nn[1]; assert W(*Y,r-1) and W(*Nn,r-1) and wY+wN==a0*(r+1)+a1
    rows.append(((a0,a1),r,a0*(r+1)+a1,k*2**r,Y,wY,Nn,wN)); (a0,a1),r=(Y if wY>=wN else Nn),r-1
assert (a0,a1)==(1,1) and len(rows)==9
b=''; RH=44; X=[20,180,300,420,580]
for j,t in enumerate(['state','r','weight','capacity','children (weight)']): b+=f'<text x="{X[j]}" y="22" font-size="15" font-style="italic" fill="{INK}">{t}</text>'
for i,((s0,s1),r,w,c,Y,wY,Nn,wN) in enumerate(rows):
    y=36+i*RH; full=(w==c)
    b+=f'<rect x="12" y="{y}" width="836" height="{RH-6}" rx="6" fill="{"#d6ebe4" if full else "#f3ecd9"}" stroke="{MOSS if full else "#6b5a2b"}" stroke-width="1.4"/>'
    b+=f'<text x="{X[0]}" y="{y+25}" font-size="17" fill="{INK}">({s0}, {s1})</text><text x="{X[1]}" y="{y+25}" font-size="17" fill="{INK}">{r}</text>'
    b+=f'<text x="{X[2]}" y="{y+25}" font-size="17" fill="{INK}">{w}</text><text x="{X[3]}" y="{y+25}" font-size="17" fill="{INK}">{c}</text>'
    hy=wY>=wN
    b+=f'<text x="{X[4]}" y="{y+25}" font-size="16" fill="{CLAY if hy else BLUE}">({Y[0]}, {Y[1]}) {wY}</text><text x="{X[4]+140}" y="{y+25}" font-size="16" fill="{BLUE if hy else CLAY}">({Nn[0]}, {Nn[1]}) {wN}</text>'
y=36+len(rows)*RH; b+=f'<text x="{X[0]}" y="{y+22}" font-size="17" fill="{INK}">(1, 1): two candidates, both written down</text>'
open(f'{H}/liar-spine.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {y+40}" font-family="Georgia, \'Times New Roman\', serif">{b}</svg>'); print('figures 2 ok')
