#!/usr/bin/env python3
"""settings, cover and fonts for single-digit-puzzles-en (public and open, like the other English editions)."""
import json, os, shutil, glob, sys
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(D + '/settings/book.json'))
s.update({
    'title': 'Single-Digit Puzzles',
    'subtitle': '',
    'authors': ['Madjid Mirzavaziri'],
    'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
    'description': 'Single-Digit Puzzles, by Madjid Mirzavaziri: 45 puzzles in logic, number theory, combinatorics, games and algorithms that use only single-digit numbers, each with hints and a full solution. Free to read online.',
    'lang': 'en', 'direction': 'ltr', 'open': True, 'bodyFont': 'EB Garamond',
    'cover': 'single-digit-puzzles-en-cover-v1', 'coverInPage': True,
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
shutil.copy(H + '/cover/single-digit-puzzles-en-cover-v1.jpg', D + '/covers/')
print('ok', len(os.listdir(D + '/fonts')))
