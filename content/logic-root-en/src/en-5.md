# Least, Most

## 5.0 Epigraphs

::: حاشیه-نقل‌قول
Among the small there is no smallest, and among the large there is no largest. But there is always something that is smaller and something that is larger.
گوینده: Anaxagoras
:::

## 5.1 Puzzle 1

::: تمرین
We have a chain made up of 21 links. We also have a pair of metal-cutting shears with which we can cut any link of the chain we like, so that the links come apart. We have been lent the shears for half an hour, to cut whichever links we wish. After that half hour, a customer is going to come and buy chain links from us. Only one customer will come, but this customer may ask for anything from 1 link to 21 links. So we have to use the shears, cut some of the links, give the shears back and wait for the customer without knowing how many links they will want. One thing we could do is cut every link, so that we can sell whatever number of links is asked for. The point is that we want to make as few cuts as possible and use the shears less. What is the smallest number of links you need to cut to manage this? (Note that you cannot fold the chain and cut several links with a single cut.)
--- پاسخ
First we give a reason why this cannot be done with one cut, and then we do it with two cuts.

Suppose we could achieve our aim with one cut (assumption for contradiction). Then if we are asked for one link, we can give the customer the very link we have cut. But to be able to give the customer two links, the link we cut must be link number 3 or link number 19, because in any case we need a two-link piece among our pieces. In this way we can also sell 3 links, but selling 4 links is no longer possible.

Now we show that this can be done with two cuts. But which links had we better cut? Here, for the moment, we are not meant to prove anything; rather, we have been asked to do a job, and we intend to think logically so that we can do it properly. Trial and error is not a good method for this job, because there are many ways of choosing 2 links out of 21, and testing every case could take a long time. It is better to think logically to find the method we want.

We are going to cut 2 links. That way we will have no problem selling 1 or 2 links. But what should we do if we are asked for 3 links? If we cut link number 4, then links 1, 2 and 3, which are joined together, will do for selling 3 links. Now we can easily sell anything from 1 link to 5 links. So what should we do to sell 6 links? It is best to have a six-link piece as well. For this, it is best to cut link number 11. Now our pieces are as follows:

1, 2, 3

4

5, 6, 7, 8, 9, 10

11

12, 13, 14, 15, 16, 17, 18, 19, 20, 21.

Now if we set aside the last, ten-link piece, the first four pieces alone let us sell anything from 1 link to 11 links. Then, by adding the last ten-link piece, we can make every number from 1 to 21. For example, to make 17 links, we can make 7 links from the first four pieces, and adding the last ten-link piece gives 17 links.
:::

## 5.2 Puzzle 2

::: تمرین
We have a 12-centimetre ruler on which the numbers 0 and 12 are marked, but no other number is written on it. You may ask us to mark 4 more numbers on the ruler, and then you must be able to measure every length from 1 to 12 centimetres with this ruler. Which numbers do you suggest? (Note that once these numbers have been marked, each length must be measured using the ruler only once.) Can you do this by marking 3 numbers on the ruler other than 0 and 12?
--- پاسخ
To be able to measure a length of 11 centimetres with such a ruler, one of the numbers 1 or 11 must certainly be marked on the ruler, and since it makes no difference which one, one of the numbers we suggest marking on the ruler is 1. Now, to be able to measure 2 centimetres, it is best to have 3 marked, because that way we can measure both 2 and 3. Next, to be able to measure 4 centimetres, it is best to have 7 marked, because once this number is marked we can measure every length from 1 to 7 centimetres. (Note that, for example, 5 centimetres is the distance between 7 and 12.) Now if we mark 11 as well, every length can be measured.

Now we prove that this cannot be done with 3 numbers. Suppose someone could do it by marking 3 numbers, call them a, b and c, where a&lt;b&lt;c (assumption for contradiction). With such a ruler one can measure the lengths

a,b,b-a,c,c-a,c-b,12,12-a,12-b,12-c

