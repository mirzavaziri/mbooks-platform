## 4.16 Puzzle 16

::: تمرین
We have a $10\times10$ chessboard from which the north-east and south-west corner squares have been removed. Can you cover it with $2\times1$ rectangles? Why?
--- پاسخ
This cannot be done. Each $2\times1$ rectangle covers one black square and one white square. So if we could cover the shape with such rectangles (assumption for contradiction), the numbers of black and white squares on our chessboard (after removing the two corners) would have to be equal; but the two corners are the same colour, so this is impossible.
:::

## 4.17 Puzzle 17

::: تمرین
We have a set with 5 elements, $A=\{a,b,c,d,e\}$. We choose two-element subsets of this set and write down the sum of the two elements of each subset. The numbers we have written down are
0, 1, 2, 4, 7, 8, 9, 10, 11, 12.
Find the set $A$.
--- پاسخ
Suppose $a<b<c<d<e$. Since the sum of two of the numbers is zero, one of the numbers must be negative. But we cannot have two negative numbers, because if we had two negative numbers (assumption for contradiction), adding them would give a negative number among the 10 given numbers, which is not the case. So $a$ is negative and $b$ is positive, and since we have 0, $a=-b$.

Also, $d$ cannot be 6 or more, because if it were (assumption for contradiction), then $e$ would be 7 or more, so we would have to have 13, which is impossible. So $d$ is 3, 4 or 5. $d$ cannot be 3, because then $e$ would have to be 9, and so $c$ would have to be 2, which makes $b$ equal to 1 and $a$ equal to $-1$, which is impossible. Nor can $d$ be 4, because then $e$ would be 8, $c$ would be 3, $b$ would be 2 and $a$ would be $-2$, which again is impossible.

So $d=5$. Hence $e$ is 7. Now, to make 11 we must take $c$ to be 4, and so $b=3$ and $a=-3$. So our set was $\{-3,3,4,5,7\}$.
:::

## 4.18 Puzzle 18

::: تمرین
$\overline{a679b}$ is a five-digit number that is a multiple of 72. Find $a$ and $b$.
--- پاسخ
For a number to be a multiple of 72, it must be a multiple of both 8 and 9. For it to be a multiple of 8, the number formed by its last 3 digits must be a multiple of 8, and for it to be a multiple of 9, the sum of its digits must be a multiple of 9. So $b$ must be 2 and $a$ must be 3.
:::

## 4.19 Puzzle 19

::: تمرین
Consider the following table.

$$\begin{array}{|c|c|c|c|}\hline 1&4&6&8\\\hline 3&1&2&5\\\hline 4&2&7&1\\\hline 1&2&3&4\\\hline\end{array}$$

At each step you may either double all the numbers in a row or subtract 1 from all the numbers in a column. Can you turn all the numbers into 0?
--- پاسخ
We must not do anything that produces a negative number, because if a negative number appeared (assumption for contradiction), then, given the permitted operations, we could never turn that negative number into zero. We should also try to make all the numbers in a column zero together, because if in some column one number were zero and another were not (assumption for contradiction), then making the non-zero number zero by subtracting 1 from that column would make the other number, which was zero, negative.

Moreover, for the numbers in a column to become zero at the same time, they must all have become equal beforehand. So we should try to make the numbers in a column equal and then reduce that column to zero; after that, no operation on the rows or on the other columns will spoil the column that has been made zero.

To make the numbers of a column zero we can proceed as follows: if the smallest number in that column is 1, we double the row in which that number lies; if the smallest number in the column is not 1, we subtract 1 from the whole column, again and again, until the smallest number is 1. We continue in this way until all the numbers in that column are equal.

For example, for the numbers in this table we can work on the first column like this: first we double the first row and the fourth row. Now the smallest number in the first column is 2. Next we subtract 1 from the column. Again we double the first and fourth rows and subtract 1 from the column. Now we double the first, second and fourth rows, and as a result all the numbers in the column become equal. Now this column can be made zero. Continuing in this way, the whole table becomes zero.

So we can say that every table whose initial entries are natural numbers can be turned into a table of all zeros.
:::

## 4.20 Puzzle 20

