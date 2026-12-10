# Preface

## 0.1 Preface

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