These lengths (even assuming they are all different) are 10 lengths, while we want to measure 12 different lengths. So this is impossible with 3 numbers.
:::

## 5.3 Puzzle 3

::: تمرین
Four people standing on one side of a river want to get to the other side. They have to cross a bridge, but the bridge over the river is old and worn, and no more than two people can be on it at any moment. Since it is night and dark, they need a light to cross the river. They have only one lantern, and when two people go across with the lantern, someone has to bring the lantern back. The trouble is that one of them is young and can cross the river in 1 minute, another in 2 minutes, the third in 5 minutes, and the last, who is rather old, needs 10 minutes to cross. If, for example, the second and the fourth cross together, the second must walk slowly out of respect for the fourth, and so these two also need 10 minutes to cross the river. They have been told that in 18 minutes a flood will arrive and destroy the bridge. How can they cross the river?
--- پاسخ
To solve problems like this, people usually use a method called the greedy method. In this method you think only about the job at that very moment, and about what you can do at that moment that gives you the most benefit. There are many problems for which the greedy method turns out to be useful, and on the other hand there are problems for which the greedy method does not work at all. For example, suppose you are playing chess and your opponent puts their queen in front of your pawn so that you can take it. The greedy method tells you that taking it is very good at that moment, but if you do not think greedily and pay attention to the next few moves as well, you realise that it may not be so profitable after all.

There are two ways of thinking greedily to solve this problem. The first is that at every moment you intend to give the job of bringing back the lantern to the first person, so as to waste less time bringing the lantern back. If you think this way, you should send the first and the second across in 2 minutes, the first brings the lantern back in 1 minute, the first and the third go in 5 minutes, the first brings the lantern back in 1 minute, and finally the first and the fourth go to the other side of the river in 10 minutes. This way you need 19 minutes, and in that time the flood arrives and destroys the bridge. So this greedy method does not work.

The other way of thinking greedily about the problem is to try, in the end, to get the third and the fourth across the bridge together. That way, a job that would have taken 10+5 minutes will be done in 10 minutes, and you may manage to solve the problem. But how can the third and the fourth be got across the bridge together? Who should be responsible for bringing the lantern back? One of these two? If you think a little logically, you realise that having the third or the fourth person bring the lantern back is not a good idea at all. So the best thing is to have already sent someone over beforehand, so that when the third and the fourth cross the bridge together, the person who was already there brings the lantern back.

With these explanations we can find the way to solve the problem. It is enough first to get the first and the second across in 2 minutes, then the first brings the lantern back in 1 minute, then get the third and the fourth across in 10 minutes, then the second brings the lantern back in 2 minutes, and finally the first and the second cross the bridge in 2 minutes. This way you need 17 minutes. But why does the problem say that the flood will come in 18 minutes? The point is that these people need 1 minute to find the right method, and then they cross the bridge in 17 minutes!

Once again, it is essential to note that proof by contradiction is not only for proving a statement; sometimes you need to think logically, use proof by contradiction to set aside the methods that do not work, and then find the right way to do the job.
:::

## 5.4 Puzzle 4

::: تمرین
Consider the number 31. We write this number as a sum of several natural numbers and calculate the product of the numbers used. We intend to choose the natural numbers used so that the product we calculate is as large as possible. Which numbers should we use?
--- پاسخ
First we need to see whether it is better to use smaller numbers or larger ones. For example, we can write 31 as 31=25+5+1. Then we get the product 25×5×1. But if, for example, we write 31 as 31=25+3+3, then we get the product 25×3×3. Which case is better?

We can say that the best thing is to use the numbers 1, 2 or 3, because if, for example, we used the number 4 (assumption for contradiction), writing 2+2 instead of 4 makes no difference, and if we used 5, writing 2+3 is better because it gives the product 6, and in the same way, for larger numbers it is clear that, for example, writing (n-2)+2 is better than writing n.

