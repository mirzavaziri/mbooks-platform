#!/usr/bin/env python3
"""make.py : the shell (heading, style) around each X.body.html -> X.html, as in ../../sakhtar-ra-besaz/labs/make.py but in English and without the Persian-digit observer. Title and opening text come from the book itself."""
import glob, os, re
D = os.path.dirname(os.path.abspath(__file__)); P = D + '/../../sakhtar-ra-besaz/labs/'
S = '\n'.join(open(f).read() for f in sorted(glob.glob(D + '/../src/*.md')))
src = open(D + '/../../shomordaniha/labs/make.py').read()
css = re.search(r'<style>\n(.*?)</style>', src, re.S)[1].replace('{{', '{').replace('}}', '}') + re.search(r"replace\('\}\}','\}'\)\+'''(.*?)'''", open(P + 'make.py').read(), re.S)[1]
curl = lambda s: re.sub(r"(?<=\w)'(?=\w)", '’', s)
for f in sorted(glob.glob(D + '/*.body.html')):
    i = os.path.basename(f)[:-10]; m = re.search(r'^::: lab #' + i + r' "(.*?)"\n(.*?)\n:::', S, re.M | re.S); b = open(f).read().strip().replace('LAB_ID', i)
    assert m, i
    h = f'<div class="lab" id="{i}">\n<div class="lab-head"><span class="lab-kicker">Interactive lab</span><h3>{curl(m[1])}</h3></div>\n<style>\n{css.replace("{ID}", i)}#{i} th{{text-transform:none!important;font-variant:normal!important;letter-spacing:0!important;font-family:inherit!important}}</style>\n<p>{curl(m[2])}</p>\n<div data-lab-body>\n{b}\n</div>\n</div>\n'
    bad = re.search('.{0,40}[؀-ۿ].{0,40}', h)
    assert not bad, (i, bad[0]); open(f'{D}/{i}.html', 'w').write(h)
print('labs ready')
