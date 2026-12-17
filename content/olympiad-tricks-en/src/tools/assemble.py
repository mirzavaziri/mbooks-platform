#!/usr/bin/env python3
"""assemble.py PART [SECTION ...] : draft/PART*.txt + fa/fa-PART.md -> en/en-PART.md   (an optional, shorter way to write a chapter)
With section ids (c2-04 c2-05) only those sections are required, and the result goes to en/wip-FIRSTSECTION.md;
without them the whole part is written to en/en-PART.md.
Draft syntax:
  # Chapter title              ## section-id | Title              = block-id
  +++ field                    then the English text of that field
Inside a field:  {{D1}} = first $$...$$ formula of the same Persian field, {{T1}} = its first table (digits made Latin).
  %% «Persian» => English      (right after a +++ code line) replaces one Persian piece of the code; the rest is copied.
Fields with no Persian letters (years, latin, ...) are copied by themselves; every other field must be given."""
import sys, glob
from ccmd import *
FA = str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
SAME = {'تمرین‌ها': 'Exercises', 'حل': 'Solution', 'بیشتر بدانید': 'Learn more', 'چرا؟': 'Why?', 'باقی‌مانده': 'Remainder'}   # short texts that come back all the time
PERS = re.compile('[؀-ۿ‌]')
def displays(t): return re.findall(r'\$\$.*?\$\$', t, re.S)
def tables(t):
    out, cur = [], []
    for l in t.split('\n') + ['']:
        if l.strip().startswith('|'): cur.append(l)
        elif cur: out.append('\n'.join(cur)); cur = []
    return out
def fill(txt, fa, where):
    D, T = displays(fa), tables(fa)
    def sub(m):
        x = (D if m[1] == 'D' else T)[int(m[2]) - 1].translate(FA)
        x = x.replace('حکم استقرا', 'induction claim')
        assert not PERS.search(x), (where, x)
        return x
    return re.sub(r'\{\{([DT])(\d+)\}\}', sub, txt)

def main(part, secl):
    chap, secs, blocks, cur, key = None, {}, {}, None, None
    for f in sorted(glob.glob(f'{SRC}/draft/{part}*.txt')):
        for l in open(f).read().split('\n'):
            if l.startswith('# '): chap = l[2:].strip()
            elif l.startswith('## '):
                i, t = l[3:].split('|', 1); secs[i.strip()] = t.strip(); cur = None
            elif re.match(r'= [\w-]+$', l): cur = l[2:]; assert cur not in blocks, cur; blocks[cur] = {}; key = None
            elif l.startswith('+++ ') and cur: key = l[4:].strip(); assert key not in blocks[cur], (cur, key); blocks[cur][key] = []
            elif cur and key: blocks[cur][key].append(l)
            elif l.strip(): raise SystemExit(f'{f}: stray line {l!r}')
    fa = only(parse(open(f'{SRC}/fa/fa-{part}.md').read()), secl); out = []; bad = []
    out.append(f'# {chap}\n')
    by = {}
    for b in fa['blocks']: by.setdefault(b['section'], []).append(b)
    for s in fa['sections']:
        if s['id'] not in secs: bad.append(('section', s['id']))
        out.append(f"## {s['id']} | {s['num']} | {secs.get(s['id'])}\n")
        for b in by.get(s['id'], []):
            g = blocks.pop(b['id'], {})
            out.append(f"::: {b['type']} {b['id']}" + (' ' + json.dumps(b['lock'], ensure_ascii=False) if b['lock'] else ''))
            for k, v in b['fields'].items():
                if k in g and k != 'code': x = fill('\n'.join(g.pop(k)).strip('\n'), v, b['id'])
                elif k == 'code':
                    x = v
                    for l in g.pop('code', []):
                        if not l.strip(): continue
                        a, e = re.match(r'%% «(.*)» => (.*)$', l).groups()
                        assert a in x, (b['id'], a); x = x.replace(a, e)
                    if PERS.search(x): bad.append((b['id'], 'code', [l for l in x.split('\n') if PERS.search(l)]))
                else:
                    x = SAME.get(v.strip()) or v.translate(FA)
                    if PERS.search(x): bad.append((b['id'], k))
                out += [f'+++ {k}', x]
            for k in g: out += [f'+++ {k}', '\n'.join(g[k]).strip('\n')]   # extra fields: the checker reports them
            out.append(':::\n')
    for x in blocks:
        if secl and any(x == b['id'] for b in parse(open(f'{SRC}/fa/fa-{part}.md').read())['blocks']): continue
        bad.append(('unknown block', x))
    for x in bad: print('MISSING', x)
    name = f'en/wip-{secl[0]}.md' if secl else f'en/en-{part}.md'
    if not bad: open(f'{SRC}/{name}', 'w').write('\n'.join(out)); print('written', name)
    return bool(bad)
if __name__ == '__main__': sys.exit(main(sys.argv[1], sys.argv[2:]))
