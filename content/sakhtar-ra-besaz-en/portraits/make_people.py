#!/usr/bin/env python3
"""people.json of the English edition from the Persian one: same pictures, links and years, with English names, digits and credit lines."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(D + '/../../sakhtar-ra-besaz/portraits/people.json'))
W = {'ویکی‌مدیا کامنز': 'Wikimedia Commons', 'نقاش ناشناس (قرن هفدهم)': 'unknown artist (seventeenth century)', 'نقاش ناشناس': 'unknown artist', 'نگارگر ناشناس': 'unknown engraver', 'عکاس ناشناس': 'unknown photographer',
     'مالکیت عمومی': 'public domain', 'ورسای': 'Versailles', 'نسخه‌ی رومی تندیس کار لوسیپوس': 'Roman copy of a sculpture by Lysippos', 'از روی کار ': 'after ', 'پیش از میلاد': 'BC', 'پیش از ': 'before ', 'حدود ': 'c. ', 'زاده‌ی ': 'born ', '،': ','}
def en(s):
    s = s.replace('آزمایشگاه ملی Los Alamos', 'Los Alamos National Laboratory')
    for a, b in W.items(): s = s.replace(a, b)
    s = re.sub('[۰-۹]', lambda m: str(ord(m[0]) - 0x6F0), s); assert not re.search('[؀-ۿ]', s), s; return s
out = {p['latin']: {**p, 'years': en(p['years']), 'credit': en(p['credit'])} for p in P.values()}
json.dump(out, open(D + '/people.json', 'w'), ensure_ascii=False, indent=1); print(len(out), 'people')
