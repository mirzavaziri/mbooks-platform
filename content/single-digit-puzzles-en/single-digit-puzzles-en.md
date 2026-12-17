[یادداشت برای بارگذاری‌کننده — منتشر نشود]
English edition of «معماهای یک‌رقمی» (single-digit-puzzles). Same bracket-label markup as the Persian source, so the same converter is used:
    python3 ../single-digit-puzzles/to-author-md.py single-digit-puzzles-en.md > single-digit-puzzles-en.author.md
Labels ([متن], [تمرین], «برچسب:», «راهنمایی ۱:» …) stay in Persian because the converter reads them; all reader-facing text is English. Puzzle labels (برچسب) are the same as in the Persian edition.
[پایان یادداشت]

# Single-Digit Puzzles

## Preface

### 0.1 What is this book for?

[متن]
In this book you will see only single-digit numbers. That is exactly why you may think at first that the puzzles are easy, and that is exactly where the surprise comes. Behind every puzzle there is an idea much bigger than the numbers themselves.

The book has five chapters: logic, number theory, combinatorics, games and algorithms. Each chapter has nine puzzles. The puzzles are completely independent of one another. Start wherever you like and go on in any order you please. No previous knowledge is needed either; only a little patience.

**For teachers:** beside each puzzle you will find a rough time. Whenever your class has a few spare minutes, write one of them on the board.

**For those learning on their own:** the hints and the answers are hidden. Before you open any of them, think once more. The joy of a puzzle lies in the moment when you find the answer yourself.

[حاشیه: آزاد]
**Copyright.** The copyright of this book belongs to Arithland. Short passages may be quoted with acknowledgement of the source; any other use needs the written permission of Arithland.

### 0.2 The Cover Puzzle

[تمرین]
برچسب: cover
نوع: محض
متن: On the cover of this book you see the number 101 standing in front of a mirror, yet the book has 45 puzzles. What is the connection between the two? *(about 5 minutes)*
راهنمایی ۱: How can the number 45 be built from the single-digit numbers?
راهنمایی ۲: Write 45 in base 2.
پاسخ تشریحی: 45 is the sum of 1 to 9. In base 2, 45 = 32 + 8 + 4 + 1 is 101101, that is, 101 followed by its reflection in the mirror. So the number on the cover is, in fact, the number of puzzles in the book.

## Chapter 1: Logic

### 1.1 The Old Woman's Eggs

[تمرین]
برچسب: eggs
نوع: محض، المپیاد ریاضی
متن: An old woman has three daughters who sell eggs in the village. One day she gives the youngest daughter 5 eggs, the middle one 7 and the eldest 9, and says: “Sell them all at the Friday market. The eldest sets the price, and at any moment all three of you must sell at the same price. But by the evening all three of you must have the same amount of money.” No egg is given away free, and the daughters neither sell eggs to one another nor give one another money. What should they do? *(about 10 minutes)*
راهنمایی ۱: “At any moment” is not the same as “all day long”.
راهنمایی ۲: If the eggs are sold one at a time, a single customer might buy them all early in the morning. Pack the eggs.
پاسخ تشریحی: First the eldest offers the eggs only in packs of 3. The youngest has 1 pack, the middle one 2 and the eldest 3. However many customers come, 2, 1 and 0 eggs are left in their hands. Then the price changes and the leftover eggs are sold singly.

If a pack costs $p$ and a single egg costs $q$, the three daughters take $p+2q$, $2p+q$ and $3p$. The first two are equal only if $p=q$. So a pack of 3 must cost the same as a single egg, for example one coin each. At the end of the day each of them has 3 coins.

The idea: at a fixed price, each daughter's money is proportional to her number of eggs, and equality is impossible. Changing the price during the day breaks this proportion. The surprise is that they must sell cheaply first.

[حاشیه: آزاد]
Why packs? Without them, the eldest cannot make sure that exactly the number of eggs she wants has been sold before she changes the price. Packing makes the sale controllable.

### 1.2 Nine Islanders

[تمرین]
برچسب: island-exact
نوع: محض
متن: On an island every person either always tells the truth or always lies. 9 islanders stand in a row, and the $i$th of them says: “Exactly $i$ of us nine are liars.” Who is the truth-teller? *(about 5 minutes)*
راهنمایی ۱: Can two of them be telling the truth at the same time?
راهنمایی ۲: If all of them are lying, how many liars are there?
پاسخ تشریحی: The statements contradict one another, so at most one person tells the truth. If nobody tells the truth, there are 9 liars and the ninth person's statement turns out true; a contradiction. So there is exactly one truth-teller and there are 8 liars, and the truth-teller is the eighth person.
جواب عددی: 8
برچسب کادر: Number of the truth-teller

[حاشیه: نکته‌ی تاریخی]
The island of truth-tellers and liars was made famous by Raymond Smullyan, the American logician, above all through his book *What Is the Name of This Book?* (1978).

### 1.3 The Island That Does Not Exist

[تمرین]
برچسب: island-atleast
نوع: محض
متن: The same 9 people, but this time the $i$th of them says: “At least $i$ of us are liars.” Who is the truth-teller? *(about 5 minutes)*
راهنمایی ۱: If there are $L$ liars, whose statements are true?
راهنمایی ۲: Count the liars in two ways.
پاسخ تشریحی: If there are $L$ liars, the statements of persons 1 to $L$ are true and the rest are lying. So the liars are persons $L+1$ to 9, and there are $9-L$ of them. We need $9-L=L$, which no whole number satisfies. No such island exists.

The idea: a single word (“exactly” instead of “at least”) changed everything. With an even number of islanders, say 8, there is an answer: the first half tell the truth and the second half lie.

### 1.4 Digit Hats

[تمرین]
برچسب: hats
نوع: محض، المپیاد ریاضی، المپیاد کامپیوتر
متن: On the hat of each of 10 prisoners a digit from 0 to 9 is written (repeats are allowed). Each of them sees the digits of the others but not his own. All of them, at the same time and without talking to one another, guess the digit on their own hat. If at least one of them guesses right, they are all set free. What should they agree on before the start? *(about 15 minutes)*
راهنمایی ۱: Number the prisoners from 0 to 9.
راهنمایی ۲: Think about the sum of all the digits and its remainder on division by 10.
پاسخ تشریحی: Prisoner number $i$ assumes that the remainder of the sum of all the digits on division by 10 is $i$, and works out his own digit on that basis. The real remainder is one of 0 to 9, so exactly one prisoner guesses right.

