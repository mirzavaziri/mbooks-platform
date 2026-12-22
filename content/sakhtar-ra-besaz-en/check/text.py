#!/usr/bin/env python3
"""text.py [FILE.md ...] : the English sources: labels unique and the same as in the Persian edition, every @reference resolves, the glossary terms match, no Persian letters, no long dash outside the glossary, $ balanced, British spelling."""
import glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); bad = 0
def say(*a):
    global bad; bad += 1; print(*a)
S = {os.path.basename(f): open(f).read() for f in sorted(glob.glob(D + '/../src/*.md'))}
ONLY = sys.argv[1:]  # text.py ch03.md ... : only these files (a translator's check); no file and glossary comparison
if ONLY: S = {k: v for k, v in S.items() if k in ONLY}
F = {os.path.basename(f): open(f).read() for f in sorted(glob.glob(D + '/../../sakhtar-ra-besaz/src/*.md'))}
if not ONLY and set(S) != set(F): say('files', sorted(set(S) ^ set(F)))
nocode = lambda s: re.sub(r'```.*?```|<!--.*?-->', '', s, flags=re.S)
lab = lambda s: re.findall(r'^::: .*?#([A-Za-z0-9-]+)', nocode(s), re.M)
for k in sorted(set(S) & set(F)):
    if lab(S[k]) != lab(F[k]): say(k, 'labels differ', [x for x in lab(S[k]) if x not in lab(F[k])], [x for x in lab(F[k]) if x not in lab(S[k])])
    for pe, pf in ((r'^::: ', r'^::: '), (r'^--- solution', r'^--- پاسخ'), (r'^--- hint', r'^--- راهنمایی'), (r'^--- numeric answer', r'^--- جواب عددی'), (r'^## ', r'^## '), (r'^### ', r'^### '), (r'^\| ', r'^\| '), (r'^- ', r'^- '), (r'^```', r'^```')):
        a, b = len(re.findall(pe, S[k], re.M)), len(re.findall(pf, F[k], re.M))
        if a != b: say(k, 'count of', pe, a, b)
    fe = re.findall(r'\$\$.*?\$\$|\$[^$]*\$', S[k], re.S)
    if S[k].count('$') % 2: say(k, 'odd $')
    FD = '۰۱۲۳۴۵۶۷۸۹'; nf = lambda L: sorted(re.sub(r'[\s.,،]|\\(text|mathrm)\{[^}]*\}', '', ''.join(str(FD.index(c)) if c in FD else c for c in x)) for x in L)
    ff = re.findall(r'\$\$.*?\$\$|\$[^$]*\$', F[k], re.S)
    import collections; ce, cf = collections.Counter(nf(fe)), collections.Counter(nf(ff))
    if ce != cf: say(k, 'formulas: only en', list((ce - cf).elements())[:8], 'only fa', list((cf - ce).elements())[:8])
al = nocode('\n'.join(S.values())); heads = lab(al)
if len(heads) != len(set(heads)): say('double labels', [h for h in heads if heads.count(h) > 1])
miss = set(re.findall(r'(?<![\w.])@([a-zA-Z0-9-]+)', al)) - set(heads)
if miss and not ONLY: say('unresolved', miss)
g = re.findall(r'^- \*\*(.*?)\*\*:', S.get('zz-back.md', ''), re.M); used = [m.split('|')[0] for m in re.findall(r'\[\[([^\]]+)\]\]', al)]
if not ONLY and sorted(g) != sorted(used): say('glossary', sorted(set(g) ^ set(used)))
txt = re.sub(r'\$\$.*?\$\$|\$[^$]*\$|https?:\S+', 'X', al, flags=re.S)
for n, l in enumerate(txt.split('\n')):
    if re.search('[؀-ۿ]', l): say('Persian:', l[:120])
    if '—' in l and not l.startswith('- **'): say('long dash:', l[:120])
    if re.search(r'\b(colou?r)\b', l) and re.search(r'\bcolor', l): say('American:', l[:120])
    l = re.sub(r'\*\*[^*]*\*\*', 'TITLE', l)  # paper titles in bold keep their published spelling
    if re.search(r"\b(colors?|colored|coloring|neighbors?|neighboring|centers?|centered|favorites?|behaviors?|gray|labeled|labeling|traveled|modeling|analyzed?|catalog|organiz\w*|recogniz\w*|realiz\w*|characteriz\w*|generaliz\w*|minimiz\w*|maximiz\w*|normaliz\w*|emphasiz\w*|summariz\w*|symboliz\w*|theaters?)\b", l): say('American spelling:', l[:120])
print(len(re.findall(r'^::: exercise', al, re.M)), 'exercises', len(re.findall(r'^--- solution', al, re.M)), 'solutions', len(al.split()), 'words'); print('FAILED' if bad else 'PASSED', bad); sys.exit(bool(bad))
