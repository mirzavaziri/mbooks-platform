"""Repairs two comic panels so that the drawing agrees with the puzzle (owner, 2026-12-16).
ep1-p4: a seventh strand at the crossing. ep2-p3: 40 seats (6+7+8+9+10): the eleventh seat of
the back row with its pupil, and the two half seats at the ends of rows 3 and 4, become carpet.
usage: fix.py <originals dir> <out dir>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
K = 4

def interp(y, pts):
    return np.interp(y, [p[0] for p in pts], [p[1] for p in pts])

def strand():
    im = Image.open(f'{SRC}/ep1-p4.png').convert('RGB')
    X0, Y0, X1, Y1 = 1030, 240, 1300, 660
    big = np.asarray(im.crop((X0, Y0, X1, Y1)).resize(((X1-X0)*K, (Y1-Y0)*K), 3)).astype(float)
    ml = [(150,222),(200,227),(250,235),(350,250),(430,268),(520,294),(600,316),(700,345),(800,370),(900,390),(1000,401),(1120,405)]
    mr = [(150,300),(200,318),(250,335),(350,360),(430,385),(520,414),(600,436),(700,466),(800,490),(900,507),(1000,517),(1120,521)]
    ri = [(150,290),(205,330),(250,402),(300,467),(350,520),(400,557),(450,588),(500,613),(600,643),(700,653),(800,645),(900,621),(1000,580),(1120,528)]
    out = big.copy()
    for y in range(205, 1115):
        l, r, e = interp(y, ml), interp(y, mr), interp(y, ri)
        w = (r-l)*0.8
        c = (r+e)/2
        nl, nr = c-w/2, c+w/2
        for x in range(int(max(nl, r-2)), int(min(nr, e+2))+1):
            u = (x-nl)/(nr-nl)
            sx = l+u*(r-l)
            i = int(sx); f = sx-i
            sy = y
            out[y, x] = big[sy, i]*(1-f)+big[sy, i+1]*f
    # clean outlines on both sides of the new strand
    ys = np.arange(205, 1115)
    def smooth(v):
        k = np.hanning(81); k /= k.sum()
        return np.convolve(np.pad(v, 40, 'edge'), k, 'valid')
    L, R, E = (interp(ys, q) for q in (ml, mr, ri))
    for side in (-1, 1):
        line = smooth((R+E)/2+side*(R-L)*0.4)
        for n, y in enumerate(ys):
            lo, hi = R[n]-1, E[n]+2
            for x in range(int(line[n])-9, int(line[n])+10):
                if not lo <= x <= hi: continue
                t = side*(x-line[n])       # > 0 outside the strand
                if t > 1.5: 
                    if t < 9: out[y, x] = big[y, x]
                    continue
                if t > -6.5: out[y, x] = (14, 9, 6)
    a = np.asarray(im).astype(float).copy()
    d = np.abs(out-big).sum(2) > 0
    small = np.asarray(Image.fromarray(out.clip(0,255).astype('uint8')).resize((X1-X0, Y1-Y0), Image.BOX)).astype(float)
    m = np.asarray(Image.fromarray((d*255).astype('uint8')).resize((X1-X0, Y1-Y0), Image.BOX)) > 0
    a[Y0:Y1, X0:X1][m] = small[m]
    Image.fromarray(a.astype('uint8')).save(f'{OUT}/ep1-p4.png')

def mask_of(size, poly):
    m = Image.new('L', (size[0]*K, size[1]*K), 0)
    ImageDraw.Draw(m).polygon([(x*K, y*K) for x, y in poly], fill=255)
    return np.asarray(m.resize(size, Image.BOX)).astype(float)/255

def blur(a, s):
    return np.stack([np.asarray(Image.fromarray(a[..., c].astype('float32'), 'F').filter(ImageFilter.GaussianBlur(s)) if False else
                     Image.fromarray(a[..., c].clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(s))).astype(float) for c in range(3)], 2)

def cinema():
    im = Image.open(f'{SRC}/ep2-p3.png').convert('RGB')
    a = np.asarray(im).astype(float)
    H, W = a.shape[:2]
    low = blur(a, 10)
    # the squiggles of the open floor behind the last row, without its lighting
    fx0, fy0, fx1, fy1 = 830, 1012, 1390, 1080
    tex = (a-low)[fy0:fy1, fx0:fx1]
    th, tw = tex.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    def carpet(anchors, ox, oy, gain=1.0):
        num, den = np.zeros((H, W, 3)), np.zeros((H, W, 1))
        for (px, py) in anchors:
            col = a[py-5:py+6, px-5:px+6].reshape(-1, 3).mean(0)
            w = 1/(((xx-px)**2+(yy-py)**2)[..., None]+60.)
            num += w*col; den += w
        u, v = (xx+ox) % (2*tw), (yy+oy) % (2*th)
        u = np.where(u >= tw, 2*tw-1-u, u); v = np.where(v >= th, 2*th-1-v, v)
        return num/den+gain*tex[v, u]
    out = a.copy()
    def put(layer, m):
        nonlocal out
        m = m[..., None]
        out = out*(1-m)+layer*m
    def band(poly, x_from, x_to, slope):
        """The gold step edge, carried on to the left along its own slope."""
        m = mask_of((W, H), poly)
        ys, xs = np.nonzero(m > 0)
        lay = out.copy()
        n = x_to-x_from
        for y, x in zip(ys, xs):
            k = (x_from-x) % (2*n); k = k if k < n else 2*n-1-k
            sx = x_from+k
            sy = y+slope*(sx-x); i = int(np.floor(sy)); f = sy-i
            lay[y, x] = a[i, sx]*(1-f)+a[i+1, sx]*f
        put(lay, m)
    B2 = lambda p: [(1040+x/3, 620+y/3) for x, y in p]
    B3 = lambda p: [(200+x/4, 560+y/4) for x, y in p]
    B4 = lambda p: [(1040+x/4, 560+y/4) for x, y in p]
    o = lambda p: [(int(round(x)), int(round(y))) for x, y in p]
    # back row, eleventh seat
    P = B2([(526,690),(590,630),(655,560),(655,465),(865,465),(870,640),(905,680),(968,750),(972,1000),(950,1146),(880,1150),(700,1175),(576,1172),(577,1014),(590,1006),(590,950),(579,942),(582,800),(566,768),(548,758),(548,700)])
    M = mask_of((W, H), P)
    put(carpet(o(B2([(600,560),(620,430),(900,620),(940,700),(580,610)])), 37, 11), M)
    low_m = M*(yy > 620+(842-0.1*(0))/3-0.03*(xx-1231))
    put(carpet(o(B2([(1010,900),(1060,1000),(990,1030),(1080,860)])), 210, 40), low_m)
    under = M*(yy > 620+(1124-0.11*((xx-1040)*3-575))/3)
    put(carpet(o(B2([(700,1200),(850,1195),(960,1170),(600,1200)])), 90, 63), under)
    up = lambda x, y0: y0-0.095*(x-940)
    lo = lambda x, y0: y0-0.105*(x-940)
    def clip(poly_top, poly_bot, f):
        xs = [540, 980]
        return B2([(xs[0], f(xs[0], poly_top)), (xs[1], f(xs[1], poly_top)), (xs[1], f(xs[1], poly_bot)), (xs[0], f(xs[0], poly_bot))])
    def clipped_band(poly, slope, x_from, x_to):
        nonlocal out
        before = out.copy()
        band(poly, x_from, x_to, slope)
        out = before*(1-M[..., None])+out*M[..., None]
    clipped_band(clip(745, 812, up), -0.095, 1040+975//3, 1040+1045//3)
    clipped_band(clip(1080, 1130, lo), -0.105, 1040+985//3, 1040+1090//3)
    # row 4, the half seat at its left end
    P = B3([(206,385),(262,362),(420,382),(470,420),(487,452),(470,480),(468,520),(490,600),(480,583),(440,562),(400,562),(360,585),(325,622),(310,665),(324,700),(321,735),(345,760),(300,790),(245,790),(225,700),(208,610)])
    put(carpet(o(B3([(180,450),(170,560),(170,660),(420,350),(190,700),(330,330)])), 300, 20), mask_of((W, H), P))
    # row 3, the half seat at its left end
    P = B3([(622,100),(626,70),(660,32),(700,27),(760,36),(848,68),(846,108),(828,130),(826,180),(834,285),(818,300),(822,345),(790,340),(738,312),(735,300),(768,270),(772,235),(765,215),(782,180),(786,140),(770,110),(735,90),(690,84),(650,90)])
    M4 = mask_of((W, H), P)
    put(carpet(o(B3([(560,110),(600,30),(540,200),(700,20)])), 60, 5), M4)
    before = out.copy()
    g = lambda x, y0: y0+0.27*(x-600)
    band(B3([(615, g(615,50)), (845, g(845,50)), (845, g(845,74)), (615, g(615,74))]), 200+520//4, 200+610//4, 0.27)
    out = before*(1-M4[..., None])+out*M4[..., None]
    # row 2, the half seat at its left end
    R2 = lambda p: [(430+x/8, 480+y/8) for x, y in p]
    P = R2([(205,250),(215,205),(255,172),(330,172),(480,212),(540,250),(552,285),(522,320),(512,400),(516,470),(500,500),(440,480),(418,460),(442,390),(425,320),(385,275),(330,250),(270,245)])
    M5 = mask_of((W, H), P)
    put(carpet(o(R2([(440,110),(330,120),(470,570),(440,540)])), 20, 44), M5)
    before = out.copy()
    h = lambda x, y0: y0+0.28*(x-200)
    band(R2([(205, h(205,178)), (556, h(556,178)), (556, h(556,222)), (205, h(205,222))]), 430+104//8, 430+212//8, 0.28)
    out = before*(1-M5[..., None])+out*M5[..., None]
    # row 3, the half seat at its right end
    P = B4([(296,330),(330,295),(470,288),(530,300),(550,340),(548,440),(536,440),(530,415),(490,385),(440,371),(395,378),(355,410),(338,455),(345,500),(350,560),(385,597),(340,622),(303,632),(301,520),(292,500)])
    M3 = mask_of((W, H), P)
    put(carpet(o(B4([(600,310),(590,350),(590,480),(600,520),(450,265)])), 130, 33), M3)
    before = out.copy()
    f = lambda x, y0: y0-0.115*(x-560)
    band(B4([(290, f(290,399)), (552, f(552,399)), (552, f(552,424)), (290, f(290,424))]), 1040+570//4, 1040+700//4, -0.115)
    out = before*(1-M3[..., None])+out*M3[..., None]
    Image.fromarray(out.clip(0, 255).astype('uint8')).save(f'{OUT}/ep2-p3.png')

strand(); cinema()
