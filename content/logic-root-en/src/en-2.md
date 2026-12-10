# Weights, Coins and Balances

## 3.0 Epigraphs

::: حاشیه-نقل‌قول
In mathematics the art of proposing a question must be held of higher value than solving it.
گوینده: Georg Cantor
:::

## 3.1 Puzzle 1

::: تمرین
We have 81 coins, all of the same shape and size, one of which is counterfeit. We know that the counterfeit coin is heavier than the genuine ones. We have a two-pan balance and we want to use it to find the counterfeit coin. What is the smallest number of times you need to use the balance? How?
--- پاسخ
I have met many people who answer this question with "Once!" and then add under their breath, "if we're lucky." Surely everyone knows that when a question like this is asked, what is meant is how many times you need the balance in every situation, without relying on luck. You must consider all the possible cases, and your method must be such that, whatever the result of the first weighing, it offers a way to carry on and reach the answer.

You might decide to put one of the coins aside, divide the other 80 coins into two groups of 40, put them on the balance and, if the balance does not settle level, look for the counterfeit coin in the heavier pan. This is a good method, but remember that we want to use the balance the smallest possible number of times.

First we should see into how many groups it is best to divide the coins. If we divide the coins into 4 or more groups, we put two of the groups on the two pans and have to set the rest aside. In that case it makes no difference whether we set the remaining coins aside as one group or as several groups; what matters is that those coins are set aside for now. So the best thing is to divide the coins into three groups for now. But how many coins should each of these three groups contain? Clearly the two groups that go on the balance must contain the same number of coins, otherwise we would learn nothing from the weighing. Now suppose the coins have been divided into two groups of n coins and one group of m coins, and the balance settles level. Then we suspect one of the m coins of the third group and must continue our work on that group. On the other hand, if the balance does not settle level, we will suspect one of the n coins in the heavier group. So in either case we must continue our work on one of the groups of m coins or n coins. If n&lt;m and the balance settles level, we are left suspecting more coins, and if n&gt;m and the balance does not settle level, we again have to deal with more coins. So the best way to keep the number of weighings as small as possible, even in the worst case, is to take n and m equal, so that we can be sure we lose nothing whatever happens. Hence the best thing is to divide the coins into 3 groups of 27 coins and put two of the groups on the balance. In this way, whatever the result of the weighing, we will be left suspecting 27 coins. By the same argument, after the second weighing we will suspect 9 coins, the third weighing brings us down to 3 coins, and so the counterfeit coin will be found in the fourth weighing. Note that our argument shows that, in general, we cannot reach the answer with fewer than 4 weighings.
:::

## 3.2 Puzzle 2

::: تمرین
We have twelve coins, one of which is counterfeit and differs in weight from the others. We do not know whether this counterfeit coin is lighter or heavier. We have a two-pan balance, and we want to find the counterfeit coin using the balance three times and, in addition, say whether the counterfeit coin is lighter or heavier. How can we do this?
--- پاسخ
First we should see how many coins it is best to put on the balance and how many to set aside. It seems that putting 4 coins in each pan is the best thing to do, because if there are more than 4 coins in each pan and the balance does not settle level, we can no longer reach our goal with the two remaining weighings, and if there are fewer than 4 coins in each pan and the balance settles level, we again cannot reach the answer with the two remaining weighings. So we divide the coins into three groups of 4 and put two of the groups on the balance. We call the coins on the pans A, B, C, D, E, F, G, H and the remaining 4 coins I, J, K, L. Now there are two cases.

Case 1. Suppose the balance settles level. We now know that the counterfeit coin is in the third group. Now we put I, J, K in one pan and A, B, C in the other. If the pans balance, L is counterfeit, and by comparing it with a genuine coin in the third weighing we reach the answer. But if they do not balance and, for example, IJK&lt;ABC, then we know that the counterfeit coin is lighter. Now in the third weighing we compare I and J with each other. If they are equal, K is counterfeit; otherwise the lighter coin is the counterfeit one.

Case 2. Suppose the balance does not settle level and, for example, ABCD&lt;EFGH. Then we know that the counterfeit coin is one of these 8 coins. In the second weighing we put A, B, E on one side and C, D, F on the other. If they balance, we know that the counterfeit coin is either G or H, and from the first weighing we can now tell that the counterfeit coin is heavier. Now we compare G and H with each other, and whichever is heavier is counterfeit.