Now let us see how many times it is best to use each of the numbers 1, 2 and 3. If we have used 1 twice, it is better to use the number 2 instead. Also, it is better to use 3 twice instead of using 2 three times, because although 2+2+2=3+3, using 2 three times gives us the product 8, while using 3 twice gives the product 9. So it is best to use 1 at most once and 2 at most twice, and to choose all the other numbers used to be 3. With this argument we can write 31 as ten 3s and one 1, or as nine 3s and two 2s. Which one is better? A simple calculation shows that 4 × 3⁹ is greater than 3¹⁰, and so the largest possible product is 4 × 3⁹.
:::

## 5.5 Puzzle 5

::: تمرین
We divide a two-digit number by the sum of its digits. What is the largest possible remainder?
--- پاسخ
The largest possible remainder happens when we take a larger divisor. So we should look at numbers whose digit sum is larger. The digit sum of a two-digit number can be at most 18, and so the largest possible remainder will be at most 17. But let us see whether 17 can really happen. For 17 to happen, the divisor must be 18, and the only number whose digit sum is 18 is 99, and the remainder of 99 divided by 18 is 9. So this case is impossible.

Now let us test the remainder 16. For this, the digit sum must be at least 17, and the only possible numbers are 98 and 89 (the number 99 has already been tested). The remainder of 98 divided by 17 is 13, and the remainder of 89 divided by 17 is 4. So this case is not possible either.

Next we test the remainder 15. For this, the divisor must be at least 16, so we should consider the numbers whose digit sum is 16 (note that we have already considered the larger divisors). These numbers are 97, 88 and 79. The remainder of 97 divided by 16 is 1 and the remainder of 88 divided by 16 is 8. But the remainder of 79 divided by 16 is 15, and so the answer to the problem is 15, which is obtained by dividing 79 by 16.
:::

## 5.6 Puzzle 6

::: تمرین
Consider a building with 37 floors. We have two identical balls which break if they are dropped from a certain floor (or any floor above it), but do not break if they are dropped from the floors below it. You may drop one of them from a floor in order to find that certain floor. If one of them breaks, you can use the other ball. If you are allowed to make only 8 drops, can you determine that certain floor?
--- پاسخ
Let us see which floor our first test had better be from. If we make the first test from one of the low floors, the problem that arises is that with the later tests we cannot reach the thirty-seventh floor. For example, suppose we make the first test from the seventh floor. Then, if our ball does not break, we suspect one of floors 8 to 37, and with 7 more drops we cannot test all the floors, because the next floor we test cannot be higher than floor 14: if, for example, we dropped the ball from floor 15 and it broke, we could no longer check all of floors 8, 9, 10, 11, 12, 13 and 14 with the one remaining ball and the 6 drops allowed.

We can also argue that the first test cannot be higher than the eighth floor, because if the first test is, for example, from floor 9 and our ball breaks, then with the 7 remaining drops we cannot check all of floors 1 to 8.

With these explanations we realise that the best thing is to make the first test from floor 8. Now, if our ball breaks, we can drop the second ball from the first floor and move upwards as far as the seventh floor, and wherever it breaks we have reached the answer.

But if the ball does not break in the first test, we should go to floor 15. If the ball breaks on the second drop, we should test the second ball on floors 9 to 14, and if it does not break we should go to floor 21. In the same way, we make the next test from floor 26. If it breaks, we test floors 22 to 25, and if it does not break we go to floor 30. The next floors are 33, 35 and 36, and if none of the drops makes the ball break, we conclude that floor 37 is the floor the problem is looking for.
:::

## 5.7 Puzzle 7

::: تمرین
We have thirty weights of various sizes, each weighing at most one kilogram. These weights have the property that however we divide them into two groups, one of the groups weighs at most one kilogram. At most how many kilograms can all the weights weigh in total? Can you give an example in which this largest total is reached?
--- پاسخ
We number the weights from 1 to 30. Consider weight 1. This weight weighs at most one kilogram. We add weight 2 to it. It may be that these two weights together also weigh at most one kilogram. If so, we add the third weight too, and we carry on until we reach a weight which, when added to the previous weights, makes the total weight more than one kilogram.

