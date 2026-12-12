#!/usr/bin/env python3
"""settings, cover and fonts for girihbench-en (mirrors girihbench: public, not open, crawlers blocked)."""
import json, os, shutil, glob, sys
D = sys.argv[1]; G = '/root/review-s1/girih-en'
s = json.load(open(D + '/settings/book.json'))
s.update({
    'title': 'The GirihBench Problems',
    'subtitle': 'New problems for evaluating reasoning in AI',
    'authors': ['Madjid Mirzavaziri'],
    'affiliation': 'Professor, Department of Pure Mathematics and Department of Computer Engineering, Ferdowsi University of Mashhad',
    'description': 'The GirihBench Problems, by Madjid Mirzavaziri: six families of original, unpublished mathematical problems for evaluating reasoning in AI systems, with answers and pilot evaluations.',
    'lang': 'en', 'direction': 'ltr', 'align': 'justify', 'bodyFont': 'EB Garamond',
    'cover': 'girihbench-en-cover-v1', 'coverInPage': True, 'crawlers': 'block',
    'fonts': [{'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'},
              {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
              {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'},
              {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'}],
})
json.dump(s, open(D + '/settings/book.json', 'w'), ensure_ascii=False, indent=2)
os.makedirs(D + '/fonts', exist_ok=True)
for f in glob.glob('/root/review-s1/hmq-en/mbooks/fonts/EBGaramond-*.woff2'):
    shutil.copy(f, D + '/fonts/')
os.makedirs(D + '/covers', exist_ok=True)
shutil.copy(G + '/cover/girihbench-en-cover-v1.jpg', D + '/covers/')
print('ok', len(os.listdir(D + '/fonts')))
