# Chapter 3 · To Be or Not to Be; That Is the Question

## c3-04 | 3.4 | Balls and Boxes

::: quote c3-04-000 {"image": "local:bacon.jpg"}
+++ years
c. 1219–1292
+++ text
Half of science is asking the right questions.
+++ author
Roger Bacon
+++ source
attributed
:::

::: paragraph c3-04-001
+++ text
In this section we examine eight important questions in combinatorics. These eight questions are stated in much the same way, and many very important problems of combinatorics turn into one of them. So perhaps one can say that these eight questions have a special importance among counting problems.
+++ voice
Eight questions about balls and boxes, and why they matter so much
:::

::: paragraph c3-04-002
+++ text
All eight questions are stated in terms of putting a number of balls into a number of boxes. One of these problems gives rise to a new problem, and so one can say that our main aim, in this section and the next, is to answer these *nine* important counting problems.
:::

::: paragraph c3-04-003
+++ text
Suppose that we have $r$ balls and $n$ boxes, and that we want to put these balls into the boxes. The balls and the boxes may be distinct or identical. Then the following four cases arise:

- we have $r$ distinct balls and $n$ distinct boxes;
- we have $r$ distinct balls and $n$ identical boxes;
- we have $r$ identical balls and $n$ distinct boxes;
- we have $r$ identical balls and $n$ identical boxes.

Now two groups of problems can be posed. In the first four problems we add the condition that the boxes must not be left empty, and in the second four we may have empty boxes as well.
:::

::: paragraph c3-04-004
+++ text
To make these eight problems clear, allow us to examine them for $r=8$ and $n=4$. For each case we give three arrangements as examples (in all four cases, the boxes must not be empty).

- **Distinct balls, distinct boxes.** We denote the balls by the numbers $1$ to $8$ and the boxes by $B_1$ to $B_4$. Three examples:
$$\begin{aligned}&B_1=\{1,2,4\},\ B_2=\{3,8\},\ B_3=\{5,7\},\ B_4=\{6\};\\&B_1=\{5,6,7,8\},\ B_2=\{1\},\ B_3=\{3\},\ B_4=\{2,4\};\\&B_1=\{1\},\ B_2=\{5,6,7,8\},\ B_3=\{3\},\ B_4=\{2,4\}.\end{aligned}$$
Note that the second and the third examples are regarded as *different*.
- **Distinct balls, identical boxes.** Three examples:
$$\{1,2,4\},\{3,8\},\{5,7\},\{6\};\qquad \{5,6,7,8\},\{1\},\{3\},\{2,4\};\qquad \{1,3\},\{2,6,7,8\},\{4\},\{5\}.$$
We have not numbered the boxes, and so the order in which the sets are written does not matter.
- **Identical balls, distinct boxes.** Only the number of balls in each box matters: $8=3+2+1+2$, $8=2+3+1+2$ and $8=2+2+2+2$. The order in which the numbers are written matters, because the boxes have been numbered; so the first two examples are *different*.
- **Identical balls, identical boxes.** Three examples: $8=3+2+2+1$, $8=3+3+1+1$ and $8=2+2+2+2$. This time the order in which the numbers are written does not matter.
:::

::: aside c3-04-005
+++ body
For each of the questions, find out what the possible examples look like if we are to put at least two balls in each box.
:::

::: paragraph c3-04-006
+++ text
With these explanations we can settle the answers to the first four questions, in the form that will come in the next four theorems.
:::

::: theorem c3-04-007 {"label": "bb1"}
+++ body
Suppose that we have $r$ distinct balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is
$$\sum_{k=0}^n(-1)^k\binom nk(n-k)^r,$$
which is the number of onto functions from a set with $r$ elements to a set with $n$ elements.
:::

::: proof c3-04-008 {"of": "thm-bb1"}
+++ body
Each way of putting the balls into the boxes corresponds to a function from the set of balls to the set of boxes, because in putting the balls into the boxes we are really settling into which box ball number $i$ must go. Of course such a function will not necessarily be one-to-one, since several balls may go into one box. On the other hand, since no box is to be left empty, the function in question must be onto. Now the result follows from @thm-surjections.
:::

::: aside c3-04-009
+++ body
We saw earlier that for the number of derangements there is both a recurrence relation and an explicit one. Can you find a recurrence relation for the number of onto functions?
:::

::: theorem c3-04-010 {"label": "bb2"}
+++ body
Suppose that we have $r$ distinct balls and $n$ identical boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is
$$\frac1{n!}\sum_{k=0}^n(-1)^k\binom nk(n-k)^r.$$
:::

::: proof c3-04-011 {"of": "thm-bb2"}
+++ body
Since the boxes are regarded as identical and no box is empty, the boxes are told apart by their contents, and each arrangement in the case of identical boxes results from exactly $n!$ arrangements in the case of distinct boxes (as many as there are ways of labelling the boxes). So the number we want is $\frac1{n!}$ times the previous number.
:::

::: paragraph c3-04-012
+++ text
Putting $r$ distinct balls into $n$ identical boxes can be seen as the same problem as *partitioning* a set with $r$ elements into a union of $n$ sets, and since the boxes must not be empty, one can say that the number we want is the number of partitions of a set with $r$ elements into a union of $n$ *nonempty* sets. This may be some justification for the following definition.
:::

::: definition c3-04-013 {"label": "stirling2"}
+++ body
Let $r$ and $n$ be natural numbers. We denote the number of partitions of a set with $r$ elements into a union of $n$ nonempty sets by ${r\brace n}$, and we read it "$r$ subset $n$". We call these numbers the [Stirling numbers of the second kind]{.gls key=stirling2}.
:::

::: aside c3-04-014
+++ body
Don't be in such a hurry! We shall soon define the Stirling numbers of the first kind too.
:::

::: paragraph c3-04-015
+++ text
By what we proved in the above theorem, we have
$${r\brace n}=\frac1{n!}\sum_{k=0}^n(-1)^k\binom nk(n-k)^r.$$
Later on we shall give a recurrence relation for determining the Stirling numbers of the second kind.
:::

::: theorem c3-04-016 {"label": "bb3"}
+++ body
Suppose that we have $r$ identical balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is $\binom{r-1}{n-1}$.
:::

::: proof c3-04-017 {"of": "thm-bb3"}
+++ body
If we denote the boxes by $B_1$ to $B_n$, and the number of balls in box $B_j$ is $x_j$, then the number we want is the number of solutions of the equation $r=x_1+\cdots+x_n$ in natural numbers. But by @thm-natural this number is $\binom{r-1}{n-1}$.
:::

::: aside c3-04-018
+++ body
If the number of boxes may be anything from one to $n$, how many cases are there? Doesn't this problem look familiar to you? (See @thm-compositions.)
:::

::: paragraph c3-04-019
+++ text
Before we set about solving the fourth question, allow us to examine it with a numerical example. This time, for $r=8$ and $n=4$, we find *all* the possible arrangements.
:::

::: example c3-04-020 {"label": "pi84"}
+++ body
We want to put $8$ identical balls into $4$ identical boxes so that no box is empty. List all the possible cases.
+++ sol
To be sure that no box is left empty, we first put one ball into each box. Now we must put the four remaining balls into *at most* four boxes. We note that after one ball has been put into each box, the boxes are still identical. These four remaining balls can be put into *exactly* $1$ box **or** $2$ boxes **or** $3$ boxes **or** $4$ boxes.

- If we put all $4$ balls into $1$ box, we arrive at the case $8=5+1+1+1$. It makes no difference which of the boxes has the $5$ balls.
- If we put the $4$ balls into exactly $2$ boxes: $8=4+2+1+1$ and $8=3+3+1+1$.
- If we put the $4$ balls into exactly $3$ boxes, we must first put one ball into each of the $3$ boxes and then put the fourth ball into one of those three boxes: $8=3+2+2+1$.
- And finally, if we put the $4$ balls into $4$ boxes: $8=2+2+2+2$.

