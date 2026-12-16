#!/usr/bin/env python3
"""build.py DUMP.json : joins errata.json, the labs, the glossary and the portrait credits into patch.json, the one file that apply.mjs needs. DUMP.json = a dump of the live book."""
import json, os, re, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); H = D + '/..'; d = json.load(open(sys.argv[1])); out = {'slug': 'shomordaniha', 'replace': [], 'set': [], 'settings': {}}; warn = []
out['replace'] = [{k: e[k] for k in ('id', 'field', 'old', 'new', 'times')} for e in json.load(open(D + '/errata.json'))]
P = {p['file']: p['credit_fa'] for p in json.load(open(H + '/portraits/portraits.json'))}; figs = {f[:-4] for f in os.listdir(H + '/figures/fa')}; used = set()
for b in d['blocks']:
    f = b['fields']
    if b['type'] == 'lab': out['set'].append({'id': b['id'], 'field': 'html', 'value': open(f'{H}/labs/{b["id"]}.html').read()})
    m = re.match(r'local:(.+)', str(f.get('image') or ''))
    if m and b['type'] == 'figure': used.add(m[1]); m[1] in figs or warn.append(f'{b["id"]}: no picture {m[1]}')
    elif m:
        if m[1] in P: out['set'].append({'id': b['id'], 'field': 'credit', 'value': P[m[1]]}); used.add(m[1])
        else: warn.append(f'{b["id"]}: no portrait {m[1]} (the page shows none)')
g = json.load(open(D + '/glossary-original.json'))
tex = lambda s: re.sub(r'\$([^$]+)\$', r'\\(\1\\)', s).replace(r'{r\atopwithdelims<> n}', r'\genfrac\langle\rangle{0pt}{}{r}{n}')
out['settings']['glossary'] = [{'key': k, 'term': tex(v['term']), 'def': tex(v['def']), 'wiki': v.get('wiki') or '', 'mathworld': v.get('mw') or ''} for k, v in g.items()]
keys = set(re.findall(r'\.gls key=([\w-]+)', json.dumps(d['blocks'], ensure_ascii=False))); warn += [f'no glossary entry {k}' for k in keys - set(g)]
json.dump(out, open(D + '/patch.json', 'w'), ensure_ascii=False, indent=1)
print(len(out['replace']), 'corrections;', len(out['set']), 'fields to set (labs and credits);', len(g), 'glossary entries; pictures not used:', (figs | set(P)) - used, *warn, sep='\n')
