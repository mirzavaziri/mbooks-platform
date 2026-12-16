#!/usr/bin/env python3
"""errata.py DUMP.json [LIVE...] : writes errata.json (to apply) and checks that every old text occurs exactly once in its field; changes nothing in the book.
Sources: errata-1, -2a, -2b, -3a, -3b, -4a, -4b of the English translation (content/shomordaniha-en/src); each item was checked again against the mathematics or the program."""
import json, sys, os, re
D = os.path.dirname(os.path.abspath(__file__)); B = {b['id']: b['fields'] for b in json.load(open(sys.argv[1]))['blocks']}
E = [  # block, field, old, new, why
('c1-06-060', 'prompt', '$7\times9$', r'$7\times9$', 'a TAB stands in place of \\t'),
('c1-06-026', 'hints', '$j+3(t)', '$j+3t', 'stray brackets'),
('c1-06-016', 'hints', r'پاسخ برای $n\geqslant2$ برابر $2^{n+2}-5$ است (و برای $n=1$ برابر $3$).', 'پاسخ برای هر $n$ برابر $2^{n+2}-5$ است.', 'the formula holds for n = 1 too; search of all states gives 3, 11, 27, 59 for n = 1..4'),
('c1-03-012', 'text', 'پس دست‌کم برای این $n$ها از الگوریتم ما', 'پس دست‌کم برای $n=4,5,6$ از الگوریتم ما', 'for n = 2, 3 the formula 2n-4 does not apply'),
('c2-03-021', 'body', r'=\sum_{i=0}^r\binom r{k-i}', r'=\sum_{i=0}^k\binom r{k-i}', 'upper limit; tested for all n <= 10'),
('c2-03-068', 'body', r'=\sum_{i=0}^r\binom kiP(r,k-i)', r'=\sum_{i=0}^k\binom kiP(r,k-i)', 'upper limit; tested for all n <= 10'),
('c2-03-072', 'text', 'برنامهٔ زیر همهٔ اتحادهای این بخش را', 'برنامهٔ زیر اتحادهای اصلی این بخش را', 'the program does not contain all of them'),
('c2-04-078', 'sol', r'با هر سه جواب $1+2+1+0$، $1+0+2+1$ و $0+1+2+1$', r'با هر چهار جواب $1+2+1+0$، $1+2+0+1$، $1+0+2+1$ و $0+1+2+1$', 'the 0 has four places'),
('c2-05-009', 'hints', '$i$، $j-i$، $k-j$ و $n-k$', '$i-1$، $j-i$، $k-j$ و $n-k$', 'the sum n-1 needs i-1'),
('c2-05-014', 'hints', 'هر دسته یک ضریب دوجمله‌ای است.', 'تعداد اعضای هر دسته با ضرایب دوجمله‌ای به دست می‌آید.', 'in the example the groups have 84, 36 = 21 + 15, 4, 1 members'),
('c2-02-041', 'qsource', '*اندیشه‌ها*', 'اندیشه‌ها', 'this field takes no emphasis; the asterisks are printed'),
('c3-03-018', 'bio', 'کمربندی را یک دور بپیچانید', 'کمربندی را نیم دور بپیچانید', 'a full twist gives a two-sided band'),
('c3-03-043', 'body', r"\sum_{d':\;d'|d|m}", r"\sum_{d:\;d'|d|m}", 'the sum runs over d'),
('c3-02-059', 'text', 'با سه روش حساب می‌کند', 'با دو روش حساب می‌کند', 'the program has phi_count and phi_pie only'),
('c3-02-029', 'text', 'همهٔ حکم‌های این بخش تا اینجا را', 'حکم‌های اصلی این بخش تا اینجا را', 'the program tests derangements, onto functions and teams only'),
('c3-03-000', 'text', 'هر تابع ضربی توسط مقادیرش', 'هر تابع ضربی (به جز تابعی که همه جا صفر است) توسط مقادیرش', 'the zero function; approved by the author 2026-12-16'),
('c3-02-047', 'body', r'مجموع حاصلضرب‌های $k$تایی از عناصر متمایز مجموعهٔ $\{b_1,b_2,\ldots,b_n\}$', r'مجموع حاصلضرب‌های $k$تایی از اعضای خانوادهٔ $\{b_1,b_2,\ldots,b_n\}$ با اندیس‌های متمایز', 'equal b_i; approved by the author 2026-12-16'),
('c3-02-047', 'body', '$C_k$ مجموع حاصلضرب‌های $k$تایی از $c_i$ها باشد', '$C_k$ به همین معنی مجموع حاصلضرب‌های $k$تایی از $c_i$ها باشد', 'the same; approved by the author 2026-12-16'),
('c3-02-043', 'code', '# زن i بین مرد i و مرد i+1 می‌نشیند', '# women[i] بین men[i] و men[i+1] می‌نشیند', 'comment only'),
('c3-03-008', 'body', 'همان طور که در برهان قبل دیدیم', 'همان طور که در برهان مربوط به تعداد مقسوم‌علیه‌ها دیدیم', 'two other proofs stand between'),
('c1-02-022', 'body', 'نبوده ببرید.\\\n', 'نبوده ببرید.<br>', 'a backslash is printed at the end of the line'),
('c1-00-003', 'text', 'در او حیرانیم\\\n', 'در او حیرانیم<br>', 'the same'), ('c1-00-003', 'text', 'مثالی دانیم\\\n', 'مثالی دانیم<br>', 'the same'), ('c1-00-003', 'text', 'عالم فانوس\\\n', 'عالم فانوس<br>', 'the same')]
E += [(p, 'text', a + '\\\n', a + '<br>', 'the same') for p in ('pref1386-008', 'pref1393-004', 'pref2026-015') for a in ('مجید میرزاوزیری', 'دانشگاه فردوسی مشهد')]
# from errata-3b, -4a, -4b
E += [
 ('c3-05-050', 'body', 'آخرین تمرین این فصل همین است', 'تمرین یکی مانده به آخر این فصل همین است', 'The exercise on functions and their ranges (c3-06-052) is the last but one; the last is a recurrence.'),
 ('c3-06-000', 'text', 'در شش دسته آمده\u200cاند', 'در پنج دسته آمده\u200cاند', 'The exercises stand under five headings, not six.'),
 ('c3-05-051', 'text', 'و دو قضیهٔ اخیر را با ضرب کردن واقعی چندجمله\u200cای\u200cها می\u200cآزماید', 'و قضیهٔ مربوط به توان\u200cهای فاکتوریلی افزایشی را با ضرب کردن واقعی چندجمله\u200cای\u200cها می\u200cآزماید', 'The program multiplies polynomials only for @thm-rising (its first formula); it does not test @thm-stir.'),
 ('c3-06-016', 'hints', 'از دو تمرین قبل و تمرین', 'از تمرین قبل و تمرین', 'Only the previous exercise is needed; the one before it (subsets round a circle) has no part in this.'),
 ('c3-05-012', 'body', 'تمرین ۲.۵ را ببینید', 'تمرین\u200cهای بخش ۲.۵ را ببینید', '2.5 is a section, not an exercise (the exercise meant is c2-05-018).'),
 ('refs-008', 'text', 'https://mathshistory.st-andrews.ac.uk/Quotations/<نام>/', 'https://mathshistory.st-andrews.ac.uk/Biographies/<نام>/quotations/', 'The address of the quotation pages does not exist (404, tried on 2026-12-16); the new form works.'),
 ('refs-002', 'text', 'نسخهٔ الکترونیکی رایگان آن را', 'نسخهٔ الکترونیکی رایگان ویرایش دوم آن را', 'The book listed is the third edition; the free electronic version is of the second.'),
 ('c3-04-006', 'text', 'جواب این چهار سؤال را', 'جواب چهار سؤال اول را', 'Eight questions have just been described; the first four are meant.'),
 ('c3-05-013', 'text', 'سطرهای $r=1$ تا $6$ این دو مثلث چنین\u200cاند', 'سطرهای $r=1$ تا $6$ دو مثلث اخیر چنین\u200cاند', 'Three triangles have been mentioned; the table shows the last two.'),
 ('c3-05-045', 'body', 'توان\u200cهای معمولی متغیر $x$ را بر حسب توان\u200cهای فاکتوریلی کاهشی اول تا ششم آن بنویسید.', 'توان\u200cهای معمولی اول تا ششم متغیر $x$ را بر حسب توان\u200cهای فاکتوریلی کاهشی آن بنویسید.', 'It is the ordinary powers that run from the first to the sixth.'),
 ('c3-06-030', 'prompt', 'تعداد رشته\u200cهای نامتناوب ۱۲ رقمی', 'تعداد رشته\u200cهای نامتناوب ۱۲ رقمی از ۰ و ۱', 'The strings are of 0 and 1; with the digits 0 to 9 the number is another.'),
 ('c4-03-019', 'sol', 'برای $111000$، $110100$ و $101100$ این اتفاق در آخرین رقم می\u200cافتد، یعنی وقتی که تعداد $1$ها و $0$ها برابر $3$ است. برای $110010$ در چهارمین رقم (تعداد $2$) و برای $101010$ در دومین رقم (تعداد $1$) رخ می\u200cدهد.', 'برای $111000$ و $110100$ این اتفاق در آخرین رقم می\u200cافتد، یعنی وقتی که تعداد $1$ها و $0$ها برابر $3$ است. برای $110010$ در چهارمین رقم (تعداد $2$) و برای $101100$ و $101010$ در دومین رقم (تعداد $1$) رخ می\u200cدهد.', 'In $101100$ the numbers of 1s and 0s become equal at the second digit ($10$), not at the last one.'),
 ('c4-01-009', 'body', '(برنامهٔ پایین بخش، رابطه را برای همهٔ $r\\leqslant30$ با شمارش مستقیم تحقیق می\u200cکند.)', '(شمارش مستقیم، رابطه را برای همهٔ $r\\leqslant30$ تأیید می\u200cکند.)', 'Neither program of the section tests this relation (they are about the Bell numbers and the sequences), and no program of chapter 3 does. The relation is true; check_4a.py has counted it for $r\\leqslant30$.'),
 ('c4-02-000', 'text', '(@thm-pascal-p، با جای $r$ و $n$ که عوض شده است)', '(@thm-pascal-p، با حروف $r$ و $n$ به جای حروف آنجا)', '@thm-pascal-p is written with $n$ and $k$; $r$ and $n$ have not changed places.'),
 ('c4-06-007', 'hints', '$a_i$ را تعداد $1$هایی بگیرید که پیش از $0$ام $i$ام نوشته می\u200cشوند.', '$a_i$ را تعداد $1$هایی بگیرید که بلافاصله پیش از $i$امین $0$، یعنی پس از صفر قبلی، نوشته می\u200cشوند.', 'If $a_i$ counted *all* the 1s before the $i$th 0, the partial sums would not be $a_1+\\cdots+a_i$; it counts only those after the previous 0. («$0$ام $i$ام» is a slip of the pen too.)'),
 ('c4-05-069', 'more', 'چون سه جملهٔ آخر روی هم از $\\frac12$ کمترند', 'چون قدر مطلق مجموع سه جملهٔ آخر از $\\frac12$ کمتر است', 'The three terms can be negative together (down to $-\\frac13$); what matters is their absolute value.'),
 ('c4-05-018', 'body', '$\\{2^nn!\\}$', '$\\{\\frac{2^n}{n!}\\}$', 'approved by the author, 2026-12-16'),
 ('refs-002', 'text', '*Concrete Mathematics*, Addison-Wesley, 1992.', '*Concrete Mathematics*, 2nd ed., Addison-Wesley, 1994.', 'the author: the second edition'),
 ('c4-04-036', 'more', 'هستند.\n\nارتباط با مثال بالا', 'هستند.<br>\n\nارتباط با مثال بالا', 'a folding answer is printed as one paragraph'),
 ('c4-05-012', 'more', 'جواب\u200cهای این معادله در نزدیکی صفر رفتاری مانند $e^{-1/x}$ دارند.', 'تفاضل جواب\u200cهای این معادله در نزدیکی صفر رفتاری مانند $e^{-1/x}$ دارد و هیچ سری توانی آن را نشان نمی\u200cدهد.', 'errata-4b; approved by the coordinator'),
 ('c4-05-043', 'body', 'بنابراین با $a=m+n-r$، ضریب', '(اگر $m+n<r$، همهٔ جمله\u200cهای مجموعِ قضیه صفرند و چیزی برای اثبات نمی\u200cماند؛ پس فرض کنیم $m+n\\geqslant r$.) بنابراین با $a=m+n-r$، ضریب', 'errata-4b; approved by the coordinator'),
 ('c4-04-035', 'sol', 'ریشه\u200cهای این معادله $r-s$ و $s$ هستند. اکنون دو حالت به وجود می\u200cآید.', 'ریشه\u200cهای این معادله $r-s$ و $s$ هستند. (اگر $(r-s)s=0$، رابطه همان $a_n=ra_{n-1}$ است و لذا $a_n=r^n$، که با نتیجهٔ پایین سازگار است؛ پس فرض کنیم $(r-s)s\\neq0$.) اکنون دو حالت به وجود می\u200cآید.', 'errata-4b; approved by the coordinator'),
 ('c4-04-038', 'body', 'و اگر $\\mu$ ریشهٔ معادلهٔ مشخصه باشد، $\\gamma n\\mu^n$', 'و اگر $\\mu$ ریشهٔ سادهٔ معادلهٔ مشخصه باشد، $\\gamma n\\mu^n$', 'errata-4b; approved by the coordinator'),
 ('c4-05-066', 'more', 'دقیقاً بر $2^{k-1}$ بخش\u200cپذیرند و نه بر $2^k$', 'بر $2^{k-1}$ بخش\u200cپذیرند ولی بر $2^k$ بخش\u200cپذیر نیستند', 'errata-4b; approved by the coordinator'),
]
# for the author to decide (they change the meaning, add a case, or touch the style); same form, checked in the same way, NOT applied: written to errata-author.json
A = [
 ('refs-009', 'text', 'Count Countables!', 'Count the Countables!', 'The English title of the book.'),
 ('c4-03-007', 'body', 'و رأس\u200cها را به ترتیب $1$ تا $r$ شماره\u200cگذاری می\u200cکنیم. سه حالت زیر ممکن است اتفاق افتد:', 'و رأس\u200cها را به ترتیب $1$ تا $r$ شماره\u200cگذاری می\u200cکنیم. روشن است که $T_3=1$. فرض کنیم $r\\geqslant4$. سه حالت زیر ممکن است اتفاق افتد:', 'For $r=3$ the first and the third case are the same triangle, and the three-term formula would give $T_3=T_2+T_2=2$. The three cases need $r\\geqslant4$; the formula with one sum holds for $r=3$ too.'),
 ('c4-03-007', 'body', "اکنون با فرض $C'_k=T_{k+2}$ داریم", "این تساوی برای $r=3$ نیز درست است، چون $T_3=T_2T_2=1$. اکنون با فرض $C'_k=T_{k+2}$ داریم", 'For $r=3$ the first and the third case are the same triangle, and the three-term formula would give $T_3=T_2+T_2=2$. The three cases need $r\\geqslant4$; the formula with one sum holds for $r=3$ too.'),
 ('c4-00-010', 'text', 'و مقادیر $a_{1,n}$، $\\ldots$، $a_{r-1,n}$ در ارتباط است.', 'و مقادیر $a_{1,n}$، $\\ldots$، $a_{r-1,n}$ و حتی با مقادیری مانند $a_{r-1,n-1}$، که در آنها هر دو متغیر عوض شده\u200cاند، در ارتباط است.', 'The example that follows uses $a_{r-1,n-1}$, which is in neither of the two lists.'),
 ('c4-01-035', 'sol', 'همهٔ دنباله\u200cهای ستون سمت راست، مطلوب هستند.', 'همهٔ دنباله\u200cهای ستون سمت راست، به جز آن که تنها در بالای ستون ایستاده است، مطلوب هستند.', 'The sequence $111$ stands at the top of the right-hand column and is not a wanted one.'),
 ('c2-02-017', 'text', '(یعنی همان تعداد $k$تایی‌های مرتب)', '(یعنی همان تعداد $k$تایی‌های مرتب بدون تکرار)', 'the number of all ordered k-tuples is n^k'),
]
bad = 0; out = []
for i, f, a, b, w in A:
    n = B.get(i, {}).get(f, '').count(a); bad += n != 1
    if n != 1: print('WRONG (author)', i, f, 'occurs', n, 'times')
