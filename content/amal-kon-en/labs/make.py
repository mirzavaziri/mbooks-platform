#!/usr/bin/env python3
"""make.py : shell (heading, style, group library) around each X.body.html -> X.html, as in ../../amal-kon/labs/make.py; title and opening text come from the book. The group library is the one of the Persian edition with English names."""
import glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); P = D + '/../../amal-kon/labs/'; sys.argv[1:] = ['/dev/null']
S = '\n'.join(open(f).read() for f in sorted(glob.glob(D + '/../src/*.md')))
src = open(D + '/../../shomordaniha/labs/make.py').read(); css = re.search(r'<style>\n(.*?)</style>', src, re.S)[1].replace('{{', '{').replace('}}', '}') + re.search(r"replace\('\}\}','\}'\)\+'''(.*?)'''", open(P + 'make.py').read(), re.S)[1]
lib = open(P + 'groups.js').read()
for a, b in (('چرخش‌های مربع (Z₄)', 'turns of the square (Z₄)'), ('گروه کلاین', 'Klein group (V)'), ('حرکت‌های مثلث (D₃)', 'motions of the triangle (D₃)'), ('حرکت‌های مربع (D₄)', 'motions of the square (D₄)'),
             ('چهارگان‌ها (Q₈)', 'quaternions (Q₈)'), ('حرکت‌های شش‌ضلعی (D₆)', 'motions of the hexagon (D₆)'), ('جایگشت‌های زوج چهار حرف (A₄)', 'even permutations of four letters (A₄)')):
    assert lib.count(a) == 1, a; lib = lib.replace(a, b)
curl = lambda s: re.sub(r"(?<=\w)'(?=\w)", '’', s)
for f in sorted(glob.glob(D + '/*.body.html')):
    i = os.path.basename(f)[:-10]; m = re.search(r'^::: lab #' + i + r' "(.*?)"\n(.*?)\n:::', S, re.M | re.S); b = open(f).read().strip().replace('LAB_ID', i)
    l = lib if 'G.' in b else next(x for x in lib.split('\n') if x.startswith('var PAL')) + '\n' if 'PAL' in b else ''
    b = b.replace('<script>(function(){', '<script>(function(){' + l, 1)
    h = f'<div class="lab" id="{i}">\n<div class="lab-head"><span class="lab-kicker">Interactive lab</span><h3>{curl(m[1])}</h3></div>\n<style>\n{css.replace("{ID}", i)}#{i} th{{text-transform:none!important;font-variant:normal!important;letter-spacing:0!important;font-family:inherit!important}}</style>\n<p>{curl(m[2])}</p>\n<div data-lab-body>\n{b}\n</div>\n</div>\n'
    assert not re.search('[؀-ۿ]', h), re.search('.{30}[؀-ۿ].{30}', h)[0]; open(f'{D}/{i}.html', 'w').write(h)
print('labs ready')
