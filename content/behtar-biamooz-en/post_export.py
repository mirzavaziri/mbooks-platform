#!/usr/bin/env python3
"""post_export.py EXPORT_DIR : after src/tools/build_export.py: settings, fonts and cover of the English edition and the pictures."""
import glob, json, os, shutil, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); S = 'behtar-biamooz-en'
f = D + '/settings/book.json'; s = json.load(open(f))
s.update({'description': 'Teach Better, Learn Better!, by Madjid Mirzavaziri: ten workshops for teachers of mathematics, through play, stories, challenges, concepts, research, code, tricks, ideas and gamification, with worked examples, exercises with hints, interactive labs and programs.',
  'cover': S + '-cover-v1', 'coverInPage': True, 'otherEdition': {'url': 'https://mbooks.arith.land/behtar-biamooz/', 'title': 'بهتر بیاموز!'},
  'fonts': [{'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'}, {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'}, {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'}]})
json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
for d in ('fonts', 'covers', 'figures'): os.makedirs(f'{D}/{d}', exist_ok=True)
for x in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'): shutil.copy(x, D + '/fonts/')
shutil.copy(f'{H}/cover/{S}-cover-v1.jpg', D + '/covers/')
P = {p['id']: p for p in json.load(open(H + '/pictures/new-pictures.json'))}; used = set()
for b in glob.glob(D + '/blocks/*.json'):
    x = json.load(open(b)); i = os.path.basename(b)[:-5]
    if i in P:
        x['fields']['image'] = 'local:' + P[i]['image']
        if x['type'] in ('person', 'quote'): x['fields']['credit'] = P[i]['credit_en']
        json.dump(x, open(b, 'w'), ensure_ascii=False, indent=1)
    v = x['fields'].get('image')
    if v: assert v.startswith('local:'), (i, v); used.add(v[6:])
have = {os.path.splitext(os.path.basename(x))[0]: x for d in ('pictures/*.jpg', 'figures/*.svg') for x in glob.glob(H + '/' + d)}
assert used == set(have), used ^ set(have)
for x in have.values(): shutil.copy(x, D + '/figures/')
print(len(os.listdir(D + '/fonts')), 'fonts', len(used), 'pictures')
