#!/usr/bin/env python3
"""make.py : the figures of the English edition. The drawings are computed by ../../amal-kon/figures/make2.py; here the digits are Latin and the few words English. Chapter 1 has no words and is copied."""
import os, re, shutil
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../../amal-kon/figures/'
s = open(P + 'make2.py').read()
for a, b in (("H=os.path.dirname(os.path.abspath(__file__)); ", f"H={H!r}; "), ("FA=lambda s:''.join('۰۱۲۳۴۵۶۷۸۹'[int(c)] if c.isdigit() else c for c in str(s))", 'FA=str'),
             ("'جهش '+FA(st),18,INK,'direction=\"rtl\"'", "'jumps of '+['','','','','','five','','','eight'][st],18,INK"), ("'آینه‌ی اول',16,BL,'direction=\"rtl\"'", "'first mirror',16,BL"),
             ("'آینه‌ی دوم',16,BL,'direction=\"rtl\"'", "'second mirror',16,BL"), ("'، '.join", "', '.join"), ("20,C[k],'direction=\"rtl\"'", '20,C[k]')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
assert not re.search('[؀-ۿ]', s); exec(compile(s, 'make2', 'exec'), {})
for n in ('six-motions', 'two-orders', 'square-rectangle'): shutil.copy(P + n + '.svg', H)
# the label of the second mirror and P″ lie above the frame in the Persian drawing
m = open(H + '/two-mirrors.svg').read(); a = 'viewBox="0 0 560 320"'; assert a in m; open(H + '/two-mirrors.svg', 'w').write(m.replace(a, 'viewBox="0 -42 560 362"'))
for n in os.listdir(H):
    if n.endswith('.svg'): assert not re.search('[؀-ۿ]', open(f'{H}/{n}').read()), n
print(len([n for n in os.listdir(H) if n.endswith('.svg')]), 'figures')