So there are $5$ possible ways of putting the balls into the boxes.
:::

::: aside c3-04-021
+++ body
And what if, for $r$ balls and $n$ boxes, we are to put *at most* $k$ balls into each box?
:::

::: paragraph c3-04-022
+++ text
If we denote the number of ways of putting $r$ identical balls into $n$ identical boxes (with no box empty) by $\Pi(r,n)$, then from what was said in the above example we see that
$$\Pi(8,4)=\Pi(4,1)+\Pi(4,2)+\Pi(4,3)+\Pi(4,4),$$
because at first we must put one ball into each box, and after that we must put the $4$ remaining balls into $1$ **or** $2$ **or** $3$ **or** $4$ boxes. So the following general result can be proved.
:::

::: theorem c3-04-023 {"label": "partition-rec"}
+++ body
Suppose that we have $r$ identical balls and $n$ identical boxes, and let $\Pi(r,n)$ be the number of possible ways of putting these balls into the boxes so that no box is empty. Then for $r\geqslant n\geqslant1$
$$\Pi(r,n)=\sum_{k=0}^n\Pi(r-n,k),$$
where $\Pi(r,n)=0$ for $n>r$, $\Pi(0,0)=1$ and $\Pi(r,0)=0$ for $r\geqslant1$.
:::

::: aside c3-04-024
+++ body
To see why we have let $k=0$ into this sum as well, examine the case $r=n$.
:::

::: proof c3-04-025 {"of": "thm-partition-rec"}
+++ body
First we put one ball into each box, and then we put the $r-n$ remaining balls into exactly $0$ **or** $1$ **or** $\ldots$ **or** $n$ boxes (the other boxes have just that one ball). We note that if $r=n$, then after one ball has been put into each box no ball remains, and the $0$ remaining balls can be put into $0$ boxes in $1$ way.
:::

::: example c3-04-026 {"label": "pi103"}
+++ body
Find the value of $\Pi(10,3)$.
+++ sol
We have
$$\begin{aligned}\Pi(10,3)&=\Pi(7,1)+\Pi(7,2)+\Pi(7,3)=1+\bigl[\Pi(5,1)+\Pi(5,2)\bigr]+\bigl[\Pi(4,1)+\Pi(4,2)+\Pi(4,3)\bigr]\\
&=1+\bigl[1+\Pi(3,1)+\Pi(3,2)\bigr]+\bigl[1+\Pi(2,1)+\Pi(2,2)+\Pi(1,1)\bigr]\\
&=1+[1+1+1]+[1+1+1+1]=8.\end{aligned}$$
These eight cases are $8+1+1$, $7+2+1$, $6+3+1$, $6+2+2$, $5+4+1$, $5+3+2$, $4+4+2$ and $4+3+3$.
:::

::: paragraph c3-04-027
+++ text
Since $\Pi(r,n)$ is the number of different ways of writing $r$ as a sum of exactly $n$ natural numbers, where the order of writing does not matter, we have the following definition.
:::

::: definition c3-04-028 {"label": "integer-partition"}
+++ body
Let $r$ and $n$ be natural numbers. Then we call $\Pi(r,n)$ the number of [unordered partitions]{.gls key=integer-partition} of the number $r$ into $n$ numbers.
:::

::: paragraph c3-04-029
+++ text
Now that we have found the answers to the first four questions, we can easily obtain the answers to the second four as well. This time the boxes may be empty.
:::

::: theorem c3-04-030 {"label": "bb5"}
+++ body
Suppose that we have $r$ distinct balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes is $n^r$, which is the number of functions from a set with $r$ elements to a set with $n$ elements.
:::

::: proof c3-04-031 {"of": "thm-bb5"}
+++ body
Each way of putting the balls into the boxes corresponds to a function from the set of balls to the set of boxes. By @thm-functions we know that this number is $n^r$.
:::

::: theorem c3-04-032 {"label": "bb6"}
+++ body
Suppose that we have $r$ distinct balls and $n$ identical boxes. The number of ways in which these balls can be put into the boxes is
$$\sum_{k=1}^n{r\brace k}.$$
:::

::: proof c3-04-033 {"of": "thm-bb6"}
+++ body
Since the boxes may be empty, the number we want is the number of ways in which $r$ distinct balls can be put into *exactly* $1$ **or** $2$ **or** $\ldots$ **or** $n$ identical nonempty boxes. By @thm-bb2 the number of ways of putting $r$ distinct balls into $k$ identical nonempty boxes is ${r\brace k}$, and so the result holds by the rule of sum.
:::

::: theorem c3-04-034 {"label": "bb7"}
+++ body
Suppose that we have $r$ identical balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes is $\binom{r+n-1}r$.
:::

::: aside c3-04-035
+++ body
And what if we have set an upper bound on the number of balls in each box? (By the principle of inclusion and exclusion! See the exercises.)
:::

::: proof c3-04-036 {"of": "thm-bb7"}
+++ body
If the number of balls in box $B_j$ is $x_j$, then the number we want is the number of solutions of the equation $r=x_1+\cdots+x_n$ in whole numbers. But by @thm-arith this number is $\binom{r+n-1}r$.
:::

::: theorem c3-04-037 {"label": "bb8"}
+++ body
Suppose that we have $r$ identical balls and $n$ identical boxes. The number of possible ways of putting these balls into the boxes is $\Pi(r+n,n)$.
:::

::: proof c3-04-038 {"of": "thm-bb8"}
+++ body
For the time being we add $n$ new balls to the balls, and we put the $r+n$ balls into the boxes so that no box is left empty. Now if we take one ball out of each box, we have in effect set aside the $n$ new balls that we had added for the time being, and in this way an empty box, or several, may come about. This makes a one-to-one correspondence between the two kinds of arrangement (to go back, put one ball into each box). But the number of ways in which $r+n$ balls can be put into $n$ identical boxes so that no box is empty is $\Pi(r+n,n)$.
:::

::: aside c3-04-039
+++ body
Go through this proof for $r=8$ and $n=3$.
:::

::: paragraph c3-04-040
+++ text
The above results on these eight questions can be summed up in the following table. (The numbers in square brackets are the answers for $r=8$ balls and $n=4$ boxes.)

| | no box is empty | boxes may be empty |
|:--|:--:|:--:|
| distinct balls, distinct boxes | $n!{r\brace n}$<br>[$40824$] | $n^r$<br>[$65536$] |
| distinct balls, identical boxes | ${r\brace n}$<br>[$1701$] | $\sum_{k=1}^n{r\brace k}$<br>[$2795$] |
| identical balls, distinct boxes | $\binom{r-1}{n-1}$<br>[$35$] | $\binom{r+n-1}r$<br>[$165$] |
| identical balls, identical boxes | $\Pi(r,n)$<br>[$5$] | $\Pi(r+n,n)$<br>[$15$] |

Don't forget that we have not yet defined the Stirling numbers of the first kind. We turn to this matter in the next section.
:::

::: code c3-04-041 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import comb, factorial

r, n = 6, 3                                     # r balls and n boxes

def canon(f, balls_same, boxes_same):           # an arrangement with whatever is identical made to look the same
    boxes = [tuple(i for i in range(r) if f[i] == b) for b in range(n)]
    if balls_same: boxes = [len(B) for B in boxes]
    return tuple(sorted(boxes)) if boxes_same else tuple(boxes)

for balls_same in (False, True):
    for boxes_same in (False, True):
        for empty_ok in (False, True):
            seen = {canon(f, balls_same, boxes_same) for f in product(range(n), repeat=r)
                    if empty_ok or len(set(f)) == n}
            print("balls", "same" if balls_same else "distinct", "| boxes", "same" if boxes_same else "distinct",
                  "| empty ok" if empty_ok else "| no empty", "->", len(seen))
:::

::: lab c3-04-042
+++ title
The Eight Questions
+++ body
Choose $r$ and $n$. The lab fills in the above table for your numbers, and for small numbers it also counts every cell by really building all the arrangements. Below the table, a few of the partitions of $r$ into $n$ numbers are written out.
:::