For example, suppose the number of this weight is k. So the total weight of weights 1 to k-1 is at most one kilogram, and the total weight of weights 1 to k is more than one kilogram. Now, since the total of these k weights is more than one kilogram, by the condition of the problem the total weight of the other group, that is, the total weight of weights k+1 to 30, must be at most one kilogram. So the total weight of weights 1 to k-1 is at most one kilogram, weight k weighs at most one kilogram, and the total weight of weights k+1 to 30 is also at most one kilogram. Consequently, the total weight of all the weights will be at most three kilograms.

Now let us see whether the total of all the weights can be exactly three kilograms. If we had only 3 weights, we could take each of them to be one kilogram, and then the conditions of the problem would hold. But what example can be given for, say, 4 weights?

We must not have 4 weights of more than half a kilogram each, because if there were 4 weights of more than half a kilogram among our weights (assumption for contradiction), we could put two of them in one group and the other two in the other group, and then each of the two groups would weigh more than one kilogram, which goes against the conditions of the problem.

But we can have three weights very close to one kilogram (for example, one thousandth of a gram less than a kilogram) and choose the rest of the weights so that their total is less than the amount by which each of those three weights falls short of one kilogram (for example, the rest could be such that their total is less than one thousandth of a gram). Then the grand total is slightly less than three kilograms, and the conditions of the problem also hold.

We claim that we cannot choose the weights so that their total is exactly three kilograms, because if the total were to be three kilograms (assumption for contradiction), then the total of the other weights (apart from those three weights close to one kilogram) would have to be exactly equal to the amount by which the total of those three weights falls short of three kilograms. Then, if we put two of the weights close to one kilogram in one group, and put one of the weights close to one kilogram together with the other weights in the other group, each of the groups would weigh more than one kilogram, and this contradicts the conditions of the problem.
:::

## 5.8 Puzzle 8

::: تمرین
You have invited 6 musicians to perform at a music festival. Several concerts may be held at this festival. You do not have to use all the musicians in every concert. While some musicians are performing, the others sit in the audience and listen to the music being played. So those sitting in the audience hear the music of their performing friends, but the people who are performing do not hear each other's music. You want to plan the festival so that each musician hears the music of each of the others. One way is to put on six performances, in each of which one person performs and the other five sit in the audience. We want to do this with the smallest number of performances. What is this smallest number? How would you plan the performances?
--- پاسخ
First let us make an estimate of this smallest number. You must arrange for each musician to hear the music of each of the others. So for each person you must get 5 jobs done, and therefore you have to plan 30 different jobs. If one person performs and five listen, then 5 of the jobs you want are done. If we have 2 performers and 4 listeners, then 8 jobs are done (for example, if 1 and 2 perform and 3, 4, 5 and 6 listen, then 3 has heard the music of 1 and 2, 4 has heard the music of 1 and 2, 5 has heard the music of 1 and 2, and 6 has also heard the music of 1 and 2, and so 8 of your jobs have been done). But if we have 3 performers and 3 listeners, then 9 of our jobs are done. So the best thing is to plan performances in which 3 people perform and 3 people listen. That way each performance gets 9 jobs done, and even in the best case, with no repeated jobs, 3 concerts can get at most 9×3, that is 27, jobs done, and since we have 30 jobs to do, we conclude that 3 concerts are not enough to achieve our aim.

With this explanation, we must look for a plan with 4 or more concerts. If we can do the job with 4 concerts, then the smallest number of concerts the problem asks for will be 4. Fortunately, this can be done with 4 performances.

