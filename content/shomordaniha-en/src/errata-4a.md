# Errata of the Persian edition found while translating Sections 4.0 to 4.3
The English has the corrected form. The Persian edition was not changed. Old and new are exact pieces of the field.

## Mistakes
1. **c4-03-019**, field `sol`. In $101100$ the numbers of 1s and 0s become equal at the second digit ($10$), not at the last one.
   - old: برای $111000$، $110100$ و $101100$ این اتفاق در آخرین رقم می‌افتد، یعنی وقتی که تعداد $1$ها و $0$ها برابر $3$ است. برای $110010$ در چهارمین رقم (تعداد $2$) و برای $101010$ در دومین رقم (تعداد $1$) رخ می‌دهد.
   - new: برای $111000$ و $110100$ این اتفاق در آخرین رقم می‌افتد، یعنی وقتی که تعداد $1$ها و $0$ها برابر $3$ است. برای $110010$ در چهارمین رقم (تعداد $2$) و برای $101100$ و $101010$ در دومین رقم (تعداد $1$) رخ می‌دهد.
2. **c4-01-009**, field `body`. Neither program of the section tests this relation (they are about the Bell numbers and the sequences), and no program of chapter 3 does. The relation is true; check_4a.py has counted it for $r\leqslant30$.
   - old: (برنامهٔ پایین بخش، رابطه را برای همهٔ $r\leqslant30$ با شمارش مستقیم تحقیق می‌کند.)
   - new: (شمارش مستقیم، رابطه را برای همهٔ $r\leqslant30$ تأیید می‌کند.)

## Cases left out of account
3. **c4-03-007**, field `body`. For $r=3$ the first and the third case are the same triangle, and the three-term formula would give $T_3=T_2+T_2=2$. The three cases need $r\geqslant4$; the formula with one sum holds for $r=3$ too.
   - old: و رأس‌ها را به ترتیب $1$ تا $r$ شماره‌گذاری می‌کنیم. سه حالت زیر ممکن است اتفاق افتد:
   - new: و رأس‌ها را به ترتیب $1$ تا $r$ شماره‌گذاری می‌کنیم. روشن است که $T_3=1$. فرض کنیم $r\geqslant4$. سه حالت زیر ممکن است اتفاق افتد:
   - old: اکنون با فرض $C'_k=T_{k+2}$ داریم
   - new: این تساوی برای $r=3$ نیز درست است، چون $T_3=T_2T_2=1$. اکنون با فرض $C'_k=T_{k+2}$ داریم
4. **c4-00-010**, field `text`. The example that follows uses $a_{r-1,n-1}$, which is in neither of the two lists.
   - old: و مقادیر $a_{1,n}$، $\ldots$، $a_{r-1,n}$ در ارتباط است.
   - new: و مقادیر $a_{1,n}$، $\ldots$، $a_{r-1,n}$ و حتی با مقادیری مانند $a_{r-1,n-1}$، که در آنها هر دو متغیر عوض شده‌اند، در ارتباط است.

## Small inaccuracies of wording
5. **c4-01-035**, field `sol`. The sequence $111$ stands at the top of the right-hand column and is not a wanted one.
   - old: همهٔ دنباله‌های ستون سمت راست، مطلوب هستند.
   - new: همهٔ دنباله‌های ستون سمت راست، به جز آن که تنها در بالای ستون ایستاده است، مطلوب هستند.
6. **c4-02-000**, field `text`. @thm-pascal-p is written with $n$ and $k$; $r$ and $n$ have not changed places.
   - old: (@thm-pascal-p، با جای $r$ و $n$ که عوض شده است)
   - new: (@thm-pascal-p، با حروف $r$ و $n$ به جای حروف آنجا)

## A formula that the page cannot print
7. **c4-02-012, -013, -014, -016, -017, -021, -023, -025, -060, -063, -065, -066** (and **c4-06-028, -029**), every field. MathJax shows "Missing or unrecognized delimiter" in place of each Eulerian number. Replace everywhere, for every X and Y:
   - was: `{X\atopwithdelims\langle\rangle Y}`
   - now: `\genfrac\langle\rangle{0pt}{}{X}{Y}`
   - as a regular expression: `\{([^{}]*)\\atopwithdelims\\langle\\rangle ([^{}]*)\}` → `\\genfrac\\langle\\rangle{0pt}{}{\1}{\2}`

## Changes that the English page needs (no mistake in the Persian)
| Place | Change |
|---|---|
| c4-00-002, c4-01-004, c4-01-012, c4-02-012, c4-02-018, c4-02-029, c4-02-039, c4-02-060, c4-03-013 | the English glosses in brackets (recurrence relation, subfactorial, Bell numbers, ...) are dropped; they would only repeat the English |
| c4-02-039 | the Persian gives two names (مجموعهٔ چندگانه، چندمجموعه); English has only "multiset" |
| c4-02-001 | the symbol is read "r queue n", after "r subset n" and "r cycle n" of chapter 3 |
| c4-01-009, c4-02-001, c4-02-006, c4-02-050 | the emphasis is interrupted at the formulas (it would print raw); the Persian page has the fault in these four places |
| c4-01-016 | «هم‌والد بودن» is "being siblings" |
| c4-03-012 | «واگن‌ها از راست به ترتیب ۴، ۳، ۲، ۱» means "counted from the right": the train goes from left to right and wagon 4 is in front (NOTES 6 said "wagons coming from the right") |

## The original Persian widgets (labs_fa) and figures
| Item | Remark |
|---|---|
| catalan4 (c4-03-027) | the text speaks of the path below the diagonal, the widget draws a mountain path; the English one draws the path below the diagonal, as in Figure dyck. The sides are named but the vertices are not; the English one numbers the vertices as the proof does |
| euler (c4-02-024) | right; nine rows of the second order become illegible on a phone (the English triangle scrolls there). The list of the second order stops at r = 4; the English one goes to 5 |
| bell4.svg | Persian words and digits: «۱ بخش» ... «۴ بخش», accessible name |
| triang.svg | Persian digits ۱ to ۶ at the vertices, accessible name |
| train-tunnel.svg | the words «تونل»، «در انتظار»، «خروجی», Persian digits on the wagons, accessible name |
