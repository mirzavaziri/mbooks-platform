#!/usr/bin/env python3
"""make_labs.py: labs/<id>.html from the Persian widgets in raw/ by exact replacements; stops if one is missing or a Persian letter is left."""
import re
from ccmd import *
FA = "var fa=function(x){return String(x).replace(/[0-9]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];});};"
COMMON = [('آزمایشگاه تعاملی', 'Interactive lab')]
R = {
'b0075': [('<h3>برج هانوی', '<h3>The Tower of Hanoi'), ('تعداد حلقه‌ها:', 'Number of discs:'), ('>۴<', '>4<'), ('خودم بازی می‌کنم', 'I will play'), ('نمایش حل', 'Show the solution'), ('قدم قبل', 'Previous step'), ('>پخش<', '>Play<'), ("'پخش'", "'Play'"), ('قدم بعد', 'Next step'), ('سرعت:', 'Speed:'), ('توقف', 'Pause'),
 ('سه میله و حلقه‌ها', 'Three pegs and the discs'), ('تعداد حرکت‌ها: ', 'Moves: '), ('کمترین تعداد: ', 'smallest number: '), ('حلقه‌ی بزرگ روی کوچک نمی‌رود.', 'A larger disc does not go on a smaller one.'),
 ("'با '+fa(moves)+' حرکت حل کردی؛ کمترین تعداد '+fa(Math.pow(2,n)-1)+' است.'", "'You did it in '+moves+(moves===1?' move':' moves')+'; the smallest number is '+(Math.pow(2,n)-1)+'.'"),
 ("'حل شد: '+fa(plan.length)+' حرکت. ساختار بازگشتی: '+fa(n-1)+' حلقه کنار، بزرگ‌ترین حلقه جابه‌جا، '+fa(n-1)+' حلقه رویش.'", "'Solved in '+plan.length+(plan.length===1?' move.':' moves. The recursive structure: '+(n-1)+(n===2?' disc':' discs')+' aside, the largest disc across, '+(n-1)+(n===2?' disc':' discs')+' on top of it.')")],
'b0261': [('بازی نیم با رایانه', 'Nim against the computer'), ('تعداد کپه‌ها:', 'Number of heaps:'), ('شروع‌کننده:', 'Who begins:'), ('>من<', '>I do<'), ('>رایانه<', '>The computer<'), ('شروع بازی', 'Start the game'), ('نشان دادن مبنای ۲', 'Show base 2'),
 ("<label>کپه‌ی '", "<label>Heap '"), ('aria-label="کپه‌ی ', 'aria-label="heap '), ('، مهره‌ی ', ', counter '), ('برنده شدی!', 'You won!'), ('رایانه برد؛ دوباره امتحان کن.', 'The computer won; try again.'), ('نوبت رایانه…', "The computer\\'s turn…"),
 ('نوبت شماست: روی یک مهره کلیک کنید.', 'Your turn: click a counter.'), ('نوبت شماست: روی یک مهره کلیک کنید؛ آن مهره و همه‌ی مهره‌های بالای آن برداشته می‌شوند.', 'Your turn: click a counter; that counter and all the counters above it are taken.')],
'b0220': [('<h3>درخت تصادفی', '<h3>A random tree'), ('aria-label="درخت تصادفی"', 'aria-label="A random tree"'), ('تعداد رأس‌ها ', 'Number of vertices '), ('درخت تازه', 'New tree'), ('تعداد یال‌ها:', 'Number of edges:'), ('تعداد برگ‌ها:', 'Number of leaves:'), ('دنباله‌ی پروفر:', 'Prüfer sequence:'),
 ('تعداد کل درخت‌های برچسب‌دار با <i>n</i> رأس:', 'Number of all labelled trees with <i>n</i> vertices:'), ('(تهی)', '(empty)'), ("'رأس '", "'vertex '"), (' · درجه ', ' · degree ')],
}
_, by = raw(); B = {b['id']: b for v in by.values() for b in v}
assert {i for i in B if B[i]['type'] == 'lab'} == set(R)
for i, rr in R.items():
    h = B[i]['fields']['html']; assert FA in h, i; h = h.replace(FA, 'var fa=function(x){return String(x);};')
    for a, b in rr + COMMON: assert a in h, (i, a); h = h.replace(a, b)
    lid = re.search('id="(lab-[a-z-]+)"', h)[1]; h = h.replace('</style>', f'#{lid} th{{font-variant:normal;text-transform:none;letter-spacing:0}}\n</style>', 1)
    left = re.findall('.{0,40}[؀-ۿ۰-۹].{0,40}', h); assert not left, (i, left)
    open(f'{SRC}/labs/{i}.html', 'w').write(h)
print(len(R), 'labs')
