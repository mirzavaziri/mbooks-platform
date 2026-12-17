#!/usr/bin/env python3
"""post_export.py EXPORT_DIR : after src/tools/build_export.py: settings, fonts and cover of the English edition (the book has no pictures)."""
import glob, json, os, shutil, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); S = 'tabiee-bash-en'
f = D + '/settings/book.json'; s = json.load(open(f))
s.update({'description': 'Be Natural!, by Madjid Mirzavaziri: a textbook of elementary number theory for olympiad and university students, with worked examples, exercises with hints, interactive labs and programs.',
  'cover': S + '-cover-v1', 'coverInPage': True, 'otherEdition': {'url': 'https://mbooks.arith.land/tabiee-bash/', 'title': 'طبیعی باش!'},
  'fonts': [{'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'}, {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'}, {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'}]})
json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
for d in ('fonts', 'covers'): os.makedirs(f'{D}/{d}', exist_ok=True)
for x in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'): shutil.copy(x, D + '/fonts/')
shutil.copy(f'{H}/cover/{S}-cover-v1.jpg', D + '/covers/')
print(len(os.listdir(D + '/fonts')), 'fonts; pictures named in blocks:', [b for b in glob.glob(D + '/blocks/*.json') if json.load(open(b))['fields'].get('image')])
