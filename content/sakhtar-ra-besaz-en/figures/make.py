#!/usr/bin/env python3
"""make.py : the figures of the English edition. The drawings are computed by the programs of the Persian edition (../../sakhtar-ra-besaz/figures/make*.py); here the digits are Latin, and the one picture that runs right to left in the Persian page (fig-ferrers) runs left to right. fig-k5-k33 is 40 units taller, so that the arc of K3,3 is not cut off."""
import glob, os, re
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../../sakhtar-ra-besaz/figures/'
CHANGES = {
 'make6.py': (("x0,y0=120,40", "x0,y0=40,40"), ("viewBox=\"0 0 {x0+n*c+40}", "viewBox=\"0 0 {x0+n*c+70}"),
              ("x=x0+(n-1-j)*c; y=y0+i*c   # right to left, as the table is read in Persian", "x=x0+j*c; y=y0+i*c"),
              ("x=\"{x0-24}\" y=\"{y0+i*c+c/2+7}\"", "x=\"{x0+n*c+24}\" y=\"{y0+i*c+c/2+7}\""),
              ("x=\"{x0+(n-1-j)*c+c/2}\"", "x=\"{x0+j*c+c/2}\"")),
 'make12.py': (("write(SVG(560,290,b))", "write(SVG(560,330,b))"),),  # the arc of K3,3 was cut off at the bottom (also in the Persian figure)
 'make9.py': (("({FA(lam[0])}، {FA(lam[1])})", "({FA(lam[0])}, {FA(lam[1])})"),),
}
for p in sorted(glob.glob(P + 'make*.py')):
    f = os.path.basename(p); s = open(p).read()
    s = s.replace('H=os.path.dirname(os.path.abspath(__file__))', f'H={H!r}', 1)
    s = s.replace("'۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c", 'c')
    for a, b in CHANGES.get(f, ()):
        if a not in s: raise SystemExit(f'{f}: not found: {a}')
        s = s.replace(a, b)
    assert not re.search('[؀-ۿ]', re.sub(r'#.*', '', s)), (f, re.findall('.{20}[؀-ۿ].{20}', s))
    exec(compile(s, f, 'exec'), {'__file__': H + '/' + f, '__name__': '__main__'})
for n in os.listdir(H):
    if n.endswith('.svg'): assert not re.search('[؀-ۿ]', open(f'{H}/{n}').read()), n
print(len([n for n in os.listdir(H) if n.endswith('.svg')]), 'figures')
