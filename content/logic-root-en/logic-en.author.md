# Preface

## 0.1 Preface

*[This book in Persian](https://mbooks.arith.land/logic-root/)*

This English edition was translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic). Where a puzzle depended on the Persian language or on the layout of the printed page, the English adapts it, and every puzzle and solution has been checked again in English.

© Madjid Mirzavaziri. All rights reserved.


Aristotle: The roots of education are bitter, but the fruit is sweet.

I know many people who would love to learn mathematics from its roots. They may be among those who want to take part in mathematical olympiads and competitions, or among those who are no longer young and would like, at long last, to settle their quarrel with mathematics.

I have written the Root series for people like these, and I hold to the words of Aristotle quoted above; without a doubt, the fruit of this learning will be sweet.

These books are a first step towards learning the language of mathematics, and no book, of course, is enough to teach everything. To learn mathematics you must get involved in solving problems and try to design similar problems of your own.

I would like to thank Ms Mitra Kadkhoda Ghamsari, who took on the scientific and literary editing of this book with great care.

As always, I believe that what makes a book good in its later editions is paying attention to its readers' comments. So I look forward to the comments you send me at mirzavaziri@gmail.com.

Madjid Mirzavaziri

Ferdowsi University of Mashhad

Summer 1392 (2013)

# A Short Word on Logic

## 1.1 A Short Word on Logic

You are right! You are absolutely right! The ground gets wet only if it rains.

When you want to solve a problem for someone, you must give a logical reason for your answer. But that is not the only use of logic. Sometimes you are solving a problem in your head and you do not have to give reasons to anyone, yet you need at least to convince yourself, logically, that your way of thinking is correct. There is another situation in which you may need logic: when you want to get something done and intend to set aside the undesirable ways of doing it. So whether you want to answer a question with a full written solution, answer a multiple-choice question, or carry out a task in a good way, you need logic. But the question is: what is the logical way, and how is it done?

Presenting a thorough discussion built on precise mathematical foundations is not our job in this book, so we do not want to spend our time teaching logic in a logical way. What matters to us is having one or two simple tools for this purpose. Here we point out just two key ideas in logical reasoning.

Suppose we want to prove that a sentence such as P is true. One logical way of doing this is to use proof by contradiction. In a proof by contradiction, to prove that the statement P is true, we first assume that this sentence is not true. We call this assumption the contrary hypothesis. Then, using this false assumption, we try to reach a statement that is always false. Such an always-false statement is called a contradiction. Finally we conclude that our false assumption was false, and so the statement P cannot be false. Therefore the statement P is true.

For example, suppose you are talking with one of your friends and he wants to know your opinion about the ground getting wet after rain. You tell him that if it rains, the ground gets wet, but he believes that the ground gets wet only if it rains. Notice how much the word "only" in the previous sentence can change its meaning. You insist that what he says is wrong, and he insists that the word "only" is essential in that sentence. What do you do to prove your point? Of course there are many ways to prove your point. For instance, you could punch him in the mouth and smash his teeth. That way he could no longer speak, and so there would be nothing left to argue about. Naturally, this way is not logical at all. What is the logical way to prove your claim? One logical method is to use proof by contradiction. When he insists that he is right, you say to him, "You are right! You are absolutely right! The ground gets wet only if it rains." This sentence of yours is called the contrary hypothesis. Then take him by the hand, lead him into the yard, pour a bucket of water on the ground and say to him, "You see? There are other ways for the ground to get wet, and it is not true that the ground gets wet only if it rains!" In this way you have in fact confronted him with a contradiction, and so it becomes clear that your contrary hypothesis was false, and therefore your claim is proved.

So we have learnt two things here: "proof by contradiction", and the fact that there is a big difference between "if" and "only if". This is enough to solve all the problems in this book. You do not need to know a lot of things. If you know a little very well and can use the tools you have learnt powerfully, you will reach your goal.

# Truth-Tellers and Liars

## 2.0 Epigraphs

::: حاشیه-نقل‌قول
Wise men speak because they have something to say; fools because they have to say something.
گوینده: Plato
:::

## 2.1 Puzzle 1

::: تمرین
A man is in a prison that has two doors. One of the doors leads to freedom and the other leads to death. Each door has a guard. One of the guards is a truth-teller, who always tells the truth, and the other is a liar, who always lies. It is not known which guard is standing by which door. If the prisoner is allowed to ask two yes-or-no questions to find the way to freedom, what questions can he ask? If we know that the truth-telling guard is by the door to freedom, and we are allowed to ask only one question, what question can we ask?
--- پاسخ
This man can go up to one of the guards and ask him whether two times two equals four. In this way he can find out whether that guard is a truth-teller or a liar. Now, by asking the second question, he can find the way to freedom.

But if we know that the truth-telling guard is standing by the door to freedom, then as soon as we can tell with the first question which guard is the truth-teller, we have in fact found the way to freedom as well.
:::

## 2.2 Puzzle 2

