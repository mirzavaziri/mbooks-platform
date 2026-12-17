#!/usr/bin/env python3
"""build_export.py OUT [PART ...]  (default: every en/en-*.md there is)
Makes the folder that api/dist/import-book.js reads (settings/book.json, sections/, blocks/): the data of the Persian block
(raw/) with the English fields on top, the widgets of labs/<id>.html in fields.html and the glossary-*.json files.
Nothing is sent anywhere. Fonts and cover: copy them as content/single-digit-puzzles-en/post_export.py does."""
import sys, glob, shutil
from ccmd import *
OUT = os.path.abspath(sys.argv[1]); parts = sys.argv[2:] or [p for p in PARTS if os.path.exists(f'{SRC}/en/en-{p}.md')]
S, by = raw(); so = {s['id']: s for s in S}; bo = {b['id']: b for v in by.values() for b in v}
assert not OUT.startswith(SRC + '/raw')
for d in ('settings', 'sections', 'blocks'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
w = lambda p, o: json.dump(o, open(f'{OUT}/{p}.json', 'w'), ensure_ascii=False, indent=1)
g = {}
for f in sorted(glob.glob(SRC + '/glossary-*.json')):
    for e in json.load(open(f)): assert e['key'] not in g, e['key']; g[e['key']] = e
w('settings/book', {'title': 'Be Natural!', 'subtitle': 'Elementary Number Theory for Olympiad and University Students', 'authors': ['Madjid Mirzavaziri'],
  'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
  'lang': 'en', 'direction': 'ltr', 'bodyFont': 'EB Garamond', 'glossary': list(g.values())})
n = nolab = 0
for p in parts:
    d = parse(open(f'{SRC}/en/en-{p}.md').read())
    for s in d['sections']: w('sections/' + s['id'], dict(chapter=s['chapter'], title=s['title'], num=s['num'], order=so[s['id']]['order'], status='review'))
    for b in d['blocks']:
        o = bo[b['id']]; f = {k: v for k, v in b['fields'].items() if k != 'voice'}; f.update({k: v for k, v in b['lock'].items() if k != 'style'})
        h = f'{SRC}/labs/{b["id"]}.html'
        if b['type'] == 'lab':
            if os.path.exists(h): f['html'] = open(h).read()
            else: nolab += 1; print('no widget yet:', b['id'])
        r = dict(section=b['section'], type=b['type'], order=o['order'], fields=f)
        if b['lock'].get('style'): r['style'] = b['lock']['style']
        if b['fields'].get('voice'): r['voice'] = {'caption': b['fields']['voice']}   # caption only: there is no English recording
        w('blocks/' + b['id'], r); n += 1
print(f'{n} blocks of parts {parts} -> {OUT}')
