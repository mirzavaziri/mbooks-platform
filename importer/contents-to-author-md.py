#!/usr/bin/env python3
"""Author-md (docs/author-guide.md ::: markup) for the logic book and the glossary, from the bazaar seeder data."""
import json, os, re, sys
from PIL import Image
D='/root/EducationMarket/backend/database/seeders/data'
W='/root/review-s1/contents-move'
FA=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def fa(n): return str(n).translate(FA)

# ---------- logic ----------
L=json.load(open(f'{D}/logicbook_puzzles.json'))
out=[]
for c in L:
    n=c['chapter_number']
    out.append(f"# {c['title']}\n")
    intro=(c.get('intro_text') or '').strip()
    if n==0: intro=intro.split('\nفهرست')[0].strip()
    intro=intro.replace('1392','۱۳۹۲')
    if intro:
        if c['puzzles']:
            out.append(f"## {fa(n)}.۰ سرآغاز\n")
            for q in intro.split('\n'):
                q=q.strip()
                if not q: continue
                who,_,txt=q.partition(':')
                out.append(f"::: حاشیه-نقل‌قول\n{txt.strip()}\nگوینده: {who.strip()}\n:::\n" if txt else q+'\n')
        else:
            out.append(f"## {fa(n)}.۱ {c['title']}\n")
            out.append(intro+'\n')
    for i,p in enumerate(c['puzzles'],1):
        out.append(f"## {fa(n)}.{fa(i)} معمای {fa(i)}\n")
        st,ans=p['statement'].strip(),p['answer'].strip()
        k=re.search(r'(^|\n)\s*حل\s*[.:]',ans)
        if k and k.start()>0:  # the source put the end of the statement before «حل.» in the answer
            st=st+'\n\n'+ans[:k.start()].strip(); ans=ans[k.start():].strip()
        ans=re.sub(r'^\s*حل\s*[.:]\s*','',ans)
        out.append(f"::: تمرین\n{st}\n--- پاسخ\n{ans}\n:::\n")