The idea: each prisoner “bets” on one of the 10 possible cases, and these 10 bets cover every case.

### 1.5 Sum and Product

[تمرین]
برچسب: sum-product-dialog
نوع: محض، المپیاد ریاضی
متن: Two digits from 1 to 9 have been chosen (they may be equal). A has been told their product and B their sum, and both of them know this.

A: “I don't know the two digits.”

B: “I don't know either.”

A: “Now I know.”

What are the two digits? *(about 15 minutes)*
راهنمایی ۱: A's first remark means that the product can be written in more than one way. Make a list of such products.
راهنمایی ۲: Consider the product 4.
پاسخ تشریحی: The answer is 1 and 4. A has the product 4, which is either 1×4 or 2×2. B has the sum 5 and, with his own information, still does not know. Had the pair been 2 and 2, B would have the sum 4, and since 4 is made only from 1+3 and 2+2, and 1×3 can be written in only one way, after A's remark he would have realised that the answer is 2 and 2. B said he did not know, so A realises that the answer is 1 and 4. The program below shows that this is the only answer.

[کد: قابل‌اجرا]
```python
from collections import Counter
pairs = [(a, b) for a in range(1, 10) for b in range(a, 10)]
prod = lambda p: p[0] * p[1]
summ = lambda p: p[0] + p[1]

def keep(S, key, unique):
    c = Counter(key(p) for p in S)
    return [p for p in S if (c[key(p)] == 1) == unique]

S = keep(pairs, prod, False)   # A: I don't know
S = keep(S, summ, False)       # B: I don't know either
S = keep(S, prod, True)        # A: now I know
print(S)
```

[حاشیه: نکته‌ی تاریخی]
The original version of this puzzle, with numbers up to 100, was published by the Dutch mathematician Hans Freudenthal in 1969. That version is known as the “impossible puzzle”.

### 1.6 The Self-Describing Number

[تمرین]
برچسب: self-describing
نوع: محض، المپیاد ریاضی
متن: Find a 10-digit number whose first digit says how many 0s it contains, whose second digit says how many 1s it has, and so on up to the tenth digit, which says how many 9s it has. *(about 15 minutes)*
راهنمایی ۱: What is the sum of the digits of this number?
راهنمایی ۲: The number has many zeros. Take the first digit to be large.
پاسخ تشریحی: The answer is 6210001000, and it is unique. The sum of the digits equals the total number of digits, that is, 10. This condition makes the search very small: six 0s, two 1s, one 2 and one 6.

[کد: قابل‌اجرا]
```python
def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in compositions(n - i, k - 1):
            yield (i,) + rest

for c in compositions(10, 10):
    if c[0] > 0 and all(c.count(d) == c[d] for d in range(10)):
        print(''.join(map(str, c)))
```

### 1.7 Upside-Down Cups

[تمرین]
برچسب: cups
نوع: محض، المپیاد ریاضی
متن: 8 cups stand upside down on a table. In each move you must turn over exactly 7 cups. Can you get them all the right way up? What if there are 9 cups and you turn over 8 of them each time? *(about 10 minutes)*
راهنمایی ۱: How many times must each cup have been turned over by the end: an even or an odd number?
راهنمایی ۲: Count the total number of turns in two ways.
پاسخ تشریحی: With 8 cups it can be done. Make 8 moves, and in each one leave out a different cup. Each cup is turned 7 times, which is odd. Fewer than 8 moves will not do. Since each cup must be turned an odd number of times, the total number of turns (the sum of 8 odd numbers) is even, and that means the number of moves is even. So each cup must be left out an odd number of times, that is, at least once, and the number of moves is at least 8.

With 9 cups it cannot be done. The sum of 9 odd numbers is odd, but each move adds 8 turns and the total number of turns always stays even.

The idea: instead of the state of the cups, count the number of turns.

### 1.8 Pairs Making Ten

[تمرین]
برچسب: pigeonhole
نوع: محض
متن: What is the smallest number of different digits from 1 to 9 that we must pick to be sure that two of them add up to 10? *(about 5 minutes)*
راهنمایی ۱: Group the digits into pairs that add up to 10.
راهنمایی ۲: Which digit has no partner?
پاسخ تشریحی: The digits fit into five groups: {1, 9}, {2, 8}, {3, 7}, {4, 6} and {5}. With 6 digits, two of them fall into the same two-element group, and their sum is 10. Five digits are not enough; for example 1, 2, 3, 4, 5.
جواب عددی: 6
برچسب کادر: Smallest number of digits

[حاشیه: نکته‌ی تاریخی]
This argument is called the “pigeonhole principle”. Dirichlet, the nineteenth-century German mathematician, called it the “drawer principle”.

### 1.9 Nine Bottles

[تمرین]
برچسب: poison-bottles
نوع: محض، علوم کامپیوتر
متن: One of 9 bottles is poisoned. The poison takes effect one day later, and we have only one day. How many tasters do we need to find the poisoned bottle? Each taster may taste from several bottles at once. *(about 10 minutes)*
راهنمایی ۱: At the end of the day each taster is either well or not. With $k$ tasters, how many possible outcomes are there?
راهنمایی ۲: Number the bottles in base 2.
پاسخ تشریحی: 3 tasters have only $2^3=8$ possible outcomes, which is not enough for 9 bottles. With 4 tasters, we number the bottles from 0 to 8. Taster $j$ tastes from the bottles whose $j$th digit in base 2 is 1. The pattern of tasters who show the effect of the poison spells out the number of the poisoned bottle in base 2.
جواب عددی: 4
برچسب کادر: Number of tasters

## Chapter 2: Number Theory

### 2.1 Same Sum, Same Product

[تمرین]
برچسب: same-sum-product
نوع: محض، المپیاد ریاضی
متن: Give 9 single-digit numbers (repeats allowed) whose sum and product equal the sum and product of the numbers 1 to 9, but which are not themselves 1 to 9. *(about 10 minutes)*
راهنمایی ۱: Break the product into prime factors and see which digits can be swapped for other digits.
راهنمایی ۲: Compare 3 × 6 × 8 with 4 × 4 × 9; both the product and the sum.
پاسخ تشریحی: 1, 2, 4, 4, 4, 5, 7, 9, 9. We have swapped the three digits 3, 6 and 8 for 4, 4 and 9: both triples have product 144 and sum 17. The program below shows that this is the only answer, and that is itself a good follow-up puzzle: why is it unique?

