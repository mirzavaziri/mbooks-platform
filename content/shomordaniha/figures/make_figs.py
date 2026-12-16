#!/usr/bin/env python3
"""make_figs.py : the 23 figures of «شمردنی‌ها را بشمار!» in Persian (fa/) and English (en/), as SVG.
Reworked from the original generator of the book (October 2026): the same pictures, narrower, so that the lettering stays readable on a
phone 360 px wide; fixed colours, because on the published page a figure is an <img> and cannot read the colours of the page; the
lettering is turned into outlines by outline.sh, because an <img> cannot use the fonts of the page either. Run outline.sh, not this file.
Everything that counts (triangulations, partitions, paths, order of elimination, coefficients) is generated, and asserted below."""
import math, os, sys, base64
from math import comb
HERE = sys.argv[1] if len(sys.argv) > 1 else 'text-svg'; FONTS = '/root/EducationMarket/mathalbum/site/fonts/'
INK, INK2, RULE, MOSS, SLATE, CLAY = '#1f2a44', '#4a5570', '#c3c9c1', '#2f6b5a', '#3d4f7a', '#a4472f'
MOSSW, SLATEW, CLAYW, SHEET, PAPER, GOLD = '#dbeae2', '#dfe5f3', '#f5e0d7', '#fffefb', '#f3f1ea', '#b8892f'
SERIF, MONO = "'Source Serif 4','Times New Roman',serif", "ui-monospace,Menlo,Consolas,'DejaVu Sans Mono',monospace"
L = 'fa'
def T(fa, en): return fa if L == 'fa' else en
def num(n): return str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')) if L == 'fa' else str(n)
_f = {}
def face(w):
    if w not in _f: _f[w] = base64.b64encode(open(f'{FONTS}YekanBakh-{"Bold" if w == 700 else "Regular"}.woff2', 'rb').read()).decode()
    return f'@font-face{{font-family:YB;font-weight:{w};src:url(data:font/woff2;base64,{_f[w]}) format("woff2")}}'

def svg(name, w, h, body, fa, en, scale=1.3):
    """The natural width is `scale` times the drawing, so that a wide screen does not blow it up; a phone shrinks it to its own width."""
    body = '\n'.join(body); st = ''
    if 'YB' in body: st = '<style>' + ''.join(face(x) for x in (400, 700) if f'class="YB{x}"' in body) + '.YB400{font-family:YB,Tahoma,sans-serif}.YB700{font-family:YB,Tahoma,sans-serif;font-weight:700}</style>'
    open(f'{HERE}/{L}/{name}.svg', 'w', encoding='utf8').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{round(w * scale)}" height="{round(h * scale)}" role="img" aria-label="{T(fa, en)}">{st}\n{body}\n</svg>\n')

