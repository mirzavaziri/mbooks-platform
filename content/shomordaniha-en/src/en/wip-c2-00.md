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