[کد: قابل‌اجرا]
```python
from itertools import combinations_with_replacement
from math import prod
for c in combinations_with_replacement(range(1, 10), 9):
    if sum(c) == 45 and prod(c) == 362880 and c != tuple(range(1, 10)):
        print(c)
```

### 2.2 The Prefix-Divisible Number

[تمرین]
برچسب: polydivisible
نوع: محض، المپیاد ریاضی، برنامه‌نویسی
متن: Using the digits 1 to 9, each exactly once, make a 9-digit number whose first two digits form a number divisible by 2, whose first three digits form a number divisible by 3, and so on, up to the whole number, which is divisible by 9. *(about 20 minutes)*
راهنمایی ۱: What is the fifth digit? In which places do the even digits sit?
راهنمایی ۲: Divisibility by 4 depends only on the third and fourth digits, and divisibility by 8 on the sixth to eighth digits.
پاسخ تشریحی: 381654729, and the answer is unique. The fifth digit must be 5. The digits in the even places are even and the rest are odd. Then the conditions for 3, 4 and 8 cut down the cases so much that a search by hand is feasible.

[کد: قابل‌اجرا]
```python
from itertools import permutations
for p in permutations('123456789'):
    s = ''.join(p)
    if all(int(s[:k]) % k == 0 for k in range(1, 10)):
        print(s)
```

### 2.3 Never Prime, Sometimes Square

[تمرین]
برچسب: pandigital
نوع: محض
متن: Using the digits 1 to 9, each once, we make a 9-digit number. Can this number be prime? What about a perfect square? *(about 5 minutes)*
راهنمایی ۱: Work out the sum of the digits.
راهنمایی ۲: For the second part, search with a computer, or try the squares of five-digit numbers from about 11000 to 31000.
پاسخ تشریحی: Never prime, because the sum of the digits is 45 and the number is divisible by 9. But it can be a perfect square: the smallest is $11826^2 = 139854276$. Altogether there are 30 perfect squares of this kind.

[کد: قابل‌اجرا]
```python
from math import isqrt
squares = [n * n for n in range(isqrt(123456789), isqrt(987654321) + 1)
           if sorted(str(n * n)) == list('123456789')]
print(len(squares), squares[:3])
```

### 2.4 Three Fractions and Nine Digits

[تمرین]
برچسب: three-fractions
نوع: محض، المپیاد ریاضی
متن: Using the digits 1 to 9, each once, make three fractions, each with a one-digit numerator and a two-digit denominator, that add up to exactly 1. *(about 20 minutes)*
راهنمایی ۱: The numerators are small and the denominators large, so the fractions are small. Which fraction is the largest?
راهنمایی ۲: Take one of the denominators to be 12.
پاسخ تشریحی: $\frac{5}{34}+\frac{7}{68}+\frac{9}{12}=1$. Apart from changing the order of the fractions, the answer is unique. Check: $\frac{9}{12}=\frac{3}{4}$ and $\frac{5}{34}+\frac{7}{68}=\frac{17}{68}=\frac{1}{4}$.

[کد: قابل‌اجرا]
```python
from itertools import permutations
from fractions import Fraction as F
for a, b, c, d, e, f, g, h, i in permutations(range(1, 10)):
    if a < d < g and F(a, 10*b + c) + F(d, 10*e + f) + F(g, 10*h + i) == 1:
        print(f"{a}/{b}{c} + {d}/{e}{f} + {g}/{h}{i}")
```

### 2.5 Single-Digit Egyptian Fractions

[تمرین]
برچسب: egyptian
نوع: محض
متن: From the fractions $\frac12, \frac13, \dots, \frac19$, pick some (each at most once) that add up to exactly 1. *(about 10 minutes)*
راهنمایی ۱: If you pick $\frac15$, what cancels the denominator 5?
راهنمایی ۲: Ask the same question for 7 and 9.
پاسخ تشریحی: Only $\frac12+\frac13+\frac16$. The fractions $\frac15$ and $\frac17$ cannot be picked, because no other fraction has a denominator 5 or 7 to cancel it. For the same reason $\frac19$ drops out (no other denominator is divisible by 9), then $\frac18$, and then $\frac14$. And from $\{\frac12, \frac13, \frac16\}$ only the sum of all three is 1.

[حاشیه: نکته‌ی تاریخی]
The ancient Egyptians wrote fractions as sums of fractions with numerator 1. The Rhind Papyrus, from about 1650 BC, contains tables of such representations.

### 2.6 Sum Equals Product

[تمرین]
برچسب: sum-eq-product
نوع: محض، المپیاد ریاضی
متن: Find 9 positive single-digit numbers (repeats allowed) whose sum equals their product. How many answers are there? *(about 15 minutes)*
راهنمایی ۱: Numbers bigger than 1 push the product up much faster than the sum. So what are most of the numbers?
راهنمایی ۲: If there are seven 1s, we need $7+a+b=ab$. Turn this into $(a-1)(b-1)=8$.
پاسخ تشریحی: There are two answers: seven 1s together with 2 and 9 (both 18), and seven 1s together with 3 and 5 (both 15).

To go further: for 3 numbers the only answer is 1, 2, 3; for 4 numbers only 1, 1, 2, 4; for 6 numbers only 1, 1, 1, 1, 2, 6. But for 5 numbers there are three answers. For which counts is the answer unique? This is still a research question.

[کد: قابل‌اجرا]
```python
from itertools import combinations_with_replacement
from math import prod
for n in range(2, 10):
    sols = [c for c in combinations_with_replacement(range(1, 10), n)
            if sum(c) == prod(c)]
    print(n, sols)
```

### 2.7 The Number That Only Shuffles

[تمرین]
برچسب: cyclic
نوع: محض
متن: Find a 6-digit number such that, if you multiply it by 2, 3, 4, 5 or 6, only the order of its digits changes. *(about 15 minutes)*
راهنمایی ۱: Write out the decimal expansion of $\frac17$.
راهنمایی ۲: Compare the expansions of $\frac27, \frac37, \dots$ with the expansion of $\frac17$.
پاسخ تشریحی: 142857, the repeating block of $\frac17 = 0.\overline{142857}$. The fractions $\frac27$ to $\frac67$ start the same block at a different place, so the multiples are rotations of the same digits. And 142857 × 7 is 999999.

