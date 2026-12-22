#!/usr/bin/env python3
"""Library cover family (2026-12-10): one layout for every mbooks book that had no cover of its own.
Solid colour, an inset frame, one geometric motif per book in the middle, title / subtitle / author.
Our own design (no clip-art). usage: family.py <out dir> [slug...]"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1000, 1414
YB = '/root/.local/share/fonts/YekanBakh-%s.ttf'
GF = '/usr/share/fonts/opentype/ebgaramond/EBGaramond12-%s.otf'
FA = '۰۱۲۳۴۵۶۷۸۹'
fa = lambda n: ''.join(FA[int(c)] for c in str(n))

def font(lang, w, s):
    if lang == 'fa':
        return ImageFont.truetype(YB % ('Bold' if w == 'b' else 'Regular'), s, layout_engine=ImageFont.Layout.RAQM)
    return ImageFont.truetype(GF % {'b': 'Bold', 'r': 'Regular', 'i': 'Italic'}[w], s)

def text(d, lang, xy, s, f, fill):
    kw = dict(direction='rtl', language='fa') if lang == 'fa' else {}
    d.text(xy, s, font=f, fill=fill, anchor='mm', **kw)

def fit(lang, w, s, maxw, start):
    size = start
    while size > 30 and font(lang, w, size).getlength(s) > maxw:
        size -= 4
    return font(lang, w, size)

# ---- motifs: each draws inside the box (cx, cy, r) ----
def m_magnifier(d, cx, cy, r, ink, acc, comic=False):
    lx, ly, lr = cx - r * .15, cy - r * .15, r * .55
    d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=ink, width=22)
    a = math.radians(45)
    d.line([(lx + lr * math.cos(a), ly + lr * math.sin(a)), (lx + (lr + r * .55) * math.cos(a), ly + (lr + r * .55) * math.sin(a))], fill=ink, width=40)
    hx = [(lx + lr * .5 * math.cos(math.pi / 3 * i), ly + lr * .5 * math.sin(math.pi / 3 * i)) for i in range(6)]
    d.polygon(hx, outline=acc, width=12)
    if comic:
        bx, by = cx + r * .55, cy - r * .75
        d.rounded_rectangle([bx - r * .42, by - r * .26, bx + r * .42, by + r * .26], 40, fill='#ffffff', outline=ink, width=8)
        d.polygon([(bx - r * .2, by + r * .22), (bx - r * .05, by + r * .22), (bx - r * .3, by + r * .45)], fill='#ffffff', outline=ink)
        d.line([(bx - r * .2, by + r * .24), (bx - r * .3, by + r * .45), (bx - r * .05, by + r * .25)], fill=ink, width=8)
        for k in range(3):
            x = bx - r * .2 + k * r * .2
            d.ellipse([x - 14, by - 14, x + 14, by + 14], fill=ink)

def m_knot(d, cx, cy, r, ink, acc):
    pts = []
    for i in range(721):
        t = 2 * math.pi * i / 720
        x = math.sin(t) + 2 * math.sin(2 * t); y = math.cos(t) - 2 * math.cos(2 * t)
        pts.append((cx + x * r / 3.1, cy - y * r / 3.1 + r * .05))
    d.line(pts, fill=ink, width=34, joint='curve')
    d.line(pts, fill=acc, width=12, joint='curve')

def m_digits(d, cx, cy, r, ink, acc, lang):
    s = r * 2 / 3
    for k in range(9):
        i, j = divmod(k, 3)
        x, y = cx + (1 - j) * s if lang == 'fa' else cx + (j - 1) * s, cy + (i - 1) * s
        d.rounded_rectangle([x - s * .44, y - s * .44, x + s * .44, y + s * .44], 22, fill=(acc if k in (0, 4, 8) else ink))
        text(d, 'fa', (x, y - 6), fa(k + 1), font('fa', 'b', int(s * .6)), '#ffffff')

def m_stopwatch(d, cx, cy, r, ink, acc):
    R = r * .72; cy2 = cy + r * .12
    d.rectangle([cx - 30, cy2 - R - 70, cx + 30, cy2 - R - 10], fill=ink)
    d.rounded_rectangle([cx - 70, cy2 - R - 100, cx + 70, cy2 - R - 60], 16, fill=ink)
    d.ellipse([cx - R, cy2 - R, cx + R, cy2 + R], outline=ink, width=26)
    d.pieslice([cx - R + 30, cy2 - R + 30, cx + R - 30, cy2 + R - 30], -90, 90, fill=acc)
    for k in range(12):
        a = math.pi / 6 * k
        d.line([(cx + (R - 50) * math.cos(a), cy2 + (R - 50) * math.sin(a)), (cx + (R - 22) * math.cos(a), cy2 + (R - 22) * math.sin(a))], fill=ink, width=8)
    d.line([(cx, cy2), (cx, cy2 + R - 60)], fill=ink, width=14)
    d.ellipse([cx - 20, cy2 - 20, cx + 20, cy2 + 20], fill=ink)

def m_pascal(d, cx, cy, r, ink, acc):
    n = 6; s = r * 2 / n
    for i in range(n):
        for j in range(i + 1):
            x = cx + (j - i / 2) * s; y = cy - r * .85 + i * s * .9
            v = math.comb(i, j)
            d.ellipse([x - s * .4, y - s * .4, x + s * .4, y + s * .4], fill=(acc if v % 2 else ink))
            text(d, 'fa', (x, y - 4), fa(v), font('fa', 'b', int(s * .38)), '#ffffff')

def m_sieve(d, cx, cy, r, ink, acc):
    n = 6; s = r * 2 / n
    P = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
    for k in range(1, 37):
        i, j = divmod(k - 1, n)
        x = cx + (n / 2 - .5 - j) * s; y = cy + (i - n / 2 + .5) * s
        d.rounded_rectangle([x - s * .45, y - s * .45, x + s * .45, y + s * .45], 14, fill=(acc if k in P else ink))
        text(d, 'fa', (x, y - 4), fa(k), font('fa', 'b', int(s * .42)), '#ffffff' if k in P else '#c9cfd8')

def m_steps(d, cx, cy, r, ink, acc):
    k = 5; s = r * 1.8 / k
    for i in range(k):
        x0 = cx + r - (i + 1) * s
        d.rectangle([x0 + 6, cy + r - (i + 1) * s, x0 + s - 6, cy + r], fill=(acc if i == k - 1 else ink))
    x0 = cx + r - k * s; d.ellipse([x0 + s * .2, cy + r - k * s - s * .7, x0 + s * .8, cy + r - k * s - s * .1], fill=acc)

def m_girih(d, cx, cy, r, ink, acc):
    def star(x, y, R, col, w):
        pts = []
        for k in range(20):
            rr = R if k % 2 == 0 else R * .62
            a = math.pi / 10 * k - math.pi / 2
            pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        d.polygon(pts, outline=col, width=w)
    star(cx, cy, r * .9, ink, 16)
    star(cx, cy, r * .5, acc, 12)
    pts = [(cx + r * .9 * math.cos(math.pi / 5 * k - math.pi / 2), cy + r * .9 * math.sin(math.pi / 5 * k - math.pi / 2)) for k in range(10)]
    for k in range(10):
        d.line([pts[k], pts[(k + 3) % 10]], fill=ink, width=5)

def m_truth(d, cx, cy, r, ink, acc, lang):
    pat = ['TFTFTFTF', 'TTFFTTFF', 'TTTTFFFF', 'TFFFFFFF']  # p, q, r and p∧q∧r
    s = r * 2.6 / 8
    for i, row in enumerate(pat):
        for j, ch in enumerate(row):
            x = cx + (j - 3.5) * s; y = cy + (i - 1.5) * s * 1.15
            d.rounded_rectangle([x - s * .44, y - s * .44, x + s * .44, y + s * .44], 10, fill=(acc if (ch == 'T' and i == 3) else (ink if ch == 'T' else None)), outline=ink, width=4)
            d.text((x, y), ch, font=font('en', 'b', int(s * .6)), anchor='mm', fill='#ffffff' if ch == 'T' else ink)

def m_mirror101(d, cx, cy, r, ink, acc, lang='en'):
    """English «Single-Digit Puzzles»: 101 in tiles standing before a mirror (cover puzzle 0.2: 45 = 101101 in base 2)."""
    s = r * .32; step = s * 1.14; mx = cx
    im = d._image
    fnt = font('fa', 'b', int(s * .95)) if lang == 'fa' else ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', int(s * .74))  # lining figures
    for k, ch in enumerate('101'):
        shown = fa(ch) if lang == 'fa' else ch  # puzzle 0.2 in Persian says «۱۰۱»
        t = Image.new('RGBA', (int(s), int(s)), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
        td.rounded_rectangle([2, 2, s - 3, s - 3], 18, fill=acc if ch == '1' else ink)
        td.text((s / 2, s / 2 + (s * .06 if lang == 'fa' else -4)), shown, font=fnt, anchor='mm', fill='#ffffff')
        x = mx - s * .3 - step * (2 - k) - s / 2          # centre of tile k, left of the mirror
        im.paste(t, (int(x - s / 2), int(cy - s / 2)), t)
        f = t.transpose(Image.FLIP_LEFT_RIGHT); f.putalpha(f.split()[3].point(lambda v: int(v * .4)))
        im.paste(f, (int(2 * mx - x - s / 2), int(cy - s / 2)), f)
    d.rectangle([mx - 6, cy - r * .62, mx + 6, cy + r * .62], fill=ink)
    d.line([(mx + 16, cy - r * .5), (mx + 16, cy - r * .2)], fill=acc, width=5)

def m_seal(d, cx, cy, r, ink, acc):
    # the Arithland seal (brand/arithland-mark, owner-approved logo 2026-12-16)
    seal = Image.open('/root/EducationMarket/brand/arithland-mark/png/seal-fa-1024.png').convert('RGBA')
    size = int(r * 2)
    seal = seal.resize((size, size), Image.LANCZOS)
    d._image.paste(seal, (int(cx - size / 2), int(cy - size / 2)), seal)

def m_act(d, cx, cy, r, ink, acc, lang='fa'):
    """«عمل کن!»: the cardboard triangle of chapter 1 with its three marked corners, turning inside its own outline."""
    R = r * .74; cy += r * .12
    P = lambda rad, deg: (cx + rad * math.cos(math.radians(deg)), cy + rad * math.sin(math.radians(deg)))
    tri = [P(R, a) for a in (-90, 30, 150)]
    d.polygon(tri, fill=ink)
    for a in (-90, 30, 150):                                   # the three axes of the flips
        d.line([P(R * .80, a), P(-R * .42, a)], fill='#ffffff', width=5)
    for k, a in enumerate((-90, 150, 30)):
        x, y = P(R, a)
        d.ellipse([x - 58, y - 58, x + 58, y + 58], fill=acc, outline='#ffffff', width=8)
        text(d, lang, (x, y - 6), fa(k + 1) if lang == 'fa' else str(k + 1), font(lang, 'b', 72), ink)
    Q = R * 1.24
    for a in (-90, 30, 150):                                   # the turn: three arcs, each from one corner to the next
        d.arc([cx - Q, cy - Q, cx + Q, cy + Q], a + 24, a + 92, fill=acc, width=16)
        t = a + 98; x, y = P(Q, t); u = math.radians(t + 90)
        tip = (x + 22 * math.cos(u), y + 22 * math.sin(u))
        b = [(x - 30 * math.cos(u) + s * 30 * math.sin(u), y - 30 * math.sin(u) - s * 30 * math.cos(u)) for s in (1, -1)]
        d.polygon([tip] + b, fill=acc)

def m_arrange(d, cx, cy, r, ink, acc, lang='fa'):
    """«بچین و بشمار!»: a Latin square of order 3 (chapter 10) inside a necklace of eight beads (chapter 12, Burnside and Polya)."""
    s = r * .36
    L = [[1, 2, 3], [2, 3, 1], [3, 1, 2]]
    for i in range(3):
        for j in range(3):
            x = cx + ((1 - j) if lang == 'fa' else (j - 1)) * s; y = cy + (i - 1) * s
            v = L[i][j]
            d.rounded_rectangle([x - s * .44, y - s * .44, x + s * .44, y + s * .44], 16, fill=(acc if v == 1 else ink))
            if lang == 'fa': text(d, lang, (x, y - 6), fa(v), font(lang, 'b', int(s * .6)), '#ffffff')
            else: d.text((x, y - 4), str(v), font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', int(s * .56)), fill='#ffffff', anchor='mm')  # lining digits (EB Garamond Bold has only old-style ones, and its 1 looks like I)
    R = r * .88
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=ink, width=8)
    pat = [1, 0, 0, 1, 0, 1, 1, 0]
    for k in range(8):
        a = math.pi / 4 * k - math.pi / 2
        x, y = cx + R * math.cos(a), cy + R * math.sin(a); b = r * .15
        d.ellipse([x - b, y - b, x + b, y + b], fill=(acc if pat[k] else '#ffffff'), outline=ink, width=8)

def m_build(d, cx, cy, r, ink, acc, lang='fa'):
    """«ساختار را بساز!»: the Petersen graph (chapters 11 and 12: strongly regular with parameters (10, 3, 0, 1), Tait and the four-colour theorem), its five spokes, a perfect matching, in the accent colour."""
    R, q = r * .86, r * .42
    o = [(cx + R * math.cos(math.pi / 2.5 * k - math.pi / 2), cy + R * math.sin(math.pi / 2.5 * k - math.pi / 2)) for k in range(5)]
    n = [(cx + q * math.cos(math.pi / 2.5 * k - math.pi / 2), cy + q * math.sin(math.pi / 2.5 * k - math.pi / 2)) for k in range(5)]
    for k in range(5):
        d.line([o[k], o[(k + 1) % 5]], fill=ink, width=14)
        d.line([n[k], n[(k + 2) % 5]], fill=ink, width=14)
    for k in range(5):
        d.line([o[k], n[k]], fill=acc, width=18)
    b = r * .11
    for x, y in o + n:
        d.ellipse([x - b, y - b, x + b, y + b], fill='#ffffff', outline=ink, width=8)

BOOKS = {
    # slug: lang, colour, ink, accent, title, subtitle, author, motif
    'arithland-manifesto': ('fa', '#f7f1e3', '#1f3a5f', '#d4a017', 'مانیفست آریث‌لند', 'نوشته‌هایی از سی سال آموزش ریاضی، و قانون اساسی آریث‌لند', 'مجید میرزاوزیری', m_seal),
    'arithland-manifesto-pupils': ('fa', '#e8f4f8', '#1f3a5f', '#d4a017', 'مانیفست آریث‌لند', 'برای دانش‌آموزان', 'مجید میرزاوزیری', m_seal),
    'sherlos-fa': ('fa', '#f3ead7', '#1f2a44', '#c8553d', 'ماجراهای شرلوز هلمک', 'به همراه دکتر وان جاتسون', 'مجید میرزاوزیری', lambda d, *a: m_magnifier(d, *a)),
    'sherlos-en': ('en', '#f3ead7', '#1f2a44', '#c8553d', 'The Adventures of Sherlos Holmeck', 'with Dr Wohn Jatson', 'Madjid Mirzavaziri', lambda d, *a: m_magnifier(d, *a)),
    'sherlos-comic-fa': ('fa', '#ffd166', '#1f2a44', '#c8553d', 'شرلوز هلمک، کمیک', 'به همراه دکتر وان جاتسون', 'مجید میرزاوزیری', lambda d, *a: m_magnifier(d, *a, comic=True)),
    'gereh': ('fa', '#e9f1f7', '#16324f', '#e07a5f', 'حکایت گره', 'ماجرای استخدام نیما و نگار در ۱۱۲٫۵ سال نوری دورتر', 'مجید میرزاوزیری', m_knot),
    'single-digit-puzzles': ('fa', '#fdf0d5', '#3a3a5e', '#e63946', 'معماهای یک‌رقمی', '۴۵ معما با عددهای یک‌رقمی', 'مجید میرزاوزیری', lambda d, *a: m_mirror101(d, *a, 'fa')),  # 2026-12-16 owner: 101 before a mirror, as puzzle 0.2 says (was m_digits)
    'olympiad-tricks': ('fa', '#e8f5e9', '#1b4332', '#f4a261', 'شش ترفند سی‌ثانیه‌ای', 'شش مبحث المپیاد در دوازده جلسه', 'مجید میرزاوزیری', m_stopwatch),
    # shomordaniha uses its printed cover (_covers/shomordaniha-cover-print.jpg, owner 2026-12-10)
    'shomordaniha': ('fa', '#f1ecfa', '#3c2a6b', '#f28482', 'شمردنی‌ها را بشمار!', 'ترکیبیات شمارشی', 'مجید میرزاوزیری', m_pascal),
    'tabiee-bash': ('fa', '#eaf4f4', '#264653', '#e9c46a', 'طبیعی باش!', 'نظریه‌ی مقدماتی اعداد؛ المپیادی و دانشگاهی', 'مجید میرزاوزیری', m_sieve),
    'amal-kon': ('fa', '#fbf1e4', '#274060', '#f2a541', 'عمل کن!', 'مبانی جبر: نخستین آشنایی با گروه‌ها', 'مجید میرزاوزیری', m_act),
    'bechin-beshmar': ('fa', '#eef5f2', '#1e4d5c', '#ef8354', 'بچین و بشمار!', 'ترکیبیات و کاربردها', 'مجید میرزاوزیری', m_arrange),
    'sakhtar-ra-besaz': ('fa', '#eef0f8', '#2b3a67', '#e9a23b', 'ساختار را بساز!', 'آنالیز ترکیبی', 'مجید میرزاوزیری', m_build),
    'bechin-beshmar-en': ('en', '#eef5f2', '#1e4d5c', '#ef8354', 'Arrange and Count!', 'Combinatorics and Its Applications', 'Madjid Mirzavaziri', lambda d, *a: m_arrange(d, *a, 'en')),
    'sakhtar-ra-besaz-en': ('en', '#eef0f8', '#2b3a67', '#e9a23b', 'Build the Structure!', 'Combinatorial Analysis', 'Madjid Mirzavaziri', m_build),
    'amal-kon-en': ('en', '#fbf1e4', '#274060', '#f2a541', 'Take Action!', 'A First Course in Groups', 'Madjid Mirzavaziri', lambda d, *a: m_act(d, *a, 'en')),
    'behtar-biamooz': ('fa', '#fff4e6', '#5c3d2e', '#2a9d8f', 'بهتر بیاموز!', 'مجموعه کارگاه‌های ده‌گانه آموزش اثربخش', 'مجید میرزاوزیری', m_steps),
    'girihbench': ('fa', '#eef2f7', '#1d3557', '#e76f51', 'مجموعه سؤالات گره', 'مسئله‌هایی تازه برای سنجش استدلال هوش مصنوعی', 'مجید میرزاوزیری', m_girih),
    'girihbench-en': ('en', '#eef2f7', '#1d3557', '#e76f51', 'The GirihBench Problems', 'New problems for evaluating reasoning in AI', 'Madjid Mirzavaziri', m_girih),
    'single-digit-puzzles-en': ('en', '#fdf0d5', '#3a3a5e', '#e63946', 'Single-Digit Puzzles', '45 puzzles with single-digit numbers', 'Madjid Mirzavaziri', m_mirror101),
    'logic-root-en': ('en', '#ece7dc', '#2b2d42', '#d4a017', 'Logic', 'The Root Series · Volume 1', 'Madjid Mirzavaziri', lambda d, *a: m_truth(d, *a, 'en')),
}

def draw(slug, out):
    lang, bg, ink, acc, title, sub, author, motif = BOOKS[slug]
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W - 40, H - 40], outline=ink, width=6)
    d.rectangle([58, 58, W - 58, H - 58], outline=ink, width=2)
    d.rectangle([40, 40, W - 40, 120], fill=ink)
    tf = fit(lang, 'b', title, W - 200, 120 if lang == 'fa' else 110)
    if tf.getlength(title) > W - 200 or (lang == 'en' and len(title) > 18):
        words = title.split(' '); half = len(words) // 2 + (1 if lang == 'en' else 0)
        lines = [' '.join(words[:half]), ' '.join(words[half:])]
        tf = fit(lang, 'b', max(lines, key=len), W - 200, 96)
        text(d, lang, (W / 2, 250), lines[0], tf, ink); text(d, lang, (W / 2, 250 + tf.size * 1.15), lines[1], tf, ink)
        ys = 250 + tf.size * 1.15 + 105
    else:
        text(d, lang, (W / 2, 290), title, tf, ink); ys = 420
    d.rectangle([W / 2 - 90, ys - 50, W / 2 + 90, ys - 44], fill=acc)
    text(d, lang, (W / 2, ys + 10), sub, fit(lang, 'i' if lang == 'en' else 'r', sub, W - 220, 46), ink)
    top, bot = ys + 70, H - 200
    motif(d, W / 2, (top + bot) / 2, min(310, (bot - top) / 2 - 20), ink, acc)
    d.rectangle([40, H - 170, W - 40, H - 40], fill=ink)
    text(d, lang, (W / 2, H - 105), author, font(lang, 'b' if lang == 'fa' else 'r', 54), bg)
    im.save(out, 'JPEG', quality=88)

if __name__ == '__main__':
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    for s in (sys.argv[2:] or BOOKS):
        draw(s, os.path.join(od, s + '-cover-v1.jpg'))
    print('ok')