## c3-05 | 3.5 | The Ninth Problem

::: paragraph c3-05-000
+++ text
Now the time has come to introduce the ninth problem. This problem is like the second of the eight questions above:

*In how many ways can* $r$ *distinct balls be put into* $n$ *identical boxes so that no box is empty and the balls inside each box are arranged round a circle?*
:::

::: person c3-05-001
+++ name
James Stirling
+++ latin
James Stirling
+++ years
1692–1770
+++ bio
A Scottish mathematician. Stirling is famous not only for the Stirling numbers of the first and second kinds but also for *his formula*. This formula says that for large $n$ the value of $\bigl(\frac ne\bigr)^n\sqrt{2\pi n}$ is an approximation to $n!$; for example, for $n=10$ its error is less than one per cent.
:::

::: paragraph c3-05-002
+++ text
Allow us to examine a special case as an example.
:::

::: example c3-05-003 {"label": "cycles42"}
+++ body
Write down all the possible ways of putting $4$ distinct balls into $2$ identical boxes so that no box is empty and the balls in each box are arranged round a circle.
+++ sol
We denote the balls by $1$ to $4$, and to show the balls inside a box round a circle we use the notation with brackets that was explained for permutations in Chapter 2. For example, $(1~2~4)$ means that the three balls with numbers $1$, $2$ and $4$ are arranged round a circle in this order, clockwise. In this way the possible cases are:
$$\begin{aligned}&(1)(2~3~4),\quad (2)(1~3~4),\quad (3)(1~2~4),\quad (4)(1~2~3),\\
&(1)(2~4~3),\quad (2)(1~4~3),\quad (3)(1~4~2),\quad (4)(1~3~2),\\
&(1~2)(3~4),\quad (1~3)(2~4),\quad (1~4)(2~3).\end{aligned}$$
So we have $11$ cases. You may have noticed that these are just the permutations of $\{1,2,3,4\}$ which have exactly two cycles in their cycle notation (counting the one-element cycles too)!
:::

::: paragraph c3-05-004
+++ text
First of all, allow us to settle on a notation for the answer to this question.
:::

::: definition c3-05-005 {"label": "stirling1"}
+++ body
Let $r$ and $n$ be natural numbers. We denote the number of partitions of a set with $r$ elements into a union of $n$ nonempty cycles by ${r\brack n}$, and we read it "$r$ cycle $n$". We call these numbers the [Stirling numbers of the first kind]{.gls key=stirling1}. In other words, ${r\brack n}$ is the number of permutations of $r$ numbers that have exactly $n$ cycles.
:::

::: paragraph c3-05-006
+++ text
To determine the value of ${r\brack n}$ we use a recurrence. As we saw earlier, the following two identities can be proved by a simple combinatorial argument:
$$P(r,n)=nP(r-1,n-1)+P(r-1,n),\qquad \binom rn=\binom{r-1}{n-1}+\binom{r-1}n.$$
In a similar way, recurrence relations can be proved that determine ${r\brace n}$ and ${r\brack n}$.
:::

::: theorem c3-05-007 {"label": "stirling2-rec"}
+++ body
Let $r$ and $n$ be natural numbers greater than or equal to $2$. Then
$${r\brace n}={r-1\brace n-1}+n{r-1\brace n}.$$
:::

::: proof c3-05-008 {"of": "thm-stirling2-rec"}
+++ body
We want to put $r$ distinct balls into $n$ identical boxes so that no box is empty. This can be done in ${r\brace n}$ ways. Consider ball number $1$. **Either** this ball has come into a box all alone **or** there is another ball, too, in the box that contains this one. If this ball has come into a box all alone, we must put the rest of the balls into the rest of the boxes so that no box is empty. This can be done in ${r-1\brace n-1}$ ways. And if this ball is not alone in a box, then we must put the rest of the balls into all the boxes (in ${r-1\brace n}$ ways) **and** then put this ball into one of the boxes (in $n$ ways, since by now the boxes are told apart by their contents).
:::

::: aside c3-05-009
+++ body
If, of these $r$ balls, $s$ are distinct and $t$ are identical, how many cases arise?
:::

::: theorem c3-05-010 {"label": "stirling1-rec"}
+++ body
Let $r$ and $n$ be natural numbers greater than or equal to $2$. Then
$${r\brack n}={r-1\brack n-1}+(r-1){r-1\brack n}.$$
:::

::: proof c3-05-011 {"of": "thm-stirling1-rec"}
+++ body
We want to put $r$ distinct balls into $n$ identical boxes so that no box is empty and the balls inside each box are arranged round a circle. This can be done in ${r\brack n}$ ways. Consider ball number $1$. **Either** this ball has come into a box all alone (in ${r-1\brack n-1}$ ways for the rest) **or** there is another ball, too, in the box that contains this one. In the second case we must arrange the rest of the balls round circles in all the boxes (in ${r-1\brack n}$ ways) **and** then place this ball immediately after one of the balls $2$ to $r$, going clockwise (in $r-1$ ways).
:::

::: aside c3-05-012
+++ body
If we are to have at least two balls in each box, how many cases are there? (For arbitrary $n$, this is just the question of the derangements with $n$ cycles; see the exercises of Section 2.5.)
:::

::: paragraph c3-05-013
+++ text
As we saw earlier, the recurrence relation for the $\binom rn$ gives rise to Khayyam's triangle. If we use this same process to build similar triangles by means of other recurrence relations, we can obtain the $P(r,n)$, the ${r\brace n}$ and the ${r\brack n}$. Rows $r=1$ to $6$ of the last two triangles are as follows (the $n$th number of the $r$th row, $1\leqslant n\leqslant r$):

| $r$ | ${r\brace n}$ | ${r\brack n}$ |
|:-:|:--|:--|
| 1 | 1 | 1 |
| 2 | 1, 1 | 1, 1 |
| 3 | 1, 3, 1 | 2, 3, 1 |
| 4 | 1, 7, 6, 1 | 6, 11, 6, 1 |
| 5 | 1, 15, 25, 10, 1 | 24, 50, 35, 10, 1 |
| 6 | 1, 31, 90, 65, 15, 1 | 120, 274, 225, 85, 15, 1 |

To obtain the $n$th number in the $r$th row of the first triangle, we must add the $(n-1)$th number in the $(r-1)$th row to $n$ times the $n$th number in the $(r-1)$th row, and in the second triangle to $r-1$ times it.
:::

::: paragraph c3-05-014
+++ text
With these numbers before us, we can guess some of the values of the ${r\brace n}$. For example, look at the second column: $1, 3, 7, 15, 31$.
:::

::: theorem c3-05-015 {"label": "s2-2"}
+++ body
For every natural number $r\geqslant2$,
$${r\brace 2}=2^{r-1}-1.$$
:::

::: proof c3-05-016 {"of": "thm-s2-2"}
+++ body
We prove the claim by induction on $r$. For $r=2$ the claim holds trivially. Suppose that the claim holds for $r-1$. By @thm-stirling2-rec we have
$${r\brace 2}={r-1\brace 1}+2{r-1\brace 2}=1+2(2^{r-2}-1)=2^{r-1}-1.$$
:::

::: aside c3-05-017
+++ body
Can you determine the value of ${r\brace 3}$ explicitly?
:::

::: paragraph c3-05-018
+++ text
But there is another way, too, of proving this result.
:::

::: proof c3-05-019 {"of": "thm-s2-2"}
+++ heading
Second proof
+++ body
We want to partition the set $X=\{1,\ldots,r\}$ into two nonempty sets. First we choose a nonempty proper subset $A$ (in $2^r-2$ ways, since $A$ must be neither empty nor $X$ itself), and then we partition $X$ as $A\cup A^c$, where $A^c$ is the complement of $A$. Now since the order in which the subsets are written in a partition does not matter (in other words, since the boxes are identical), each partition has been counted twice ($A$ and $A^c$); that is, the number we want is $\frac{2^r-2}2=2^{r-1}-1$.
:::