::: تمرین
A man is in a prison that has two doors. One of the doors leads to freedom and the other leads to death. Each door has a guard. One of the guards is a truth-teller, who always tells the truth, and the other is a liar, who always lies. It is not known which guard is standing by which door. If the prisoner is allowed to ask only one yes-or-no question to find the way to freedom, what question can he ask?
--- پاسخ
This time the problem is a little harder. Notice that truth-teller and liar for the guards, together with freedom and death for the doors, give rise to four cases, and since a yes-or-no question has only two possible answers, the prisoner cannot, with one question, both tell which guard is the truth-teller and which the liar and also identify the way to freedom and the way to death. So what can he do? The point is that the prisoner does not have to identify which guard is the truth-teller and which the liar; it is enough for him to recognise the way.

The prisoner can go up to one of the guards and ask him this question: "If I asked the other guard whether this is the way to freedom, would he say yes?"

Let us see what cases can occur. The prisoner may have gone to the truth-telling guard. This guard knows that the other guard is the liar, and so he knows that the other guard will give a false answer. So this guard truthfully reports that the other guard will lie, and therefore, in the end, the answer this guard gives the prisoner is false. But if the prisoner has gone to the lying guard, he knows that the other guard is the truth-teller and will give the correct answer; but since he himself is a liar, he lies about what the other would truthfully say, and therefore, in the end, the answer this guard gives the prisoner is also false. So in every case the answer the prisoner receives is false, and he must therefore take the opposite of it to find the way to freedom.
:::

## 2.3 Puzzle 3

::: تمرین
A man is in a prison that has two doors. One of the doors leads to freedom and the other leads to death. This prison has only one guard, who is either a truth-teller and always tells the truth, or a liar and always lies. If the prisoner is allowed to ask only one yes-or-no question to find the way to freedom, what question can he ask?
--- پاسخ
Before answering, let us point something out. If you ask a truth-teller the question "Does two times two equal four?", his answer is yes, and if you ask a liar the same question, his answer is no. But let us see how these two people react to the question "If I asked you whether two times two equals four, would you say yes?" The truth-teller answers yes to this question, but the interesting point is that the liar also answers yes to this question! In fact you are asking him to say what answer he would give later to the question "Does two times two equal four?", and since he has decided to lie about the fact that he would lie later, he is forced to tell the truth, and his answer is yes. So the truth-teller and the liar react in the same way to questions of the form "If I asked you ..., would you say yes?", and both of them give the correct answer to such questions. This trick helps to remove the difference between the truth-teller and the liar.

With this explanation, the prisoner can go to the guard and ask him, "If I asked you whether this is the way to freedom, would you say yes?", and he can trust the guard's answer with complete confidence, because the guard will tell the truth in either case, whether he is a truth-teller or a liar.
:::

## 2.4 Puzzle 4

::: تمرین
Three people live on the Island of Cannibals: one of them is a truth-teller and always tells the truth, another is a liar and always lies, and the third is a rogue, who sometimes tells the truth and sometimes lies. These three know one another's identities. You are allowed to ask these people four yes-or-no questions and determine their identities. How do you do it?
--- پاسخ
We ask all three of them the question "Does two times two equal four?" If we write yes as + and no as −, one of the following cases may occur in the answers we get.

+++,++−,+−+,+−−,−++,−−+,−+−,−−−

But the two cases +++ and −−− will never happen, because among them one must tell the truth and one must lie. Now if any of the other six cases occurs, one of these three people will always answer differently from the other two, and the identity of this one person can be determined. For example, if the case +−+ occurs, then the person in the middle is certainly the liar, because if this person were not the liar (contrary hypothesis), which of the other two, who both answered yes, could be the liar?

So by asking these three people three questions and getting their answers, we can find a person who is certainly the truth-teller or a person who is certainly the liar. Now, using this person, we can determine the identities of the other two with just one extra question. For example, suppose the person we have found is the liar. Now we ask this person about one of the other two: is he the truth-teller? If his answer is yes, that person is certainly the rogue and the other one is the truth-teller, and if his answer is no, that person is certainly the truth-teller and the other one is the rogue.
:::

## 2.5 Puzzle 5

::: تمرین
Three people live on the Island of Cannibals: one of them is a truth-teller and always tells the truth, another is a liar and always lies, and the third is a rogue, who sometimes tells the truth and sometimes lies. These three know one another's identities. You are allowed to ask these people three yes-or-no questions and determine their identities. How do you do it?
--- پاسخ
Suppose these three people are A, B and C. First we ask A, "If I asked you whether B is the rogue, would you say yes?"

If he answers yes, we conclude that C is not the rogue, because if we suppose that C is the rogue (contrary hypothesis), then A is the truth-teller or the liar, and such a person gives the correct answer to our question, so he has said truly that B is the rogue, which contradicts our contrary hypothesis.

If he answers no, we conclude that B is not the rogue, because if we suppose that B is the rogue (contrary hypothesis), then A is the truth-teller or the liar, and such a person gives the correct answer to our question, so he has said truly that B is not the rogue, which contradicts our contrary hypothesis.

So with one question we find a person who is not the rogue. Now we ask this person the question "Does two times two equal four?" and we can find out whether he is the truth-teller or the liar. So with two questions we have found a person who is certainly the truth-teller or certainly the liar. Now, by asking one more question, like the fourth question of the previous problem, we can determine the identities of both of the other two people.
:::