As we saw, the performances should have 3 performers and 3 listeners. For the first performance it makes no difference which three people we choose. So for the first performance we can decide that 1, 2 and 3 perform and 4, 5 and 6 listen. Then we must plan the next performances so that 1, 2 and 3 hear each other's performances. For this, it is best for 1 to perform in the second performance, 2 in the third performance and 3 in the fourth performance. Now we must also solve the problem for 4, 5 and 6. For this, it is best for 4 and 5 to perform in the second performance, 4 and 6 in the third performance and 5 and 6 in the fourth performance. So the plan of performances can be 123, 145, 246, 356. It is easy to check that these 4 performances achieve the aim of the problem.
:::

## 5.9 Puzzle 9

::: تمرین
What is the largest number of knights that can be placed on a chessboard so that none of them attacks another?
--- پاسخ
Since a knight cannot attack a square of its own colour, at first it seems that if we put all the knights on squares of the same colour (say, black), then none of them will attack another. In this way we can place 32 knights on the chessboard that do not attack each other. But the interesting part of the problem is: how can we prove that 32 is the largest possible number?

Let us first look at the problem for a 2×4 rectangle. At most how many knights can be placed in such a rectangle so that they do not attack each other? It is easy to see that each square of this rectangle attacks only one other square.

$$\begin{array}{|c|c|c|c|}\hline 1&2&3&4\\\hline 3&4&1&2\\\hline\end{array}$$

So we cannot put knights on any two squares that have the same number, because they attack each other. Consequently, at most 4 knights can be placed in such a rectangle. Now, since the chessboard is made up of 8 rectangles of size 2×4, and at most 4 knights can be placed in each rectangle, no more than 32 knights can be placed on the chessboard.
:::

## 5.10 Puzzle 10

::: تمرین
What is the largest number of bishops that can be placed on a chessboard so that none of them attacks another?
--- پاسخ
If we number the diagonals of the chessboard running from north-west to south-east from 1 to 15, we see that no more than 15 bishops can be placed on the board, and moreover that placing 15 bishops is also impossible, because if we wanted to place 15 bishops (assumption for contradiction), we would have to put one bishop on diagonal number 1 and one on diagonal number 15, each of which has only one square (at most one bishop can be placed on each of these 15 diagonals), and since these two squares attack each other, this is impossible.

Now that we know we cannot place 15 bishops, the problem is solved if we can place 14 bishops on the board. And placing 14 bishops is not hard. It is enough to put 8 bishops on the first row and 6 bishops on the last row (all except the two squares at the right-hand and left-hand ends of the last row).
:::

## 5.11 Puzzle 11

::: تمرین
A room is in the shape of a 4×4 square, and to tile its floor we need 16 tiles. When we went to the market to buy tiles, we found that the tiles were 2×1 rectangles. We have bought 8 of these rectangular tiles and want to tile the floor of the room with them. We have invited a master tiler to do the job. Before he starts work, we want to lay some of the rectangular tiles ourselves so that he has no choice in how to lay the rest of the tiles. What is the smallest number of tiles we must lay?
--- پاسخ
One way of laying the tiles is to place them as follows.

$$\begin{array}{|c|c|c|c|}\hline 1&1&2&2\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline 3&3&4&4\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline\end{array}$$

This way the rest of the tiles can be laid in only one way, and if we remove any one of these four tiles, a choice arises in laying the rest of the tiles. But 4 is not the smallest possible number!

We can drop these four tiles and lay three tiles as follows.

$$\begin{array}{|c|c|c|c|}\hline \phantom{0}&1&1&\phantom{0}\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline 2&2&3&3\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline\end{array}$$

Although none of these three tiles can be removed either, 3 is not the smallest possible number either!

We can achieve our aim with two tiles as well. See the following figure.

$$\begin{array}{|c|c|c|c|}\hline 1&1&\phantom{0}&\phantom{0}\\\hline \phantom{0}&2&2&\phantom{0}\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline \phantom{0}&\phantom{0}&\phantom{0}&\phantom{0}\\\hline\end{array}$$

