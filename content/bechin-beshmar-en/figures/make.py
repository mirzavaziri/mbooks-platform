#!/usr/bin/env python3
"""make.py : the figures of the English edition. The drawings are computed by the programs of the Persian edition (../../bechin-beshmar/figures/make*.py); here the digits are Latin, the words English, and the pictures that run right to left in the Persian page run left to right."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../../bechin-beshmar/figures/'
FONT = ('font-family="Yekan Bakh, Tahoma, sans-serif"', 'font-family="Georgia, serif"')
CHANGES = {
 'make.py': (),
 'make2.py': (("C=[('شطرنج',{1,2}),('نجوم',{2,3}),('موسیقی',{1,3}),('رباتیک',{1,2,3}),('تئاتر',{3,4,5,6})]", "C=[('chess',{1,2}),('astronomy',{2,3}),('music',{1,3}),('robotics',{1,2,3}),('theatre',{3,4,5,6})]"),
              ("cx=lambda i:570-i*125; sx=lambda j:585-(j-1)*105", "cx=lambda i:70+i*125; sx=lambda j:55+(j-1)*105"),
              ('x="{cx(3)-55}" y="22" width="{cx(0)-cx(3)+110}"', 'x="{cx(0)-55}" y="22" width="{cx(3)-cx(0)+110}"')),
 'make3.py': (),
 'make4.py': (("ox=(2-k)*pw", "ox=k*pw"), ("تقسیم {FA(k+1)}", "assignment {FA(k+1)}"),
              ("xs(3-i),60,'ک'+FA(i+1)", "xs(i),60,'W'+FA(i+1)"), ("node(xs(3-i),170,", "node(xs(i),170,"), ("M{xs(3-i)} 60L{xs(3-j)} 170", "M{xs(i)} 60L{xs(j)} 170"),
              ("if k<2: b+=f'<path d=\"M{ox+4} 40V190\"", "if k: b+=f'<path d=\"M{ox+4} 40V190\""),
              ("ox=(3-k)*pw+40", "ox=k*pw+40"), ("{FA(len(p))} بلوک", "{FA(len(p))} blocks")),
 'make5.py': (("s+=f'<rect x=\"{ox-(j+1)*c}\"", "s+=f'<rect x=\"{ox+j*c}\""),
              ("b=ferrers(con,170,'#e6f1ec')+ferrers(lam,400,FILL)+f'<path d=\"M210 70H250\"", "b=ferrers(lam,20,FILL)+ferrers(con,270,'#e6f1ec')+f'<path d=\"M180 70H240\""),
              ('<path d="M210 70l8 -5v10z"', '<path d="M180 70l8 -5v10z"'), ('<path d="M250 70l-8 -5v10z"', '<path d="M240 70l-8 -5v10z"')),
 'make6.py': (),
 'make7.py': (("cx=W*(5-i)+50", "cx=W*i+50"),),
}
for f, ch in CHANGES.items():
    s = open(P + f).read()
    s = s.replace('H=os.path.dirname(os.path.abspath(__file__))', f'H={H!r}', 1)
    s = re.sub(r"FA=lambda s:.*", 'FA=str', s); s = s.replace(*FONT)
    for a, b in ch:
        if a not in s: raise SystemExit(f'{f}: not found: {a}')
        s = s.replace(a, b)
    assert not re.search('[؀-ۿ]', re.sub(r'#.*', '', s)), (f, re.findall('.{20}[؀-ۿ].{20}', s))
    exec(compile(s, f, 'exec'), {'__file__': H + '/' + f})
for n in os.listdir(H):
    if n.endswith('.svg'): assert not re.search('[؀-ۿ]', open(f'{H}/{n}').read()), n
print(len([n for n in os.listdir(H) if n.endswith('.svg')]), 'figures')
