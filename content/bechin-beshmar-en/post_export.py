#!/usr/bin/env python3
"""post_export.py EXPORT_DIR : after the converter: English settings, fonts, cover, portraits (portraits/people.json), English words for the fold-out labels."""
import glob, json, os, shutil, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); S = 'bechin-beshmar-en'
P = json.load(open(H + '/portraits/people.json')); seen = set(); n = 0
for f in glob.glob(D + '/blocks/*.json'):
    b = json.load(open(f)); F = b['fields']
    if b['type'] in ('person', 'quote'):
        k = (F.get('name') or F.get('author')).replace('’', "'"); p = P[k]; seen.add(k); n += 1
        F.update(image='local:' + p['image'], credit=p['credit'], years=p['years'])
        if b['type'] == 'person': F['url'] = p['url']
    if F.get('why_label'): F['why_label'] = 'Why?'
    if F.get('more_label'): F['more_label'] = 'Learn more'
    json.dump(b, open(f, 'w'), ensure_ascii=False, indent=1)
print(n, 'margin portraits; not used:', sorted(set(P) - seen))
f = D + '/settings/book.json'; s = json.load(open(f)); fo = lambda w, a, **k: {'name': 'EB Garamond', 'weight': w, **k, 'asset': 'EBGaramond-' + a}
s.update({'lang': 'en', 'direction': 'ltr', 'bodyFont': 'EB Garamond', 'align': 'justify', 'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
  'description': 'Arrange and Count!, by Madjid Mirzavaziri: a textbook for an undergraduate course in combinatorics and its applications, in twelve chapters, with figures, interactive laboratories and exercises with hints and solutions.',
  'cover': S + '-cover-v1', 'coverInPage': True, 'otherEdition': {'url': 'https://mbooks.arith.land/bechin-beshmar/', 'title': 'بچین و بشمار!'},
  'fonts': [fo(400, 'Regular'), fo(400, 'Italic', style='italic'), fo(700, 'Bold'), fo(700, 'BoldItalic', style='italic')]})
json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
for d in ('fonts', 'covers'): os.makedirs(f'{D}/{d}', exist_ok=True)
for x in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'): shutil.copy(x, D + '/fonts/')
shutil.copy(f'{H}/cover/{S}-cover-v1.jpg', D + '/covers/')
