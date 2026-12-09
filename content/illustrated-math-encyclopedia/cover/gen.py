#!/usr/bin/env python3
"""Typographic cover for «دانش‌نامه‌ی مصور ریاضی برای بچه‌های دبستانی» (own design; the book was never printed)."""
import random, math
from PIL import Image, ImageDraw, ImageFont
W, H = 1000, 1414
F = '/root/.local/share/fonts/YekanBakh-%s.ttf'
def font(w, s): return ImageFont.truetype(F % w, s, layout_engine=ImageFont.Layout.RAQM)
C = ['#ff6b6b', '#ffb703', '#2ec4b6', '#4361ee', '#9b5de5', '#06d6a0', '#f15bb5', '#fb8500']
im = Image.new('RGB', (W, H), '#fff8e7'); d = ImageDraw.Draw(im)
random.seed(7)
cell = 125
glyphs = ['۱', '۲', '۳', '۵', '۷', '۹', '+', '−', '×', '÷', '=', '%', '٪', '۰']
for gy in range(0, H, cell):
    for gx in range(0, W, cell):
        cx, cy = gx + cell / 2 + random.uniform(-12, 12), gy + cell / 2 + random.uniform(-12, 12)
        col = random.choice(C); r = random.uniform(26, 40); k = random.randrange(6)
        if k == 0: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        elif k == 1: d.polygon([(cx, cy - r), (cx - r, cy + r * .8), (cx + r, cy + r * .8)], fill=col)
        elif k == 2:
            a = random.uniform(0, math.pi / 2)
            d.polygon([(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)], fill=col)
        elif k == 3: d.polygon([(cx + r * math.cos(i * math.pi / 3), cy + r * math.sin(i * math.pi / 3)) for i in range(6)], fill=col)
        elif k == 4: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=9)
        else: d.text((cx, cy), random.choice(glyphs), font=font('Bold', 74), fill=col, anchor='mm')
# central panel
px0, py0, px1, py1 = 90, 330, W - 90, 1020
d.rounded_rectangle([px0 + 14, py0 + 16, px1 + 14, py1 + 16], 60, fill='#2b2d42')
d.rounded_rectangle([px0, py0, px1, py1], 60, fill='#ffffff', outline='#2b2d42', width=8)
y = 430
for t, s, col in (('دانش‌نامه‌ی مصور', 104, '#2b2d42'), ('ریاضی', 150, '#ef476f')):
    d.text((W / 2, y), t, font=font('Bold', s), fill=col, anchor='mm', direction='rtl', language='fa'); y += s + 40
y += 10
d.rounded_rectangle([200, y - 46, W - 200, y + 52], 49, fill='#ffb703')
d.text((W / 2, y + 2), 'برای بچه‌های دبستانی', font=font('Bold', 58), fill='#2b2d42', anchor='mm', direction='rtl', language='fa')
# small row of shapes under the subtitle
yy = y + 140
for i, col in enumerate(['#4361ee', '#06d6a0', '#ef476f', '#9b5de5', '#fb8500']):
    x = W / 2 + (i - 2) * 90
    [lambda: d.ellipse([x - 24, yy - 24, x + 24, yy + 24], fill=col),
     lambda: d.polygon([(x, yy - 26), (x - 26, yy + 22), (x + 26, yy + 22)], fill=col),
     lambda: d.rectangle([x - 22, yy - 22, x + 22, yy + 22], fill=col)][i % 3]()
# author band
d.rounded_rectangle([170, 1150, W - 170, 1270], 58, fill='#ffffff', outline='#2b2d42', width=6)
d.text((W / 2, 1210), 'مجید میرزاوزیری', font=font('Bold', 64), fill='#2b2d42', anchor='mm', direction='rtl', language='fa')
im.save(__import__('sys').argv[1] if len(__import__('sys').argv) > 1 else 'gl-cover-fa-v2.jpg', 'JPEG', quality=88)
