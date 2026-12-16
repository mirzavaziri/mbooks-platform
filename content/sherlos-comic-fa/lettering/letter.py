#!/usr/bin/env python3
"""Letters the Sherlos comic panels: puts each panel's narration/dialogue into its empty
caption strip(s) and speech bubble(s), and writes new image files (the originals stay as
they are).

usage: letter.py [--lang en --spec <spec.json>] [<out dir>] [<panel src name>...]
       (default: this folder's spec.json, Persian, out dir ../figures; with --spec the
       default out dir is <spec dir>/../figures)

spec.json lists, per panel: the original image (bazaar seeder sherlos_images), the output
name, the captions (speaker, text), the strips (interior box in original pixels, which
captions go in it) and the bubbles (body box, tail tip, which caption).

Text is shaped by Pillow's raqm layout (harfbuzz + fribidi), font Yekan Bakh SemiCondensed
(licensed, see FontLicense.txt next to the site fonts). The English edition
(sherlos-comic-en, --lang en) uses EB Garamond (SIL Open Font License, the body font of the
English mbooks editions), set left to right. A strip that is too small for its
text is made taller: the rows under it are pushed down, nothing of the picture is covered.
A bubble that is too small is redrawn larger around the old one, keeping its tail tip;
where there is no room in the picture its upper part rises into a band above the panel
(page colour), as bubbles breaking out of a panel do. Nothing is shortened.
"""
import json
import os
import sys

ARGS = sys.argv[1:]
LANG, SPEC = 'fa', None
while ARGS and ARGS[0] in ('--lang', '--spec'):
    if ARGS[0] == '--lang':
        LANG = ARGS[1]
    else:
        SPEC = os.path.abspath(ARGS[1])
    ARGS = ARGS[2:]

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/root/EducationMarket/backend/database/seeders/data/sherlos_images'
REPAIRED = os.path.join(HERE, 'repaired')  # panels redrawn to agree with the puzzle (repair-panels.py); used first
SPEC = SPEC or os.path.join(HERE, 'spec.json')
OUT = ARGS[0] if ARGS else os.path.join(os.path.dirname(SPEC), '..', 'figures')
if LANG == 'fa':
    FONT_DIR = os.path.expanduser('~/.local/share/fonts')
    REG = os.path.join(FONT_DIR, 'YekanBakh-Regular.ttf')
    BOLD = os.path.join(FONT_DIR, 'YekanBakh-Bold.ttf')
    DIRECTION, LINE_STRIP, LINE_BUBBLE = 'rtl', 1.62, 1.5
else:
    # EB Garamond, the same face as the English books' woff2 body font (OFL)
    FONT_DIR = '/root/review-s1/sherlos-en/fonts'
    if not os.path.exists(os.path.join(FONT_DIR, 'EBGaramond-Regular.ttf')):
        FONT_DIR = os.path.join(os.path.dirname(SPEC), 'fonts')
    REG = os.path.join(FONT_DIR, 'EBGaramond-Regular.ttf')
    BOLD = os.path.join(FONT_DIR, 'EBGaramond-Bold.ttf')
    DIRECTION, LINE_STRIP, LINE_BUBBLE = 'ltr', 1.34, 1.24
OUT_W = 1200            # final width (originals are 1448 wide)
STRIP_PX = 50           # strip text size at 1448 wide (about 12px on a phone)
BUBBLE_PX = 46
if LANG != 'fa':
    STRIP_PX, BUBBLE_PX = 54, 50  # Garamond is smaller on the body than Yekan Bakh
INK = (34, 26, 18)
LINE = (12, 10, 8)
PAGE = (251, 248, 241)  # .bookfig img background in the mbooks reader
BUBBLE_FILL = (248, 234, 211)
BORDER = 6

_fonts = {}