And it is easy to see that laying one tile is not enough. So the smallest number of tiles needed to achieve the aim is two.
:::

## 5.12 Puzzle 12

::: تمرین
In a forest we have 100 rows of trees, with 100 trees in each row. We want to cut down some of these trees so that when we stand on the stump of a felled tree, there is no other felled tree next to us (in any direction, diagonals included). What is the largest number of trees we can cut down?
--- پاسخ
If in the first row we cut down the odd-numbered trees, in the second row we cut down no trees, in the third row we cut down the odd-numbered trees, and we carry on like this to the end, we see that cutting down 2500 trees is possible. Now we give a reason why we cannot cut down 2501 trees. Suppose we could cut down 2501 trees (assumption for contradiction). Then, if we divide these 10000 trees into 2500 blocks of 2×2, we see that one of the 2×2 blocks must contain two felled trees, which is impossible by the conditions of the problem.
:::

## 5.13 Puzzle 13

::: تمرین
We have eggs for sale, packed in boxes of 6, 9 and 20. You can only buy eggs in boxes. What is the largest natural number n such that you cannot buy n eggs?
--- پاسخ
Among the multiples of 3, the only one we cannot sell is 3 eggs, because using boxes of 6 we can sell every multiple of 6, that is, every even multiple of 3, and if we choose some boxes of 6 and one box of 9, we can sell every odd multiple of 3 as well.

On the other hand, since the remainder of 20 divided by 3 is 2, after the number 23 every number that leaves a remainder of 2 when divided by 3 can be sold, because it is enough to sell a multiple of 3 together with one box of 20.

Also, since the remainder of 40 divided by 3 is 1, after the number 43 every number that leaves a remainder of 1 when divided by 3 can be sold, because it is enough to sell a multiple of 3 together with two boxes of 20.

With these explanations we realise that every number after 43 can be sold. Now, if we can prove that 43 eggs cannot be sold, the problem is solved.

We claim that we cannot sell 43 eggs. Suppose this were possible (assumption for contradiction). To do it, we would certainly have to use boxes of 20 as well, because if we did not use a box of 20 and used only boxes of 6 and 9, we could only make a multiple of 3, but we know that 43 is not a multiple of 3. So we have to use one or two boxes of 20. If we use one box of 20, we have to make the other 23 with boxes of 6 and 9, which is impossible because 23 is not a multiple of 3. Also, if we use two boxes of 20, we have to add 3 more eggs to make 43 eggs, but we know that 3 eggs cannot be made with boxes of 6 and 9.
:::

## 5.14 Puzzle 14

::: تمرین
There are n people at a party. We know that in every group of 4 people there is at least one person who knows the other 3. At least how many acquaintances are there at this party?
--- پاسخ
First we draw all the acquaintances between these people, and then we try to erase as many of the acquaintances as possible. We know that each person can know the other n-1 people, and so the total number of acquaintances is n(n-1)/2 (because each acquaintance is counted twice).

Without causing any problem, we can erase one of the acquaintances, say between two people a and b. But if we take two other people besides these two, say called c and d, and want to erase the acquaintance between them too (assumption for contradiction), then these four people do not satisfy the conditions of the problem, because none of them knows all three of the others. So we cannot erase two acquaintances, one between a and b and the other between c and d, where these four people are all different.

With this explanation, if we want to erase one more acquaintance, it must be, say, between a and another person such as c. So far, then, we can erase two acquaintances and the condition of the problem still holds.

Now, if we want to erase yet another acquaintance, it must certainly be between one of the three people a, b and c and someone else. But if this someone else is a person other than these three (assumption for contradiction), then again these four people will not satisfy the conditions of the problem. So it is impossible to bring a fourth person into it, and if we decide to erase a third acquaintance, it must be one of the possible acquaintances among these three people. The only acquaintance among these three that has not been erased is the one between b and c. Consequently, from the picture of the acquaintances between these people we can erase at most one triangle, and so at least n(n-1)/2 - 3 acquaintances remain.
:::

