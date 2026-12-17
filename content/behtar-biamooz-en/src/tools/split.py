#!/usr/bin/env python3
"""split.py PAGE.html OUT_DIR : one page per section of a preview (s-<id>.html), because a small machine needs very long to typeset the whole book at once.
Then: for f in OUT_DIR/s-*.html; do W=390 node test-page.cjs $f; done"""
import re, os, sys
s = open(sys.argv[1]).read(); O = sys.argv[2]; os.makedirs(O, exist_ok=True)
parts = re.split(r'(?=<h[12][ >])', s[s.index('<div class="contents"'):]); last = parts[-1]; k = last.index('<script>\n(function () {\n  "use strict"')   # the page's own closing scripts; a lab has scripts too
tail = '</div>\n' + last[k:]; parts[-1] = last[:k]; n = 0
for p in parts:
    m = re.search(r'id="sec-([^"]+)"', p[:300])
    if m: open(f'{O}/s-{m[1]}.html', 'w').write(s[:s.index('<header id="title-block-header">')] + p + tail); n += 1
print(n, 'sections')
