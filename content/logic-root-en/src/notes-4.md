# Notes, chunk 4 (puzzles 4.16–4.30)

4.16 FIXED: Persian «تعداد مستطیل‌های سیاه و سفید» (number of black and white *rectangles*) is a slip for squares; English says "black and white squares". Parity checked by script (corners same colour).
4.17 OK (checked by script: exhaustive search over 5-element integer sets in [-20,20], unique answer {-3,3,4,5,7}). FIXED display: Persian shows the answer as «{3,3,4,5,7-}» (bidi garbling); English gives {-3,3,4,5,7}. Sums list written in increasing order 0, 1, 2, 4, 7, 8, 9, 10, 11, 12.
4.18 OK (checked by script: unique a=3, b=2; 36792 = 72 × 511). Overline notation $\overline{a679b}$ added to mark the digit string.
4.19 FIXED (structure): the operation rule and the question («در هر مرحله … آیا می‌توانید همهٔ عددها را به ۰ تبدیل کنید؟») sat after `--- پاسخ`; moved up into the statement; the answer starts at «حل.» (the word "Solution." dropped). The table had been flattened into 16 one-per-line numbers (RTL row order); rebuilt as a 4×4 LaTeX array, reading rows right-to-left so the Persian "first column" (rightmost) is the English first (leftmost) column: rows 1 4 6 8 / 3 1 2 5 / 4 2 7 1 / 1 2 3 4. Orientation confirmed by script: running the author's procedure on column 1 = (1,3,4,1) reproduces exactly his worked example (double rows 1,4; subtract; double 1,4; subtract; double 1,2,4). Full-table simulation is infeasible (numbers grow exponentially under repeated doubling) so the general claim was checked by hand (standard argument, correct). Same defect exists in the Persian source data (blocks/b0063.json).
4.20 OK (checked by script: unattainable scores 1, 3, 5).
4.21 FIXED (structure): the list of sums and the question sat after `--- پاسخ`; moved up into the statement. Answer checked by script: ages 23, 29, 35, 37, 41; youngest 23. Persian has the same defect.
4.22 OK (checked by script: smallest n with no repeat within 3 steps is 199; n=198 repeats at step 3). Statement wording made slightly clearer ("smallest n for which no repeated list is produced within the first 3 steps"), meaning unchanged.
4.23 OK (by hand).
4.24 OK (by hand). Lost exponent restored: «x2» -> $x^2$.
4.25 OK (by hand; script confirms every 3 vertices of a regular pentagon form an isosceles triangle). FIXED minor slip: Persian says "the arc opposite one of the angles will be less than 60 degrees", which is not right as stated (an arc opposite a 60° inscribed angle is 120°); English says "one of its angles would be less than 60 degrees", which is correct and keeps the argument.
4.26 FIXED (structure): the sequence and the question sat after `--- پاسخ`; moved up into the statement. Sequence reconstructed as 13925951051… (checked by script; 1434 never appears in 2000 digits; parity period E,O,O,O,O from the 4th digit confirmed). "Does the number 1434 appear" rendered as "Does the block 1434 ever appear" (consecutive digits). Persian has the same defect.
4.27 OK (checked by script: exactly 2 ways, 9+8+7+65+4+3+2+1 and 9+8+7+6+5+43+21). Expressions written left to right (Persian displayed them reversed).
4.28 OK (by hand). 6-minute method made explicit: "when it runs out again" (1 + 5 = 6).
4.29 OK (checked by script: 18^6 = 34012224 is the only one; 14^6 = 7529536, 22^6 = 113379904). Lost exponents restored: «146», «226», «186» -> $14^6$, $22^6$, $18^6$.
4.30 OK (by hand). Lost subscripts restored: p1, pn, pi, pj -> $p_1, \ldots, p_n$, $p_i$, $p_j$; product written $p_1\cdots p_n+1$.

Other formula reconstructions: inline math set as $…$ throughout (e.g. $a<b<c<d<e$, $a=-b$, the five equations in 4.21, $10\times10$, $2\times1$, $1,2,\ldots,n$, $n=199$).

Unresolved doubts:
- 4.19: whether the converter renders a LaTeX `array` with \hline; if not, a pipe table (author-guide allows it) can replace it. The table orientation is inferred (strongly confirmed by the worked example), not taken from an original image.
- 4.19/4.21/4.26: the Persian edition has the same statement/answer split; the caller may want to fix it there too.
