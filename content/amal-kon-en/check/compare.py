#!/usr/bin/env python3
"""compare.py EN_EXPORT FA_EXPORT : block by block: same ids, sections, types, order, labels, tags, answers, references, glossary links, formulas, pictures, hints; nothing Persian left."""
import collections, glob, json, os, re, sys
E, F = sys.argv[1:3]; L = lambda d, k: {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f'{d}/{k}/*.json')}
bad = 0
# formulas that stand in one edition only: a symbol repeated for the sake of the English sentence, or a correction (PERSIAN-FIXES.md)
KNOWN = 'b0080 b0294 b0378 b0424 b0500 b0550 b0615 b0646 b0649 b0651 b0686 b0730 b0741 b0747'.split()
def say(*a):
    global bad; bad += 1; print(*a)
se, sf, be, bf = L(E, 'sections'), L(F, 'sections'), L(E, 'blocks'), L(F, 'blocks')
if [(k, v['num'], v['order']) for k, v in sorted(se.items())] != [(k, v['num'], v['order']) for k, v in sorted(sf.items())]: say('sections differ')
if set(be) != set(bf): say('blocks differ', len(be), len(bf))
FD = '۰۱۲۳۴۵۶۷۸۹'; lat = lambda s: ''.join(str(FD.index(c)) if c in FD else c for c in s)
def form(s):
    s = lat(s); return sorted(re.sub(r'[\s.,،]|\\(text|mathrm)\{[^}]*\}', '', m[0] or m[1]) for m in re.findall(r'\$\$(.*?)\$\$|\$([^$]*)\$', s, re.S))
C = collections.Counter()
for k in sorted(set(be) & set(bf)):
    a, b = be[k], bf[k]; A, B = a['fields'], b['fields']
    if (a['section'], a['type'], a['order']) != (b['section'], b['type'], b['order']): say(k, 'place or type', a['section'], a['type'], b['section'], b['type']); continue
    C[a['type']] += 1
    drop = {'credit', 'years', 'latin', 'url', 'image', 'alt', 'html'}
    if set(A) - drop != set(B) - drop: say(k, a['section'], 'fields', set(A) ^ set(B))
    for f in ('label', 'tags', 'answer', 'tol', 'of', 'runnable', 'lang'):
        if A.get(f) != B.get(f): say(k, f, A.get(f), B.get(f))
    for f in set(A) & set(B) - drop - {'code', 'tags'}:
        if not isinstance(A[f], str): continue
        x, y = form(A[f]), form(B[f])
        if x != y and k not in KNOWN: say(k, a['section'], A.get('label', ''), f, 'formulas: only en', list((collections.Counter(x) - collections.Counter(y)).elements()), 'only fa', list((collections.Counter(y) - collections.Counter(x)).elements()))
        r = r'(?<![\w.])@[\w-]+|\{\.gls key=[\w-]+\}|\n\n---\n\n'
        if sorted(re.findall(r, A[f])) != sorted(re.findall(r, B[f])): say(k, a['section'], f, 'references', re.findall(r, A[f]), re.findall(r, B[f]))
        if A[f].count('\n\n') != B[f].count('\n\n'): say(k, a['section'], f, 'paragraphs', A[f].count('\n\n'), B[f].count('\n\n'))
        # numbers in the running text
        n = lambda s: sorted(re.findall(r'\d+', re.sub(r'\$\$.*?\$\$|\$[^$]*\$|@[\w-]+|key=g-\d+|https?:\S+', ' ', lat(s).replace('٬', '').replace(',', ''), flags=re.S)))
        if n(A[f]) != n(B[f]) and f not in ('source',): print('note', k, a['section'], A.get('label', ''), f, 'numbers en', n(A[f]), 'fa', n(B[f]))
    # the pictures
    if a['type'] == 'figure' and A['image'] != B['image']: say(k, 'picture')
s = json.load(open(E + '/settings/book.json')); g = json.load(open(F + '/settings/book.json'))
if [(x['key'], x.get('wiki')) for x in s['glossary']] != [(x['key'], x.get('wiki')) for x in g['glossary']]: say('glossary')
s.pop('otherEdition'); fa = re.compile('[؀-ۿ‌]')
for n, o in [('settings', s)] + list(se.items()) + list(be.items()):
    t = json.dumps(o, ensure_ascii=False)
    if fa.search(t): say(n, 'Persian letters', fa.findall(t)[:5], t[max(0, fa.search(t).start() - 40):][:90])
    if '—' in t: say(n, 'long dash')
    if re.search(r'''(?<=\w)'|"(?=\w)''', re.sub(r'\$\$.*?\$\$|\$[^$]*\$', '', ' '.join(v for q, v in o.get('fields', {}).items() if isinstance(v, str) and q not in ('html', 'code', 'credit', 'url', 'image')))): say(n, 'straight quotation mark')
print(len(se), 'sections', sum(C.values()), 'blocks', len(s['glossary']), 'glossary;', dict(C)); ex = [b['fields'] for b in be.values() if b['type'] == 'exercise']
print(sum('solution' in x for x in ex), 'solutions', sum('answer' in x for x in ex), 'numeric answers', sum(x['hints'].count('\n\n---\n\n') + 1 for x in ex if x.get('hints')), 'hints'); print('FAILED' if bad else 'PASSED', bad); sys.exit(bool(bad))
