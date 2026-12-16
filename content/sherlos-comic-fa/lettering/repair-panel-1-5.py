"""Panel 5 of episode 1: the sculpture gets the same crossing as in panel 4, seven strands
meeting in one point (owner, 2026-12-16). usage: fix5.py <originals dir> <out dir>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
K, X0, Y0, X1, Y1 = 5, 1020, 240, 1260, 640
im = Image.open(f'{SRC}/ep1-p5.png').convert('RGB')
W, H = (X1-X0)*K, (Y1-Y0)*K
big = np.asarray(im.crop((X0, Y0, X1, Y1)).resize((W, H), 3)).astype(float)
J = (612, 440)

def at(a, x, y):
    x = np.clip(x, 0, W-1.01); y = np.clip(y, 0, H-1.01)
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = (x-i)[..., None], (y-j)[..., None]
    return (a[j, i]*(1-u)+a[j, i+1]*u)*(1-v)+(a[j+1, i]*(1-u)+a[j+1, i+1]*u)*v

def profile(c, d):
    """Colours across the strand at c (d: direction away from the seam), edge to edge."""
    d = np.array(d, float); d /= np.hypot(*d); n = np.array([-d[1], d[0]])
    t = np.arange(-100, 100.5, 0.5)
    s = np.arange(-5, 6)
    p = np.mean([at(big, c[0]+k*d[0]+t*n[0], c[1]+k*d[1]+t*n[1]) for k in s], 0)
    lum = p.sum(1)
    ends = []
    for sg in (-1, 1):
        o = np.argsort(sg*t, kind='stable'); tt, ll = t[o], lum[o]
        w = (sg*tt > 28) & (sg*tt < 85)
        m = np.argmin(np.where(w, ll, 1e9))           # the black outline
        m0 = m
        while m < len(tt)-1 and ll[m] < ll[m0]+45 and abs(tt[m]-tt[m0]) < 6: m += 1
        ends.append(tt[m])
    k = (t >= ends[0]) & (t <= ends[1])
    mid = (ends[0]+ends[1])/2
    _ = ('strand', c, 'width', round(ends[1]-ends[0]))
    return (c[0]+mid*n[0], c[1]+mid*n[1]), d, t[k]-mid, p[k]

def spline(pts):
    P = np.array([2*np.array(pts[0])-np.array(pts[1])]+[np.array(p) for p in pts]+[2*np.array(pts[-1])-np.array(pts[-2])], float)
    out = []
    for i in range(1, len(P)-2):
        n = int(np.hypot(*(P[i+1]-P[i]))/0.35)+2
        u = np.linspace(0, 1, n, endpoint=False)[:, None]
        a, b, c, d = P[i-1], P[i], P[i+1], P[i+2]
        out.append(0.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    q = np.concatenate(out)
    k = np.ones(161)/161; pad = np.pad(q, ((80, 80), (0, 0)), 'reflect', reflect_type='odd')
    return np.stack([np.convolve(pad[:, i], k, 'valid') for i in (0, 1)], 1)

def draw(cv, prof, pts, scale=1.0, taper=0.62, clip=None, flip=False):
    c, d, t, col = prof
    q = spline([(c[0]-14*d[0], c[1]-14*d[1])]+pts if c is not None else pts)
    g = np.gradient(q, axis=0); g /= np.hypot(g[:, 0], g[:, 1])[:, None]
    n = np.stack([-g[:, 1], g[:, 0]], 1)
    s = np.cumsum(np.hypot(*np.diff(q, axis=0, prepend=q[:1]).T)); left = s[-1]-s
    w = scale*np.where(left < 150, taper+(1-taper)*left/150, 1) if taper < 1 else np.full(len(s), scale)
    tf = np.linspace(t[0], t[-1], 420)
    cf = np.stack([np.interp(tf, t, col[:, i]) for i in range(3)], 1)
    if flip: cf = cf[::-1]
    for k in range(len(tf)):
        x = np.rint(q[:, 0]+n[:, 0]*tf[k]*w).astype(int); y = np.rint(q[:, 1]+n[:, 1]*tf[k]*w).astype(int)
        ok = (x >= 0) & (x < W) & (y >= 0) & (y < H)
        if clip is not None: ok[ok] = clip[y[ok], x[ok]]
        cv[y[ok], x[ok]] = cf[k]

def poly(p):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([tuple(q) for q in p], fill=255)
    return np.asarray(m) > 0

pA = profile((250, 192), (1, .22)); pB = profile((388, 115), (.17, 1)); pC = profile((868, 200), (-.58, .82))
pD = profile((322, 830), (.48, -.88)); pE = profile((672, 905), (-.3, -.95)); pF = profile((902, 860), (-.1, -1))
pG = profile((930, 603), (-1, .08))

erase = poly([(250,100),(322,100),(318,113),(462,106),(475,190),(700,330),(805,140),(930,235),(905,275),(790,440),(860,545),(930,540),(930,668),(905,668),(962,845),(840,866),(735,880),(738,888),(608,922),(520,700),(400,862),(388,880),(252,800),(300,735),(388,690),(388,580),(470,560),(432,470),(385,330),(250,262)])
R, G, B = big[..., 0], big[..., 1], big[..., 2]
gold = ((B < .22*R) & (R > 70)) | (R+G+B < 75) | (R > 170)
gold = np.asarray(Image.fromarray((gold*255).astype('uint8')).filter(ImageFilter.MaxFilter(17))) > 0
bad = gold | erase
bg = big.copy()
for x in range(200, 1000):
    ys = np.nonzero(~bad[20:1000, x])[0]+20
    if len(ys) > 5:
        ok = big[ys, x]
        for c in range(3):
            bg[20:1000, x, c] = np.interp(np.arange(20, 1000), ys, np.convolve(np.pad(ok[:, c], 12, 'edge'), np.ones(25)/25, 'valid'))
bgb = np.asarray(Image.fromarray(bg.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(float)
cv = big.copy(); cv[erase] = bgb[erase]
E8 = lambda p: [(200+x*.625, 1100+y*.625) for x, y in p]
clip = poly([(300,860),(640,860),(700,1101),(300,1101)]) | poly(E8([(165,0),(160,262),(786,616),(783,430),(768,250),(738,0)])) | poly(E8([(186,498),(738,828),(708,884),(380,1228),(228,830)])) | poly(E8([(446,1383),(655,1178),(508,1428),(480,1440)])) | poly([(380,J[1]),(760,J[1]),(700,861),(300,861)])
draw(cv, pG, [(800,640),(700,646),(590,640),(450,606)], taper=1)
pF = pF[:2]+profile((913, 1010), (0, -1))[2:]
hp = (None,)+pE[1:]
draw(cv, hp, [(560,2060),(549,1944),(537,1819),(522,1662),(508,1475),(498,1287),(488,1100),(497,900),(530,720),(576,570),J], scale=.84, clip=clip)
draw(cv, pA, [(370,222),(490,262),(580,330),(610,395),J], taper=.5)
draw(cv, pF, [(862,690),(770,550),(690,480),J])
draw(cv, pD, [(418,670),(510,545),J])
draw(cv, pE, [(632,750),(612,600),J])
draw(cv, pC, [(785,312),(705,392),J])
draw(cv, pB, [(400,225),(438,330),(520,408),J])
# the weld: the light of panel 4's crossing
yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot(xx-J[0], yy-J[1]); ang = np.arctan2(yy-J[1], xx-J[0])
a = np.exp(-(r/34)**2)*.95+np.exp(-(r/85)**2)*.28*(np.cos(ang*7+.6)*.5+.5)
cv = cv*(1-a[..., None].clip(0, 1))+np.array([255, 232, 150])*a[..., None].clip(0, 1)
cv = cv.clip(0, 255)
ch = np.abs(cv-big).sum(2) > 6
small = lambda a: np.asarray(Image.fromarray(a.astype('uint8')).resize((X1-X0, Y1-Y0), Image.BOX)).astype(float)
m = small(ch*255)/255 > .02
o = np.asarray(im).astype(float).copy(); o[Y0:Y1, X0:X1][m] = small(cv)[m]
Image.fromarray(o.astype('uint8')).save(f'{OUT}/ep1-p5.png')
