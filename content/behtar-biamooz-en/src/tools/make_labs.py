#!/usr/bin/env python3
"""make_labs.py: labs/<id>.html from the Persian widgets in raw/ by exact replacements; stops if one is missing or a Persian letter is left."""
import re
from ccmd import *
FA = "var fa=function(x){return String(x).replace(/[0-9]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];});};"
COMMON = [('آزمایشگاه تعاملی', 'Interactive lab')]
PEB = [('<h3>بازی سنگریزه‌ها در برابر رایانه', '<h3>The game of pebbles against the computer'), ('تعداد سنگریزه‌ها: ', 'Number of pebbles: '), ('بیشترین برداشت در هر نوبت: ', 'Most pebbles in one turn: '), ('<label>من نفر <select', '<label>I am the <select'), ('>اول<', '>first<'), ('>دوم<', '>second<'), ('</select> هستم</label>', '</select> player</label>'), ('>شروع بازی<', '>Start the game<'),
 ('باقی‌مانده: ', 'Left: '), ('موقعیت‌های باخت را نشانم بده', 'Show me the losing positions'), ("'>برداشتن '+fa(t)+'</button>'", "'>Take '+t+'</button>'"), ('آخرین سنگریزه را شما برداشتید؛ برنده شدید!', 'You took the last pebble; you win!'), ('آخرین سنگریزه را رایانه برداشت؛ رایانه برد.', 'The computer took the last pebble; the computer wins.'),
 ("'نوبت رایانه'", "'The computer\\'s turn'"), ("'نوبت شما'", "'Your turn'"), ("'رایانه '+fa(t)+' سنگریزه برداشت.'", "'The computer took '+t+(t===1?' pebble.':' pebbles.')"),
 ("'با برداشتن ۱ تا '+fa(K)+' سنگریزه در هر نوبت، موقعیت‌های باخت (برای کسی که نوبت اوست) مضرب‌های '+fa(K+1)+' هستند: '+a.join('، ')", "'When 1 to '+K+' pebbles are taken in each turn, the losing positions (for the player whose turn it is) are the multiples of '+(K+1)+': '+a.join(', ')"), ('برای شروع، «شروع بازی» را بزنید.', 'To begin, press "Start the game".')]
R = {
'b0040': PEB,
'b0406': [('<h3>حدس عدد', '<h3>Guess the number'), ('بازه: ۱ تا ', 'Range: 1 to '), ('>من حدس می‌زنم<', '>I guess<'), ('>رایانه حدس می‌زند<', '>The computer guesses<'), ('>شروع<', '>Start<'), ('حدس شما: ', 'Your guess: '), ('>بررسی<', '>Check<'), ('>بله<', '>Yes<'), ('>خیر<', '>No<'),
 ('«شروع» را بزنید.', 'Press "Start".'), ("'سؤال '+fa(count+1)+': آیا عدد شما از '+fa(mid)+' بزرگ‌تر است؟'", "'Question '+(count+1)+': is your number greater than '+mid+'?'"),
 ("'عددی از ۱ تا '+fa(N)+' انتخاب کرده‌ام. حدس بزنید.'", "'I have chosen a number from 1 to '+N+'. Guess it.'"),
 ("'عددی از ۱ تا '+fa(N)+' در ذهن بگیرید و به سؤال‌ها جواب دهید. حداکثر '+fa(best(N))+' سؤال لازم است.'", "'Think of a number from 1 to '+N+' and answer the questions. At most '+best(N)+' questions are needed.'"),
 ("'عددی از ۱ تا '+fa(N)+' وارد کنید.'", "'Enter a number from 1 to '+N+'.'"), ("fa(g)+' ← درست است'", "g+' → correct'"),
 ("'درست است! با '+fa(count)+' حدس پیدا کردید. کمترین تعدادی که همیشه کافی است '+fa(best(N))+' است (کوچک‌ترین k با 2^k ≥ '+fa(N)+').'", "'Correct! You found it with '+count+(count===1?' guess':' guesses')+'. The smallest number that is always enough is '+best(N)+' (the smallest k with 2^k ≥ '+N+').'"),
 ("fa(g)+' ← بزرگ‌تر است'", "g+' → my number is greater'"), ("'بزرگ‌تر است.'", "'My number is greater.'"), ("fa(g)+' ← کوچک‌تر است'", "g+' → my number is smaller'"), ("'کوچک‌تر است.'", "'My number is smaller.'"),
 ("'بزرگ‌تر از '+fa(mid)+'؟ '+(yes?'بله':'خیر')", "'Greater than '+mid+'? '+(yes?'Yes':'No')"), ("'عدد شما '+fa(lo)+' است! با '+fa(count)+' سؤال.'", "'Your number is '+lo+'! It took '+count+' questions.'"),
 ("'بازه‌ی باقی‌مانده: '+fa(lo)+' تا '+fa(hi)+' ('+fa(hi-lo+1)+' عدد).'", "'Remaining range: '+lo+' to '+hi+' ('+(hi-lo+1)+' numbers).'")],
'b0495': [('<h3>پرتاب دو تاس', '<h3>Throwing two dice'), ('تعداد پرتاب‌ها: ', 'Number of throws: '), ('تعداد تاس‌ها: ', 'Number of dice: '), ('>بینداز<', '>Throw<'), ('نمودار ستونی فراوانی مجموع تاس‌ها', 'Bar chart of how often each sum of the dice came up'),
 ('ستون‌ها: تعداد دفعاتی که هر مجموع آمده است. خط‌چین: تعداد مورد انتظار از روی جدول حالت‌ها.', 'Bars: the number of times each sum came up. Dashed lines: the number expected from the table of cases.'), ('>مجموع<', '>sum<'), ('>تعداد دفعات<', '>number of times<')],
}
_, by = raw(); B = {b['id']: b for v in by.values() for b in v}
assert {i for i in B if B[i]['type'] == 'lab'} == set(R)
for i, rr in R.items():
    h = B[i]['fields']['html']; h = h.replace(FA, 'var fa=function(x){return String(x);};')
    for a, b in rr + COMMON: assert a in h, (i, a); h = h.replace(a, b)
    lid = re.search('id="(lab-[a-z-]+)"', h)[1]; h = h.replace('</style>', f'#{lid} th{{font-variant:normal;text-transform:none;letter-spacing:0}}\n</style>', 1)
    left = re.findall('.{0,40}[؀-ۿ۰-۹].{0,40}', h); assert not left, (i, left)
    open(f'{SRC}/labs/{i}.html', 'w').write(h)
print(len(R), 'labs')
