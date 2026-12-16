# Chapter 2 · Or, And

## c2-00 | 2.0 | What You Will Read in This Chapter

::: quote c2-00-000 {"image": "local:halmos.jpg"}
+++ years
1916–2006
+++ text
A good stack of examples, as large as possible, is indispensable for a thorough understanding of any concept, and when I want to learn something new, I make it my first job to build one.
+++ author
Paul Richard Halmos
:::

::: paragraph c2-00-001
+++ text
In this chapter we meet two more simple principles and use them to solve problems. These two principles are easily stated, and understanding the principles themselves is not hard at all; but to learn properly how problems are solved by means of them, you will certainly need to see them at work in various results and to put them to work yourself on different examples.
+++ voice
Two simple principles, and the art of using them
:::

::: paragraph c2-00-002
+++ text
One may say that every principle has this property: it is easily stated and easily understood, because first principles are usually statements for which no reason can be given. No doubt it is the very simplicity of these statements that makes it difficult to give reasons for them; for if we could produce a proof of the truth of some statement $P$, it would not be logical to accept it as a principle.
:::

::: aside c2-00-003
+++ body
To accept a statement as a principle, we must *prove* that *it cannot be proved*, and *prove* that *it cannot be refuted*. Really, how can one prove that a sentence can be neither proved nor refuted?
:::

::: paragraph c2-00-004
+++ text
On the other hand, although first principles are easily stated, using them to solve problems usually rests on some special trick or stroke of ingenuity. Problems of this kind are rather like riddles: once solved, they become easy. At the opposite pole there are problems for which understanding them, and even grasping what the question says, calls for acquaintance with complicated definitions and famous theorems. So until you know about those definitions and theorems, it is unlikely that you will be able to solve such problems. But once your knowledge has become wide enough, solving problems of this second kind usually needs no trick and no ingenuity.
:::

::: paragraph c2-00-005
+++ text
The two principles that we shall deal with in this chapter are among those that are useful in solving counting problems. At first we shall get to know these two principles and various examples of their use, and then, by mixing them with the trick of proof by contradiction and with proof by induction, we shall try to solve problems that are twice as complicated. Without doubt, the more advanced our tools for solving problems are, the stronger the results we can prove; but what makes the work hard is that, after learning all these different tools, we do not know which of them to use in facing which problem.
:::

::: paragraph c2-00-006
+++ text
For example, when a problem is set immediately after we have got to know the principle of mathematical induction, we can guess that induction may be useful in solving it; and if we are in the middle of a discussion of proof by contradiction and raise a question, then no doubt that method can be effective in answering it. But imagine that you have learnt everything in this book and at the end you see a simple problem that can be solved by contradiction. To choose proof by contradiction in such a situation certainly takes a great deal of experience and practice. So it is obvious that the further we go, the more we shall know, the harder our problems will be, and the more difficult even the easy solutions will look!
:::

::: paragraph c2-00-007
+++ text
In this edition, every count is accompanied by a short program that really builds all the cases and counts them. Three labs have also been added to this chapter: *Khayyam's Triangle*, in which you build the rows and colour the hidden patterns of the triangle; *Balls and Walls*, which shows one by one all the ways of writing a number as a sum; and *Deranged Chairs*, which builds permutations together with their cycle notation and counts the derangements.
:::

## c2-01 | 2.1 | Hollow Squares

::: quote c2-01-000
+++ years
1887–1985
+++ text
There are many questions which fools can ask that wise men cannot answer.
+++ author
George Pólya
:::

::: paragraph c2-01-001
+++ text
Consider two different tasks that have nothing to do with each other; studying and playing, for example. We call these two tasks $A$ and $B$. Suppose that the task $A$ can be done in $n$ ways and the task $B$ in $m$ ways. For instance, you can go about studying in two ways: either you study by yourself, or a teacher teaches you. Suppose also that there are, say, three ways of playing: playing with a ball, solving a mathematical problem (!) and sending a text message to a friend.
+++ voice
"Or" means addition, "and" means multiplication
:::

::: aside c2-01-002
+++ body
*We pour half the water of a full glass into another glass. If we show this glass to a pessimist, he says that half of it is empty; if we show it to an optimist, he says that half of it is full; but if we show it to a mathematician who specialises in combinatorics, he nods and says: "Now, if we want to choose one molecule of water, there are two cases; we choose it **either** from this glass **or** from the other."* 😄
:::

::: paragraph c2-01-003
+++ text
If you want to do the task $A$ **or** the task $B$, you can act in $n+m$ ways. For example, you can study by yourself, **or** have a teacher teach you, **or** play with a ball, **or** solve a mathematical problem, **or** send a text message to one of your friends.
:::

::: paragraph c2-01-004
+++ text
But if you want to do the task $A$ **and** the task $B$, you can act in $nm$ ways. For example, you can study by yourself **and** play with a ball, study by yourself **and** solve a mathematical problem, study by yourself **and** send a text message to one of your friends, have a teacher teach you **and** play with a ball, have a teacher teach you **and** solve a mathematical problem, or have a teacher teach you **and** send a text message to one of your friends.
:::

::: paragraph c2-01-005
+++ text
What we have just said amounts to the two new principles that we mean to deal with in this chapter. Let us put it more precisely.
:::

::: principle c2-01-006 {"label": "sum"}
+++ title
The [rule of sum]{.gls key=rule-of-sum}
+++ body
If $A$ and $B$ are two disjoint sets, then the number of elements of $A\cup B$ is equal to the number of elements of $A$ plus the number of elements of $B$. In other words, assuming $A\cap B=\varnothing$ we have $|A\cup B|=|A|+|B|$.
:::

::: principle c2-01-007 {"label": "product"}
+++ title
The [rule of product]{.gls key=rule-of-product}
+++ body
If $A$ and $B$ are any two sets, then the number of elements of $A\times B$ is equal to the number of elements of $A$ multiplied by the number of elements of $B$. In other words, $|A\times B|=|A|\cdot|B|$.
:::

::: paragraph c2-01-008
+++ text
To count the ways of doing a task that is a combination of several other tasks, it is enough to say a simple sentence about how the task is done, write the numbers of ways of doing the tasks mentioned in a few *hollow squares*, pay attention to the conjunctions **and** and **or** in the sentence we have said, and put a multiplication sign wherever there is an **and** and an addition sign wherever there is an **or**. Let us make this clear with a few examples.
:::

::: example c2-01-009 {"label": "codes"}
+++ body
How many $n$-digit codes are there with the digits $0$ and $1$?
+++ sol
To write an $n$-digit code we proceed as follows. To write the first digit of the code (say from the left) we can act in $2$ ways, **and** to write the second digit also in $2$ ways, **and** $\ldots$ **and** to write the $n$th digit also in $2$ ways. So we have
$$\boxed{2}\times\boxed{2}\times\cdots\times\boxed{2}$$
where the number of these $2$s is $n$. The multiplication between the squares is there because we want to write the first digit **and** the second digit **and** $\ldots$ **and** the $n$th digit. So the answer is $2^n$.
:::

::: example c2-01-010 {"label": "subsets"}
+++ body
How many subsets does a set $X=\{1,2,\ldots,n\}$ with $n$ elements have?
+++ sol
To specify a subset $A$ of $X$, we write it in the form
$$A=\{\square,\square,\ldots,\square\}$$
where the number of hollow squares is $n$. The first square is reserved for writing $1$, the second for writing $2$, $\ldots$ and the $n$th for writing $n$.

Now, to specify an arbitrary subset $A$, in the first square we put $1$ **or** we don't ($2$ cases), **and** in the second square we put $2$ **or** we don't ($2$ cases), **and** $\ldots$ **and** in the $n$th square we put $n$ **or** we don't. So the number of subsets is
$$\boxed{1+1}\times\boxed{1+1}\times\cdots\times\boxed{1+1}$$
where the number of squares is $n$, and hence the number of subsets of $X$ is $2^n$.
:::

::: aside c2-01-011
+++ body
How many ways of answering this question do you know? You saw one of them in the last chapter: induction. (See the margin of Section 1.2.) If you represent subsets by codes of zeros and ones, @exm-subsets is just @exm-codes!
:::

::: figure c2-01-012 {"label": "powerset", "image": "local:powerset"}
+++ caption
The eight subsets of $\{1,2,3\}$. Each subset is a three-digit code, and two subsets are joined when they differ in just one element; this is the same cube $Q_3$ as in @fig-cube.
+++ alt
A diagram of the eight subsets of a three-element set in the shape of a cube
:::

::: example c2-01-013 {"label": "perm"}
+++ body
In how many ways can $n$ people be placed next to one another in a queue?
+++ sol
There are $n$ choices for the first person in the queue; but once the first person has been chosen, there will be $n-1$ choices for the second person, and $n-2$ choices for the next one. In the same way, for the last person we have $1$ choice. So the number of different queues is
$$n\times(n-1)\times\cdots\times1.$$
The numbers are multiplied because we choose the first person **and** then the second person **and** $\ldots$ **and** finally the last person. We know that the above number is denoted by $n!$ (@def-factorial). So the number of different ways of placing $n$ people next to one another is $n!$.
:::

::: aside c2-01-014
+++ body
If $0$ people want to stand in a queue, there is one way of doing it! That way is that there is nobody in the queue. This justifies the definition $0!=1$.
:::

::: paragraph c2-01-015
+++ text
The above example is important because in it the tasks affect one another; when the first person has been chosen, the number of choices for the second person is $n-1$, because there is one person fewer. All the same, we were right to use the rule of product in this example, for no matter *who* the first person is, the *number* of choices for the second person is always $n-1$. But sometimes we come across problems in which the rule of product cannot be used so simply. Little by little we shall see examples of this kind too.
:::

::: example c2-01-016 {"label": "gloves"}
+++ body
We have $n$ leather gloves in $n$ different colours. From among them we want to choose a pair of gloves in such a way that the two gloves chosen are not of the same colour. In how many ways can this be done? (By each "glove" we mean a pair, left and right, and we want to take the right-hand glove from one pair and the left-hand glove from another.)
+++ sol
For the right hand we choose one of the $n$ gloves, **and** for the left hand we have $n-1$ choices, because we do not want the glove we choose to be of the same colour as the right-hand one. So the number of possible cases is $n(n-1)$.
:::

::: example c2-01-017 {"label": "socks"}
+++ body
We have $n$ pairs of socks in $n$ different colours, on which the numbers $1$ to $2n$ have been written (so we have $2n$ *different* single socks). In how many ways can we choose from among these socks a pair that do not match in colour?
+++ sol
We note that the difference between a sock and a leather glove is that a right-hand leather glove cannot be put on the left hand, whereas with socks there is no such difficulty.

From among the $2n$ single socks we choose one for the right foot, **and** for the left foot we have $2n-2$ choices, because from among the $2n-1$ remaining socks we want to choose one that is not of the same colour as the sock chosen for the right foot. So there are $2n(2n-2)$ possible cases, provided that we put them on! If we only want to *pick up* two socks and do not care which of them goes on which foot, each choice has been counted twice, and the answer is $\frac{2n(2n-2)}2=2n(n-1)$.
:::

::: aside c2-01-018
+++ body
We have $10$ books, which we have numbered from $1$ to $10$. In how many ways can these books be put next to one another so that book $1$ comes immediately after book $3$, book $2$ immediately after book $6$, and book $6$ immediately after book $7$?
+++ more_label
Answer
+++ more
Glue the books $3$ and $1$ together to make one book "$31$"; do the same with $7$, $6$ and $2$ to make the book "$762$". Now we have $10-1-2=7$ books, which can be put next to one another in $7!=5040$ ways.
:::

::: paragraph c2-01-019
+++ text
But hollow squares are not always useful. Sometimes we are forced to use hollow *rectangles*! See the next example.
:::