def line(x1, y1, x2, y2, c=INK, w=2, extra=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def circle(x, y, r, fill=SHEET, stroke=INK, w=1.6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def rect(x, y, w, h, fill=SHEET, stroke=INK, sw=1.5, rx=0): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def poly(pts, fill, stroke='none', w=0): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'
def arrow(i, c): return f'<defs><marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker></defs>'
def txt(x, y, t, size, c=INK, kind='word', weight=400, anchor='middle'):
    """word: a word or number of the language of the edition; let: an italic Latin letter; mono: a code, always left to right"""
    y += size * .36          # baseline for optical centring (dominant-baseline is not the same in all browsers)
    if kind == 'let': a = f'font-family="{SERIF}" font-style="italic" font-weight="{weight}"'
    elif L == 'fa': a = f'class="YB{weight}"'
    else: a = f'font-family="{MONO if kind == "mono" else SERIF}" font-weight="{weight}"'
    if kind == 'mono': a += ' direction="ltr" style="unicode-bidi:bidi-override"'
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{c}" {a}>{t}</text>'

# ------------------------------------------------------------------ chapter 1
def matches():
    P = {'a': (40, 200), 'b': (250, 215), 'c': (165, 150), 'd': (140, 25)}; body = []
    def match(p, q, back):
        (x1, y1), (x2, y2) = P[p], P[q]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        sx, sy, ex, ey = x1 + ux * 9, y1 + uy * 9, x2 - ux * 9, y2 - uy * 9; an = math.degrees(math.atan2(uy, ux))
        op = ' opacity=".55"' if back else ''
        return [f'<g{op}>{line(sx, sy, ex, ey, "#c9a06a", 6)}<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="7" ry="5" transform="rotate({an:.1f} {ex:.1f} {ey:.1f})" fill="{CLAY}"/></g>']
    for p, q, b in [('a', 'c', 1), ('c', 'b', 1), ('d', 'c', 1), ('b', 'a', 0), ('a', 'd', 0), ('d', 'b', 0)]: body += match(p, q, b)
    svg('matches', 290, 240, body, 'یک چهاروجهی منتظم که از شش چوب کبریت ساخته شده است', 'A regular tetrahedron made of six matchsticks', 1.15)

NAMES = 'ABCDEFGHIJ'
def panel(lab, x0, y0, s, r, size, hl=None, names=False):
    pos = {}; k = 0; out = []
    for i in range(4):
        for j in range(i + 1): pos[NAMES[k]] = (x0 + (j - i / 2) * s, y0 + i * s * math.sqrt(3) / 2); k += 1
    if hl: out.append(poly([pos[v] for v in hl], CLAYW, CLAY, 3))
    for n, l in zip(NAMES, lab):
        x, y = pos[n]; out += [circle(x, y, r, MOSSW if l == 'X' else SLATEW if l == 'O' else SHEET), circle(x, y, r * .8, 'none', INK2, .7), txt(x, y, l, size, INK, 'let', 700 if l in 'XO' else 400)]
        if names and l in 'XO': out.append(txt(x + r * .95, y - r * 1.02, n, size * .78, CLAY if hl and n in hl else INK2, 'let', 700 if hl and n in hl else 400))
    return out
def coins():
    svg('coins', 270, 205, panel(NAMES, 135, 28, 56, 20, 20), 'ده سکه با برچسب‌های A تا J در آرایش مثلثی', 'Ten coins, labelled A to J, arranged in a triangle')
def forced(lab, forb, free):   # every one-coloured triangle that the panel already contains
    R = {}; k = 0
    for i in range(4):
        for j in range(i + 1): R[NAMES[k]] = (i, j); k += 1
    d = lambda p, q: (lambda a, b: a * a - a * b + b * b)(R[p][0] - R[q][0], R[p][1] - R[q][1])
    v = dict(zip(NAMES, lab)); t = [(a, b, c) for i, a in enumerate(NAMES) for j, b in enumerate(NAMES[i + 1:], i + 1) for c in NAMES[j + 1:] if d(a, b) == d(b, c) == d(a, c)]
    assert len(t) == 15; return [''.join(x) for x in t if v[x[0]] == v[x[1]] == v[x[2]]]
def coins_proof():
    P = ['XOODXFGHIJ', 'XOODXOOOXX', 'AOXDXOGXIO']
    assert forced(P[0], 0, 0) == [] and forced(P[1], 0, 0) == ['BFH'] and forced(P[2], 0, 0) == []
    for i in 'XO': assert forced(P[2][:8] + i + 'O', 0, 0)         # whether I is O or X there is a contradiction
    body = []
    for k, p in enumerate(P):
        x = 80 + 162 * (2 - k if L == 'fa' else k)                 # read from right to left in the Persian edition
        body += panel(p, x, 20, 40, 16.5, 20, 'BFH' if k == 1 else None) + [txt(x, 154, num(k + 1), 19, INK2, weight=700)]
    svg('coins-proof', 484, 170, body, 'سه آرایش سکه‌ها در مراحل برهان', 'Three arrangements of the coins, at three stages of the proof', 1.4)

def hanoi():
    body = [rect(8, 170, 364, 10, INK2, 'none', 0, 3)]; xs = [78, 198, 310]; col = [CLAY, MOSS, SLATE, GOLD]
    for i, x in enumerate(xs): body += [rect(x - 3.5, 40, 7, 130, INK2, 'none', 0, 3), txt(x, 198, 'ABC'[i], 20, INK, 'let')]
    for k in range(4, 0, -1):
        w = 30 + 25 * k; y = 170 - (5 - k) * 27; body += [rect(78 - w / 2, y, w, 25, col[k - 1], INK, 1.2, 8), txt(78, y + 12.5, num(k), 16, '#fff', weight=700)]
    svg('hanoi', 380, 215, body, 'سه میله و چهار حلقه روی میلهٔ A', 'Three pegs and four rings on peg A')

def dominoes():
    body = [arrow('d', CLAY), rect(4, 132, 372, 4, INK2, 'none', 0)]; h, w = 76, 13; gap = 32; n = 11
    # every falling piece leans with its top corner on the next one; the pieces ahead still stand
    ang = [None] * n; ang[6] = 0
    for i in range(5, -1, -1):
        # the upper right corner of piece i touches the left face of piece i+1 (angles from the vertical, pivots on the ground `gap` apart)
        t = math.radians(ang[i + 1]); lo, hi = ang[i + 1], 89.0
        if i == 5: ang[5] = 13; continue
        for _ in range(60):
            m = (lo + hi) / 2; a = math.radians(m); cx, cy = h * math.sin(a), h * math.cos(a)     # corner relative to the pivot of i
            inside = (cx - gap) * math.cos(t) - cy * math.sin(t) >= 0                              # past the left face of i+1
            if inside: hi = m
            else: lo = m
        ang[i] = lo
    for i in range(n):
        a = ang[i] if i < 6 else 0; c = CLAY if i < 6 else MOSS; x = 20 + i * gap
        body.append(f'<g transform="translate({x + (w if i < 6 else 0)},132) rotate({a:.1f})"><g transform="translate({-w if i < 6 else 0},0)">{rect(0, -h, w, h, SHEET, c, 2, 2.5)}{line(2, -h / 2, w - 2, -h / 2, c, 1.2)}<circle cx="{w / 2}" cy="{-h * .75}" r="2.3" fill="{c}"/><circle cx="{w / 2}" cy="{-h * .25}" r="2.3" fill="{c}"/></g></g>')
    body.append(f'<path d="M 150 32 q 34 -12 62 12" fill="none" stroke="{CLAY}" stroke-width="2.5" marker-end="url(#d)"/>')
    svg('dominoes', 380, 146, body, 'ردیفی از دومینوها که یکی‌یکی فرو می‌ریزند', 'A row of dominoes falling one after another')

def squares():
    s, x0, y0, n = 62, 6, 6, 4; body = []
    for r in range(n):
        for c in range(n): new = r == 3 or c == 3; body.append(rect(x0 + c * s, y0 + r * s, s, s, MOSSW if new else SHEET, INK2, 1))
    assert sum(1 for k in range(1, 5) if 3 - k >= 0 and 4 - k >= 0) == 3
    body.append(f'<rect x="{x0 + s}" y="{y0}" width="{3 * s}" height="{3 * s}" fill="{CLAY}" fill-opacity=".16" stroke="{CLAY}" stroke-width="4"/>')
    for r in range(n): body.append(txt(x0 + 3.5 * s, y0 + (r + .5) * s, num(r + 1), 22))
    for c in range(3): body.append(txt(x0 + (c + .5) * s, y0 + 3.5 * s, num(c + 1) + '′', 22))
    body.append(rect(x0, y0, n * s, n * s, 'none', INK, 2)); svg('squares', 260, 260, body, 'شبکهٔ چهار در چهار با شماره‌گذاری ستون و سطر جدید', 'A four by four grid with the new column and row numbered', 1.15)

def cube():
    codes = ['000', '100', '110', '010', '011', '111', '101', '001']
    assert len(set(codes)) == 8 and all(sum(a != b for a, b in zip(codes[i], codes[(i + 1) % 8])) == 1 for i in range(8))
    P = lambda c: (44 + 175 * int(c[0]) + 90 * int(c[2]), 258 - 170 * int(c[1]) - 64 * int(c[2])); body = [arrow('c', CLAY)]; A = [format(i, '03b') for i in range(8)]
    for a in A:
        for b in A:
            if a < b and sum(p != q for p, q in zip(a, b)) == 1: body.append(line(*P(a), *P(b), RULE, 2.5))
    for i in range(8):
        (x1, y1), (x2, y2) = P(codes[i]), P(codes[(i + 1) % 8]); d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        e = 1 / max(abs(ux) / 31, abs(uy) / 18); body.append(line(x1 + ux * e, y1 + uy * e, x2 - ux * (e + 3), y2 - uy * (e + 3), CLAY, 3.4, 'marker-end="url(#c)"'))
    for c in A: x, y = P(c); body += [rect(x - 28, y - 15, 56, 30, SHEET, INK, 1.5, 15), txt(x, y, num(c), 18, INK, 'mono')]
    svg('cube', 354, 280, body, 'مکعبی با رئوس ۰۰۰ تا ۱۱۱ و یک دور همیلتونی', 'A cube with vertices 000 to 111 and a Hamiltonian cycle')

def josephus():
    n = 13; people = list(range(1, n + 1)); i = 0; order = []
    while len(people) > 1: i = (i + 1) % len(people); order.append(people.pop(i))
    assert order == [2, 4, 6, 8, 10, 12, 1, 5, 9, 13, 7, 3] and people == [11]      # the order in the text
    turn = {p: k + 1 for k, p in enumerate(order)}; c = 170; R = 112; body = [arrow('j', INK2), circle(c, c, 64, PAPER, RULE, 1.5)]
    for p in range(1, n + 1):
        a = -math.pi / 2 + 2 * math.pi * (p - 1) / n; x, y = c + R * math.cos(a), c + R * math.sin(a); s = p not in turn
        body += [circle(x, y, 19, MOSSW if s else SHEET, MOSS if s else INK, 3.5 if s else 1.5), txt(x, y, num(p), 18, INK, weight=700 if s else 400)]
        if not s: x, y = c + (R + 36) * math.cos(a), c + (R + 36) * math.sin(a); body += [circle(x, y, 12.5, CLAYW, 'none', 0), txt(x, y, num(turn[p]), 14.5, CLAY, weight=700)]
    a0, a1 = math.radians(-75), math.radians(-15); r = 80
    body.append(f'<path d="M {c + r * math.cos(a0):.1f} {c + r * math.sin(a0):.1f} A {r} {r} 0 0 1 {c + r * math.cos(a1):.1f} {c + r * math.sin(a1):.1f}" fill="none" stroke="{INK2}" stroke-width="1.8" marker-end="url(#j)"/>')
    svg('josephus', 340, 336, body, 'سیزده نفر دور یک میز با ترتیب حذف', 'Thirteen people round a table, with the order in which they are removed')

def tilings(n): return [[]] if n == 0 else [] if n < 0 else [['|'] + t for t in tilings(n - 1)] + [[p] + t for t in tilings(n - 2) for p in '=#']
def tetris():
    u = 23
    def tile(x, y, pieces):
        out = []; c = 0
        for p in pieces:
            a = x + c * u
            if p == '|': out.append(rect(a + 1.5, y + 1.5, u - 3, 2 * u - 3, SLATEW, SLATE, 1.8, 3)); c += 1
            elif p == '=': out += [rect(a + 1.5, y + 1.5 + k * u, 2 * u - 3, u - 3, MOSSW, MOSS, 1.8, 3) for k in (0, 1)]; c += 2
            else: out.append(rect(a + 1.5, y + 1.5, 2 * u - 3, 2 * u - 3, CLAYW, CLAY, 1.8, 3)); c += 2
        return out
    body = []; x = 4
    for p, k in [('|', 1), ('#', 2), ('=', 2)]:
        body += [f'<rect x="{x}" y="10" width="{3 * u}" height="{2 * u}" fill="{PAPER}" stroke="{INK2}" stroke-width="1.2" stroke-dasharray="4 3"/>', txt(x + 1.5 * u, 10 + u, f'{num(2)}×(<tspan font-style="italic" font-family="{SERIF}">n</tspan>−{num(k)})', 14, INK2, 'mono')] + tile(x + 3 * u, 10, [p]); x += (3 + k) * u + 16
    T3 = tilings(3); assert len(T3) == 5
    for i, t in enumerate(T3): body += tile(26 + (i % 3) * 122 if i < 3 else 87 + (i - 3) * 122, 92 + (i // 3) * 64, t)
    body.insert(0, line(4, 74, 362, 74, RULE, 1, 'stroke-dasharray="4 4"')); svg('tetris', 366, 214, body, 'سه حالت پایانی و پنج کاشی‌کاری مستطیل دو در سه', 'The three endings and the five tilings of a two by three rectangle')

def tetrominoes():
    u = 18; body = []; x = 4
    S = [('مربعی', 'square', [(0, 0), (1, 0), (0, 1), (1, 1)], SLATE), ('راست', 'straight', [(0, 0), (1, 0), (2, 0), (3, 0)], MOSS), ('اریب', 'skew', [(1, 0), (2, 0), (0, 1), (1, 1)], CLAY), ('T', 'T', [(0, 0), (1, 0), (2, 0), (1, 1)], GOLD), ('L', 'L', [(0, 0), (0, 1), (0, 2), (1, 2)], INK)]
    for f, e, cells, c in (S[::-1] if L == 'fa' else S):
        w = max(a for a, b in cells) + 1
        for a, b in cells: body.append(f'<rect x="{x + a * u + 1}" y="{8 + b * u + 1}" width="{u - 2}" height="{u - 2}" rx="2.5" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="1.8"/>')
        body.append(txt(x + w * u / 2, 82, T(f, e), 16, INK2, 'let' if f in 'TL' else 'word')); x += w * u + 25
    svg('tetrominoes', x - 21, 98, body, 'پنج قطعهٔ چهارخانه‌ای', 'The five pieces made of four squares')

# ------------------------------------------------------------------ chapter 2
def powerset():
    pos = {0: (180, 290), 1: (56, 200), 2: (180, 200), 4: (304, 200), 3: (56, 110), 5: (180, 110), 6: (304, 110), 7: (180, 22)}; body = []
    for a in range(8):
        for b in range(a):
            if bin(a ^ b).count('1') == 1: body.append(line(*pos[a], *pos[b], RULE, 2.5))
    assert len(body) == 12
    for m, (x, y) in pos.items():
        body += [rect(x - 52, y - 21, 104, 42, MOSSW if m in (0, 7) else SHEET, INK, 1.5, 21), txt(x, y - 6, '{' + ','.join(num(i + 1) for i in range(3) if m >> i & 1) + '}' if m else '∅', 17, INK, 'mono'), txt(x, y + 11, num(''.join(str(m >> i & 1) for i in range(3))), 13, CLAY, 'mono')]
    svg('powerset', 360, 314, body, 'نمودار هشت زیرمجموعهٔ مجموعهٔ سه‌عضوی به شکل مکعب', 'The eight subsets of a set of three elements, drawn as a cube')

def cycles():
    body = [arrow('y', CLAY)]
    def ring(cx, cy, R, nodes, cap):
        k = len(nodes); P = [(cx + R * math.cos(-math.pi / 2 + 2 * math.pi * i / k), cy + R * math.sin(-math.pi / 2 + 2 * math.pi * i / k)) for i in range(k)]; out = []
        for i in range(k):
            (x1, y1), (x2, y2) = P[i], P[(i + 1) % k]
            if k == 1: d = f'M {x1 - 12:.1f} {y1 - 14:.1f} C {x1 - 34:.1f} {y1 - 66:.1f}, {x1 + 34:.1f} {y1 - 66:.1f}, {x1 + 11:.1f} {y1 - 19:.1f}'
            else:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2; q = (mx + (36 if i == 0 else -36), my) if k == 2 else (cx + (mx - cx) * 1.42, cy + (my - cy) * 1.42)
                f = lambda a, b, r: (a[0] + (b[0] - a[0]) / math.dist(a, b) * r, a[1] + (b[1] - a[1]) / math.dist(a, b) * r); s, e = f((x1, y1), q, 19), f((x2, y2), q, 21)
                d = f'M {s[0]:.1f} {s[1]:.1f} Q {q[0]:.1f} {q[1]:.1f} {e[0]:.1f} {e[1]:.1f}'
            out.append(f'<path d="{d}" fill="none" stroke="{CLAY}" stroke-width="2.4" marker-end="url(#y)"/>')
        for (x, y), v in zip(P, nodes): out += [circle(x, y, 18, SHEET, INK, 1.8), txt(x, y, num(v), 19, INK, weight=700)]
        return out + [txt(cx, 196, '(' + ' '.join(map(num, nodes)) + ')', 18, INK2, 'mono')]
    N = [[1, 5], [2, 4, 3, 7], [6]]; assert sorted(sum(N, [])) == list(range(1, 8))
    svg('cycles', 360, 214, body + ring(52, 92, 50, N[0], 0) + ring(196, 92, 62, N[1], 0) + ring(324, 92, 0, N[2], 0), 'سه دور: دو عضوی، چهار عضوی و یک نقطهٔ ثابت', 'Three cycles: one of two elements, one of four, and a fixed point')

def khayyam():
    dx, dy = 43, 42; X = 176; body = []; tr = [[1]]
    for n in range(1, 8): p = tr[-1]; tr.append([1] + [p[i] + p[i + 1] for i in range(n - 1)] + [1])
    for k in (2, 3): body.append(line(X + (k - 2.5) * dx, 22 + 5 * dy, X, 22 + 6 * dy, CLAY, 3))
    for n, row in enumerate(tr):
        for k, v in enumerate(row):
            assert v == comb(n, k); x, y = X + (k - n / 2) * dx, 22 + n * dy; t = (n, k) == (6, 3); h = (n, k) in [(5, 2), (5, 3)]
            body += [rect(x - 19, y - 15, 38, 30, CLAYW if t else MOSSW if h else SHEET, CLAY if t else MOSS if h else RULE, 2 if t or h else 1.3, 14), txt(x, y, num(v), 17.5, INK, weight=700 if t or h else 400)]
        body.append(txt(374, 22 + n * dy, f'<tspan font-style="italic" font-family="{SERIF}">n</tspan>={num(n)}', 14, INK2, 'mono'))
    svg('khayyam', 396, 338, body, 'مثلث خیام با هشت سطر و برجسته‌شدن ۱۰+۱۰=۲۰', "Khayyam's triangle with eight rows; 10+10=20 is highlighted")

def stars():
    P = [2, 3, 5, 2, 1]; assert sum(P) == 13; col = [CLAY, MOSS, SLATE, GOLD, INK2]; body = []; x = 8
    for j, p in enumerate(P):
        x0 = x
        for _ in range(p): body.append(f'<circle cx="{x + 10.5}" cy="36" r="9" fill="{col[j]}" fill-opacity=".4" stroke="{INK}" stroke-width="1.2"/>'); x += 21
        m = (x0 + x) / 2; body += [f'<text x="{m - 1:.1f}" y="84" text-anchor="middle" font-size="17" font-style="italic" font-family="{SERIF}" fill="{INK2}">x<tspan font-size="12" dy="4">{"" if L == "fa" else j + 1}</tspan></text>', txt(m, 104, num(p), 18, INK, weight=700)]
        if L == 'fa': body.append(txt(m + 8.5, 84, num(j + 1), 12, INK2))
        if j < 4: body.append(line(x + 7, 12, x + 7, 60, INK, 4)); x += 14
    svg('stars', x + 8, 118, body, 'سیزده توپ و چهار دیوار', 'Thirteen balls and four walls')

def grid():
    n, m, s, x0, y0 = 4, 6, 50, 30, 8; w = 'RRURRUUR'; assert w.count('R') == m - 1 and w.count('U') == n - 1 and comb(8, 5) == 56
    body = [rect(x0 + j * s, y0 + i * s, s, s, SHEET, RULE, 1.3) for i in range(n) for j in range(m)]; cx, cy = 0, n - 1; P = [(0, n - 1)]
    for ch in w: cx += ch == 'R'; cy -= ch == 'U'; P.append((cx, cy))
    assert P[-1] == (m - 1, 0); Q = [(x0 + (a + .5) * s, y0 + (b + .5) * s) for a, b in P]
    body.append('<path d="M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in Q) + f'" fill="none" stroke="{CLAY}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    body += [circle(*Q[0], 10, MOSS), circle(*Q[-1], 10, CLAY), txt(x0 - 15, Q[0][1], 'A', 21, INK, 'let'), txt(x0 + m * s + 15, Q[-1][1], 'B', 21, INK, 'let')]
    body.append(f'<text x="{x0 + m * s / 2}" y="{y0 + n * s + 28}" text-anchor="middle" font-size="19" font-family="{SERIF}" font-style="italic" letter-spacing="5" direction="ltr" fill="{INK}">{w}</text>')
    svg('grid', 360, 246, body, 'شبکه‌ای چهار در شش با یک مسیر پله‌ای', 'A four by six grid with a staircase path')

def dyck():
    def walks(a, b, w):
        if a == b == 4: yield w; return
        if a < 4: yield from walks(a + 1, b, w + 'R')
        if b < a: yield from walks(a, b + 1, w + 'U')
    W = list(walks(0, 0, '')); assert len(W) == len(set(W)) == 14; s, c = 14, 72; body = []
    for i, w in enumerate(W):
        row = i // 5; k = i % 5; ox = (8 + k * c if row < 2 else 8 + c / 2 + k * c); oy = 8 + row * c; y1 = oy + 4 * s
        for t in range(5): body += [line(ox, oy + t * s, ox + 4 * s, oy + t * s, RULE, .9), line(ox + t * s, oy, ox + t * s, y1, RULE, .9)]
        body.append(line(ox, y1, ox + 4 * s, oy, INK2, 1.2, 'stroke-dasharray="3 3"')); x = y = 0; P = [(ox, y1)]
        for ch in w: x += ch == 'R'; y += ch == 'U'; P.append((ox + x * s, y1 - y * s))
        body.append('<path d="M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in P) + f'" fill="none" stroke="{CLAY}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
    svg('dyck', 360, 216, body, 'چهارده مسیر پله‌ای زیر قطر در شبکه‌های چهار در چهار', 'The fourteen staircase paths below the diagonal of a four by four grid')

# ------------------------------------------------------------------ chapter 3
def venn():
    C = [(135, 112, 'A', CLAY, 42, 34), (225, 112, 'B', SLATE, 318, 34), (180, 190, 'C', MOSS, 180, 292)]; R = 82; body = []
    for x, y, n, c, a, b in C: body += [f'<circle cx="{x}" cy="{y}" r="{R}" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="2.4"/>', txt(a, b, n, 24, c, 'let')]
    for x, y, want in [(92, 92, 'A'), (268, 92, 'B'), (180, 238, 'C'), (180, 80, 'AB'), (124, 166, 'AC'), (236, 166, 'BC'), (180, 138, 'ABC')]:
        assert ''.join(n for a, b, n, *_ in C if math.hypot(x - a, y - b) < R) == want; k = len(want)
        t = [k, -comb(k, 2), comb(k, 3)][:k]; assert sum(t) == 1
        body.append(txt(x, y, num(t[0]) + ''.join(('−' if v < 0 else '+') + num(abs(v)) for v in t[1:]), 18 if k < 3 else 16, INK, 'mono', 700 if k == 1 else 400))
    svg('venn', 360, 310, body, 'نمودار ون سه مجموعه با شمارش هر ناحیه', 'A Venn diagram of three sets with the count of every region')

def menage():
    S = 'AbCaBc'; assert all(S[i].lower() != S[(i + 1) % 6].lower() and S[i].isupper() != S[(i + 1) % 6].isupper() for i in range(6)); body = [circle(150, 142, 60, PAPER, RULE, 2)]
    for i, n in enumerate(S):
        a = -math.pi / 2 + math.pi * i / 3; x, y = 150 + 110 * math.cos(a), 142 + 110 * math.sin(a); u = n.isupper(); body += [circle(x, y, 26, SLATEW if u else CLAYW, SLATE if u else CLAY, 2.4), txt(x, y, n, 25, INK, 'let')]
    svg('menage', 300, 284, body, 'میز گرد با شش صندلی و سه زوج', 'A round table with six chairs and three couples', 1.1)

def necklace():
    b = '001101'; rot = [b[k:] + b[:k] for k in range(6)]; assert len(set(rot)) == 6 and '101100' == b[::-1] not in rot; body = []
    def ring(cx, cy, w):
        out = [f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{INK2}" stroke-width="1.5"/>']
        for i, ch in enumerate(w): a = -math.pi / 2 + math.pi * i / 3; out.append(circle(cx + 34 * math.cos(a), cy + 34 * math.sin(a), 10.5, INK if ch == '0' else SHEET, INK, 1.7))
        return out + [txt(cx, cy + 62, num(w), 17, INK2, 'mono')]
    for k, w in enumerate(rot): body += ring(60 + 120 * (k % 3), 50 + 128 * (k // 3), w)
    body += [line(10, 262, 350, 262, RULE, 1.4, 'stroke-dasharray="5 5"')] + ring(180, 316, b[::-1]) + [txt(T(290, 70), 316, T('پشت و رو', 'turned over'), 16, INK2)]
    svg('necklace', 360, 394, body, 'شش چرخش یک گردنبند شش‌مهره‌ای و قرینهٔ آن', 'The six rotations of a necklace of six beads, and its mirror image')

# ------------------------------------------------------------------ chapter 4
def parts(s):
    if not s: yield []; return
    for p in parts(s[1:]):
        for i in range(len(p)): yield p[:i] + [[s[0]] + p[i]] + p[i + 1:]
        yield [[s[0]]] + p
def bell4():
    P = [sorted(map(sorted, p)) for p in parts([1, 2, 3, 4])]; assert len(P) == 15; body = []; W = 400; g, H, step = 11, 46, 56; y = 8
    for k, want in zip(range(1, 5), (1, 7, 6, 1)):
        I = sorted(p for p in P if len(p) == k); assert len(I) == want
        head = T(f'{num(k)} بخش', f'{k} block{"s" if k > 1 else ""}'); body.append(txt(T(W - 6, 6), y + 8, head, 15, INK2, anchor='start' if L == 'en' else 'end', weight=700)); y += 26
        for j, p in enumerate(I):
            x0 = (W - 8 - 3 * g - j * step) if L == 'fa' else 8 + j * step; X = {i: x0 + g * (i - 1) for i in range(1, 5)}; multi = [b for b in p if len(b) > 1]
            for b in p:
                lo, hi = b[0], b[-1]; dep = sum(1 for c in multi if c is not b and len(b) > 1 and (c[0] < lo < c[-1])); top = y + 13 * dep
                body += [line(X[i], top, X[i], y + H, INK, 3) for i in b] + ([line(X[lo], top, X[hi], top, INK, 3)] if len(b) > 1 else [])
            body += [txt(X[i], y + H + 12, num(i), 13.5, INK2) for i in X]
        y += H + 32
    svg('bell4', W, y - 6, body, 'پانزده افراز مجموعهٔ چهارعضوی که در هر کدام اعضای یک بخش با خطی به هم وصل شده‌اند', 'The fifteen partitions of a set of four elements; the elements of one block are joined by a line')

def triangulations(P):
    if len(P) < 3: return [[]]
    return [[(P[0], P[k], P[-1])] + a + b for k in range(1, len(P) - 1) for a in triangulations(P[:k + 1]) for b in triangulations(P[k:])]
def triang():
    Tr = triangulations([1, 2, 3, 4, 5, 6]); body = []; R = 28; D = [frozenset((min(a, b), max(a, b)) for t in tri for a, b in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])) if abs(a - b) not in (1, 5)) for tri in Tr]
    assert len(set(D)) == 14 and all(len(d) == 3 for d in D) and all(not (a < c < b < e or c < a < e < b) for d in D for a, b in d for c, e in d); ang = {1: 240, 2: 180, 3: 120, 4: 60, 5: 0, 6: 300}
    for i, (tri, d) in enumerate(zip(Tr, D)):
        row, k = divmod(i, 5); k = 4 - k if L == 'fa' else k; cx = 42 + k * 75 + (0 if row < 2 else (-37.5 if L == 'fa' else 37.5)); cy = 44 + row * 78
        P = {v: (cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for v, a in ang.items()}
        body += [poly([P[v] for v in tri[0]], '#efc7b8'), poly([P[v] for v in range(1, 7)], 'none', INK, 1.8)] + [line(*P[a], *P[b], SLATE, 1.9) for a, b in sorted(d)] + [line(*P[1], *P[6], CLAY, 3.6)]
        if i == 0: body += [txt(cx + (x - cx) * 1.34, cy + (y - cy) * 1.36, num(v), 13.5, INK2) for v, (x, y) in P.items()]
    svg('triang', 384, 238, body, 'چهارده شش‌ضلعی که هر کدام با سه قطر غیر متقاطع به چهار مثلث تقسیم شده‌اند', 'Fourteen hexagons, each divided into four triangles by three diagonals that do not cross')

def train_tunnel():
    y = 62; body = [arrow('a', INK2)]
    def car(x, y, n, f): return [rect(x - 22, y - 16, 44, 32, f, INK, 1.6, 5), circle(x - 11, y + 19, 4.5, INK), circle(x + 11, y + 19, 4.5, INK), txt(x, y, num(n), 19, INK, weight=700)]
    body += [line(6, y + 25, 354, y + 25, INK2, 2.4), f'<path d="M 150 {y + 26} V 236 H 210 V {y + 26}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', rect(150, 230, 60, 8, INK2, INK2, 1), txt(180, 254, T('تونل', 'tunnel'), 16, INK2)]
    body += car(56, y, 1, SHEET) + car(180, 204, 4, SLATEW) + car(180, 158, 3, SLATEW) + car(304, y, 2, MOSSW)
    for x in (96, 222): body.append(line(x, y - 2, x + 40, y - 2, INK2, 2, 'marker-end="url(#a)"'))
    body += [txt(56, 22, T('در انتظار', 'waiting'), 16, INK2), txt(304, 22, T('خروجی', 'output'), 16, INK2)]
    svg('train-tunnel', 360, 270, body, 'قطاری روی ریل، یک تونل عمودی بن‌بست که دو واگن در آن است و یک واگن که از تونل گذشته', 'A train on a track, a vertical blind tunnel with two wagons in it, and a wagon that has passed the tunnel')

def pizza():
    col = [0, 1, 2, 0, 1, 2]; assert all(col[i] != col[(i + 1) % 6] for i in range(6)); F = [('#f1cdbf', CLAY), ('#cfd8ee', SLATE), ('#c6dfd3', MOSS)]; c, R = 130, 122; body = []
    for n in (5, 6): import itertools; assert sum(all(t[i] != t[(i + 1) % n] for i in range(n)) for t in itertools.product(range(3), repeat=n)) == {5: 30, 6: 66}[n]
    for i in range(6):
        p = [(c + R * math.cos(math.radians(90 - 60 * k)), c - R * math.sin(math.radians(90 - 60 * k))) for k in (i, i + 1)]; m = math.radians(60 - 60 * i)
        body += [f'<path d="M {c} {c} L {p[0][0]:.1f} {p[0][1]:.1f} A {R} {R} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{F[col[i]][0]}" stroke="{INK}" stroke-width="2"/>', txt(c + .62 * R * math.cos(m), c - .62 * R * math.sin(m), num(i + 1), 26, F[col[i]][1], weight=700)]
    svg('pizza', 260, 260, body, 'دایره‌ای به شش قطاع که با سه رنگ به صورت یکی در میان رنگ شده است', 'A circle in six sectors, coloured in turn with three colours', 1.05)

ALL = [matches, coins, coins_proof, hanoi, dominoes, cube, squares, josephus, tetris, tetrominoes, powerset, cycles, khayyam, stars, grid, dyck, venn, menage, necklace, bell4, triang, train_tunnel, pizza]
if __name__ == '__main__':
    for L in ('fa', 'en'):
        os.makedirs(f'{HERE}/{L}', exist_ok=True)
        for f in ALL: f()
        print(L, len(ALL), 'figures', sum(os.path.getsize(f'{HERE}/{L}/{x}') for x in os.listdir(f'{HERE}/{L}')) // 1024, 'KB')
