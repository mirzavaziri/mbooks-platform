#!/usr/bin/env python3
"""make_labs.py: labs/<id>.html from the Persian widgets in raw/ by exact replacements; stops if one is missing or a Persian letter is left."""
import re, sys
from ccmd import *
FA = "var fa=function(x){return String(x).replace(/[0-9]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];});};"
COMMON = [('آزمایشگاه تعاملی', 'Interactive lab')]
R = {
'b0072': [('مسیر کولاتز', 'The Collatz path'), ('عدد شروع:', 'Starting number:'), ('رسم مسیر', 'Draw the path'), ('امتحان کنید:', 'Try:'),
 ('>۶<', '>6<'), ('>۷<', '>7<'), ('>۲۷<', '>27<'), ('>۹۷<', '>97<'), ('>۸۷۱<', '>871<'),
 ('نمودار مقدار عدد بر حسب شماره‌ی گام، با محور عمودی لگاریتمی', 'Graph of the value against the step number, with a logarithmic vertical axis'),
 ('عددی طبیعی بین ۱ و ۱٬۰۰۰٬۰۰۰ وارد کنید.', 'Enter a natural number between 1 and 1,000,000.'),
 ('تعداد گام‌ها تا ۱: ', 'Steps to reach 1: '), ('بزرگ‌ترین عدد مسیر: ', 'largest number on the path: '), (' (در گام ', ' (at step '),
 ("'مسیر '+steps+' گام دارد؛ فقط نمودار نشان داده می‌شود.'", "'The path has '+steps+' steps; only the graph is shown.'"), ('شماره‌ی گام (۰ تا ', 'Step number (0 to ')],
'b0114': [('الگوریتم اقلیدس با مربع‌ها', 'The Euclidean algorithm with squares'), ('>اجرا<', '>Run<'), ('بدترین حالت: دو فیبوناچی متوالی', 'Worst case: two consecutive Fibonacci numbers'),
 ('مستطیل a در b که با مربع‌های هر گام الگوریتم پر شده است', 'An a by b rectangle filled with the squares of each step of the algorithm'), ('دو عدد طبیعی (تا یک میلیارد) وارد کنید.', 'Enter two natural numbers (up to a billion).'),
 ('ب.م.م = ', 'gcd = '), (' ، تعداد گام‌های تقسیم = ', ', division steps = '), (' ، و بزو: ', ', and Bézout: ')],
'b0141': [('مسئله‌ی سکه', 'The coin problem'), ('ارزش سکه‌ها (با ویرگول جدا کنید):', 'Coin values (separated by commas):'), ('>نمایش<', '>Show<'), ('>۳ و ۵<', '>3 and 5<'), ('>۷ و ۱۱<', '>7 and 11<'), ('>۶، ۹، ۲۰<', '>6, 9, 20<'), ('>۶، ۱۰، ۱۵<', '>6, 10, 15<'),
 ('خانه‌های تیره مبلغ‌هایی‌اند که <b>نمی‌توان</b> پرداخت. هر سطر به اندازه‌ی کوچک‌ترین سکه است؛ به ستون‌ها نگاه کنید: در هر ستون، از جایی به بعد همه چیز قابل‌پرداخت است.', 'The dark cells are the amounts that <b>cannot</b> be paid. Each row is as long as the smallest coin; look at the columns: in every column, from some point on, everything can be paid.'),
 (".replace(/[۰-۹]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d);})", ''), ('یک تا چند سکه با ارزش حداکثر ۶۰ وارد کنید.', 'Enter one or more coins, each worth at most 60.'),
 ("'ب.م.م سکه‌ها '+fa(g)+' است؛ پس هر مبلغی که مضرب '+fa(g)+' نباشد ناممکن است و بزرگ‌ترین مبلغ ناممکن وجود ندارد.'", "'The gcd of the coins is '+g+'; so every amount that is not a multiple of '+g+' is impossible, and there is no largest impossible amount.'"),
 ('بزرگ‌ترین مبلغ ناممکن: ', 'Largest impossible amount: '), (' ، تعداد مبلغ‌های ناممکن: ', ', number of impossible amounts: '), (' (فرمول سیلوستر: ', " (Sylvester\\'s formula: "), ("' و '", "' and '")],
'b0190': [('غربال اراتستن', 'The sieve of Eratosthenes'), ('>تا: ', '>Up to: '), ('گام بعد<', 'Next step<'), ('همه‌ی گام‌ها', 'All steps'), ('از نو', 'Start again'),
 ('روی «گام بعد» بزنید: کوچک‌ترین عدد خط‌نخورده اول است و مضرب‌هایش خط می‌خورند.', 'Press "Next step": the smallest number not yet crossed out is prime, and its multiples are crossed out.'),
 ("fa(q)+' اول است؛ '+fa(c)+' مضرب تازه‌اش (از '+fa(q*q)+' به بعد) خط خوردند.'", "q+' is prime; '+c+' new multiples of it (from '+(q*q)+' on) were crossed out.'"),
 ("'چون '+fa(q)+'² از '+fa(N)+' بزرگ‌تر است، همه‌ی عددهای باقی‌مانده اول‌اند. '", "'Since '+q+'² is greater than '+N+', all the remaining numbers are prime. '"), ('تعداد اعداد اول تا ', 'Number of primes up to '), (' ؛ مقایسه با N/ln N ≈ ', '; compare N/ln N ≈ ')],
'b0268': [('قضیه‌ی باقی‌مانده‌ی چینی روی جدول', 'The Chinese remainder theorem on a table'), ('>نمایش<', '>Show<'), ('قدم‌زدن ۰، ۱، ۲، …', 'Walk through 0, 1, 2, …'),
 ('خانه‌ی سطر r و ستون s عددی بین ۰ و mn−1 است که باقی‌مانده‌اش بر m برابر r و بر n برابر s است. وقتی m و n نسبت به هم اول باشند، هر خانه دقیقاً یک بار پر می‌شود؛ پیمانه‌ها را مثلاً ۴ و ۶ بگیرید و ببینید چه می‌شود.', 'The cell in row r and column s holds the number between 0 and mn−1 that leaves the remainder r on division by m and s on division by n. When m and n are coprime, every cell is filled exactly once; take the moduli 4 and 6, for example, and see what happens.'),
 ("'جواب ندارد: (m,n) = '+fa(g)+' و این عدد a−b را عاد نمی‌کند.'", "'No solution: (m,n) = '+g+', which does not divide a−b.'"), ("'جواب: x ≡ '", "'Solution: x ≡ '"), (' (به پیمانه‌ی ', ' (mod '),
 ("' — چون پیمانه‌ها نسبت به هم اول نیستند، فقط '+fa(m*n/g)+' خانه از '+fa(m*n)+' خانه پر می‌شود.'", "'. Since the moduli are not coprime, only '+(m*n/g)+' of the '+(m*n)+' cells are filled.'")],
'b0321': [('آزمایشگاه RSA', 'The RSA lab'), ('انتخاب تصادفی p و q', 'Random choice of p and q'), ('>پیام: ', '>Message: '), ('Hello 1404', 'Hello 2026'), ('رمز کن و بفرست', 'Encrypt and send'), ('>فرستنده<', '>Sender<'), ('>گیرنده<', '>Receiver<'), ('>مهاجم<', '>Attacker<'),
 ('کلید عمومی که همه می‌بینند:', 'The public key, which everyone sees:'), ('کلید خصوصی که فقط گیرنده دارد:', 'The private key, which only the receiver has:'),
 ('فقط کلید عمومی و رمزها را می‌بیند. برای یافتن d باید n را تجزیه کند.', 'Sees only the public key and the ciphers. To find d, the attacker must factorise n.'), ('تجزیه کن (تقسیم‌های پیاپی)', 'Factorise (repeated division)'),
 ('p و q باید عدد اول باشند.', 'p and q must be prime.'), ('p و q باید متفاوت باشند.', 'p and q must be different.'),
 ("'e باید بین ۱ و φ(n)='+fa(phi)+' و نسبت به آن اول باشد؛ وگرنه d وجود ندارد.'", "'e must lie between 1 and φ(n) = '+phi+' and be coprime to it; otherwise d does not exist.'"),
 ("'کد حرف «'+String.fromCodePoint(big[0])+'» برابر '+fa(big[0])+' است و باید از n کمتر باشد؛ p و q بزرگ‌تری انتخاب کنید.'", "'The code of the character \"'+String.fromCodePoint(big[0])+'\" is '+big[0]+', and it must be less than n; choose larger p and q.'"),
 ('<th>حرف</th>', '<th>Letter</th>'), ('رمزگشایی با ', 'Decryption by '), ('پیام بازیافته: ', 'Recovered message: '),
 ("' با '+fa(tries+1)+' تقسیم، در '", "X"), ],
'b0417': [('جدول توان‌ها و ریشه‌های اولیه', 'The table of powers and the primitive roots'), ('پیمانه n:', 'Modulus n:'), ('>نمایش<', '>Show<'), ('>۱۳<', '>13<'), ('>۱۸<', '>18<'), ('>۱۵<', '>15<'), ('>۱۶<', '>16<'), ('>۲۳<', '>23<'),
 ('سطر a و ستون k مقدار a^k به پیمانه‌ی n را نشان می‌دهد (فقط برای a نسبت به n اول). خانه‌های تیره ۱ هستند؛ اولین خانه‌ی تیره‌ی هر سطر، مرتبه‌ی a است. سطرهای رنگی ریشه‌های اولیه‌اند.', 'Row a and column k show a^k modulo n (only for a coprime to n). The dark cells are 1; the column of the first dark cell in a row is the order of a. The coloured rows are the primitive roots.'),
 ('n را بین ۲ و ۴۰ بگیرید.', 'Take n between 2 and 40.'), ("' ؛ '", "'; '"), ('ریشه‌های اولیه: ', 'primitive roots: '), ("'، '", "', '"), ("' (تعداد '", "' (number: '"), ('ریشه‌ی اولیه وجود ندارد: هیچ سطری تا انتها بدون ۱ نمی‌رود.', 'there is no primitive root: every row reaches 1 before its last column.')],
'b0483': [('مانده‌های درجه‌ی دوم روی دایره', 'Quadratic residues on a circle'), ('عدد اول p:', 'Prime p:'), ('پاره‌خط از هر x به x²', 'Segment from every x to x²'), ('عددهای ۰ تا p−1 روی دایره، مانده‌ها پررنگ', 'The numbers 0 to p−1 on a circle, with the residues in bold'),
 ('مانده‌ها (پررنگ): ', 'Residues (bold): '), ("' از '", "' of '"), ("' ؛ '+(e?", "'; '+(e?"), ('−۱ مانده است (p ≡ ۱ به پیمانه‌ی ۴)', '−1 is a residue (p ≡ 1 mod 4)'), ('−۱ نامانده است (p ≡ ۳ به پیمانه‌ی ۴)', '−1 is a non-residue (p ≡ 3 mod 4)'),
 ("' ؛ ۲ '+(two?'مانده':'نامانده')+' است (p ≡ '+fa(p%8)+' به پیمانه‌ی ۸).'", "'; 2 is a '+(two?'residue':'non-residue')+' (p ≡ '+(p%8)+' mod 8).'")],
'b0584': [('مثلث پاسکال به پیمانه‌ی p', "Pascal's triangle modulo p"), ('پیمانه:', 'Modulus:'), ('تعداد سطرها:', 'Number of rows:'), ('رنگ بر حسب باقی‌مانده', 'Colour by remainder'), ('مثلث پاسکال که خانه‌های بخش‌پذیر بر p سفیدند', "Pascal's triangle with the cells divisible by p in white"),
 ('نشانگر را روی یک سطر ببرید.', 'Move the pointer over a row.'), ("'سطر '", "'Row '"), (' — در مبنای ', ' in base '), (' — ضرایبِ بخش‌ناپذیر بر ', '. Coefficients not divisible by '), (" ، و طبق قضیه‌ی لوکا ∏(رقم+۱) = ", ", and by Lucas\\'s theorem ∏(digit+1) = ")],
}
R['b0321'][-1:] = [("' با '+fa(tries+1)+' تقسیم، در '+(ms<1?'کمتر از یک':fa(ms.toFixed(1)))+' میلی‌ثانیه؛ پس ", "' after '+(tries+1)+' divisions, in '+(ms<1?'less than 1':ms.toFixed(1))+' ms; so "),
 ('. برای n ششصدرقمی همین روش بیش از عمر جهان طول می‌کشد.', '. For an n of six hundred digits the same method would take longer than the age of the universe.')]
_, by = raw(); B = {b['id']: b for v in by.values() for b in v}
for i, rr in R.items():
    h = B[i]['fields']['html']
    if i == 'b0321': h = h.replace("</bdi> با '+fa", "</bdi>' + ' با '+fa")
    assert FA in h, i; h = h.replace(FA, 'var fa=function(x){return String(x);};')
    for a, b in rr + COMMON: assert a in h, (i, a); h = h.replace(a, b)
    h = h.replace('text-align:right;direction:ltr;unicode-bidi:isolate', 'text-align:right')
    lid = re.search('id="(lab-[a-z]+)"', h)[1]; h = h.replace('</style>', f'#{lid} th{{font-variant:normal;text-transform:none;letter-spacing:0}}\n</style>', 1)   # m and M are different letters
    left = re.findall('.{0,40}[؀-ۿ].{0,40}', h); assert not left, (i, left)
    open(f'{SRC}/labs/{i}.html', 'w').write(h)
print(len(R), 'labs')
