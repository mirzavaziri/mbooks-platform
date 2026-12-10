# Notes for chunk 5 (chapter 5 «کمترین، بیشترین» -> "Least, Most")

Checks: scratch scripts (check.py, check2.py, check3.py) in the session scratchpad, not in en/.

5.0 OK: Anaxagoras epigraph. The Persian is a free paraphrase of fragment B3 (no single standard English wording), so it is translated faithfully rather than quoted from a published English version.
5.1 OK (checked by script): one cut never works; cutting links 4 and 11 (pieces 3,1,6,1,10) gives every total 1 to 21. The piece list, scrambled by right-to-left layout in the source («۳ ۲٬ ۱٬», «.۲۱ ۲۰٬ …»), is written in natural order: "1, 2, 3" / "4" / "5, …, 10" / "11" / "12, …, 21."
5.2 OK (checked by script): marks 1, 3, 7, 11 measure 1 to 12; no set of 3 marks works.
5.3 OK (checked by script): the BFS minimum is 17 minutes; the greedy plan takes 19.
5.4 FIXED: the source has «۴×۳۹» and «۳۱۰», which are lost superscripts. They are restored as 4 × 3⁹ and 3¹⁰ (script: the maximum product for 31 is 78732 = 4 × 3⁹).
5.5 FIXED: the solution's last sentence says the answer 15 comes from «تقسیم ۹۷ بر ۱۶», but 97 mod 16 = 1, as the line before it says. It is a slip for 79 and is corrected to "dividing 79 by 16". Script: the maximum remainder is 15, reached only by 79.
5.6 OK (checked by script): 2 balls and 8 drops can resolve 37 possibilities (36 testable floors and the top floor). The strategy 8, 15, 21, 26, 30, 33, 35, 36, simulated for every critical floor 1 to 37, always finds it in ≤ 8 drops.
5.7 FIXED: the example in the source is wrong. Its smaller weights should total less than the shortfall of the three near-1 kg weights from 3 kg (3 thousandths of a gram). With that, one near-1 kg weight plus all the small ones can exceed 1 kg, while the other group holds two near-1 kg weights and is over 1 kg too. The script found such a counterexample. The bound must be the shortfall of EACH heavy weight (for example, the rest total less than one thousandth of a gram), and the English now says so. The script confirmed that the corrected example is valid, with a total just under 3 kg. «وزن‌های مختلف» is rendered "of various sizes", so the example need not use three exactly equal weights. The last paragraph (3 kg cannot be reached) is translated faithfully. It is informal, but the conclusion is correct for positive weights. Please have the author confirm the Persian edition gets the same correction.
5.8 OK (checked by script): 123, 145, 246, 356 works (source «۳۵۶ ۲۴۶٬ ۱۴۵٬ ۱۲۳٬» was RTL-scrambled, now in natural order). An exhaustive search confirms that no 3 concerts are enough.
5.9 ADAPTED: in the source the 2×4 figure is flattened into separate numbers (4,3,2,1,2,1,4,3). It is rebuilt as two rows, "1 2 3 4 / 3 4 1 2". The script checked that each knight move in a 2×4 block joins equal numbers, and the mirror image of the source order works too. The answer of 32 is OK.
5.10 OK (checked by script): 8 bishops on the first row and the 6 middle squares of the last row make 14 bishops, none attacking another. The two one-square diagonals attack each other.
5.11 ADAPTED: in the source all three figures lost their empty cells and are only lists of numbers. They are rebuilt as 4×4 grids ("·" = empty) using configurations checked by script against the surviving numbering. The 4-tile grid is the source's "2 2 1 1 / 4 4 3 3" read left to right. Results: the 4-tile and 3-tile layouts each force a unique completion, and removing any tile allows a choice. The 2-tile layout forces a unique completion. No single tile does, so 2 is the answer. The Persian edition still has the broken figures and should get the same grids.
5.12 ADAPTED: «درختی قطع شده در همسایگی ما نباشد» is ambiguous in English. The proof (2×2 blocks) needs diagonal neighbours to count, so "(in any direction, diagonals included)" was added. The answer 2500 is OK, checked by hand and a script count of the pattern.
5.13 OK (checked by script): the largest number that cannot be bought with 6/9/20 is 43.
5.14 FIXED: two formulas are missing from the source (blank gaps «برابر  می‌باشد» and «حداقل ۳ -   آشنایی»). They are restored as n(n-1)/2 and n(n-1)/2 - 3. Script: for n = 4..7 at most 3 acquaintances can be removed, so the minimum is n(n-1)/2 - 3. Doubt (not changed): the problem tacitly assumes n ≥ 4.
5.15 OK (checked by script): a set of 6 cells with no three collinear exists (for example, everything except the main diagonal), and no set of 7 does.
5.16 ADAPTED: added "(not necessarily different)" because the solution uses squares (3·3 = 9, 10·10 = 100). The answer {11, …, 100} (90 members) is OK: the script confirmed it is product-free. Maximality was confirmed separately by 9 disjoint obstructions plus the number 1: (2,11,22), (3,30,90), (4,16), (5,25), (6,36), (7,49), (8,64), (9,81), (10,100). The author's maximality argument is informal but its conclusion is right. It is translated as is.
5.17 ADAPTED: added "(not necessarily different)". This one matters: if only sums of two DIFFERENT members are forbidden, the script finds sum-free subsets of {1..10} with 6 members, and the proof's step that f-x can never be a member fails when f = 2x. With the clarification, the script confirms the maximum is 5.
5.18 OK (checked by script): 12222.
5.19 ADAPTED: the source solution never states the number. Added the closing sentence "So the smallest possible number of members of A is 5." The script confirms that the minimum is 5, achieved by {0,1,2,4,5} and {0,1,3,4,5}. «اعداد حسابی» is rendered "whole numbers (0, 1, 2, ...)".

General: `a&lt;b&lt;c` entities are kept as in the source, for the converter. The book uses no `$…$` maths, so the restored powers and formulas are written as plain text and Unicode superscripts.

Unresolved doubts:
- 5.7: the author should approve the corrected example, and the Persian edition has the same error.
- 5.9 / 5.11: the figures are broken in the Persian source as well. The rebuilt grids should also go into the Persian edition, or be replaced by the original images if those exist.
- 5.14: n ≥ 4 is not stated.