::: theorem c3-05-020 {"label": "s2-r1"}
+++ body
Let $r$ be a natural number greater than $1$. Then
$${r\brace r-1}=\binom r2.$$
:::

::: proof c3-05-021 {"of": "thm-s2-r1"}
+++ body
We prove the claim by induction on $r$. For $r=2$ the claim holds trivially. Suppose that the claim holds for $r-1$. By @thm-stirling2-rec we have
$${r\brace r-1}={r-1\brace r-2}+(r-1){r-1\brace r-1}=\binom{r-1}2+r-1=\binom r2.$$
:::

::: proof c3-05-022 {"of": "thm-s2-r1"}
+++ heading
Second proof
+++ body
We want to put $r$ distinct balls into $r-1$ identical boxes so that no box is empty. So one of the boxes has two balls and each of the other boxes has one ball. Therefore it is enough to choose the two balls that are together in one box (in $\binom r2$ ways) and to put each of the remaining balls into a box of its own.
:::

::: aside c3-05-023
+++ body
What is ${r\brace r-2}$ equal to? (The answer is in the exercises.)
:::

::: paragraph c3-05-024
+++ text
From the numbers of the second triangle the following three results can be guessed.
:::

::: theorem c3-05-025 {"label": "s1-rr"}
+++ body
Let $r$ be a natural number. Then ${r\brack r}=1$.
:::

::: proof c3-05-026 {"of": "thm-s1-rr"}
+++ body
We want to put $r$ balls into $r$ boxes so that no box is empty. So one ball goes into each box, and as a result it makes no difference whether or not the balls inside a box are arranged round a circle. Hence ${r\brack r}={r\brace r}=1$.
:::

::: theorem c3-05-027 {"label": "s1-r1"}
+++ body
Let $r$ be a natural number. Then ${r\brack 1}=(r-1)!$.
:::

::: proof c3-05-028 {"of": "thm-s1-r1"}
+++ body
We want to arrange $r$ distinct balls round a circle in one box. By @exm-circle this can be done in $(r-1)!$ ways.
:::

::: aside c3-05-029
+++ body
Determine the value of ${r\brack 2}$ explicitly.
:::

::: theorem c3-05-030 {"label": "s1-rr1"}
+++ body
Let $r\geqslant2$ be a natural number. Then
$${r\brack r-1}={r\brace r-1}=\binom r2.$$
:::

::: proof c3-05-031 {"of": "thm-s1-rr1"}
+++ body
We want to put $r$ distinct balls into $r-1$ identical boxes. So one of the boxes contains $2$ balls and each of the others has one ball. In the boxes that contain one ball it makes no difference whether or not the ball inside the box is placed round a circle. On the other hand, by the previous theorem, $2$ balls can be put round a circle in only ${2\brack 1}=1$ way. Therefore ${r\brack r-1}$ is just ${r\brace r-1}$, whose value, as we saw earlier, is $\binom r2$.
:::

::: aside c3-05-032
+++ body
Prove this result by induction.
:::

::: paragraph c3-05-033
+++ text
The Stirling numbers turn up in many counting problems, and, just as with the binomial coefficients, a variety of identities can be proved about them. Here we mention a few of them. Before that, allow us to look at a simple definition together.
:::

::: definition c3-05-034 {"label": "factorial-power"}
+++ body
Let $r$ be a natural number. We call the polynomial $x(x-1)\cdots(x-(r-1))$ the [falling factorial power]{.gls key=falling-factorial} of the variable $x$ and denote it by $x^{\underline r}$. We also call $x(x+1)\cdots(x+(r-1))$ the *rising factorial power* of the variable $x$ and denote it by $x^{\overline r}$.
:::

::: paragraph c3-05-035
+++ text
Note that for a natural number $x=n$ we have $n^{\underline r}=P(n,r)$. The notation $x^{\underline r}$ was made popular by Donald Knuth; in other books the notations $(x)_r$ and $x^{(r)}$ are also seen.
:::

::: example c3-05-036 {"label": "factorial-powers"}
+++ body
Write down the first six falling and rising factorial powers of the variable $x$.
+++ sol
For the falling factorial powers we have
$$\begin{aligned}x^{\underline 1}&=x,\qquad x^{\underline 2}=x^2-x,\qquad x^{\underline 3}=x^3-3x^2+2x,\qquad x^{\underline 4}=x^4-6x^3+11x^2-6x,\\
x^{\underline 5}&=x^5-10x^4+35x^3-50x^2+24x,\\
x^{\underline 6}&=x^6-15x^5+85x^4-225x^3+274x^2-120x.\end{aligned}$$
Likewise, for the rising factorial powers we have
$$\begin{aligned}x^{\overline 1}&=x,\qquad x^{\overline 2}=x^2+x,\qquad x^{\overline 3}=x^3+3x^2+2x,\qquad x^{\overline 4}=x^4+6x^3+11x^2+6x,\\
x^{\overline 5}&=x^5+10x^4+35x^3+50x^2+24x,\\
x^{\overline 6}&=x^6+15x^5+85x^4+225x^3+274x^2+120x.\end{aligned}$$
:::

::: aside c3-05-037
+++ body
Before you read on, try to guess a result! (Compare the coefficients with the second triangle.)
:::

::: paragraph c3-05-038
+++ text
The results you have guessed are perfectly right! We prove them this very moment.
:::

::: theorem c3-05-039 {"label": "neg-power"}
+++ body
Let $r$ be a natural number. Then
$$(-x)^{\underline r}=(-1)^rx^{\overline r},\qquad (-x)^{\overline r}=(-1)^rx^{\underline r}.$$
:::

::: proof c3-05-040 {"of": "thm-neg-power"}
+++ body
We have
$$(-x)^{\underline r}=(-x)(-x-1)\cdots(-x-(r-1))=(-1)^rx(x+1)\cdots(x+(r-1))=(-1)^rx^{\overline r}.$$
The second equality is obtained in just the same way (or by putting $-x$ in place of $x$ in the first equality).
:::

::: theorem c3-05-041 {"label": "rising"}
+++ body
Let $r$ be a natural number. Then
$$x^{\overline r}=\sum_{k=1}^r{r\brack k}x^k,\qquad x^{\underline r}=\sum_{k=1}^r(-1)^{r-k}{r\brack k}x^k.$$
:::

::: proof c3-05-042 {"of": "thm-rising"}
+++ body
It is enough to prove the first claim; the second follows on putting $-x$ in place of $x$ and using the previous theorem. We proceed by induction on $r$. Clearly the claim holds for $r=1$. Suppose that the claim holds for $r-1$. We have
$$\begin{aligned}x^{\overline r}&=x^{\overline{r-1}}\bigl(x+(r-1)\bigr)=\sum_{k=1}^{r-1}{r-1\brack k}x^{k+1}+\sum_{k=1}^{r-1}(r-1){r-1\brack k}x^k\\
&=\sum_{k=2}^{r}{r-1\brack k-1}x^k+\sum_{k=1}^{r-1}(r-1){r-1\brack k}x^k=\sum_{k=1}^r\Bigl({r-1\brack k-1}+(r-1){r-1\brack k}\Bigr)x^k=\sum_{k=1}^r{r\brack k}x^k,\end{aligned}$$
where we have agreed that ${r-1\brack 0}={r-1\brack r}=0$, and in the last equality we have used @thm-stirling1-rec (for $k=1$ and $k=r$ the two sides are $(r-1)!$ and $1$ respectively).
:::