def font(path, size):
    k = (path, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _fonts[k]


def tlen(word, f):
    if DIRECTION == 'ltr':
        return f.getlength(word, direction='ltr', language='en')
    return f.getlength(word, direction='rtl', language='fa')


def put(d, x, base, word, f):
    """One word; x is its right edge (rtl) or its left edge (ltr)."""
    if DIRECTION == 'ltr':
        d.text((x, base), word, font=f, fill=INK, anchor='ls', direction='ltr', language='en')
    else:
        d.text((x, base), word, font=f, fill=INK, anchor='rs', direction='rtl', language='fa')


def tokens(cap, size, label):
    """A caption as (word, font) tokens; in a strip a dialogue starts with the bold speaker."""
    toks = []
    if label and cap['speaker']:
        toks.append((cap['speaker'] + ':', font(BOLD, size)))
    toks += [(w, font(REG, size)) for w in cap['text'].split(' ')]
    return toks


def wrap(toks, width):
    lines, cur, w = [], [], 0
    for t in toks:
        tw = tlen(*t)
        sp = tlen(' ', t[1])
        add = tw if not cur else w + sp + tw
        if cur and add > width:
            lines.append(cur)
            cur, w = [t], tw
        else:
            cur.append(t)
            w = add
    if cur:
        lines.append(cur)
    return lines


def line_width(line):
    return sum(tlen(*t) for t in line) + sum(tlen(' ', t[1]) for t in line[1:])


def draw_lines(d, paras, right, top, width, lh, align):
    """paras: list of wrapped lines lists; RTL, words placed right to left from `right`
    (LTR: left to right from right - width)."""
    if DIRECTION == 'ltr':
        return draw_lines_ltr(d, paras, right - width, top, width, lh, align)
    y = top
    for pi, lines in enumerate(paras):
        for li, line in enumerate(lines):
            lw = line_width(line)
            last = li == len(lines) - 1
            gap_extra = 0
            if align == 'justify' and not last and len(line) > 1:
                gap_extra = (width - lw) / (len(line) - 1)
                x = right
            elif align == 'center':
                x = right - (width - lw) / 2
            else:
                x = right
            base = y + lh * 0.72
            for t in line:
                d.text((x, base), t[0], font=t[1], fill=INK, anchor='rs', direction='rtl', language='fa')
                x -= tlen(*t) + tlen(' ', t[1]) + gap_extra
            y += lh
        if pi < len(paras) - 1:
            y += lh * 0.25
    return y


def draw_lines_ltr(d, paras, left, top, width, lh, align):
    y = top
    for pi, lines in enumerate(paras):
        for li, line in enumerate(lines):
            lw = line_width(line)
            last = li == len(lines) - 1
            gap_extra = 0
            x = left
            if align == 'justify' and not last and len(line) > 1:
                gap_extra = (width - lw) / (len(line) - 1)
            elif align == 'center':
                x = left + (width - lw) / 2
            base = y + lh * 0.74
            for t in line:
                put(d, x, base, t[0], t[1])
                x += tlen(*t) + tlen(' ', t[1]) + gap_extra
            y += lh
        if pi < len(paras) - 1:
            y += lh * 0.25
    return y


def layout_height(paras, lh):
    n = sum(len(p) for p in paras)
    return n * lh + (len(paras) - 1) * lh * 0.25


def superellipse_mask(size, box, n=2.6, tail=None):
    """L mask of a rounded bubble body (and tail triangle) at 2x for smooth edges."""
    s = 2
    W, H = size
    m = Image.new('L', (W * s, H * s), 0)
    d = ImageDraw.Draw(m)
    x0, y0, x1, y1 = box
    cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    import math
    pts = []
    for i in range(720):
        th = 2 * math.pi * i / 720
        c, sn = math.cos(th), math.sin(th)
        x = cx + a * (abs(c) ** (2 / n)) * (1 if c >= 0 else -1)
        y = cy + b * (abs(sn) ** (2 / n)) * (1 if sn >= 0 else -1)
        pts.append((x * s, y * s))
    d.polygon(pts, fill=255)
    if tail:
        d.polygon([(p[0] * s, p[1] * s) for p in tail], fill=255)
    return m.resize((W, H), Image.LANCZOS)


def stamp_bubble(img, box, tail):
    """Black-outlined cream bubble body + tail drawn onto img."""
    m = superellipse_mask(img.size, box, tail=tail)
    m = m.point(lambda v: 255 if v > 127 else 0)
    outline = m.filter(ImageFilter.MaxFilter(2 * BORDER - 1))
    img.paste(LINE, (0, 0), outline.filter(ImageFilter.GaussianBlur(0.7)))
    img.paste(BUBBLE_FILL, (0, 0), m.filter(ImageFilter.GaussianBlur(0.7)))


def letter(p):
    src = os.path.join(REPAIRED, p['src'])
    if not os.path.exists(src):
        src = os.path.join(SRC, p['src'])
    img = Image.open(src).convert('RGB')
    W, H = img.size
    caps = p['captions']
    report = []
    shift = 0  # rows inserted above the current point (top strips)
    pending = []  # (box, paras, lh, pad) strips to draw after the picture is rebuilt
    header = 0
    header_mode = bool(p['bubbles'])

    # ---- strips --------------------------------------------------------------
    for st in sorted(p['strips'], key=lambda s: s['box'][1]):
        x0, y0, x1, y1 = st['box']
        size = STRIP_PX
        padx, pady = 34, 22
        lh = size * LINE_STRIP
        paras = [wrap(tokens(caps[i], size, True), x1 - x0 - 2 * padx) for i in st['caps']]
        need = layout_height(paras, lh) + 2 * pady
        cur = y1 - y0 + 1
        if header_mode and st['pos'] == 'top':
            # strip moves into a page-coloured header above the picture
            pending.append(('header', (x0, x1), paras, lh, padx, pady, need, y1, st.get('move', 'top')))
            continue
        ext = max(0, int(round(need - cur)))
        yy0, yy1 = y0 + shift, y1 + shift
        if ext:
            band = img.crop((0, yy0, W, yy1 + 1)).resize((W, cur + ext), Image.BICUBIC)
            new = Image.new('RGB', (W, img.height + ext))
            new.paste(img.crop((0, 0, W, yy0)), (0, 0))
            new.paste(band, (0, yy0))
            new.paste(img.crop((0, yy1 + 1, W, img.height)), (0, yy0 + cur + ext))
            img = new
        hh = cur + ext
        pending.append(('strip', (x0, yy0, x1, yy0 + hh - 1), paras, lh, padx, pady, need, None))
        if st['pos'] == 'top':
            shift += ext
        report.append('strip %s +%dpx' % (st['pos'], ext))

    d = ImageDraw.Draw(img)
    for kind, box, paras, lh, padx, pady, need, *_ in pending:
        if kind != 'strip':
            continue
        x0, yy0, x1, yy1 = box
        color = tuple(int(v) for v in img.crop((x0 + 30, yy0 + 5, x1 - 30, yy0 + 12)).resize((1, 1), Image.BOX).getpixel((0, 0)))
        d.rectangle((x0 - BORDER, yy0 - BORDER, x1 + BORDER, yy1 + BORDER), fill=LINE)
        d.rectangle((x0, yy0, x1, yy1), fill=color)
        top = yy0 + (yy1 - yy0 + 1 - layout_height(paras, lh)) / 2
        draw_lines(d, paras, x1 - padx, top, x1 - x0 - 2 * padx, lh, 'justify')

    # ---- bubbles (with header band) -------------------------------------------
    if header_mode:
        cut = 0
        hdr_items = [x for x in pending if x[0] == 'header']
        hdr_h = 0
        foot = 0
        if hdr_items:
            _, (hx0, hx1), paras, lh, padx, pady, need, sy1, move = hdr_items[0]
            cut = sy1 + BORDER + 1          # drop the old strip and its thin art margin
            hdr_h = int(need) + 2 * BORDER + 24
            if move == 'bottom':           # keeps the reading order: bubble first, caption after
                foot, hdr_h = hdr_h, 0
        bub = []
        for b in p['bubbles']:
            size = BUBBLE_PX
            lh = size * LINE_BUBBLE
            bx0, by0, bx1, by1 = b['body']
            toks = tokens(caps[b['cap']], size, False)
            ow = bx1 - bx0
            best = None
            for tw in range(int(ow * 0.7), int(ow * 2.4), 10):
                lines = wrap(toks, tw)
                th = len(lines) * lh
                bw = max(line_width(l) for l in lines) / 0.80 + 40
                bh = th / 0.74 + 30
                score = abs(bw / bh - b.get('aspect', 1.9))
                if bw >= ow - 4 and (best is None or score < best[0]):
                    best = (score, lines, bw, bh, tw)
            _, lines, bw, bh, tw = best
            bw, bh = max(bw, ow + 8, b.get('min_w', 0)), max(bh, by1 - by0 + 8, b.get('min_h', 0))
            cx = b.get('cx', (bx0 + bx1) / 2)
            cx = min(max(cx, bw / 2 + 12), W - bw / 2 - 12)
            bottom = by1 + 4 - cut
            bub.append(dict(b=b, lines=lines, bw=bw, bh=bh, cx=cx, bottom=bottom, lh=lh))
        top_needed = max([x['bh'] - x['bottom'] for x in bub] + [0])
        band = int(hdr_h + max(0, top_needed) + 10) if hdr_h else int(max(0, top_needed + 14))
        art = img.crop((0, cut, W, img.height))
        new = Image.new('RGB', (W, art.height + band + foot), PAGE)
        new.paste(art, (0, band))
        img = new
        d = ImageDraw.Draw(img)
        if hdr_items:
            y0 = (12 if not foot else band + art.height + 12) + BORDER
            y1 = y0 + int(need)
            d.rectangle((hx0 - BORDER, y0 - BORDER, hx1 + BORDER, y1 + BORDER), fill=LINE)
            d.rectangle((hx0, y0, hx1, y1), fill=(242, 227, 208))
            top = y0 + (y1 - y0 - layout_height(paras, lh)) / 2
            draw_lines(d, paras, hx1 - padx, top, hx1 - hx0 - 2 * padx, lh, 'justify')
            report.append('strip moved %s (%dpx)' % ('below the picture' if foot else 'above the picture', foot or hdr_h))
        for x in bub:
            b = x['b']
            bottom = x['bottom'] + band
            box = (x['cx'] - x['bw'] / 2, bottom - x['bh'], x['cx'] + x['bw'] / 2, bottom)
            tipx, tipy = b['tip'][0], b['tip'][1] - cut + band
            tx = b['tailx']
            tail = [(tx - 26, bottom - 30), (tx + 26, bottom - 30), (tipx, tipy)]
            stamp_bubble(img, box, tail)
            d = ImageDraw.Draw(img)
            th = len(x['lines']) * x['lh']
            cy = (box[1] + box[3]) / 2
            tw = max(line_width(l) for l in x['lines'])
            draw_lines(d, [x['lines']], x['cx'] + tw / 2, cy - th / 2, tw, x['lh'], 'center')
            report.append('bubble %s %dx%d' % (caps[b['cap']]['speaker'], x['bw'], x['bh']))
    out = img.resize((OUT_W, round(img.height * OUT_W / W)), Image.LANCZOS)
    out.save(os.path.join(OUT, p['out']), 'JPEG', quality=86, optimize=True, progressive=True)
    return report


if __name__ == '__main__':
    spec = json.load(open(SPEC, encoding='utf8'))
    only = set(ARGS[1:])
    for p in spec:
        if only and p['src'][:-4] not in only:
            continue
        print(p['out'], '; '.join(letter(p)))
