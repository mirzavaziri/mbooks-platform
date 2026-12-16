"""finish.py OUTLINED SOURCE OUT : gives the outlined picture the natural size, the name and the description of its source, and shortens the numbers"""
import re, sys
o, s = open(sys.argv[1]).read(), open(sys.argv[2]).read()
root = re.search(r'<svg[^>]*>', s)[0]; a = {k: re.search(k + r'="([^"]*)"', root)[1] for k in ('width', 'height', 'aria-label')}
w, h = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', o).groups()
o = re.sub(r'<\?xml[^>]*\?>\s*', '', o)
o = re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{a["width"]}" height="{a["height"]}" role="img" aria-label="{a["aria-label"]}">', o, count=1)
o = re.sub(r'(?<=\d)\.(\d{2})\d+', r'.\1', o) if 'matrix' not in o else re.sub(r' d="[^"]*"', lambda m: re.sub(r'(\.\d{2})\d+', r'\1', m[0]), o)
assert '<text' not in o and '@font-face' not in o and '<image' not in o, sys.argv[2]
open(sys.argv[3], 'w').write(o)
