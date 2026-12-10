# Notes, chunk 3 (chapter 4, Finding the Wanted Answer)

General: the Persian source (fa-3.md, also logic.author.md, export/blocks and the bazaar seeder logicbook_puzzles.json) has lost every inline formula (blank gaps where an equation object stood). I restored them in English from the surrounding text and the solutions. Each one is listed below and checked by script. The Persian edition has the same gaps and should get the same formulas back.

Checks were run with a Python script in the scratch dir (not in en/).

- 4.0 Epigraph: Aristotle on Thales, given in its usual English form ("For Thales the primary question was not what do we know, but how do we know it."). It is a common attribution; I could not confirm an exact passage in Aristotle.
- 4.1 OK (checked by script: epistemic elimination over all 3-white/2-black placements; C's hat is white in every remaining world).
- 4.2 OK (checked by script: parity method on all hat patterns for 8 pupils, and the triple method on all patterns for two groups; the 15/15/20/29 counts and the impossibility argument checked by hand). Small source typo «متوجه می‌شود» (for می‌شوید) needs no change in English. **Persian: «متوجه می‌شود» → «متوجه می‌شوید» applied (2026-12-10).**
- 4.3 OK (checked by script: both possible draws from the "Apples and Oranges" box fix a unique labelling).
- 4.4 OK (checked by script: in 12 hours the only time with hands on 12 and 16 is 3:12).
- 4.5 RESTORED: missing "$\overline{abcd}$" in the statement. OK (checked by script: exactly 1210 and 2020). **Persian: also repaired (fix_logic, 2026-12-09).**
- 4.6 RESTORED: missing "$\overline{abcdefghij}$" in the statement. OK (checked by script: only 6210001000). **Persian: also repaired (fix_logic, 2026-12-09).**
- 4.7 OK (checked by script).
- 4.8 OK (checked by script: the pouring sequence leaves 6 litres in the 9-litre measure).
- 4.9 RESTORED + FIXED: missing "$\overline{abcd}$" twice. The source puts the sentence "and tells him that in each of these codes at least one of the digits a, b, c, d appears in its correct place. Can his friend find the code?" AFTER `--- پاسخ`, so the statement had no question and no rule; I moved this sentence up into the statement (structural lines unchanged) and dropped the leftover «حل.» label. The Persian should be fixed the same way. The code list (garbled RTL order with commas) is given in ascending order. OK (checked by script: 8326 is the only code that meets all 9 codes). **Persian: also repaired (fix_logic, 2026-12-09).**
- 4.10 OK (checked by script: 571 is the only three-digit number, repeated digits allowed).
- 4.11 RESTORED: the two fractions were missing; restored as 12/17 and 5/7 (the solution's 84/119 and 85/119, also missing, reduced). OK (checked by script: the only class is 120 students, 85 women; first speaker a woman, second a man). Persian «دختر/پسر» for university students given as "women/men". **Persian: also repaired (fix_logic, 2026-12-09).**
- 4.12 OK (checked by script: point sets are {0,2,7,15,19} and its mirror image, k = 12 either way).
- 4.13 RESTORED + ADAPTED + FIXED: restored (a+b)/a, 8/3, (a+b)/b, b/a+1, 1+a/b, 15/10; «n۲» (garbled "2n") written as $2n$ in both cases. FIXED: the example in case two says B's number is 15; it must be 5 (C announces the product 15 = 3×5, and B's candidates are 3 and 15−5 = 10), so changed to 5. ADAPTED: in case two the source asks "Why is A in doubt and cannot determine B's number? Because ab−b divides ab", which mixes up who is reasoning; rendered as "Why would A, if his number were ab−b, still be in doubt ...? Only because ab−b is a divisor of ab." Same meaning, clearer. OK (checked by script: full simulation of both announcements for a, b < 60; the only cases where both say "I don't know" are a = b = n with the sum, and a = 2, b = n with the product, n ≥ 3, as in the book). **Persian: applied too (owner-approved 2026-12-10, fix_logic R3).**
- 4.14 RESTORED: missing "$\overline{abcd}$" and "$\overline{dcba}$" (statement and solution). OK (checked by script: 2178 only). **Persian: also repaired (fix_logic, 2026-12-09).**
- 4.15 ADAPTED: the source table had collapsed into 16 separate one-number lines (in RTL order 4 3 2 1 / 8 7 6 5 / ...); written as four "Row k: ..." lines with rows 1 2 3 4 / 5 6 7 8 / 9 10 11 12 / 13 14 15 16 (mirroring does not change any sum, and the swap of 1 and 2 then affects columns 1, 2 and the main diagonal, as the text says). OK (checked by script: diagonals both 34 before; after the swap all 10 sums differ).

Unresolved doubts:
- The exact Aristotle wording/source of the epigraph (it is a widely quoted attribution).
- The restored formulas are reconstructions; they fit the solutions exactly, but they are not copied from an original file (no source with the formulas was found on the server).