::: aside c3-05-043
+++ body
There must be another way, so that one can escape from this long proof. Do you know a combinatorial trick for proving this result?
+++ more_label
A combinatorial proof
+++ more
For a natural number $x=n$, consider the permutations of $\{1,\ldots,r\}$ in which each cycle has been painted in one of $n$ colours. Their number is $\sum_k{r\brack k}n^k$. On the other hand, such a permutation can be built by adding the numbers $1$, $2$, $\ldots$, $r$ one at a time: the number $i$ **either** starts a new cycle in one of the $n$ colours **or** sits immediately after one of the $i-1$ earlier numbers in its cycle; so it has $n+i-1$ choices, and the total number is $n(n+1)\cdots(n+r-1)=n^{\overline r}$. Two polynomials that are equal at infinitely many points are equal.
:::

::: paragraph c3-05-044
+++ text
The question arises what part the Stirling numbers of the second kind play in all this. See the following example.
:::

::: example c3-05-045 {"label": "powers-falling"}
+++ body
Write the first six ordinary powers of the variable $x$ in terms of its falling factorial powers.
+++ sol
We have $x=x^{\underline 1}$, $x^2=x^{\underline 2}+x=x^{\underline 2}+x^{\underline 1}$ and
$$\begin{aligned}x^3&=x^{\underline 3}+3x^2-2x=x^{\underline 3}+3(x^{\underline 2}+x^{\underline 1})-2x^{\underline 1}=x^{\underline 3}+3x^{\underline 2}+x^{\underline 1},\\
x^4&=x^{\underline 4}+6x^3-11x^2+6x=x^{\underline 4}+6x^{\underline 3}+7x^{\underline 2}+x^{\underline 1},\\
x^5&=x^{\underline 5}+10x^{\underline 4}+25x^{\underline 3}+15x^{\underline 2}+x^{\underline 1},\\
x^6&=x^{\underline 6}+15x^{\underline 5}+65x^{\underline 4}+90x^{\underline 3}+31x^{\underline 2}+x^{\underline 1}.\end{aligned}$$
(In each line we have replaced the lower powers from the previous lines.)
:::

::: aside c3-05-046
+++ body
The examples we give are there so that you can guess the results that come after them. Be sure to do so.
:::

::: paragraph c3-05-047
+++ text
Right again! See the next result.
:::

::: theorem c3-05-048 {"label": "stir"}
+++ body
Let $r$ be a natural number. Then
$$x^r=\sum_{k=1}^r{r\brace k}x^{\underline k}.$$
:::

::: proof c3-05-049 {"of": "thm-stir"}
+++ body
We proceed by induction on $r$. Clearly the claim holds for $r=1$. Suppose that the claim holds for $r-1$. We have $x^{\underline k}(x-k)=x^{\underline{k+1}}$, and therefore $x^{\underline k}\,x=x^{\underline{k+1}}+kx^{\underline k}$. Hence
$$\begin{aligned}x^r&=x^{r-1}x=\sum_{k=1}^{r-1}{r-1\brace k}\bigl(x^{\underline{k+1}}+kx^{\underline k}\bigr)=\sum_{k=2}^{r}{r-1\brace k-1}x^{\underline k}+\sum_{k=1}^{r-1}k{r-1\brace k}x^{\underline k}\\
&=\sum_{k=1}^r\Bigl({r-1\brace k-1}+k{r-1\brace k}\Bigr)x^{\underline k}=\sum_{k=1}^r{r\brace k}x^{\underline k},\end{aligned}$$
where ${r-1\brace 0}={r-1\brace r}=0$, and in the last equality we have used @thm-stirling2-rec.
:::

::: aside c3-05-050
+++ body
Hands up, everyone who knows the combinatorial proof of this theorem! ✋ (Hint: for a natural number $x=n$, $n^r$ is the number of functions from a set with $r$ elements to a set with $n$ elements. Sort the functions by the size of their range; the last exercise but one of this chapter is just this.)
:::

::: paragraph c3-05-051
+++ text
Other identities, too, can be obtained in which the Stirling numbers appear. We have left you a few things in the exercises. The following program builds both triangles and tests the theorem on the rising factorial powers by really multiplying polynomials.
:::

::: code c3-05-052 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations

N = 8
S2 = [[0] * (N + 1) for _ in range(N + 1)]; S2[0][0] = 1
S1 = [[0] * (N + 1) for _ in range(N + 1)]; S1[0][0] = 1
for r in range(1, N + 1):
    for n in range(1, r + 1):
        S2[r][n] = S2[r-1][n-1] + n * S2[r-1][n]
        S1[r][n] = S1[r-1][n-1] + (r - 1) * S1[r-1][n]
for r in range(1, 7):
    print(r, S2[r][1:r+1], S1[r][1:r+1])

def poly_mul(a, b):                      # the product of two polynomials (lists of coefficients from the power 0 up)
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

rising = [1]
for r in range(1, N + 1):
    rising = poly_mul(rising, [r - 1, 1])        # multiply by (x + r - 1)
    assert rising[1:] == S1[r][1:r+1]
print("x^(rising r) = sum [r k] x^k  checked up to r =", N)

def cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            while i not in seen: seen.add(i); i = p[i]
    return c
r = 6
print("permutations of 6 by number of cycles:", [sum(cycles(p) == k for p in permutations(range(r))) for k in range(1, r + 1)])
:::

## c3-06 | 3.6 | Exercises

::: paragraph c3-06-000
+++ text
The exercises of this chapter come in five groups. The exercises that carry the label *new* were added in the 2026 edition, and wherever the statement of an exercise was wrong in the earlier editions, we have mentioned its correction in the hints to that exercise. For the exercises that have a numerical answer we have asked for a numerical instance, so that you can test your answer; but find the general formula too!
:::

::: heading c3-06-001
+++ title
The principle of inclusion and exclusion
:::

::: exercise c3-06-002 {"tags": ["pure"]}
+++ body
Prove the principle of inclusion and exclusion by using induction.
+++ hints
Assuming that the claim is true for $n-1$ sets, write $\bigcup_{i=1}^nA_i=\bigl(\bigcup_{i=1}^{n-1}A_i\bigr)\cup A_n$ by means of the case of two sets, and note that $\bigl(\bigcup_{i=1}^{n-1}A_i\bigr)\cap A_n=\bigcup_{i=1}^{n-1}(A_i\cap A_n)$.
:::

::: exercise c3-06-003 {"tags": ["pure"]}
+++ body
Let $A_1$, $\ldots$, $A_n$ be arbitrary finite sets and $S_k=\sum_{i_1<\cdots<i_k}|A_{i_1}\cap\cdots\cap A_{i_k}|$. Using the principle of inclusion and exclusion, prove that the number of elements of $\bigcup_{i=1}^nA_i$ that belong to *exactly* $m$ of the sets $A_1$, $\ldots$, $A_n$ is
$$\sum_{k=m}^n(-1)^{k-m}\binom kmS_k.$$
+++ hints
As in the proof of @thm-pie: how many times is an element that lies in exactly $r$ of the sets counted on the right-hand side? Show that $\sum_{k=m}^r(-1)^{k-m}\binom km\binom rk$ is $1$ for $r=m$ and $0$ for $r>m$ (use @thm-trinomial).
:::