## 2.6 Puzzle 6

::: تمرین
A man has gone to the Island of Cannibals and been captured by them. The chief of the tribe says to him, "You may say one sentence. If your sentence is true, we will roast you and eat you, and if your sentence is false, we will boil you and eat you." What sentence should he say to escape from them?
--- پاسخ
He can say to the chief, "You will boil me." Now if this sentence is true, then by the rule the chief has stated they must roast him, which makes his sentence turn out false, so they are not allowed to do that; and if this sentence is false, then by the rule they must boil him, which makes the sentence true and contradicts its being false. So they can do nothing at all.
:::

## 2.7 Puzzle 7

::: تمرین
60 goblins and fairies are sitting around a round table, but we do not know how many of them are goblins and how many are fairies. Goblins always lie and fairies always tell the truth. Each of the people around the table says that on one side of them sits a goblin and on the other side a fairy. How are these people seated around the table?
--- پاسخ
The problem has two cases. The first case is that everyone around the table is a goblin. In that case they are all lying, and this case is possible.

The second case is that there is at least one fairy among them. In that case we cannot have two goblins next to each other. For if we suppose that two goblins are sitting next to each other (contrary hypothesis), then consider the last goblin in this group. A fairy must be sitting next to him, since he is the last goblin of this group sitting together. On the other hand, the person before this goblin must also be a goblin, since there are at least two goblins in this group. So the last goblin of this group is telling the truth when he says that on one side of him is a goblin and on the other a fairy, and this is impossible because goblins are liars. Hence we conclude that in this case we can never have two goblins next to each other. On the other hand, the fairies must sit next to each other in twos, since otherwise we would get a lying fairy, which is impossible. So the people around the table are made up of groups of three, each consisting of one goblin and two fairies. Consequently, 20 goblins and 40 fairies are sitting around the table.
:::

## 2.8 Puzzle 8

::: تمرین
60 goblins and fairies are sitting around a round table, but we do not know how many of them are goblins and how many are fairies. Goblins always lie and fairies always tell the truth. Each of the people around the table says that on one side of them sits a goblin and on the other side a fairy. Is it possible that exactly one of the fairies has made a mistake?
--- پاسخ
We prove that this case is impossible. Before that, something needs to be explained. We cannot say that because one of the fairies has made a mistake, she is a liar and therefore a goblin. The point is that, from the point of view of the others, this fairy really is a fairy, and because she has made a mistake or said something false, they do not regard her as a goblin; and when the person next to her claims that a fairy sits on one side of them, they say so counting this fairy as a real fairy. So you must note that this mistaken fairy is a fairy, not a goblin, in the eyes of the others.

Now let us see how a mistaken fairy can arise. Either two fairies are sitting on the two sides of this fairy, that is, she is in a group of three fairies, or two goblins are sitting on the two sides of this fairy. So, by the previous problem and the explanation just given, we can say that the people around the table are made up of groups of three of the form goblin, fairy, fairy, and one exceptional group, which has the form goblin, fairy or the form goblin, fairy, fairy, fairy. So these 60 people are made up of a number of groups of 3 and one group of 2 or 4. Hence $60-2$ or $60-4$ must be a multiple of 3, which is impossible.
:::

## 2.9 Puzzle 9

::: تمرین
60 goblins and fairies are sitting around a round table, but we do not know how many of them are goblins and how many are fairies. Goblins always lie and fairies always tell the truth. Each of the people around the table says that on one side of them sits a goblin and on the other side a fairy. Is it possible that exactly two of the fairies have made a mistake? How?
--- پاسخ
The mistaken fairies can be placed in two ways: apart from each other or next to each other.

If these two fairies are next to each other, they must appear in the form goblin, fairy, fairy, fairy, fairy. So these 60 people are made up of groups goblin, fairy, fairy and one exceptional group of 5, and since $60-5$ is not a multiple of 3, this case is impossible.

If these two fairies are not next to each other, three cases can arise: groups of 3 and two groups goblin, fairy, which is impossible; groups of 3 and two groups goblin, fairy, fairy, fairy, which is impossible; groups of 3 of the form goblin, fairy, fairy, together with one group goblin, fairy and one group goblin, fairy, fairy, fairy, and this case is possible. In this case we have 20 goblins and 40 fairies.
:::

## 2.10 Puzzle 10

::: تمرین
There are 25 pupils in a class, and they are standing in a row, side by side, facing us, in the order
1, 2, 3, 4, ..., 25.
Person number 1 says, "All the people numbered 2 to 25 are liars." Each of the people from the second to the twenty-fifth says, "The person whose number comes just before mine is a liar." How many liars are there in this class?
--- پاسخ
Let us first see whether person number 1 himself is a truth-teller or a liar. We claim that this person is a liar, because if he were a truth-teller (contrary hypothesis), then by what he says, the second and third people would have to be liars; but then the third person is telling the truth when he says that the second person is a liar, so the third person cannot be a liar.

Now that we know the first person is a liar, the second person is telling the truth when he says the first is a liar, and so the third person is a liar, and in the same way the odd-numbered people are liars. So we have 13 liars in the class.
:::

## 2.11 Puzzle 11