json.dump([dict(id=i, field=f, old=a, new=b, times=1, why=w) for i, f, a, b, w in A], open(D + '/errata-author.json', 'w'), ensure_ascii=False, indent=1)
for i, f, a, b, w in E:
    n = B.get(i, {}).get(f, '').count(a); bad += n != 1; out.append(dict(id=i, field=f, old=a, new=b, times=1, why=w))
    if n != 1: print('WRONG', i, f, 'occurs', n, 'times')
# The Eulerian numbers: MathJax does not take \langle in \atopwithdelims and prints an error in red in place of the whole formula.
M = re.compile(r'\{([^{}\\]+)\\atopwithdelims\\langle\\rangle ([^{}\\]+)\}'); left = 0
for i, fs in B.items():
    for f, v in fs.items():
        if not isinstance(v, str) or 'atopwithdelims\\langle' not in v: continue
        seen = {}
        for m in M.finditer(v): seen[m[0]] = (r'\genfrac\langle\rangle{0pt}{}{%s}{%s}' % (m[1], m[2]), seen.get(m[0], (0, 0))[1] + 1)
        for a, (b, n) in seen.items(): out.append(dict(id=i, field=f, old=a, new=b, times=n, why='the formula is an error message on the page'))
        left += 'atopwithdelims\\langle' in M.sub('', v)
bad += left
json.dump(out, open(D + '/errata.json', 'w'), ensure_ascii=False, indent=1); print(len(E), 'corrections and', sum(e['times'] for e in out[len(E):]), 'formulas,', bad, 'that do not fit;', len(A), 'for the author'); sys.exit(bad > 0)
