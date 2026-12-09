#!/usr/bin/env python3
"""Converts the author-format sources of «کهکشان ستاره‌های دریایی» / The C*-Galaxy
(content/c-star-galaxy-fa, content/c-star-galaxy-en) into studio export folders that
api/src/import-book.ts loads: <out>/settings/book.json, sections/*.json, blocks/*.json,
covers/ (+ fonts/ for the English edition).

The Persian file is made from the author's LaTeX by
/root/review-s1/galaxy-en/tools/tex2md.py; the English one is the translation with the
same ids.  One section per chapter.  Every ⟦gal-CC-PPP⟧…⟦/⟧ line becomes a paragraph
block whose `anchor` is that id, so /c-star-galaxy-fa/#gal-03-122 and
/c-star-galaxy-en/#gal-03-122 open the same paragraph.  ⟦fn⟧…⟦/fn⟧ becomes ⟦fn:k⟧ plus
the block's `notes`; links to (#gal-…) become links into the same book.  Each chapter
starts with a one-line link to the same chapter in the other edition.

usage: galaxy-md-to-export.py <fa|en> <content dir> <out dir> <cover image> [<EB Garamond dir>]
"""
import json
import os
import re
import shutil
import sys

LANG, CONTENT, OUT, COVER = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
FONTS = sys.argv[5] if len(sys.argv) > 5 else None
SLUG = 'c-star-galaxy-%s' % LANG
OTHER = 'c-star-galaxy-en' if LANG == 'fa' else 'c-star-galaxy-fa'
HOST = 'https://mbooks.arith.land'
SRC = os.path.join(CONTENT, SLUG, SLUG + '-mbooks.md')

text = open(SRC, encoding='utf8').read()
text = re.sub(r'\[یادداشت برای بارگذاری‌کننده.*?\[پایان یادداشت\]\n', '', text, flags=re.S)

sections, blocks = [], []
order = [0]


def new_section(title):
    sid = 's%02d' % (len(sections) + 1)
    sections.append({'id': sid, 'chapter': title, 'title': title, 'num': '', 'order': (len(sections) + 1) * 10,
                     'status': 'final', 'notes': ''})
    order[0] = 0
    return sid


def add_block(sid, typ, fields):
    order[0] += 10
    blocks.append({'id': 'b%05d' % (len(blocks) + 1), 'section': sid, 'type': typ, 'order': order[0], 'fields': fields})


def notes_of(body):
    notes = []

    def take(m):
        notes.append(m.group(1).strip())
        return '⟦fn:%d⟧' % len(notes)
    body = re.sub(r'⟦fn⟧(.*?)⟦/fn⟧', take, body)
    return body, notes


sid = None
first_pending = None
for line in text.split('\n'):
    line = line.rstrip()
    if not line or line.startswith('# ') or line.startswith('نویسنده:') or line.startswith('Author:'):
        continue
    if line.startswith('## '):
        sid = new_section(line[3:].strip())
        first_pending = sid
        continue
    if line.startswith('### '):
        add_block(sid, 'heading', {'title': line[4:].strip()})
        continue
    m = re.match(r'^⟦(gal-[0-9]+-[0-9a-z]+)⟧(.*)⟦/⟧$', line)
    if not m:
        raise SystemExit('unparsed line: ' + line[:80])
    aid, body = m.group(1), m.group(2)
    body = re.sub(r'\]\(#(gal-[0-9]+-[0-9]+)\)', r'](%s/%s/#\1)' % (HOST, SLUG), body)
    if re.match(r'^[-+](\s|$)', body):
        body = '‏' + body  # the author's dialogue mark, not a list bullet
    body, notes = notes_of(body)
    chap = aid.split('-')[1]
    if first_pending and aid != 'gal-00-ded' and chap not in ('08',):
        if aid == 'gal-00-001':
            label = 'این کتاب به انگلیسی' if LANG == 'fa' else 'This book in Persian'
        else:
            label = 'این فصل به انگلیسی' if LANG == 'fa' else 'This chapter in Persian'
        add_block(sid, 'paragraph', {'text': '*[%s](%s/%s/#%s)*' % (label, HOST, OTHER, aid)})
    first_pending = None
    f = {'text': body, 'anchor': aid}
    if notes:
        f['notes'] = notes
    add_block(sid, 'paragraph', f)

if os.path.exists(OUT):
    shutil.rmtree(OUT)
for d in ('settings', 'sections', 'blocks', 'assets', 'fonts', 'covers'):
    os.makedirs(os.path.join(OUT, d))
for s in sections:
    json.dump(s, open(os.path.join(OUT, 'sections', s['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
for b in blocks:
    json.dump(b, open(os.path.join(OUT, 'blocks', b['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
cover_name = os.path.splitext(os.path.basename(COVER))[0]
shutil.copy(COVER, os.path.join(OUT, 'covers', os.path.basename(COVER)))

if LANG == 'fa':
    settings = {
        'title': 'کهکشان ستاره‌های دریایی',
        'subtitle': 'C*-Γαλαξιας',
        'authors': ['مجید میرزاوزیری'],
        'description': 'کهکشان ستاره‌های دریایی، داستانی دربارهٔ پژوهش و پژوهش مشترک در ریاضیات، نوشتهٔ مجید میرزاوزیری. خواندن آن رایگان است.',
        'lang': 'fa', 'direction': 'rtl', 'open': True, 'coverInPage': True, 'cover': cover_name,
    }
else:
    settings = {
        'title': 'The C*-Galaxy',
        'subtitle': 'C*-Γαλαξιας',
        'authors': ['Madjid Mirzavaziri'],
        'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
        'description': 'The C*-Galaxy: a story of research, and of joint research, in mathematics, by Madjid Mirzavaziri. Free to read online.',
        'lang': 'en', 'direction': 'ltr', 'fiction': True, 'open': True, 'coverInPage': True, 'cover': cover_name,
        'bodyFont': 'EB Garamond',
        'fonts': [
            {'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'},
            {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'},
            {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'},
        ],
    }
    for f in os.listdir(FONTS):
        shutil.copy(os.path.join(FONTS, f), os.path.join(OUT, 'fonts', f))
json.dump(settings, open(os.path.join(OUT, 'settings', 'book.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
anchors = sum(1 for b in blocks if b['fields'].get('anchor'))
fns = sum(len(b['fields'].get('notes', [])) for b in blocks)
print('sections', len(sections), 'blocks', len(blocks), 'anchors', anchors, 'footnotes', fns)
