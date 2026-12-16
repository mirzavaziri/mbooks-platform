# Errata of the Persian edition found while translating Sections 2.0 to 2.3
The English has the corrected form. The Persian edition was not changed.

## Mistakes
| Place | Persian | English |
|---|---|---|
| c2-03-021 (Vandermonde's identity) | the second sum, $\sum\binom r{k-i}\binom{n-r}i$, runs from $i=0$ to $r$; false, e.g. $n=5$, $k=3$, $r=1$: it gives 0 and not 10 | it runs from $0$ to $k$ (this is what the substitution of the proof, $i\to k-i$, gives) |
| c2-03-068 (the same for $P(n,k)$) | the second sum runs from $i=0$ to $r$; false for the same numbers: 0 and not 60 | it runs from $0$ to $k$ |
| c2-03-072 | "the following program checks all the identities of this section" | "checks the main identities": @cor-integral and the second forms of the two Vandermonde identities are not in the program (the others are in it or are special cases) |

## Small changes of wording
| Place | Change |
|---|---|
| c2-02-017 | "the number of ordered $k$-tuples" → "... without repetition" ($P(n,k)$, not $n^k$) |
| c2-03-009 | "which Europe knows as Pascal's triangle" added at the first use (rule of the NOTES) |
| c2-01-006, c2-01-007, c2-02-005, 008, 010, 019, 023, 030, 037 | the English glosses in brackets are dropped; they would only repeat the English |

## Things that the platform does not print properly (the Persian page too)
| Place | What happens | In the English |
|---|---|---|
| c2-02-035 (title) | a glossary term with a formula inside the brackets is printed raw, with `{.gls key=...}` | the formula stands outside the brackets |
| c2-02-003 | a displayed formula on a line of its own ends the numbered list, so part 3 is numbered 1 | the formulas stand on the line of the item |
| c2-02-017, 020, 037 | `*...*` with a formula inside prints its asterisks | no formula inside the emphasis |
| c2-02-041 (source of the quotation) | this field takes no emphasis: the asterisks are printed | no asterisks |

## Left as it is
In c2-03-007 and c2-03-059 the term $(n-1-k)!$ has no meaning for $k=n$; the recurrences hold there too, since $\binom{n-1}n=P(n-1,n)=0$.