### 2.8 The Last Digit of the Tower

[تمرین]
برچسب: tower
نوع: محض، المپیاد ریاضی
متن: What is the units digit of $7^{7^7}$? *(about 10 minutes)*
راهنمایی ۱: Write down the units digits of the powers of 7: 7, 9, 3, 1, … .
راهنمایی ۲: So only the remainder of $7^7$ on division by 4 matters.
پاسخ تشریحی: The units digits of the powers of 7 repeat with period 4. Since $7 \equiv -1 \pmod 4$, we have $7^7 \equiv -1 \equiv 3 \pmod 4$. So the units digit is the same as that of $7^3=343$, that is, 3.
جواب عددی: 3
برچسب کادر: Units digit

### 2.9 37 Is Always There

[تمرین]
برچسب: thirty-seven
نوع: محض
متن: Choose three different non-zero digits and add up all 6 three-digit numbers that can be made from them. Why is the result always divisible by 37? *(about 5 minutes)*
راهنمایی ۱: How many times does each digit appear in the hundreds, tens and units places?
راهنمایی ۲: Factorise 111.
پاسخ تشریحی: Each digit appears twice in each place, so the sum is $222(a+b+c)$. And 222 = 6 × 37.

## Chapter 3: Combinatorics

### 3.1 The Magic Square

[تمرین]
برچسب: magic-square
نوع: محض، المپیاد ریاضی
متن: Arrange the numbers 1 to 9 in a 3×3 grid so that every row, every column and both diagonals have the same sum. Why must the centre square be 5? *(about 10 minutes)*
راهنمایی ۱: What is the sum of each row?
راهنمایی ۲: Add up the four lines that pass through the centre square.
پاسخ تشریحی: The total is 45, so each row adds up to 15. The middle row, the middle column and the two diagonals each add up to 15, and together they make 60. These four lines count every square once, except the centre square, which is counted four times. So $45 + 3 \times \text{centre} = 60$ and the centre is 5. One answer:

|  |  |  |
| --- | --- | --- |
| 2 | 7 | 6 |
| 9 | 5 | 1 |
| 4 | 3 | 8 |

Rotating and reflecting give 8 answers, and there is no other answer.

[حاشیه: نکته‌ی تاریخی]
In China this square is called the “Lo Shu”. According to an old legend, the pattern of its dots was seen on the shell of a turtle that came out of the river Lo.

### 3.2 Eight Triples

[تمرین]
برچسب: fifteen-triples
نوع: محض
متن: In how many ways can we pick three different digits from 1 to 9 that add up to 15? *(about 5 minutes)*
راهنمایی ۱: Count them in an orderly way; first those that contain 9.
راهنمایی ۲: Look at the magic square.
پاسخ تشریحی: 8 ways: {1, 5, 9}, {1, 6, 8}, {2, 4, 9}, {2, 5, 8}, {2, 6, 7}, {3, 4, 8}, {3, 5, 7}, {4, 5, 6}. These are exactly the 8 lines of the magic square: 3 rows, 3 columns and 2 diagonals. This fact comes in useful in the Game of 15 in the chapter on games.
جواب عددی: 8
برچسب کادر: Number of triples

### 3.3 The Prime Circle

[تمرین]
برچسب: prime-circle
نوع: محض
متن: Can 1 to 9 be arranged round a circle so that the sum of every two neighbouring numbers is prime? What about in a row? *(about 5 minutes)*
راهنمایی ۱: When can the sum of two different numbers from 1 to 9 be both even and prime?
راهنمایی ۲: So what can you say about neighbours being even or odd?
پاسخ تشریحی: Round a circle it cannot be done. The sum of two different numbers from 1 to 9 is at least 3, so if it is prime, it is odd. That is, of any two neighbours one is even and the other odd, and round the circle even and odd numbers must alternate. This is possible only with an even count of numbers, but 9 is odd.

In a row it can be done, because we have 5 odd and 4 even numbers, and the row can begin and end with an odd number. For example 1, 2, 3, 4, 7, 6, 5, 8, 9.

### 3.4 The Divisibility Chain

[تمرین]
برچسب: divisor-chain
نوع: محض
متن: Can 1 to 9 be arranged in a row so that of any two neighbouring numbers, one is divisible by the other? *(about 5 minutes)*
راهنمایی ۱: Next to which numbers can 7 sit?
راهنمایی ۲: What about 5?
پاسخ تشریحی: It cannot be done. 5 and 7 can each sit only next to 1, so both must be at the ends of the row with 1 as their neighbour. But 1 has only two neighbours, so the row is just 5, 1, 7, and there is no room left for the rest.

### 3.5 Langford's Sequence

[تمرین]
برچسب: langford
نوع: محض، المپیاد ریاضی، المپیاد کامپیوتر
متن: Arrange the digits 1, 1, 2, 2, 3, 3, 4, 4 in a row so that there is one digit between the two 1s, two digits between the two 2s, three digits between the two 3s and four digits between the two 4s. What about two of each of 1 to 5? *(about 15 minutes)*
راهنمایی ۱: Place the two 4s first; there is little room for them.
راهنمایی ۲: For the second part, number the places 1 to 10 and work out the sum of all the places in two ways.
پاسخ تشریحی: 4, 1, 3, 1, 2, 4, 3, 2. Apart from its reverse, the answer is unique.

With 1 to 5 it is impossible. If digit $k$ sits in places $a_k$ and $a_k+k+1$, the sum of all the places is $\sum (2a_k + k + 1)$, which must equal $1+2+\dots+10=55$. So $2\sum a_k + 20 = 55$, where the left side is even and the right side odd. In general a Langford sequence for $n$ exists only when $n$ is 0 or 3 modulo 4.

[کد: قابل‌اجرا]
```python
def langford(n):
    seq, out = [0] * (2 * n), []
    def place(k):
        if k == 0:
            out.append(seq[:]); return
        for i in range(2 * n - k - 1):
            if seq[i] == 0 and seq[i + k + 1] == 0:
                seq[i] = seq[i + k + 1] = k
                place(k - 1)
                seq[i] = seq[i + k + 1] = 0
    place(n)
    return out

for n in range(3, 8):
    print(n, len(langford(n)) // 2)
```

