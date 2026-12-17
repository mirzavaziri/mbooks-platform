#!/usr/bin/env python3
"""post_export.py EXPORT_DIR : after src/tools/build_export.py: settings, fonts and cover of the English edition and the pictures."""
import glob, json, os, shutil, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); S = 'olympiad-tricks-en'
f = D + '/settings/book.json'; s = json.load(open(f))
s.update({'description': 'Six Thirty-Second Tricks, by Madjid Mirzavaziri: logic, induction, counting, number theory, graphs and games for olympiad pupils in twelve sessions, with worked examples, exercises with hints, interactive labs and programs.',
  'cover': S + '-cover-v1', 'coverInPage': True, 'otherEdition': {'url': 'https://mbooks.arith.land/olympiad-tricks/', 'title': 'شش ترفند سی‌ثانیه‌ای'},
  'fonts': [{'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'}, {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'}, {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'}]})
json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
for d in ('fonts', 'covers'): os.makedirs(f'{D}/{d}', exist_ok=True)
for x in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'): shutil.copy(x, D + '/fonts/')
shutil.copy(f'{H}/cover/{S}-cover-v1.jpg', D + '/covers/')
import re
P = {re.sub(r'\.\w+$', '', x): x for x in os.listdir(H + '/pictures') if not x.endswith('.json')}; os.makedirs(D + '/figures', exist_ok=True); used = set()
I = {'b0009': 'oly-hardy', 'b0014': 'oly-smullyan', 'b0049': 'oly-euclid', 'b0065': 'oly-gauss', 'b0071': 'oly-golomb', 'b0076': 'oly-lucas'}   # in the Persian book these pictures have no names
NEW = {p['id']: p for p in json.load(open(H + '/pictures/new-pictures.json'))}
I.update({i: p['image'] for i, p in NEW.items()})
for b in glob.glob(D + '/blocks/*.json'):
    x = json.load(open(b)); i = os.path.basename(b)[:-5]; v = x['fields'].get('image') or i in I
    if not v: continue
    n = I[i] if i in I else v[6:]; x['fields']['image'] = 'local:' + n; used.add(n)
    if i in NEW and NEW[i]['credit_en']: x['fields']['credit'] = NEW[i]['credit_en']
    json.dump(x, open(b, 'w'), ensure_ascii=False, indent=1)
assert used == set(P), used ^ set(P)
for x in P.values(): shutil.copy(f'{H}/pictures/{x}', D + '/figures/')
print(len(os.listdir(D + '/fonts')), 'fonts', len(used), 'pictures')
