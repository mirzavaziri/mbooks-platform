# Notes, chunk 1 (chapters 0, 1, 2)

Checks: scratch script chk1.py (outside en/) simulates every strategy over all role assignments, including every choice the rogue can make, and brute-forces the finite puzzles.

0.1 Preface: translated in the author's voice; editor credit (Ms Mitra Kadkhoda Ghamsari), name, university, email kept; «تابستان ۱۳۹۲» -> "Summer 1392 (2013)". Aristotle line given in its usual English form ("The roots of education are bitter, but the fruit is sweet").
1.1 Text only (no puzzle). "If" vs "only if" example works in English as "The ground gets wet only if it rains". «فرض خلف» -> "contrary hypothesis", «برهان خلف» -> "proof by contradiction".
2.0 Plato epigraph: standard English wording ("Wise men speak because they have something to say; fools because they have to say something.").
2.1 OK (checked by script): both parts (2 questions; 1 question when the truth-teller guards freedom).
2.2 OK (checked by script): the nested "other guard" answer is always false, in all 4 cases.
2.3 OK (checked by script): "If I asked you X, would you say yes?" gives the true answer from both kinds. English yes/no form keeps the logic.
2.4 OK (checked by script, all 6 role orders x 8 rogue answer patterns). The book gives the final question only for the case "found person is the liar" («مثلاً»); the truth-teller case is symmetric (ask "is he the liar?"). Left as written.
2.5 OK (checked by script, all orders and rogue choices).
2.6 OK (checked by hand/script): "You will boil me."
2.7 OK (checked by script, DP over all 2^60 seatings): exactly two solutions, all goblins or 20 goblins + 40 fairies. ADAPTED: «جن و پری» -> "goblins and fairies" (goblins lie, fairies tell the truth).
2.8 ADAPTED: "one of the fairies" -> "exactly one of the fairies", because in English "one of" could be read as "at least one", and then the answer "impossible" would be wrong (two mistakes are possible, see 2.9). Matches the author's intended meaning. Script confirms exactly one mistaken fairy is impossible. **Persian: applied too (owner-approved 2026-12-10, fix_logic R3).**
2.9 ADAPTED: "exactly two" for the same reason. Script confirms two mistaken fairies is possible and always gives 20 goblins + 40 fairies. **Persian: applied too (owner-approved 2026-12-10, fix_logic R3).**
2.10 OK (checked by script): person 1 must be a liar; odd numbers are liars; 13 liars. The source line «۲۵ ٬... ۴٬ ۳٬ ۲٬ ۱٬» (RTL-garbled) rendered as "1, 2, 3, 4, ..., 25."
2.11 OK (checked by script): only "gold" is consistent.
2.12 OK (checked by script, n up to 2000): only D can be the single liar (n = 10, 15 or 30).
2.13 OK (checked by script): A broke the vase.
2.14 OK (checked by script, same embedded-question trick as 2.3).
2.15 OK (checked by script): only (c) true. Labels «آ ب ج د» -> (a) (b) (c) (d).

Doubts / remarks (not changed):
- 2.15: in the source the four statements sit inside the answer block (after `--- پاسخ`), so the question "How many of the following statements…" shows no statements before the answer. Kept in place to preserve structure; the editor may want to move them above `--- پاسخ` in both editions. **Persian: the statements now sit above the answer in both editions (fix_logic).**
- 2.15: the solution skips the "zero true" case (it would make (d) true, a contradiction). Minor gap in the original; not added.
- 2.7: the solution's step "fairies must sit in twos" tacitly uses that goblins are isolated; correct, left as is.
