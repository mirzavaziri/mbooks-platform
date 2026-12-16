#!/usr/bin/env python3
"""post_export.py EXPORT_DIR : after src/tools/build_export.py: settings, credit lines of the portraits, figures, portraits, fonts and cover of the English edition."""
import glob, json, os, shutil, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../shomordaniha'; S = 'shomordaniha-en'
f = D + '/settings/book.json'; s = json.load(open(f))
s.update({'description': 'Count the Countables!, by Madjid Mirzavaziri: a textbook of enumerative combinatorics for olympiad and university students, with worked examples, exercises with hints, interactive labs and programs.',
  'cover': S + '-cover-v1', 'coverInPage': True,
  'otherEdition': {'url': 'https://mbooks.arith.land/shomordaniha/', 'title': 'شمردنی‌ها را بشمار!'},
  'fonts': [{'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'}, {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'}, {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'}]})
json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
for d in ('figures', 'fonts', 'covers'): os.makedirs(f'{D}/{d}', exist_ok=True)
P = json.load(open(R + '/portraits/portraits.json')); P = P if isinstance(P, dict) else {p['file']: p for p in P}
P = {os.path.splitext(v.get('file', k))[0]: v for k, v in P.items()}
fig = {os.path.basename(x)[:-4] for x in glob.glob(R + '/figures/en/*.svg')}; n = 0; gone = []
for b in sorted(glob.glob(D + '/blocks/*.json')):
    o = json.load(open(b)); i = str(o['fields'].get('image') or '')
    if not i: continue
    k = os.path.splitext(i.replace('local:', ''))[0]
    if k in P: o['fields']['credit'] = P[k]['credit_en']; n += 1; json.dump(o, open(b, 'w'), ensure_ascii=False, indent=1)
    elif k not in fig: gone.append((os.path.basename(b)[:-5], k))
for x in glob.glob(R + '/figures/en/*.svg') + glob.glob(R + '/portraits/*.jpg'): shutil.copy(x, D + '/figures/')
for x in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'): shutil.copy(x, D + '/fonts/')
shutil.copy(f'{H}/cover/{S}-cover-v1.jpg', D + '/covers/')
print(n, 'credits;', len(os.listdir(D + '/figures')), 'pictures;', len(os.listdir(D + '/fonts')), 'fonts; without a picture:', gone)