::: تمرین
In a maths competition there are questions worth 2, 7 and 8 points. Which scores cannot be obtained in this competition?
--- پاسخ
Clearly any even score can be obtained, since it is enough to get 2-point questions. To obtain odd scores greater than 7 we can use one 7-point question and some 2-point questions. But the scores 1, 3 and 5 cannot be obtained, because the smallest odd score is 7 and there are no negative points.
:::

## 4.21 Puzzle 21

::: تمرین
In a group of 5 people, we have written down the sum of the ages of every 4 of the 5 people, and obtained the following numbers:
124, 128, 130, 136, 142.

How old is the youngest member of the group?
--- پاسخ
Suppose $a<b<c<d<e$. Then when we leave out the youngest person we must get the largest number, when we leave out $b$ we must get the second largest number, and so on up to the last person. Hence we can say

$a+b+c+d=124$

$a+b+c+e=128$

$a+b+d+e=130$

$a+c+d+e=136$

$b+c+d+e=142$.

By subtracting these equations from one another we find that our numbers were $a$, $a+6$, $a+12$, $a+14$, $a+18$. So from the first equation we conclude that $a$ is 23.
:::

## 4.22 Puzzle 22

::: تمرین
We have written the numbers $1, 2, \ldots, n$ on a sheet of paper. Under each number we write the sum of its digits, which gives a new list. We keep doing this until the list produced is the same as the list before it. What is the smallest $n$ for which no repeated list is produced within the first 3 steps?
--- پاسخ
The previous list is repeated when all its numbers are single-digit, because if there were at least one two-digit number among our numbers (assumption for contradiction), then the number 10 would be among them, whose digit sum is 1, and so the list could not be a repeat.

So at the third step we must have the numbers 1 to 9, so that the fourth step produces the same numbers. But the second step must be different from the third, and it must be the smallest case in which this happens. So at the second step we must have the numbers 1 to 10. Therefore at the first step we must have numbers that produce the number 10; that is, the digit sum of one of the numbers must be 10, and it must be the smallest number with this property. This number is 19, so at the first step we must have the numbers 1 to 19.

But for 19 to appear at the first step, the given numbers must include a number whose digit sum is 19, and it must be the smallest number with this property. This number cannot have two digits, because the largest digit sum of a two-digit number is 18, the digit sum of 99. So we must look among the three-digit numbers for the smallest one whose digit sum is 19. This number is 199. Therefore $n=199$.
:::

## 4.23 Puzzle 23

::: تمرین
We write the numbers 1 to 13 on a sheet of paper, and then write the same numbers in a different order underneath. This gives 13 columns, each containing two numbers. We find the difference of the two numbers in each column and multiply the results together. Prove that the final number is always even.
--- پاسخ
If the final number were not even (assumption for contradiction), we must have multiplied odd numbers together; that is, the difference of the two numbers in every column must be odd. For the difference of the two numbers in a column to be odd, one of them must be even and the other odd. That is, under each even number from 1 to 13 we must write an odd number, and under each odd number an even number must be written. Then the numbers of odd and even numbers among 1 to 13 would have to be equal; but we know that among these numbers there are 7 odd numbers and 6 even numbers. So the final number cannot be odd.
:::

## 4.24 Puzzle 24

::: تمرین
Let $P(x)$ be a polynomial with natural-number coefficients. You may name two natural numbers $x$, and we will tell you the value of $P(x)$ for those two values. Can you tell, in this way, which polynomial $P(x)$ is?
--- پاسخ
Suppose we were told that the coefficients of this polynomial are all less than 1000. Then if we substitute 1000 for $x$ and compute the value, the last three digits of the result give the constant term of the polynomial, the next three digits give the coefficient of $x$, the three digits after those give the coefficient of $x^2$, and so on, each further group of three digits giving the next coefficient. This is because by substituting 1000 for $x$ we have in effect written down a number in base 1000 whose digits are exactly the coefficients of the polynomial; and since we know the coefficients are less than 1000, they can be treated as base-1000 digits, and these digits cannot be confused with one another.

But 1000 plays no special role in this problem; we could say the same with any power of 10. So we first substitute 1 for $x$, to see which power of 10 the coefficients of the polynomial are smaller than, and then proceed as above, so that we know how many digits at a time to take from the right, and find the coefficients.
:::

## 4.25 Puzzle 25