But if the second weighing does not balance and, for example, ABE&lt;CDF, then we can conclude that coins E, C and D cannot be counterfeit, because if, say, E were counterfeit (suppose so, for contradiction), why would it have made its pan heavier in the first weighing and lighter in the second? So we now suspect coins A, B and F. Now we compare A and B with each other. If they balance, F is counterfeit and heavier; if they do not balance, the lighter coin is counterfeit, because the first weighing shows that if either of these two coins is counterfeit, it must be because it is lighter.
:::

## 3.3 Puzzle 3

::: تمرین
We have 400 coins, two of which are counterfeit; the rest are genuine. One of the counterfeit coins is lighter than the genuine coins and the other is heavier. Using a two-pan balance, we want to find out whether the combined weight of the two counterfeit coins is equal to, less than or greater than the combined weight of two genuine coins. Note that we do not want to find the counterfeit coins; we only want to compare their combined weight with that of two genuine coins. We are allowed to use the balance four times. How can we do this?
--- پاسخ
First we divide the coins into 4 groups of 100. Then we compare the first and second groups, and after that we compare the third and fourth groups. The result of these two weighings is one of the following three cases.

Case 1. Both weighings balance. Then the combined weight of the two counterfeit coins equals that of two genuine coins.

Case 2. One of the weighings balances and the other does not. Then the two counterfeit coins are in the two groups whose weighing did not balance. Now we put these two groups together in one pan and the other two groups together in the other pan, and we obtain the answer to the question.

Case 3. Neither weighing balances. For example, suppose the first group is lighter than the second, and the third group is also lighter than the fourth.

Then we compare the two lighter groups of these weighings (that is, the first and third groups) with each other. Whichever group is lighter contains the light counterfeit coin. For example, suppose the first group is lighter than the third. Now we know that the heavy counterfeit coin is in the fourth group. For if the heavy counterfeit coin were not in the fourth group (suppose so, for contradiction), it would have to be in the second or third group. But if the heavy counterfeit coin were in the second group, then the third and fourth groups would contain only genuine coins, and so the second weighing would have balanced, which contradicts the assumption of this case; in this case we assumed that neither weighing balances. Likewise, if the heavy counterfeit coin were in the third group, then in the second weighing the third group would have been heavier than the fourth, but we assumed that in the second weighing the third group was lighter than the fourth. Consequently, we now know that the light counterfeit coin is in the first group and the heavy counterfeit coin is in the fourth group. Now we put the first and fourth groups in one pan and the second and third groups in the other, compare them, and obtain the answer to the question.
:::

## 3.4 Puzzle 4

::: تمرین
We have 100 bags, each containing 100 coins. All the coins in one of the bags are counterfeit, and the other bags contain genuine coins. The genuine coins weigh 10 grams each, and the counterfeit coins either all weigh 9 grams or all weigh 11 grams. We have a dial scale, and we want to find out, using the scale only once, which bag contains the counterfeit coins and, in addition, whether the counterfeit coins all weigh 9 grams or all weigh 11 grams. How can we do this?
--- پاسخ
First we take 1 coin from the first bag, 2 coins from the second bag, ..., and 100 coins from the hundredth bag, and put them all on the scale. Now, if all the coins were genuine, the scale would show 50500 grams, which is the sum of the numbers 1 to 100 multiplied by 10 grams. But we know that not all our coins are genuine, so the scale will not show this number. Now we look at the number the scale shows. If, for example, it shows 37 grams more than 50500, we know that the thirty-seventh bag contained the counterfeit coins and that the counterfeit coins weigh 11 grams. But if, for example, it shows 42 grams less than 50500, we know that the forty-second bag contained the counterfeit coins and that the counterfeit coins weigh 9 grams. In this way, from the difference between the number shown and the true number, we can tell which bag was counterfeit and whether its coins weighed 9 grams or 11 grams.
:::

## 3.5 Puzzle 5

::: تمرین
We have 32 weights, all of different weights, and a two-pan balance. We want to find the heaviest weight. How many times must we use the balance?
--- پاسخ
One way to do this is to compare the first weight with the second, then compare the heavier one with the third weight, then compare the heavier one with the fourth weight, and so on up to the thirty-second weight; this way we reach our goal using the balance 31 times.

But this cannot be done using the balance fewer than 31 times, because to prove that the weight we have found is heavier than all the others, it must have been compared with each of the other weights (of which there are 31), and this needs the balance to be used 31 times. Note that even if, in the comparisons we make, we put more than one weight in a pan, then to prove that the chosen weight is heavier than the others we still have to assign a separate comparison to each weight, and in any case we need to use the balance 31 times.
:::