## 5.15 Puzzle 15

::: تمرین
We have a 3×3 square made up of 9 cells. Can you colour six of the cells of this square black so that no three black cells lie on a straight line? What about seven cells? Why?
--- پاسخ
For the first part the answer is yes, and the method is easy to find. But for the second part the answer is no, because if we colour 7 cells black (assumption for contradiction), then one of the rows must contain 3 black cells, which lie on a straight line.
:::

## 5.16 Puzzle 16

::: تمرین
A set A of numbers is called product-free if the product of no two of its members (not necessarily different) is a member of it. Give an example of a product-free subset of the set {1, 2, ..., 99, 100} with the largest possible number of members.
--- پاسخ
This set cannot contain the number 1. Also, this set cannot have both 2 and 4. In the same way, this set must have only one of 3 and 9, only one of 4 and 16, and finally only one of 10 and 100. So we must leave out 10 numbers. But to leave out fewer numbers, we can pay attention to the pairs (2,4) and (4,16), and the pairs (3,9) and (9,81), which have a number in common. If we want to leave out fewer than 10 numbers, we could, for example, remove the number 4, which is shared. But then we are forced to keep 2, and consequently we must remove twice each of the chosen numbers, so more than 10 numbers will be removed. By the same argument, we can say that removing the shared number 9 will cause other numbers to be removed, so that in the end we will be forced to remove more than 10 numbers. So the best thing is to remove the numbers 1 to 10, and the set of numbers 11 to 100 that remains will be product-free.
:::

## 5.17 Puzzle 17

::: تمرین
A set A of numbers is called sum-free if the sum of no two of its members (not necessarily different) is a member of it. Give an example of a sum-free subset of the set {1, 2, ..., 9, 10} with the largest possible number of members.
--- پاسخ
First we observe that if we take the odd numbers, we get a sum-free set, because the sum of two odd numbers is always even. So for now we have a sum-free set with 5 members. We claim that there is no sum-free set with 6 members. Suppose A={a,b,c,d,e,f} is a sum-free set (assumption for contradiction), where a&lt;b&lt;c&lt;d&lt;e&lt;f. Consider the numbers f-a,f-b,f-c,f-d,f-e. These 5 numbers are all different, and none of them equals any member of the set A, because if, for example, f-d=e (assumption for contradiction), then f=d+e, which contradicts A being sum-free.

So the numbers a,b,c,d,e,f,f-a,f-b,f-c,f-d,f-e are eleven different numbers chosen from the numbers 1 to 10, and this is impossible.
:::

## 5.18 Puzzle 18

::: تمرین
Find the smallest multiple of 9 that uses only the digits 1 and 2.
--- پاسخ
A number is a multiple of 9 if the sum of its digits is a multiple of 9. Since we want to find as small a number as possible, the number of 2s used in it must be as large as possible. So we must use 2 four times and 1 once, and since we want to make the smaller number, we write the 1 on the left. Therefore the number we are looking for is 12222.
:::

## 5.19 Puzzle 19

::: تمرین
Suppose A is a subset of the whole numbers (0, 1, 2, ...), and A+A is the set of all the numbers a+b where a and b are members of A. For example, if A is the set {0, 2, 5}, then A+A is the set {0, 2, 4, 5, 7, 10}. We want to find a subset A of the whole numbers such that A+A is the set of the numbers 0, 1, up to 10. What is the smallest possible number of members of A?
--- پاسخ
For zero to appear we must certainly have the number 0 in the set A, and since we have 10, we must have 5 in A, and there must be no larger number in A. But since we want to have 1 and 9, we must also put 1 and 4 in the set A. This way every number except 3 and 7 is made, so we are forced to put in one more number. Now it makes no difference whether we put in 2 or 3 (of course, if we put in both numbers we also get a suitable set, but since we want the smallest number, we put one of these two numbers in the set A). So the smallest possible number of members of A is 5.
:::