[حاشیه: نکته‌ی تاریخی]
The Scottish mathematician Dudley Langford posed this problem in 1958; it is said that he did so after watching his son play with coloured blocks.

### 3.6 A Mountain of Digits

[تمرین]
برچسب: unimodal
نوع: محض، المپیاد ریاضی
متن: How many 9-digit numbers made from the digits 1 to 9 (each once) have digits that first rise and then fall, with both parts non-empty? For example 135987642. *(about 10 minutes)*
راهنمایی ۱: Where is the 9?
راهنمایی ۲: For every other digit there is just one question: to the left of the 9 or to its right?
پاسخ تشریحی: 9 is the peak. Each of the other 8 digits is either to its left or to its right, and the order on each side is then fixed. So there are $2^8 = 256$ cases, 2 of which (all on the left or all on the right) are one-sided. The answer is 254.
جواب عددی: 254
برچسب کادر: Number of such numbers

### 3.7 Splitting 1 to 9

[تمرین]
برچسب: split
نوع: محض
متن: Can 1 to 9 be split into two groups with equal products? With equal sums? Into three groups with equal sums? *(about 5 minutes)*
راهنمایی ۱: Which group is 7 in?
راهنمایی ۲: What is the total?
پاسخ تشریحی: Equal products are impossible: 7 is in only one of the two groups, and the product of the other group is not divisible by 7. Equal sums are impossible too, because 45 is odd. Three groups with sum 15 are possible, in exactly two ways: {1, 5, 9}, {2, 6, 7}, {3, 4, 8} and {1, 6, 8}, {2, 4, 9}, {3, 5, 7}. These two are the rows and the columns of the magic square.

### 3.8 Three Digits in Arithmetic Progression

[تمرین]
برچسب: ap
نوع: محض
متن: How many three-element sets of the digits 1 to 9 form an arithmetic progression? For example {2, 5, 8}. *(about 5 minutes)*
راهنمایی ۱: A progression is determined by its two ends. When is the middle term a whole number?
راهنمایی ۲: The two ends must have the same parity.
پاسخ تشریحی: Any pair of the same parity can be the two ends, and the middle is their average. The 5 odd digits give $\binom52 = 10$ pairs and the 4 even digits $\binom42 = 6$ pairs. 16 in all.
جواب عددی: 16
برچسب کادر: Number of progressions

### 3.9 The Stairs

[تمرین]
برچسب: stairs
نوع: محض، المپیاد کامپیوتر
متن: In how many ways can you climb 9 stairs if each step covers 1 or 2 stairs? *(about 10 minutes)*
راهنمایی ۱: The last step covered either 1 stair or 2.
راهنمایی ۲: Write down the answers for 1, 2, 3, … stairs.
پاسخ تشریحی: If $f(n)$ is the number of ways for $n$ stairs, then $f(n) = f(n-1) + f(n-2)$ with $f(1)=1$ and $f(2)=2$. The sequence goes like this: 1, 2, 3, 5, 8, 13, 21, 34, 55. The answer is 55, a Fibonacci number.
جواب عددی: 55
برچسب کادر: Number of ways

[حاشیه: نکته‌ی تاریخی]
Before Fibonacci, Indian poets and scholars had made this very count for the metres of poetry: in how many ways can a metre be filled with short syllables (one unit) and long ones (two units)?

## Chapter 4: Games

### 4.1 Poisoned Biscuits

[تمرین]
برچسب: poisoned-biscuits
نوع: محض، المپیاد ریاضی، المپیاد کامپیوتر
متن: We have two cylindrical packets of biscuits, one with 9 biscuits and one with 4. The bottom biscuit of each packet is poisoned. Two players take turns. On your turn you must take from the larger packet any multiple you like of the number of biscuits in the smaller packet, and eat them. Whoever is forced to eat a poisoned biscuit loses. What should the first player do? *(about 15 minutes)*
راهنمایی ۱: When the two packets are the same size, the player whose turn it is has no choice but to eat a poisoned biscuit.
راهنمایی ۲: Examine the position (5, 4).
پاسخ تشریحی: The first player eats only 4 biscuits and makes (5, 4). The opponent has only one move: to eat 4 and make (1, 4). The first player eats 3 from the packet of 4 and makes (1, 1), and the opponent has to eat a poisoned biscuit. Eating 8 is tempting, but it leads to (1, 4) and the first player loses.

The idea: with two unequal packets $a > b$, the player whose turn it is wins if and only if $\frac{a}{b}$ is greater than the golden ratio $\varphi \approx 1.618$. Here $\frac94 = 2.25$.

[کد: قابل‌اجرا]
```python
from functools import lru_cache
phi = (1 + 5 ** 0.5) / 2

@lru_cache(None)
def wins(a, b):          # does the player whose turn it is win?
    a, b = max(a, b), min(a, b)
    return any(not wins(a - m * b, b) for m in range(1, a // b + 1) if a - m * b >= 1)

print(wins(9, 4))
print(all(wins(a, b) == (a / b > phi) for a in range(2, 40) for b in range(1, a)))
```

[حاشیه: نکته‌ی تاریخی]
This game is a form of “Euclid's game”, which is built on the Euclidean algorithm for the greatest common divisor. Its original version was introduced in 1969.

### 4.2 The Game of 15

[تمرین]
برچسب: game-15
نوع: محض، المپیاد ریاضی
متن: Two players take turns picking one of the numbers 1 to 9 (each number only once). Whoever first holds three numbers that add up to 15 wins. What is the best strategy? *(about 15 minutes)*
راهنمایی ۱: Write down all the triples that add up to 15.
راهنمایی ۲: Find them on the magic square.
پاسخ تشریحی: The eight triples with sum 15 are exactly the eight lines of the 3×3 magic square. So picking a number means putting your mark in that number's square, and this game is just noughts and crosses. With correct play neither player wins and the game is a draw.

[حاشیه: نکته‌ی تاریخی]
This game is known in English as “Number Scrabble”. Its equivalence with noughts and crosses is a classic example of how a “new” game may be a familiar game in other clothes.

### 4.3 Numerical Noughts and Crosses