::: تمرین
I have two coins in my hand: one of them is a gold coin and the other a silver coin. You can see these two coins in my hand, and you are allowed to say one statement to me. If your statement is true, I will give you one of the coins as a prize, chosen by me, and if your statement is false, I will give you no coin at all. What statement do you make so that I am forced to give you the gold coin?
--- پاسخ
You can say this statement to me: "You will not give me the silver coin." Then two cases arise.

Case one. Your statement is false. In this case, since your statement is false, I must not give you any coin; but if so, then since I have given you no coin, you have spoken the truth in saying that I will not give you the silver coin. Hence you have told the truth, and it is wrong that your statement is false. So this case never happens.

Case two. Your statement is true. In this case I must give you one of my coins as a prize. But I cannot give you the silver coin, because doing so would make your statement false, and then I must not give you any coin; and if I give you no coin, your statement becomes true and I must give you a coin. So I am forced to give you the gold coin as the prize.
:::

## 2.12 Puzzle 12

::: تمرین
Four people named A, B, C and D make remarks about the natural number n:
A says, "n has two digits." B says, "n is a divisor of 150." C says, "n is not 150 itself." D says, "n is a multiple of 25."
If we know that exactly one of these people is lying, which of them is it?
--- پاسخ
A cannot be the liar, because if he were (contrary hypothesis), then, since the other three are telling the truth, n would have to be a divisor of 150 that does not have two digits, and since it is a multiple of 25 it would have to have three digits; and the only three-digit divisor of 150 is 150 itself, which would make C a liar, so this case is impossible.

B cannot be the liar, because if he were (contrary hypothesis), then, since the other three are telling the truth, n would have to be a two-digit number and a multiple of 25, which can only be 25, 50 or 75, and in every case it is a divisor of 150, so B would be telling the truth. So this case is impossible too.

C cannot be the liar, because if he were (contrary hypothesis), n would have to be 150 itself, and then A would also be a liar, so there would be two liars, which is impossible.

With this explanation, only D can be the liar. To see that this case can actually occur, it is enough to take n equal to 10.
:::

## 2.13 Puzzle 13

::: تمرین
Four people named A, B, C and D are playing ball in a room when suddenly the ball hits an expensive vase and breaks it.
A says, "It wasn't me!" B says, "It was D's fault!" C says, "No! It was B's own fault!" D says, "B is lying!"
If we know that exactly one of these people is telling the truth, then who broke the vase?
--- پاسخ
D cannot have lied, because if D lied (contrary hypothesis), then B told the truth, so it was D's fault, and therefore A is also telling the truth that he did not break the vase, and so we have two truth-tellers, which is impossible.

So D told the truth and the other three lied. Consequently A lied, and he is the one who broke the vase.
:::

## 2.14 Puzzle 14

::: تمرین
In your class there are a number of pupils, some of whom always tell the truth and some of whom always lie. You were absent on Monday, and in class the teacher said whether or not he would give a test on Tuesday. On Tuesday morning you see one of your classmates. You do not know whether he is one of the truth-tellers or one of the liars. You are allowed to ask him only one question to find out whether the test will take place. What question do you ask?
--- پاسخ
We can ask him, "If I asked you whether the teacher said he would give a test today, would you say yes?" Then, whether he is a truth-teller or a liar, he is forced to give you the correct answer: if he is a truth-teller, he gives you the correct answer in any case, and if he is a liar, since he is lying about the fact that he would lie in answer to the question you are going to ask him, he is forced to tell the truth. (Notice that you have not asked the main question about the test; you have asked him what answer he would give if you asked him.)
:::

## 2.15 Puzzle 15

::: تمرین
How many of the following statements can be true?

(a) The number of false statements here is 1.

(b) The number of false statements here is 2.

(c) The number of false statements here is 3.

(d) The number of false statements here is 4.
--- پاسخ
It is impossible for more than one of these four statements to be true, because any two of them contradict each other. So exactly one statement is true, and that is the third statement.
:::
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

# Finding the Wanted Answer

## 4.0 Epigraphs

::: حاشیه-نقل‌قول
For Thales the primary question was not what do we know, but how do we know it.
گوینده: Aristotle
:::

## 4.1 Puzzle 1

::: تمرین
Three people named A, B and C have gone to the Island of Cannibals and have been captured by the cannibals. The chief of the tribe says to the three of them: "We have three white hats and two black hats here. We will blindfold you, throw away two of the hats, put the other three hats on your heads and tell you to stand on three steps. A will stand on the top step, B on the step below, and C on the lowest step. When we take off your blindfolds, A will be able to see the hats of B and C but not his own hat. B will be able to see C's hat but not his own, and C will not see anyone's hat. A may speak first, then B, and then C. Whoever can work out the colour of his own hat must announce it; otherwise he must say: 'I don't know what colour my hat is.' If one of you can correctly work out the colour of his hat, we will set all three of you free; otherwise we will eat all three of you." The cannibals do exactly this. When the blindfolds are taken off, A looks at the hats of the other two and then says: "I don't know what colour my hat is." Then B looks at C's hat and says: "I don't know what colour my hat is." Finally C says: "I know what colour my hat is!" What colour was C's hat, and how did he work it out?
--- پاسخ
When A says that he could not work out the colour of his hat, this means that the hats of B and C are not both black. For if this were not so (proof by contradiction), that is, if the hats of B and C were both black, then, since there are only two black hats, A could have worked out that his own hat must be white.