## 3.6 Puzzle 6

::: تمرین
We have 32 weights, all of different weights, and a two-pan balance. We want to find the two weights that rank first and second in heaviness. How many times must we use the balance?
--- پاسخ
First we divide the weights into 16 pairs and compare the two weights in each pair. Suppose that in these comparisons the first weight is lighter than the second, the third is lighter than the fourth, and so on, until the thirty-first weight is lighter than the thirty-second. Now, for first place in heaviness, we suspect the even-numbered weights. Next we divide these weights into 8 pairs and compare the two weights in each pair. Suppose weight 2 is lighter than weight 4, weight 6 is lighter than weight 8, and so on, until weight 30 is lighter than weight 32. So we now suspect the weights whose numbers are multiples of 4. Carrying on in this way, after using the balance 31 times we obtain the heaviest weight.

But now, to find the weight that ranks second in heaviness, which weights do we suspect? In fact, we must look for the second-ranked weight among the weights that were compared with weight 32 and turned out lighter than weight 32, and none of the other weights can take second place. These weights are numbers 16, 24, 28, 30 and 31. We do not suspect the other weights because if, for example, we consider weight number 10, it is lighter than weight number 12, and if weight 10 were to rank second (suppose so, for contradiction), then weight 12 would have to rank between first and second, which is impossible.

So for second place we suspect 5 weights, none of which have been compared with one another before. To find the heaviest of these 5 weights we need 4 more weighings. As a result, we must use the balance 31+4 times.
:::

## 3.7 Puzzle 7

::: تمرین
We have 11 coins, one of which is counterfeit and differs in weight from the others. The other 10 coins are genuine and all have the same weight. We pick one of the coins at random and put it aside. Now we do not know whether or not there is a counterfeit coin among the 10 remaining coins. We have a two-pan balance. Using this balance twice, we want to find out whether or not there is a counterfeit coin among these 10 remaining coins and, if there is, whether this coin is lighter or heavier than the genuine coins. How can we do this? (Note that we do not want to find the counterfeit coin, if there is one.)
--- پاسخ
First we choose 8 of the coins, setting 2 aside, divide them into two groups of 4 and put them in the two pans. If the balance settles level, we know that these coins are genuine. Now we compare two of these coins with the two coins we set aside earlier. If they balance, all the coins are genuine; otherwise we find out whether the counterfeit coin is lighter or heavier.

But if we see that the first weighing does not balance, we know that the counterfeit coin is among these 8 coins. We take the lighter pan, divide its 4 coins into two groups of 2 and compare them. If they balance, we know that the counterfeit coin was among the coins in the heavier pan of the first weighing (so it is heavier); otherwise we know that the counterfeit coin is lighter than the others.
:::

## 3.8 Puzzle 8

::: تمرین
We have 1024 bottles of a soft drink, and we have been told that the drink in one of the bottles is poisoned. To detect which bottle is poisoned, we have a testing machine: if we put a drop of a liquid into it, after one hour it tells us whether or not the liquid is poisoned. You have 11 hours to find the poisoned bottle. How do you do it?
--- پاسخ
First we take one drop from each of 512 bottles, put the drops into a test tube and give it to the testing machine. Once the result of the test is known, we know whether the poisoned bottle is among these 512 bottles or in the second group. Either way, after seeing the result of the test we suspect one of the groups of 512. Now we divide these 512 bottles into two groups of 256, do the same thing, and are left suspecting one of the groups. Continuing in this way, after using the machine 10 times we can find the poisoned bottle, and 11 hours is enough time for filling the test tubes and using the machine 10 times.
:::

## 3.9 Puzzle 9

::: تمرین
We have 1024 bottles of a soft drink, and we have been told that the drink in one of the bottles is poisoned. To detect which bottle is poisoned, we have 10 testing machines: if we put a drop of a liquid into any one of them, after one hour it tells us whether or not the liquid is poisoned. You have 4 hours to find the poisoned bottle. How do you do it?
--- پاسخ
First we divide the 1024 bottles into 8 groups of 103 and 2 groups of 100, prepare 10 test tubes and give them to the 10 machines to test. After seeing the result of the test, we suspect one of the groups, which contains at most 103 bottles. Now we divide these 103 bottles into 7 groups of 10 and 3 groups of 11, prepare 10 test tubes and give them to the 10 machines. After seeing the result of the test, we suspect one of the groups, which contains at most 11 bottles. Now we choose 10 bottles, take one drop from each of them and give the drops to the 10 machines. If the machines show that one of these bottles is poisoned, we have found the bottle; otherwise the eleventh bottle, which we set aside, is the poisoned one. So by using the machines 3 times we find the poisoned bottle, and 4 hours is enough time to do this.
:::

