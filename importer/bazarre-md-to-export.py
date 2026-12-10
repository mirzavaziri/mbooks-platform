#!/usr/bin/env python3
"""«با ذرّه تا بی‌نهایتِ مهر» / With a Particle to the Infinity of Love: a copy of sounds-md-to-export.py
(ids bzm-CC-PPP-N with a fourth part; "_assets": a folder whose images are all copied to assets/, for
figures written inline as ![caption](asset:name){width=N%} so that they keep their paragraph anchor).
Originally: a copy of book-md-to-export.py (the «داو دوم» layout)
with two additions: "_frontLines" (unanchored lines closing the first section, such as the translator
line and the © line) and "_noOtherLink" (anchors whose section gets no link to the other edition: sections
that exist in one language only). Converts an author-format book markdown into a
studio export folder that api/src/import-book.ts loads: <out>/settings/book.json,
sections/*.json, blocks/*.json (+ fonts/).

Source layout (everything before the first `#! ` or `## ` line is the title page and skipped):
  #! <part title>          sets the chapter name of the sections that follow
  ## <section title>       a new section (one mbooks page section)
  ⟦id⟧ text ⟦/⟧            a paragraph block whose `anchor` is id
  > ⟦id⟧ … ⟦/⟧             the same, as a block quotation (the burnt book, epigraphs)
  >> ⟦id⟧ … ⟦/⟧            a verse block (lines joined by <br>)
  EN ⟦id⟧ … ⟦/⟧            a passage the Persian edition prints in English (block quotation)
  □ □ □                     a scene break
  ※ <ornament>              a scene break drawn with the author's own ornament (may be $math$)
  ⏎ inside a line           a line break kept in the block text (pipe tables)
Footnotes are inline ⟦fn⟧ … ⟦/fn⟧ and become the block's `notes` with ⟦fn:k⟧ marks.
A line starting with «- » is the author's dialogue mark, not a list item.
Each section opens with a one-line link to the same place in the other-language edition.

usage: book-md-to-export.py <settings.json> <source.md> <out dir> [<fonts dir>]
settings.json holds the book.json fields plus "_other" (slug of the other edition),
"_otherLabel" (link text) and optionally "_lang" ("fa" | "en") and "_cover" (an image file
copied to covers/, with "cover" set to its asset name) and "_figures" (a TSV of
anchor<TAB>image file<TAB>alt text: a decorative figure block, no caption, placed just
before the paragraph with that anchor; the image is copied to assets/).
"""
import json
import os
import re
import shutil
import sys

SETTINGS, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FONTS = sys.argv[4] if len(sys.argv) > 4 else None
HOST = 'https://mbooks.arith.land'

settings = json.load(open(SETTINGS, encoding='utf8'))
OTHER = settings.pop('_other', None)
OTHER_LABEL = settings.pop('_otherLabel', None)
LANG = settings.pop('_lang', settings.get('lang', 'fa'))
NO_LINK = set(settings.pop('_noOtherLink', []))
FRONT_LINES = settings.pop('_frontLines', [])  # unanchored lines closing the first section (translator line, ©)
COVER = settings.pop('_cover', None)  # a cover image file; settings.cover names it
ASSETS = settings.pop('_assets', None)  # folder of inline images (copied to assets/)
FIGURES = {}
_fig = settings.pop('_figures', None)
if _fig:
    base = os.path.dirname(os.path.abspath(_fig))
    for row in open(_fig, encoding='utf8').read().splitlines():
        if row.strip() and not row.startswith('#'):
            a, img, alt = row.split('\t')[:3]
            FIGURES[a] = (os.path.join(base, img), alt)

text = open(SRC, encoding='utf8').read()
text = re.sub(r'\[یادداشت برای بارگذاری‌کننده.*?\[پایان یادداشت\]\n', '', text, flags=re.S)
text = re.sub(r'\[Note for the uploader.*?\[End of note\]\n', '', text, flags=re.S)

sections, blocks = [], []
order = [0]


def new_section(chapter, title):
    sid = 's%02d' % (len(sections) + 1)
    sections.append({'id': sid, 'chapter': chapter or title, 'title': title, 'num': '',
                     'order': (len(sections) + 1) * 10, 'status': 'final', 'notes': ''})
    order[0] = 0
    return sid


