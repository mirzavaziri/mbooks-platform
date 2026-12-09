from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random
random.seed(8)
S=2; W,H=1400*S,2034*S
im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
hor=int(H*0.62)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
top=(18,32,74); mid=(78,74,140); low=(246,178,120)
for y in range(hor):
    t=y/hor
    c=lerp(top,mid,t/0.6) if t<0.6 else lerp(mid,low,(t-0.6)/0.4)
    d.line([(0,y),(W,y)],fill=c)
for y in range(hor,H):
    t=(y-hor)/(H-hor)
    d.line([(0,y),(W,y)],fill=lerp((60,110,150),(12,40,70),t))
# stars
for _ in range(140):
    x=random.randrange(W); y=random.randrange(int(hor*0.5)); r=random.choice([2,3,4])
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,240,210))
# sun glow at horizon
sun=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sun)
sx,sy=int(W*0.72),hor
for r,a in [(420,40),(300,60),(200,110),(130,255)]:
    sd.ellipse([sx-r*S//2,sy-r*S//2,sx+r*S//2,sy+r*S//2],fill=(255,214,150,a))
sun=sun.filter(ImageFilter.GaussianBlur(18))
im.paste(sun,(0,0),sun); d=ImageDraw.Draw(im)
# island hill
ix0,ix1=int(W*0.12),int(W*0.92)
pts=[(ix0,hor)]
for i in range(41):
    t=i/40; x=ix0+(ix1-ix0)*t
    y=hor-int(110*S*math.sin(math.pi*t)**0.7)
    pts.append((x,y))
pts.append((ix1,hor))
isl=(32,48,88)
d.polygon(pts,fill=isl)
GF='/usr/share/fonts/opentype/ebgaramond/'
def font(n,sz): return ImageFont.truetype(GF+n,sz)
# skyline: buildings with symbols
bl=[(0.20,60,170,'Σ'),(0.27,50,250,'π'),(0.335,70,330,'79'),(0.41,46,210,'∞'),(0.47,60,420,'∫'),(0.545,54,280,'!'),(0.61,72,360,'√'),(0.685,48,230,'{ }'),(0.75,58,190,'%'),(0.81,44,150,'÷')]
for fx,bw,bh,sym in bl:
    x=int(W*fx); bw*=S; bh*=S
    base=hor-int(110*S*math.sin(math.pi*((x-ix0)/(ix1-ix0)))**0.7)+20*S
    col=(44+random.randint(0,20),62+random.randint(0,20),112+random.randint(0,20))
    d.rectangle([x,base-bh,x+bw,base],fill=col)
    # windows
    for wy in range(base-bh+26*S,base-30*S,26*S):
        for wx in range(x+10*S,x+bw-14*S,18*S):
            if random.random()<0.55: d.rectangle([wx,wy,wx+7*S,wy+11*S],fill=(255,206,120))
    f=ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf',int(bw*1.1) if len(sym)==1 else int(bw*0.75))
    tw=d.textlength(sym,font=f)
    d.text((x+bw/2-tw/2,base-bh-bw*1.45),sym,font=f,fill=(255,226,170))
# reflection shimmer
for i in range(60):
    y=hor+random.randint(8,int(300*S)); x=sx+random.randint(-260*S,260*S)*(1-(y-hor)/(320*S))*1
    L=random.randint(30,110)*S
    d.line([(x-L/2,y),(x+L/2,y)],fill=(255,200,140),width=3*S)
# waves
for k in range(26):
    y0=hor+60*S+k*42*S
    amp=6*S+k*0.6*S
    pts=[(x,y0+amp*math.sin(x/(70*S)+k)) for x in range(0,W+20,20)]
    d.line(pts,fill=(150,200,220) if k%2 else (110,170,200),width=2*S)
# boat (launch) foreground
bx,by=int(W*0.30),int(H*0.80)
hull=[(bx-230*S,by),(bx+250*S,by),(bx+190*S,by+90*S),(bx-200*S,by+90*S)]
d.polygon(hull,fill=(196,62,52))
d.rectangle([bx-230*S,by-12*S,bx+250*S,by+4*S],fill=(240,232,214))
d.rectangle([bx-120*S,by-130*S,bx+80*S,by-12*S],fill=(240,232,214))
for wx in range(bx-100*S,bx+60*S,52*S): d.rectangle([wx,by-110*S,wx+34*S,by-74*S],fill=(70,110,150))
d.rectangle([bx-60*S,by-210*S,bx-40*S,by-130*S],fill=(60,60,70))
# flag with a P-like proof sign
d.polygon([(bx-40*S,by-210*S),(bx+50*S,by-190*S),(bx-40*S,by-168*S)],fill=(255,206,90))
# two figures on deck (tall and short)
for fx,h in [(bx+130*S,96*S),(bx+180*S,64*S)]:
    d.ellipse([fx-14*S,by-12*S-h-28*S,fx+14*S,by-12*S-h],fill=(28,34,52))
    d.rounded_rectangle([fx-17*S,by-12*S-h,fx+17*S,by-12*S],radius=10*S,fill=(28,34,52))
# wake
for i in range(5):
    d.arc([bx+150*S-i*10*S,by+60*S+i*16*S,bx+700*S+i*60*S,by+120*S+i*24*S],180,260,fill=(220,240,250),width=3*S)
# title
def ctext(txt,f,y,fill):
    tw=d.textlength(txt,font=f); d.text(((W-tw)/2,y),txt,font=f,fill=fill)
ctext('A Journey to',font('EBGaramond12-Italic.otf',110*S),150*S,(255,230,190))
ctext('Arithland',font('EBGaramond12-Bold.otf',250*S),250*S,(255,244,225))
d.line([(W/2-260*S,560*S),(W/2+260*S,560*S)],fill=(255,206,120),width=3*S)
ctext('A story with thirty problems to solve',font('EBGaramond12-Italic.otf',52*S),590*S,(236,220,236))
ctext('Madjid Mirzavaziri',font('EBGaramond12-Regular.otf',92*S),H-200*S,(255,244,225))
im=im.resize((W//S,H//S),Image.LANCZOS)
im.save('journey-cover-en.jpg',quality=90)
im.resize((350,508)).save('/tmp/claude-0/-root-EducationMarket/ea2fe370-dee2-450c-8045-fd235234e077/scratchpad/cen.jpg')