## 3.10 Puzzle 10

::: تمرین
We have 1024 bottles of a soft drink, and we have been told that the drink in one of the bottles is poisoned. To detect which bottle is poisoned, we have 10 testing machines: if we put a drop of a liquid into any one of them, after one hour it tells us whether or not the liquid is poisoned. You have an hour and a half to find the poisoned bottle. How do you do it?
--- پاسخ
From the way the problem is stated, it appears that we have half an hour to think and to prepare 10 test tubes, and after that we may use our machines only once. So we have to work out how to prepare these 10 test tubes. To reach the desired result, we must prepare the test tubes in such a way that each of the possible outcomes of the tests (of which there are 1024) points to a unique situation, because otherwise two different bottles might correspond to the same test outcome, and then we would not be able to tell which bottle is poisoned. But what are these 1024 different outcomes? They are exactly the different ways of placing 10 digits, each 0 or 1, side by side to make a 10-digit code. These codes are

1

2

3

4

5

6

7

8

9

10

0

0

0

0

0

0

0

0

0

0

1

1

0

0

0

0

0

0

0

0

0

2

0

1

0

0

0

0

0

0

0

0

3

1

1

0

0

0

0

0

0

0

0

4

0

0

1

0

0

0

0

0

0

0

5

1

0

1

0

0

0

0

0

0

0

6

...

...

...

...

...

...

...

...

...

...

...

1

1

1

1

1

1

1

1

1

1

1024

Now columns 1 to 10 are our test tubes and rows 1 to 1024 are the bottles. So, for example, to prepare the fourth test tube we look at column 4, and for every row in that column that has a 1, we put a drop from that bottle into the fourth test tube. In this way, when we give the test tubes to the machines and the result is known, the result of the 10 machines will be a 10-digit code made of the digits 0 and 1, where 0 means not poisoned and 1 means poisoned, and since each result corresponds to only one of the rows, we obtain the number of the poisoned bottle. For example, if machines 1, 2, 3, ..., 10 give the results 1, 0, 1, 0, 0, 0, 0, 0, 0, 0 respectively (that is, only the first and third machines detect poison), then the sixth bottle is poisoned, because this result matches only the sixth row.
:::

## 3.11 Puzzle 11

::: تمرین
We have a three-pan balance. We can put three weights on this balance and see which one is the lightest, which one is the heaviest and which one is in the middle. We have 5 weights, all of different weights. What is the smallest number of times you need to use the balance to find the middle weight among these 5 weights?
--- پاسخ
Suppose the weights are a,b,c,d,e. First we show that we cannot reach the goal of the problem with two weighings. Suppose this could be done with two weighings (suppose so, for contradiction). It makes no difference which three weights we put on the balance in the first weighing. For example, suppose we have put a,b,c on it and obtained the result a&lt;b&lt;c. Now in the second weighing we must bring in both weights d and e, otherwise we cannot learn anything about them. Three cases can then arise.

Case 1. We put weights a,d,e on the balance in the second weighing. In this case, if the result is a&lt;d&lt;e, then any of the weights other than a could be the middle weight, and so we cannot reach the answer.

Case 2. We put weights c,d,e on the balance in the second weighing. In this case, if the result is d&lt;e&lt;c, then any of the weights other than c could be the middle weight, and so we cannot reach the answer.

Case 3. We put weights b,d,e on the balance in the second weighing. In this case, if the result is b&lt;d&lt;e, then either of the weights c or d could be the middle weight, and so we cannot reach the answer.

But to reach the answer with three weighings, we can put a,b,c on the balance in the first weighing and, if the result is a&lt;b&lt;c, put b,d,e on it in the second weighing (naming the last two weights so that d is lighter than e). Now if b is in the middle in this weighing, then b is the middle weight among the 5 weights. If b is the lightest, we suspect weights d and c of being the middle weight among the 5 weights (whichever is lighter is the middle weight). Finally, if b is the heaviest weight in the second weighing, we suspect weights e and a (whichever is heavier is the middle weight). Now, with the third weighing, we can easily obtain the answer to the problem.
:::