Now B and C can also follow this argument, so they know that their two hats are not both black. If B saw a black hat on C's head, he could work out that his own hat must be white; for otherwise (proof by contradiction) the hats of B and C would both be black, which we know is impossible. So when B says that he does not know what colour his hat is, it means that he did not see a black hat on C's head, and therefore C's hat is white. C can follow all this reasoning, and so he can work out that his hat is white.
:::

## 4.2 Puzzle 2

::: تمرین
A teacher has 30 pupils. She wants to play a game with them to find out how good they are at solving logic problems. She tells them: "I have lots of white hats and black hats in my cupboard. First you will stand in a line and I will blindfold you. Then I will put a hat on each of your heads. Next I will take off your blindfolds, and each of you will be able to see the hats of everyone else in the class but not your own. You will speak in order, from number 1 to number 30. On your turn, each of you may say one word, 'white' or 'black', and may do nothing else. You may mean something by saying 'white' or 'black', or you may be trying to say the colour of your own hat. I do not care why you say the word. As soon as someone has said their word, I will look at the colour of their hat, and if it matches I will give the class one point. At the end, when the last person has said their word, we will count how many points the class has earned altogether, and I will give the class a prize in proportion to those points, for you to share among yourselves. So this is teamwork, and you should help each other so that as many of you as possible can guess the colour of your own hat. Before the game begins I will leave the classroom and give you half an hour to agree on whatever arrangements you need. Then I will come back and we will play." What method should the pupils use so that they are certain to receive a bigger prize? (Note that we are not thinking about luck or the probability of a bigger prize. We are looking for a method that is certain to work.)
--- پاسخ
Here we give four methods of solving the problem. With two of them 15 people are certain to be right, with one of them 20 people, and with the last one 29 people are certain to be able to work out the colour of their own hats. We also prove that it is impossible for all 30 to be certain of the colour of their own hats.

First method (15 people). Before the teacher starts the game, the children agree that each odd number will say the colour of the hat of the even number after them, and each even number will repeat the colour that the person before them has just said. In this way number 1 sacrifices himself and says the colour of number 2's hat, and number 2 repeats the colour that he heard from number 1. All the even numbers are then certain to be right, so 15 people correctly work out the colour of their hats. Of course, some of the odd numbers may also say their own colour correctly, but that is down to luck and does not concern us.

Second method (15 people). Before the teacher starts the game, pupil number 1 says to the other children: "When they take off our blindfolds, I will look at everyone, count the white hats and the black hats, and announce whichever colour there is more of. In this way you will know which colour is in the majority among the 29 of you. Then all of you say the colour I announced." As a result, the majority of the remaining 29 people are certain to announce the colour of their own hats correctly, and so 15 people are certain to be right.

Third method (20 people). The children agree to split into groups of 3. That is, the first group consists of numbers 1, 2 and 3, the second group consists of numbers 4, 5 and 6, and so on, until the last group, which consists of numbers 28, 29 and 30. Now the smallest number in each group agrees with the other two that if the hats of the other two are the same colour he will say 'white', and otherwise he will say 'black'. Now if, for example, number 1 says 'white', numbers 2 and 3 know that their hats are the same colour, so each of them looks at the other's hat and says its colour. But if number 1 says 'black', numbers 2 and 3 know that their hats are different colours. So 2 looks at the colour of 3's hat and says the opposite colour, and 3 likewise looks at 2's hat and says the opposite colour. Thus in each group of 3, one person sacrifices himself and the other two are right. So in the end 20 people are certain to work out the colour of their hats correctly.

Fourth method (29 people). In this method pupil number 1 says to the other children: "When they take off our blindfolds, I will look at the 29 of you and count the white hats among you. If the number of white hats among you is even, I will say 'white', and otherwise I will say 'black'." In this way, if, for example, the first person says 'white', the other children know that the number of white hats among them is even. Now if one of the pupils looks at the other 28 and sees, say, 13 white hats, he knows that his own hat must also be white. For if this were not so (proof by contradiction) and his hat were black, there would be 13 white hats altogether among the 29, so the number of white hats among the 29 would be odd, which contradicts the information that number 1 has given to the others. So each of the other 29 people can be certain of the colour of his own hat.

However, it is impossible to find a method by which all 30 people are certain to be right. For if there were a method by which all 30 people were right (proof by contradiction), then the first pupil, too, would have to be able to work out the colour of his own hat for certain at the very start. But he can only see the hats of the other 29, and seeing their hats, without any extra information, cannot tell him the colour of his own hat.
:::

## 4.3 Puzzle 3

::: تمرین
We have three boxes: one contains apples, another contains oranges, and the third contains apples and oranges. The boxes have labels stuck on them: one says "Apples", another "Oranges", and the third "Apples and Oranges". We have been told that all three labels have been put on the wrong boxes. We cannot see inside the boxes, but we are allowed to take one fruit at random from just one of the boxes (of our own choosing) and look at it. Can you put the labels on correctly in this way?
--- پاسخ
First we take one fruit at random from the box labelled "Apples and Oranges". Suppose, for example, that this fruit is an apple. Then the label on this box must be "Apples", because we have found an apple in this box and, given its present label, it cannot contain apples and oranges.