::: example c2-01-020 {"label": "chains2"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Find the number of pairs $(A,B)$ in which $A$ and $B$ are subsets of $X$. How many pairs $(A,B)$ are there with $A\subseteq B\subseteq X$?
+++ sol
The first part of this question is not hard at all. It is enough to consider two hollow squares in the form $(\square,\square)$. Each of these two squares can be filled in $2^n$ ways, because the number of subsets of $X$ is $2^n$. So the answer to the first part is $2^n\times 2^n=4^n$.

But the second part is not solved so simply, because once we have filled the square belonging to $A$, the number of ways of filling the square belonging to $B$ is determined by it; this time not only *which* choices there are for $B$ but also the *number* of them depends on $A$. Here we are forced to proceed in another way.

We write the numbers $1$ to $n$ and put a $2\times1$ rectangle under each number. In the row of $A$ we write $1$ under the numbers that belong to $A$ and $0$ under the others, and in the row of $B$ we do the same for $B$. For example, the table

|     | 1 | 2 | 3 | 4 | 5 |
|:---:|:-:|:-:|:-:|:-:|:-:|
| $A$ | 1 | 0 | 1 | 1 | 0 |
| $B$ | 0 | 0 | 0 | 1 | 1 |

tells us that $X=\{1,2,3,4,5\}$, $A=\{1,3,4\}$ and $B=\{4,5\}$.

Each rectangle can be filled with $\binom00$, $\binom01$, $\binom10$ or $\binom11$ (from top to bottom). But if we fill the rectangle under a number $i$ with $\binom10$, this means that $i$ belongs to $A$ but not to $B$. So when $A\subseteq B$, no rectangle can be filled with $\binom10$, and hence each rectangle can be filled in $3$ ways. (In the table above, the columns $1$ and $3$ are of this kind; so in that example $A\not\subseteq B$.)

Now we fill the first rectangle **and** the second rectangle **and** $\ldots$ **and** the $n$th rectangle, each in $3$ ways, and hence the answer to this part is $3^n$.
:::

::: paragraph c2-01-021
+++ text
This example can be generalised as follows.
:::

::: theorem c2-01-022 {"label": "chains"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Then the number of $(A_1,A_2,\ldots,A_k)$ with $A_1\subseteq A_2\subseteq\cdots\subseteq A_k\subseteq X$ is
$$(k+1)^n.$$
:::

::: proof c2-01-023 {"of": "thm-chains"}
+++ body
If we follow the method of the above example, we must fill the $k\times1$ rectangles in such a way that the $1$s appearing in each of them lie below its $0$s (if $i$ is in $A_j$, then it is also in $A_{j+1}$ and in all the later sets). These rectangles **either** have no $1$ at all, **or** the number $1$ occurs in them only once (and it must then occur in the lowest square), **or** the number $1$ occurs twice (and the two must then occupy the two lowest squares), **or** $\ldots$ **or** the number $1$ occurs $k$ times (and all the squares contain $1$). So each rectangle can be filled in $k+1$ ways, and hence the number of ways of filling all the rectangles is $(k+1)\times(k+1)\times\cdots\times(k+1)$, where $k+1$ is written $n$ times; for we must fill the first rectangle **and** fill the second rectangle **and** $\ldots$ **and** fill the $n$th rectangle.
:::

::: aside c2-01-024
+++ body
Can you prove the same result by induction? Would you use induction on $n$ or on $k$?
:::

::: paragraph c2-01-025
+++ text
The point to be noticed here is that if our tasks affect one another, we should not give up hope. There is bound to be some way of getting the better of the problem. What matters is that we should turn our problem into a familiar one, so that it can be solved. And the more familiar problems we have, the more problems we can solve.
:::

::: paragraph c2-01-026
+++ text
Now that we have learnt the above way of proving the result, the proof of the following theorem should not be hard. When you read the proof of a result, there are two things you should learn: first, the proof of the result itself, and second (and this is far more important than the first), the trick of the proof, which you should keep in mind for getting the better of other, similar problems.
:::

::: theorem c2-01-027 {"label": "union"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Then the number of $(A_1,A_2,\ldots,A_k)$ with $A_1\cup A_2\cup\cdots\cup A_k=X$ is
$$(2^k-1)^n.$$
:::

::: proof c2-01-028 {"of": "thm-union"}
+++ body
This time the rectangles must be filled in such a way that the number $1$ occurs at least once in each rectangle; for if, say, the rectangle under the number $i$ is filled with $00\ldots0$, this means that $i$ belongs to none of $A_1$, $A_2$, $\ldots$, $A_k$, so it cannot belong to their union, and as a result the union of the $A_j$ will not be equal to $X$.

But in how many ways can a rectangle be filled so that the number $1$ occurs in it at least once? We know that each rectangle consists of $k$ squares, and that each square can be filled in $2$ ways ($0$ **or** $1$). So filling the first square of the rectangle **and** its second square **and** $\ldots$ **and** its $k$th square is possible in $2^k$ ways. But one of these ways of filling the rectangle corresponds to $00\ldots0$. So if we want to fill a rectangle in such a way that the number $1$ occurs in it at least once, there are $2^k-1$ possible cases. Hence the required number is $(2^k-1)\times(2^k-1)\times\cdots\times(2^k-1)$, where $2^k-1$ is written $n$ times.
:::

::: theorem c2-01-029 {"label": "partition-k"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Then the number of $(A_1,A_2,\ldots,A_k)$ for which $A_1\cup A_2\cup\cdots\cup A_k=X$ and the $A_j$ are pairwise disjoint is $k^n$.
:::

::: proof c2-01-030 {"of": "thm-partition-k"}
+++ body
This time, besides the fact that the rectangles must have *at least* one $1$ (since the union of the sets is to be equal to $X$), we must have *at most* one $1$ in each rectangle (since the sets are to be pairwise disjoint). So the number $1$ must occur in each rectangle *exactly* once. This $1$ may be in the first square **or** in the second square **or** $\ldots$ **or** in the $k$th square. So each rectangle can be filled in $k$ ways. Now, since we have $n$ rectangles, the required number is $k^n$.
:::

::: aside c2-01-031
+++ body
If we add the extra condition that the $A_j$ must be *nonempty*, what answer do you have for this problem? (We shall answer this question in the next chapter with a new principle.)
:::

::: paragraph c2-01-032
+++ text
It would not be a bad idea to try a harder result.
:::

::: theorem c2-01-033 {"label": "alpha"}
+++ body
Let $X=\{1,2,\ldots,n\}$ and
$$\mathcal{S}=\{(A_1,A_2,\ldots,A_k): A_1,A_2,\ldots,A_k\subseteq X\}.$$
Put
$$\alpha=\sum_{(A_1,A_2,\ldots,A_k)\in\mathcal{S}}|A_1\cup A_2\cup\cdots\cup A_k|.$$
Then
$$\alpha=n\cdot(2^k-1)\cdot 2^{k(n-1)}.$$
:::

::: proof c2-01-034 {"of": "thm-alpha"}
+++ body
Below all the rows we add a new row, whose name is $A_1\cup A_2\cup\cdots\cup A_k$. A square in the last row is filled with $1$ if and only if the number $1$ has appeared at least once in the rectangle above it. The value of $\alpha$ is the total of the $1$s produced in the last row over all the different ways of filling the rectangles.

To find the value of $\alpha$ we proceed as follows. First we choose one of the rectangles, **and** then we fill that rectangle in such a way that the number $1$ is produced in its square in the last row, **and** after that we fill the rest of the rectangles in any way we please. Since we do this with every rectangle, we obtain the total of all the possible $1$s in all the possible cases.

Now, a rectangle can be chosen in $n$ ways, **and** for the number $1$ to appear in the last-row square of this rectangle we can fill the rectangle in $2^k-1$ ways (because each rectangle can be filled in $2^k$ ways, and we must leave out the case in which all the squares are filled with $0$), **and** the rest of the rectangles, of which there are $n-1$, can each be filled in $2^k$ ways.

So the required number is $n$ **multiplied by** $2^k-1$ **multiplied by** $n-1$ copies of $2^k$. This number is equal to $n\cdot(2^k-1)\cdot 2^{k(n-1)}$.
:::

::: aside c2-01-035
+++ body
Proving this by induction is a really troublesome business. But it would do no harm to try it once. Do you know of any other way, too, in which this problem could be turned into another problem and then solved?
:::

::: paragraph c2-01-036
+++ text
The trick used in this proof has a great many uses: instead of computing the size of the union for each $(A_1,\ldots,A_k)$ and adding up, *we changed the order of the summations* and counted, for each element $i$, in how many cases it belongs to the union. This is the idea of *double counting*, whose name we shall mention in the next section. The following program checks all four theorems of this section by building all the $k$-tuples.
:::

::: code c2-01-037 {"lang": "python", "runnable": true}
+++ code
from itertools import product

n, k = 4, 3                 # change n and k
X = range(n)
subsets = [frozenset(i for i in X if mask >> i & 1) for mask in range(2 ** n)]

chains = union = disjoint = alpha = 0
for t in product(subsets, repeat=k):            # all the k-tuples (A1,...,Ak)
    U = frozenset().union(*t)
    chains += all(t[j] <= t[j + 1] for j in range(k - 1))
    union += (len(U) == n)
    disjoint += (len(U) == n and sum(map(len, t)) == n)
    alpha += len(U)

print("chains    ", chains,   "  (k+1)^n =", (k + 1) ** n)
print("union = X ", union,    "  (2^k-1)^n =", (2 ** k - 1) ** n)
print("disjoint  ", disjoint, "  k^n =", k ** n)
print("alpha     ", alpha,    "  n(2^k-1)2^(k(n-1)) =", n * (2 ** k - 1) * 2 ** (k * (n - 1)))
:::

## c2-02 | 2.2 | Choosing

::: quote c2-02-000 {"image": "local:poincare.jpg"}
+++ years
1854–1912
+++ text
Mathematics is the art of giving the same name to different things.
+++ author
Henri Poincaré
:::

::: paragraph c2-02-001
+++ text
In this section we deal with three important questions of combinatorics. Broadly speaking, combinatorics has to do with all sorts of problems about combinations, and a combination is something that we shall study in this section. The three important questions are contained in the following theorem.
:::

::: theorem c2-02-002 {"label": "three"}
+++ body
Let $n$ and $k$ be nonnegative integers with $k\leqslant n$. Then

1. the number of different ways of placing $n$ people next to one another is $n!$;
2. the number of different ways of choosing a team of $k$ people from among $n$ people, when the order of the people in the team matters, is $\frac{n!}{(n-k)!}$;
3. the number of different ways of choosing a team of $k$ people from among $n$ people, when the order of the people in the team does not matter, is $\frac{n!}{k!(n-k)!}$.
+++ voice
The three main questions of combinatorics
:::

::: proof c2-02-003 {"of": "thm-three"}
+++ body
If $n$ or $k$ is equal to $0$, the claim is trivial. So we may assume that $n$ and $k$ are natural numbers.

1. This part was proved in @exm-perm.
2. To choose a team of $k$ people, we consider $k$ empty squares. The first square can be filled in $n$ ways **and** the second square in $n-1$ ways **and** $\ldots$ **and** the last square in $n-k+1$ ways. (For example, if $n=8$ and $k=3$, we have three squares, of which the first can be filled in $8$ ways **and** the second in $7$ ways **and** the third in $6$ ways; note that $6=8-3+1$.) So the number of possible cases is the product of these numbers, that is, $n(n-1)\cdots(n-k+1)$. To write this number by means of factorials, we multiply it by $(n-k)\cdots2\cdot1$ and divide it by the same number: $$n(n-1)\cdots(n-k+1)=\frac{n(n-1)\cdots(n-k+1)\cdot(n-k)\cdots2\cdot1}{(n-k)\cdots2\cdot1}=\frac{n!}{(n-k)!}.$$
3. If the order does not matter, some of the cases that were regarded as different in the previous part are now the same. (For example, with $n=8$ and $k=3$, the teams $(1,2,4)$, $(1,4,2)$, $(2,1,4)$, $(2,4,1)$, $(4,1,2)$ and $(4,2,1)$ are regarded as different in the previous part, but if the order does not matter, all these cases turn into the single team $\{1,2,4\}$.) In fact, having chosen $k$ particular people, we can make $k!$ teams of them when the order matters (by part 1), but if the order does not matter, all these $k!$ teams turn into one. So the required number in this case is $\frac1{k!}$ times the number given in the previous part; that is, it is equal to $$\frac1{k!}\cdot\frac{n!}{(n-k)!}=\frac{n!}{k!(n-k)!}.$$
:::

::: aside c2-02-004
+++ body
Let $n$ and $m$ be natural numbers with $m<n$. How many permutations of the numbers $1$ to $n$ are there such that, if we delete the numbers $m+1$ to $n$ from them, the remaining permutation is $1\,2\ldots m$?
+++ more_label
Answer
+++ more
$\frac{n!}{m!}$. Out of every $m!$ permutations that differ from one another only in the order of the numbers $1$ to $m$, exactly one is what we want.
:::

::: paragraph c2-02-005
+++ text
The above three problems are among the most important questions of combinatorics. Each of the different ways in which the people stand in the queue in part 1 of the above theorem is called a [permutation]{.gls key=permutation}. Usually, instead of permutations of people, one considers permutations of letters of the alphabet or of natural numbers. For example, in the case $n=3$ the number of permutations is $3!=6$, and they are written, on the three letters $a$, $b$ and $c$, as
$$abc,\ acb,\ bac,\ bca,\ cab,\ cba$$
or, on the three numbers $1$, $2$ and $3$, as
$$123,\ 132,\ 213,\ 231,\ 312,\ 321$$
:::

::: paragraph c2-02-006
+++ text
We denote the set of all the different permutations on $n$ letters by $S_n$. The number of elements of $S_n$ is $n!$, and there are various ways of representing its elements, of which we describe here one that is easier to work with.
:::

::: aside c2-02-007
+++ body
If there are repeated letters among the letters used, how many permutations do we have? For example, in how many ways can the letters of the word MISSISSIPPI be arranged?
+++ more_label
Answer
+++ more
$\frac{11!}{1!\,4!\,4!\,2!}=34650$. A little further on, in @thm-multinomial, you will see this same number under the name of a *multinomial coefficient*.
:::

::: paragraph c2-02-008
+++ text
If we consider a permutation on the $n$ numbers $1$, $2$, $\ldots$, $n$, we may suppose that we have $n$ chairs numbered from $1$ to $n$, and $n$ people numbered from $1$ to $n$ who want to sit on these chairs. If everyone sits on his own chair, we get a permutation which we call the *identity permutation*. This permutation can be represented as
$$1\to1,\ 2\to2,\ \ldots,\ n\to n$$
Every other permutation, too, can be represented by arrows like these, but in practice this would make calculations complicated. For example, suppose that $n=7$ and consider the permutation
$$1\to5,\ 2\to4,\ 3\to7,\ 4\to3,\ 5\to1,\ 6\to6,\ 7\to2$$
Instead of representing this permutation in such a long-winded form, we introduce a simpler one.
:::

::: paragraph c2-02-009
+++ text
First we open a bracket and write any one of the numbers. This number may be any of the numbers $1$ to $n$, but usually we write the number $1$. Then we write the number which stands to the right of the arrow that begins with $1$. For example, for the permutation given above we write $(1~5$. After that we write the number which stands to the right of the arrow of our second number. For example, since in our permutation the second number is $5$, we must see which number is to the right of the arrow that has $5$ on its left. In our example this number is $1$.
:::

::: paragraph c2-02-010
+++ text
We carry on in this way, and whenever we come across a number that we have already written, we close the bracket, open a new one, and write one of the numbers that have not yet been written. For our permutation we must write
$$(1~5)(2~4~3~7)(6).$$
The number $6$, which stands alone in a bracket, means that $6\to6$ has appeared in our permutation. We agree not to write the brackets that contain only one number. So we can represent our permutation as $(1~5)(2~4~3~7)$. We call this representation the *cycle notation*, and each of the brackets that appear in it is called a *cycle*. For example, one may say that in our permutation $1$ and $5$ change places cyclically, that $2$, $4$, $3$ and $7$ also change places with one another cyclically, and that $6$ sits on his own chair (@fig-cycles).
:::

::: figure c2-02-011 {"label": "cycles", "image": "local:cycles"}
+++ caption
The permutation $(1~5)(2~4~3~7)$ of the numbers $1$ to $7$: each arrow goes from a person to the chair on which he sits. The number $6$ is in his own place.
+++ alt
Three cycles: one with two elements, one with four elements and one fixed point
:::

::: aside c2-02-012
+++ body
How many permutations on $n$ numbers consist of exactly $k$ cycles (counting the one-element cycles too)? These numbers are called the *Stirling numbers of the first kind*, and we shall come back to them in later chapters.
:::

::: paragraph c2-02-013
+++ text
For example, all the permutations on the three numbers $1$, $2$ and $3$, which are

| permutation | cycle notation |
|:--|:--|
| $1\to1,\ 2\to2,\ 3\to3$ | $(1)$ |
| $1\to1,\ 2\to3,\ 3\to2$ | $(2~3)$ |
| $1\to2,\ 2\to1,\ 3\to3$ | $(1~2)$ |
| $1\to2,\ 2\to3,\ 3\to1$ | $(1~2~3)$ |
| $1\to3,\ 2\to1,\ 3\to2$ | $(1~3~2)$ |
| $1\to3,\ 2\to2,\ 3\to1$ | $(1~3)$ |

can be represented as in the second column. Note that in the first permutation everyone sits in his own place, so every bracket contains only one number, and by our agreement none of them should be written at all; but, so as not to hand in a blank sheet, we write $(1)$!
:::

::: aside c2-02-014
+++ body
Every permutation can be regarded as a one-to-one and onto function from the set $\{1,\ldots,n\}$ to the same set. So two permutations can be *multiplied* together; in fact the product of two permutations means their composition. Can you give a rule for multiplying permutations in terms of their cycle notations?
:::

::: paragraph c2-02-015
+++ text
With this notation we can write
$$S_3=\{(1),(1~2),(1~3),(2~3),(1~2~3),(1~3~2)\}.$$
Another interpretation of these $6$ permutations is to write the three numbers $1$, $2$ and $3$ on the vertices of an equilateral triangle and to regard each of the permutations as moving the vertices about. In this interpretation the identity permutation $(1)$ does nothing to the triangle, the permutations $(1~2)$, $(1~3)$ and $(2~3)$ correspond to the reflections in the altitudes of the triangle (or to rotations through $180$ degrees about these axes in space), and the permutations $(1~2~3)$ and $(1~3~2)$ correspond to the rotations through $120$ and $240$ degrees about the centre. This, however, is an exceptional case. For $n$ larger than $3$ we have other permutations too, which do not correspond to any symmetry of a regular $n$-gon; a regular $n$-gon has only $2n$ symmetries, whereas $n!>2n$. For example, on a square with vertices $1$, $2$, $3$ and $4$, the permutation $(1~2)$ merely gives a twist to the side between the two vertices $1$ and $2$!
:::

::: paragraph c2-02-016
+++ text
The second part of the above theorem is about choosing an ordered team of $k$ people from a company of $n$ people. We call each of the cases in this part an *ordered selection*, and we can represent it by an ordered $k$-tuple. For example, for $n=7$ and $k=3$ we can name the team $(2,5,6)$. (Note that this notation must not be confused with the cycle notation for a permutation; $(2~5~6)$ is a cyclic permutation and $(2,5,6)$ is an ordered team of three people.)
:::

::: paragraph c2-02-017
+++ text
We denote the number of ordered teams of $k$ (that is, the number of ordered $k$-tuples without repetition) from the set $\{1,2,\ldots,n\}$ of $n$ people, which is equal to $\frac{n!}{(n-k)!}$, by $P(n,k)$, and we call it the number of *arrangements* of $k$ out of $n$.
:::

::: aside c2-02-018
+++ body
If from a set with $n$ elements we want to choose an unordered team of $k$ members in which members may also be repeated, how many cases are there? And what is your answer for the number of ordered teams with repeated members?
+++ more_label
Answer
+++ more
Ordered teams with repetition: $n^k$ (each position in $n$ ways). Unordered teams with repetition: $\binom{n+k-1}{k}$; we shall prove this one in @thm-arith.
:::

::: paragraph c2-02-019
+++ text
Likewise, the third part of the theorem is about choosing a team of $k$ people, without regard to order, from a company of $n$ people. We call each of the cases in this part a [combination]{.gls key=combination}, and we can represent it by a subset with $k$ elements. For example, for $n=7$ and $k=3$ we can name the team $\{2,5,6\}$.
:::

::: paragraph c2-02-020
+++ text
We denote the number of teams of $k$ without regard to order (that is, the number of $k$-element subsets) from the set $\{1,2,\ldots,n\}$ of $n$ people, which is equal to $\frac{n!}{k!(n-k)!}$, by $\binom nk$, and we read it "$n$ choose $k$". In this way the three parts of the above theorem introduce three important symbols of combinatorics, namely $n!$, $P(n,k)$ and $\binom nk$. The following program really builds and counts all three kinds of object, and it also finds the cycle notation of a permutation.
:::

::: code c2-02-021 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations, combinations
from math import factorial, perm, comb

n, k = 5, 3                                 # change n and k
print("n!     ", len(list(permutations(range(n)))), factorial(n))
print("P(n,k) ", len(list(permutations(range(n), k))), perm(n, k))
print("C(n,k) ", len(list(combinations(range(n), k))), comb(n, k))

def cycles(p):                              # p[i] = the chair of person i
    seen, out = set(), []
    for start in sorted(p):
        if start in seen:
            continue
        c, x = [], start
        while x not in seen:
            seen.add(x); c.append(x); x = p[x]
        if len(c) > 1:                      # we do not write one-element cycles
            out.append("(" + " ".join(map(str, c)) + ")")
    return "".join(out) or "(1)"

p = {1: 5, 2: 4, 3: 7, 4: 3, 5: 1, 6: 6, 7: 2}
print(cycles(p))
:::

::: paragraph c2-02-022
+++ text
Now that we have got to know these three symbols, we can turn other questions into these three familiar ones, so that they can be solved.
:::

::: paragraph c2-02-023
+++ text
To prove the results that follow, we use a trick called [double counting]{.gls key=double-counting}. In this method we count a certain quantity in two different ways, and we use the fact that this quantity, whichever way it is counted, must come to the same number in order to prove an identity. Meanwhile we do not forget that **and** means **multiplication** and **or** means **addition**!
+++ voice
Double counting: one thing, two counts, one identity
:::

::: theorem c2-02-024 {"label": "sum-binom"}
+++ body
If $n$ is a natural number, then
$$\sum_{k=0}^n\binom nk=2^n.$$
:::

::: proof c2-02-025 {"of": "thm-sum-binom"}
+++ body
Consider the set $X=\{1,2,\ldots,n\}$. We know that the number of subsets of this set is $2^n$ (see @exm-subsets). On the other hand, we know that each subset of $X$ **either** has $0$ elements, **or** has $1$ element, **or** $\ldots$ **or** has $n$ elements. We also know that the number of subsets with $0$ elements is $\binom n0$, the number of subsets with $1$ element is $\binom n1$, $\ldots$, and finally the number of subsets with $n$ elements is $\binom nn$. So the total number of subsets must be equal to the sum of these numbers; that is, the claim holds.
:::

::: theorem c2-02-026 {"label": "binomial"}
+++ title
The [binomial expansion]{.gls key=binomial-theorem}
+++ body
For all $a$ and $b$ we have
$$(a+b)^n=\sum_{k=0}^n\binom nk a^kb^{n-k}.$$
:::

::: proof c2-02-027 {"of": "thm-binomial"}
+++ body
Consider the expression
$$(a+b)(a+b)\cdots(a+b)$$
in which $(a+b)$ has been written $n$ times. This is trivially equal to $(a+b)^n$. On the other hand, when we multiply these brackets together, we must choose one term from each bracket and multiply the chosen terms together. In this multiplication, **either** $a$ is chosen from no bracket **and** $b$ is chosen from all of them, **or** we choose $a$ from $1$ bracket **and** $b$ from $n-1$ brackets, **or** $\ldots$ **or** we choose $a$ from all the brackets and $b$ from none. If we want to choose $a$ from $k$ brackets, we can do this in $\binom nk$ ways. So $(a+b)^n$ is the sum of $\binom nk$ (because of the number of ways of choosing the $k$ brackets for $a$) multiplied by $a^k$ (because when we choose $a$ from $k$ brackets, $a^k$ is produced) multiplied by $b^{n-k}$ (because from the rest of the brackets, of which there are $n-k$, we are obliged to choose $b$ and multiply these together); and this sum is taken over the values of $k$ from $0$ to $n$, because $k$ is **either** $0$ **or** $1$ **or** $\ldots$ **or** $n$.
:::

::: aside c2-02-028
+++ body
This theorem and many of the results of this chapter can also be proved by induction, but proof by double counting has two advantages: first, you need not have the result in advance, for the result emerges of its own accord; and second, the arguments are obtained without algebraic calculations, merely by saying a few sentences and paying attention to the conjunctions **and** and **or**.
:::

::: aside c2-02-029
+++ body
What result can be given for $(a-b)^n$?
+++ more_label
Answer
+++ more
Put $-b$ in place of $b$: $\;(a-b)^n=\sum_{k=0}^n\binom nk(-1)^{n-k}a^kb^{n-k}$. With $a=b=1$ it follows that for $n\geqslant1$, $\sum_k(-1)^k\binom nk=0$: the number of subsets with an even number of elements is equal to the number of those with an odd number.
:::

::: paragraph c2-02-030
+++ text
Since the numbers $\binom nk$ appear in the binomial expansion, they are also called [binomial coefficients]{.gls key=binomial-coefficient}.
:::

::: corollary c2-02-031 {"label": "sum-binom2"}
+++ body
If $n$ is a natural number, then
$$\sum_{k=0}^n\binom nk=2^n.$$
:::

::: proof c2-02-032 {"of": "cor-sum-binom2"}
+++ body
It is enough to put the number $1$ in place of $a$ and $b$ in the binomial expansion. (This is the very @thm-sum-binom that we had already proved once by double counting; now we have a second proof too!)
:::

::: paragraph c2-02-033
+++ text
The binomial expansion can be generalised as follows.
:::

::: aside c2-02-034
+++ body
We know that $\frac{n!}{k!(n-k)!}$ is the number of unordered teams with $k$ members from a set with $n$ elements. Can you think of an interpretation for $\frac{n!}{k_1!k_2!\cdots k_m!}$?
:::

::: theorem c2-02-035 {"label": "multinomial"}
+++ title
The $m$[-nomial expansion]{.gls key=multinomial}
+++ body
For all $a_1$, $a_2$, $\ldots$, $a_m$ we have
$$(a_1+a_2+\cdots+a_m)^n=\sum_{k_1+k_2+\cdots+k_m=n}\frac{n!}{k_1!k_2!\cdots k_m!}a_1^{k_1}a_2^{k_2}\cdots a_m^{k_m},$$
where the sum is taken over all the $m$-tuples $(k_1,\ldots,k_m)$ of nonnegative integers with sum $n$.
:::

::: proof c2-02-036 {"of": "thm-multinomial"}
+++ body
We multiply the expression $(a_1+a_2+\cdots+a_m)$ by itself, $n$ factors in all. The result is $(a_1+a_2+\cdots+a_m)^n$. On the other hand, in this multiplication one term is chosen from each bracket. So we have terms of the form $a_1^{k_1}a_2^{k_2}\cdots a_m^{k_m}$, in which the sum of the exponents must be equal to the total number of brackets, that is, $\sum_{i=1}^mk_i=n$. The coefficient of this term is the number of ways of choosing $k_1$ brackets from among the $n$ brackets for $a_1$ **and** $k_2$ brackets from among the $n-k_1$ remaining brackets for $a_2$ **and** $\ldots$ **and** $k_m$ brackets from the remaining ones for $a_m$.

The number of choices of the first $k_1$ brackets is $\binom n{k_1}$, **and** that of the next $k_2$ brackets is $\binom{n-k_1}{k_2}$, **and** $\ldots$ **and** that of the last $k_m$ brackets is $\binom{n-k_1-\cdots-k_{m-1}}{k_m}$. So the coefficient we are looking for is
$$\frac{n!}{k_1!(n-k_1)!}\cdot\frac{(n-k_1)!}{k_2!(n-k_1-k_2)!}\cdots\frac{(n-k_1-\cdots-k_{m-1})!}{k_m!(n-k_1-\cdots-k_m)!}$$
and after cancelling, since $(n-k_1-\cdots-k_m)!=0!=1$, this coefficient is equal to $\frac{n!}{k_1!k_2!\cdots k_m!}$.
:::

::: paragraph c2-02-037
+++ text
We may call $\frac{n!}{k_1!k_2!\cdots k_m!}$ an $m$*-nomial coefficient* and denote it by $\binom n{k_1,k_2,\ldots,k_m}$. Clearly this notation agrees with that of the binomial coefficient: $\binom n{k,\,n-k}=\binom nk$. The multinomial coefficient is just the number of words that can be made with $k_1$ letters $a_1$, $k_2$ letters $a_2$, $\ldots$ and $k_m$ letters $a_m$; the word we have made says exactly which term we have taken from which bracket.
:::

::: corollary c2-02-038 {"label": "multinomial-sum"}
+++ body
If $n$ and $m$ are natural numbers, then
$$\sum_{k_1+k_2+\cdots+k_m=n}\frac{n!}{k_1!k_2!\cdots k_m!}=m^n.$$
:::

::: proof c2-02-039 {"of": "cor-multinomial-sum"}
+++ body
It is enough to put the number $1$ in place of $a_1$ to $a_m$ in the $m$-nomial expansion.
:::

::: code c2-02-040 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import factorial
from collections import Counter

m, n = 3, 4                    # expansion of (a1 + ... + am)^n
words = Counter()
for w in product(range(m), repeat=n):      # one term from each bracket
    words[tuple(w.count(i) for i in range(m))] += 1

for ks, c in sorted(words.items(), reverse=True):
    formula = factorial(n)
    for k in ks:
        formula //= factorial(k)
    print(ks, c, formula)
print("terms:", len(words), "  sum of coefficients:", sum(words.values()), "= m^n =", m ** n)
:::

::: person c2-02-041 {"image": "local:pascal.jpg"}
+++ name
Blaise Pascal
+++ latin
Blaise Pascal
+++ years
1623–1662
+++ bio
A French mathematician, physicist and philosopher. In his *Treatise on the Arithmetical Triangle* (written in 1654 and published after his death, in 1665) he made a systematic study of the properties of the triangle that we shall see in the next section, and in his correspondence with Fermat he used it to solve problems of probability. At the age of nineteen he built one of the first mechanical calculating machines.
+++ quote
God either exists or He doesn't. Either I believe in God or I don't. Of the four possibilities, only one is to my disadvantage. To avoid that possibility, I believe in God.
+++ qsource
a free rendering of "Pascal's wager", Pensées
:::

::: paragraph c2-02-042
+++ text
An interesting question that arises is how many terms the expression $(a_1+\cdots+a_m)^n$ has after simplification. (The program above shows that for $m=3$ and $n=4$ this number is $15$.) We shall answer this question in @thm-arith.
:::

## c2-03 | 2.3 | Throw People Out of the Company

::: paragraph c2-03-000
+++ text
In this section we get to know a few combinatorial identities. These identities can be proved by two methods: algebraic and combinatorial. In algebraic proofs we use algebraic operations and induction, whereas in combinatorial proofs we prove results by saying one or more sentences, paying attention to the conjunctions and using double counting. Combinatorial proofs have two advantages over algebraic ones: the proofs are shorter, and you do not need to learn the results by heart.
+++ voice
An algebraic proof or a combinatorial one?
:::

::: paragraph c2-03-001
+++ text
In this section we shall use both methods to prove that the identities are true. In the simpler results these advantages do not show, but when we come to prove complicated results, you will see how much more efficient combinatorial proofs are.
:::

::: theorem c2-03-002 {"label": "sym"}
+++ body
The binomial coefficients satisfy the relation
$$\binom nk=\binom n{n-k}$$
:::

::: proof c2-03-003 {"of": "thm-sym"}
+++ heading
Algebraic proof
+++ body
Using the definition of the binomial coefficients we have
$$\binom nk=\frac{n!}{k!(n-k)!}=\frac{n!}{(n-k)!(n-(n-k))!}=\binom n{n-k}.$$
:::

::: proof c2-03-004 {"of": "thm-sym"}
+++ heading
Combinatorial proof
+++ body
If we want to choose a subset with $k$ elements from a set with $n$ elements, we can instead consider a subset with $n-k$ elements and leave it out. So the number of ways of choosing $k$ elements out of $n$ is equal to the number of ways of choosing $n-k$ elements out of $n$.
:::

::: theorem c2-03-005 {"label": "pascal"}
+++ body
The binomial coefficients satisfy the recurrence relation
$$\binom nk=\binom{n-1}{k-1}+\binom{n-1}k$$
:::

::: aside c2-03-006
+++ body
Can you prove the same result by induction? Would you use induction on $n$ or on $k$?
:::

::: proof c2-03-007 {"of": "thm-pascal"}
+++ heading
Algebraic proof
+++ body
We have
$$\binom{n-1}{k-1}+\binom{n-1}k=\frac{(n-1)!}{(k-1)!(n-k)!}+\frac{(n-1)!}{k!(n-1-k)!}=\frac{(n-1)!\,(k+n-k)}{k!(n-k)!}=\frac{n!}{k!(n-k)!}=\binom nk.$$
:::

::: proof c2-03-008 {"of": "thm-pascal"}
+++ heading
Combinatorial proof
+++ body
We want to choose a subset with $k$ elements from the set $X=\{1,2,\ldots,n\}$ with $n$ elements. This can be done in $\binom nk$ ways. On the other hand, if we consider $1$, then **either** $1$ is in the chosen subset **or** it is not. If $1$ is there, then we must choose the other $k-1$ elements from the $n-1$ other elements (in $\binom{n-1}{k-1}$ ways). And if $1$ is not there, then we must choose all the $k$ elements we want from the $n-1$ other elements (in $\binom{n-1}k$ ways). So the claim follows from the rule of sum.
:::

::: paragraph c2-03-009
+++ text
We called the relation in the above theorem a *recurrence* because by means of it the binomial coefficients can be *defined* inductively. This result, together with the theorem before it, is the foundation on which [Khayyam's triangle]{.gls key=pascal-triangle} (which Europe knows as Pascal's triangle) is built. This triangle begins with one number $1$ in the first row and two numbers $1$ in the second row, and in its later rows each number is the sum of the two numbers that stand above it. Thus the next row is $1~2~1$ and the row after that is $1~3~3~1$ (@fig-khayyam).
:::

::: figure c2-03-010 {"label": "khayyam", "image": "local:khayyam"}
+++ caption
Khayyam's triangle down to row seven. The $k$th number of the $n$th row is $\binom nk$; for example, $\binom 63=20$ is the sum of the two numbers $10$ above it (@thm-pascal). The symmetry of the triangle about its altitude is just @thm-sym.
+++ alt
Khayyam's triangle with eight rows, with 10 + 10 = 20 highlighted
:::

::: paragraph c2-03-011
+++ text
If we call the row that contains only a single $1$ the zeroth row, the row of the form $1~1$ the first row, the row $1~2~1$ the second row, and number the later rows in the same way, and if we call the numbers that stand in each row, in order, the zeroth number, the first number, the second number and so on, then we see that the $k$th number in the $n$th row is just the binomial coefficient $\binom nk$.
:::

::: paragraph c2-03-012
+++ text
In view of the above theorem, this is easily proved by induction on $n$. If we suppose that the claim is true for the $(n-1)$th row, then, since the $k$th number of the $n$th row is the sum of the two numbers above it, we conclude that this number is equal to $\binom{n-1}{k-1}+\binom{n-1}k$, which by the above theorem is just $\binom nk$. In fact @thm-sym says that this triangle is symmetric about its altitude.
:::

::: history c2-03-013
+++ body
In Iran we know this triangle by the name of Omar Khayyam, and in Europe it goes by the name of Pascal. But its history is older than both of them: Abū Bakr al-Karajī (around the year 1000) used it for the expansion of $(a+b)^n$; Khayyam, in a treatise that has not come down to us, speaks of a method of extracting $n$th roots which rests on these same coefficients; and in China it is called "Yang Hui's triangle" (1261). Pascal's name has stuck to it because of his *Treatise on the Arithmetical Triangle*.
:::

::: aside c2-03-014
+++ body
Write out Khayyam's triangle down to the tenth row and try to find general rules in it. For example, the sum of the numbers in the $n$th row is $2^n$; or you might, for example, look at the greatest common divisor of the numbers in each row (apart from the first and the last). Can you prove the conjectures you make? The lab below will help you.
:::

::: lab c2-03-015
+++ title
Khayyam's Triangle
+++ body
Choose the number of rows, and tap any cell to highlight the two numbers that make it. If you choose "colour by the remainder on division by $m$", astonishing patterns appear; for $m=2$ you will see the Sierpiński triangle.
:::

::: theorem c2-03-016 {"label": "two-out"}
+++ body
The binomial coefficients satisfy the recurrence relation
$$\binom nk=\binom{n-2}{k-2}+2\binom{n-2}{k-1}+\binom{n-2}k$$
:::

::: proof c2-03-017 {"of": "thm-two-out"}
+++ heading
Algebraic proof
+++ body
Using the previous theorem we have
$$\Bigl[\tbinom{n-2}{k-2}+\tbinom{n-2}{k-1}\Bigr]+\Bigl[\tbinom{n-2}{k-1}+\tbinom{n-2}k\Bigr]=\binom{n-1}{k-1}+\binom{n-1}k=\binom nk.$$
:::

::: aside c2-03-018
+++ body
*A mathematician was given a kettle and asked to make tea. He filled the kettle with water, waited until it boiled, and carried out the rest of the steps. The next morning he was given a kettle full of boiling water and asked to make tea. He emptied the water out of the kettle, heaved a sigh of relief and said: "Now the problem has been reduced to yesterday's problem, whose answer, fortunately, we know!"* 😄
:::

::: proof c2-03-019 {"of": "thm-two-out"}
+++ heading
Combinatorial proof
+++ body
We have a company of $n$ people, and we want to choose a team of $k$ people from it (without regard to order). This can be done in $\binom nk$ ways.

We take two people out of the company and keep the other $n-2$. We call these two people $1$ and $2$. **Either** $1$ and $2$ are both in the team, **or** $1$ is in it but $2$ is not, **or** $2$ is in it but $1$ is not, **or** neither of them is in the team.

- If $1$ and $2$ are in the team, then we must choose the other $k-2$ people of the team from the other $n-2$ people. This can be done in $\binom{n-2}{k-2}$ ways.
- If $1$ is in the team and $2$ is not, then we must choose the other $k-1$ people of the team from the other $n-2$ people. This can be done in $\binom{n-2}{k-1}$ ways.
- If $2$ is in the team and $1$ is not, then we must choose the other $k-1$ people of the team from the other $n-2$ people. This can be done in $\binom{n-2}{k-1}$ ways.
- And finally, if $1$ and $2$ are not in the team, then we must choose all the $k$ people of the team from the other $n-2$ people. This can be done in $\binom{n-2}k$ ways.

So $\binom nk$ is equal to the sum of the numbers given in these four cases, and hence the claim holds.
:::

::: paragraph c2-03-020
+++ text
Can you foresee how this process might be continued so that the above result is generalised? No doubt you will foresee the next result more easily if you keep the combinatorial proof in mind. Ask yourself, for example, what will happen if you throw $3$ people or more out of the company.
:::

::: theorem c2-03-021 {"label": "vandermonde"}
+++ title
[Vandermonde's identity]{.gls key=vandermonde}
+++ body
Let $n$, $k$ and $r$ be any natural numbers with $r\leqslant k\leqslant n$. Then the binomial coefficients satisfy the relations
$$\binom nk=\sum_{i=0}^r\binom ri\binom{n-r}{k-i}=\sum_{i=0}^k\binom r{k-i}\binom{n-r}i$$
:::

::: proof c2-03-022 {"of": "thm-vandermonde"}
+++ heading
Algebraic proof
+++ body
It is enough to prove one of the equalities (the other is obtained by putting $k-i$ in place of $i$ and summing over all the $i$ for which the terms are nonzero). We use induction on $r$. For $r=1$ the claim is just what was proved in @thm-pascal. Suppose that the claim is true for $r-1$ and all $n$ and $k$. Separating the terms $i=0$ and $i=r$ and applying @thm-pascal to $\binom ri$, we have
$$\begin{aligned}
\sum_{i=0}^{r}\tbinom ri\tbinom{n-r}{k-i}
&=\sum_{i=1}^{r-1}\Bigl[\tbinom{r-1}{i-1}+\tbinom{r-1}i\Bigr]\tbinom{n-r}{k-i}+\tbinom{n-r}k+\tbinom{n-r}{k-r}\\
&=\sum_{j=0}^{r-1}\tbinom{r-1}j\tbinom{(n-1)-(r-1)}{(k-1)-j}+\sum_{i=0}^{r-1}\tbinom{r-1}i\tbinom{(n-1)-(r-1)}{k-i}\\
&=\tbinom{n-1}{k-1}+\tbinom{n-1}k=\tbinom nk,
\end{aligned}$$
where in the second line we have absorbed the term $\binom{n-r}{k-r}$ as the term $j=r-1$ of the first sum, and $\binom{n-r}k$ as the term $i=0$ of the second sum, and in the third line we have used the induction hypothesis twice (with $n-1$ in place of $n$).
:::

::: aside c2-03-023
+++ body
Wouldn't it have been easier to use induction on $n$ or on $k$?
:::

::: proof c2-03-024 {"of": "thm-vandermonde"}
+++ heading
Combinatorial proof
+++ body
We have a company of $n$ people, of whom $r$ are girls and the rest are boys. We want to choose a team of $k$ people (without regard to order). This can be done in $\binom nk$ ways. We take the girls out of the company. To choose the team of $k$ people, we choose **either** $0$ girls **and** $k$ boys, **or** $1$ girl **and** $k-1$ boys, **or** $2$ girls **and** $k-2$ boys, **or** $\ldots$ **or** $r$ girls **and** $k-r$ boys. We can choose $i$ girls in $\binom ri$ ways **and** we can choose $k-i$ boys in $\binom{n-r}{k-i}$ ways; that is, this can be done in $\binom ri\binom{n-r}{k-i}$ ways. Now the claim is obvious by the rule of sum.
:::

::: aside c2-03-025
+++ body
What would have happened if we had taken the boys out of the company?
:::

::: paragraph c2-03-026
+++ text
Combinatorial proofs give us ideas for finding new results. It is enough to think of a simple sentence, throw some people out of the company, single out one person in the company **and** savour the result that you have cooked with your own hands!
:::

::: theorem c2-03-027 {"label": "leader"}
+++ body
Let $n$ be any natural number. Then
$$\sum_{k=1}^nk\binom nk=n\cdot2^{n-1}.$$
:::

::: proof c2-03-028 {"of": "thm-leader"}
+++ heading
Algebraic proof
+++ body
We use induction on $n$. For $n=1$ the claim is trivial. Suppose that the claim holds for $n-1$. Using @thm-pascal and writing $k=(k-1)+1$ we have
$$\begin{aligned}
\sum_{k=1}^nk\tbinom nk&=\sum_{k=1}^{n}k\tbinom{n-1}{k-1}+\sum_{k=1}^{n-1}k\tbinom{n-1}k\\
&=\sum_{\ell=0}^{n-1}\ell\tbinom{n-1}\ell+\sum_{\ell=0}^{n-1}\tbinom{n-1}\ell+\sum_{k=1}^{n-1}k\tbinom{n-1}k\\
&=(n-1)2^{n-2}+2^{n-1}+(n-1)2^{n-2}=(2n-2+2)\,2^{n-2}=n\cdot2^{n-1}.
\end{aligned}$$
:::

::: proof c2-03-029 {"of": "thm-leader"}
+++ heading
Combinatorial proof
+++ body
From a company of $n$ people we want to choose a team (without regard to order) **and** appoint one of its members captain of the team (the number of people in the team may be anything from $1$ to $n$). To do this we can first choose the captain of the team (in $n$ ways) **and** then, from among the $n-1$ remaining people, take an arbitrary subset as the rest of the team (in $2^{n-1}$ ways). So by the rule of product this can be done in $n\cdot2^{n-1}$ ways.

On the other hand, we can say that this team has **either** $1$ member **or** $2$ members **or** $\ldots$ **or** $n$ members. A team of $k$ people can be chosen in $\binom nk$ ways, **and** after the team has been chosen, one of its members can be appointed captain in $k$ ways. So this can be done in $k\binom nk$ ways, and by the rule of sum we must add up these numbers for the values of $k$ from $1$ to $n$.
:::

::: aside c2-03-030
+++ body
For those who are acquainted with derivatives we have another proof too!
+++ more_label
A third proof
+++ more
Let $f(x)=\sum_{k=0}^n\binom nkx^k$. By the binomial expansion we know that $f(x)=(x+1)^n$. So $f'(x)=n(x+1)^{n-1}$. On the other hand, $f'(x)=\sum_{k=1}^n\binom nkkx^{k-1}$. Equating these two expressions at the point $x=1$ gives the result.
:::

::: aside c2-03-031
+++ body
If we wanted to choose two captains, and it were possible for both captains to be the same person, what identity would we arrive at?
+++ more_label
Answer
+++ more
$\sum_k k^2\binom nk=n(n+1)2^{n-2}$. Either the two captains are the same person ($n\cdot2^{n-1}$ cases) or they are two different people ($n(n-1)2^{n-2}$ cases).
:::

::: paragraph c2-03-032
+++ text
In the above theorem we wanted to name one person as captain. What happens if we need a captain and a vice-captain? No doubt you have already found in yourself the power to guess the next result.
:::

::: theorem c2-03-033 {"label": "leader2"}
+++ body
Let $n\geqslant2$ be any natural number. Then
$$\sum_{k=2}^nk(k-1)\binom nk=n(n-1)\cdot2^{n-2}.$$
:::

::: aside c2-03-034
+++ body
And what if we are to choose a team and, within that team, to appoint an ordered team of $r$ people?
:::

::: paragraph c2-03-035
+++ text
But allow us to prove the following more general result instead. (@thm-leader2 is its case $r=2$, because $k(k-1)=2\binom k2$.)
:::

::: theorem c2-03-036 {"label": "subteam"}
+++ body
Let $n$ and $r$ be any natural numbers with $r\leqslant n$. Then
$$\sum_{k=r}^n\binom nk\binom kr=\binom nr\cdot2^{n-r}.$$
:::

::: proof c2-03-037 {"of": "thm-subteam"}
+++ heading
Algebraic proof
+++ body
Put $S(n,r)=\sum_{k}\binom nk\binom kr$; we prove the claim for all $0\leqslant r\leqslant n$ by induction on $n$. For $r=0$ the claim is just @thm-sum-binom, and for $n=1$ it is trivial. Applying @thm-pascal once to $\binom nk$ and once to $\binom kr$, we have
$$\begin{aligned}
S(n,r)&=\sum_k\tbinom{n-1}{k-1}\tbinom kr+\sum_k\tbinom{n-1}k\tbinom kr
=\sum_j\tbinom{n-1}j\Bigl[\tbinom j{r-1}+\tbinom jr\Bigr]+S(n-1,r)\\
&=S(n-1,r-1)+2S(n-1,r)=\tbinom{n-1}{r-1}2^{n-r}+2\tbinom{n-1}r2^{n-1-r}\\
&=\Bigl[\tbinom{n-1}{r-1}+\tbinom{n-1}r\Bigr]2^{n-r}=\tbinom nr2^{n-r},
\end{aligned}$$
where in the second line we have used the induction hypothesis.
:::

::: aside c2-03-038
+++ body
We have made this algebraic proof shorter than it was in the earlier editions, but it still does not bear comparison with the combinatorial proof that follows, which is five lines long and has no calculation in it at all!
:::

::: proof c2-03-039 {"of": "thm-subteam"}
+++ heading
Combinatorial proof
+++ body
From a company of $n$ people we want to choose a team (without regard to order) **and** appoint $r$ of its members as a subteam (the number of people in the team may be anything from $r$ to $n$). To do this we can first choose the $r$ people (in $\binom nr$ ways) **and** then, from among the $n-r$ remaining people, take an arbitrary subset as the rest of the team (in $2^{n-r}$ ways). So by the rule of product this can be done in $\binom nr\cdot2^{n-r}$ ways. On the other hand, we can say that this team has **either** $r$ members **or** $r+1$ members **or** $\ldots$ **or** $n$ members. A team of $k$ people can be chosen in $\binom nk$ ways, **and** after the team has been chosen, $r$ of its members can be appointed as the subteam in $\binom kr$ ways. So this can be done in $\binom nk\binom kr$ ways, and by the rule of sum we must add up these numbers for the values of $k$ from $r$ to $n$.
:::

::: aside c2-03-040
+++ body
Imagine a situation in which our teams may also have repeated members. Can you state and prove similar identities?
:::

::: paragraph c2-03-041
+++ text
To find a new identity, it is enough to think of a company of $n$ people and of choosing a team with some special feature. Something is sure to come of it. Try it!
:::

::: theorem c2-03-042 {"label": "absorb"}
+++ body
Let $n$ and $k$ be natural numbers with $k\leqslant n$. Then
$$k\binom nk=n\binom{n-1}{k-1}.$$
:::

::: proof c2-03-043 {"of": "thm-absorb"}
+++ heading
Algebraic proof
+++ body
We have
$$k\binom nk=k\cdot\frac{n!}{k!(n-k)!}=\frac{n!}{(k-1)!(n-k)!}=n\cdot\frac{(n-1)!}{(k-1)!\bigl((n-1)-(k-1)\bigr)!}=n\binom{n-1}{k-1}.$$
:::

::: proof c2-03-044 {"of": "thm-absorb"}
+++ heading
Combinatorial proof
+++ body
From a company of $n$ people we want to choose a team of $k$ people **and** appoint one of them captain. This can be done in $\binom nk$ **multiplied by** $k$ ways. On the other hand, we can first appoint one person captain (in $n$ ways) **and** then choose the other $k-1$ people of the team from among the $n-1$ remaining people (in $\binom{n-1}{k-1}$ ways). Hence the claim holds.
:::

::: corollary c2-03-045 {"label": "integral"}
+++ body
Let $n$ be a natural number. Then
$$\sum_{k=0}^n\frac1{k+1}\binom nk=\frac{2^{n+1}-1}{n+1}.$$
:::

::: proof c2-03-046 {"of": "cor-integral"}
+++ body
By the above theorem (with $n+1$ and $k+1$) we have
$$2^{n+1}-1=\sum_{\ell=1}^{n+1}\binom{n+1}\ell=\sum_{k=0}^n\binom{n+1}{k+1}=\sum_{k=0}^n\frac{n+1}{k+1}\binom nk=(n+1)\sum_{k=0}^n\frac1{k+1}\binom nk.$$
:::

::: aside c2-03-047
+++ body
For those who are acquainted with integrals there is another solution too! (Integrate $(1+x)^n$ between $0$ and $1$.) And will anyone who knows a combinatorial argument for this result please raise a hand! ✋
:::

::: paragraph c2-03-048
+++ text
You can still go on finding new results. It is enough to think about the choosing of your team from another angle!
:::

::: theorem c2-03-049 {"label": "trinomial"}
+++ body
Let $n$, $k$ and $r$ be any natural numbers with $r\leqslant k\leqslant n$. Then
$$\binom nk\binom kr=\binom nr\binom{n-r}{k-r}.$$
:::

::: proof c2-03-050 {"of": "thm-trinomial"}
+++ heading
Algebraic proof
+++ body
We have
$$\binom nk\binom kr=\frac{n!}{k!(n-k)!}\cdot\frac{k!}{r!(k-r)!}=\frac{n!}{r!(n-r)!}\cdot\frac{(n-r)!}{(k-r)!\bigl((n-r)-(k-r)\bigr)!}=\binom nr\binom{n-r}{k-r}.$$
:::

::: quote c2-03-051 {"image": "local:ulam.jpg"}
+++ years
1909–1984
+++ text
Any good idea can be stated in fifty words or less.
+++ author
Stanisław Ulam
:::

::: proof c2-03-052 {"of": "thm-trinomial"}
+++ heading
Combinatorial proof
+++ body
From a company of $n$ people we want to choose a team of $k$ people **and** then, within that team of $k$ people, choose a team of $r$ people. This can be done in $\binom nk$ **multiplied by** $\binom kr$ ways. On the other hand, we can first choose, from among the $n$ people, $r$ people for the small team **and** then choose the other $k-r$ people of the large team from among the $n-r$ remaining people. This can be done in $\binom nr$ **multiplied by** $\binom{n-r}{k-r}$ ways.
:::

::: theorem c2-03-053 {"label": "hockey"}
+++ title
The [hockey-stick identity]{.gls key=hockey-stick}
+++ body
Let $n$ and $r$ be any natural numbers with $r\leqslant n$. Then
$$\sum_{k=r}^n\binom kr=\binom{n+1}{r+1}.$$
:::

::: proof c2-03-054 {"of": "thm-hockey"}
+++ heading
Algebraic proof
+++ body
We use induction on $n$. For $n=r$ the claim is trivial. Suppose that the claim holds for $n-1$. We have
$$\sum_{k=r}^n\binom kr=\sum_{k=r}^{n-1}\binom kr+\binom nr=\binom n{r+1}+\binom nr=\binom{n+1}{r+1}.$$
:::

::: proof c2-03-055 {"of": "thm-hockey"}
+++ heading
Combinatorial proof
+++ body
We want to choose a subset with $r+1$ elements from the set $X=\{1,2,\ldots,n+1\}$. This can be done in $\binom{n+1}{r+1}$ ways. On the other hand, we can say that **either** the number $n+1$ is in the chosen subset **or** it is not.

If the number $n+1$ is in the subset, then to choose the rest of the subset we must choose $r$ elements from the $n$ other elements, and this can be done in $\binom nr$ ways. But if $n+1$ is not in the subset, then we throw $n+1$ out of the set $X$ and have nothing more to do with it. In this case **either** $n$ is in the subset **or** it is not.

If $n$ is in the subset, then to choose the rest of the subset we must choose $r$ elements from the $n-1$ other elements, and this can be done in $\binom{n-1}r$ ways. But if $n$ is not in the subset, then we throw $n$ out of the set $X$ and have nothing more to do with it. In this case **either** $n-1$ is in the subset **or** it is not.

This process can be continued until we throw the number $r+2$ out of the set $X$ and the numbers $1$ to $r+1$ are left in $X$, because after that there is only one way of choosing a set with $r+1$ elements. Now, by the rule of sum, we must add together $\binom nr$, $\binom{n-1}r$, $\ldots$, $\binom rr$, and hence the claim holds.
:::

::: aside c2-03-056
+++ body
Why was the combinatorial argument longer this time? All the same, if you want to find the identity for yourself, it may still be better to learn the combinatorial argument. (The identity takes its name from the shape of the cells that are added up in Khayyam's triangle: a slanting handle with a bent blade at the end.)
+++ more_label
A one-line proof
+++ more
Ask: *who is the greatest element of the subset?* If the greatest element is $k+1$, we take the other $r$ elements from $\{1,\ldots,k\}$: $\binom kr$ ways, and $k$ runs from $r$ to $n$. The same proof, in one line!
:::

::: paragraph c2-03-057
+++ text
The results stated so far were about the numbers of combinations, that is, $\binom nk$. Similar results can be proved about $P(n,k)$. We only have to remember that from now on the order matters. Let us look at a few examples together.
:::

::: theorem c2-03-058 {"label": "pascal-p"}
+++ body
$P(n,k)$ satisfies the recurrence relation
$$P(n,k)=kP(n-1,k-1)+P(n-1,k)$$
:::

::: proof c2-03-059 {"of": "thm-pascal-p"}
+++ heading
Algebraic proof
+++ body
We have
$$kP(n-1,k-1)+P(n-1,k)=k\cdot\frac{(n-1)!}{(n-k)!}+\frac{(n-1)!}{(n-1-k)!}=\frac{(k+n-k)\cdot(n-1)!}{(n-k)!}=\frac{n!}{(n-k)!}=P(n,k).$$
:::

::: proof c2-03-060 {"of": "thm-pascal-p"}
+++ heading
Combinatorial proof
+++ body
We want to choose an ordered team of $k$ members from the set $X=\{1,2,\ldots,n\}$ with $n$ elements. This can be done in $P(n,k)$ ways. On the other hand, if we consider $1$, then **either** $1$ is in the chosen ordered team **or** it is not. If $1$ is there, then $1$ can take one of $k$ different places in the ordered team (in $k$ ways), **and** then we must choose the other $k-1$ members, in order, from the $n-1$ other elements (in $P(n-1,k-1)$ ways). And if $1$ is not there, then we must choose all the $k$ members we want from the $n-1$ other elements (in $P(n-1,k)$ ways). So the claim follows from the rule of sum.
:::

::: paragraph c2-03-061
+++ text
The above theorem can be used to build something like Khayyam's triangle. In this triangle, to write the $k$th number in the $n$th row we must add $k$ times the $(k-1)$th number of the $(n-1)$th row to the $k$th number of the $(n-1)$th row. The following program builds both triangles.
:::

::: code c2-03-062 {"lang": "python", "runnable": true}
+++ code
N = 8                                  # change the number of rows
C = [[1]]                              # Khayyam's triangle
P = [[1]]                              # the triangle of P(n,k)
for n in range(1, N):
    C.append([1] + [C[n-1][k-1] + C[n-1][k] for k in range(1, n)] + [1])
    P.append([1] + [k * P[n-1][k-1] + P[n-1][k] for k in range(1, n)] + [P[n-1][n-1] * n])

w = len(str(C[-1][len(C[-1]) // 2])) + 1
for row in C:
    print(" " * (w * (N - len(row)) // 2) + "".join(str(x).center(w) for x in row))
print()
for row in P:
    print(row)
:::

::: theorem c2-03-063 {"label": "two-out-p"}
+++ body
$P(n,k)$ satisfies the recurrence relation
$$P(n,k)=k(k-1)P(n-2,k-2)+2kP(n-2,k-1)+P(n-2,k)$$
:::

::: proof c2-03-064 {"of": "thm-two-out-p"}
+++ heading
Algebraic proof
+++ body
Using the previous theorem we have
$$\begin{aligned}
&k(k-1)P(n-2,k-2)+2kP(n-2,k-1)+P(n-2,k)\\
&\quad=k\bigl[(k-1)P(n-2,k-2)+P(n-2,k-1)\bigr]+\bigl[kP(n-2,k-1)+P(n-2,k)\bigr]\\
&\quad=kP(n-1,k-1)+P(n-1,k)=P(n,k).
\end{aligned}$$
:::

::: proof c2-03-065 {"of": "thm-two-out-p"}
+++ heading
Combinatorial proof
+++ body
We have a company of $n$ people, and we want to choose an ordered team of $k$ people from it. This can be done in $P(n,k)$ ways. We take two people out of the company and keep the other $n-2$. We call these two people $1$ and $2$. **Either** $1$ and $2$ are both in the team, **or** $1$ is in it but $2$ is not, **or** $2$ is in it but $1$ is not, **or** neither of them is in the team.

- If $1$ and $2$ are in the team, then $1$ must choose one of the $k$ possible places in the team, **and** $2$ must choose one of the $k-1$ remaining places in the team, **and** we must choose the other $k-2$ people of the team, in order, from the other $n-2$ people. This can be done in $k$ **multiplied by** $k-1$ **multiplied by** $P(n-2,k-2)$ ways.
- If $1$ is in the team and $2$ is not, then $1$ must choose one of the $k$ possible places in the team, **and** we must choose the other $k-1$ people of the team from the other $n-2$ people. This can be done in $k$ **multiplied by** $P(n-2,k-1)$ ways.
- If $2$ is in the team and $1$ is not, then in the same way we have $kP(n-2,k-1)$ cases.
- And finally, if $1$ and $2$ are not in the team, then we must choose all the $k$ people of the team from the other $n-2$ people. This can be done in $P(n-2,k)$ ways.

So $P(n,k)$ is equal to the sum of the numbers given in these four cases, and hence the claim holds.
:::

::: paragraph c2-03-066
+++ text
Now you can guess the next results more easily. It is enough to look back a few pages and give an *ordered* version of the earlier results.
:::

::: aside c2-03-067
+++ body
Do try to do this with great care, though, and it is not a bad idea to check the identity you obtain for a few small numbers. The program at the end of this section is there for just this purpose.
:::

::: theorem c2-03-068 {"label": "vandermonde-p"}
+++ body
Let $n$, $k$ and $r$ be any natural numbers with $r\leqslant k\leqslant n$. Then $P(n,k)$ satisfies the relations
$$P(n,k)=\sum_{i=0}^r\binom kiP(r,i)P(n-r,k-i)=\sum_{i=0}^k\binom kiP(r,k-i)P(n-r,i)$$
:::

::: aside c2-03-069
+++ body
Don't be in a hurry! It is true that after this proof comes the combinatorial argument for the theorem, which is much shorter and more beautiful, but do not forget that long proofs, too, have many instructive points in them. Read this proof in peace, and rest assured that nobody can rob you of the pleasure of reading the next one.
:::

::: proof c2-03-070 {"of": "thm-vandermonde-p"}
+++ heading
Algebraic proof
+++ body
It is enough to prove one of the equalities. By a similar argument (or by putting $k-i$ in place of $i$ in one of the identities) the other can be deduced. Put $T(n,k,r)=\sum_i\binom kiP(r,i)P(n-r,k-i)$; we use induction on $r$. For $r=0$ we have $T(n,k,0)=P(n,k)$. Suppose that the claim is true for $r-1$ and all $n$ and $k$. Applying @thm-pascal-p to $P(r,i)$, and @thm-absorb in the form $i\binom ki=k\binom{k-1}{i-1}$, we have
$$\begin{aligned}
T(n,k,r)&=\sum_i\tbinom ki\,iP(r-1,i-1)P(n-r,k-i)+\sum_i\tbinom kiP(r-1,i)P(n-r,k-i)\\
&=k\sum_j\tbinom{k-1}jP(r-1,j)P\bigl((n-1)-(r-1),(k-1)-j\bigr)+\sum_i\tbinom kiP(r-1,i)P\bigl((n-1)-(r-1),k-i\bigr)\\
&=k\,T(n-1,k-1,r-1)+T(n-1,k,r-1)=kP(n-1,k-1)+P(n-1,k)=P(n,k).
\end{aligned}$$
:::

::: proof c2-03-071 {"of": "thm-vandermonde-p"}
+++ heading
Combinatorial proof
+++ body
We have a company of $n$ people, of whom $r$ are girls and the rest are boys. We want to choose an ordered team of $k$ people. This can be done in $P(n,k)$ ways. We set out $k$ chairs for the $k$ places we have in the team and number them from $1$ to $k$. The number of girls in the team may be $i$, where $i$ is **either** $0$ **or** $1$ **or** $\ldots$ **or** $r$.

From among the $k$ chairs we choose $i$, without order, for the girls (in $\binom ki$ ways) **and** from among the girls we choose an ordered team of $i$ people to sit on the chosen chairs (in $P(r,i)$ ways) **and** from among the boys, of whom there are $n-r$, we choose the rest of the team, that is, $k-i$ people, in order, to sit on the remaining chairs (in $P(n-r,k-i)$ ways). Hence the claim holds.
:::

::: paragraph c2-03-072
+++ text
By now you should have seen the advantages of combinatorial proof: the proofs can be understood, there is no need to learn them by heart, and you do not even need to learn the results themselves by heart. But the computer has something to say too: any identity that you guess, test it for a few hundred small values before you try to prove it. The following program checks the main identities of this section; add your own identity to the list.
:::

::: code c2-03-073 {"lang": "python", "runnable": true}
+++ code
from math import comb as C, perm as P

checks = {
    "sym":        lambda n, k, r: C(n, k) == C(n, n - k),
    "pascal":     lambda n, k, r: k < 1 or C(n, k) == C(n-1, k-1) + C(n-1, k),
    "vandermonde":lambda n, k, r: C(n, k) == sum(C(r, i) * C(n-r, k-i) for i in range(r + 1)),
    "subteam":    lambda n, k, r: sum(C(n, j) * C(j, r) for j in range(r, n + 1)) == C(n, r) * 2 ** (n - r),
    "absorb":     lambda n, k, r: k < 1 or k * C(n, k) == n * C(n-1, k-1),
    "trinomial":  lambda n, k, r: C(n, k) * C(k, r) == C(n, r) * C(n-r, k-r),
    "hockey":     lambda n, k, r: sum(C(j, r) for j in range(r, n + 1)) == C(n + 1, r + 1),
    "pascal-P":   lambda n, k, r: k < 1 or P(n, k) == k * P(n-1, k-1) + P(n-1, k),
    "vander-P":   lambda n, k, r: P(n, k) == sum(C(k, i) * P(r, i) * P(n-r, k-i) for i in range(r + 1)),
}
N = 25
for name, f in checks.items():
    ok = all(f(n, k, r) for n in range(1, N) for k in range(0, n + 1) for r in range(0, k + 1))
    print(f"{name:12s}", "ok" if ok else "FAILS")
:::

::: paragraph c2-03-074
+++ text
We bring this section to an end right here. We must leave some things for the exercises. It would be a pity if you were to miss this pleasure.
:::

## c2-04 | 2.4 | Nobody Sits in Their Own Place

::: quote c2-04-000
+++ years
1916–2006
+++ text
Don't just read it; fight it! Ask your own questions, look for your own examples, discover your own proofs. Is the hypothesis necessary? Is the converse true? What happens in the classical special case? What about the degenerate cases? Where does the proof use the hypothesis?
+++ author
Paul Richard Halmos
:::

::: paragraph c2-04-001
+++ text
In this section we try out various examples that are solved with the help of the principle of induction, the rule of sum and the rule of product. We intend to throw all the provisions we have gathered into the battle with a problem at one go. We begin with simpler examples and gradually put more complicated ones to the test.
:::

::: example c2-04-002 {"label": "no-two-heads"}
+++ body
We have $n$ identical coins. Each coin has a head and a tail. We want to put these $n$ coins side by side in a row in such a way that no two heads are next to each other. In how many ways can this be done?
+++ sol
If we denote tails by $0$ and heads by $1$, then we want to find the number of $n$-digit codes with the digits $0$ and $1$ in which no two neighbouring digits are both $1$. For the first $4$ values of $n$ the possibilities are
$$\begin{aligned}&0,\ 1\\&00,\ 01,\ 10\\&000,\ 001,\ 010,\ 100,\ 101\\&0000,\ 0001,\ 0010,\ 0100,\ 0101,\ 1000,\ 1001,\ 1010.\end{aligned}$$
If we denote the answer to the problem by $a_n$, a little investigation shows that the first values of $a_n$ are
$$a_1=2,\ a_2=3,\ a_3=5,\ a_4=8,\ a_5=13,\ a_6=21,\ a_7=34,\ \ldots$$
This sequence seems to behave like the Fibonacci sequence, but how can we prove this conjecture of ours? To put it more precisely, if $\{F_n\}$ is the Fibonacci sequence beginning with $F_0=1$ and $F_1=1$ (Section 1.4), we conjecture that $a_n=F_{n+1}$. We prove this conjecture by induction.

The claim is obvious for $n=1$ and $n=2$. Suppose that the claim holds for $n$ and $n-1$, and that we have $n+1$ coins. We place the leftmost coin **either** tails up **or** heads up. If the leftmost coin shows tails, then by the induction hypothesis the other $n$ coins can be placed in $a_n=F_{n+1}$ ways. But if the leftmost coin shows heads, then the second coin from the left *must* show tails, and by the induction hypothesis the other $n-1$ coins will be placed in $a_{n-1}=F_n$ ways. So by the rule of sum we have
$$a_{n+1}=a_n+a_{n-1}=F_{n+1}+F_n=F_{n+2}.$$
Hence the claim holds.
+++ voice
From counting a few cases to a conjecture, and from the conjecture to a proof
:::

::: aside c2-04-003
+++ body
*There are* $10$ *kinds of people in the world: those who know numbers in base* $3$*, those who don't, and those who think that* $10$ *must mean either the number ten or the number* $2=(10)_2$*!* 😜
:::

::: example c2-04-004 {"label": "digits134"}
+++ body
Using the digits $1$, $3$ and $4$, we want to make numbers whose digits add up to $n$. We may repeat digits, and we may also leave some digit out altogether. In how many ways can this be done?
+++ sol
For the first $6$ values of $n$ the possibilities are
$$\begin{aligned}&1\\&11\\&111,\ 3\\&1111,\ 13,\ 31,\ 4\\&11111,\ 113,\ 131,\ 311,\ 14,\ 41\\&111111,\ 1113,\ 1131,\ 1311,\ 3111,\ 33,\ 114,\ 141,\ 411.\end{aligned}$$
If we call the answer to the problem $a_n$, a little investigation gives us the first few values of $a_n$:
$$a_1=1,\ a_2=1,\ a_3=2,\ a_4=4,\ a_5=6,\ a_6=9,\ a_7=15,\ a_8=25,\ a_9=40,\ a_{10}=64,\ a_{11}=104,\ a_{12}=169,\ \ldots$$
Can you make a conjecture? Let us see whether the rule of sum can be of any help.

When we write a number whose digits add up to $n$, its leftmost digit is **either** $1$ **or** $3$ **or** $4$.

- If the leftmost digit is $1$, the sum of the remaining digits must be $n-1$. This can be done in $a_{n-1}$ ways;
- if the leftmost digit is $3$, the sum of the remaining digits must be $n-3$. This can be done in $a_{n-3}$ ways;
- and finally, if the leftmost digit is $4$, the sum of the remaining digits must be $n-4$. This can be done in $a_{n-4}$ ways.

So by the rule of sum we conclude that $a_n=a_{n-1}+a_{n-3}+a_{n-4}$ (with the convention that $a_0=1$, for the "number with no digits", and $a_{-1}=a_{-2}=a_{-3}=0$).

But the first few values of $a_n$ may have led you to other conjectures. For example, one can say that
$$\begin{aligned}a_{2n+1}&=a_{2n}+a_{2n-1},\\a_{2n+2}&=a_{2n+1}+a_{2n}+(-1)^{n+1},\\a_{2n}&=F_n^2,\\a_{2n+1}&=F_{n+1}^2-F_n^2+(-1)^n,\end{aligned}$$
where $F_n$ is the $n$th term of the Fibonacci sequence. (Look at $a_{12}=169=13^2$!)

We prove the first two claims by induction. For $n=1$ the claim is obvious. Suppose that the claim holds for $n$. Using the relation $a_n=a_{n-1}+a_{n-3}+a_{n-4}$, which has been proved, we have
$$a_{2(n+1)+1}=a_{2n+3}=a_{2n+2}+(a_{2n}+a_{2n-1})=a_{2n+2}+a_{2n+1}.$$
So the induction claim holds. For the second claim too the case $n=1$ is obvious, and if the claim holds for $n$, then we have
$$a_{2(n+1)+2}=a_{2n+4}=a_{2n+3}+(a_{2n+1}+a_{2n})=a_{2n+3}+a_{2n+2}-(-1)^{n+1}=a_{2n+3}+a_{2n+2}+(-1)^{(n+1)+1}.$$
So this claim holds as well.

To prove the other two claims, however, we need some properties of the Fibonacci sequence. Note that once the third claim has been proved, the fourth can easily be deduced from it with the help of the second.
:::

::: aside c2-04-005
+++ body
Can you write down the explicit value of $a_n$ directly, without using its earlier values? Also, if the fourth claim is proved, we can easily deduce the third from it.
:::

::: code c2-04-006 {"lang": "python", "runnable": true}
+++ code
from itertools import product

def count_strings(n, digits=(1, 3, 4), prefix=""):
    # really builds all the strings, digit by digit
    if n == 0:
        return 1
    return sum(count_strings(n - d, digits, prefix + str(d)) for d in digits if d <= n)

def fib(n):                                  # F_0 = F_1 = 1
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a

a = [count_strings(n) for n in range(1, 21)]
print("a_1..a_20:", a)
print("coins (no two heads) :", [sum("11" not in "".join(w) for w in product("01", repeat=n)) for n in range(1, 11)])
print("F_2..F_11            :", [fib(n + 1) for n in range(1, 11)])
print("a_2n = F_n^2 ?", all(a[2*n - 1] == fib(n) ** 2 for n in range(1, 11)))
:::

::: paragraph c2-04-007
+++ text
We shall come back to this example. For the moment we turn to a few results about the Fibonacci sequence.
:::

::: paragraph c2-04-008
+++ text
Consider the matrix $F=\begin{bmatrix}1&1\\1&0\end{bmatrix}$. We have
$$F^2=\begin{bmatrix}1&1\\1&0\end{bmatrix}\begin{bmatrix}1&1\\1&0\end{bmatrix}=\begin{bmatrix}2&1\\1&1\end{bmatrix},\qquad F^3=\begin{bmatrix}3&2\\2&1\end{bmatrix},\qquad F^4=\begin{bmatrix}5&3\\3&2\end{bmatrix}.$$
We conjecture that $F^n=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$, and we prove this conjecture by induction.
:::

::: aside c2-04-009
+++ body
If you have not met matrices before, don't worry too much. It is enough to know that we call every $n\times m$ table of numbers an $n\times m$ *matrix*. Here we have to do only with $2\times 2$ matrices. The product of two $2\times2$ matrices is defined by
$$\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}a'&b'\\c'&d'\end{bmatrix}=\begin{bmatrix}aa'+bc'&ab'+bd'\\ca'+dc'&cb'+dd'\end{bmatrix}$$
Also, the *determinant* of the matrix $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$, denoted by $\det(A)$, is defined to be $ad-bc$. We know that $\det(AB)=\det(A)\det(B)$.
:::

::: theorem c2-04-010 {"label": "fib-matrix"}
+++ body
Let $F=\begin{bmatrix}1&1\\1&0\end{bmatrix}$. Then
$$F^n=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$$
where $F_n$ is the $n$th term of the Fibonacci sequence and $F_{-1}=0$.
:::

::: proof c2-04-011 {"of": "thm-fib-matrix"}
+++ body
For $n=1$ the claim is obvious. Suppose that the claim holds for $n-1$. We have
$$F^n=F^{n-1}F=\begin{bmatrix}F_{n-1}&F_{n-2}\\F_{n-2}&F_{n-3}\end{bmatrix}\begin{bmatrix}1&1\\1&0\end{bmatrix}=\begin{bmatrix}F_{n-1}+F_{n-2}&F_{n-1}\\F_{n-2}+F_{n-3}&F_{n-2}\end{bmatrix}=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$$
and so the claim holds.
:::

::: aside c2-04-012
+++ body
Do the same thing with other matrices, and try out other recurrence relations.
:::

::: paragraph c2-04-013
+++ text
This result brings the following interesting consequences with it.
:::

::: theorem c2-04-014 {"label": "fib-add"}
+++ body
Let $F_n$ be the $n$th term of the Fibonacci sequence. Then for all $n$ and $m$ we have
$$F_nF_m+F_{n-1}F_{m-1}=F_{n+m}.$$
:::

::: proof c2-04-015 {"of": "thm-fib-add"}
+++ body
Since $F^nF^m=F^{n+m}$, we have
$$\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}\begin{bmatrix}F_m&F_{m-1}\\F_{m-1}&F_{m-2}\end{bmatrix}=\begin{bmatrix}F_{n+m}&F_{n+m-1}\\F_{n+m-1}&F_{n+m-2}\end{bmatrix}.$$
Now if we look at the entry in the first row and the first column on the two sides of the equality, there is the claim before our eyes.
:::

::: paragraph c2-04-016
+++ text
We can also prove the above result by induction on $n$.
:::

::: proof c2-04-017 {"of": "thm-fib-add"}
+++ heading
An inductive proof
+++ body
For $n=1$ we have $F_1F_m+F_0F_{m-1}=F_m+F_{m-1}=F_{m+1}$. Now suppose that the claim holds for $n-1$ and *every* $m$. We have
$$F_nF_m+F_{n-1}F_{m-1}=(F_{n-1}+F_{n-2})F_m+F_{n-1}F_{m-1}=F_{n-1}F_{m+1}+F_{n-2}F_m=F_{(n-1)+(m+1)}=F_{n+m}.$$
:::

::: aside c2-04-018
+++ body
We recall that by doing this the claim has been completely proved, and there is no need to prove it once more, for arbitrary $n$, by induction on $m$. Notice that we applied the induction hypothesis to $m+1$; that is why the induction hypothesis has to be "for every $m$".
:::

::: paragraph c2-04-019
+++ text
The matrix trick yields another result as well. It is enough to take the determinant of the expression obtained for $F^n$. The advantage of this way of working is that the results show themselves to us, and we need not know them beforehand; whereas if we want to give an inductive proof of a result, we must know the statement that we wish to prove.
:::

::: theorem c2-04-020 {"label": "cassini"}
+++ title
[Cassini's identity]{.gls key=cassini}
+++ body
If $F_n$ is the $n$th term of the Fibonacci sequence, then
$$F_nF_{n-2}-F_{n-1}^2=(-1)^n.$$
:::

::: proof c2-04-021 {"of": "thm-cassini"}
+++ body
We have
$$F_nF_{n-2}-F_{n-1}^2=\det\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}=\det(F^n)=\det(F)^n=(-1)^n.$$
:::

::: aside c2-04-022
+++ body
In algebra, *Brahmagupta's identity* (Brahmagupta, 598–670), which is sometimes also called Fibonacci's identity, states that
$$(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2=(ac+bd)^2+(ad-bc)^2.$$
By this identity, the set of numbers that can be expressed as a sum of two squares is closed under multiplication. This identity too comes from a determinant: the determinant of $\begin{bmatrix}a&-b\\b&a\end{bmatrix}$ is $a^2+b^2$!
:::

::: history c2-04-023
+++ body
This identity was found in 1680 by Giovanni Domenico Cassini, the Italian-born astronomer of the Paris Observatory. It is famous for the part it plays in the "puzzle of the missing square": an $8\times8$ square is cut into four pieces, and these are put together in such a way that they seem to form a $13\times5$ rectangle; $64$ squares apparently turn into $65$ squares, because $13\cdot5-8^2=1$.
:::

::: paragraph c2-04-024
+++ text
These results have interesting consequences which, although they lie off our main road (that is, the proof of the third claim in @exm-digits134), are remarkable enough for us to mention them here.
:::

::: theorem c2-04-025 {"label": "fib-coprime"}
+++ body
Consecutive terms of the Fibonacci sequence are coprime.
:::

::: proof c2-04-026 {"of": "thm-fib-coprime"}
+++ body
Let $d$ be a common divisor of $F_{n-1}$ and $F_n$. Then $d$ is a divisor of $F_nF_{n-2}-F_{n-1}^2$, and since by the previous theorem this value is $(-1)^n$, $d$ is a divisor of $1$. Hence $d=1$.
:::

::: paragraph c2-04-027
+++ text
One can even prove the following more general result.
:::

::: theorem c2-04-028 {"label": "fib-gcd"}
+++ body
Let $u_n=F_{n-1}$ for every $n\in\mathbb{N}$ (that is, $u_1=u_2=1$, $u_3=2$, $\ldots$). Then for all $n$ and $m$ we have
$$\gcd(u_n,u_m)=u_{\gcd(n,m)},$$
where $\gcd$ means the greatest common divisor.
:::

::: aside c2-04-029
+++ body
By definition, the greatest common divisor of two natural numbers $a$ and $b$ is $d$ if and only if $d$ is a divisor of $a$ and $b$ and, for every other natural number $e$ with $e|a$ and $e|b$, we have $e\leqslant d$. But it is equivalent to say that $d$ is the greatest common divisor of $a$ and $b$ if $d|a$ and $d|b$ and, for every other $e$ with this property, we have $e|d$.
:::

::: proof c2-04-030 {"of": "thm-fib-gcd"}
+++ body
By @thm-fib-add we have $u_{n+1}u_{m+1}+u_nu_m=u_{n+m+1}$, and changing $m$ to $m-1$ in this expression we get
$$u_{n+1}u_{m}+u_nu_{m-1}=u_{n+m}.\qquad(*)$$
In the statement of the theorem we may assume that $m\leqslant n$, and since the claim is obvious for $m=n$, we assume that $m<n$. We prove the claim by strong induction on $n$. For $n=2$ the claim is obvious. Suppose that the claim holds for every number smaller than $n$. By $(*)$ we can write
$$u_{n-m+1}u_m+u_{n-m}u_{m-1}=u_n.\qquad(**)$$
So $\gcd(u_{n-m},u_m)\,|\,u_n$. On the other hand, $\gcd(u_{n-m},u_m)\,|\,u_m$. Hence
$$\gcd(u_{n-m},u_m)\ \big|\ \gcd(u_n,u_m).\qquad(\dagger)$$
Again, by $(**)$ we have $u_n-u_{n-m+1}u_m=u_{n-m}u_{m-1}$. So $\gcd(u_n,u_m)\,|\,u_{n-m}u_{m-1}$. But $\gcd(u_n,u_m)$ is a factor of $u_m$, and since by the above theorem $u_m$ and $u_{m-1}$ are coprime, $\gcd(u_n,u_m)$ is coprime to $u_{m-1}$ too, and so $\gcd(u_n,u_m)\,|\,u_{n-m}$. Hence
$$\gcd(u_n,u_m)\ \big|\ \gcd(u_{n-m},u_m).\qquad(\ddagger)$$
Now from $(\dagger)$ and $(\ddagger)$ it follows that $\gcd(u_{n-m},u_m)=\gcd(u_n,u_m)$. But $\max\{n-m,m\}<n$, and so by the strong induction hypothesis we conclude that $\gcd(u_{n-m},u_m)=u_{\gcd(n-m,m)}$. Consequently
$$\gcd(u_n,u_m)=\gcd(u_{n-m},u_m)=u_{\gcd(n-m,m)}=u_{\gcd(n,m)}.$$
:::

::: paragraph c2-04-031
+++ text
If you compare this proof with the Euclidean algorithm for finding the greatest common divisor, you will see the resemblance: the step $\gcd(n,m)=\gcd(n-m,m)$ in the indices is the very step $\gcd(u_n,u_m)=\gcd(u_{n-m},u_m)$ in the values. The program below tests this theorem and the earlier identities for large values.
:::

::: code c2-04-032 {"lang": "python", "runnable": true}
+++ code
from math import gcd

def mat_mul(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def mat_pow(A, n):                 # fast powers: about log n multiplications
    R = [[1, 0], [0, 1]]
    while n:
        if n & 1: R = mat_mul(R, A)
        A = mat_mul(A, A); n >>= 1
    return R

F = {-1: 0, 0: 1, 1: 1}
for i in range(2, 200): F[i] = F[i-1] + F[i-2]

print(mat_pow([[1, 1], [1, 0]], 10), "=", [[F[10], F[9]], [F[9], F[8]]])
print("F_n F_m + F_n-1 F_m-1 = F_n+m :", all(F[n]*F[m] + F[n-1]*F[m-1] == F[n+m] for n in range(1, 90) for m in range(1, 90)))
print("Cassini                      :", all(F[n]*F[n-2] - F[n-1]**2 == (-1)**n for n in range(1, 199)))
u = lambda n: F[n - 1]
print("gcd(u_n, u_m) = u_gcd(n,m)   :", all(gcd(u(n), u(m)) == u(gcd(n, m)) for n in range(1, 150) for m in range(1, 150)))
print("F_1000 has", len(str(mat_pow([[1, 1], [1, 0]], 1000)[0][0])), "digits")
:::

::: paragraph c2-04-033
+++ text
But the result that we need in order to continue the argument of @exm-digits134 is the following.
:::

::: theorem c2-04-034 {"label": "fib-3"}
+++ body
Let $F_n$ be the $n$th term of the Fibonacci sequence. Then
$$3F_{n+1}^2=F_{n+2}^2+F_n^2+2\cdot(-1)^{n+1}.$$
:::

::: proof c2-04-035 {"of": "thm-fib-3"}
+++ body
By @thm-cassini we have
$$\begin{aligned}F_{n+2}^2+F_n^2-3F_{n+1}^2&=(F_{n+1}+F_n)^2+F_n^2-3F_{n+1}^2=2F_n^2+2F_{n+1}F_n-2F_{n+1}^2\\&=2F_n(F_{n+1}+F_n)-2F_{n+1}^2=2(F_nF_{n+2}-F_{n+1}^2)=2\cdot(-1)^{n+2}=2\cdot(-1)^n.\end{aligned}$$
:::

::: paragraph c2-04-036
+++ text
Now we turn to the proof of the third claim of @exm-digits134. The interesting thing is that, although the proof of the third claim will yield the fourth, we are nevertheless obliged to prove the third and the fourth claims of that example together, so that our induction step may go through. In other words, to make the argument *easier* we had better make the claim of the problem *harder*! This may seem strange, but in inductive proofs such a situation does sometimes arise. Since in an inductive argument the claim of the problem turns into the induction hypothesis, it sometimes pays to make the claim harder, because by doing so we have in fact made our hypothesis stronger. Look at the proof below, and remember it as a stratagem for solving inductive problems.
+++ voice
Make the claim harder, and the proof becomes easier
:::

::: aside c2-04-037
+++ body
The trick that is used in proving the next theorem is very important. Do not forget it. (Pólya called it the *inventor's paradox*: the more ambitious plan may have more chances of success.)
:::

::: theorem c2-04-038 {"label": "digits134"}
+++ body
Let $a_n$ be the number of numbers that are made with all or some of the digits $1$, $3$ and $4$ and whose digits add up to $n$. Then $a_{2n}=F_n^2$, where $F_n$ is the $n$th term of the Fibonacci sequence.
:::

::: aside c2-04-039
+++ body
Can you generalise the statement of the theorem? If we had used other digits instead of $1$, $3$ and $4$, what results could we have proved? (The function `count_strings` in the above program has a parameter `digits`!)
:::

::: proof c2-04-040 {"of": "thm-digits134"}
+++ body
Instead, we take the following two claims together as the $P(n)$ of our inductive proof:
$$a_{2n}=F_n^2,\qquad a_{2n+1}=F_{n+1}^2-F_n^2+(-1)^n.$$
$P(1)$ holds, because $a_2=1=F_1^2$ and $a_3=2=F_2^2-F_1^2+(-1)^1$. Suppose that $P(n)$ holds. By what was proved in @exm-digits134 we have
$$a_{2(n+1)}=a_{2n+1}+a_{2n}+(-1)^{n+1}=F_{n+1}^2-F_n^2+(-1)^n+F_n^2+(-1)^{n+1}=F_{n+1}^2.$$
Notice that it was by assuming the truth of the second claim of $P(n)$ that we were able to prove the first claim of $P(n+1)$. Also, by @thm-fib-3 we have
$$\begin{aligned}a_{2(n+1)+1}&=a_{2n+2}+a_{2n+1}=F_{n+1}^2+F_{n+1}^2-F_n^2+(-1)^n\\&=F_{n+2}^2-F_{n+1}^2+2\cdot(-1)^{n+1}-(-1)^{n+1}=F_{(n+1)+1}^2-F_{n+1}^2+(-1)^{n+1}.\end{aligned}$$
Notice once more that it was by using the first claim of $P(n+1)$, which we had just proved, that we were able to prove the second claim of $P(n+1)$.
:::

::: paragraph c2-04-041
+++ text
Read this argument several times, and see how the claims contained in $P(n)$ come to each other's aid to yield $P(n+1)$. We cannot prove each of the claims contained in $P(n)$ separately by an inductive process.
:::

::: aside c2-04-042
+++ body
In a horse race it has been announced that the prize goes to the horse that reaches the finishing line last of all! What can we do to get the race run? On these terms everyone may well stand still where they are, so as to be last and collect the prize.
+++ more_label
One way
+++ more
Swap the riders round! Let each rider mount someone else's horse; now everyone wants the *others'* horse to get there sooner. 😉
:::

::: paragraph c2-04-043
+++ text
We still believe that it is seeing different examples that gives skill in solving problems; otherwise, learning proof by contradiction, induction and the rules of sum and product is not at all hard. So let us try our hand at more problems. As the most beautiful specimen of all, we solve the problem of *derangements*.
:::

::: definition c2-04-044 {"label": "derangement"}
+++ body
Consider the people $1$ to $n$ and chairs that are numbered from $1$ to $n$. If the people sit on the chairs in such a way that nobody is sitting in their own place, then we say that we have a [derangement]{.gls key=derangement} of these people. (To derange is to throw into disorder, and derangement stands opposite arrangement.)
:::

::: paragraph c2-04-045
+++ text
In other words, a permutation is a derangement if all the numbers have appeared in its cycle notation. We recall that in cycle notation the numbers that were mapped to themselves did not appear; that is, if a number was going to stand all alone in a pair of brackets, we left it out. So, for example, for $n=7$ the permutation $(1~3~6)(2~5)(4~7)$ is a derangement, whereas the permutation $(1~4~2~5)(3~7)$ is not, because $6$ is sitting in its own place.
:::

::: aside c2-04-046
+++ body
In the problem of the number of derangements we want to write $n$ numbers in the form of several cycles, with at least two numbers in each cycle. If we were to write $n$ numbers as a union of several *sets*, with at least two numbers in each set, how many ways would there be?
:::

::: paragraph c2-04-047
+++ text
The problem of finding the number of derangements of $n$ letters is another interesting problem in whose solution the principle of induction and the rules of sum and product are used.
:::

::: theorem c2-04-048 {"label": "derangement"}
+++ body
Let $D_n$ be the number of derangements of $n$ letters. Then
$$D_n=(n-1)(D_{n-1}+D_{n-2}).$$
+++ voice
Derangements: a friend who swaps places
:::

::: proof c2-04-049 {"of": "thm-derangement"}
+++ body
Suppose that we have $n$ people with the numbers $1$ to $n$, and $n$ chairs with the numbers $1$ to $n$. Consider person number $1$. This person chooses a friend from among the other $n-1$ people (in $n-1$ ways) and sits on the friend's chair, **and** one of the following two things happens (we call the friend of $1$ by the name $i$):

- $1$ says to $i$: I am sitting in your place, **and** you sit in mine, **and** let the others, $n-2$ people in number, sit in a deranged way (in $D_{n-2}$ ways);
- **or** $1$ says to $i$: I am sitting in your place, but don't you sit in mine! In this case we leave $1$ and chair number $i$ out of the discussion, take the label off chair $1$, and stick the label $i$ on it (we can do such a thing, because chair $i$ is no longer in the discussion). Now $n-1$ people are left, and *nobody must sit in their own place*: for $i$ was not to sit on chair number $1$, and since the number of this chair is now $i$, we may say that $i$ must not sit on his *own* chair. So the $n-1$ people that we have must sit in a deranged way (in $D_{n-1}$ ways).

So by the rule of product and the rule of sum we can say that $D_n$ is equal to $n-1$ (the number of ways of choosing $i$) **multiplied by** the sum of $D_{n-2}$ (the number of cases in which $1$ and $i$ swap places with each other) **and** $D_{n-1}$ (the number of cases that arise after person $1$ and chair $i$ have been put aside and the label $i$ has been stuck on chair $1$).
:::

::: corollary c2-04-050 {"label": "derangement2"}
+++ body
Let $D_n$ be the number of derangements of $n$ letters. Then
$$D_n=nD_{n-1}+(-1)^n.$$
:::

::: aside c2-04-051
+++ body
Notice that the number of all permutations, that is, $n!$, satisfies the relation $n!=n\cdot(n-1)!$. Isn't this similarity between $n!$ and $D_n$ interesting? Does this similarity imply that $D_n$ is only one unit less or more than $n!$?
+++ more_label
Answer
+++ more
No! The error of $\pm1$ at each step is multiplied by $n$ and piles up. In fact $D_n/n!$ tends to $1/e\approx0.3679$: about $37$ per cent of permutations are derangements, and $D_n$ is the integer nearest to $n!/e$.
:::

::: proof c2-04-052 {"of": "cor-derangement2"}
+++ body
We prove the claim by induction. For $n=2$ it is obvious ($D_1=0$ and $D_2=1$). Suppose that the claim holds for $n-1$, that is, $D_{n-1}=(n-1)D_{n-2}+(-1)^{n-1}$. By the above theorem we have
$$D_n=(n-1)D_{n-1}+(n-1)D_{n-2}=(n-1)D_{n-1}+D_{n-1}-(-1)^{n-1}=nD_{n-1}+(-1)^n.$$
:::

::: history c2-04-053
+++ body
This problem was posed by Pierre Rémond de Montmort in his book *Essay d'analyse sur les jeux de hazard* (1708) under the name "problème des rencontres", the problem of coincidences: we turn up two packs of cards face to face, card by card; what is the probability that no two identical cards are turned up at the same time? Montmort and Nicolaus Bernoulli solved it about the year 1713, and Euler took it up again later.
:::

::: lab c2-04-054
+++ title
Deranged Chairs
+++ body
Choose the number of people. Every time you press "New permutation", the people sit down at random on the chairs, and the cycle notation of the permutation is written out; those who are sitting in their own place are coloured. With "A hundred times" measure the proportion of derangements and compare it with $1/e$.
:::

::: code c2-04-055 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations
from math import factorial, e

def D_brute(n):                       # goes through all n! permutations
    return sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))

D = [1, 0]
for n in range(2, 21):
    D.append((n - 1) * (D[n-1] + D[n-2]))

print("brute force :", [D_brute(n) for n in range(1, 9)])
print("recurrence  :", D[1:9])
print("D_n = n D_n-1 + (-1)^n :", all(D[n] == n * D[n-1] + (-1) ** n for n in range(1, 21)))
for n in (5, 10, 15):
    print(n, D[n], round(factorial(n) / e), D[n] / factorial(n))
:::

::: paragraph c2-04-056
+++ text
In Section 2.2, when we met the $m$-nomial expansion, we raised the question of the number of terms in this expansion. The question that really arises is in how many ways a natural number $n$ can be written as a sum of $k$ numbers. We take up this question and others like it, along with the consequences that can be drawn from their solutions, in the rest of this section. What we learn here is the alphabet of $9$ important counting questions, which we shall examine in the coming chapters.
:::

::: example c2-04-057 {"label": "flowers1"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop in such a way that we buy at least one flower of each kind. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
If we denote the number of flowers of the $i$th kind by $x_i$, then what we really want is to write $13$ in the form $x_1+x_2+x_3+x_4+x_5$, where the $x_i$ are natural numbers. Clearly the two answers $13=2+3+5+2+1$ and $13=2+3+5+1+2$, for example, are considered different, because in the first we buy $2$ flowers of the fourth kind and $1$ of the fifth, whereas in the second we buy $1$ flower of the fourth kind and $2$ of the fifth.

So we must see in how many ways we can write $13$ as a sum of $5$ natural numbers. If we represent the number $13$ by $13$ identical balls, then the first answer above, for example, can be shown as
$$\circ\circ\,|\,\circ\circ\circ\,|\,\circ\circ\circ\circ\circ\,|\,\circ\circ\,|\,\circ$$
while the second answer is given by
$$\circ\circ\,|\,\circ\circ\circ\,|\,\circ\circ\circ\circ\circ\,|\,\circ\,|\,\circ\circ$$
Here the numbers of balls separated by the walls, which have the shape $|$, are equal, from left to right, to $x_1$ to $x_5$ (@fig-stars).

So we can say that the number of ways of choosing the flowers is equal to the number of ways in which $4$ identical walls can be put between $13$ identical balls so that no two walls are side by side (and no wall is at either end). The number of walls is $4$ because the walls have in fact taken the places of the signs $+$ in the expression $x_1+x_2+x_3+x_4+x_5$, and the reason why no two walls are side by side is that no $x_i$ is equal to $0$.

But in how many ways can $4$ walls be put between $13$ balls so that no two walls are side by side? In fact we can say that the number of places where a wall is allowed is $12$ (between $13$ balls we have $12$ gaps), and we want to choose $4$ different places from among them. The order does not matter, because the walls are taken to be identical. So the number of ways is the number of combinations of $12$ things taken $4$ at a time, that is, $\binom{12}4=495$.
:::

::: figure c2-04-058 {"label": "stars", "image": "local:stars"}
+++ caption
Buying $13$ flowers of $5$ kinds: $2+3+5+2+1$. The walls have settled in $4$ of the $12$ gaps between the balls.
+++ alt
Thirteen balls and four walls
:::

::: aside c2-04-059
+++ body
If one of the kinds of flowers has wilted and we do not want to buy any flower of that kind, how many ways are there?
+++ more_label
Answer
+++ more
$\binom{12}3=220$; the same problem with $4$ kinds of flowers.
:::

::: paragraph c2-04-060
+++ text
This can be generalised as follows.
:::

::: theorem c2-04-061 {"label": "natural"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers is $\binom{n-1}{k-1}$.
:::

::: proof c2-04-062 {"of": "thm-natural"}
+++ body
Suppose that we have $n$ identical balls and want to put $k-1$ walls between them. As we saw in the example above, the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers is exactly the number of ways of putting these $k-1$ walls between these $n$ balls. Between the balls we have $n-1$ places to choose from, out of which we want to choose $k-1$ places for the walls, and we note that the order does not matter. This number is $\binom{n-1}{k-1}$.
:::

::: aside c2-04-063
+++ body
If, under the same condition, we were to put down the walls first and then the balls, would the problem be solved just as easily? We must certainly arrive at the same answer either way.
:::

::: paragraph c2-04-064
+++ text
Now let us see how many ways are possible if we are allowed to choose no flower at all of some kinds.
:::

::: example c2-04-065 {"label": "flowers2"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
If we proceed by the same method of balls and walls (known in other books as "stars and bars"), this time we must count the ways in which $4$ identical walls and $13$ identical balls can stand side by side (without the restriction that no two walls be next to each other).

To count this number we can imagine that we have put $17$ chairs side by side, and that the balls are to choose $13$ places and sit down; the remaining chairs belong to the walls. The order in choosing $13$ places out of $17$ for the balls does not matter, because the balls are identical. So the number we want is $\binom{17}{13}=2380$. (Of course it makes no difference if we imagine that it is the walls that are to choose $4$ places; $\binom{17}4$ is the same $2380$.)
:::

::: theorem c2-04-066 {"label": "arith"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in whole numbers (that is, nonnegative integers) is
$$\binom{n+k-1}n=\binom{n+k-1}{k-1}.$$
:::

::: aside c2-04-067
+++ body
If, in this theorem and the previous one, the order of writing the $x_i$ does not matter, how many ways are there? (This is the question of *partitions of integers*, and it has no simple answer. Wait for the coming chapters.)
:::

::: proof c2-04-068 {"of": "thm-arith"}
+++ body
We want to put $n$ identical balls and $k-1$ identical walls side by side, where the walls may stand next to each other. If we take $n+k-1$ places and the balls choose $n$ places for themselves, then, since the balls are identical and the order does not matter, the answer is $\binom{n+k-1}n$.
:::

::: paragraph c2-04-069
+++ text
There is another trick for proving the above result, and it is an instructive one.
:::

::: proof c2-04-070 {"of": "thm-arith"}
+++ heading
Second proof
+++ body
Instead of writing $n$ as a sum of $k$ whole numbers, we can write $n+k$ as a sum of $k$ natural numbers in the form $y_1+\cdots+y_k$, and then take one unit away from each $y_i$, so that $n$ is written in the form $(y_1-1)+\cdots+(y_k-1)$. Now if we take $x_i$ to be $y_i-1$, we have found a solution of $n=x_1+\cdots+x_k$ in whole numbers, and this correspondence is one-to-one. So the number we want is equal to the number of solutions of the equation $n+k=y_1+\cdots+y_k$ in *natural* numbers. By @thm-natural we know that this number is $\binom{n+k-1}{k-1}$.
:::

::: paragraph c2-04-071
+++ text
And now the answer to the question of Section 2.2: the terms of the expansion of $(a_1+\cdots+a_m)^n$ are of the form $a_1^{k_1}\cdots a_m^{k_m}$ with $k_1+\cdots+k_m=n$, so their number is $\binom{n+m-1}{m-1}$. For $m=3$ and $n=4$ this number is $\binom62=15$, just what the program had shown.
:::

::: paragraph c2-04-072
+++ text
The second proof is important in that it gives us a trick for answering the following question.
:::

::: example c2-04-073 {"label": "flowers3"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop in such a way that we buy at least two flowers of the first kind, at least three of the fourth kind, and at least one of each of the other kinds. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
Let $y_1=x_1-1$, $y_2=x_2$, $y_3=x_3$, $y_4=x_4-2$ and $y_5=x_5$. Then the $y_i$ are natural numbers and we can write
$$13=x_1+x_2+x_3+x_4+x_5=(y_1+1)+y_2+y_3+(y_4+2)+y_5.$$
So if we find the number of solutions of $10=y_1+y_2+y_3+y_4+y_5$ in natural numbers, we have found the answer to the problem. This number is $\binom{10-1}{5-1}=\binom94=126$.
:::

::: paragraph c2-04-074
+++ text
But if there is an upper limit on buying flowers of some particular kind (say, if we stipulate that *at most* three flowers of the third kind are to be bought), what must we do?
:::

::: aside c2-04-075
+++ body
Don't be in a hurry. We shall get to the answer to this question too, but not in this chapter. To answer it we need another principle: the principle of inclusion and exclusion, the subject of the next chapter.
:::

::: paragraph c2-04-076
+++ text
What has been examined in these few results is called a [composition]{.gls key=composition} (or ordered partition) of a natural number $n$ into $k$ natural numbers. Two questions naturally arise here: if the order of writing does not matter, what is the answer? And what if the order does matter, but the number of the $x_i$ is not specified? For the moment we take up the second question. This delicious dish is not meant to be swallowed at one gulp!
:::

::: paragraph c2-04-077
+++ text
The question is in how many ways a natural number can be written as a sum of one or more natural numbers, where the order matters. At first you may think that this question is the same as asking for the number of ways of writing $n$ in the form $x_1+\cdots+x_n$ (notice that we have taken the number of variables to be $n$, not $k$), where the $x_i$ may also be zero. There is a subtle point here. Let us compare the two problems for $n=4$.
:::

::: example c2-04-078 {"label": "four"}
+++ body
Write down all the possible compositions of $4$ as a sum of natural numbers, and all the solutions of the equation $4=x_1+x_2+x_3+x_4$ in whole numbers.
+++ sol
The compositions of $4$ are
$$1+1+1+1,\quad 1+1+2,\quad 1+2+1,\quad 2+1+1,\quad 2+2,\quad 1+3,\quad 3+1,\quad 4,$$
whereas the solutions of the equation $4=x_1+x_2+x_3+x_4$ in whole numbers are
$$0+0+0+4,\quad 0+0+1+3,\quad 0+0+2+2,\quad 0+1+1+2,\quad 1+1+1+1$$
and all those obtained by interchanging the terms that appear in these. We know that the total number of these is
$$\binom{4+4-1}4=\frac{7!}{4!\,3!}=35.$$
The composition $1+2+1$ corresponds to all four of the solutions $1+2+1+0$, $1+2+0+1$, $1+0+2+1$ and $0+1+2+1$; the zeros create empty places which have no meaning in a composition. That is why $8\neq35$.
:::

::: paragraph c2-04-079
+++ text
This example shows the difference between the two questions, perhaps more clearly than any argument, and throws light on the subtle point we mentioned. Now we find the number of compositions by three methods.
:::

::: theorem c2-04-080 {"label": "compositions"}
+++ body
The number of ways of writing $n$ as a sum of one or more natural numbers, where the order matters, is $2^{n-1}$.
:::

::: aside c2-04-081
+++ body
And what if the order does not matter?
:::

::: proof c2-04-082 {"of": "thm-compositions"}
+++ body
If we want to write $n$ as a sum of one or more natural numbers, the number of these numbers can be $1$ **or** $2$ **or** $\ldots$ **or** $n$. The number of ways in which $n$ can be written as a sum of $k$ natural numbers is $\binom{n-1}{k-1}$. So by the rule of sum, the number we want is
$$\sum_{k=1}^n\binom{n-1}{k-1}=\sum_{\ell=0}^{n-1}\binom{n-1}\ell=2^{n-1}$$
:::

::: paragraph c2-04-083
+++ text
To be able to understand the above proof one must know the rule of sum, know the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers, be able to change the index of a sigma, and finally be familiar with the binomial expansion. Someone who has all these various facts at their command may well go for such a proof. But look at the second proof.
:::

::: proof c2-04-084 {"of": "thm-compositions"}
+++ heading
Second proof
+++ body
Suppose that we have written $n$ in the form $x_1+\cdots+x_k$. We build an $n$-digit code which, starting from the left, has $x_1$ times $1$, $x_2$ times $0$, $x_3$ times $1$, and goes on in this way as far as $x_k$. (For example, for $13=2+3+5+2+1$ we build the code $1100011111001$.) So the number we want is equal to the number of ways in which we can build $n$-digit codes with the digits $0$ and $1$ whose leftmost digit is always $1$. The number of such codes is equal to the number of codes of length $n-1$ with the digits $0$ and $1$, because the leftmost digit is not for us to choose and is always $1$. But the number of codes of length $n-1$ with the digits $0$ and $1$ is $2^{n-1}$ (@exm-codes).
:::

::: aside c2-04-085
+++ body
Every proof has a beauty of its own. If you are learning or teaching something, try to learn all the ways of tackling it; but if you want to show your superiority over others in a contest, always use the most beautiful and the shortest way you know.
:::

::: paragraph c2-04-086
+++ text
For such a proof to occur to someone, they must be familiar with the problem of the number of $n$-digit codes, and must use the idea of turning a problem into a familiar one. But let us see what the third solution is like.
:::

::: proof c2-04-087 {"of": "thm-compositions"}
+++ heading
Third proof
+++ body
To write $n$ as a sum of several natural numbers, we take $n$ identical balls and put walls between them. The number of walls can be anything from $0$ to $n-1$. So in each of the $n-1$ gaps between the balls we can **either** put a wall **or** not ($2$ cases), and since there are $n-1$ gaps between the balls, the number we want is $2^{n-1}$.
:::

::: paragraph c2-04-088
+++ text
This proof is for people who know nothing at all but the rule of product! Notice that not even the rule of sum has been used in any essential way in it. Do not forget that learning new tricks and new facts must not make you put aside the ways that are simple, short and inventive and that make no appeal to advanced theorems. Every solution has its own beauty. Even long proofs can be instructive, because they show another approach to the solution. What matters is that you learn from every proof a pattern for solving other problems. Whether solutions are short or long is not important. What is important is the golden key that lies hidden in the depths of every argument.
:::

::: lab c2-04-089
+++ title
Balls and Walls
+++ body
Choose $n$ and $k$, and say whether the cells may be left empty or not. The lab shows all the arrangements of balls and walls one by one (or plays them automatically) and writes the corresponding sum beside each of them; at the end compare their number with $\binom{n-1}{k-1}$ or $\binom{n+k-1}{k-1}$.
:::

::: code c2-04-090 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import comb

def solutions(n, k, low=1):            # all the solutions of x1+...+xk = n with xi >= low
    if k == 1:
        return [(n,)] if n >= low else []
    return [(x,) + rest for x in range(low, n + 1) for rest in solutions(n - x, k - 1, low)]

n, k = 13, 5                           # change n and k
print("natural   :", len(solutions(n, k, 1)), comb(n - 1, k - 1))
print("arithmetic:", len(solutions(n, k, 0)), comb(n + k - 1, k - 1))
print("flowers3  :", sum(1 for x in solutions(n, k, 1) if x[0] >= 2 and x[3] >= 3), comb(9, 4))

compositions = [sum(len(solutions(m, j, 1)) for j in range(1, m + 1)) for m in range(1, 13)]
print("compositions of 1..12:", compositions)
:::

::: paragraph c2-04-091
+++ text
The next example is about the computation of the Catalan numbers. We recall that *Catalan's problem* (@exm-catalan) asked for the number of ways in which $n$ different variables can be multiplied together and the expression showing their product can be bracketed.
:::

::: example c2-04-092 {"label": "catalan-number"}
+++ title
Computing the Catalan numbers
+++ body
If in Catalan's problem all the variables are equal to one another, what is the number of different bracketings?
+++ sol
When the number of variables is $n$, we denote this number by $C_{n-1}$ and call it a [Catalan number]{.gls key=catalan}. (In fact $C_n$ is the number of different bracketings of identical variables in which multiplication appears $n$ times.)

As we saw in @exm-catalan, if we denote the number of different bracketings for $n$ different variables by $O_n$, then $O_{n+1}=2(2n-1)O_n$. But when the variables are taken to be the same, every $n!$ distinct cases (which differ only in the order in which the variables are written) turn into a single case, and so $C_{n-1}=\frac{O_n}{n!}$. We claim that
$$C_n=\frac1{n+1}\binom{2n}n.$$
We prove this claim by induction. For $n=1$ the claim is obvious. Suppose that the claim holds for $n-1$. We have
$$C_{n}=\frac{O_{n+1}}{(n+1)!}=\frac{2(2n-1)}{n+1}\cdot\frac{O_n}{n!}=\frac{2(2n-1)}{n+1}\cdot\frac1n\binom{2n-2}{n-1}=\frac{2(2n-1)\,(2n-2)!}{(n+1)\,n\,(n-1)!\,(n-1)!}=\frac{(2n)!}{(n+1)\,n!\,n!}=\frac1{n+1}\binom{2n}n.$$
:::

::: aside c2-04-093
+++ body
From this relation it is not so clear that the $C_n$ are natural numbers. Prove that $C_n$ is equal to $\binom{2n}n-\binom{2n}{n-1}$, and conclude that the $C_n$ are natural numbers. Of course, from the definition of $C_n$ we knew beforehand that these numbers must be natural.
:::

::: paragraph c2-04-094
+++ text
The next example is another specimen of turning a problem into a familiar one. This example shows how, by a simple one-to-one correspondence, instead of counting the elements of one set we can find the number of elements of another set, which is easily computed.
:::

::: example c2-04-095 {"label": "grid"}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares of size $1\times1$ ($n$ rows and $m$ columns). We have put a counter in the bottom left-hand corner square of this rectangle (we call this square $A$). We can move the counter square by square, to the right or upwards, until it reaches the top right-hand corner square of the rectangle (we call this square $B$). How many paths are there for getting to this point?
+++ sol
In every path that we take from $A$ to $B$ there are a number of moves to the right and a number of moves upwards. To be more precise, $m-1$ steps to the right and $n-1$ steps upwards.

If we denote a move to the right by $R$ and a move upwards by $U$, every path can be represented as a word with $m-1$ letters $R$ and $n-1$ letters $U$, where the letters $R$ and $U$ can come side by side in any order (@fig-grid). So we can count the sequences with $(m-1)+(n-1)$ terms that consist of $m-1$ times $R$ and $n-1$ times $U$. If we put out $m+n-2$ chairs and the letters $R$ choose $m-1$ places, without regard to order, this number will be $\binom{m+n-2}{m-1}$.
:::

::: figure c2-04-096 {"label": "grid", "image": "local:grid"}
+++ caption
A path in a $4\times6$ rectangle from $A$ to $B$, and the word corresponding to it, $RRURRUUR$: five $R$s and three $U$s. The number of paths is $\binom85=56$.
+++ alt
A four by six grid with a staircase path
:::

::: aside c2-04-097
+++ body
If moving diagonally, from bottom left to top right, is also allowed, how many ways are there? (These numbers are called the *Delannoy numbers*.)
:::

::: quote c2-04-098 {"image": "local:gauss.jpg"}
+++ years
1777–1855
+++ text
The total number of Dirichlet's publications is not large: jewels are not weighed on a grocery scale.
+++ author
Carl Friedrich Gauss
:::

::: paragraph c2-04-099
+++ text
In @exm-squares we counted the squares inside an $n\times n$ square, and we raised the question of the number of rectangles inside an $n\times m$ rectangle. Now we can answer this question.
:::

::: example c2-04-100 {"label": "rectangles"}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares of size $1\times1$. How many rectangles are there in this rectangle?
+++ sol
This rectangle is formed by horizontal and vertical lines. If we denote the horizontal lines, from top to bottom, by $0$, $1$, $\ldots$, $n$ and the vertical lines, from left to right, by $0$, $1$, $\ldots$, $m$, then to specify a rectangle it is enough to specify two horizontal lines and two vertical lines (without regard to order) and to thicken these four lines so that they show the border of a rectangle. But out of the $n+1$ horizontal lines two can be chosen in $\binom{n+1}2$ ways, **and** out of the $m+1$ vertical lines two can be chosen in $\binom{m+1}2$ ways. So the number of rectangles is $\binom{n+1}2\binom{m+1}2$. For example, a chessboard has $\binom92^2=1296$ rectangles.
:::

::: code c2-04-101 {"lang": "python", "runnable": true}
+++ code
from math import comb
from functools import lru_cache

@lru_cache(None)
def paths(i, j):                     # the number of paths to the square (i, j)
    if i == 0 or j == 0:
        return 1
    return paths(i - 1, j) + paths(i, j - 1)

n, m = 4, 6                          # change the size of the rectangle
print("paths     :", paths(n - 1, m - 1), comb(n + m - 2, m - 1))
rects = sum(1 for r1 in range(n) for r2 in range(r1, n) for c1 in range(m) for c2 in range(c1, m))
print("rectangles:", rects, comb(n + 1, 2) * comb(m + 1, 2))

def parenthesizations(k):            # all the bracketings of k identical variables
    if k == 1:
        return ["x"]
    return ["(" + a + b + ")" for i in range(1, k) for a in parenthesizations(i) for b in parenthesizations(k - i)]
print("Catalan   :", [len(parenthesizations(k)) for k in range(1, 11)])
print("formula   :", [comb(2 * c, c) // (c + 1) for c in range(10)])
:::

::: paragraph c2-04-102
+++ text
Now see how you can grapple with the exercises.
:::

## c2-05 | 2.5 | Exercises

::: quote c2-05-000
+++ years
1887–1985
+++ text
If there is a problem you can't solve, then there is an easier problem you can solve: find it.
+++ author
George Pólya
:::

::: paragraph c2-05-001
+++ text
You may be able to find a way of answering the questions below. That is not enough. What matters is that you should be able to generalise the results. Always ask yourself whether a more general result can be stated and proved. On the other hand, you may not be able to answer some of the questions. This should not worry you. Although you have learnt good tricks for facing problems, they may not be enough for answering every question in this field. It is no bad idea to look into other books, and after a while to come back to these exercises with your hands full, so that you can get the better of them.
:::

::: paragraph c2-05-002
+++ text
For the exercises that have a numerical answer we have asked for a numerical instance, so that you can test your answer; but find the general answer too! The exercises that carry the label *code* you should also try out with a short program; the programs in the text of this chapter are a good starting point.
:::

::: heading c2-05-003
+++ title
Subsets and codes
:::

::: exercise c2-05-004 {"answer": "243", "tol": "0", "tags": ["pure"]}
+++ body
Let $B$ be a fixed subset of $X=\{1,\ldots,n\}$. How many $A$ are there with $A\subseteq B$? Use this to find the number of pairs $(A,B)$ with $A\subseteq B\subseteq X$. Can you find in the same way the number of $(A_1,\ldots,A_k)$ with $A_1\subseteq\cdots\subseteq A_k\subseteq X$?
+++ hints
If $|B|=j$, then we have $2^j$ choices for $A$. Now $B$ has **either** $0$ elements **or** $1$ element **or** $\ldots$; compute the sum $\sum_j\binom nj2^j$ by the binomial expansion.
+++ prompt
The number of pairs $(A,B)$ for $n=5$:
:::

::: exercise c2-05-005 {"answer": "35", "tol": "0", "tags": ["pure", "omath"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. How many $k$-element subsets of $X$ are there in which the difference of any two elements is at least $2$? We call such sets $2$-*separated*.
+++ hints
If $a_1<a_2<\cdots<a_k$ are the elements of the set, consider $b_i=a_i-(i-1)$.
---
The answer is $\binom{n-k+1}k$. This is the same as counting the coins of @exm-no-two-heads when the number of heads is $k$.
+++ prompt
The number of $2$-separated subsets with $4$ elements for $n=10$:
:::

::: exercise c2-05-006 {"answer": "1001", "tol": "0", "tags": ["pure", "omath"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. How many $k$-element subsets of $X$ are there in which the difference of any two elements is at least $m$? We call such sets $m$-*separated*.
+++ hints
This time consider $b_i=a_i-(m-1)(i-1)$. The answer is $\binom{n-(m-1)(k-1)}k$.
+++ prompt
For $n=20$, $k=4$ and $m=3$:
:::

::: exercise c2-05-007 {"tags": ["pure"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. Prove that the number of subsets of $X$ that contain $k$ is equal to the number of those that do not contain $k$.
+++ hints
Find a function that takes each subset containing $k$ to a subset without $k$ and is one-to-one and onto.
:::

::: exercise c2-05-008 {"tags": ["pure"]}
+++ body
Prove that the number of subsets of $X=\{1,\ldots,n\}$ whose greatest element is $k$ is $2^{k-1}$, and conclude that $\sum_{k=0}^{n-1}2^k=2^n-1$.
:::

::: exercise c2-05-009 {"answer": "220", "tol": "0", "tags": ["pure", "code"]}
+++ body
Find the number of triples $(i,j,k)$ with $1\leqslant i\leqslant j\leqslant k\leqslant n$.
+++ hints
$i-1$, $j-i$, $k-j$ and $n-k$ are whole numbers whose sum is $n-1$. Or: $(i,j+1,k+2)$ are three distinct numbers from $\{1,\ldots,n+2\}$.
+++ prompt
For $n=10$:
:::

::: exercise c2-05-010 {"answer": "245", "tol": "0", "tags": ["pure"]}
+++ body
We have $5$ books on combinatorics, $13$ books on number theory and $10$ books on graph theory, all of them different. In how many ways can we choose $2$ books from among them that are not on the same subject?
:::

::: exercise c2-05-011 {"answer": "50", "tol": "0", "tags": ["pure", "omath"]}
+++ body
$n$ people are sitting round a table. In how many ways can $k$ of them be chosen so that no two people sitting side by side are chosen?
+++ hints
Either person $1$ is chosen or not. In each case "open up" the table so that it turns into a queue, and use the exercise on $2$-separated sets.
---
The answer is $\binom{n-k-1}{k-1}+\binom{n-k}k=\frac n{n-k}\binom{n-k}k$.
+++ prompt
For $n=10$ and $k=3$:
:::

::: exercise c2-05-012 {"answer": "1458", "tol": "0", "tags": ["cs", "new"]}
+++ body
Show that the number of pairs $(A,B)$ with $A,B\subseteq\{1,\ldots,n\}$ and $A\cap B=\varnothing$ is $3^n$. Then find the number of pairs $(A,B)$ with $|A\cap B|=1$. (In programming, subsets are represented by binary numbers, and $A\cap B=\varnothing$ means `A & B == 0`. This count turns up in the analysis of algorithms that loop over all the subsets of subsets.)
+++ hints
For the second case: choose the common element **and** distribute the other elements as in the first case: $n\cdot3^{n-1}$.
+++ prompt
The number of pairs $(A,B)$ with $|A\cap B|=1$ for $n=6$:
:::

::: exercise c2-05-013 {"answer": "126", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many four-digit numbers are there whose digits are strictly increasing from left to right (like $1358$)? What if we change "strictly increasing" to "decreasing" (not necessarily strictly)?
+++ hints
A strictly increasing number is determined by the *set* of its digits, and zero cannot be in it.
---
In the decreasing case, the digits are chosen from $\{0,\ldots,9\}$ with repetition, and only the number $0000$ has to be thrown out: $\binom{13}4-1=714$.
+++ prompt
The number of four-digit numbers with strictly increasing digits:
:::

::: exercise c2-05-014 {"answer": "126", "tol": "0", "tags": ["algorithm", "oinf", "code", "new"]}
+++ body
We arrange the $k$-element subsets of $\{1,\ldots,n\}$ in *lexicographic* order, the order of a dictionary (for example, for $n=4$ and $k=2$: $12,13,14,23,24,34$). Write an algorithm that finds the rank of a given subset without building the list, and an algorithm that, conversely, builds the subset from its rank.
+++ hints
The subsets that come before $\{a_1<\cdots<a_k\}$ are: those whose first element is less than $a_1$, plus those that begin with $a_1$ and whose second element is less than $a_2$, and so on. The size of each group is given by binomial coefficients.
+++ prompt
The rank of $\{2,5,7,9\}$ among the $4$-element subsets of $\{1,\ldots,10\}$ (the first one has rank $1$):
:::

::: heading c2-05-015
+++ title
Permutations
:::

::: exercise c2-05-016 {"answer": "90", "tol": "0", "tags": ["pure", "code"]}
+++ body
We call an $n\times n$ matrix with entries $0$ and $1$ a *permutation matrix* if the number $1$ appears only once in each of its rows and each of its columns. Find the number of permutation matrices. How many $n\times n$ matrices with entries $0$ and $1$ are there in which the number $1$ appears exactly twice in each row and each column?
+++ hints
A permutation matrix is just a permutation: row $i$ says on which chair person $i$ sits.
---
For the second case, find a recurrence relation. The first values are $0,1,6,90,2040,\ldots$.
+++ prompt
The number of $4\times4$ matrices with two $1$s in each row and column:
:::

::: exercise c2-05-017 {"answer": "297200", "tol": "0", "tags": ["pure", "code", "research"]}
+++ body
Prove that the number of $n\times n$ matrices with entries $0$ and $1$ in which the number $1$ appears $3$ times in each row and each column is
$$6^{-n}\sum_{a+b+c=n}\frac{(-1)^b\,(n!)^2\,(b+3c)!\,2^a3^b}{a!\,b!\,(c!)^2\,6^c}.$$
Can you find a recurrence relation that determines this number?
+++ hints
Before trying to prove it, test the formula for $n\leqslant6$ with a program that counts all the matrices (row by row, keeping the number of $1$s in each column). Why is the answer for $n=5$ equal to the answer of the previous exercise?
---
(2026 edition) In the earlier editions this formula appeared with a misprint: instead of $(n!)^2$ we had written $n!$. A program gives away such mistakes at once.
+++ prompt
The value for $n=6$:
:::

::: exercise c2-05-018 {"answer": "295", "tol": "0", "tags": ["pure", "code"]}
+++ body
How many permutations of $n$ numbers are there that consist of exactly $k$ cycles? (We recall that we do not write the brackets that contain only one number, and so we want to find the number of permutations that consist of exactly $k$ cycles with at least two elements.)
+++ hints
First choose the numbers that sit in their own places; the others form a derangement with $k$ cycles. Find a recurrence relation like @thm-derangement for the derangements with $k$ cycles.
+++ prompt
For $n=6$ and $k=2$:
:::

::: exercise c2-05-019 {"answer": "210", "tol": "0", "tags": ["pure"]}
+++ body
Find the number of permutations of the numbers $1$, $\ldots$, $n$ that consist of one cycle with $k$ elements (the other numbers sitting in their own places).
+++ hints
Choose the $k$ elements of the cycle **and** seat them round a circle. How many seatings round the circle are the same?
+++ prompt
For $n=7$ and $k=4$:
:::

::: exercise c2-05-020 {"answer": "2436571", "tol": "0", "tags": ["algorithm", "oinf", "code"]}
+++ body
We have arranged the permutations of the numbers $1$, $\ldots$, $n$ in lexicographic order ($12\ldots n$ is the first and $n\ldots21$ the last). Find the $k$th permutation among these $n!$ permutations.
+++ hints
The first $(n-1)!$ permutations begin with $1$, the next $(n-1)!$ with $2$, and so on. So the first digit is obtained by dividing $k-1$ by $(n-1)!$.
+++ prompt
The $1000$th permutation of $1,\ldots,7$ (write the digits one after another):
:::

::: exercise c2-05-021 {"answer": "6720", "tol": "0", "tags": ["pure"]}
+++ body
Let $a_1\ldots a_m$ be a permutation whose terms $a_i$ have been chosen from the numbers $1$ to $n$. How many permutations of the numbers $1$, $\ldots$, $n$ are there in which the permutation $a_1\ldots a_m$ appears in this same order (but not necessarily consecutively)? For example, if $n=8$ and $a_1a_2a_3=274$, then $12367458$ is a permutation in which $274$ has appeared, although these numbers do not come one right after another.
+++ prompt
For $n=8$ and $m=3$:
:::

::: exercise c2-05-022 {"tags": ["algorithm", "code"]}
+++ body
Let $a_1\ldots a_m$ be a permutation whose terms $a_i$ have been chosen from the numbers $1$ to $n$. Among the permutations of the numbers $1$, $\ldots$, $n$ in which the permutation $a_1\ldots a_m$ appears in this same order (but not necessarily consecutively), which is the $k$th permutation (in lexicographic order)?
:::

::: exercise c2-05-023 {"answer": "541", "tol": "0", "tags": ["pure", "code"]}
+++ body
$5$ horses are running in a horse race. In how many ways can these horses reach the finishing line? (Note that several horses may arrive together.)
+++ hints
If $h_n$ is the answer for $n$ horses, think of the group of horses that come *first* together: $h_n=\sum_{k=1}^n\binom nkh_{n-k}$ with $h_0=1$.
:::

::: exercise c2-05-024 {"answer": "16", "tol": "0", "tags": ["pure"]}
+++ body
Let $a_1\ldots a_n$ be a permutation of $X=\{1,\ldots,n\}$ and $A\subseteq X$. We say that the permutation $a_1\ldots a_n$ *splits* the set $A$ if we can find $a_i$, $a_j$ and $a_k$ such that $1\leqslant i<j<k\leqslant n$ and $a_i,a_k\in A$ but $a_j\notin A$. (For example, the permutation $13542$ splits the set $\{1,2,3\}$ but does not split the set $\{3,4,5\}$.) For a given set $A$, how many permutations are there that split $A$? For a given permutation $a_1\ldots a_n$, how many sets are there that are split by this permutation?
+++ hints
Count the permutations that do *not* split $A$: the elements of $A$ are side by side. If $|A|=a$, glue the elements of $A$ together.
---
For the second question: the sets that are not split are exactly the empty set and the "intervals" $\{a_i,a_{i+1},\ldots,a_j\}$.
+++ prompt
The number of sets that a permutation of $\{1,\ldots,5\}$ splits:
:::

::: exercise c2-05-025 {"tags": ["omath"]}
+++ body
Let $A_1$, $\ldots$, $A_{n-2}$ be subsets of $X=\{1,\ldots,n\}$ that have at least $2$ elements and at most $n-1$ elements. Prove that there is a permutation of $X$ that splits all the $A_i$.
+++ hints
By induction on $n$. Find an element of $X$ that appears in "few" of the sets, and put it at the end of the permutation.
:::

::: exercise c2-05-026 {"answer": "15", "tol": "0", "tags": ["omath"]}
+++ body
$2n$ people want to put their valuables in a chest, to fit locks to this chest, and to give some of the people the keys of some of the locks, in such a way that any $n$ of them can open the chest but no $n-1$ of them can do so. What is the least number of locks that we must fit to the chest, and to which person or persons must we give the key of each lock?
+++ hints
First solve the problem for $4$ people.
---
For each group of $n-1$ people there must be a lock whose key none of them has but *all* the others have. Show that two different groups cannot share a lock. The answer is $\binom{2n}{n-1}$.
+++ prompt
The least number of locks for $6$ people:
:::

::: exercise c2-05-027 {"tags": ["pure"]}
+++ body
Prove that every permutation can be written as a product of cycles of two elements.
+++ hints
$(a_1~a_2~\cdots~a_k)=(a_1~a_k)(a_1~a_{k-1})\cdots(a_1~a_2)$ (composing from right to left).
:::

::: exercise c2-05-028 {"answer": "76", "tol": "0", "tags": ["pure", "code"]}
+++ body
Consider a permutation $a_1\ldots a_n$ of $X=\{1,\ldots,n\}$. We know that we can regard this permutation as a one-to-one and onto function $\sigma$ from $X$ to itself. If $\sigma(\sigma(i))=i$ for every $1\leqslant i\leqslant n$, then we say that the permutation $\sigma$ is *self-inverse* (an involution). Let $t_n$ be the number of self-inverse permutations of $X$. Prove that $t_{n+1}=t_n+nt_{n-1}$. Show that $t_n$ can also be obtained from the explicit formula
$$t_n=\sum_{k=0}^{\lfloor n/2\rfloor}\binom n{2k}\frac{(2k)!}{2^kk!}$$
+++ hints
The cycle notation of a self-inverse permutation has only cycles of two elements. The number $n+1$ is either in its own place or has swapped places with one of the $n$ other numbers.
+++ prompt
The value of $t_6$:
:::

::: exercise c2-05-029 {"tags": ["pure"]}
+++ body
Let $p_n(k)$ be the number of permutations of $n$ people in which exactly $k$ of them are sitting in their own places.

1. Prove that $p_n(k)=\binom nkD_{n-k}$, where $D_{n-k}$ is the number of derangements of $n-k$ numbers.
2. Conclude that $p_n(n-1)=0$.
3. Prove that $\sum_{k=0}^np_n(k)=n!$.
4. Prove that $\sum_{k=1}^nk\cdot p_n(k)=n!$.
5. Conclude that $D_n=\sum_{k=2}^n(k-1)\cdot p_n(k)$.
+++ hints
For part 4, count the pairs (a permutation, one of its fixed points) twice: first choose the fixed point.
:::

::: exercise c2-05-030 {"answer": "0.367879", "tol": "0.000001", "tags": ["research", "code", "new"]}
+++ body
The ratio $D_n/n!$ is the probability that a random permutation is a derangement. Using @cor-derangement2, show that
$$\frac{D_n}{n!}=\sum_{k=0}^n\frac{(-1)^k}{k!},$$
and conclude that this ratio tends to $1/e$. (In the next chapter you will obtain this same formula again by the principle of inclusion and exclusion.) Run the lab "Deranged Chairs" a hundred times and compare the result with this number.
+++ hints
Divide the relation $D_n=nD_{n-1}+(-1)^n$ by $n!$: $\frac{D_n}{n!}-\frac{D_{n-1}}{(n-1)!}=\frac{(-1)^n}{n!}$.
+++ prompt
The value of $D_{10}/10!$ to six decimal places:
:::

::: exercise c2-05-031 {"answer": "945", "tol": "0", "tags": ["pure"]}
+++ body
In how many ways can $2n$ people be divided into $n$ groups of $2$? If we want to divide $kn$ people into $n$ groups of $k$, how many ways are there?
+++ hints
Line the people up in a queue and take every two consecutive people as a group. How many times is each division counted?
---
The answers are $\frac{(2n)!}{2^nn!}$ and $\frac{(kn)!}{(k!)^nn!}$.
+++ prompt
The number of ways of dividing $10$ people into $5$ groups of two:
:::

::: exercise c2-05-032 {"answer": "768", "tol": "0", "tags": ["pure"]}
+++ body
We have $n$ couples (husband and wife) whom we want to seat round a circular table so that each wife is next to her husband. In how many ways can this be done? (Two seatings that can be turned into each other by rotating the table are considered the same.)
+++ hints
Take each couple as a "block": $n$ blocks round the table **and** $2$ cases for each block.
+++ prompt
For $5$ couples:
:::

::: heading c2-05-033
+++ title
Combinatorial identities
:::

::: exercise c2-05-034 {"tags": ["pure"]}
+++ body
From the equalities
$$k\binom nk=n\binom{n-1}{k-1},\qquad(n-k)\binom nk=n\binom{n-1}k$$
by adding the two sides, conclude that
$$\binom nk=\binom{n-1}k+\binom{n-1}{k-1}.$$
Can $n$ be equal to $0$ in this argument?
:::

::: exercise c2-05-035 {"answer": "184756", "tol": "0", "tags": ["pure", "new"]}
+++ body
Prove that $\sum_{k=0}^n\binom nk^2=\binom{2n}n$ (a) by using @thm-vandermonde and (b) by a direct combinatorial argument: from a company of $n$ girls and $n$ boys choose a team of $n$ people.
+++ hints
$\binom nk^2=\binom nk\binom n{n-k}$: $k$ girls **and** $n-k$ boys.
+++ prompt
The value for $n=10$:
:::

::: exercise c2-05-036 {"tags": ["pure"]}
+++ body
Prove that
$$\sum_{k=0}^n\binom{2n+1}k=\sum_{k=0}^n\binom{n+k}k2^{n-k}$$
and conclude that $\sum_{k=0}^n\binom{n+k}k2^{-k}=2^n$.
+++ hints
The left-hand side is half of $2^{2n+1}$ (why?). For the right-hand side, sort the subsets of $\{1,\ldots,2n+1\}$ with at most $n$ elements according to "the $(n+1)$th element that has *not* been chosen".
:::

::: exercise c2-05-037 {"tags": ["pure", "code"]}
+++ body
Prove that for all integers $\ell,m,n\geqslant0$
$$\sum_{k=0}^\ell\binom{\ell-k}m\binom s{k-n}(-1)^k=(-1)^{\ell+m}\binom{s-m-1}{\ell-m-n}.$$
Prove also that the identity
$$\sum_{k=0}^\ell\binom{\ell-k}m\binom{q+k}n=\binom{\ell+q+1}{m+n+1}$$
holds for all $n\geqslant q\geqslant0$.
+++ hints
(2026 edition) In the earlier editions the right-hand side of the first identity appeared as $\binom{s-m-\ell}{\ell-m-n}$, which is wrong. Before proving any identity, test it for small values with the program at the end of Section 2.3.
---
Prove the second identity by a combinatorial proof like the one-line proof of @thm-hockey: sort the $(m+n+1)$-element subsets of $\{0,1,\ldots,\ell+q\}$ according to their $(n+1)$th element in increasing order.
:::

::: exercise c2-05-038 {"answer": "90", "tol": "0", "tags": ["pure", "research"]}
+++ body
Prove that
$$\sum_{k}(-1)^k\binom{a+b}{a+k}\binom{b+c}{b+k}\binom{c+a}{c+k}=\frac{(a+b+c)!}{a!\,b!\,c!}$$
holds for all whole numbers $a$, $b$ and $c$, where the sum is taken over all integers $k$ (that is, from $-\min\{a,b,c\}$ to $\min\{a,b,c\}$). (This identity is known as *Dixon's identity*.)
+++ hints
(2026 edition) In the earlier editions the sum was written from $k=0$, which is not right; for example, for $a=b=c=1$ the sum from $0$ is $8-1=7$, while the right-hand side is $6$. With negative $k$, another term $-1$ is added.
+++ prompt
The value of the two sides for $a=b=c=2$:
:::

::: exercise c2-05-039 {"tags": ["pure"]}
+++ body
Prove that
$$\binom{n-1}{k-1}\binom n{k+1}\binom{n+1}k=\binom{n-1}k\binom{n+1}{k+1}\binom n{k-1}$$
holds for every $1\leqslant k\leqslant n$. Find these six numbers in Khayyam's triangle; they are the vertices of a hexagon round $\binom nk$.
:::

::: exercise c2-05-040 {"answer": "1092", "tol": "0", "tags": ["pure", "code"]}
+++ body
Using the fact that $\binom{\binom k2}2=3\binom{k+1}4$, prove that
$$\sum_{k=0}^n\binom{\binom k2}2\binom{2n-k}n=3\binom{2n+2}{n+5}$$
holds for every $n$.
+++ hints
Use the second identity of three exercises ago.
+++ prompt
The value for $n=6$:
:::

::: exercise c2-05-041 {"tags": ["pure"]}
+++ body
Build a triangle like Khayyam's triangle whose two outer sides are the numbers $1$, $2$, $3$, $4$, $\ldots$ and in which each number is equal to the sum of the two numbers above it. So in the first row we have $1$, in the second row $2~~2$, in the third row $3~~4~~3$ and in the fourth row $4~~7~~7~~4$. If we denote the $k$th number in the $n$th row by $\left(\!\binom nk\!\right)$, we have
$$\left(\!\tbinom nk\!\right)=\left(\!\tbinom{n-1}{k-1}\!\right)+\left(\!\tbinom{n-1}k\!\right),\qquad\left(\!\tbinom n1\!\right)=\left(\!\tbinom nn\!\right)=n.$$
Prove that $\left(\!\binom nk\!\right)=\binom{n+1}k-\binom{n-1}{k-1}$.
:::

::: exercise c2-05-042 {"answer": "8", "tol": "0", "tags": ["omath"]}
+++ body
What is the greatest common divisor of the numbers $\binom{2n}1$, $\binom{2n}3$, $\ldots$, $\binom{2n}{2n-1}$?
+++ hints
Consider the sum of these numbers.
---
The sum is $2^{2n-1}$, so the answer is a power of $2$. Which power? Look at $\binom{2n}1=2n$ too.
+++ prompt
For $n=12$:
:::

::: exercise c2-05-043 {"tags": ["pure", "research"]}
+++ body
Prove that
$$\gcd\left(\tbinom{n-1}{k-1},\tbinom n{k+1},\tbinom{n+1}k\right)=\gcd\left(\tbinom{n-1}k,\tbinom{n+1}{k+1},\tbinom n{k-1}\right)$$
where $\gcd$ means the greatest common divisor. (This result, together with the equality of the products a few exercises ago, is called the *Star of David theorem*: the six numbers round $\binom nk$ form two interlocked triangles.)
:::

::: exercise c2-05-044 {"tags": ["pure"]}
+++ body
We toss a coin $n$ times. Prove that the probability of getting heads $k$ times is $\binom nk/2^n$. Conclude that $\sum_{k=0}^n\binom nk\frac1{2^n}=1$. By an argument of this kind show that $\sum_{k=0}^n\binom{n+k}k\frac1{2^k}=2^n$.
+++ hints
For the last part: two people are tossing a coin; heads is a point for the first, and tails a point for the second. Whoever gets to $n+1$ points sooner is the winner. What is the probability that the first person wins while his opponent has $k$ points?
:::

::: heading c2-05-045
+++ title
Balls and walls
:::

::: exercise c2-05-046 {"answer": "91", "tol": "0", "tags": ["pure", "omath"]}
+++ body
We have $6n$ objects of $3$ different kinds ($2n$ of each kind, where objects of the same kind are identical), which we have divided equally between two people. In how many ways can this be done?
+++ hints
It is enough to know the share of the first person: $(a,b,c)$ with $a+b+c=3n$ and $0\leqslant a,b,c\leqslant2n$. Count all the solutions in whole numbers, and subtract those in which one of the components is greater than $2n$ (why can't two components be so at the same time?).
---
The answer is $3n^2+3n+1$.
+++ prompt
For $n=5$:
:::

::: exercise c2-05-047 {"tags": ["pure", "omath"]}
+++ body
We have $3n+1$ objects, of which $n$ are identical and the rest are distinct. Show that the number of ways in which $n$ objects can be chosen from among them is $2^{2n}$.
+++ hints
If we take $j$ of the identical objects, we take $n-j$ objects from the $2n+1$ distinct ones. Compute $\sum_{i=0}^n\binom{2n+1}i$ with @thm-sym.
:::

::: exercise c2-05-048 {"answer": "20", "tol": "0", "tags": ["omath", "new"]}
+++ body
In how many ways can $10$ identical balls be put into $4$ distinct boxes so that there is an *odd* number of balls in each box?
+++ hints
Put $x_i=2y_i+1$.
:::

::: exercise c2-05-049 {"answer": "56", "tol": "0", "tags": ["pure", "new"]}
+++ body
How many *nondecreasing* functions $f:\{1,\ldots,n\}\to\{1,\ldots,k\}$ are there (that is, with $f(1)\leqslant f(2)\leqslant\cdots\leqslant f(n)$)?
+++ hints
A nondecreasing function is determined by the number of times each value is taken: $x_1+\cdots+x_k=n$ with $x_i\geqslant0$.
+++ prompt
For $n=5$ and $k=4$:
:::

::: exercise c2-05-050 {"answer": "1260", "tol": "0", "tags": ["pure", "new"]}
+++ body
In space, we want to get from the point $(0,0,0)$ to the point $(a,b,c)$ by unit steps in the positive directions of the axes. How many paths are there?
+++ hints
Every path is a word with $a$ letters $X$, $b$ letters $Y$ and $c$ letters $Z$. See the multinomial coefficient (@thm-multinomial).
+++ prompt
For $(a,b,c)=(2,3,4)$:
:::

::: exercise c2-05-051 {"answer": "377407800", "tol": "0", "tags": ["pure", "code"]}
+++ body
What is the coefficient of $x^{19}$ in $(1+x^3+x^7+x^9)^{100}$?
+++ hints
From each of the $100$ brackets we take one of the powers $0$, $3$, $7$ or $9$, and the sum must come to $19$. In how many ways can $19$ be written as a sum of several numbers from $\{3,7,9\}$ (without regard to order)?
---
The equation $3a+7b+9c=19$ has only two solutions in whole numbers: $(a,b,c)=(4,1,0)$ and $(1,1,1)$. For each solution write down the multinomial coefficient $\frac{100!}{a!\,b!\,c!\,(100-a-b-c)!}$, and add them up.
:::

::: heading c2-05-052
+++ title
Fibonacci and recurrence relations
:::

::: exercise c2-05-053 {"answer": "330", "tol": "0", "tags": ["pure", "code"]}
+++ body
Find the number of $n$-digit codes with the digits $0$ and $1$ in which $01$ appears exactly $m$ times.
+++ hints
Look at a code as consecutive blocks of $0$s and $1$s. If $01$ has appeared exactly $m$ times, the number of boundaries between the blocks is $2m$ or $2m\pm1$.
---
The answer is $\binom{n+1}{2m+1}$: add a $1$ at the beginning and a $0$ at the end of the code, and choose the places of the $2m+1$ "changes of digit".
+++ prompt
For $n=10$ and $m=3$:
:::

::: exercise c2-05-054 {"answer": "3344", "tol": "0", "tags": ["pure", "oinf", "code"]}
+++ body
Let $a_n$ be the number of sequences of $n$ digits, with the digits $0$, $1$ and $2$, in which $00$ does not appear. Find a recurrence relation for $a_n$.
+++ hints
The last digit is either $0$ or not. If it is $0$, what can the digit before it be? Answer: $a_n=2a_{n-1}+2a_{n-2}$ with $a_1=3$ and $a_2=8$.
+++ prompt
The value of $a_8$:
:::

::: exercise c2-05-055 {"answer": "89", "tol": "0", "tags": ["oinf", "algorithm", "code", "new"]}
+++ body
In how many ways can a $2\times n$ board be covered with $1\times2$ dominoes? Relate the answer to @exm-no-two-heads. Then write a program that computes the answer for $n=10^{18}$ modulo $10^9+7$. (Problems of this kind are very common in programming contests.)
+++ hints
Either the first column is covered by a vertical domino, or two horizontal dominoes cover the first two columns. The answer is $F_n$.
---
For large $n$ use fast powers of the matrix $F$ (the program of Section 2.4), taking the remainder of the division every time.
+++ prompt
The number of coverings of the $2\times10$ board:
:::

::: exercise c2-05-056 {"answer": "1000010100", "tol": "0", "tags": ["pure", "code"]}
+++ body
In @thm-zeckendorf we saw that every natural number can be written as a sum of distinct terms of the Fibonacci sequence. Prove that if we consider the sequence $\{F_n\}$ from $n=1$ onwards, then this way of writing is unique, provided that no two consecutive Fibonacci numbers appear in the representation of $n$. Thus we can say that every natural number $n$ has a representation in the *Fibonacci base* of the form $b_r\ldots b_1b_0$, in which the values of the digits from right to left are $1$, $2$, $3$, $5$, $8$, $\ldots$ in order, the $b_i$ are $0$ or $1$, and no two of them that are side by side are both $1$. For example, the representation of the number $28$ in the Fibonacci base is $1001010$, because $28=21+5+2$.
+++ hints
If $b_r\ldots b_0$ is the representation of $n$ in the Fibonacci base, define $f(n)$ to be the number whose representation in the Fibonacci base is $b_r\ldots b_00$. (This hint is for the next exercise!)
---
For uniqueness: the sum of any set of nonconsecutive terms the greatest of which is $F_k$ is less than $F_{k+1}$. (See the number of codes in @exm-no-two-heads.)
+++ prompt
The representation of $100$ in the Fibonacci base:
:::

::: exercise c2-05-057 {"tags": ["omath"]}
+++ body
Is there a function $f:\mathbb{N}\to\mathbb{N}$ such that $f(1)=2$ and, for every $n\in\mathbb{N}$, $f(f(n))=f(n)+n$ and $f(n)<f(n+1)$? (International Mathematical Olympiad, 1993)
+++ hints
See the hint of the previous exercise: "add a zero at the end of the Fibonacci representation".
---
Yes. One explicit answer is $f(n)=\lfloor\varphi n+\tfrac12\rfloor$, where $\varphi=\frac{1+\sqrt5}2$.
:::

::: heading c2-05-058
+++ title
Catalan
:::

::: exercise c2-05-059 {"answer": "132", "tol": "0", "tags": ["pure", "code"]}
+++ body
$2n$ points lie on the circumference of a circle. In how many ways can these points be joined to each other in pairs so that no two lines cross?
+++ hints
To which point is point $1$ joined? The resulting chord divides the other points into two groups, each of which must have an even number of points.
+++ prompt
For $12$ points ($n=6$):
:::

::: exercise c2-05-060 {"answer": "42", "tol": "0", "tags": ["pure", "omath", "code"]}
+++ body
In the coordinate plane, we want to get from the point $(0,0)$ to the point $(n,n)$ along a path that goes through points with integer coordinates, always moving to the right or upwards, and never going above the bisector of the first quadrant. In how many ways can we do this? Is this number related to the Catalan numbers? Can you give a combinatorial proof that makes this relation clear?
+++ hints
Subtract the "bad" paths from $\binom{2n}n$. Find the first point at which a bad path reaches the line $y=x+1$, and reflect the rest of the path in this line. The resulting path arrives at $(n-1,n+1)$.
---
So the answer is $\binom{2n}n-\binom{2n}{n-1}=C_n$, the very thing we asked for in the margin of @exm-catalan-number.
+++ prompt
For $n=5$:
:::

::: figure c2-05-061 {"label": "dyck", "image": "local:dyck"}
+++ caption
The fourteen paths from $(0,0)$ to $(4,4)$ that never go above the diagonal: $C_4=14$.
+++ alt
Fourteen staircase paths below the diagonal in four by four grids
:::

::: exercise c2-05-062 {"answer": "1430", "tol": "0", "tags": ["pure", "omath", "new"]}
+++ body
Show that the number of "well-formed" strings of brackets with $n$ pairs of brackets (such as $(()())()$ for $n=4$) is $C_n$, and construct a one-to-one correspondence between these strings and the paths of the previous exercise. Then prove that
$$C_{n+1}=\sum_{k=0}^nC_kC_{n-k}.$$
+++ hints
An opening bracket = a step to the right, a closing bracket = a step upwards. For the recurrence relation: which bracket closes the first bracket?
+++ prompt
The value of $C_8$:
:::

::: exercise c2-05-063 {"answer": "1296", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many rectangles does an $8\times8$ chessboard have? How many of them are not squares?
+++ hints
See @exm-rectangles and @exm-squares.
+++ prompt
The number of all rectangles:
:::