def fix_logic(t):
    """Conversion slips of the seeder text (not the author's wording): HTML entities, number lists
    that were stored in visual (reversed) order, and the 3.10 code table flattened to one cell per line."""
    import html
    t = html.unescape(t)
    R = {
        '۲۵ ٬... ۴٬ ۳٬ ۲٬ ۱٬': '۱، ۲، ۳، ۴، ...، ۲۵',
        '.۱۹  ۱۷٬ ۱۵٬ ۱۳٬ ٬k ۸٬ ۷٬ ۵٬ ۴٬ ۲٬': '۲، ۴، ۵، ۷، ۸، $k$، ۱۳، ۱۵، ۱۷، ۱۹.',
        '.۱۲ ۱۱٬ ۱۰٬ ۹٬ ۸٬ ۷٬ ۴٬ ۲٬ ۱٬ ۰٬': '۰، ۱، ۲، ۴، ۷، ۸، ۹، ۱۰، ۱۱، ۱۲.',
        '.۱۴۲ ۱۳۶٬ ۱۳۰٬ ۱۲۸٬ ۱۲۴٬': '۱۲۴، ۱۲۸، ۱۳۰، ۱۳۶، ۱۴۲.',
        '.b+c+d+e=142': 'b+c+d+e=142.',
        '...13925951۰51': '۱۳۹۲۵۹۵۱۰۵۱...',
        '.۲۱ ۲۰٬ ۱۹٬ ۱۸٬ ۱۷٬ ۱۶٬ ۱۵٬ ۱۴٬ ۱۳٬ ۱۲٬': '۱۲، ۱۳، ۱۴، ۱۵، ۱۶، ۱۷، ۱۸، ۱۹، ۲۰، ۲۱.',
        '5۰5۰۰': '۵۰۵۰۰',
    }
    for a, b in R.items():
        assert a in t, a
        t = t.replace(a, b)
    FA = '۰۱۲۳۴۵۶۷۸۹'
    d = lambda n: ''.join(FA[int(c)] for c in str(n))
    head = 'این کدها عبارتند از'
    k = t.index(head) + len(head)
    end = t.index('\n\nاکنون ستون‌های ۱ تا ۱۰')
    rows = ['| بطری | ' + ' | '.join('دستگاه ' + d(i) for i in range(1, 11)) + ' |', '|' + ' --- |' * 11]
    for r in list(range(1, 7)):
        rows.append('| ' + d(r) + ' | ' + ' | '.join(d(((r - 1) >> i) & 1) for i in range(10)) + ' |')
    rows.append('| ... |' + ' ... |' * 10)
    rows.append('| ' + d(1024) + ' |' + ' ۱ |' * 10)
    t = t[:k] + ':\n\n' + '\n'.join(rows) + t[end:]
    # Inline formulas the Word extraction dropped (blank gaps), flattened superscripts/subscripts,
    # and number lists or expressions stored in reversed visual order. Each (old, new, count) must
    # occur exactly `count` times. Reconstructed from the solutions (see logic/en/notes-3..5.md).
    R2 = [
        # 2.8, 2.9: «۲-۶۰» is 60-2 typed in visual order
        ('لذا ۲-۶۰ یا ۴-۶۰ باید', 'لذا $60-2$ یا $60-4$ باید', 1),
        ('چون ۵-۶۰ مضرب', 'چون $60-5$ مضرب', 1),
        # 4.5, 4.6
        ('یک عدد چهار رقمی به شکل  داریم', 'یک عدد چهار رقمی به شکل $\\overline{abcd}$ داریم', 1),
        ('یک عدد ده رقمی به شکل  داریم', 'یک عدد ده رقمی به شکل $\\overline{abcdefghij}$ داریم', 1),
        # 4.9
        ('کدی چهار رقمی به صورت   را', 'کدی چهار رقمی به صورت $\\overline{abcd}$ را', 1),
        ('کد چهار رقمی   را پیدا', 'کد چهار رقمی $\\overline{abcd}$ را پیدا', 1),
        ('۸۵۱۷ ۸۲۵۳٬ ۶۹۲۴٬ ۶۳۸۴٬ ۵۹۱۶٬ ۵۱۲۷٬ ۴۵۲۱٬ ۴۳۵۱٬ ۲۱۸۶٬',
         '۲۱۸۶، ۴۳۵۱، ۴۵۲۱، ۵۱۲۷، ۵۹۱۶، ۶۳۸۴، ۶۹۲۴، ۸۲۵۳، ۸۵۱۷', 1),
        # 4.11
        ('یکی از دانشجویان می‌گوید: «دقیقاً  همکلاسی', 'یکی از دانشجویان می‌گوید: «دقیقاً $\\frac{12}{17}$ همکلاسی', 1),
        ('دانشجوی دیگری می‌گوید: «دقیقاً  همکلاسی', 'دانشجوی دیگری می‌گوید: «دقیقاً $\\frac{5}{7}$ همکلاسی', 1),
        ('دانشجوی اول گفته  همکلاسی', 'دانشجوی اول گفته $\\frac{84}{119}$ همکلاسی', 1),
        ('دانشجوی دوم گفته  همکلاسی', 'دانشجوی دوم گفته $\\frac{85}{119}$ همکلاسی', 1),
        # 4.13
        ('ممکن است b یا  باشد.', 'ممکن است b یا $\\frac{a+b}{a}$ باشد.', 1),
        ('چون   عددی طبیعی است.', 'چون $\\frac{a+b}{a}$ عددی طبیعی است.', 1),
        ('ممکن است  باشد؟)', 'ممکن است $\\frac{8}{3}$ باشد؟)', 1),
        ('نتیجه بگیریم که   نیز عددی طبیعی', 'نتیجه بگیریم که $\\frac{a+b}{b}$ نیز عددی طبیعی', 1),
        ('در صورتی ممکن است رخ دهد که  +۱ و ۱+   هر دو', 'در صورتی ممکن است رخ دهد که $\\frac{b}{a}+1$ و $1+\\frac{a}{b}$ هر دو', 1),
        ('C عدد n۲ را', 'C عدد $2n$ را', 2),
        ('عدد من نمی‌تواند  باشد.)', 'عدد من نمی‌تواند $\\frac{15}{10}$ باشد.)', 1),
        # 4.14
        ('عددی چهار رقمی مانند  داریم', 'عددی چهار رقمی مانند $\\overline{abcd}$ داریم', 1),
        ('عدد  حاصل می‌شود.', 'عدد $\\overline{dcba}$ حاصل می‌شود.', 1),
        ('از آنجایی که   چهار برابر', 'از آنجایی که $\\overline{dcba}$ چهار برابر', 1),
        ('رقم یکان عدد   باید', 'رقم یکان عدد $\\overline{dcba}$ باید', 1),
        # 4.17: «۱-», «۲-» and «7-}» are minus signs typed in visual order
        ('a برابر ۱- شود', 'a برابر $-1$ شود', 1),
        ('a نیز ۲- می‌شود', 'a نیز $-2$ می‌شود', 1),
        ('{3,3,4,5,7-}', '$\\{-3,3,4,5,7\\}$', 1),
        # 4.22
        ('اعداد n ٬... ۲٬ ۱٬ را', 'اعداد ۱، ۲، ...، $n$ را', 1),
        # 4.24
        ('ضریب x2', 'ضریب $x^2$', 1),
        # 4.27: the sums were stored in reversed order
        ('۱ +  ۲+  ۳+ ۴ + ۶۵ + ۷ + ۸ + ۹', '$9+8+7+65+4+3+2+1$', 1),
        ('۲۱ + ۴۳ + ۵ + ۶ + ۷ + ۸ + ۹', '$9+8+7+6+5+43+21$', 1),
        # 4.29
        ('عدد 146 عددی', 'عدد $14^6$ عددی', 1),
        ('عدد 226 عددی', 'عدد $22^6$ عددی', 1),
        ('پاسخ 186 است', 'پاسخ $18^6$ است', 1),
        # 4.30
        ('p1، ...، pn', '$p_1$، ...، $p_n$', 2),
        ('a=p1 … pn+1', '$a=p_1\\cdots p_n+1$', 1),
        ('همهٔ pi ها', 'همهٔ $p_i$ ها', 1),
        ('فرض کنیم p=pj.', 'فرض کنیم $p=p_j$.', 1),
        ('چون pj مقسوم‌علیه a و مقسوم‌علیه p1 ، ...، pn است پس pj باید',
         'چون $p_j$ مقسوم‌علیه a و مقسوم‌علیه $p_1$، ...، $p_n$ است پس $p_j$ باید', 1),
        # 5.1
        ('\n۳ ۲٬ ۱٬\n', '\n۱، ۲، ۳\n', 1),
        ('\n۱۰ ۹٬ ۸٬ ۷٬ ۶٬ ۵٬\n', '\n۵، ۶، ۷، ۸، ۹، ۱۰\n', 1),
        # 5.4: flattened powers 4×3^9 and 3^10
        ('۴×۳۹', '$4\\times3^9$', 2),
        ('از ۳۱۰ است', 'از $3^{10}$ است', 1),
        # 5.8
        ('۳۵۶ ۲۴۶٬ ۱۴۵٬ ۱۲۳٬', '۱۲۳، ۱۴۵، ۲۴۶، ۳۵۶', 1),
        # 5.14
        ('تعداد کل آشنایی‌ها برابر  می‌باشد', 'تعداد کل آشنایی‌ها برابر $\\frac{n(n-1)}{2}$ می‌باشد', 1),
        ('حداقل ۳ -   آشنایی', 'حداقل $\\frac{n(n-1)}{2}-3$ آشنایی', 1),
        # 5.16, 5.17, 5.19: sets stored in reversed order
        ('{۱۰۰ ۹۹٬ ٬... ۲٬ ۱٬}', '$\\{1,2,\\ldots,99,100\\}$', 1),
        ('{۱۰ ۹٬ ٬... ۲٬ ۱٬}', '$\\{1,2,\\ldots,9,10\\}$', 1),
        ('{۵ ۲٬ ۰٬}', '$\\{0,2,5\\}$', 1),
        ('{۱۰ ۷٬ ۵٬ ۴٬ ۲٬ ۰٬}', '$\\{0,2,4,5,7,10\\}$', 1),
    ]
    for a, b, n in R2:
        assert t.count(a) == n, (a, t.count(a))
        t = t.replace(a, b)

    # Tables/figures flattened to one cell per paragraph (4.15, 4.19, 5.9, 5.11). The cells came out
    # row by row in visual left-to-right order (the author's «ستون اول» in 4.19 is the last cell of
    # each row, i.e. the right-most). MathJax draws an array left to right, so the rows are written
    # in that same visual order: the page looks as in the book, first column on the right.
    def grid(t, anchor, cells, rows):
        i = t.index(anchor) + len(anchor)
        j = i
        while True:  # the run of one-number paragraphs after the anchor
            m = re.match(r'\n+‍?([۰-۹]+)(?=\n)', t[j:])
            if not m: break
            j += m.end()
        got = re.findall(r'[۰-۹]+', t[i:j])
        assert got == [fa(c) for c in cells], (anchor, got)
        body = '\\\\\\hline '.join('&'.join(str(c) if c else '\\phantom{0}' for c in r) for r in rows)
        arr = '$$\\begin{array}{|' + 'c|' * len(rows[0]) + '}\\hline ' + body + '\\\\\\hline\\end{array}$$'
        return t[:i] + '\n\n' + arr + t[j:]
    t = grid(t, 'ابتدا اعداد را به صورت زیر در جدول می‌گذاریم.',
             [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9, 16, 15, 14, 13],
             [[4, 3, 2, 1], [8, 7, 6, 5], [12, 11, 10, 9], [16, 15, 14, 13]])
    t = grid(t, 'جدول زیر را در نظر بگیرید.',
             [8, 6, 4, 1, 5, 2, 1, 3, 1, 7, 2, 4, 4, 3, 2, 1],
             [[8, 6, 4, 1], [5, 2, 1, 3], [1, 7, 2, 4], [4, 3, 2, 1]])
    t = grid(t, 'فقط یک خانهٔ دیگر را تهدید می‌کند.',
             [4, 3, 2, 1, 2, 1, 4, 3],
             [[4, 3, 2, 1], [2, 1, 4, 3]])
    # 5.11: the empty cells were lost; the layouts below reproduce the surviving numbers in reading
    # order and were checked by script (the 4- and 3-tile layouts force the rest and no tile can be
    # dropped; the 2-tile layout forces the rest).
    t = grid(t, 'آنها را به شکل زیر قرار دهیم.',
             [2, 2, 1, 1, 4, 4, 3, 3],
             [[2, 2, 1, 1], [0, 0, 0, 0], [4, 4, 3, 3], [0, 0, 0, 0]])
    t = grid(t, 'سه سرامیک به شکل زیر بگذاریم.',
             [1, 1, 3, 3, 2, 2],
             [[0, 1, 1, 0], [0, 0, 0, 0], [3, 3, 2, 2], [0, 0, 0, 0]])
    t = grid(t, 'شکل زیر را ببینید.',
             [1, 1, 2, 2],
             [[0, 0, 1, 1], [0, 2, 2, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
    # leftover double spaces inside lines are typing slips, not gaps
    t = re.sub(r'(?<=\S)  +(?=\S)', ' ', t)
    # Author slips found while translating (logic-root-en/src/notes-*.md), the same corrections
    # as in the English edition; approved by the owner on 2026-12-10. Each must occur exactly once.
    R3 = [
        # 2.15: the statements' digits
        ('در اینجا برابر 1 است.', 'در اینجا برابر ۱ است.'),
        ('در اینجا برابر 2 است.', 'در اینجا برابر ۲ است.'),
        ('در اینجا برابر 3 است.', 'در اینجا برابر ۳ است.'),
        ('در اینجا برابر 4 است.', 'در اینجا برابر ۴ است.'),
        # 2.8, 2.9: «one of» would also allow two mistaken fairies (possible, see 2.9)
        ('آیا امکان دارد که یکی از پری‌ها اشتباه کرده باشد؟', 'آیا امکان دارد که دقیقاً یکی از پری‌ها اشتباه کرده باشد؟'),
        ('آیا امکان دارد که دو تا از پری‌ها اشتباه کرده باشند؟', 'آیا امکان دارد که دقیقاً دو تا از پری‌ها اشتباه کرده باشند؟'),
        # 3.2: G and H were in the heavier pan in the FIRST weighing
        ('و با توجه به توزین دوم اکنون', 'و با توجه به توزین اول اکنون'),
        ('سکهٔ تقبلی', 'سکهٔ تقلبی'),
        # 3.6: 31 was eliminated in round one; the pair is 30 and 32
        ('وزنهٔ سی‌ام از وزنهٔ سی و یکم سبک‌تر', 'وزنهٔ سی‌ام از وزنهٔ سی و دوم سبک‌تر'),
        # 3.8
        ('بطری مسموم را استفاده کنیم', 'بطری مسموم را پیدا کنیم'),
        # 3.11: the case analysis assumes d is lighter than e
        ('در توزین دوم b,d,e را می‌گذاریم.', 'در توزین دوم b,d,e را می‌گذاریم (دو وزنهٔ آخر را طوری نام‌گذاری می‌کنیم که d از e سبک‌تر باشد).'),
        # 4.2
        ('شما متوجه می‌شود که', 'شما متوجه می‌شوید که'),
        # 4.13: with a=3, b=5 C announces 15; and the question is about A holding ab-b
        ('عدد A برابر ۳ و عدد B برابر ۱۵ باشد', 'عدد A برابر ۳ و عدد B برابر ۵ باشد'),
        ('چرا A دچار تردید می‌شود و نمی‌تواند عدد B را تعیین کند؟ چون ab-b مقسوم‌علیهی از ab است.',
         'چرا A، اگر عددش ab-b می‌بود، باز هم دچار تردید می‌شد و نمی‌توانست عدد B را تعیین کند؟ تنها به این دلیل که ab-b مقسوم‌علیهی از ab است.'),
        # 4.16
        ('این کار امکان ندارد .هر', 'این کار امکان ندارد. هر'),
        ('تعداد مستطیل‌های سیاه و سفید', 'تعداد خانه‌های سیاه و سفید'),
        # 4.22
        ('n حداقل چند باشد تا پس از ۳ مرحله فهرست تکراری ایجاد نشود؟', 'n حداقل چند باشد تا در ۳ مرحلهٔ اول فهرست تکراری ایجاد نشود؟'),
        # 4.25: the arc opposite a 60° inscribed angle is 120°; the angle itself is what falls below 60°
        ('بدین ترتیب کمان روبرو به یکی از زاویه‌ها کمتر از ۶۰ درجه خواهد شد', 'بدین ترتیب یکی از زاویه‌های آن کمتر از ۶۰ درجه خواهد شد'),
        # 4.26: 1434 as four consecutive digits
        ('آیا عدد ۱۴۳۴ ظاهر می‌شود؟', 'آیا ۱۴۳۴ به صورت چهار رقم متوالی در این دنباله ظاهر می‌شود؟'),
        # 4.28: six minutes are reached when the 5-minute timer runs out again
        ('آن را بر می‌گردانیم و در نتیجه زمان ۶ دقیقه را اندازه گرفته‌ایم.', 'آن را بر می‌گردانیم و وقتی دوباره تمام شود، زمان ۶ دقیقه را اندازه گرفته‌ایم.'),
        # 5.5
        ('که از طریق تقسیم ۹۷ بر ۱۶ به دست می‌آید', 'که از طریق تقسیم ۷۹ بر ۱۶ به دست می‌آید'),
        # 5.7: the small weights must total less than the shortfall of EACH near-1 kg weight
        ('داشته باشیم و و بقیهٔ وزنه‌ها را طوری انتخاب کنیم که مجموع کل آنها از میزان کسری مجموع آن سه وزنه نسبت به سه کیلو کمتر باشد (مثلاً بقیه طوری باشند که جمع کل آنها از سه هزارم کمتر شود).',
         'داشته باشیم و بقیهٔ وزنه‌ها را طوری انتخاب کنیم که مجموع کل آنها از میزان کسری هر یک از آن سه وزنه نسبت به یک کیلوگرم کمتر باشد (مثلاً بقیه طوری باشند که جمع کل آنها از یک هزارم گرم کمتر شود).'),
        # 5.12: the 2×2 argument needs diagonal neighbours
        ('درختی قطع شده در همسایگی ما نباشد', 'درخت قطع شدهٔ دیگری در همسایگی ما (در هر جهت، از جمله در امتداد قطرها) نباشد'),
        # 5.16, 5.17: the solutions use a member with itself (3·3, 10·10; f = 2x)
        ('اگر حاصل‌ضرب هیچ دو عضو آن، عضوی از آن نباشد', 'اگر حاصل‌ضرب هیچ دو عضو آن (نه لزوماً متمایز)، عضوی از آن نباشد'),
        ('اگر مجموع هیچ دو عضو آن، عضوی از آن نباشد', 'اگر مجموع هیچ دو عضو آن (نه لزوماً متمایز)، عضوی از آن نباشد'),
        # 5.19: state the answer
        ('یکی از این دو عدد را در مجموعهٔ A قرار می‌دهیم).', 'یکی از این دو عدد را در مجموعهٔ A قرار می‌دهیم). پس تعداد اعضای A در کمترین حالت ممکن ۵ است.'),
    ]
    for a, b in R3:
        assert t.count(a) == 1, (a, t.count(a))
        t = t.replace(a, b)
    return t
open(f'{W}/logic/logic.author.md','w').write(fix_logic('\n'.join(out)))

# ---------- glossary ----------
G=sorted(json.load(open(f'{D}/glossary_terms.json')),key=lambda t:t['order_index'])
os.makedirs(f'{W}/glossary/figures',exist_ok=True)
out=[];letters=[]
for t in G:
    if t['letter'] not in letters: letters.append(t['letter'])
ci={l:i+1 for i,l in enumerate(letters)}
cur=None;k=0
out.append("# درباره‌ی این دانش‌نامه\n\n## ۰.۱ درباره‌ی این دانش‌نامه\n\nدر این دانش‌نامه‌ی مصور "+fa(len(G))+" واژه‌ی ریاضی به ترتیب الفبای فارسی آمده است. کنار هر واژه یک تصویر و توضیحی ساده هست تا بچه‌های دبستانی معنای آن را با زبان خودشان بفهمند.\n")
for t in G:
    if t['letter']!=cur:
        cur=t['letter'];k=0;out.append(f"# {cur}\n")
    k+=1
    base='gl-'+t['slug']
    src=f"{D}/glossary_images/{t['image_filename']}"
    dst=f"{W}/glossary/figures/{base}.jpg"
    if os.path.exists(src) and not os.path.exists(dst):
        im=Image.open(src)
        if im.mode in('RGBA','LA','P'):
            im=im.convert('RGBA');bg=Image.new('RGB',im.size,'white');bg.paste(im,mask=im.split()[-1]);im=bg
        im=im.convert('RGB');im.thumbnail((800,800));im.save(dst,'JPEG',quality=82,optimize=True)
    elif not os.path.exists(src): sys.stderr.write('missing image '+src+'\n')
    out.append(f"## {fa(ci[cur])}.{fa(k)} {t['term_fa']}\n")
    out.append(f"::: شکل\nپرونده: {base}.jpg\n{t['term_fa']} ({t['term_en']})\n:::\n")
    out.append(t['description'].strip()+'\n')
open(f'{W}/glossary/glossary.author.md','w').write('\n'.join(out))
print('logic chapters',len(L),'puzzles',sum(len(c['puzzles']) for c in L),'| glossary terms',len(G),'letters',len(letters))