[تمرین]
برچسب: numerical-ttt
نوع: محض، المپیاد کامپیوتر، الگوریتم
متن: We have a 3×3 grid. The first player has only the odd numbers 1, 3, 5, 7, 9 and the second player only the even numbers 2, 4, 6, 8; each number may be used once. In turn they put a number in an empty square. Whoever completes a line (row, column or diagonal) whose sum is 15 wins; it does not matter whose numbers are on that line. Who wins? *(about one lesson)*
راهنمایی ۱: Putting 5 in the centre square is tempting. Is it a good move?
راهنمایی ۲: Try an edge square (the middle of one of the sides).
پاسخ تشریحی: The first player wins. A complete search shows that the winning first moves are exactly these: one of 1, 3, 7 or 9 in one of the four squares in the middle of the sides. Putting 5 in the centre, attractive as it is, does not guarantee a win. The full strategy has many branches; the program below checks it.

[کد: قابل‌اجرا]
```python
from functools import lru_cache
lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

@lru_cache(None)
def value(board, turn):  # 1 = win, 0 = draw, -1 = loss for the player whose turn it is
    board, used = list(board), set(board) - {0}
    mine = [x for x in ([1,3,5,7,9] if turn == 0 else [2,4,6,8]) if x not in used]
    cells = [i for i in range(9) if board[i] == 0]
    if not cells or not mine:
        return 0
    best = -1
    for c in cells:
        for x in mine:
            board[c] = x
            win = any(all(board[i] for i in L) and sum(board[i] for i in L) == 15 for L in lines)
            v = 1 if win else -value(tuple(board), 1 - turn)
            board[c] = 0
            best = max(best, v)
    return best

good = []
for c in range(9):
    for x in [1,3,5,7,9]:
        b = [0] * 9; b[c] = x
        if -value(tuple(b), 1) == 1:
            good.append((c, x))
print(good)   # squares numbered 0 to 8, row by row
```

[حاشیه: نکته‌ی تاریخی]
This game, known in English as “Numerical Tic-Tac-Toe”, is attributed to the American mathematician Ronald Graham.

### 4.4 The Multiples Game

[تمرین]
برچسب: multiples-game
نوع: محض، المپیاد ریاضی
متن: The numbers 1 to 9 are on the board. Two players take turns choosing a number and rubbing out that number and all its multiples still on the board. Whoever is forced to take 1 loses. What should the first player do? *(about 15 minutes)*
راهنمایی ۱: After the first move, try to pair up the remaining numbers.
راهنمایی ۲: Start with 4.
پاسخ تشریحی: The first player takes 4 (4 and 8 are rubbed out). Then he pairs up the remaining numbers: 2 with 3, 6 with 9, and 5 with 7. Whatever number the opponent takes, he takes its partner. For example, if the opponent takes 2 (2 and 6 are rubbed out), he takes 3 (3 and 9 are rubbed out). In the end only 1 is left, and it is the opponent's turn. A program has checked that 4 is the only winning first move.

### 4.5 Nim with 1, 3, 5, 7

[تمرین]
برچسب: nim
نوع: محض، المپیاد ریاضی، المپیاد کامپیوتر
متن: We have four piles of coins with 1, 3, 5 and 7 coins. On your turn you take any number of coins (at least one) from a single pile. Whoever takes the last coin wins. Does the first player win or the second? *(about 15 minutes)*
راهنمایی ۱: Write the numbers in base 2.
راهنمایی ۲: In each place, is the number of 1s even or odd?
پاسخ تشریحی: The second player. In base 2: 1 = 001, 3 = 011, 5 = 101, 7 = 111. In each place the number of 1s is even. Every move changes one pile and upsets this balance, and there is always a move that restores it. The second player always restores the balance, so the last coin is his.

[حاشیه: نکته‌ی تاریخی]
Charles Bouton published the complete theory of Nim in 1901. This very arrangement of 1, 3, 5, 7 is played in the film *Last Year at Marienbad* (1961).

### 4.6 Reaching 45

[تمرین]
برچسب: reach-45
نوع: محض، المپیاد کامپیوتر
متن: Two players take turns adding a number from 1 to 9 to a running total that starts at zero. Whoever makes the total exactly 45 wins. What should the first player do? *(about 10 minutes)*
راهنمایی ۱: Start from the end. If the total is 35 and it is the opponent's turn, what happens?
راهنمایی ۲: 25, 15, 5 …
پاسخ تشریحی: The first player says 5. Then, whatever number $x$ the opponent says, he says $10-x$, bringing the total to 15, 25, 35 and finally 45.
جواب عددی: 5
برچسب کادر: The first number

### 4.7 Subtracting a Divisor

[تمرین]
برچسب: divisor-subtract
نوع: محض، المپیاد ریاضی
متن: The number 9 is on the board. On your turn you choose a divisor of the number on the board that is smaller than the number itself, and subtract it. Whoever cannot move (that is, when the number is 1) loses. Who wins? *(about 10 minutes)*
راهنمایی ۱: What divisors do odd numbers have?
راهنمایی ۲: From an even number you can always subtract 1.
پاسخ تشریحی: The second player wins. All the divisors of an odd number are odd, so from an odd number we always reach an even number. The second player always subtracts 1 and hands back an odd number. Since the first player always faces an odd number, in the end the 1 falls to him.

### 4.8 Wythoff's Game

[تمرین]
برچسب: wythoff
نوع: محض، المپیاد ریاضی، المپیاد کامپیوتر
متن: We have two piles of coins, with 9 and 6 coins. On your turn you either take any number of coins from one pile, or the same number from both piles. Whoever takes the last coin wins. What should the first player do? *(about one lesson)*
راهنمایی ۱: Find the positions in which the player to move loses. Start from (0, 0).
راهنمایی ۲: (1, 2), (3, 5), … ; what is the difference between the two piles in these positions?
پاسخ تشریحی: The losing positions up to 10 are these: (0, 0), (1, 2), (3, 5), (4, 7), (6, 10). The differences between the two piles in them are 0, 1, 2, 3, 4, and every natural number appears exactly once in these pairs. The first player takes 2 coins from each pile and makes (7, 4). This is the only winning move.

The idea: the $n$th losing position is $(\lfloor n\varphi \rfloor, \lfloor n\varphi^2 \rfloor)$, with the same golden ratio we met in the poisoned biscuits.