def add_block(sid, typ, fields):
    order[0] += 10
    blocks.append({'id': 'b%05d' % (len(blocks) + 1), 'section': sid, 'type': typ,
                   'order': order[0], 'fields': fields})


def notes_of(body):
    notes = []

    def fn(m):
        notes.append(re.sub(r'<((?:https?://|mailto:)[^>\s]+)>', r'[\1](\1)', m.group(1).strip()))
        return '⟦fn:%d⟧' % len(notes)
    body = re.sub(r'⟦fn⟧(.*?)⟦/fn⟧', fn, body)
    return body, notes


started = False
part = None
sid = None
link_pending = False
for line in text.split('\n'):
    line = line.rstrip()
    if line.startswith('#! '):
        part = line[3:].strip()
        started = True
        continue
    if line.startswith('## '):
        started = True
        sid = new_section(part, line[3:].strip())
        link_pending = True
        continue
    if not started or not line:
        continue
    if line.strip() == '□ □ □':
        add_block(sid, 'paragraph', {'text': '<br>□ □ □<br>'})
        continue
    if line.startswith('※ '):
        add_block(sid, 'paragraph', {'text': '<br>' + line[2:].strip() + '<br>'})
        continue
    m = re.match(r'^(>> |> |EN )?⟦([a-z]+-[0-9]+-[0-9a-z]+(?:-[0-9a-z]+)?)⟧(.*)⟦/⟧$', line)
    if not m:
        raise SystemExit('unparsed line: ' + line[:100])
    kind, aid, body = m.group(1) or '', m.group(2), m.group(3)
    if link_pending and OTHER:
        if aid not in NO_LINK:
            add_block(sid, 'paragraph', {'text': '*[%s](%s/%s/#%s)*' % (OTHER_LABEL, HOST, OTHER, aid)})
        link_pending = False
    if aid in FIGURES:
        img, alt = FIGURES.pop(aid)
        add_block(sid, 'figure', {'image': 'local:' + os.path.splitext(os.path.basename(img))[0], 'alt': alt})
        FIGURES[aid + '#used'] = (img, alt)
    body, notes = notes_of(body)
    if re.match(r'^[-+]\s', body):
        body = ('‏' if LANG == 'fa' else '') + body
    f = {'anchor': aid}
    if kind == '>> ':
        f['verse'] = True
    elif kind in ('> ', 'EN '):
        body = '> ' + body
    f['text'] = body.replace('⏎', '\n')
    if notes:
        f['notes'] = notes
    add_block(sid, 'paragraph', f)

for t in FRONT_LINES:
    first = [b for b in blocks if b['section'] == 's01']
    blocks.insert(len(first), {'id': '', 'section': 's01', 'type': 'paragraph',
                               'order': max(b['order'] for b in first) + 10, 'fields': {'text': t}})
for k, b in enumerate(blocks):
    b['id'] = 'b%05d' % (k + 1)
if os.path.exists(OUT):
    shutil.rmtree(OUT)
for d in ('settings', 'sections', 'blocks', 'assets', 'fonts', 'covers'):
    os.makedirs(os.path.join(OUT, d))
for s in sections:
    json.dump(s, open(os.path.join(OUT, 'sections', s['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
for b in blocks:
    json.dump(b, open(os.path.join(OUT, 'blocks', b['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
unplaced = [a for a in FIGURES if not a.endswith('#used')]
if unplaced:
    raise SystemExit('figures with no such anchor: ' + ', '.join(unplaced))
for a, (img, alt) in FIGURES.items():
    shutil.copy(img, os.path.join(OUT, 'assets', os.path.basename(img)))
if ASSETS:
    for f in sorted(os.listdir(ASSETS)):
        shutil.copy(os.path.join(ASSETS, f), os.path.join(OUT, 'assets', f))
if COVER:
    shutil.copy(COVER, os.path.join(OUT, 'covers', os.path.basename(COVER)))
if FONTS:
    for f in os.listdir(FONTS):
        shutil.copy(os.path.join(FONTS, f), os.path.join(OUT, 'fonts', f))
json.dump(settings, open(os.path.join(OUT, 'settings', 'book.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
anchors = sum(1 for b in blocks if b['fields'].get('anchor'))
print('figures', sum(1 for b in blocks if b['type'] == 'figure'))
print('sections', len(sections), 'blocks', len(blocks), 'anchors', anchors)
