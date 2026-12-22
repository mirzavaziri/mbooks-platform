#!/usr/bin/env python3
"""build.py OUT.md : joins src/, turns the English keywords of the sources into the (Persian) ones that api/src/convert-author-md.ts reads, and curls the quotation marks.
Keywords of the sources: see KIND, TAG and the rules below. Formulas, code and web addresses are left alone."""
import glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
KIND = {'definition': 'تعریف', 'theorem': 'قضیه', 'lemma': 'لم', 'proposition': 'گزاره', 'corollary': 'نتیجه', 'example': 'مثال', 'remark': 'یادداشت', 'proof': 'اثبات', 'exercise': 'تمرین', 'code': 'کد', 'lab': 'آزمایشگاه',
        'figure': 'شکل', 'person': 'حاشیه-شخص', 'history': 'حاشیه-تاریخی', 'quote': 'حاشیه-نقل‌قول', 'aside': 'حاشیه-آزاد', 'thread': 'جعبه-پژوهشی', 'authors': 'جعبه-کار-خودمان', 'proofs': 'جعبه-مسیر-اثبات'}
TAG = {'pure': 'محض', 'math olympiad': 'المپیاد ریاضی', 'computing olympiad': 'المپیاد کامپیوتر', 'algorithm': 'الگوریتم', 'programming': 'برنامه‌نویسی', 'computer science': 'علوم کامپیوتر', 'research project': 'پروژه‌ی پژوهشی'}
FIELD = {'file': 'پرونده', 'name': 'نام', 'years': 'سال‌ها', 'speaker': 'گوینده', 'source': 'منبع'}
def curl(s):
    keep = []
    def k(m): keep.append(m[0]); return f'\x03{len(keep) - 1}\x03'
    s = re.sub(r'\$\$.*?\$\$|\$[^$]*\$|https?:\S+|`[^`]*`', k, s, flags=re.S)
    s = re.sub(r'(^|[\s(\[—*])"', r'\1“', s, flags=re.M); s = s.replace('"', '”')
    s = re.sub(r"(^|[\s(\[“])'(?=\w)", r'\1‘', s, flags=re.M); s = s.replace("'", '’')
    return re.sub('\x03(\\d+)\x03', lambda m: keep[int(m[1])], s)
def part(t):
    if m := re.fullmatch(r'hint (\d)', t): return f'راهنمایی {m[1]}'
    if t == 'solution': return 'پاسخ'
    if m := re.fullmatch(r'numeric answer: (\S+) \| box: "(.*)"', t): return f'جواب عددی: {m[1]} | کادر: «{curl(m[2])}»'
    return {'learn more': 'بیشتر بدانید', 'why?': 'چرا؟'}[t]
def head(l):
    m = re.fullmatch(r'::: (\w+)( runnable)?( #[\w-]+)?(?: "(.*)")?(?: \[(.*)\])?', l); assert m, l
    return f'::: {KIND[m[1]]}' + (' قابل‌اجرا' if m[2] else '') + (m[3] or '') + (f' «{curl(m[4])}»' if m[4] else '') + (f' [{", ".join(TAG[t.strip()] for t in m[5].split(","))}]' if m[5] else '')
out, buf, fence = [], [], False
def flush():
    if buf: out.append(curl('\n'.join(buf))); buf.clear()
src = '\n'.join(open(f).read() for f in sorted(glob.glob(D + '/src/ch*.md')) + [D + '/src/zz-back.md'])
for l in src.split('\n'):
    if l.startswith('```'): flush(); out.append(l); fence = not fence
    elif fence: out.append(l)
    elif l == '# Glossary': flush(); out.append('# واژه‌نامه')
    elif l.startswith('::: '): flush(); out.append(head(l))
    elif l.startswith('--- '): flush(); out.append('--- ' + part(l[4:]))
    elif m := re.match(r'(file|name|years|speaker|source): (.*)', l): flush(); out.append(f'{FIELD[m[1]]}: {m[2] if m[1] == "file" else curl(m[2])}')
    else: buf.append(l)
flush(); open(sys.argv[1], 'w').write('\n'.join(out)); print(len(re.sub(r'\$[^$]*\$', 'x', src).split()), 'words')