[کد: قابل‌اجرا]
```python
from functools import lru_cache

@lru_cache(None)
def winning_moves(a, b):
    moves = [(a - k, b) for k in range(1, a + 1)] + \
            [(a, b - k) for k in range(1, b + 1)] + \
            [(a - k, b - k) for k in range(1, min(a, b) + 1)]
    return [m for m in moves if not winning_moves(*m)]

print([(a, b) for a in range(11) for b in range(a, 11) if not winning_moves(a, b)])
print(winning_moves(9, 6))
```

[حاشیه: نکته‌ی تاریخی]
The Dutch mathematician Willem Abraham Wythoff analysed this game in 1907.

### 4.9 The Signs Game

[تمرین]
برچسب: signs
نوع: محض
متن: The numbers 1 to 9 are on the board. Two players take turns putting a + or − sign in front of one of the numbers until every number has a sign. Then they work out the result. A wants the result to be even and B wants it to be odd. What should A do? *(about 5 minutes)*
راهنمایی ۱: How much does changing a + into a − change the result?
راهنمایی ۲: Consider whether 45 is even or odd.
پاسخ تشریحی: There is nothing A can do. Changing the sign of a number $x$ changes the result by $2x$, which is even. So the result always has the same parity as 1 + 2 + … + 9 = 45, and is odd. The game was over before it began.

The idea: an invariant. When something does not change in any move, the outcome is known from the start.

## Chapter 5: Algorithms

### 5.1 Guessing with One Lie

[تمرین]
برچسب: one-lie
نوع: محض، الگوریتم، علوم کامپیوتر
متن: I am thinking of a number from 1 to 9. You ask yes/no questions. How many questions do you need to be sure of finding the number? Now suppose I am allowed to lie at most once. How many questions are needed? *(about one lesson)*
راهنمایی ۱: Without lies, each question at most halves the cases. With one lie, how many possible “stories” does each number have?
راهنمایی ۲: Counting the cases says that 6 questions are enough. Examine the first question.
پاسخ تشریحی: Without lies, 4 questions, because $2^3 < 9 \le 2^4$.

With one lie and $q$ questions, each number has $q+1$ possible stories: no lie at all, or a lie in one of the $q$ questions. All these stories must have different sequences of answers, so $9(q+1) \le 2^q$, which means $q \ge 6$. With 6 questions, $9 \times 7 = 63 \le 64$, and although it is tight, it seems to be enough.

But it is not enough. Suppose the first question puts $a$ numbers on the “yes” side and $9-a$ numbers on the “no” side. If the answer is “yes”, $a$ numbers remain with no lie used and $9-a$ numbers with the one lie already used, and 5 questions are left. Counting the stories says $6a + (9-a) \le 32$, that is, $a \le 4$. In the same way, with the answer “no”, $a \ge 5$. No $a$ satisfies both. So 7 questions are needed, and the program below shows that 7 are enough.
جواب عددی: 7
برچسب کادر: Number of questions with one lie

[کد: قابل‌اجرا]
```python
from functools import lru_cache

@lru_cache(None)
def solvable(a, b, q):
    # a numbers with no lie used, b numbers with the one lie used, q questions left
    if a + b <= 1:
        return True
    if q == 0 or a * (q + 1) + b > 2 ** q:
        return False
    return any(solvable(a1, b1 + a - a1, q - 1) and solvable(a - a1, b - b1 + a1, q - 1)
               for a1 in range(a + 1) for b1 in range(b + 1))

print(next(q for q in range(1, 10) if solvable(9, 0, q)))
```

[حاشیه: نکته‌ی تاریخی]
Stanislaw Ulam, the Polish-born mathematician, proposed the game of twenty questions with lies in his autobiography *Adventures of a Mathematician* (1976). Since then the problem has been called “Ulam's game”.

### 5.2 Three Weights for 1 to 9

[تمرین]
برچسب: three-weights
نوع: محض، الگوریتم
متن: We have a two-pan balance and three weights with different single-digit masses. The weights may be put in either pan. Choose the weights so that every whole-number mass from 1 to 9 can be measured. How many choices are there? *(about 15 minutes)*
راهنمایی ۱: Are two weights enough? At most how many positive masses can two weights make?
راهنمایی ۲: 1, 3, 9 is well known. Try 3, 4, 5.
پاسخ تشریحی: Two weights $a<b$ make at most 4 positive masses ($a$, $b$, $b-a$ and $a+b$), so three weights are needed. There are 19 possible choices. For example, with 3, 4, 5: 1 = 4 − 3, 2 = 5 − 3, 6 = 4 + 5 − 3, 7 = 3 + 4, 8 = 3 + 5 and 9 = 4 + 5. The program below lists them all. Contrary to what one might expect, 1, 3, 9 is not the only answer.
جواب عددی: 19
برچسب کادر: Number of choices

[کد: قابل‌اجرا]
```python
from itertools import combinations, product
good = []
for w in combinations(range(1, 10), 3):
    reachable = {sum(s * x for s, x in zip(signs, w)) for signs in product((-1, 0, 1), repeat=3)}
    if all(v in reachable for v in range(1, 10)):
        good.append(w)
print(len(good), good)
```

[حاشیه: نکته‌ی تاریخی]
The problem of the weights appears in *Problèmes plaisants et délectables* (Pleasant and Delightful Problems) by the French mathematician Bachet de Méziriac (1612). He showed that 1, 3, 9, 27 make every mass up to 40.

### 5.3 Crossing the Bridge

[تمرین]
برچسب: bridge
نوع: محض، الگوریتم
متن: Four people must cross a bridge at night. They need 1, 2, 5 and 8 minutes respectively to cross. At most two people can be on the bridge together, and since they have only one lamp, each group must take the lamp with it. When two people go together, they move at the slower one's speed. What is the shortest time? *(about 10 minutes)*
راهنمایی ۱: The natural solution is for the fastest person to escort everyone. How long does that take?
راهنمایی ۲: What if the two slow people go together?
پاسخ تشریحی: 15 minutes. 1 and 2 cross (2), 1 comes back (1), 5 and 8 cross together (8), 2 comes back (2), and 1 and 2 cross (2). The natural solution, with 1 escorting everyone, takes 17 minutes. The idea: the two slow people must go together, so that the slower time is counted only once.
جواب عددی: 15
برچسب کادر: Shortest time (minutes)