Now that we know that this box should be labelled "Apples", the box that now has the label "Oranges" must contain apples and oranges. For we know that this box's label is not "Oranges" (since all the labels were put on wrongly), and its label is not "Apples" either (since we have already found out which box should be labelled "Apples"). So the only possibility is that this box's label is "Apples and Oranges", and so the label of the last box must be "Oranges".
:::

## 4.4 Puzzle 4

::: تمرین
We have a clock with hands whose hour hand and minute hand look exactly alike. If we divide the dial into 60 equal parts and number them from 1 to 60, one of the hands is standing on number 12 (that is, a little after two o'clock) and the other hand on number 16 (that is, a little after three o'clock). Can we say what time the clock is showing?
--- پاسخ
First we must decide whether the time is between 2 and 3 o'clock or between 3 and 4 o'clock. If the time is between 2 and 3, it must be about a quarter past two. But when the hour hand is standing on number 12, it has passed two fifths of the way from 2 o'clock to 3 o'clock, which means it is exactly 24 minutes past 2. So even without seeing the other hand we could guess that the time must be 2:24, that is, the other hand must be standing on number 24, which we know is not the case. So the time must be between 3 and 4. But since one of the hands is standing on 12, the time must be 3:12, in which case the hour hand must have covered one fifth of the way from 3 o'clock to 4 o'clock, so the other hand must be standing on number 16, which we know is exactly what we see. Therefore the time is 3:12.
:::

## 4.5 Puzzle 5

::: تمرین
We have a four-digit number of the form $\overline{abcd}$ in which the number of digits 0 used in the number is $a$, the number of digits 1 used in it is $b$, the number of digits 2 in it is $c$, and the number of digits 3 in it is $d$. What can this number be?
--- پاسخ
None of the digits of this number can be 3. For if $d$ were 3 (proof by contradiction), we would have to have three digits 3 in the number, so one of the other three digits of the number would also have to be 3; that is, one of the digits 0, 1 or 2 would have to be used 3 times, and since 3 is also used 3 times, the number would have more than four digits, which is impossible. Also, if one of the digits other than $d$ were 3 (proof by contradiction), then some digit other than 3 would also have to be used 3 times, which again contradicts our number having four digits.

So none of the digits is 3, and therefore $d=0$. Now $a$ cannot be 0, and since none of the digits is 3, $a$ is 1 or 2.

If $a$ is 1, then $b$ must be at least 1, since the digit 1 has been used at least once, as the leftmost digit. But $b$ cannot be 1, for if $b$ were 1 (proof by contradiction), we would have at least two 1s, which contradicts the choice of $b$. So $b$ must be at least 2, and since no digit can be 3, $b$ must be 2. Then $c$ must be 1, and so one of the numbers the problem asks for is 1210.

But if $a$ is 2, then two of the digits must be 0, and since we have used the digit 2 on the left of the number, $c$ cannot be 0, so the digits $b$ and $d$ are 0. Now it is clear that $c$ must be 2, and so the other number the problem asks for is 2020.
:::

## 4.6 Puzzle 6

::: تمرین
We have a ten-digit number of the form $\overline{abcdefghij}$ in which the number of digits 0 used in the number is $a$, the number of digits 1 used in it is $b$, the number of digits 2 in it is $c$, and so on, up to the number of digits 9 in it, which is $j$. What can this number be?
--- پاسخ
With an argument like the one in the previous problem, we can prove that $a$ can only be 6. So $f$ must be at least 1. But if $f$ were greater than 1, we would have to have at least two 6s; that is, we would have to use at least two of the digits 6 times each, so our number would have to have at least 12 digits, which is impossible. So $f$ is 1.

It now follows that $b$ must be at least 1. But $b$ cannot itself be 1, because then both $b$ and $f$ would be 1, so we would have at least two 1s, which contradicts $b=1$. And $b$ cannot be greater than 2, because if $b$ were at least 3, we would have to have at least three 1s and at least one copy of the digit $b$, and since we also have one 6, our number would have to have at least 11 digits, which is impossible. So $b$ must be 2. Now we can make only one more digit different from 0, and since $b$ has become 2, our number contains the digit 2, so $c$ must be different from 0. So $c$ is 1, and the number the problem asks for can only be 6210001000.
:::

## 4.7 Puzzle 7

::: تمرین
We have a barrel full of water, a 9-litre measure and a 4-litre measure, and no other container. We want to take 5 litres of water out of the barrel. How can we do this?
--- پاسخ
We fill the 9-litre measure with water and pour it into the 4-litre measure. Now 5 litres of water are left in the 9-litre measure.
:::

## 4.8 Puzzle 8

::: تمرین
We have a barrel full of water, a 9-litre measure and a 4-litre measure, and no other container. We want to take 6 litres of water out of the barrel. How can we do this?
--- پاسخ
First we fill the 9-litre measure with water and pour it into the 4-litre measure, then we empty the 4-litre measure back into the barrel. Again we fill the 4-litre measure from the 9-litre measure, which now holds 5 litres, and once more we empty the 4-litre measure into the barrel. Now 1 litre of water is left in the 9-litre measure, and we pour it into the 4-litre measure.