::: exercise c3-06-004 {"answer": "1484", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $n$ and $k$ be natural numbers. How many solutions does the equation $n=x_1+\cdots+x_k$ have in natural numbers with $x_1\leqslant6$, $x_2\leqslant7$ and $x_3\geqslant4$? What about the solutions in whole numbers?
+++ hints
First get rid of the condition $x_3\geqslant4$ by putting $y_3=x_3-3$. Then let $A_1$ be the set of the solutions with $x_1\geqslant7$, and $A_2$ the set of those with $x_2\geqslant8$.
+++ prompt
The number of solutions in natural numbers for $n=20$ and $k=5$:
:::

::: exercise c3-06-005 {"answer": "617", "tol": "0", "tags": ["pure", "code"]}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares, and we have placed it in the coordinate plane so that its bottom left corner is at the origin. We call this point $A$, and the point at the top right corner of the rectangle $B$. Suppose that, of the line segments joining the points with integer coordinates, three have been rubbed out: the one that joins $(1,1)$ to $(1,2)$, the one that joins $(1,4)$ to $(2,4)$ and the one that joins $(2,5)$ to $(2,6)$. How many paths are there now from $A$ to $B$ that have the shortest possible length?
+++ hints
Let $A_i$ be the set of the shortest paths that pass along the $i$th segment. A path that passes along the segment $(1,1)\to(1,2)$ is made of two parts: a path from $(0,0)$ to $(1,1)$ **and** a path from $(1,2)$ to $B$. Which two or three of the segments can one path run along?
---
For a $6\times6$ rectangle (that is, $B=(6,6)$) the total number of paths is $\binom{12}6=924$.
+++ prompt
The number of paths when $B=(6,6)$:
:::

::: aside c3-06-006
+++ body
If we remove a few points instead of removing segments, what is the number we want?
:::

::: exercise c3-06-007 {"answer": "228571", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many natural numbers less than or equal to $10^6$ are divisible by none of the numbers $2$, $3$, $5$ and $7$? Compare the answer with $10^6\cdot\frac12\cdot\frac23\cdot\frac45\cdot\frac67$, and explain why these two are nearly equal but not exactly equal.
:::

::: exercise c3-06-008 {"answer": "1806", "tol": "0", "tags": ["omath", "new"]}
+++ body
In how many ways can $7$ different presents be shared out among $3$ children so that each child gets at least one present?
+++ hints
See @thm-surjections.
:::

::: exercise c3-06-009 {"answer": "74460", "tol": "0", "tags": ["cs", "code", "new"]}
+++ body
How many strings of $6$ digits are there (with the digits $0$ to $9$, zero being allowed at the beginning) in which each of the digits $1$, $2$ and $3$ appears at least once? (Questions of this sort come up in counting the passwords that "must contain a capital letter, a digit and a symbol".)
+++ hints
$A_i$: the strings that do not have the digit $i$. $|A_i|=9^6$, $|A_i\cap A_j|=8^6$ and $|A_1\cap A_2\cap A_3|=7^6$.
:::

::: heading c3-06-010
+++ title
Permutations and couples
:::

::: exercise c3-06-011 {"answer": "32", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $n\geqslant r\geqslant k\geqslant0$ and $r\geqslant1$. An $r$-*permutation* of $\{1,\ldots,n\}$ is a sequence $a_1a_2\ldots a_r$ of distinct numbers from this set, and we say that the number $a_i$ is in its own place if $a_i=i$. We denote the number of $r$-permutations in which exactly $k$ numbers are in their own places by $D(n,r,k)$. Prove that
$$D(n,r,k)=\frac{\binom rk}{(n-r)!}\sum_{i=0}^{r-k}(-1)^i\binom{r-k}i(n-k-i)!.$$
Find the value of $D(5,3,k)$ for $k=0,1,2,3$.
+++ hints
First choose the $k$ numbers that are in their own places. Then, by the principle of inclusion and exclusion, count the $(r-k)$-permutations of the rest in which no number is in its own place; the number of $(r-k)$-permutations of $n-k$ numbers in which $i$ given places are fixed is $\frac{(n-k-i)!}{(n-r)!}$.
---
For $k=0,1,2,3$ the value of $D(5,3,k)$ is $32$, $21$, $6$ and $1$. (Their sum is $60=P(5,3)$.)
+++ prompt
The value of $D(5,3,0)$:
:::

::: exercise c3-06-012 {"tags": ["pure"]}
+++ body
If $D(n,r,k)$ is as defined in the previous exercise, prove that
$$\begin{aligned}D(n,r,k)&=\binom rkD(n-k,r-k,0),\\
D(n,r,k)&=D(n-1,r-1,k-1)+(n-1)D(n-1,r-1,k)+(r-1)\bigl(D(n-2,r-2,k)-D(n-2,r-2,k-1)\bigr),\end{aligned}$$
where we define $D(n,r,-1)$ to be $0$.
:::

::: exercise c3-06-013 {"tags": ["pure", "code"]}
+++ body
With the same assumptions, prove that
$$D(n,n,k)=nD(n-1,n-1,k)+(-1)^{n-k}\binom nk,\qquad \binom ktD(n,r,k)=\binom rtD(n-t,r-t,k-t)$$
where $t\geqslant0$. Show also that if $r<n$, then $D(n,r,k)=rD(n-1,r-1,k)+D(n-1,r,k)$. Prove, moreover, that
$$D(n,n-r,0)=\frac1{r!}\sum_{i=0}^r\binom riD_{n-i},$$
where $D_m=D(m,m,0)$ is the number of derangements and $D_0=1$.
+++ hints
(2026 edition) In the earlier editions the last identity appeared without the coefficient $\frac1{r!}$. For $n=3$ and $r=2$ the left-hand side is $D(3,1,0)=2$, whereas $\sum_i\binom2iD_{3-i}=2+2+0=4$.
---
For the last identity: turn an $(n-r)$-permutation without fixed points into a full permutation by arranging the $r$ remaining numbers in the $r$ empty places ($r!$ ways), and count the resulting permutations by the number of their fixed points in those last $r$ places.
:::

::: exercise c3-06-014 {"answer": "25", "tol": "0", "tags": ["pure", "omath"]}
+++ body
We write the numbers $1$, $\ldots$, $m$ in order round a circle, clockwise. For $0<k\leqslant\lfloor\frac m2\rfloor$ let $\alpha(k)$ be the number of $k$-element subsets of $\{1,\ldots,m\}$ no two elements of which stand next to each other round the circle. For example, if $m=10$ and $k=4$, then $\{1,3,6,9\}$ and $\{3,5,8,10\}$ are taken into account in our counting, whereas $\{1,6,8,10\}$ and $\{2,6,7,9\}$ must not be counted. Prove that
$$\alpha(k)=\frac mk\binom{m-k-1}{k-1}.$$
(We saw this same question in the exercises of Chapter 2, for the case in which the numbers stand in a row.)
+++ hints
Count the pairs (a subset, one of its elements) twice. If the marked element is $j$, "open up" the circle at $j$.
+++ prompt
The value of $\alpha(4)$ for $m=10$:
:::

::: exercise c3-06-015 {"answer": "240", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n$ married couples be put in a queue so that no husband and wife are next to each other? (This time we do not have the condition that women and men alternate.)
+++ hints
$A_i$: the queues in which the $i$th couple are side by side. If $k$ given couples are side by side, each of them is a block that can be arranged in $2$ ways: $|A_{i_1}\cap\cdots\cap A_{i_k}|=2^k(2n-k)!$.
+++ prompt
For $3$ couples:
:::

::: exercise c3-06-016 {"answer": "15744", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n$ married couples be put in a queue so that *exactly* $k$ husbands and wives are next to each other?
+++ hints
Use the previous exercise and the exercise about "exactly $m$ sets": the answer is $\sum_{j=k}^n(-1)^{j-k}\binom jk\binom nj2^j(2n-j)!$.
+++ prompt
For $4$ couples and $k=1$:
:::

::: exercise c3-06-017 {"answer": "1920", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n\geqslant2$ married couples be seated round a circular table (without the condition of alternating) so that exactly $k$ husbands and wives are next to each other? (Regard seatings that are turned into each other by rotating the table as the same.)
+++ hints
As in the case of the queue, with the difference that $2n-j$ "people" have $(2n-j-1)!$ arrangements round the table.
+++ prompt
For $4$ couples and $k=1$:
:::

::: exercise c3-06-018 {"answer": "81", "tol": "0", "tags": ["pure", "omath"]}
+++ body
$n$ boys and their fathers and mothers are present in a company. In how many ways can these $3n$ people be divided into $n$ groups of $3$ so that in each group we have one boy, one man and one woman, but no boy is in the same group as his own father or his own mother?
+++ hints
Each group is determined by its boy. To each boy assign a man and a woman: two permutations, neither of which has a fixed point.
+++ prompt
For $n=4$:
:::

::: exercise c3-06-019 {"answer": "25762", "tol": "0", "tags": ["pure", "omath", "code"]}
+++ body
We have three black balls, four red balls and five white balls (balls of the same colour are identical). In how many ways can they be put side by side in a row so that there is no colour whose balls all come one after another? (So, for example, we may have two or three red balls next to one another, but all four must not be consecutive.)
+++ hints
$A_B$: the rows in which the black balls all come one after another; take them as one "big ball": $|A_B|=\frac{10!}{1!\,4!\,5!}$.
:::

::: aside c3-06-020
+++ body
Generalise this problem.
:::

::: exercise c3-06-021 {"answer": "2119", "tol": "0", "tags": ["pure"]}
+++ body
Let $T_n$ be the number of permutations of the numbers $1$, $\ldots$, $n$ in which, for no $k=1,\ldots,n-1$, the number $k+1$ comes immediately after $k$. Prove that $T_n=D_n+D_{n-1}$.
+++ hints
By the principle of inclusion and exclusion: if $j$ given pairs "$k$ and immediately $k+1$" are respected, the numbers are divided into $n-j$ blocks; so $T_n=\sum_j(-1)^j\binom{n-1}j(n-j)!$. Compare this with @thm-derange-explicit.
+++ prompt
The value of $T_7$:
:::

::: exercise c3-06-022 {"answer": "426", "tol": "0", "tags": ["pure"]}
+++ body
Let $n$ and $m$ be natural numbers with $m<n$. Find the number of permutations $a_1\ldots a_n$ of the numbers $1$, $\ldots$, $n$ with $\{a_1,\ldots,a_m\}=\{1,\ldots,m\}$. Find also the number of permutations in which $a_i\neq i$ for all $i\leqslant m$.
+++ hints
(2026 edition) The first part is simple: $m!\,(n-m)!$. In the earlier editions this exercise appeared with the hint "use the number of derangements", which belongs to the second part, and we have added that part: $\sum_{i=0}^m(-1)^i\binom mi(n-i)!$.
+++ prompt
The answer to the second part for $n=6$ and $m=3$:
:::

::: exercise c3-06-023 {"tags": ["omath"]}
+++ body
We call a permutation $a_1\ldots a_{2n}$ of the numbers $1$, $\ldots$, $2n$ *good* if for at least one $i\in\{1,2,\ldots,2n-1\}$ we have $|a_i-a_{i+1}|=n$. Show that for every $n$ there are more good permutations than permutations that are not good. (International Mathematical Olympiad, 1989)
+++ hints
Take the numbers $k$ and $k+n$ as a "couple". $A_k$: the permutations in which the $k$th couple are side by side. Show that $|\bigcup A_k|\geqslant\sum|A_k|-\sum|A_k\cap A_j|$ (Bonferroni's inequality) and that this number is greater than $\frac{(2n)!}2$.
:::

::: exercise c3-06-024 {"answer": "135", "tol": "0", "tags": ["omath", "new"]}
+++ body
We put $6$ letters at random into $6$ addressed envelopes. In how many ways can it happen that *exactly* $2$ letters go into the right envelopes?
+++ hints
Choose the two letters that are right **and** arrange the rest in a derangement.
:::

::: heading c3-06-025
+++ title
Arithmetic functions
:::

::: exercise c3-06-026 {"answer": "265", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $T_n$ be the number of $n\times n$ matrices with entries $0$ and $1$ in which $1$ appears at least once in each row and each column. Prove that
$$T_n=\sum_{k=0}^n(-1)^k\binom nk(2^{n-k}-1)^n.$$
+++ hints
First satisfy only the condition on the rows: each row has $2^n-1$ cases. Then apply the principle of inclusion and exclusion with $A_j$: "column $j$ is all zero".
+++ prompt
The value of $T_3$:
:::

::: exercise c3-06-027 {"tags": ["pure"]}
+++ body
Let $m$ and $n$ be natural numbers and $d=\gcd(m,n)$. Prove that $\varphi(mn)\varphi(d)=\varphi(m)\varphi(n)d$.
+++ hints
Use @thm-phi: the prime factors of $mn$ are exactly the prime factors of $m$ or of $n$, and those that belong to both are just the prime factors of $d$.
:::

::: exercise c3-06-028 {"tags": ["pure"]}
+++ body
Prove that $\varphi(m)$ is even for every $m\geqslant3$.
+++ hints
Pair off the numbers coprime to $m$: $k\leftrightarrow m-k$. Is it possible that $k=m-k$?
:::

::: exercise c3-06-029 {"answer": "6", "tol": "0", "tags": ["pure", "code"]}
+++ body
Show that there is no number $m$ with $\varphi(m)=14$. Find all the solutions of the equation $\varphi(x)=12$.
+++ hints
(2026 edition) In the earlier editions we had asked for "a necessary and sufficient condition for the equation $\varphi(x)=k$ to have a solution" to be stated and proved. No such simple condition is known, and in its place we have put the above question.
---
If $p$ is a prime number and $p|x$, then $(p-1)|\varphi(x)$. So if $\varphi(x)=14$, then $p-1\in\{1,2,7,14\}$, that is, $p\in\{2,3\}$ (since $8$ and $15$ are not prime). But $\varphi(2^a3^b)$ is not divisible by $7$. For $12$, the solutions are six numbers.
+++ prompt
The number of solutions of $\varphi(x)=12$:
:::

::: exercise c3-06-030 {"answer": "4020", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let the sequence $\{a_n\}$ be determined by the relation $\sum_{d|n}a_d=2^n$. Prove that $n|a_n$.
+++ hints
By the Möbius inversion formula $a_n=\sum_{d|n}\mu(\frac nd)2^d$. In @exm-necklace we saw that this number is equal to $nM(n)$.
+++ prompt
The value of $a_{12}$ (the number of aperiodic binary strings of 12 digits):
:::

::: exercise c3-06-031 {"answer": "400", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many natural numbers less than or equal to $1000$ are coprime to $1000$?
:::

::: exercise c3-06-032 {"answer": "3044", "tol": "0", "tags": ["research", "code", "new"]}
+++ body
Compute the value of $\Phi(N)=\sum_{k=1}^N\varphi(k)$ for $N=100$. Prove that $2\Phi(N)-1$ is the number of pairs $(a,b)$ with $1\leqslant a,b\leqslant N$ and $\gcd(a,b)=1$, and show by the Möbius inversion formula that this number is equal to $\sum_{d=1}^N\mu(d)\lfloor\frac Nd\rfloor^2$. Conclude that the probability that two random numbers are coprime tends to $\frac6{\pi^2}\approx0.608$. (For the last part you need Euler's result that $\sum_{d\geqslant1}\frac1{d^2}=\frac{\pi^2}6$.)
+++ prompt
The value of $\Phi(100)$:
:::

::: exercise c3-06-033 {"answer": "130", "tol": "0", "tags": ["pure", "code", "new"]}
+++ body
By the argument of @exm-necklace, prove that the number of necklaces of $m$ beads with $k$ colours (up to rotation) is $\frac1m\sum_{d|m}\varphi(\frac md)k^d$.
+++ prompt
The number of necklaces of 6 beads with 3 colours:
:::

::: heading c3-06-034
+++ title
Balls, boxes and bounds
:::

::: exercise c3-06-035 {"answer": "27", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $k$, $n$ and $r$ be natural numbers. Prove that the number of solutions of the equation $x_1+\cdots+x_n=r$ in whole numbers in which the $x_i$ are at most $k$ is
$$\sum_{i\geqslant0}(-1)^i\binom ni\binom{r-(k+1)i+n-1}{n-1}.$$
Prove also that the number of solutions in natural numbers with the same condition is $\sum_{i\geqslant0}(-1)^i\binom ni\binom{r-ki-1}{n-1}$. (The sums are over those $i$ for which the top of the binomial coefficient is nonnegative.) This is the answer to the very question we raised in Section 2.4 about the florist's shop and "at most three flowers".
+++ hints
$A_j$: the solutions with $x_j\geqslant k+1$. With $y_j=x_j-(k+1)$, find the value of $|A_{j_1}\cap\cdots\cap A_{j_i}|$ from @thm-arith.
+++ prompt
The number of ways of getting the sum $10$ by throwing three dice (the dice are distinct):
:::

::: exercise c3-06-036 {"answer": "203", "tol": "0", "tags": ["pure", "new"]}
+++ body
The *Bell number* $B_n$ is the total number of partitions of a set with $n$ elements: $B_n=\sum_{k=0}^n{n\brace k}$. Prove that $B_{n+1}=\sum_{k=0}^n\binom nkB_k$.
+++ hints
Consider the element $n+1$. How many other elements are in the same block with it?
+++ prompt
The value of $B_6$:
:::

::: exercise c3-06-037 {"answer": "204226", "tol": "0", "tags": ["algorithm", "oinf", "code", "new"]}
+++ body
The *number of partitions* $p(r)$ of the natural number $r$ is the number of ways of writing $r$ as a sum of natural numbers in which the order does not matter; that is, $p(r)=\sum_{n=1}^r\Pi(r,n)$. Using @thm-partition-rec and dynamic programming (keeping the earlier values in a table), write an algorithm that computes $p(r)$. How does the running time of your algorithm grow in terms of $r$?
+++ hints
Build an $(r+1)\times(r+1)$ table of the values $\Pi(i,j)$. To compute each cell you need to add up $O(r)$ earlier cells; by keeping the partial sums $\sum_{k\leqslant j}\Pi(i,k)$ you can bring this down to $O(1)$.
+++ prompt
The value of $p(50)$:
:::

::: heading c3-06-038
+++ title
The Stirling numbers
:::

::: exercise c3-06-039 {"tags": ["pure"]}
+++ body
Prove that ${r\brace 3}=\frac12(3^{r-1}+1)-2^{r-1}$.
:::

::: exercise c3-06-040 {"tags": ["pure"]}
+++ body
Prove that ${r\brace r-2}=\binom r3+3\binom r4$.
+++ hints
In a partition of $r$ elements into $r-2$ blocks we have either one block of three or two blocks of two.
:::

::: exercise c3-06-041 {"tags": ["pure"]}
+++ body
Prove that $\sum_{k=0}^{n-1}(-1)^k\binom{n-1}k(n-1-k)^n=(n-1)!\binom n2$.
+++ hints
The left-hand side is the number of onto functions from a set with $n$ elements to an $(n-1)$-element set. Solve this problem by two methods: by using induction and by using a combinatorial argument.
:::

::: exercise c3-06-042 {"tags": ["pure"]}
+++ body
Prove that
$$\sum_{k=0}^{n-2}(-1)^k\binom{n-2}k(n-2-k)^n=(n-2)!\left(\binom n3+3\binom n4\right).$$
Can you give a similar identity for $n-3$?
:::

::: exercise c3-06-043 {"tags": ["pure"]}
+++ body
Prove that ${r\brack 2}=(r-1)!\left(1+\frac12+\cdots+\frac1{r-1}\right)$.
+++ hints
Use @thm-stirling1-rec and induction, or: in a permutation with two cycles, how many elements does the cycle that contains $r$ have?
:::

::: exercise c3-06-044 {"tags": ["pure"]}
+++ body
Prove that ${r\brack r-2}=\frac1{24}r(r-1)(r-2)(3r-1)$.
:::

::: exercise c3-06-045 {"tags": ["pure"]}
+++ body
Prove that $\sum_{n=0}^r{r\brack n}=r!$.
+++ hints
Put $x=1$ in @thm-rising. Or without any computation: how many cycles does each permutation have?
:::

::: exercise c3-06-046 {"tags": ["pure", "code"]}
+++ body
Prove that
$$\sum_{i=1}^m i^r=\sum_{n=1}^r{r\brace n}\binom{m+1}{n+1}n!$$
and write out the identities that result for $r=4,5$.
+++ hints
Write @thm-stir with $x=i$, and use @thm-hockey for $\sum_i i^{\underline n}=n!\sum_i\binom in$.
:::

::: exercise c3-06-047 {"tags": ["pure"]}
+++ body
Find the value of $\sum_{n=0}^r(-1)^n{r\brack n}$.
+++ hints
Put $x=-1$ in @thm-rising.
---
For $r\geqslant2$ the answer is $0$ (and for $r=1$ it is $-1$).
:::

::: exercise c3-06-048 {"tags": ["pure", "research"]}
+++ body
Prove that
$$F(r)=\sum_{n=0}^r(-1)^n{r\brack n}f(n)\quad\text{for every } r$$
if and only if
$$f(r)=\sum_{n=0}^r(-1)^n{r\brace n}F(n)\quad\text{for every } r.$$
(This result can be regarded as a kind of inversion formula.)
+++ hints
You must show that the matrices $\bigl((-1)^n{r\brack n}\bigr)$ and $\bigl((-1)^n{r\brace n}\bigr)$ are inverses of each other. Combine @thm-rising and @thm-stir: $x^r=\sum_k{r\brace k}x^{\underline k}=\sum_k{r\brace k}\sum_j(-1)^{k-j}{k\brack j}x^j$.
:::

::: exercise c3-06-049 {"tags": ["pure"]}
+++ body
Let $p$ be a prime number. Prove that ${p\brace k}\equiv{p\brack k}\equiv0\pmod p$ for every $1<k<p$.
+++ hints
For ${p\brace k}$: the group of rotations of $\{1,\ldots,p\}$ acts on the partitions. For ${p\brack k}$: compare @thm-rising with $x^{\overline p}\equiv x^p-x\pmod p$ (why is this congruence true?).
:::

::: exercise c3-06-050 {"tags": ["pure"]}
+++ body
Let $p$ be a prime number. Prove that ${p-1\brack k}\equiv1\pmod p$ for every $1\leqslant k\leqslant p-1$.
+++ hints
(2026 edition) In the earlier editions the range of $k$ was written up to $p$; but ${p-1\brack p}=0$.
---
$x^{\overline{p-1}}=\frac{x^{\overline p}}{x+p-1}\equiv\frac{x^p-x}{x-1}=x+x^2+\cdots+x^{p-1}\pmod p$.
:::

::: exercise c3-06-051 {"tags": ["pure"]}
+++ body
Let $p$ be an odd prime number. Prove that ${2p-2\brace p}\equiv{2p-2\brack p}\equiv0\pmod p$. Prove also that if $p>3$, then ${p\brack 2}\equiv0\pmod{p^2}$.
+++ hints
(2026 edition) We have added the condition that $p$ is odd: for $p=2$ both numbers are equal to $1$.
---
For the second part use the exercise on ${r\brack 2}$; the claim is equivalent to *Wolstenholme's theorem*: the numerator of the fraction $1+\frac12+\cdots+\frac1{p-1}$ is divisible by $p^2$.
:::

::: exercise c3-06-052 {"tags": ["pure"]}
+++ body
Let $r$ and $n$ be natural numbers and $X=\{1,\ldots,n\}$. Prove that
$$n^r=\sum_{\varnothing\neq A\subseteq X}|A|!{r\brace |A|}=\sum_{k=1}^r\binom nkk!{r\brace k}=\sum_{k=1}^r{r\brace k}n^{\underline k}$$
and deduce @thm-stir from it.
+++ hints
Consider the set of all functions from a set with $r$ elements to $X$, and call the range of such a function $A$. For the final conclusion: two polynomials in $x$ that are equal at all natural numbers are equal.
:::

::: exercise c3-06-053 {"tags": ["pure"]}
+++ body
Prove that
$${r+1\brace n}=\sum_{k=0}^r\binom rk{k\brace n-1}.$$
+++ hints
Consider the element $r+1$. If the block that contains it has $r-k$ other elements, the $k$ remaining elements must be partitioned into $n-1$ blocks.
:::
