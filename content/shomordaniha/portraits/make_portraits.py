#!/usr/bin/env python3
"""make_portraits.py RAW_DIR OUT_DIR : crops the Wikimedia Commons originals (RAW_DIR/<name>.img) to 4:5, grey, 360x450.
The sources, authors and licences are in portraits.json beside this file; nothing else is done to the pictures."""
import sys, os
from PIL import Image, ImageOps
C = {  # centre x, centre y, width, all as fractions of the original
 'bacon': (.56, .26, .46), 'bolyai': (.5, .4, .86), 'brouwer': (.67, .14, .42), 'catalan': (.49, .30, .42), 'cayley': (.53, .28, .68),
 'demorgan': (.62, .24, .44), 'dirichlet': (.52, .34, .60), 'erdos': (.5, .42, .78), 'euler': (.45, .3, .7), 'fermat': (.5, .33, .78),
 'fibonacci': (.45, .30, .46), 'fontenelle': (.56, .5, .6), 'gauss': (.5, .3, .62), 'godel': (.5, .35, .82), 'halmos': (.55, .38, .98),
 'knuth': (.48, .40, .72), 'littlewood': (.53, .49, .6), 'lucas': (.46, .36, .62), 'mobius': (.48, .31, .56), 'pascal': (.42, .31, .66),
 'poincare': (.46, .40, .52), 'polya': (.5, .28, .72), 'riemann': (.5, .34, .62), 'ulam': (.42, .30, .52), 'wiener': (.5, .42, 1),
 'wiles': (.50, .30, .56), 'wittgenstein': (.43, .30, .70)}
if __name__ == '__main__':
    raw, out = sys.argv[1:3]
    for k, (cx, cy, w) in C.items():
        im = ImageOps.grayscale(Image.open(f'{raw}/{k}.img').convert('RGB')); iw, ih = im.size; cw = w * iw; ch = min(cw * 1.25, ih); cw = ch / 1.25
        x, y = min(max(cx * iw - cw / 2, 0), iw - cw), min(max(cy * ih - ch / 2, 0), ih - ch)
        ImageOps.autocontrast(im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((360, 450), Image.LANCZOS), cutoff=.3).save(f'{out}/{k}.jpg', quality=80, optimize=True, progressive=True)
    print(len(C), 'portraits')