::: تمرین
The points on the circumference of a circle are coloured with two colours, blue and red. Can we say that there must be three points of the same colour on the circumference that are the vertices of an equilateral triangle? What about a right-angled triangle? What about an isosceles triangle?
--- پاسخ
We can colour the points on the circumference so that no single-coloured equilateral triangle appears. To do this, it is enough to colour the upper semicircle red and the lower semicircle blue, and to colour one of the two boundary points between blue and red (which lie opposite each other at the two ends of the horizontal diameter) blue and the other red. Then no single-coloured equilateral triangle will appear, because if we were to have a single-coloured equilateral triangle (assumption for contradiction), all three of its vertices would have to lie in one semicircle, and then one of its angles would be less than 60 degrees, which is impossible. To answer the question about the right-angled triangle we can consider the same colouring and conclude that we can colour so that no single-coloured right-angled triangle arises.

As for the isosceles triangle, however we colour the points on the circumference, a single-coloured isosceles triangle will certainly appear. To prove this, it is enough to consider just 5 equally spaced points around the circle and try to colour these 5 points. If no isosceles triangle has appeared (assumption for contradiction), no three neighbouring points may have the same colour, and the point opposite two neighbouring points of the same colour may not have their colour either, which is impossible.
:::

## 4.26 Puzzle 26

::: تمرین
We write the number 1392. At each step we compute the sum of the last four digits of the number we have written, and append the units digit of that sum to the right of the number. In this way we obtain the sequence

13925951051…

Does the block 1434 ever appear?
--- پاسخ
Following the rule for writing the next digits, we notice that from the fourth digit onwards the digits repeat in the pattern even, odd, odd, odd, odd, because the sum of three odd numbers and one even number is odd, and the sum of four odd numbers is even. Therefore 1434 cannot appear, because in this number we have two even digits separated by just one digit.
:::

## 4.27 Puzzle 27

::: تمرین
We want to put + signs between the digits of 987654321 so that the resulting sum is 99 (you may put a + sign in some of the places, of your choice). In how many ways can this be done?
--- پاسخ
We must put a + sign between 9 and 8, because if we did not (assumption for contradiction), the number 98 would appear and it would be impossible to get 99 by adding it to the other numbers. For the same reason we must also put a + between 8 and 7. The same reason shows that a + sign is needed between 7 and 6 as well. But for 6 and 5 there are two cases. The first case is that we put no sign between these two digits. Then we have the number 65 and the numbers 9, 8 and 7, which so far give a sum of 89, and we must make 10 with the remaining four digits, which gives the expression

9 + 8 + 7 + 65 + 4 + 3 + 2 + 1.

The second case is that we also put a + sign between 6 and 5. Then either we take 54, which leads nowhere, or we must put a + sign between 5 and 4 as well. In that case we arrive at the solution

9 + 8 + 7 + 6 + 5 + 43 + 21.
:::

## 4.28 Puzzle 28

::: تمرین
We have two sand timers, one of which measures 4 minutes and the other 5 minutes. Can you measure 6 minutes with these two sand timers? What about 3 minutes?
--- پاسخ
We start both timers at the same time. When the 4-minute timer runs out, we start timing. One minute later the 5-minute timer runs out. At that moment we turn it over, and so, when it runs out again, we have measured 6 minutes.

For 3 minutes we start both timers. When the 4-minute timer runs out we turn it over. When the 5-minute timer runs out we start timing, and when the 4-minute timer runs out, 3 minutes have been measured.
:::

## 4.29 Puzzle 29

::: تمرین
Find an 8-digit number that is equal to the sum of its digits raised to the power 6.
--- پاسخ
The number $14^6$ has 7 digits and the number $22^6$ has 9 digits. So the answer must be one of the numbers 15, 16, 17, 18, 19, 20 or 21 raised to the power 6. Trying them, we see that the answer is $18^6$, whose digit sum is 18.
:::

## 4.30 Puzzle 30

::: تمرین
Prove that the set of prime numbers is infinite.
--- پاسخ
Suppose the set of prime numbers is finite (assumption for contradiction), and that $p_1, \ldots, p_n$ are all the prime numbers. Consider the number $a=p_1\cdots p_n+1$. This number cannot be prime, because it is larger than all the $p_i$. Therefore $a$ has a prime divisor, say $p$. But $p$ must be one of the primes $p_1, \ldots, p_n$. Suppose $p=p_j$. Then, since $p_j$ divides $a$ and divides $p_1\cdots p_n$, $p_j$ must divide 1, which is impossible.
:::