Now we fill the 9-litre measure and pour water from it into the 4-litre measure until the 4-litre measure is full. Since there was already 1 litre of water in the 4-litre measure, we must have poured 3 litres from the 9-litre measure into the 4-litre measure, so now 6 litres of water are left in the 9-litre measure.
:::

## 4.9 Puzzle 9

::: تمرین
Someone wants to send a four-digit code of the form $\overline{abcd}$ to a friend. Instead, he sends his friend the following 9 four-digit codes:
2186, 4351, 4521, 5127, 5916, 6384, 6924, 8253, 8517,
and tells him that in each of these codes at least one of the digits $a$, $b$, $c$ and $d$ appears in its correct place. Can his friend find the four-digit code $\overline{abcd}$ in this way?
--- پاسخ
We must choose $a$, $b$, $c$ and $d$ so that they agree with these 9 codes. If each of these digits made us agree with only two codes, we would have made a code that agrees with at most 8 of the 9 given codes, and so we would not have succeeded. So one of these digits must agree with three codes. If we look carefully, we notice that the only digit that appears three times in one of the places is the digit 2, which appears three times in the tens place (the digit 9, for example, appears twice in the hundreds place). So the best thing to do is to set $c$ equal to 2, since otherwise we will not reach our goal.

Now three of the codes, namely 4521, 5127 and 6924, agree with our choice of $c$. We put these codes aside and look at the six remaining codes. Looking at the units digit in the remaining codes, we notice that choosing 6 for the units digit is a good idea. So we set $d$ equal to 6. In the same way, by removing these two codes and looking at the four remaining codes, we find that the hundreds digit must be 3, and the other digit turns out to be 8. So the code that was sent was 8326, and it cannot be any other code.
:::

## 4.10 Puzzle 10

::: تمرین
$n$ is a three-digit number. $n$ has one digit in common with 123, but this common digit is not in the same place in the two numbers. $n$ has one digit in common with 456, but this common digit is not in the same place in the two numbers. $n$ has one digit in common with 476, and this common digit is in the same place in the two numbers. $n$ has no digit in common with 823. What is $n$?
--- پاسخ
Since $n$ has one digit in common with 123 but no digit in common with 823, the digit it shares with 123 must be 1. So one of the digits of $n$ is 1, and we know that this 1 cannot be in the hundreds place, because the common digit of $n$ and 123 is not in the same place.

Also, since the digit that $n$ shares with 456 is not in the same place, while the digit that $n$ shares with 476 is in the same place, this digit cannot be 4 or 6. So the digit that $n$ shares with 456 is 5, and the digit that $n$ shares with 476 is 7. Moreover, we know that 7 must be in the tens place.

Now, since 1 cannot be in the hundreds or the tens place, 1 is in the units place, and since 5 cannot be in the units or the tens place, 5 is in the hundreds place. So the number we want is 571.
:::

## 4.11 Puzzle 11

::: تمرین
In a class with both male and female students, one of the students says: "Exactly $\frac{12}{17}$ of my classmates are women." Another student says: "Exactly $\frac{5}{7}$ of my classmates are women." How many students are there in this class?
--- پاسخ
If we put the fractions over a common denominator, we see that the first student has said that $\frac{84}{119}$ of their classmates are women, and the second student has said that $\frac{85}{119}$ of their classmates are women. Now we must find out whether these two students were men or women. The first student must herself be a woman, since she has fewer female classmates than the other student, and for the same reason the second student must be a man. So there were 120 students altogether, of whom 85 were women. Since the first student was a woman, apart from herself she had 84 female classmates among the 119 other students, and since the second student was a man, apart from himself he had 85 female classmates among the 119 others.
:::

## 4.12 Puzzle 12

::: تمرین
We take five points on the real number line and work out the distance between each pair of them. We get 10 numbers, which in increasing order are
2, 4, 5, 7, 8, $k$, 13, 15, 17, 19.
What is the number $k$?
--- پاسخ
When we have 5 points on the line, working out the distance between each pair gives 10 distances, and since the given numbers are 10 different numbers, no distance occurs twice. We can see that the distance between the smallest and the largest number is 19, so we can take these two numbers to be 0 and 19 (it makes no difference which two numbers 19 apart we choose). Now, since we have the distance 17 but not the distance 18, we must have at least one of the points 2 or 17, and since no distance occurs twice, we must have exactly one of the two points 2 and 17. But since these two points lie symmetrically with respect to the points 0 and 19, it makes no difference which one we choose. So we take the third point to be the number 2.

Now we must create the distance 15. We can do this by choosing one of 4, 15 or 17. We know that we are not allowed to choose 17. So we are left with two choices, 4 or 15. If we choose 4, the distance 2 occurs twice, and as we said, this is not allowed. So we take the fourth point to be the number 15.

Now the distances that have not yet been created are 4, 5, 7 and 8. To create the distance 7 we could take one of the points 7, 8, 9 or 12. Choosing 8 or 9 creates the distance 6, which is not allowed. Choosing 12 creates the distance 3, which is not allowed. So we must take the number 7 as the fifth point.

