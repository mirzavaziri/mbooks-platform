# Brief: English edition of «منطق» (Logic, The Root Series, vol. 1) by Madjid Mirzavaziri

You translate ONE chunk of the Persian source of a logic-puzzle book into British English.
Your chunk: /root/review-s1/contents-move/logic/en/fa-N.md  ->  write /root/review-s1/contents-move/logic/en/en-N.md
(N is given in your task). Also write /root/review-s1/contents-move/logic/en/notes-N.md (see below).
Touch no other file. Do not commit, deploy, import, or contact anyone. No git stash/reset/checkout.

## Format (author-md, must stay machine-parseable)
- Keep EVERY structural line exactly in place and in the same order: `# …` chapter lines, `## <n.i> …` section lines,
  `::: تمرین`, `--- پاسخ`, `::: حاشیه-نقل‌قول`, `گوینده: …`, `:::`. The block keywords stay in PERSIAN exactly as
  written (`::: تمرین`, `--- پاسخ`, `::: حاشیه-نقل‌قول`, `گوینده:`) because the converter keys on them.
- Translate the titles: `# راستگو، دروغگو` -> `# Truth-Tellers and Liars` etc.; `## ۲.۱ معمای ۱` -> `## 2.1 Puzzle 1`;
  `## ۲.۰ سرآغاز` -> `## 2.0 Epigraphs`. Use Latin digits everywhere. Section numbers must stay identical
  (they are the shared ids with the Persian edition).
- `گوینده:` value = the person's name in standard English form (e.g. Lewis Carroll, Bertrand Russell); if a quote
  is a translation of a famous English original, use the authentic original wording if you are sure of it,
  otherwise translate faithfully.
- Markdown/LaTeX math (`$…$`) stays as is; convert Persian digits inside to Latin.
- Chunk 1 only: the preface (chapter 0) is the author's; keep his voice, keep names/dates (convert Solar Hijri
  dates as written, e.g. «تابستان ۱۳۹۲» -> "Summer 1392 (2013)"); the preface's editor credit stays.

## Translation quality
- British spelling and usage (colour, realise, maths, programme). Natural, clear English for readers aged ~12+.
- The book is FAITHFUL to the author: do not add puzzles, do not drop content, do not "improve" the maths.
- Persian names of people/places: transliterate simply (e.g. علی -> Ali). Currencies (تومان) can stay as "tomans".

## VERIFY EVERY PUZZLE (most important)
For each puzzle, after translating, check that (a) the English statement still has exactly the intended solution
and (b) the English solution is correct and complete. Where the puzzle is finite (truth-teller/liar
assignments, weighings, counting, min/max), write and RUN a small Python brute-force/check in your scratch dir
(not in the en/ folder) to confirm the answer. Watch especially for:
- Wordplay or Persian-language-dependent puzzles (letters, word lengths, alphabet order, yes/no question forms):
  adapt minimally so the English works, and record the adaptation.
- Errors in the Persian original (wrong answer, missing case): do NOT silently change the author's meaning;
  fix it in English only if it is a clear slip (arithmetic typo, swapped name), and record every such fix.
- Questions whose answer is "yes/no": make sure English negation does not flip the logic.

## notes-N.md
One line per puzzle: `<section number> OK (checked by script|by hand)` or `<section number> ADAPTED/FIXED: <what and why>`.
Also list any doubt you could not resolve.

When done, reply with: file paths written, number of puzzles, list of ADAPTED/FIXED items, unresolved doubts.
