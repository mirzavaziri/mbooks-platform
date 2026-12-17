#!/usr/bin/env python3
"""validate.py PART [...]          : compares en/en-PART.md with fa/fa-PART.md, block by block.
validate.py 2 c2-04 c2-05 [-v]  : compares en/wip-c2-04.md (made by assemble.py 2 c2-04 c2-05) with those sections.
Compared: sections (id, number, order) - blocks (id, type, section, order) - the JSON data of each block (label, of, image,
tags, answer, tol, lang, runnable, style) - the set of fields - every formula - every @reference - every glossary key -
links - number of hints, list items, table rows, paragraphs - the Python code (same syntax tree; only comments and
string literals may differ) - numbers written in the prose (as a warning) - left-over Persian letters - e-mail addresses.
A difference that is meant goes in src/allow.txt:   block-id | kind | reason      (kind = the word the error starts with)."""
import sys, ast, collections
from ccmd import *
FA = str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
PERS = re.compile('[\u0600-\u06ff\u200c]')
C = collections.Counter
allow = {}
try:
    for l in open(SRC + '/allow.txt'):
        if l.strip() and not l.startswith('#'):
            i, k, r = [x.strip() for x in l.split('|', 2)]; allow[(i, k)] = r
except FileNotFoundError: pass

def math(t):
    out = []
    def nrm(m):
        m = m.translate(FA).replace('،', ',')
        m = re.sub(r'\\(text|mbox|textrm)\{[^{}]*\}', r'\\text{}', m)
        return re.sub(r'\s+', '', m)
    t = t.translate(FA)
    for m in re.finditer(r'\$\$(.+?)\$\$|\$(.+?)\$', t, re.S): out.append(nrm(m[1] or m[2]))
    return C(out), re.sub(r'\$\$.+?\$\$|\$.+?\$', ' ', t, flags=re.S)

def code_shape(c):
    class S(ast.NodeTransformer):
        def visit_Constant(self, n): return ast.Constant('') if isinstance(n.value, str) else n
    return ast.dump(S().visit(ast.parse(c)))

WORDS = dict(zip('one two three four five six seven eight nine ten eleven twelve'.split(), range(1, 13)))
def nums(t): return C(re.findall(r'\d+(?:\.\d+)*', re.sub(r'\]\([^)]*\)|`[^`]*`|\{[^}]*\}', ' ', t).replace(',', '')))

def main(part, secl=()):
    fa = only(parse(open(f'{SRC}/fa/fa-{part}.md').read()), secl)
    en = only(parse(open(f'{SRC}/en/wip-{secl[0]}.md' if secl else f'{SRC}/en/en-{part}.md').read()), secl)
    err, warn, used = [], [], set()
    def e(i, kind, msg):
        if (i, kind) in allow: used.add((i, kind))
        else: err.append(f'{i}: {kind}: {msg}')
    if [(s['id'], s['num']) for s in fa['sections']] != [(s['id'], s['num']) for s in en['sections']]: err.append('sections differ')
    for s in en['sections']:
        if PERS.search(s['title'] + s['chapter']): err.append('Persian letters in title of ' + s['id'])
    A = {b['id']: b for b in fa['blocks']}; B = {b['id']: b for b in en['blocks']}
    if [(b['id'], b['section']) for b in fa['blocks']] != [(b['id'], b['section']) for b in en['blocks']]:
        err.append(f'blocks differ: missing {sorted(set(A) - set(B))[:9]} extra {sorted(set(B) - set(A))[:9]} (or the order)')
    for i, a in A.items():
        b = B.get(i)
        if not b: continue
        if a['type'] != b['type']: e(i, 'type', (a['type'], b['type']))
        if a['lock'] != b['lock']: e(i, 'data', (a['lock'], b['lock']))
        fa_f, en_f = a['fields'], b['fields']
        if set(fa_f) != set(en_f): e(i, 'fields', f'fa {sorted(set(fa_f) - set(en_f))} en {sorted(set(en_f) - set(fa_f))}')
        for k in fa_f:
            if k not in en_f: continue
            x, y = fa_f[k], en_f[k]
            if not y.strip(): err.append(f'{i}: empty field {k}')
            if PERS.search(y): e(i, 'persian', f'{k}: {PERS.findall(y)[:5]}')
            if re.search(r'[\w.]+@[\w]+\.\w+', y): e(i, 'email', k)
            if k == 'code':
                try:
                    if code_shape(x) != code_shape(y): e(i, 'code', 'the program itself changed')
                except SyntaxError as z: err.append(f'{i}: code: {z}')
                if len(x.split('\n')) != len(y.split('\n')): e(i, 'code', 'number of lines')
                continue
            (mx, px), (my, py) = math(x), math(y)
            if mx != my: e(i, 'math', f'{k}: only fa {list((mx - my).elements())} only en {list((my - mx).elements())}')
            if '\t' in y: e(i, 'tab', k)
            if '$' in py: err.append(f'{i}: odd $ in {k}')
            rx, ry = [C(re.findall(r'(?<![\w.])@([a-z]+-[a-zA-Z0-9-]+)', z)) for z in (px, py)]
            if rx != ry: e(i, 'ref', f'{k}: {rx} {ry}')
            gx, gy = [C(re.findall(r'\.gls key=([\w-]+)', z)) for z in (px, py)]
            if gx != gy: e(i, 'gls', f'{k}: {gx} {gy}')
            lx, ly = [C(re.findall(r'\]\((?!mailto)([^)\s]+)\)', z)) for z in (px, py)]
            if lx != ly: e(i, 'link', f'{k}: {lx - ly} {ly - lx}')
            for nm, r in (('hints', r'(?m)^-{3,}$'), ('list', r'(?m)^\s*- '), ('table', r'(?m)^\s*\|'), ('paragraphs', r'\n\s*\n'), ('codespan', r'`[^`]+`')):
                nx, ny = len(re.findall(r, x)), len(re.findall(r, y))
                if nx != ny: e(i, nm, f'{k}: fa {nx} en {ny}')
            if nums(px) != nums(py): warn.append(f'{i}: numbers in {k}: fa {dict(nums(px) - nums(py))} en {dict(nums(py) - nums(px))}')
            if re.search(r'[“”‘]| - |\\\n|\\$', py): warn.append(f'{i}: typography in {k}: curly quotes, spaced hyphen or a trailing backslash')
    if '-v' in sys.argv:
        for w in warn: print('  look:', w)
    for x in err: print('ERROR', x)
    n = C(b['type'] for b in en['blocks'])
    print(f'part {part}: {len(en["sections"])} sections, {len(en["blocks"])} blocks, {len(err)} errors, {len(used)} allowed, {len(warn)} to look at (-v)')
    print('  ' + ', '.join(f'{k} {v}' for k, v in n.most_common()))
    return bool(err)
if __name__ == '__main__': 
    a = [p for p in sys.argv[1:] if p != '-v']; secl = [x for x in a if re.match(r's\d+-\d', x)]
    sys.exit(main(a[0], secl) if secl else max(main(p) for p in a))
