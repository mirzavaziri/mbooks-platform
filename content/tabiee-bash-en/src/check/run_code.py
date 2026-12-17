#!/usr/bin/env python3
"""run_code.py PART [SECTION ...] [-v] : runs every Python block of fa and en and compares what they print (Persian letters ignored).
SageMathCell runs the same Python 3; sympy is the only library outside the standard one."""
import sys, subprocess, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
def run(c):
    r = subprocess.run([sys.executable, '-c', c], capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout, r.stderr[-400:]
part = sys.argv[1]; show = '-v' in sys.argv; secl = [x for x in sys.argv[2:] if x != '-v']
fa, en = [{b['id']: b for b in only(parse(open(f'{SRC}/en/wip-{secl[0]}.md' if secl and l == 'en' else f'{SRC}/{l}/{l}-{part}.md').read()), secl)['blocks'] if b['type'] == 'code'} for l in ('fa', 'en')]
bad = 0
for i in fa:
    if fa[i]['lock'].get('lang') != 'python': print(i, 'not python'); continue
    a, b = run(fa[i]['fields']['code']), run(en[i]['fields']['code'])
    clean = lambda s: re.sub('[؀-ۿ‌]+', '', s)
    ok = a[0] == b[0] == 0 and (clean(a[1]) == clean(b[1]))
    bad += not ok
    print(i, 'ok' if ok else ('FAILED' if b[0] else 'runs; prints differ (check that only words differ)'), b[2])
    if show or not ok: print('   ' + '\n   '.join(b[1].split('\n')[:30])[:1800])
sys.exit(bad > 0)
