#!/usr/bin/env python3
"""make_patch.py FA_EXPORT : the Persian slips listed in fixes/ch*.md (the ```json block at the end of each note) become
fixes/persian-patch.json, a patch for content/_uniform/apply.mjs on the live book sakhtar-ra-besaz (NOT applied), and the table of PERSIAN-FIXES.md.
Each slip's `old` must stand exactly once in exactly one field of one block of a fresh Persian export (same block ids as the live book);
apply.mjs checks it again on the live text, so the patch stops if the book has changed since."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); X = sys.argv[1]
B = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(X + '/blocks/*.json')}
S = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(X + '/sections/*.json')}
rep, rows, bad = [], [], 0
# the converter writes a reference @x as @thm-x, @ex-x, ...: the same in old and new
R = {}
for b in B.values():
    for v in b['fields'].values():
        if isinstance(v, str):
            for r in re.findall(r'@([\w-]+)', v): R.setdefault(r, r); R.setdefault(r.split('-', 1)[1] if '-' in r else r, r)
ref = lambda t: re.sub(r'@([\w-]+)', lambda m: '@' + (m[1] if m[1] in R and R[m[1]] == m[1] else R.get(m[1], m[1])), t)
for f in sorted(glob.glob(H + '/ch*.md')):
    m = re.search(r'```json\n(.*?)\n```', open(f).read(), re.S)
    if not m: print(os.path.basename(f), 'no json block'); bad += 1; continue
    for e in json.loads(m[1]):
        e = {**e, 'old': ref(e['old']), 'new': ref(e['new'])}
        hits = [(k, q) for k, b in sorted(B.items()) for q, v in b['fields'].items() if isinstance(v, str) and e['old'] in v]
        n = sum(B[k]['fields'][q].count(e['old']) for k, q in hits)
        if len(hits) != 1 or n != 1: print('NOT UNIQUE', os.path.basename(f), len(hits), n, e['old'][:80]); bad += 1; continue
        k, q = hits[0]; b = B[k]; s = S[b['section']]
        rep.append({'id': k, 'field': q, 'old': e['old'], 'new': e['new'], 'times': 1})
        where = f"{os.path.basename(f)[:-3]} {s.get('num') or ''}" + (f", {b['fields'].get('label')}" if b['fields'].get('label') else '')
        rows.append(f"| {len(rows) + 1} | {k} | {where} | {e['old'].replace('|', '¦')} | {e['new'].replace('|', '¦')} | {e['why']} |")
P = {'slug': 'sakhtar-ra-besaz', 'replace': rep, 'settings': {'otherEdition': {'url': 'https://mbooks.arith.land/sakhtar-ra-besaz-en/', 'title': 'Build the Structure!'}}}
json.dump(P, open(H + '/persian-patch.json', 'w'), ensure_ascii=False, indent=1)
open(H + '/table.md', 'w').write('| # | block | where | old | new | why |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n')
print(len(rep), 'replacements in', len({r['id'] for r in rep}), 'blocks;', 'FAILED' if bad else 'PASSED', bad); sys.exit(bool(bad))