[کد: قابل‌اجرا]
```python
import heapq
from itertools import combinations
people = (1, 2, 5, 8)
start = (frozenset(people), 0)   # who is on this side, where the lamp is
dist, pq = {start: 0}, [(0, 0, start)]
while pq:
    d, _, (here, lamp) = heapq.heappop(pq)
    if not here:
        print(d); break
    side = here if lamp == 0 else frozenset(people) - here
    for k in (1, 2):
        for g in combinations(side, k):
            new_here = here - set(g) if lamp == 0 else here | set(g)
            state = (frozenset(new_here), 1 - lamp)
            if d + max(g) < dist.get(state, 99):
                dist[state] = d + max(g)
                heapq.heappush(pq, (d + max(g), id(state), state))
```

### 5.4 The Largest and the Smallest

[تمرین]
برچسب: min-max
نوع: محض، الگوریتم، علوم کامپیوتر
متن: We have 9 unknown numbers, and all we can do is compare two numbers with each other. What is the smallest number of comparisons that finds both the largest and the smallest? *(about 15 minutes)*
راهنمایی ۱: Finding them separately takes 8 + 7 = 15 comparisons. Can we save some?
راهنمایی ۲: First compare the numbers two by two.
پاسخ تشریحی: 12 comparisons. Compare 8 of the numbers in 4 pairs (4 comparisons). The winners and the ninth number are the candidates for the largest, and the losers and the ninth number are the candidates for the smallest. Among the 5 candidates for the largest 4 comparisons are needed, and among the 5 candidates for the smallest another 4. 12 in all. One can prove that fewer is impossible; in general, for $n$ numbers the answer is $\lceil 3n/2 \rceil - 2$.
جواب عددی: 12
برچسب کادر: Number of comparisons

### 5.5 First and Second Among 8 Weights

[تمرین]
برچسب: first-second
نوع: محض، الگوریتم، علوم کامپیوتر
متن: We have 8 weights of different masses and a two-pan balance. What is the smallest number of weighings that finds the heaviest and the second heaviest? *(about 15 minutes)*
راهنمایی ۱: Find the heaviest with a knockout tournament.
راهنمایی ۲: Whom has the second heaviest certainly lost to?
پاسخ تشریحی: 9 weighings. A knockout tournament (4 + 2 + 1 = 7 weighings) finds the heaviest. The second heaviest has lost only to the heaviest, so it is one of the 3 weights that lost directly to the champion. Among these 3 weights 2 more weighings are enough.
جواب عددی: 9
برچسب کادر: Number of weighings

[حاشیه: نکته‌ی تاریخی]
Lewis Carroll, the author of *Alice's Adventures in Wonderland*, objected in an 1883 pamphlet on lawn tennis tournaments that in a knockout tournament the second prize often does not go to the player who is really second best.

### 5.6 Nine People in a Circle

[تمرین]
برچسب: josephus
نوع: محض، الگوریتم، المپیاد کامپیوتر
متن: 9 people numbered 1 to 9 sit round a circle. Starting from person 1, every second person is eliminated: 2, 4, 6, … and we keep going round the circle. Who is left at the end? *(about 10 minutes)*
راهنمایی ۱: If the number of people is a power of 2, who is left?
راهنمایی ۲: 9 = 8 + 1. After the first elimination, how many people are left and whose turn is it?
پاسخ تشریحی: Person 3. If the number of people is a power of 2, the person who starts is left. With 9 people, after the first elimination (person 2) 8 people are left and the count starts again from person 3, so person 3 is left. In general, if $n = 2^m + r$ with $0 \le r < 2^m$, the answer is $2r+1$.
جواب عددی: 3
برچسب کادر: Number of the survivor

[حاشیه: نکته‌ی تاریخی]
This problem is known by the name of Josephus, the Jewish historian of the first century AD. According to his account of the siege of Yodfat in AD 67, he and his companions were trapped in a cave and decided by a circular drawing of lots who should die. Josephus was the last one left.

### 5.7 Nine Coins, One Lighter

[تمرین]
برچسب: nine-coins
نوع: محض، الگوریتم
متن: Of 9 coins, one is counterfeit and lighter than the others. With a two-pan balance, what is the smallest number of weighings that finds the counterfeit coin? *(about 5 minutes)*
راهنمایی ۱: How many possible outcomes does each weighing have?
راهنمایی ۲: Divide the coins into three groups.
پاسخ تشریحی: 2 weighings. Divide the coins into three groups of 3 and weigh two groups against each other. The lighter pan, or the third group if they balance, holds the counterfeit coin. Repeat the same with the three coins of that group. Each weighing has 3 outcomes, and $3^2 = 9$.
جواب عددی: 2
برچسب کادر: Number of weighings

### 5.8 The 3- and 5-Litre Jugs

[تمرین]
برچسب: jugs
نوع: محض، الگوریتم
متن: With a 3-litre jug, a 5-litre jug and a tap, measure out exactly 4 litres of water. The jugs have no markings. *(about 10 minutes)*
راهنمایی ۱: Fill the 5-litre jug and pour it into the 3-litre jug. What is left?
راهنمایی ۲: Keep those 2 litres.
پاسخ تشریحی: Fill the 5 and fill the 3 from it (2 litres stay in the 5). Empty the 3 and pour the 2 litres into it. Fill the 5 again and fill the 3 from it (it had room for one litre). 4 litres are left in the 5-litre jug.

The idea: since 3 and 5 are coprime, by filling and emptying, every whole number of litres up to 5 can be made.

### 5.9 Two Glass Balls and 9 Floors

[تمرین]
برچسب: two-balls
نوع: محض، الگوریتم، علوم کامپیوتر
متن: We have two identical glass balls and a 9-storey building. We want to find the highest floor from which a ball can be dropped without breaking. A broken ball can no longer be used. What is the smallest number of drops that finds this floor in the worst case? *(about 15 minutes)*
راهنمایی ۱: If the first ball breaks, the second ball must try the floors one by one from the bottom.
راهنمایی ۲: If we have time for $k$ drops, from which floor should the first ball be dropped?
پاسخ تشریحی: 4 drops. Drop the first ball from floor 4, then 7 and then 9. If it breaks at floor 4, the second ball tries floors 1 to 3; if it breaks at 7, floors 5 and 6; if it breaks at 9, floor 8. In every case at most 4 drops. With 3 drops at most $3+2+1 = 6$ floors are covered, which is fewer than 9.
جواب عددی: 4
برچسب کادر: Number of drops