So our points are 0, 2, 7, 15 and 19, and therefore $k$ must be 12.
:::

## 4.13 Puzzle 13

::: تمرین
Three people named A, B and C are in a room. A tells C a natural number greater than 1, say $a$, without B finding out. B also tells C a natural number greater than 1, say $b$, without A finding out. Then C decides to announce out loud either the sum or the product of these two numbers. C tells A and B that the number announced is either the sum or the product of their two numbers, but does not say whether it is the sum or the product. After A and B have heard the number that C announced, A says to B: "I don't know what your number is," and B says to A: "I don't know what your number is either." Can you work out what the numbers of A and B could have been?
--- پاسخ
You certainly cannot work out A's number from this information, because if that were possible, B could have done the same, and then he would not have said to A, "I don't know what your number is."

It is also easy to see that the answer to the problem is not one particular number, because if it were, B could have solved this problem and worked out A's number.

Moreover, it is not true that C can leave the two of them in doubt in only one way (for example, always by announcing the sum of the two numbers), because again, if that were so, B could read C's mind and work out whether C had announced the sum of the two numbers or their product.

So we must consider both possible cases: the case in which C leaves the other two in doubt by announcing the sum, and the case in which he leaves them in doubt by announcing the product.

Case one. C has left the two of them in doubt by announcing the sum. In this case, when the two of them hear the number $a+b$ from C, what do they think? A thinks that B's number may be $b$ or $\frac{a+b}{a}$. Why is A in doubt and unable to work out B's number? Because $\frac{a+b}{a}$ is a natural number. (For example, suppose A's number is 3 and he hears 8 from C. Would he think that B's number might be $\frac{8}{3}$?)

Also, since B is in doubt, we can conclude that $\frac{a+b}{b}$ is a natural number as well. Both of these can happen only if $\frac{b}{a}+1$ and $1+\frac{a}{b}$ are both natural numbers, which means that $b$ is a multiple of $a$ and $a$ is a multiple of $b$. So in this case we must have $a=b$. Therefore the numbers of A and B were equal, say both equal to $n$, and C announced the number $2n$. Note that we must leave out the exceptional case $n=2$.

Case two. C has left the two of them in doubt by announcing the product. In this case, when the two of them hear the number $ab$ from C, what do they think? B thinks that A's number may be $a$ or $ab-b$. Why would A, if his number were $ab-b$, still be in doubt and unable to work out B's number? Only because $ab-b$ is a divisor of $ab$. (For example, suppose A's number is 3 and B's number is 5, and C announces the number 15. At first B suspects the numbers 3 and 10, but after a little thought he crosses out the number 10, because he says to himself: if A's number were 10 and he heard the number 15 from C, he would never have said "I don't know your number", because he would have been sure that my number could not be $\frac{15}{10}$.)

So in this case $b(a-1)$ must be a divisor of $ab$, that is, $a-1$ must be a divisor of $a$, and this is possible only if $a$ is 2. So the numbers of A and B were 2 and $n$, and C announced the number $2n$. Again, note that we must leave out the exceptional case $n=2$.
:::

## 4.14 Puzzle 14

::: تمرین
We have a four-digit number $\overline{abcd}$ such that when we multiply it by 4 we get the number $\overline{dcba}$. What can this number be?
--- پاسخ
Our number cannot be greater than 2500, because otherwise (proof by contradiction), when it is multiplied by 4 it will become a 5-digit number, which goes against the conditions of the problem. So this number must lie between 1000 and 2500. Therefore $a$ is 1 or 2. But since $\overline{dcba}$ is four times a number, it is even, so $a$ cannot be 1. Therefore $a=2$.

Now, since our number is more than 2000, multiplying it by 4 gives a number greater than 8000, so $d$ is 8 or 9. But if $d$ were 9, multiplying this digit by 4 would give 36, so the units digit of $\overline{dcba}$ would have to be 6, which contradicts $a=2$. So $d=8$. Putting 8 in place of $d$, we conclude that the units digit of $4c+3$ must be equal to $b$, so $b$ is odd. But $b$ cannot be more than 4, because our number is less than 2500. So $b$ is 1 or 3. If $b$ were 3, multiplying it by 4 would give 12, so we would carry 1 at the end, which must be added to $4a$ to give $d=8$. Since $a$ is 2, this is impossible. So $b=1$. Now a simple trial shows that $c$ is 7, and so the number we want is 2178.
:::

## 4.15 Puzzle 15

::: تمرین
Fill the cells of a 4×4 square with the numbers 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 and 16 so that the sums of the numbers in the rows, the columns and the diagonals are all different.
--- پاسخ
First we put the numbers into the table as follows.

$$\begin{array}{|c|c|c|c|}\hline 1&2&3&4\\\hline 5&6&7&8\\\hline 9&10&11&12\\\hline 13&14&15&16\\\hline\end{array}$$

Now, working out the sums of the rows, the columns and the diagonals, we see that the sums of the two diagonals are equal. Now we swap 1 and 2. This swap affects two columns and one diagonal, and now the sums are all different.
:::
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
