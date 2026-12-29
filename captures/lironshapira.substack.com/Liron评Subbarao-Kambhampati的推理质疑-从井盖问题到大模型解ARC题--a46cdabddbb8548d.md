# Summary

Subbarao Kambhampati认为，大模型能提出新点子，但看似推理的表现往往可以用近似检索解释。Liron从圆井盖、解释笑话和凯撒密码等例子追问，答错陌生题能否证明模型没有推理能力。两人观点的差异也体现在如何看待模型借助程序验证答案、解决ARC图形题的表现。

Source: https://lironshapira.substack.com/p/liron-reacts-to-subbarao-kambhampati#transcript


---

# Liron Reacts to Subbarao Kambhampati on Machine Learning Street Talk

Doom Debates · 2024-11-28

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:00*

Rao is one of the foremost voices making the claim that LLMs can't truly reason. These are essentially n-gram models.

**SPEAKER_00** *00:00:07*

The old stochastic parrot claim. In general, the creativity part is something that LLMs are extremely good at.

**SPEAKER_03** *00:00:17*

We can make a Venn diagram, right? Like new knowledge, reasoning, creativity, and like different experts who are granting that AIs do or don't have all of these magical terms. Welcome to Doom Debates! Today I'm reacting to an episode of Machine Learning Street Talk with Professor Subarao Kambampati. This is from a few months ago. I've been meaning to get to it for a while because Rao is one of the foremost voices making the claim that LLMs can't truly reason. So it'll be interesting to dive into exactly why and what kind of examples he can give and how strong I think his argument is. I'm looking forward to listening to the podcast and making a judgment on that.

**SPEAKER_03** *00:01:04*

Some background info on Professor Kampampati. He is a professor of computer science at Arizona State University. He studies fundamental problems in planning and decision-making, motivated in particular by the challenges of human-aware AI systems. He has a PhD in computer science from the University of Maryland, and he's pretty active on Twitter at Rao2Z. All right, let's dive in.

**SPEAKER_01** *00:01:31*

Okay, so you've said that large language models are n-gram models on steroids, approximate retrieval systems or maybe even databases, and they can't reason or verify anything that they do out of the box. Oh boy, here it comes.

**SPEAKER_00** *00:01:45*

Tell us more. So first of all, I think the large language models, they are trained essentially in this autoregressive fashion to be able to complete the next word, you know, guess the next word.

**SPEAKER_03** *00:01:57*

That's obviously correct that LLMs are trained to complete the next word. But now let's watch Rao make this huge logical leap from LLMs are trained to complete the next word to LLMs. LLMs are basically just statistical n-gram models.

**SPEAKER_00** *00:02:11*

Here we go. And these are essentially n-gram models. They've been around since the time of Claude Shannon. The difference really is those n-gram models for n equal to 1 or 2 or 3. So we have pretty good understanding of bigram models, trigram models. If I say left and you tend to think of right, and that's sort of the trigram model sort of a thing. What actually is happening here is that we really, even the lowly GPT-3.5 happens to be, you know, sort of a 3000 gram model. So that means given last 3000 words, what's the most likely next word? It's the same idea, except on huge steroids. Ah yes, the old stochastic parrot claim.

**SPEAKER_03** *00:02:57*

He's basically saying, you know how naive AI from 50 years ago is able to just catalog the frequencies of different pairs of words in a text? Well, LLMs also catalog the frequency of like 3,000 word phrases and then somehow match them to other 3,000 words. Long story short, it's just word frequencies, okay? It's just stochastic parrot. So this is super hand wavy, and he even kind of admits why it's hand wavy in this next part.

**SPEAKER_00** *00:03:27*

The tricky part about this is the number of 3,000 word sequences, if you have about a 50,000 word vocabulary, is 50,000 power 3,000. And so if you are trying to keep occurrence statistics, which is the normal way to do n-gram models, we run into two problems. One, of course, is this humongous set of rows for which you need to have conditional probability table and what's the next word that's likely to come. Secondly, the other problem is the possibility that the same 3,000 words will occur more than once is essentially zero.

**SPEAKER_03** *00:04:08*

Right, exactly. So the two problems you just pointed out are exactly the reason why you're totally wrong, that these aren't n-gram models, right? So just to review Rao's two problems, because he got them correct. The first problem is, like he said, nobody could realistically build a lookup table where every row in the table has a string of 3,000 words in it, like a 3,000 gram. because 10 to the power of 3000 or some exponential like that is way too big to fit in the memory of any computer. So that's the first problem. And then the second problem, which is an even bigger problem from my perspective, is you don't see the same 3000 gram again, right? I'm just repeating what he said.

**SPEAKER_03** *00:04:47*

So he's talking about doing statistics in a space where it's not about frequency, it's not about statistics, right? So he just undermined his own claim. But now, supposedly, he's going to rescue his own claim and make it make sense again. Make it make sense, Rao.

**SPEAKER_00** *00:05:03*

The thing that's surprising about LLMs basically is we essentially are able to train this really large beast and this huge amount of compression that goes on. I tell students that when you think of GPT-3.5, people will be surprised that it has 176 billion parameters. I think, no, you should actually be so happy that it's only 176 billion because If you really are trying to do it in the full first principles way, you would wind up having 50,000 power 3,000. That's actually infinity in some sense.

**SPEAKER_03** *00:05:40*

Okay, so it's somehow a big n-gram statistical model that achieves a compression factor that's larger than the number of atoms in the universe. That seems like such a big compression factor that you're no longer talking about statistics. But go on, explain how it makes sense.

**SPEAKER_00** *00:05:55*

So because there's this huge compression going on, interestingly, any compression corresponds to some generalization. Because, you know, you compress some number of rows for which there would be zeros before. Now they might be non-zeros. And so for some words. And so this... What we found empirically is that when you complete with these trained models, they are giving completions that have very interesting properties. In particular, it's a generative AI system and so they capture distribution extremely well. What that means is they capture the style of the data on which they have been trained on. As English as a second language speaker,

**SPEAKER_00** *00:06:44*

I learned English with grammar rules, which almost makes no sense. Your first language, you don't learn grammar, you just learn to speak language. Second language, you tend to follow some rules and exceptions and rules and exceptions. That's a pretty hard way to learn a language. And I was continually impressed when GPT-3 and GPT-3.5 came around that they can't make a grammatically incorrect sentence.

**SPEAKER_03** *00:07:10*

Okay, hold on. I feel like we're getting lost here. Rao hasn't justified the claim that GPT-3.5 or GPT-4 is only... a statistical model that's really not much more than an engram model he's talking about compression and he's saying wow it's so impressive that they've like compressed it down to somehow a smaller statistical model and it speaks english with like the right statistical properties but hold on a second my competing theory is that it speaks english with good statistical properties because it actually understands english because it's not an engram model That's my competing hypothesis. So if all he's doing is pointing out, hey, it has good statistical properties when you look at the output.

**SPEAKER_03** *00:07:49*

Right. Any good solution is going to have good statistical properties. What happened to your claim that it's only an n-gram model? Justify that.

**SPEAKER_00** *00:07:56*

So the point is grammar essentially is a sort of a distributional characteristic and they capture that.

**SPEAKER_03** *00:08:03*

Grammar is a distributional characteristic and they capture that? Or what if grammar is not a distributional characteristic and they just actually capture the rules and the underlying structure of grammar and then they output it and then the output has a distribution because it's correct. Have you considered that alternative?

**SPEAKER_00** *00:08:21*

When I was speaking English as a second language, I knew what I wanted to say. I knew the content of what I wanted to say. It was the damn language. Putting it in the right grammar, that was getting in the way, right? And so I would tend to assume that if something can actually speak the language, maybe the content is easy because content was always natural to me. That is where people start thinking LLMs because they can speak good grammatically, correct English, good form language of any kind, programming languages, English, etc. Maybe they have already got the content fine too because we actually find content easier and the style harder.

**SPEAKER_00** *00:09:07*

That's actually the place from which all these reasoning claims for LLMs and the factuality of claims for LLMs come and they don't hold for NGRAM models.

**SPEAKER_03** *00:09:21*

It sounds like Rao's justification so far is just begging the question. He just went on a pretty long monologue saying, people think that they understand the content, and then they get it grammatically correct, and they just assume that they understand underlying content, like they understand the meaning of words, so they assume that they're reasoning, but they're not, they're engram models. Okay, we get your claim, but can you please justify your claim? Why are they engram statistical models?

**SPEAKER_01** *00:09:44*

I'd like to know. people out there are convinced that language models reason. I mean, for example, I had Raphael Millier on the show, and he was citing the example of Othello. And there was that paper where it's a board game, kind of similar to Go, and they said that it was learning this abstract world model, and it was generalizing. Why do people believe so deeply that these things reason?

**SPEAKER_00** *00:10:08*

So that's a very interesting question. The tricky part about reasoning is, If you ask me a question that requires reasoning and I gave an answer to you, on the face of it, you can never tell whether I memorized the answer and gave it to you or I actually reason from first principles. My favorite example is in the old days when Microsoft started having these interviews, they apparently used to ask this question as to why are manhole covers round? The very first sucker who had to answer this question basically had to do it from first principles. Basically, they had to realize that pretty much any other shape,

**SPEAKER_00** *00:10:54*

you can manipulate it such that the cover falls through and round is the only place where actually if you can play with the covers and they fall through, then all these holes would be coverless. This is a neat way of thinking, but The first few people had to do this. Right now, when anybody asks this question in an interview, the only thing you will know based on the answer of the candidate is whether or not they prepared for the interview, prepared by looking up the web and looking at what are the usual Microsoft questions. And of course, humans being humans, they will also try to say, even you know, that people want to know whether you can reason and so if you actually happen to

**SPEAKER_00** *00:11:38*

know the answer if you blurt it out that would give it away so you would act Take some time and then blurt out the answer. And so you can't tell just by the end part whether I was able to actually, I was reasoning or retrieving.

**SPEAKER_03** *00:11:55*

Okay, that whole example that Rao just gave, from my perspective, is dripping with irony. So in case you missed it, he's talking about that famous interview question from like 20 years ago where Microsoft would ask, why are manhole covers round? And the answer that everybody memorized is, well, if you had a square manhole cover on a square manhole passage, maybe somebody would lift the cover and rotate it. And then the side of the square would line up with like the diagonal of the manhole and then it would fall in. And that's incredibly dangerous. That's kind of like the cash answer that everybody's memorized. Part of the irony is that there's actually like five or six good answers.

**SPEAKER_03** *00:12:36*

For example, if you have a round manhole cover, you can roll the manhole cover so you can transport it more easily. Also, when you have a truck driving over a manhole, if you have a circular manhole cover, it's distributing the pressure evenly, which is good because you don't want cracks to form around the corners. It's just a more robust shape, the circle. Also, the manufacturing process for a circular cover is simpler because you don't need to line up the corners of something like a square during manufacturing. And then when you're placing the cover on top of the manhole, it's easier to align. And also, when you're cutting the opening of the manhole,

**SPEAKER_03** *00:13:13*

it's easier to do it with just a single cutting tool that's specialized for just cutting a certain round radius just all the way around the hole, as opposed to needing to make like four separate cuts. So the cutting can be simpler. And then there's reasons why the manhole shaft is better off being round compared to square. Like maybe that's easier to cut. Maybe that is a more robust shape that distributes pressure more evenly. So all of these different considerations that I listed, these are all dimensions of the manhole cover shape design problem, right? It's a multidimensional problem. It has connections to a lot of other factors. It's a kind of interesting problem.

**SPEAKER_03** *00:13:52*

The irony is that all of these things that I listed to that make the problem kind of rich, they all came from Claude. I just typed the problem into Claude and Claude gave me all of these answers. And it seems like Rao himself didn't realize that the problem had quite so many dimensions, right? He just acted like it was a single input and a single output. And the reason Rao thinks like that is because he didn't really do much reasoning when he thought through this example, right? He just heard the problem and he heard the solution and he filed it away in his head as an example of a problem with a single solution that everybody memorized. And ironically,

**SPEAKER_03** *00:14:24*

there was a way to reason through it and Rao didn't opt to do any reasoning or he didn't even opt to go and do like a broader web search to see if other people had other ideas. So there's a little bit of irony there that Rao himself, without even thinking about it, is being the non-reasoner here. But anyway, regardless of the irony, right? Because you can disagree with me. You could be like, no, no, no, it's not ironic. Rao knows about the other reasons. He's just making an example, right? My point doesn't look how ironic this is. My real point is, yeah, it's a bad interview question because it's on Google, because it's in textbooks about how to interview,

**SPEAKER_03** *00:14:56*

and because it's now at the point where you're able to answer it without reasoning if you want, right? If you care that much about memorizing interview questions, then you don't need to reason during the interview. And so if Rao himself were conducting an interview, I think he would know better than to use that question. He would use other questions that actually test the candidate's reasoning in real time, of course. I think everybody can agree that some questions don't require reasoning. And it's our job as people designing questions to ask questions that do require reasoning. Yes, input-output, question-answer. The question-answer relationship is one that sometimes can be solved with reasoning and sometimes not.

**SPEAKER_03** *00:15:37*

It has to do with the space of possible answers that need to be searched. If a question appears in a memorizable place, like an interview study guide, then it may have no degrees of freedom. You may just have to regurgitate the memorized answer. You can do that in a single computation step, a single memory lookup, and you don't need to reason. Now, if it had a bunch of degrees of freedom, like if the interviewer sketched out a complicated manhole shape and said, give me the pros and cons of this complicated shape, Now, maybe the only way to answer about that exact manhole cover shape might be to, instead of memorizing one answer, you might have to memorize 10 different criteria of how you go about analyzing a

**SPEAKER_03** *00:16:17*

manhole cover shape, right? How you go about analyzing the manufacturing difficulty, how you go about analyzing the pressure distribution once it's in place, right? So now we've taken O of one or a single computation step. Now, maybe we've turned it into like, well, now there's 10 different checklists you go down. And so it requires more reasoning, right? There's no shortcut. The entire field of complexity theory in computer science is all about putting lower bounds on how many computation steps you need to answer a question. And it doesn't really matter if it's a human answering a certain problem, if it's NP-hard, it's a certain complexity theory designation.

**SPEAKER_03** *00:16:51*

It doesn't matter if it's a human attempting to solve an NP-hard problem or if it's a computer attempting to solve an NP-hard problem. You don't have to look inside what the algorithm is doing. You're just able to say, hey, this problem, anybody who solves this problem must be doing some amount of computation. So similarly, you can just make an analogy from lower bounds on required computation, analogize that to lower bounds on required reasoning. And that's what I'm pushing back against Rao about. He's acting like question-answer pairs aren't sufficient to tell whether something is reasoning or not. No, you can embed a lot of evidence whether something is reasoning just by noticing

**SPEAKER_03** *00:17:31*

that they've mapped a question to a good answer. That is something you can do. And if you take his own example of the interview question, yes, it's a bad question. Don't ask that question. Ask another question like, hey, here's a piece of code you've never seen before. Help me debug this code. right? That's a question with many degrees of freedom. There's no way to cheat on that question. So ask good questions. That's my little rant. But now I think he's going to take it the other direction. He's going to be like, look, you can't ask a question to determine if something's reasoning. Let's listen.

**SPEAKER_00** *00:18:01*

Many of these reasoning claims come from facts like LLMs are extremely good on the standardized tests, right? And The thing that people forget about standardized tests is standardized tests have standardized question banks.

**SPEAKER_03** *00:18:15*

Okay, I see where he's going with this. He's saying, you get overly impressed seeing AIs pass your benchmarks because you don't realize that every question on the benchmark is similar to a Microsoft interview asking you about a manhole cover. They're just going memorized answer, memorized answer, memorized answer. So your whole set of questions is actually these O of one questions. Every single question is actually memorizable because you aren't varying the questions enough or you're not giving the questions enough degrees of freedom. You're always asking the exact same question. You're always asking, why are manhole covers round? You're not giving a dynamic variable type of manhole shape when you ask the question.

**SPEAKER_03** *00:18:56*

And that's why your tests are susceptible to memorization. I think that's his point.

**SPEAKER_00** *00:19:01*

Let's listen further. And I keep telling my students, you think that the hard part is answering the exam questions. Really, the hard part is coming up with interesting exam questions that haven't already been listed on the Course Hero, which is like this website of the kinds of the websites that exist now, where they take every possible question that has ever been asked on the exam or put on a question bank with the answer. And so students can pretty much try to prepare Hold on, that's a different point.

**SPEAKER_03** *00:19:39*

His point right now isn't that the round manhole cover shape question should really be a question about arbitrary manhole shapes? No, no, no. His point right now, apparently, is that writing test questions is harder than answering test questions, which is crazy, right? I mean, that's the inverse of the usual P versus NP claim that people make, right? Usually P versus NP is the observation that answering a question is exponentially harder than asking it in a lot of general cases, right? That's why we have the P doesn't equal NP conjecture, right? He's saying, no, no, no, no, no. Asking the question is so hard. If you can ask the question, then answering it is maybe not as hard.

**SPEAKER_03** *00:20:25*

Like, I don't know if I'm putting words in his mouth, but he's really emphasizing right now the difficulty of coming up with a new question to ask, which traditionally isn't thought of as a high computational complexity thing to be able to ask a question. And again, this isn't the point I expected to hear from him. So I do feel like he's shifting between multiple points. I'm not sure he's focusing on the same point for long enough for me to understand what his justification is. Let's continue to listen.

**SPEAKER_00** *00:20:54*

So this ultimately winds up being, in many cases where people think LLMs are reasoning, it winds up being the case that they're actually doing approximatory trial.

**SPEAKER_03** *00:21:05*

So this claim is, show me a really impressive example of an LLM answering a question that looks like it's using reasoning. For instance, maybe you'll give it what you think is a novel medical case study. Like, here's my situation. Doctor, help me. I've got this unique combination of symptoms and the LLM outputs. Well, based on this combination of symptoms, I think this and this condition may be my two top hypotheses for what might be wrong with you. And this kind of problem was unsolved until very recently, right? It's only very recently that AIs are getting better scores or similar scores on medical exams than humans. But it sounds like Rao's claim right now is,

**SPEAKER_03** *00:21:42*

okay, you take those examples that you're so impressed by, there's actually going to be something in their training corpus, like some sample exam or something that they actually memorized. And you actually just asked a question that was very similar to the thing they memorized, right? That's basically his claim right now.

**SPEAKER_00** *00:21:57*

Now, how do you show that? The usual way you get to show that is by a diagonalization argument. You almost, for example, I'll give you an example.

**SPEAKER_03** *00:22:07*

I'm very interested to see this example of proving by diagonalization that what looks like LLM reasoning is actually LLMs pulling up some memorized test answer.

**SPEAKER_00** *00:22:17*

Let's see. So I am interested in planning the capabilities of large language models. Planning is a form of reasoning. It's a form of reasoning involving time and action. One very simple kind of planning problems that people in AI planning have been looking at are things like block stacking. That is, you have a bunch of blocks in some configuration in the initial state, They could be just named blocks or colored blocks. And you want to have a different configuration in the goal state, and there's a bunch of actions such as picking up, putting down, stack, unstack. Given these actions, given this blocks world problem, can you come up with a sequence of actions that actually will lead to the goal state?

**SPEAKER_00** *00:23:00*

That's the planning problem.

**SPEAKER_03** *00:23:01*

Block stacking is typically a straightforward reasoning problem. Like early computers in the 1950s could follow a pretty simple set of rules to derive what series of actions could stack blocks a certain way, right? Typically the hard part of getting a robot to stack blocks turns out to be like looking at the blocks and identifying where to place its hand to pick up the block, right? It's kind of like the fuzzy parts of the blocks, not like the rigid logic of which block to place where. But okay, let's run with this example.

**SPEAKER_00** *00:23:29*

Interestingly enough, original LLMs like GPT-3, et cetera, were very bad at this. GPT-3, in fact, and GPT-3, in fact, I think in 2022, we wrote this thing when everybody is making claims about planning capabilities that, no, they can't. In fact, they get close to 0.6% accuracy. They're just guessing and then the action sequence won't lead them to go.

**SPEAKER_03** *00:23:52*

Yeah, so there's always been kind of an impedance mismatch between LLMs and these kind of pure logic problems or pure math problems, you know, like factoring a number. If you give GPT-2 or GPT-3 one of these earlier word completion AIs and you said, hey, how do I stack these blocks or how do I multiply these numbers or how do I factor this number? it would kind of be coasting, right? The same as like a human who doesn't really understand math or logic. And you're just like, hey, what's 52 times 43? And they're just like, ah, you carry the five and then you get 319. Like they're kind of like BSing it, right? They're kind of just like trying to trick you by spitting something out that sounds convincing, right?

**SPEAKER_03** *00:24:32*

That's normally the MO of LLMs. But with these smarter LLMs, they have like a big enough corpus where they start to get trained to predict the answer better, like an answer that makes more sense. So they can't just like BS some random digits at you because they've seen enough examples in their training corpus where somebody's factoring a number and the answer has more justification. Like, no, no, no, the factors are this because there's this internal structure, like they do a little bit of actual multiplication or actual addition or actual representation of block stacking. So things come online that are more than like shallow word statistics because that's the whole scaling hypothesis.

**SPEAKER_03** *00:25:12*

You scale these AIs to be larger and they stop being so surface level. They make the prediction more accurate because they actually have a deeper understanding and thereby they get a better score. Their loss function gets a lower value because they're doing better by actually understanding stuff. So I'm not surprised that he's using block stacking as an example of how the earlier GPTs didn't do well. But as we approach the limit of smarter GPTs, they seem to be using true reasoning to solve it. Or aren't they?

**SPEAKER_00** *00:25:41*

Let's see his claim that they still aren't. Interestingly, when GPT-4 came, and you might remember that Sebastian Buback and co-wrote this, the notorious Sparks paper. And so we were interested in seeing maybe are there the Sparks going to help the planning capability. So we checked GPT-4. Interestingly, it increased in accuracy. It's still nowhere near 100%, but it went from something like 0.6% to close to 30%. You know, so you can argue that, wow, if GPT-4 is 30%, GPT-5 would be maybe 70%.

**SPEAKER_03** *00:26:14*

Yes, I think we should all make that argument as something that has a very significant probability. I think we should all wonder if the next scaled up LLM will have higher than 30% accuracy on this particular type of test problem. And I don't think anybody can confidently say that it won't.

**SPEAKER_00** *00:26:30*

And by GPT-10, you can get 150% accuracy of some sort, right?

**SPEAKER_03** *00:26:36*

I get that that's supposed to be funny to talk about 150% accuracy, but he's also being very dismissive of a perfectly reasonable hypothesis.

**SPEAKER_00** *00:26:45*

The question that we asked ourselves is, can you explain this potentially in terms of just the retrieval as against actually reasoning? If you are doing reasoning, then if I change, I take the blocks world and change the names, things like instead of stack, I will say feast. Instead of unstack, I will say slap. Something like that. So if you have any background in logic, you realize that the predicate names don't change the dynamics of the system. And so any planner which can solve the original domain will can solve this with exactly the same efficiency and accuracy. You give this to GPT-4, it dies. And in fact,

**SPEAKER_00** *00:27:30*

we wrote this paper called Plan Bench Paper for NeurIPS 2023, which essentially shows both the Blocks World logistics kinds of planning problems as well as these obfuscated versions of them. And it's almost like a fun sideline for us that Karthik Valmikam, who is the lead author on that paper, He keeps running every new SOTA, LLM, GPT-40, Claude, and Gemini, and they all basically are stuck close to zero. because they are essentially guessing the plans for Bloxworld because they have the word, they have the usual words associated with Bloxworld,

**SPEAKER_00** *00:28:17*

which are stacking, unstacking, et cetera. And there's enough of the data for that in the web-scale corpora. But you change the words, they're completely lost. So that is a great way of showing essentially that they are not doing reasoning because if you were doing reasoning, you should be able to solve this just as easily as the original one. So, in general, I can understand why people easily fall for this because typically, as I said, when people answer a question that requires reasoning, you can't tell just on the face of it whether they just happen to have heard the question and the answer before they came into the room and they just blurted it out?

**SPEAKER_00** *00:29:00*

Or did they actually start from that question and answer it by, you know, reasoning?

**SPEAKER_03** *00:29:05*

Okay, there is actually some empirical substance to the argument he's making right now. I haven't looked into his Blocks World paper that he's talking about. But I have played around with some other examples that he's given in the past, like a year ago. I have seen some examples where if you go ask the AI a question, sometimes you can change the words a little bit and it will screw it up when it's kind of surprising that it's screwing it up. It's like, wait a minute, if it got the original question, shouldn't it still get this small variation? So he is on to an empirical phenomenon here, right? Like sometimes that is a real thing. But... It's not always that easy to screw up the AI.

**SPEAKER_03** *00:29:42*

Like we do have many examples where you ask it a question. It's a pretty hard question. The AI nails it. You ask it a variation of the question that it's never seen before. It nails it. The variation is still hard, but it nails it. You ask it another variation. It nails it. You ask it another variation. Oh, it messed up that variation. It didn't get perfect. You ask another variation, it nails it, right? So that's the behavior we see. It's like, yes, sometimes you screw it up, and it's like, wow, why did that screw it up? And when it screws up, it kind of makes you suspect like the whole illusion got shattered, and you're like, oh, man, you just betrayed me right now.

**SPEAKER_03** *00:30:15*

You betrayed me. I trusted you like you were truly reasoning, but then I modified the problem, and suddenly you had no idea what I was talking about, and that proves to me that you were faking it when I thought you were reasoning. I feel like that is Rao's argument right now. The fact that it doesn't robustly move with you to every variation that seems like a small variation shatters the whole illusion in Rao's mind. That's kind of my attempt to paraphrase his point. But here's the thing. It's not a requirement to nail every variation. It's already impressive to have even a decent rate, like a 30% rate, of getting a bunch of different hard questions right.

**SPEAKER_03** *00:30:52*

You can't dismiss that. Getting those hard questions right is ridiculously hard. That doesn't prove that it memorized. It doesn't shatter the illusion. Like, the fact that you changed and then it got it wrong... you can't then go revisit the instance that it got right and dismiss it. No, no, no, no, no. Those instances that it's getting right, like, you know, in the case of like the medical exam question, let's say it got one medical case study correct, and then I slightly changed the words, I obfuscated a little bit, and then it gets it wrong. That doesn't let me dismiss the medical case study that it got right, because the one that it got right, it wasn't like a multiple choice question where you guess A,

**SPEAKER_03** *00:31:25*

B, or C. No, to come up with the correct hypothesis, There's like a million different answers, right? So it was doing a one in a million guess. And it hadn't seen it before. It wasn't literally copied out of a book. It was a big variation, right? There were a lot of degrees of freedom changes from anything it had ever seen in an example set of test questions before. So that's really where I diverge from Rao. I remain impressed at the instances of difficult problems that it's getting right, even if I see trivial modifications then leading to it getting it wrong. That does not shatter the illusion that it's actually reasoning for the ones that it gets right.

**SPEAKER_03** *00:32:01*

And then you can ask, well, what if it mostly gets it wrong and it's rare for it to get it right? And I think that is the heart of the matter is how often can it get things right? And the ones that it gets right, how impressive is it that it got to the right answer? There's obviously questions that are very hard that if you'd asked me five or seven or 10 years ago, I'd be like, no, that's way harder than anything AI can do. Like we don't have a way to shortcut getting this answer right. We don't have a way to memorize these test questions and get them right. Even with... hundreds of billions parameters, that's not going to get you the right answer, right?

**SPEAKER_03** *00:32:31*

So they're clearly doing impressive things and it does not negate that just because some variations of it they're not getting right. I will give them this. I do think that it does represent a limitation, an imperfection, right? The fact that you can change some keywords and then have it some of the times screw up the AI's answer. I do think that indicates that they're not perfect yet, right? I don't think we have super intelligence yet. I don't think we have AI that can beat even a moderate human at like life skills, right? I don't think we're in the singularity yet. So he's raising a good point there, but to treat it as, in his words, a diagonalization argument or some kind of proof that they're not reasoning is

**SPEAKER_03** *00:33:08*

going way too far.

**SPEAKER_01** *00:33:09*

It might be interesting to have a small digression on what reasoning is. Now I'll give you my definition. So I think it is performing an effective computation to derive knowledge or achieve a goal using a world model and all existing semantics. So, you know, you can think of it very loosely as, you know, deriving kind of truths that we don't currently know, if that makes sense.

**SPEAKER_03** *00:33:33*

I feel like Tim is kind of throwing the kitchen sink into this definition. So first of all, he says performing an effective computation to derive knowledge or achieve a goal. Those things are kind of different. Are they both sufficient conditions? So if I just derive some knowledge and I don't achieve a goal, I'm reasoning. If I achieve a goal, but I don't derive any knowledge, I'm reasoning. can the goal be really simple? What if the goal is to just say anything, right? And then I've successfully said anything so that I just do reasoning. Did I do a trivial form of reasoning? Is there a scale of reasoning? If there's a scale of reasoning, shouldn't we just define the metric instead of try to use like a black and white definition?

**SPEAKER_03** *00:34:09*

So... I'm not really vibing here with Tim's definition of reasoning. It does kind of seem like buzzword bingo from my perspective. I haven't even finished reading his definition. He says, uh, drive knowledge or achieve a goal using a world model and all existing semantics. Okay. But again, it could be like a trivial goal. Like I'm not clear on where his definition really starts and ends. And the last thing Tim said is you can think of it as very loosely deriving truths that we don't currently know. So you really have to derive truth so they don't currently know just to do reasoning. Like it doesn't count as reasoning when I said, hey, I better check my email so I can find the coupon code for my Instacart grocery order.

**SPEAKER_03** *00:34:48*

Like I wasn't reasoning. I was just completing a meaningless pattern. I don't know. It felt like reasoning. It felt like I was chaining together some inferential steps in order to do something useful in my life. The kind of thing that an AI wouldn't even be super robust at doing today because it's kind of hard. That doesn't count as reasoning. Or maybe it's an easy form of reasoning. I don't know. I'm not getting a lot of productive value out of Tim's definition. And of course, if you watch the channel, you know my preferred definition where... It's really just whatever you do in the middle to answer sufficiently hard questions. So what I do is I punt all the meaty goodness of reasoning.

**SPEAKER_03** *00:35:26*

I punt it all to the mapping between the question and answer. I think that if you have a trivial question, it's not interesting to ask how much reasoning it takes to answer it. So if you have an interview question like the manhole cover and you know that the correct answer from the Microsoft interviewer's perspective is that you don't want the manhole cover to accidentally fall into the manhole and that's why it has to be round, then that's a single computational step, right? That's a single lookup. And so asking that question in a context where the exact answer is in the data, it doesn't require reasoning because there's this trivial shortcut. So you have to ask a question that doesn't have any shortcut if you want to claim

**SPEAKER_03** *00:36:06*

that reasoning isn't required to solve the question. I'm pretty adamant about this. Like I will kind of die on this hill that reasoning is only an interesting concept when you have a non-trivial input-output map, okay? And now once you do have a non-trivial input-output map and there's no cheating in the environment, like the environment doesn't have like some ready-made solution that you can just grab so that the input-output map actually does become trivial, right? So for example, if I asked you like, What is the prime factorization of, and then I give you like this thousand digit number. Well, normally I'd be very impressed if you could figure it out because factoring is

**SPEAKER_03** *00:36:42*

thought to be a very hard problem. But if it turns out that I ask you the question because I multiplied two large primes and then you found my post-it note where I wrote down the two numbers I multiplied and you just repeat back to me what you saw in the post-it note, like you're basically cheating. If you do that, then I'll be like, okay, well, the question I asked you just happened to be a lot easier because this extra context made it easier. So again, I'm only impressed by the amount of reasoning that it takes to answer a question. If something is fundamentally hard about the question, like if it has a high computational complexity, right? Like if it has like a known lower bound or a conjectured lower bound in the case of factoring,

**SPEAKER_03** *00:37:20*

it's kind of funny to me how like the Tim Scarce of the world or Keith Duggar, if you go and watch my debate with Keith, A lot of these guys will just not adopt my definition where it matters so much about the input and output of what you're doing. They really insist on trying to open the black box and being like, okay, if you did the right actions while you were solving the problem, then I'm going to give you credit for reasoning even without referring to what the problem was. Like that's more of their approach, right? They're more focused on the process, whereas I'm more focused on the relationship between the starting point and the destination. Right.

**SPEAKER_03** *00:37:53*

Like people who say like, oh, it's not about the destination. It's about the journey. I'm really much more about the difficulty of the destination, regardless of the details of the journey. It seems like Rao is on the Tim Scarf and Keith Duggar side of things where Rao, I think, really wants to open the black box and look into the process before he's going to be willing to count something as true reasoning. But let's hear what he has to say.

**SPEAKER_00** *00:38:17*

Yeah, so I would go back to, I mean, first of all, reasoning is pretty well defined from a logical perspective. I mean, that's one particular kind of reasoning that we have understood from the Greeks on, right? And, you know, that I always find that it's useful to just go back to that, even though, you know, there's all sorts of reasoning. Logical reasoning is certainly one very important kind of reasoning. And as you said, in the case of logic, given a set of base facts, you are able, you're trying to see whether some new facts will follow in the sense that in the deductive closure of the knowledge that you have are these other things present.

**SPEAKER_03** *00:38:56*

Okay, but if you're just talking about deductive reasoning, we've had computers that can perfectly deductively reason since the 1950s, right? So what is the missing piece here? Like you want to say that today's LLMs can't reason? They can certainly just call functions that can deductively reason perfectly, right? They can punt over to algebra solvers or all kinds of deductive reasoners. So why are we talking about this as the definition of the secret sauce that AIs don't have when, again, if you just focus on the difficulty of the problem, You're just talking about problems that were solved in the 1950s. Logically deducing things is something that we all know computers are much better than humans at.

**SPEAKER_03** *00:39:35*

Computers tend to be better than humans at logic. They tend to be better than humans at stacking blocks. Better than humans at finding the shortest route. Better than humans at playing a heavily logical game like chess. So where are you going with this route?

**SPEAKER_00** *00:39:49*

This is actually a very important distinction. Everybody in AI used to know a logical background. But nowadays, most of the grad students actually start with just deep learning courses and machine learning courses. This is very important technology. I'm not questioning that at all. But you need to understand that the in versus out of distribution, the usual terminology that people use in machine learning, that's for databases. For reasoning, you need to think in terms of deductive databases at the minimum, which is you're not just looking to see whether the stuff in the database, you know, basically whether the query that you're asking is the same distribution as the kind

**SPEAKER_00** *00:40:36*

of queries that you already presented previously.

**SPEAKER_03** *00:40:40*

I don't accept that premise that what LLMs are doing is checking whether their inputs are in distribution of stuff that they've seen before. I think they're getting novel inputs all the time. It's Rao's premise that they're not. It's Rao's premise that there's some sort of statistical relationship between novel queries that you and I are asking to our AIs. Rao claims that they somehow fall inside of a statistical distribution of inputs that these LLMs are seeing. I don't find that to be a meaningful claim. I haven't heard Rao justifying it, but he's kind of moving on, taking it as an assumption that there's some sort of statistical thing happening here,

**SPEAKER_03** *00:41:13*

and then he's going to contrast that with, it sounds like he's talking about prolog or datalog, right, these kind of deductive databases, and he's drawing a contrast, but I'm just not following his original premise about LLMs being statistical, but... Let's continue.

**SPEAKER_00** *00:41:27*

Instead, you're looking to see whether the system is able to compute things in the deductive closure. That's what winds up requiring logical reasoning. And there's no reason to believe that LLMs can do that. First of all, there are actually increasingly more and more evidence showing that this definitely can't do it. We've been saying that as a corollary of the fact that they can't do planning, they clearly must be failing in doing deductive closure. But people have even shown recently, there was a paper which talks about a transitive closure. Transitive closure is a poor cousin of deductive closure,

**SPEAKER_00** *00:42:12*

which is if you say A, P1, B, P2, C, you should be able to say A, P1, P2, C. If you can't do that, you certainly can't do deductive closure because transitive closure is a really small part of deductive closure. And so that's one way of realizing that LLMs cannot do reasoning.

**SPEAKER_03** *00:42:31*

Okay, here's another example where there is some empirical weight to this. Like I've seen examples of trying to tell LLMs to follow computer program instructions step by step. And what I see is that the LLM kind of starts doing it, kind of gets it, but then pretty quickly messes up. And then once it messes up, it tends to kind of spiral into messing up more and more, right? It doesn't really fix itself. So what he's saying about, hey, they can't even do transitive closure, they can't do deductive closure, it sounds very similar to what I've witnessed where it's like, hey, it pretty quickly screws up a problem that seems like it should be able to solve because of how smartly it's talking,

**SPEAKER_03** *00:43:07*

but, you know, it was all just an illusion because it can't even know that, like... the law of transitivity applies to a few variables, right? Like it messes up something that seems kind of simple and then it's like game over and then that proves that it like never knew anything because it can't even do the simple building block. And yet once in a while you give it like a harder problem and it somehow tells you the answer to the harder problem, right? Even though you kind of proved that it doesn't even understand the basics. Well, somehow it got the answer right to a harder problem, okay? Somehow it happened. I always talk about how I don't see a fundamental separation in the kind of reasoning that LLMs can do versus can't do.

**SPEAKER_03** *00:43:40*

I don't see a fundamental barrier, but I do see them not being robust. And in my mind, what would advance the next generation of LLMs is to just like mess up less often, which is what I would describe as the step from GPT 3.5 to GPT 4. I would describe that step as like, yeah, it's doing a lot of the same stuff and it's messing up less often. Right. I do see that progression. So from my perspective, when Rao is pointing out, like, look at this test we did where it messed up so many of these problems. Yeah, I agree. It sometimes messes up. But again, it's also impressive that sometimes you do give it instances of the same problem and it does get it right.

**SPEAKER_03** *00:44:14*

So it's not like you have a simple problem that it never gets right. I'm certain, I haven't seen the paper, but I'm quite certain that you're just talking about a fraction of the times it's getting it wrong. It's not always getting it right, but it's not always getting it wrong either. So when Raoul gives examples of things LLMs can't do, it's the point I said before. That doesn't disprove, that doesn't say, ah, so they were never reasoning all along. I feel like that is the crux of our disagreement. Because when I see certain inputs, novel inputs, complex inputs, somehow getting mapped to correct outputs... I'm pretty much ready to say, okay, it was reasoning.

**SPEAKER_03** *00:44:48*

Like that's pretty much all reasoning is in my book because you can't fake that. You can't fake your way to an answer to a novel medical case study. Try it yourself, right? Go try to take the medical exam and have like the biggest lookup table in the world and try to pass a medical exam. Like it's not easy because again, if it was easy, we would just have used a giant lookup table in the year 2010, right? It wouldn't have taken us until the 2020s to do this lookup table hack. So again, the crux of disagreement between me and Rao, it seems like Rao throws the idea of reasoning out the window when he sees examples that look easy to him that aren't being solved,

**SPEAKER_03** *00:45:23*

whereas I focus more on the miracle that some hard novel problems are able to get solved. And I say... The strong points tell you that reasoning must have happened even if they go together with weak points. A passing score on the bar exam or a medical licensing exam, those kind of passing scores, you never get those by chance. You can take the bar exam multiple choice every day of your life and you're never going to pass the bar exam, right? So the fact that the AIs are passing on these kind of hard exams, that to me is so much Bayesian evidence, right? It's so much... impossible to fake legitimate evidence that they're doing complex reasoning that if they then go on to choke on a bunch of really easy problems that's still okay i'm

**SPEAKER_03** *00:46:09*

still convinced that they're reasoning i don't throw out the evidence that they're

**SPEAKER_00** *00:46:12*

reasoning the way rao seems to be doing now people say but no there are things that llms are doing that are not considered base facts

**SPEAKER_03** *00:46:24*

Right, like I claim passing a medical licensing exam full of case studies is more than regurgitating base facts, right? That's why we couldn't do it until recently.

**SPEAKER_00** *00:46:34*

But that actually is because we don't really understand the training data. The training data is not something that we put together. It is the entire web. And everybody thinks that they know what's on the web. Nobody really understands how many things are on the web.

**SPEAKER_03** *00:46:50*

The answer key to every year's medical licensing exams are all on the web in the training data. When there's a new medical licensing exam, the questions on that exam are all just copied from exact questions on the web.

**SPEAKER_00** *00:47:03*

So I keep remembering this thing that when Palm, the old Google LLM, came about, one of its great claims to fame is it could explain jokes. Why is that like an AI task is beyond me.

**SPEAKER_03** *00:47:18*

Because it requires semantic understanding of concepts that are being referenced by words in the joke, usually with a ton of ambiguity, where the only way to dereference the pointer of what the joke is talking about is to actually have a web of interconnected knowledge about a bunch of different concepts, what many of us call solving the symbol grounding problem. So again, this is incredibly impressive that AIs in the year 2024 can explain arbitrary jokes, right? Like you can make up a new joke. You can have the AI explain it. I've seen it explain some pretty crazy jokes that even humans might have trouble explaining. And it gets it. Like we have AIs that get things.

**SPEAKER_03** *00:47:58*

So maybe that answers Rao's question as to why we test AIs on their ability to explain jokes. Seems pretty clear to me why we do that.

**SPEAKER_00** *00:48:06*

But it is surprising that it could kind of explain jokes. And so you'll be very surprised. Wow, it is actually able to do some sort of thing that's beyond the data. But really, I don't know that you know this, but there are humor challenged people in the world and there are websites that explain jokes. And these websites are part of the entire web crawl that the system has been trained on. And because of which, it's not that surprising. So reality is, in normal logical terms, you would think that I gave base facts and the system says something that's not typically a base fact, then it must have done some kind of a reasoning. But oftentimes, the web corpora

**SPEAKER_00** *00:48:49*

contain both what we would consider base facts and what we would consider parts of the deductive closure in an interesting mishmash way. And so when once in a while it actually winds up retrieving the stuff from the deductive closure, you would think it's actually reasoning because you think it couldn't have probably been in the web. That's because you don't know actually what's on the web. It's very hard to show that what is is and what is not on the web.

**SPEAKER_03** *00:49:18*

Rao is making a very bold claim here. He's saying, AIs explain jokes because they've been crawling various joke explainer websites, and they're really just regurgitating explanations of jokes that some human has written. Okay, Rao, just to prove you wrong, I took a joke that I thought up myself. It's actually a joke that I tweeted a couple months ago, and it actually went viral. So it's a pretty good joke. It's very dark humor. I joked about the October 7th Nova Music Festival massacre, so it's kind of gallows humor. The joke is, October 7th changed everything. Billy McFarland just changes LinkedIn to say he's the founder of the second worst music festival.

**SPEAKER_03** *00:50:02*

Okay, it worked better as a tweet. Like I said, it actually went viral, so I didn't delete it because a bunch of Jews were liking it. I'm Jewish myself, so it's okay to joke about it. But it's obviously a huge tragedy, right? So I don't know, maybe it is too soon. But anyway, listen, the point of this is that it's a novel joke, okay? It's proven to be entertaining to humans based on the Twitter virality. It also has no results on Google explaining it, which isn't surprising because I personally thought of it. So I type it into Claude. I say, Claude, explain this joke. October 7th changed everything. Billy McFarlane just changes Lincoln to say he's the founder of the second worst music festival.

**SPEAKER_03** *00:50:40*

What do you say, Claude? And Claude says, this joke references two separate events. One, October 7th, 2023 marked the Hamas attack on Israel, a tragic event that had major geopolitical ramifications. Two, Billy McFarland was the organizer of the infamous Fyre Festival in 2017, which became known as one of the biggest festival failures in history. The event promised a luxury music festival experience in the Bahamas but descended into chaos with inadequate accommodations, food, and infrastructure. It resulted in multiple lawsuits and McFarland's imprisonment for fraud. The joke implies that McFarland is making a dark, self-deprecating reference on LinkedIn by suggesting that his disastrous festival

**SPEAKER_03** *00:51:18*

is no longer the worst music festival in light of the October 7 attack which occurred during the Supernova music festival in Israel, right? So that's what I was comparing it to. The humor comes from the inappropriate and tasteless nature of McFarland attempting to make light of his own scandal in relation to a tragic event. The joke points out the stark contrast between what was merely a fraudulent business failure, fire, and a devastating humanitarian tragedy. Right, exactly, Claude completely understood my joke, and it's never seen that example before in the training data. What do you say to that, Raoul? I mean, to me, this answer is wildly impressive.

**SPEAKER_03** *00:51:52*

And to be honest, I typed it into GPT-4 too, and GPT-4 didn't quite get it. It was just saying, well, you're juxtaposing the Fyre Festival with some kind of event that happened on October 7th. And I'm like, do you know what happened on October 7th? And it was a little bit confused. It didn't make the connection to the Supernova Music Festival. But again, it doesn't matter what the AI sometimes can't do. It matters that once in a while they have this kind of stroke of genius. I mean, Claude got it on the first try and this is brilliant, right? This is a brilliant inference. This is the kind of thing that the people on Twitter read it and they got the inference that I was making and they thought it was worth retweeting,

**SPEAKER_03** *00:52:27*

right? And laughing at. I mean, this is like the essence of humor, right? So like part of what makes us human. And here's Claude just nailing it on the first try, right? Within like seconds of spitting out this output, right? Claude 3.5 sonnet. So I just don't see what Rao is getting at. He's kind of taking the pinnacle, the highlight, the crowning achievement of what today's LLMs are capable of doing. And then he's going to downplay it by claiming that it's coming from some existing knowledge base that a human wrote. And by the way, when I posted that joke on Twitter, I didn't just write it out. I made like a fake screenshot where you're looking at Billy McFarlane's LinkedIn

**SPEAKER_03** *00:53:05*

and you're saying that he's like changed his bio to talk about the second worst music festival. Anyway, too soon, right? I mean, Israeli hostages are still being held. Like, you know, I feel bad even bringing this up now, but it is a really good example of a novel joke. So I'm going to keep it in. Let's continue.

**SPEAKER_00** *00:53:21*

I actually have an experiment that this Tom Griffiths group did that I really repeat to a lot of people. That again makes the same kind of a point, which is one of the sparks that the original GPT-4 paper talks about is that GPT-4 can do cipher text decoding and scissor cipher decoding. What these guys basically did is check, because scissor cipher decoding is basically based on an offset. You take A plus 4, then you take the four letters off from A and then replace A by that. That's the usual thing. Offset, there's a code. And so they try to see how well the system GPT-4 decodes for different offsets,

**SPEAKER_00** *00:54:09*

1, 2, 3, 4, all the way to 25. And surprisingly, they find there's a huge peak at 13, and it's basically close to zero anywhere else. And why is that interesting? If you remember, or if you're old enough, you'll remember that in Unix, there used to be this, there is still a command called rot13. rotate by 13, which is, while Caesar Cipher is a general idea, 13 is the special case, you know, that is rotating letters by 13 is a special case that Caesar Cipher is more famous for. And there's tons and tons of data of normal text and rotated by 13 text on the web. So that's the part that LLM does well, and it doesn't do well for 2, 3, 4, all the way,

**SPEAKER_00** *00:54:55*

and any other number.

**SPEAKER_03** *00:54:57*

Okay, so the empirical observation is that GPT-4 is going to be better at spitting out Caesar Cipher decodings when it's ROT-13, when it's shifted by exactly 13 letters as opposed to like 4 or 5. Yeah, this is totally plausible. It maps to what's called System 1 in humans. So in humans, there are certain things that we just kind of process natively with more ease and fluency. There's things where there's more shallow patterns that we're just used to seeing over and over again, and so they become intuitive for us. Like if you're a human, if you're used to reading a lot of English, have you ever done one of those tests where you see a bunch of words and the

**SPEAKER_03** *00:55:35*

letters in the words are scrambled around, but you just kind of recognize that bag of words and so you can kind of read like it's no problem? Well, imagine you're learning Spanish, right? And you're not as familiar with the words, you'd probably do a lot worse at the bag of words test. But if you had more time to unscramble the words, you'd probably still do okay, right? You'd just take like 10 times more time. It's very much the same thing with NLLM and ROT13. So it just has kind of an intuition, a shallow pattern matching for a bunch of words that it's already seen ROT13 before. So they kind of flash into its next character. It can kind of get it as part of its smooth stream of consciousness.

**SPEAKER_03** *00:56:14*

It can kind of coast the way you as a human might coast if you're just reading these jumbled up letters in a language that you're familiar with. It's no problem. The answer just comes to you. I don't think that there's a profound insight of like, wow, GPT-4 doesn't truly understand the Caesar cipher. It only pattern matches ROT-13, and it's totally confused about a Caesar cipher with a step size of 5. I really don't think that's the case, because you can dialogue with GPT-4 or with Quad. You can dialogue about what is the Caesar cipher, how do I apply the Caesar cipher, what is the step-by-step, let's think step-by-step, and let's get the Caesar cipher for this word.

**SPEAKER_03** *00:56:49*

So if it brings system two online, right, this kind of explicit understanding of what the Caesar cipher is, it's going to nail it. And it's also going to be able to write Python code to do the Caesar cipher the same way that a human might essentially write code for themselves, right, give themselves instructions like, okay, one, two, three, four, five, I'm moving the letter by five, I know how to do this. So to me, this isn't damning evidence of like, oh my God, AIs can't truly reason because they have like a better pattern match for ROT 13 than ROT 4 or 5. Like this actually, it's almost like a human thing that they're doing, right? Like I identify as having a human brain that can sometimes coast,

**SPEAKER_03** *00:57:26*

that can sometimes do things comfortably. right? Like if I see piano sheet music, I play the piano. So if I see like a chord that I'm familiar with, my fingers will just kind of snap to where they need to be. And if you show me piano music that's in like a really weird style that I've never played before, suddenly I'm like really slow and I have a harder time with it. Am I just pattern matching? No, I'm reasoning about the music, right? I'm a fully general musical no player. It's just that some configurations just load right into my fingers, right? Because the whole end-to-end All the levels of the hierarchy are just, like, tuned to process this particularly efficiently.

**SPEAKER_03** *00:57:59*

But now Rao is going to take this evidence about the Caesar cipher in Rot 13, and he's going to try to generalize a point which gets back to the crux of our disagreement. I think he is drawing the wrong lesson from this kind of thing. Let's listen.

**SPEAKER_00** *00:58:11*

And I think if I might be so bold as to say what's somewhat wrong about the kind of empirical studies, narrow limbs, is that People tend to stop at the first sign where they get interesting results. I think you have to be very skeptical. You have to assume by thinking that the system does not have certain capabilities and then actually try to poke holes rather than write a paper right away.

**SPEAKER_03** *00:58:42*

No, sorry, I disagree. There are certain individual tests that if you see an LLM passing it, that's a eureka moment. When I wrote a viral tweet making light of the October 7 massacre and humanitarian crisis that's still ongoing, when I joked around about that and then clogged 3.5 sonnet, instantly unpacked why it was funny, that is a eureka moment. You can write a research paper about just that. If I then go and tweak the joke and Cloud 3.5 Sonnet suddenly doesn't understand it anymore, it fails to get the reference, it doesn't matter. It doesn't matter. That single example is incredible. There's nothing that can dampen the sheer excitement of getting that one particular example right.

**SPEAKER_03** *00:59:23*

It's like if I hide a bar of gold in the Sahara Desert, and I have a friend, I don't tell the friend where it is. The friend flies into the Sahara Desert at some random location, somehow goes to the right location where the gold is and grabs it, That is a very interesting thing that you can write a research paper about. Like, how the hell did that happen? That begs for an explanation. That is not a phenomenon that you can expect just by having that friend, you know, they studied a bunch of maps before. Like, what? No, something begs for an explanation. So just to reiterate, the crux between me and Professor Rao is that Rao thinks that you can undo this

**SPEAKER_03** *00:59:59*

kind of achievement. He thinks that as long as you can find variations that it doesn't get, then it shatters the illusion of the original achievement. But I'm telling you, nothing can shatter how impressed I am with the fact that it just unpacked my novel joke. Nothing can shatter that. That is a real reasoning achievement, Rao.

**SPEAKER_00** *01:00:19*

Currently, we are going through a hype cycle where essentially both in research and in commercial terms where people are just happy to write LLMs are zero short XXX, where XXX is reasoning, planning, something else, and mental modeling, et cetera, et cetera. It turns out for most of these, you can find that really you can explain the results from an approximate retrieval point of view because by diagonalizing, in fact, as I mentioned, the planning where you change the names, that's a diagonalization argument. What these guys did in checking whether it can do ciphertext decoding for something other than 13 is another diagonalization argument because if you know the general principle,

**SPEAKER_00** *01:01:04*

you should be able to do it. If on the other hand, you're memorizing, you won't be able to do it. And so that's a classical way of finding, but showing that it's not doing reasoning. But I agree that typically, in general, it's easier to be impressed because coming up with these diagonalization arguments is hard. But from a scientific perspective, we need to see whether or not they actually have these capabilities.

**SPEAKER_03** *01:01:29*

So yeah, what Rao just said is exactly what I'm saying is the crux of disagreement between me and him. So I think we've nailed it. I'm just going to beat a dead horse right now. I'm just going to reread you the last thing Claude 3.5 Sonnet said when I gave it my joke. And just keep in mind, Rao is telling you that this is not real reasoning, that this is just memorization. Here's that last sentence from Claude. The joke points out the stark contrast between what was merely a fraudulent business failure, the Fyre Festival, and a devastating humanitarian tragedy, the Supernova Music Festival. Claude figured out the deep meaning of the joke, Rao. When Rao talks about a diagonalization argument,

**SPEAKER_03** *01:02:09*

if I understand correctly, he's saying, ah, yes, you can take an example like this, but then you can build on it in a way that Claude will no longer work. But how does that undermine the achievement that it just did, coming up with such a good, perfectly on-point analysis? There's literally nothing that I would add to this analysis. It completely understood every little nuance of this joke. The fact that Billy McFarlane posting it on LinkedIn probably represents a lighthearted self-awareness by McFarlane himself and that that's inappropriate. Like all of those layers are as correct as they could possibly be. And you're telling me that this is just some lookup on the internet?

**SPEAKER_03** *01:02:48*

Let me go use his term. What do you call it? He calls it approximate retrieval. Like, oh yeah, everything that Claude just explained about that joke, that was just approximate retrieval. I've diagonalized away the idea that it was doing reasoning, guys. Don't worry, nothing's going on here. Just approximate retrieval. Just statistics. Are you kidding me? The statistics of comparing the Nova music festival in Israel to... Billy McFarlane's fire festival? That's in your statistical distribution? That's just using n-grams to figure out what the correct analysis of that joke is? Come on, man. Look at the actual example. There's many like this, right? When it passes benchmarks, it's doing this kind of stuff.

**SPEAKER_03** *01:03:33*

This is deep stuff. This is all there is. When it comes to being intelligent, it seems like this kind of stuff is pretty much all there is. It's not clear what else there is besides just doing it more robustly. That's it. I don't know what else there is.

**SPEAKER_01** *01:03:47*

Yeah, I mean, a few thoughts on that. I mean, it's interesting that people are not more skeptical. I mean, my religion is skepticism.

**SPEAKER_00** *01:03:54*

Yeah, I think science is supposed to be skeptical in general.

**SPEAKER_03** *01:03:58*

This part's annoying because they just keep going under the assumption that Rao is correct at downplaying the reasoning achievement of GPT-4 and Claude. And then under the assumption that Rao is right and we're wrong, now you have to psychoanalyze Liron. Like why can't Liron see how much of a stochastic parrot GPT-4 is? Let's psychoanalyze Liron.

**SPEAKER_00** *01:04:19*

In general, humans are not good at giving credit. to anything. In general, they would like to say it is their idea, except strangely enough, with LLMs, they're willing to give credit to LLM than to themselves because I think my cynical way of looking at it is if you say LLM did it, you get a New Rips paper. If you say you did it, who cares? It's not supposed to be impressive.

**SPEAKER_03** *01:04:45*

Yeah, so I'm just some guy who likes giving credit to LLMs, whether their output is a slightly modified version of some joke explanation that they saw on the web, or a totally novel, right-on-the-nose, zero-shot unpacking of the exact joke that I personally came up with. Yeah, whatever. I just like giving the LLMs credit. That's just my psychology. That's just my desire to write in Europe's paper. You got me, Rao.

**SPEAKER_00** *01:05:11*

To some extent, people are suspending their disbelief too easily and that is not a good thing for science. If I'm a start-up, clearly, the whole point is let's hope that the world suspends their disbelief while I make my millions. Science, it's a different thing. And so one of the interesting questions is what's going to be the half-life period of many of these LLMSR, zero-shot, XXX kind of papers. I have this full-on tongue-in-cheek. I have said on Twitter that when some of these papers are shown to be kind of wrong, they should lose their citations. Right now what happens is the bad papers which actually made claims that actually

**SPEAKER_00** *01:05:58*

were proven to be wrong, they still keep gaining citations because people say they said this and it was wrong. I think one way of designing the mechanism is that if I prove your idea to be wrong, I should get all your citations for the bad. To the extent for us, the citations are the currency. Obviously, I'm being facetious, but in general, that reduces the incentive for people to rush to print and hope that they may be right. Even if it's not right, they will get some amount of attention.

**SPEAKER_03** *01:06:34*

You want to talk about accountability for people's research papers? Look at your papers, Rao. I've actually tweeted to Rao a couple times about this, which is, I don't see Rao making a falsifiable prediction in any of these papers. Like when he says, hey, these can't really reason. When they explain jokes, they're just using memorized answers. I'm not seeing him put a stake in the ground being like, hey, here is my own benchmark. Here are some questions that have degrees of freedom that aren't on the internet. And I will privately test the next AI. And if it passes these questions, then that'll actually falsify my research because I predict that it won't answer

**SPEAKER_03** *01:07:09*

these questions. And of course, you know, show those kind of questions to an independent auditor, right, so he can't cheat. Or, you know, maybe publish them online, but ask the AI companies not to use them. Like, whatever it is, I don't see him making a falsifiable prediction. I see, I may be wrong, but from my perspective, I see Rao's MO as being to always look backwards, to always retroactively turn around and be like... hey, look, I found situations where current AIs aren't answering something, right? And all the way until superintelligence, you're always going to be able to turn around and be like, aha, there's still a gap between the current AI and superintelligence.

**SPEAKER_03** *01:07:44*

It's more inconsistent at zero-shotting these particular versions of Caesar Cipher, right? Like you can always find something. But Rao, like, let's put a stake in the ground. I would love to see you predict something falsifiable. I had the same problem on Twitter with Martin Cassato. He also is somebody who thinks he knows a lot of limitations about AI, but it's very hard to get him to predict something confidently. that AI won't be able to do in the next couple of years. In the case of Martin Cassato, he engaged with me enough to give me an excuse why he can't do it. He said, I can't tell you what AI is going to do in two years because I don't know what data

**SPEAKER_03** *01:08:19*

it's going to be basing its answers off. So I have no answers for you. And I try to keep the conversation going. I try to say, well, can you make a statement where conditioned on the AI being able to do something, we should expect to find a particular type of data? Or can you say, hey, assuming that it doesn't have this type of data that I can give you some description of, assuming that that doesn't exist, like this novel source of data, then I bet that it still won't be able to solve this. Like, I bet it won't be able to win gold in Math Olympiad unless this other new type of data set gets created. Can you at least say that? But he stopped responding at that point.

**SPEAKER_03** *01:08:54*

So I see both of these individuals as very much not participating in the kind of productive constraints on how humans need to do science, right? Because humans, we're all biased. We all want to be right. We all want to have the ego trip of being like, look, I knew this was going to happen. I call it, right? I don't fault you for having that ego. I mean, I feel the same way. We're like, I like to be right. I like to be credited for predicting things in advance. I hear you. But like Rao, the spotlight really should be on you right now to tell us what will the next AI, what will the next generation of AI not be able to do? The reason I think this is so important is because I think that if Rao had only

**SPEAKER_03** *01:09:32*

seen GPT 3.5, which couldn't quite unpack the joke that I told, I think, or maybe GPT 3 couldn't quite do it. I don't actually know exactly where the threshold is for GPTs being able to unpack the joke I told. All I know is that Claude can do it really easily right now. If you'd only shown Rao GPT 3, I strongly suspect Rao would be like, ah, yes, understanding this kind of novel joke is infinitely beyond the capabilities of LLMs because it's not in their training corpus. To me, that sounds very much in character for Rao to say that. I don't want to tell you for sure that I know that he wouldn't say that. Even he doesn't know if he would have said that or not because it's too late, right?

**SPEAKER_03** *01:10:09*

Like, we all already know that Claude can do it. But like... I think Rao is very much just using confirmation bias and just retroactively acting like he knows something about what AIs can't do, but he's heeding and looking at the results of what they can and can't do. I don't think he ever makes predictions about what they can and can't do. And so people like him, unfortunately, are always going to be around from the present all the way up until the time of super intelligence, you know, recursively self-improving super intelligence, you're always going to have people like Rout at every stage being like, aha, I knew that it can't do this after peeking at what it can and can't do.

**SPEAKER_01** *01:10:44*

I want to bring in creativity. So first of all, you know, when we do deduction, we are applying these rules that could work in any situation. But if you think about it, we can compose these deductive rules into this big kind of tree, into a big graph. It's similar to in the physics world. We talk of the physics world being causally closed, but we're talking about like a deductive closure. And what is the role of creativity when we traverse this graph?

**SPEAKER_00** *01:11:08*

That's it. First of all, that's an excellent question. In general, this actually... Despite the tenor of our conversation until now, I actually think LLMs are brilliant. They're brilliant for what they can do. I don't complain that they can't do reason, use them for what they're good at, which is unconstrained idea generation.

**SPEAKER_03** *01:11:35*

Okay, I reject that characterization of what LLMs are good at. I mean, yeah, they are good at idea generation, but if you look at my example of explaining my joke, that was highly constrained, and yet it nailed it, right? So it's perfectly good at constrained other person's idea explanation and understanding. But okay, unconstrained idea generation, what do you have to say about that?

**SPEAKER_00** *01:11:56*

In pretty much every human field of endeavour, you have this interesting juxtaposition between the creative idea generation and the laborious deductive idea checking. Even in math this is true. Fermat came up with this conjecture and of course also claimed that he proved it. Andrew Wiles spent 17 years of his life 200 years later to actually prove that what Fermat was saying is actually provable with respect to the mathematical axioms. with some math that was invented much later than Fermat, right?

**SPEAKER_03** *01:12:44*

This is kind of funny. It seems like Rao is doing a kind of reversal that I pointed out before. If I give you two different scenarios, scenario number one, some intelligent agent says, hey, look at this equation a to the n plus b to the n equals c to the n. I wonder if I could conjecture something about it having integer solutions with arbitrarily large values of n. That would be kind of interesting. Hmm, I wonder. And then scenario two, some other intelligent agent is like, okay, I'm supposed to prove that a to the n plus b to the n equals c to the n doesn't have any solutions under certain values of n. All right, let me just crunch through this. Let me see what it's going to take to prove it.

**SPEAKER_03** *01:13:22*

So you have these two phases of the prove, right? Coming up with what to prove and then crunching through and proving it. I feel like most people would want to say, ah, yes, the crunching part is more of the domain of computers and AIs, but look at the creative part. That is uniquely human. So there's a little bit of a reversal now when Rao is saying, look, AI can help you generate this idea that A to the N plus B to the N equals C to the N might be interesting to try to prove, but you need a human to crunch through what the proof is going to be. A little bit of a reversal, right? Now, of course, he's going to argue, well, no, Andrew Wiles, he had to invent new fields of math to prove it.

**SPEAKER_03** *01:13:55*

So... It's not a great example, but I am detecting a little bit of a funny reversal.

**SPEAKER_00** *01:14:00*

Anyway. Math requires both the creativity as well as the detective thing. And sometimes the same mathematician has both of them. Sometimes it's also the case that some mathematicians are better at the actual proof part and some are better at seeing the creative connection. Ramanujan, the guy from India, is like the most famous of his lot because he seemed to have had a creative generator that almost had a much higher density of being correct. And so he would just write these huge crazy series and write the answer with no proof. G.H. Hardy basically famously said, they must be true because if they weren't, nobody would have the imagination to write this.

**SPEAKER_00** *01:14:44*

He was obviously being facetious?

**SPEAKER_03** *01:14:48*

Actually, no, he wasn't being facetious. What he just said about Ramanujan's conjectures, some of them being so brilliantly inspired that how could they not be correct? That's largely true. That's actually an important insight. It applies to science too. When Einstein came up with the special and general theories of relativity, his attitude was like, look, this math fits so well to the constraints that I needed it to fit. It's very likely right. You guys can go do your experiments, but like, I know this is right because it's so over-constrained. When I found something that fits my constraints, this was so hard to find and so unique among what it could possibly be that I think

**SPEAKER_03** *01:15:28*

I got it, guys. I think this is it. And it's the same thing presumably with the search process that happened inside of Ramanujan's brilliant subconscious brain. He's plucking out these conjectures that the amount of constraints they had to satisfy to get promoted to something Ramanujan would conjecture He's already done a lot of the work. He's already traversed a lot of the bits of Bayesian evidence that you need, promoting a hypothesis, locating it in the space of possible hypotheses. A lot of times you've collected enough bits of evidence just to know what hypothesis to say. that the extra bits of evidence you then need from your environment to promote it

**SPEAKER_03** *01:16:05*

all the way to being super sure about it, those last few bits, yeah, those are important, but there's still a small fraction of all the evidence you've already collected to even know that you should name that hypothesis. So in the case of Einstein coming up with theory of relativity, most of the Bayesian evidence that he needed to believe that the theory of relativity was a true description of observation, he already had those bits even before the first experiment was conducted. This is actually... a correct description of how superintelligence is reason. It's okay to have this much evidence before you collect empirical data. So that part of what G.H. Hardy is saying seems to have gone over Rao's head because he called it being facetious.

**SPEAKER_03** *01:16:43*

I really think that he's missing something here. And it's the same thing with Claude explaining my joke, right? So the fact that it nailed this one problem to me gives me very strong evidence that it has what it takes to nail many problems. And if you vary the problem and show it getting it wrong, Like I keep repeating, that does not undo the amount of evidence that I gained by seeing it do one problem of this level of complexity right. You do not get one problem of this level of complexity right by coincidence. Again, that's the crux of our disagreement route.

**SPEAKER_00** *01:17:16*

In general, the creativity part is something that LLMs are extremely good at.

**SPEAKER_03** *01:17:23*

There's that funny reversal again. Rao is so intent on telling us that AIs can't reason that he's giving away like, okay, yeah, so they're great at this creativity thing. Okay, so now they're just creative. And actually, to use his precise language before, he said, unconstrained idea generation is the sense in which they're creative, right? So it has to be unconstrained and it has to be generation generation. Okay, but then if he's comparing it to the example of like Ramanujan and Fermat coming up with conjectures of things to prove, is that really unconstrained? Because these guys have a high hit rate, right? So it's not just like, hey, dump out any mathematical proposition.

**SPEAKER_03** *01:18:01*

No, it's dump out a mathematical proposition that... seems sufficiently high probability of being true, even though how interesting it is. And that is quite a showcase of what you call unconstrained idea generation. I would argue that having a high likelihood of being true is a huge constraint that you're calling unconstrained idea generation, right? And now you're saying like, okay, well, it's creatively coming up with these propositions. It's like, um... And you're telling me this isn't reasoning, like it's just popping out these propositions that have a super high probability of being true and aren't found in any previous textbooks. Like this is your boundary that you're saying LLMs can do versus things that they can't do.

**SPEAKER_03** *01:18:40*

They can just be geniuses at telling you mathematical propositions that have an unusually high chance of being true.

**SPEAKER_00** *01:18:48*

I'm pretty confused. There's nothing wrong with having ideas. The only thing that civilization needs is that when you get the idea, you check whether the idea works. That's the robustness aspect. If it doesn't work, you give up on this idea, go for something else. And we typically find that verification of an idea is easier, having the idea is harder. Okay,

**SPEAKER_03** *01:19:12*

what Rao is saying now, I think he is actually confusing himself because he's invoking this idea of P versus NP, the idea that oftentimes finding a solution to a problem can be really hard, but then once you've got the solution, verifying it is easy. And he's making a connection. He made it earlier to like, hey, look at Fermat's last theorem. It was relatively easy for Fermat to kind of have the brainwave of like, oh, this would be fun to prove. But then Andrew Wiles had to spend like 17 years and invent new math. And it was actually really hard for him to prove. And originally, Raoul's point was that AI could have helped do stuff like what Fermat did.

**SPEAKER_03** *01:19:50*

It could have helped generate these ideas for cool things to prove. And then it takes a real human genius who can reason to search through the space of possible proofs and prove that theorem. Because stating a theorem, that's not the hard search problem. The hard search problem is actually searching through the space of proofs and finding a valid proof. And then you get an easy verification problem, which is to go step by step through the proof as written and verify that the found proof is a correct proof. Right. So there's actually there's three different steps. Right. There's coming up with a conjecture that you think would be cool to try to prove. And then there's doing all that hard work and labor,

**SPEAKER_03** *01:20:30*

a creative labor of finding a proof if you can or maybe proving its negation. And then the third step is the easy step of just reading through the proof and verifying that, like, yes, this is approved. I think he's getting himself confused because, Raoul, what exactly is the part that AI can easily do versus the part that AI can't do? Because back when we were talking about Fermat's last theorem, you made it sound like, ah, yes, AI can help generate the theorem. AI cannot search the space of possible proofs. But what are you saying now about what AI can do and what humans can do?

**SPEAKER_00** *01:21:03*

In fact, in our lives, we would have friends sometimes who are fount of ideas. So you get stuck, you ask, hey, Tom, do you have an idea on how to do this? Tom may not have a big stake in this, but they are good at generating ideas. They'll give an idea, and it's your responsibility to check if it actually works. And when it does work, we tend to give much more credit to Tom because Tom gave the idea. But Tom didn't prove that the idea was right. You proved it. And it's easy for us to kind of verify, and we think idea generation is the more important thing. LLMs are actually good for the idea generation, and they're actually bad for the thing that is easy for us to some extent,

**SPEAKER_00** *01:21:48*

which is verification.

**SPEAKER_03** *01:21:49*

Yeah, I'm still confused. In the example with Tom, okay, Tom threw out a conjecture. And then for you to find a proof of Tom's conjecture in general is a very hard search problem. So you put in that sweat, right? You solve this potentially exponentially sized search space problem. And then, yeah, once you solved it, you can show your proof to people like Tom and they can easily verify it. So maybe Tom had some way to easily throw out potential candidate things you could prove. And then Tom had no problem verifying your proof because proofs are easily verifiable. Okay. But is the hardest thing in this whole interaction your own sweat, your own search for a proof?

**SPEAKER_03** *01:22:28*

I think Rao is getting confused and he's starting to use the term verification in the context of like, oh yeah, you verified Tom's conjecture by searching for a proof of it, right? So that, I feel like he's confusing himself.

**SPEAKER_00** *01:22:41*

LLMs are actually good for the idea generation, and they're actually bad for the thing that is easy for us to some extent, which is verification.

**SPEAKER_03** *01:22:50*

I don't think he meant to say LLMs are bad at verification. I think he meant to say LLMs are bad at doing the logical search work, right, at searching the exponentially branching tree of possible logical proofs. Okay, LLMs are bad at that. I think that was his point, and then he started getting confused and saying... LLMs are bad at verification, which is something that should be easy for everybody.

**SPEAKER_00** *01:23:12*

And so in general, the creativity part is making the inductive leaps to cut down the search. So that if you just make an idea and you don't actually check if it works, then it's just an idea. Okay, but then once you can, if you have hopefully a generator of ideas that has a higher density of good ideas, it can reduce the search quite significantly in terms of, and so that's sort of the way creativity and the reasoning come together. Inductive versus deductive leaps. Inductive leap versus deductive closure. The inductive leaps basically are all the imagination, all the creativity part.

**SPEAKER_00** *01:24:01*

LLMs are actually quite good at some of those things because it's no skin of their nose. They're giving you ideas. You ask and they will give you ideas. But you have to check whether that idea actually makes sense in the context of all the constraints of the problem.

**SPEAKER_03** *01:24:18*

If I have a problem I want to solve, and there's a lot of different constraints as part of the problem, and somebody threw out an idea that I want to check, and I just take that idea and I just put it into an LLM prompt, I write the idea, I write all the different constraints that it has to solve, I write the problem, and I ask the LLM, hey, what do you think? Do you think this idea might be plausible with these constraints? Why shouldn't we expect the LLM to give us a pretty good answer? Why shouldn't we expect the LLM to work with all of these constraints? I mean, when it analyzed my joke, it was working under a lot of constraints. I was like, hey, I wrote something.

**SPEAKER_03** *01:24:52*

I think it's funny. There's some connection here. Find the connection. Tell me what it is. Tell me why it's funny, right? I mean, what's fundamentally the problem here? I think before Rao was trying to say, well, the problem is that if there's a logical deductive search involved, LLMs aren't good at that. But he's kind of talked himself into this other claim where it's like, oh, I bet it's going to have a hard time verifying if a candidate creative solution obeys enough constraints. Like, what are you talking about? Like, what is the fundamental distinction here? I'm completely confused.

**SPEAKER_00** *01:25:22*

In general, people in more creative fields, things like design, engineering design, which straddle the creativity aspect as well as the realizability aspect. Architecture is another one. They tend to almost say that during the ideation phase, you need to be unconstrained. And then once you get good ideas, then you have to make sure that actually the building which looks like that can be supported with the kind of strengths of materials that we currently have. Otherwise, it's just a beautiful looking building that you cannot build it. And so this second part is equally important and one of the hope is when people do

**SPEAKER_00** *01:26:11*

architecture courses, let's say, they tend to constrain their generator, their ideation phase such that they're more likely to come up with ideas which are likely to be realizable.

**SPEAKER_03** *01:26:25*

Okay, I still have no idea how he would analyze the creativity and the reasoning involved in suggesting something like the conjecture of Fermat's last theorem. Because these kind of conjectures are only interesting when your hit rate isn't just 50%, right? The thing about Fermat's last theorem is that The statement of the theorem, you know, a to the n plus b to the n equals c to the n, I mean, the way the formula looks, it looks like it's taken out of God's book of formulas that might be true. You know, the mathematician Paul Erdash talks about, like, God's book of elegant proofs. It's such an elegant statement, and it seems like you're really learning something about math if you learn that

**SPEAKER_03** *01:27:02*

that is true. A typical proposition might sound more like this. Hey, I bet there are infinitely many primes p, such that p plus 1 is divisible by the sum of the digits of p. That's kind of cool, but whether you learn the answers one way or the other, it just doesn't feel like you've learned quite as much about numbers as you have when you look at Fermat's last theorem, because like, okay, sum of their digits, that might be kind of contingent on base 10. It might just be like some random trick. It's probably going to be easy to prove. And that's the thing about Fermat's last theorem. The very fact that it turned out to be really hard to prove, that actually is evidence of like how important it is,

**SPEAKER_03** *01:27:40*

right? Like how much underlying structure it must have. That it's kind of like on the borderline of like you can imagine that number theory is almost willing to let it be false, right? It's not hell-bent on making it true. I don't know. It feels like there's something very... significant about it. Like if it's a candidate for the G.H. Hardy reaction of like, wow, the fact that you even thought to scrawl this in the margin to me makes me feel like you're onto something, right? There's something a little bit more special about that than the sum of the prime digits thing that I just said, where I really just pulled it out of my butt. I'm like, okay, adding digits together, whatever.

**SPEAKER_03** *01:28:12*

Anyway, back to my confusion about Rao. Rao keeps talking about how cool it is to creatively generate candidate hypotheses, but he's not explicitly addressing the hit rate that we need out of these hypotheses, right? Because if you have a very, very low hit rate, what use is the creativity? The creativity is useful to the degree that the hit rate is high. Imagine that you're trying to write a research paper and and you're trying to get your PhD or you're trying to get published, and you've got this helpful assistant. The job of the assistant is to do what Rao says the AI assistant is good at, which is to generate candidate hypotheses that you can then prove and you can

**SPEAKER_03** *01:28:51*

verify the proof. Its job is to be the creative one, according to Rao. But the problem is every time it spits something out for you, you start working on it and you realize it's a dud. And this happens like a thousand times. Either it's like trivial to prove true or false, or maybe it's like too hard to prove true. And if you do manage to prove true, it's just like an ugly proof that doesn't deserve to make it in the research paper. Like the point is, in some sense, you've got this creative generator, but the hit rate of what you need is low. I feel like that undermines what Rao is claiming, that these creative systems are useful. So I think there's a hidden assumption in what Rao's saying,

**SPEAKER_03** *01:29:25*

which is that like, okay, sure, yeah, AI can be creative as long as it's unconstrained, but wait, no, it is constrained. Like there's some useful constraint that you're giving it that it's hitting. It's hitting a target. And then is he claiming that hitting a target is merely creative, but it's not reasoning? You don't think there's some underlying reasoning going on that's enabling the AI to consistently hit a target in a scenario where it's hitting a target? This important kind of discussion seems to be totally missing from Rao's analysis. He seems to be... Leaning on this distinction where you can have a system that's just unconstrained idea generation,

**SPEAKER_03** *01:30:01*

but he's not acknowledging, wait a minute, if it's fully unconstrained, it's not useful. If it's useful, then it must be operating under some constraints, right? He's not addressing that.

**SPEAKER_00** *01:30:10*

That's my way of looking at where the creativity and the reasoning part come in. And it's very relevant with LLMs because I would use LLMs for their creative things because not, mostly because Ideas require knowledge. It's like ideation requires shallow knowledge of very wide scope.

**SPEAKER_03** *01:30:39*

Idea generation requires shallow knowledge of a wide scope. So when Einstein generated the theory of relativity, that was shallow knowledge of a wide scope. It seems like he had to research pretty deeply into what constraints he was trying to solve, like invent the constraints, explore a bunch of math to figure out which math was able to fit Minkowski space, the particular set of equations that got him all the properties he wanted. you're telling me that that was shallow knowledge of a very wide space? It sounds like you're just thinking about certain examples, right? Like, okay, fine. Maybe if I think of a joke, I'm just making connections where I have a shallow understanding of the different

**SPEAKER_03** *01:31:17*

things involved. Fine. I agree. Sometimes creativity is a search where the knowledge of the different things you're searching is shallow, of course, but that's not a defining property. That's not a characteristic of creativity, right? It just seems like a convenient thing that is supporting your hand-wavy model but isn't fundamental to intelligence. So why would you say that, Rao? How confident are you about this assertion? Because if it's a load-bearing assertion of your whole mental model of what creativity is, what reasoning is, if you're that confident that idea generation always makes shallow connections, then we need a new term to define what it is that made Einstein's breakthrough possible.

**SPEAKER_03** *01:31:56*

Because I don't think you've accurately described it.

**SPEAKER_00** *01:31:59*

Analogies are a great case where LLMs actually do better than normal people, a man on the street. And to do analogy, you need to have at least significant amount of knowledge about the world. So if you want to sort of analogize how things in Finland will work, knowing how things in India will work, you need to know something about these countries. And not everybody might know them, so they may not be able to construct those analogies. Whereas LLMs actually have been trained on the entire world's data. And so they can make these kinds of shallow, unguaranteed leaps And then you have to pick up and check whether or not that thing holds. So that's one great place for them.

**SPEAKER_03** *01:32:47*

Okay, clearly analogies themselves aren't shallow because the deepest thinking is performed by analogies, right? We just call them deep analogies. It sounds like the substantive claim Rao is making now is the claim that LLM thinking is always shallow. Like LLMs never produce output based on deep thinking of any kind. which if you ask me, it was somewhat deep the way that it interpreted my joke, or like it's somewhat deep the way AIs can process a medical case study, or even just start following the instructions of the factoring algorithm, like not robustly, but the fact that they're starting to follow it, I would call that somewhat deep, right? Like the ability to go step by step, I'd call that somewhat deep.

**SPEAKER_03** *01:33:27*

So the only new piece of what Rao is saying here is he's saying, well, of course LLMs are going to be good at some analogies, the shallow ones, because... They're shallow pattern matching. They're doing something with statistics and engrams that are suddenly letting them make analogies work. I think Rao is probably implicitly granting that using vector embeddings is doing a lot of heavy lifting, right? So like in Rao's model of the world, sure, yeah, okay, we've grounded these symbols and we're making analogies, but it's just because vector embeddings are really powerful, right? So like, sure, they kind of locate the true meaning of the word in vector space,

**SPEAKER_03** *01:34:04*

but they don't do much beyond that, I feel like is Rao's position, right? I would be surprised if he didn't grant that they at least do that much. So that's kind of interesting that he's not explicitly acknowledging how amazing that part is, right? He's just skipping over to being able to criticize how little analogical reasoning they do past that point.

**SPEAKER_01** *01:34:25*

If you don't mind, I want to just gently push on this creativity thing. So you said that in order to generate ideas, we need knowledge. But reasoning is about creating new knowledge. And if you think about it, we could just be completely open-ended when we generate our ideas, and that wouldn't be very good. Or it can be guided by intuition or existing knowledge. I think there's a difference between inventive creativity and combinatorial creativity. So I think there should be some form of reasoning even in the creativity itself.

**SPEAKER_03** *01:35:00*

Yeah, I mean, if you want to characterize LLMs as only being useful for idea generation, you really have to explain why the hit rate of their idea generation is high, right? I didn't ask Claude to generate ideas for what my joke could mean. I just asked it to give me the best guess, and the best guess was right. And I feel like the best guess is often going to be right on a lot of these jokes. Similarly with a medical diagnosis, if you ask it, hey, give me the top five things that might be wrong with me, you're going to get a high hit rate, right? At least as good as any doctor, right? That's what the benchmark is showing that in a lot of these case studies,

**SPEAKER_03** *01:35:35*

they're matching the human doctor at listing things that are correct to diagnose you with, right? So is that unconstrained creativity? Is that shallow analogies? Is that pattern matching? Or is that reasoning right the ultimate thing that he doesn't want to admit that AIs can do right is there really such a difference because he's carving out things that he's willing to say that they can do right he's willing to say that they can do this unconstrained creativity like he literally uses the word creativity right whereas if you look at somebody like David Deutsch he typically says AIs don't create any knowledge and they're not showing true creativity right now

**SPEAKER_03** *01:36:14*

I guess David Deutsch doesn't really use the term reasoning, if I remember. He's more about creating new knowledge and creativity. So we can make a Venn diagram, right? Like new knowledge, reasoning, creativity, and like different experts who are granting that AIs do or don't have all of these magical terms. Whereas from my perspective or the Eliezer Yudkowsky perspective, It's really just optimizing, right? You take an input, you try to map it to an output. The output represents a small target in a big search space. If you can do that mapping correctly, and it's not just a trivial algorithm, like the search space does indeed seem very vast, and yet you're navigating it anyway,

**SPEAKER_03** *01:36:53*

then you're doing reasoning, you're doing creativity, you're doing intelligence, like all of it just falls out, right? You're basically just doing magic. You're achieving something that is going to give you power over the universe. So that's my preferred framework. It seems really crisp. There's a lot of useful math you can do around it. But no, right? People like Rao have to insist that, okay, it can do creativity, but it can't do reasoning. And Tim Scarfe is pushing back in a really useful way. He's saying, well, kind of like what I said, he's like, okay, but if the creativity is useful, you got to figure maybe there's some reasoning happening inside the creativity, to power the creativity.

**SPEAKER_03** *01:37:25*

And Tim Scarf is suggesting, what if we can carve out two types of creativity and we can say that AIs can only do combinatorial creativity, but they can't do inventive creativity. That sounds to me like David Deutsch's create new knowledge, right? So Tim Scarf is just trying to draw a boundary in maybe the same place David Deutsch would draw the boundary, right? Which again, I wouldn't do, but it's an interesting question to put forth to Rao.

**SPEAKER_01** *01:37:49*

And that leads me to think that language models are surely limited in the types of things that they can create because they're bounded by the training data.

**SPEAKER_00** *01:37:57*

I agree, but my point is that compared to you and me, they have been trained on a lot more data that even if they're doing shallow, almost pattern match across their vast knowledge, to you, it looks very impressive and it's a very useful ability.

**SPEAKER_03** *01:38:21*

As you keep listening to Rao's answer, keep in mind, Tim Scarfe is asking him, what type of creativity do they have and what type do they not have? And keep in mind, I showed you an example where Claude, I asked Claude to explain the joke, and Claude said, the joke implies that McFarland is making a dark, self-deprecating reference on LinkedIn by suggesting that his disastrous festival is no longer the worst music festival in light of the October 7th attack which occurred during the Supernova Music Festival in Israel. Remember Claude's response to my question and try to connect that, try to see if that squares with what Rao is saying here about what LLMs can and

**SPEAKER_03** *01:38:57*

can't do.

**SPEAKER_00** *01:38:58*

there's this very interesting point about whether in fact the creativity that a machine creates is considered, as you said, combinatorial versus something beyond. But that becomes almost a second-order question if you don't even have a tool which actually generates this combinatorial creativity over vast knowledge. That's where they really shine. And for that perspective, I am willing to use them for that creativity aspect. I would almost never use them for reasoning aspect because reasoning requires some kind of a guarantee that what you said is actually true. I can't believe that.

**SPEAKER_00** *01:39:44*

They are not going to be able to do that for at least the usual correctness considerations. They can do it better for style in general. That means they can create an essay that looks more like a well-written English essay, as again as making sure that the content of that essay is actually factual and maybe even making interesting deductive closure claims, which is actually going from the premises towards more interesting. That's the part that I don't believe LLMs can do, but they can write and also check the style of another essay because that's what they're good at. To some extent, actually, autoregressive LLMs are a specific form of generative AI.

**SPEAKER_00** *01:40:32*

And Generative AI learns properties of a distribution. Style is a distributional property. Correctness and factuality is an instance-level property. And LLMs do very well on the distributional properties because they're distribution learners and they're not going to give you any guarantees about instance-level correctness. And so we do have other tools, obviously, and we can put them together.

**SPEAKER_03** *01:41:01*

I didn't detect any connection whatsoever between what Rao just said and the example of explaining my joke. For example, when he talks about distributional properties, how does correctly getting all the references to my joke and explaining them and explaining why the joke is funny, what's the distributional property of that? Or Rao's point about how LLMs can mimic style really well, but they don't get factual content reliably. Okay, well, all of the factual content in its answer to explaining my joke was perfectly on point, right? There were no factual inaccuracies. And what did its response have to do with style? It just wrote it in a good, informative English style.

**SPEAKER_03** *01:41:39*

So again, Rao just seems to be talking past this amazing achievement that LLMs are doing, right? I gave you one example. I could give you other examples. Like if you see it, give a really good diagnosis, right? Another one of my favorite examples, medical diagnosis. I don't think what he's saying about style and statistical distribution are going to apply to some of the inferences that it's going to print out when you ask it to make a medical diagnosis. It seems like he's not substantiating some of his claims about these terms and these limitations. He's just not substantiating them with good examples. I'm getting a lot of mileage out of telling you my one example that I was impressed by.

**SPEAKER_03** *01:42:17*

So I wish people like Rao would refer to more examples to make their point because examples of what Claude can do just tend to be quite amazing, quite meaty, quite interesting to dive into. So examples would be helpful.

**SPEAKER_01** *01:42:31*

Yeah, interesting. So it sounds like we're saying there is a verification and reasoning gap and potentially a creativity gap, but the reasoning gap is much bigger, so we should focus on that. But the other thing, of course, is that because we're talking about building this memetic system where humans are engaged, so we're always doing creative things. We produce data. The data goes into the language model, so we're creating this big collective intelligence. Exactly. And in a sense... Let's say you do something creative tomorrow. It will be in GPT-4. Yeah, exactly.

**SPEAKER_03** *01:43:02*

Kim is just repeating back Rao's worldview of like, yeah, humans are creative. And then GPT-4 just has a database of all the times when humans were creative. I see this as a shortcoming on Tim's part to not try to think of a counterexample like I just did. Right. Just to bring it back to the example of my joke. Like, which previous example of human creativity is allowing GPT-4 or Claude to understand my novel joke, right? A single counterexample would demolish, from my perspective, demolish Rao's claims. But instead of reaching for a counterexample, which I don't even think is that hard, Tim is just repeating back what Rao is saying and moving on, right?

**SPEAKER_03** *01:43:40*

It's like, let's have some pushback here, Tim.

**SPEAKER_00** *01:43:42*

Many people don't realize, as you very well put just now, that they are scaffolded over our collective knowledge. I keep asking people to do this thought experiment. Imagine Sam Altman got Satya Naderla to already pay for training GPTK and he just didn't have web. and he had to create the web. He comes and says, guys, why don't you just put everything you ever wanted to talk about on the web so that I can use this as the data? That would be dead on arrival because nobody would do that. We made web for each other to actually communicate with each other. That then became fodder for these systems.

**SPEAKER_00** *01:44:29*

In a way, the fact that these things are doing well is very much based on the fact that there are doing shallow pattern matching sorts of things over this vast knowledge that we have put on the web.

**SPEAKER_03** *01:44:44*

It's obviously true that GPT-4 has a deep knowledge of the web, like it understands what every web page is about, right? It can spit out a summary, any kind of summary that you want it to make. It uses an actual deep understanding of the meaning of what's on that webpage to create the summary, right? There's no shortcut to create the summary. There's no such thing as a shallow way to create the summary. It's not going to create a summary that matches the statistical patterns that you expect from a summary. No. It's going to create, if you say, hey, summarize this in 15 words, it's actually going to project the embedding, right? Do whatever it is that a deep understanding would actually do.

**SPEAKER_03** *01:45:19*

There's no way to do something deeper than projected embedding in a high dimensional space. We as humans don't really do something fancier than that. As far as I can tell, that seems to be what true understanding looks like. is representing things in these high dimensional space where the dimensions represent properties at different levels of organization. I think they're onto the magic that the human brain is doing. I don't see a reason to believe that there's extra magic. The extra magic that the human brain is doing that the AI can't follow seems to be in our system too. There is some secret sauce with human reasoning that makes human reasoning more robust.

**SPEAKER_03** *01:45:54*

That's where I see potential secret sauce. I find it interesting that Rao is working in this term shallow as if being shallow is somehow connected to having this big knowledge base. Yeah, it has a knowledge base that it deeply understands, right? And then when you ask it a question like asking to explain my joke or ask it to explain any joke, The way that it explains the joke is by actually understanding the joke, right? There's no shortcut. If you look at how it explained my joke, where's the shortcut? What did it do differently in how it explained my joke compared to what a human would do? A human would also think, what are the references that I'm making in my joke?

**SPEAKER_03** *01:46:27*

Out of everything I know, what seems like the reference? And you can call it like a shallow statistical match or whatever, but we as humans, a big part of what we do is we use this embedding and we try to search the embeddings we know, right? We also do a similar match. And then we try to find a connection. We search our space of possible deep connections to say, what connection is this joke making? So everything that the AI has done to explain the joke, to me, seems very deeply connected to what a human would do to explain a joke. And the only way you can write this off is you can be like, well, maybe joke explanation is a fundamentally easy problem. which reminds me of something Stephen Wolfram said when he saw LMS.

**SPEAKER_03** *01:47:05*

He's like, well, I guess using language was just an easier problem than we realized, which to me seems like a cop-out. Like, I don't think it's an easy problem. I think it's a hard problem, and I think we solve it, and I think there's not that many hard problems left, right? That's my perspective. But anyway, in terms of what Rao is saying right now, He seems to be smuggling in this judgmental term, shallow, and he's trying to connect it with the evidence of like, yeah, it just has this big knowledge base. Whereas my point is like, it's not a point against you to just understand knowledge as long as you can successfully apply it the same way a human applies it.

**SPEAKER_00** *01:47:37*

It's very important to remember that they're not creating this. In fact, if you make them create knowledge.

**SPEAKER_03** *01:47:42*

He said creating new knowledge. So now he's got all three terms on my AGI skeptic bingo card, right? He talked about reasoning. He talked about creativity. Now he's talking about creating new knowledge. Let's listen.

**SPEAKER_00** *01:47:53*

If you make them create knowledge, create kind of text. You know, my biggest worry is I actually said this, that, you know, in Norway, there is this seed vault. And they basically have a vault somewhere high up in Northern Norway where they kept all the seeds of the things just in case there's some nuclear, this thing, etc. And we need to restart the civilization, you have seeds there. And I always felt that we need to take a snapshot of our current web and put it in that seed vault. Because as LLMs generate more and more completions and they become part of the web, Essentially, you now have a much more noisier version than things like Wikipedia and New York Times,

**SPEAKER_00** *01:48:39*

etc., which are a lot more curated kinds of sources. And when it's all combined, it becomes much harder.

**SPEAKER_03** *01:48:45*

Okay, false alarm. When he said, make the LLMs create new knowledge, I think he was just saying, when you make the LLMs output whatever text they're going to output, it's going to pollute our corpus of human-generated text. creating new knowledge. So I think he just never really addresses what does that mean to create new knowledge. I think he just sticks to talking about reasoning and talking about creativity. He just happened to say the words create new knowledge, but he's back to saying, well, anything that an LLM could ever produce is just going to be statistical slop. It's not going to add value. For instance, if an LLM explains my joke, he doesn't think that can add value to add that into the internet because it's

**SPEAKER_03** *01:49:24*

probably just going to be redundant with other knowledge that's already on the internet. or maybe it could be equally likely to be wrong is right, so it's like too risky to put it on the internet. This kind of implies that this whole idea of synthetic data is worthless in his mind, right? I'm putting words in his mouth, but if you take his worldview, you might conclude that there's no point in having LLMs generate a bunch of training data for other LLMs, even if they took a bunch of computational time to come up with their data, like, oh, here's a corpus of joke explanations that I've written based on unexplained jokes I've seen on the internet. From Rao's perspective, that would just be like too sloppy, right?

**SPEAKER_03** *01:50:02*

Too much like AI slop to be productive in training the next generation, something like that. I mean, I'm just trying to extrapolate what he's saying.

**SPEAKER_00** *01:50:08*

Let's keep listening. So whenever when people talk about, you know, you can somehow, you don't need human data. I mean, not too many smart people say that, but a few you know, not well-informed people think that somehow, why can't LLMs just create data and train themselves? That's essentially blind leading the blind. Yep.

**SPEAKER_03** *01:50:27*

Looks like I passed the ideological Turing test for Rao. I correctly predicted that somebody with his worldview would be very down on synthetic data. It wasn't really hard to predict, but let's see what else he says about synthetic data.

**SPEAKER_00** *01:50:38*

It actually becomes much worse because, you know, the completions are only the distribution. They are not really have any kind of an accuracy. And so the factuality goes even more down.

**SPEAKER_03** *01:50:51*

It's killing me that he's continuing to make statements like, The AI's completions are only the statistical distribution of the data that you gave it. Like, OK, explaining my joke where I put together these two music festivals and found gallows humor in it, that was just a statistical completion, really. And so it doesn't add any value when you show a version of the joke and then the explained version of the joke that's just worthless as additional data, like no reasoning took place. Just a crazy worldview.

**SPEAKER_00** *01:51:20*

And when people talk about synthetic data, typically what they'll wind up doing is they'll depend on some external solver which actually produces the synthetic data with guarantees. So if I want to kind of do better planning, I will create a huge number of planning problems, use an existing outside planner to solve them, and then now I have the problem and the plan, I fine tune my LLM so that it sort of becomes slightly better at generating solutions for this distribution of planning problems. If it just generates plans itself and trains itself, that would be blind leading the blind.

**SPEAKER_03** *01:51:58*

That makes sense. Rao and I both agree that if you take a non-LLM type of AI, like some sort of logical solver, like something that computes the best chess position, not just using LLM internals, but using more of a game tree lookup or maybe something like a mathematical proof finder, right, things that you don't traditionally think of as LLM strengths, even a Python interpreter, right, things that are like more old fashioned, neat, structured AI, maybe the outputs of that kind of structured AI can then feed into the LLM's quote unquote intuition, right, it can feed into its system one. that's a familiar experience for us humans, right? So for example, I'm an amateur piano player, like I mentioned.

**SPEAKER_03** *01:52:38*

If I'm playing a bunch of music that was written by the greats, where I could never hope to compose something like a Bach fugue, right? That's way beyond my level of understanding why that sounds good. But I'm playing so many of these Bach pieces that my fingers are just starting to get the pattern, right? Something in my layers of organization of system one, where even though I'm not architected like the genius that can solve how to build this kind of music, I can still get the hang of playing it and even subconsciously predict what kind of chords are coming next because I'm so used to it. I'm so used to matching shallower patterns even without deeply understanding how to generate the music.

**SPEAKER_03** *01:53:14*

So I think Rao and I agree that this is a pretty good description of how synthetic data by some kind of non-LLM structured AI can still be helpful to making the LLM perform better. The only difference between me and Rao is that Rao kind of doesn't give the LLMs enough credit. He's like, yeah, they're just always coasting, right? They never have like that extra flash of insight, that extra reasoning step where they go, oh, wait a minute, wait a minute. I'm not just going to say like this totally trivial, obvious thing. I'm actually going to like make a little bit of a leap, right? That's where Rao kind of gets off the train. He kind of thinks like, nope, they never do that.

**SPEAKER_03** *01:53:47*

They're always just like smoothing, you know, kernel smoothing, right? It's all about statistical distributions. That's where we diverge. In this next section, Tim asks Rao about the ARC prize, which stands for abstraction and reasoning corpus. It's a very interesting set of challenges where it shows the AI like a grid of pixels and there's like a certain pattern. And then it sees another grid where the first pattern kind of evolves into another pattern. And the challenge is for the AI to predict the transformation rule to kind of figure out why these grids are transforming based on some examples without knowing in advance what kind of transformations are allowed.

**SPEAKER_03** *01:54:21*

So like each challenge could be a novel transformation. Like one time I saw the transformation was that the colored blocks in the first grid were kind of falling down as if they're under their influence of gravity. But that's just one rule, right? They could be changing color. They could be doing anything. And we as humans can look at it and be like, hmm, I wonder if this is the rule, right? It's kind of like an IQ test, but it's been given to the AIs. The inventor of the ARC Prize, Francois Chalet, he's pretty confident that current LLMs can't solve it because you need something more human-like to solve the ARC Prize. And of course, Rao is going to be kind of on the same page being like,

**SPEAKER_03** *01:54:54*

you're not going to solve the ARC Prize with statistical, stochastic para-tree. You're going to need something else.

**SPEAKER_01** *01:55:00*

Let's listen. Are you familiar with Chalet's ARC challenge? Yes, yes, yes. Because that's a great example.

**SPEAKER_00** *01:55:06*

So,

**SPEAKER_01** *01:55:06*

I mean, I'm friends with Jack Cole and the winning team and they've done data set generation and, you know, like test time inference and fine tuning and so on. And they've kind of, they've made a whole bunch of transform rules, you know, so the reflections and symmetries and stuff like that. And they're kind of like building up the data distribution and then they're fine tuning a language model on it. And then another approach is like Ryan Greenblatt's one where you use it as an idea generator just like you advocate.

**SPEAKER_00** *01:55:33*

Exactly. Ryan Greenblatt's one is actually very much the sort of LLM modulo version because they have Python interpreter. So they generate a huge number of code snippets and then check whether or not those snippets could have generated the right results on essentially like the R code. training data and that kind of gives them a huge advantage and it's very reasonable thing to do. But it's basically the guarantee is coming from this interpreter. As we were talking earlier, formal languages have interpreters, natural languages don't. So by actually converting the whole thing into I will guess the Python code

**SPEAKER_00** *01:56:19*

for solving the ARC challenge. You now can depend on the help of the Python interpreter to make sense of whatever you guessed. You can at least compare the expected output with what actually output this particular piece of code is generating. At a level, it is still extremely brute force way because they're generating huge numbers of combinational possibilities and you have to make sure that it is diverse enough. So, in general, this is again similar to the LLM modulo stuff that I talk about where these are sort of generate test approaches where tester is an external thing which actually can give guarantees.

**SPEAKER_03** *01:57:04*

Yeah, Rao thinks the ARC challenge is a great example of how he talks about LLMs just being these unconstrained idea generators. And you really just need this different type of logical intelligence like the Python interpreter to help make sense, to help kind of verify if their candidate solution is going to work. Okay, Rao, fair enough. But this combination you're describing, right, the generative creative part that gives you a bunch of ideas and the ideas have a surprisingly high chance of being correct. And then the part that lets you check if they're correct. Isn't that how the human brain works? I mean, when I personally look at an ARC challenge, I can kind of feel myself doing the same thing.

**SPEAKER_03** *01:57:44*

I look at the different squares and I'm like, hmm, I wonder what's going on with these squares. What if they're doing this? Would that work? And the only way that I can answer my own question and check if they work is I activate a part of my brain that's more just like step-by-step crunching through rules, kind of like the Python interpreter part of my brain, but it's interpreting my own guess as to what the rule is. Like if the rule is, okay, they just always move down or, okay, the... the top rightmost square pixel always changes color first. Whatever kind of rules I invent for myself in the generation stage, I need another step where I'm like, okay,

**SPEAKER_03** *01:58:17*

what would that mean? If this is the rule, what happens in the next frame? So I'm kind of Python interpreting my own idea, and I don't know the answer. It's not like I have a part of my brain that skips to the end. Maybe John von Neumann does, right? Certain geniuses might subconsciously somehow do this entire process, but I don't feel like I subconsciously do the process. I feel like there's a consciously accessible step, like an introspectable step where I'm like, okay, crunch through, run the Python program that you just wrote for yourself really quick and tell me if it actually outputs what you're seeing in the example. And if it does, then you've kind of solved this puzzle and you're ready to use that same program to

**SPEAKER_03** *01:58:54*

predict the output, right? That's like my own inner monologue when I'm solving one of these arc challenges. So when Rao was saying, hey, look, LLMs are just idea generators, it seems like Rao is willing to entertain the idea that we're getting close to human capabilities here. Because what is a human brain but a generator that happens to always be really good at generating ideas that actually have a chance of being correct, even when the idea space is huge? Plus, yes, a verifier, a sanity check, a system two, a robustness thing. I think we're all on the same page that... the system one part, right? The pattern matching part is getting really good. Maybe the disagreement between me and Rao is just that I think system one is more

**SPEAKER_03** *01:59:36*

than quote unquote statistical pattern matching, right? I think that what LLMs are doing, I think the human system one, right? The intuition, like a fireman running into a building, but knowing exactly when something in the building is going to make it collapse, right? This is an example of like a deep intuition, something that's hard to describe with simple rules, but like the aggregate of all your observations is somehow goes into this trained model, right? Goes into this function, the system one, and somehow screams at you like, I'm worried the building is going to collapse. Probability of building collapse is high, right? These kinds of models, what Ilya says, like the model wants to learn, right?

**SPEAKER_03** *02:00:08*

This kind of magical system that we've kind of cracked the code of right now that we're now scaling up, right? We're now benefiting from scaling laws and like the mystery is deepening, right? They just keep getting better somehow. And like, yes, it doesn't include the Python interpreter. Like you also have to have the interpreter step, but Rao, Don't you see where this is leading? And again, Rao is just like, oh, no, no, no. The scaling law isn't doing anything because it's still statistical. I think that is where Rao is like refusing to see observations here, right? Because he has these research papers and they're telling him like, oh, no, no, no. We were able to like modify the input and get it to get the answer wrong.

**SPEAKER_03** *02:00:42*

So Rao is still entertaining the idea of like, don't worry. These machines that you're scaling up, they're like so limited because the Python interpreter part is helping so much. In this particular example, sure, the Python interpreter is helping, but I think once again, he's neglecting how much the generation part has already narrowed the search. He is acting like, oh yeah, it just spits out every possible Python program, right? Those aren't literally his words, but that's his attitude. Like he's not impressed with how good it is at only spitting out a relatively small handful. of plausible Python programs. Like that's the magic, man. It's not that interpreting the Python isn't that impressive, right?

**SPEAKER_03** *02:01:20*

The impressive part is that you even spit out few enough candidate programs that we can then go and check those programs. One does not simply spit out a few possible candidates in an exponential search space. You gotta appreciate what's happening here. Let me replay this part for you because Rao literally referred to what the LLM is doing as brute force. At a level,

**SPEAKER_00** *02:01:41*

it is still extremely brute force way because they're generating huge numbers of, you know, huge numbers of combinatorial possibilities.

**SPEAKER_03** *02:01:51*

I haven't even looked into this to tell you how many programs are being generated. I don't know if it's hundreds, thousands, tens of thousands, even hundreds of thousands. What I do know is that the total number of possible short Python programs is 10 to the power of thousands, right? So much larger than the size of the universe. And so the narrowing that's happening is thousands of orders of magnitude. So when that's happening and then you're calling it brute force, how did they narrow it? What did they do to narrow the program space, right? You're kind of glossing over that and being like, oh yeah, you just kind of try everything. You don't try everything.

**SPEAKER_03** *02:02:24*

That's the breakthrough, right? That's why we couldn't do this in 2020. That's why this is the cutting edge. It's because it's not brute force. It's this new magic, right? These giant brains that just scale up the number of neurons, scale up the number of parameters, and somehow they learn. They learn something. They learn levels. They learn relationships. They don't learn freaking statistics. They don't learn freaking linear relationships. Like, this is ridiculous.

**SPEAKER_00** *02:02:48*

You have to make sure that it is diverse enough and the soundness is guaranteed by the tester. The completeness depends on the generator. As impressive as LLMs are, there are no guarantees that they are complete.

**SPEAKER_03** *02:03:03*

There's no guarantee that an LLM is complete, meaning it can't necessarily ever output in response to any prompt the perfect solution because the space of perfect solutions is really big and it doesn't map the entire prompt space to the entire solution space, right? So it maps to certain clusters in solution space and those clusters don't cover the entire space. Yeah, I mean, that's true about everything, right? I mean, me as a human, if I had my whole life to think about all the different theories of physics, My brain probably isn't going to be complete with respect to finding the correct theory of physics. If you give me my whole life to try to brainstorm how quantum theory and Einstein's

**SPEAKER_03** *02:03:42*

relativity can be unified, I will probably never output a research paper that's covering the actual space where the answer lies. The range of what my brain can plausibly output, given my level of math skill and just intelligence overall... you're just not going to see complete coverage of idea space, right? That's true about pretty much every brain. You can use a counting argument to say, look, even in principle, the only way that something can be complete, that something can cover the entire range of possible outputs, is if it's highly sensitive to the prompts, right? Because you have to give it like a huge range of possible prompts. You can't have more outputs than there are prompts.

**SPEAKER_03** *02:04:17*

Anyway, the reason I'm getting into the weeds here is because I'm kind of frustrated to hear Rao talk about completeness as if this is like a desirable property. Like, oh, yeah, you need completeness. Like, wait a minute. What are we really talking about here? Like, this is kind of a difficult framing to work with. In contrast, the framing I like to work with is, are we optimizing toward the target? Are we getting closer? Is the arrow getting closer to the bullseye? Is that happening, yes or no? And then it's pretty obvious the answer is yes, right? The ARC prize, using a combination of LLMs and Python interpreters, something that wasn't possible a few years ago,

**SPEAKER_03** *02:04:51*

Every week, every month, I'm watching Twitter and I'm seeing tweets. Oh, it got closer. It got closer to the Ark Prize. And this has never been possible before. So even if you don't understand how it's happening, even if you want to hand wave it away and say it's not truly intelligent, the arrow keeps getting closer to the bullseye. And it couldn't before. And the range of possible bullseyes that the arrow is able to get closer to, that range keeps growing. We keep hitting more bullseyes. So again, you're always going to have the rows of the world turning around and saying, ah, yes. It's not complete. It's not truly intelligent. It needs to use a Python interpreter.

**SPEAKER_03** *02:05:23*

Okay, but the world's getting swallowed, Rao. Do you have anything to say about that? Do you have a prediction as to when it's going to stop? A falsifiable prediction? Anything? Are you just going to keep skidding and skidding in this game of tug-of-war, right? You're just going to keep getting tugged. You're going to keep skidding and keep pulling on the rope until you just fall into the ditch. That's what's going to happen.

**SPEAKER_00** *02:05:42*

This goes back to this issue of, yes, they're creative, but can they create every possible thing? In general, that almost requires a prompt diversification strategies where you bring in extra outside knowledge to tell them, now stop generating this kind of code, generate this other kind of code. because you are then introducing some sort of an inductive bias saying, I believe that you should also consider this other kind of code because maybe one of them might actually pass the verifier test. That is this extra knowledge that you're bringing in. This old idea, this idea of tree of thoughts that you know, basically people that become very popular actually is best understood in that way

**SPEAKER_00** *02:06:27*

because it's really a prompt diversification strategy which brings in external knowledge to push the LLM.

**SPEAKER_03** *02:06:34*

Okay, Rao, good commentary. So does this mean that the ARC prize will be solved in 2025 or not? What are you implying? I feel like Rao's answer would be like, well, if you did enough prompt diversification, then you would hack your way to a solution, right? So I feel like I'm speculating here, but I feel like Rao's MO is just going to be to brace himself to just explain whatever outcome happens in terms of how he likes to frame the world. So he loves framing the world as if LLMs are just statistical, just pattern matching. And so to the extent that they will actually win the ARC prize in 2025, because they keep getting closer, I'm sure Rao will have some reason why that is consistent with his worldview

**SPEAKER_03** *02:07:15*

because they just used prompt diversification. Like they automated the prompt diversification piece and then they automated the checking piece and then the LLM didn't really do much. It was just brute forcing everything. And then the ARC prize got solved and the ARC prize has been unsolvable until now, right? So that's kind of Rao's worldview. So like, how is this helpful Rao? This doesn't seem to have much predictive power, right? This doesn't seem to actually be drawing a barrier. between what AIs can and can't do. Maybe he'd be like, oh, there is a barrier. There's a barrier between what the LLM module can do and what the other modules around it can do.

**SPEAKER_03** *02:07:48*

Maybe there's something to that. I mean, system one, system two, I agree there's some useful things that you can say about that. But again, the important question is where is AI progress going, right? I feel like there's a Mott and Bailey going on here where the Mott, the part he says that's well defended is like, look, LLMs aren't that good at logic right now. So they need to be augmented with systems that can check their logic, similar to human system one and system two, right? I feel like I turn on the logical part of my brain to check the pattern matching part of my brain. That's kind of the Mott. And then the Bailey is... AI is not going to take over.

**SPEAKER_03** *02:08:21*

You're not going to have systems that can overpower humanity because it's all statistical. But wait a minute. No, you didn't say when we were in the MOT, you didn't say that it was all statistical. You said that part of it isn't capable of doing logic very well and needs to be augment. But then you can draw a box around the system as a whole and suddenly you're getting the solution to the art prize, right? You're getting self-driving cars. You're just getting everything. You're getting really good, insightful joke explanations. You're getting them doing an entire job. You're getting them being the CEO of a company, right? Like, where does it end, Rao? What predictive power can you tell us about where it ends, right?

**SPEAKER_03** *02:08:51*

The bailey of people like Rao seems to be that, you know, Marc Andreessen and Martine Cassato go on a podcast and say, everything is going to be great. You don't have to worry about AI, right? That's their bailey. And then they go to the mod and they say, hey, look, here's a research paper that says all LLMs do is kernel smoothing. And they act like those two things are connected, the mod and the bailey.

**SPEAKER_01** *02:09:09*

Yeah, so I interviewed Ryan Greenblatt, and unfortunately, he still thinks that, because obviously I asserted that it's, you know, you've got a system one, a system two, you've got a neurosymbolic model. It's only working because you have the Python interpreter, you know, verifying. And he was adamant that, no, no, no, you know, just wait until the next GPT model comes along. It's going to, you know. But the beautiful segue is that he did a few things, right? He did chain of thought. So, you know, he kind of like he carved up the space. He did self-reflection, so refinement of the solutions. And he believes deep in his bones that the LLM can autonomously verify itself and

**SPEAKER_01** *02:09:47*

come up with the right solution. Yeah.

**SPEAKER_03** *02:09:48*

Okay, you're talking about the guy who pushed the frontier of the highest score of the ARC challenge, right? This guy's a winner. He has empirical validation for his worldview. And he's telling you that he thinks that LLMs are really grasping the challenge, right? They're doing most of the work of doing the challenge. They're not just brute force sync, right? They're not just unconstrainedly generating a bunch of random statistical Python programs. No, they're just understanding what would be a good guess. The same thing that I describe my own brain as doing. So, you know, people always say, oh, if you truly understand AI, you won't be worried about where it's going.

**SPEAKER_03** *02:10:24*

Here's a guy who has empirical proof. He's getting the results. Right. So people like Rao will speculate about how, oh, these are so limited. These are so limited. And then people like Ryan Greenblatt will be like, OK, I just passed the next challenge. What's next? Give me another challenge. Give me another challenge. So Rao is in this position where he has to look at the Ryan Greenblatt's of the world who are just charging forward and demonstrating empirical results, even on challenges specifically designed to show what they can't do. And they're plowing through those challenges anyway, right? The ARC prize is now predicted to fall in about a year, a year and a half.

**SPEAKER_03** *02:10:57*

Like that's what people are predicting, even though it's supposed to be this challenge that shows what today's AIs fundamentally can't do. And yet one way or the other, the Ryan Greenblatt's of the world are going to take it down. So it keeps supporting what I'm saying about Rao, which is he's the guy holding the rope in a tug-of-war who's getting tugged into a ditch, but he's still holding on. He's still facing the other way, being like, no, no, no. It's not tugging. The rope is actually not getting tugged very hard, or other things are tugging the rope. But he's getting pulled into the ditch, and once he's in the ditch, once AI overpowers humanity, it's going to be too late to be like,

**SPEAKER_03** *02:11:28*

you know what? I was probably not saying useful stuff on all those podcasts. I really should have focused on how my results are like limited in scope and they don't really give you the accurate impression of what to expect from AI next, right? When humanity is overtaken, it's going to be too late for Rao to take the blame for the approach he's taking now. In this next part, Rao makes a distinction between correctness and style. And he argues that LLMs aren't good at getting things correct and checking themselves whether they've gotten something correct to make sure it's robustly correct, which I kind of agree with, right? I'm always saying, hey, they're not robust enough.

**SPEAKER_03** *02:12:05*

That's what's missing with LLMs today. And then he goes on to say, oh, but on style, they're great. So they've like mastered style and they suck at correctness. I don't like the distinction, but let's listen to how he says it.

**SPEAKER_00** *02:12:16*

There is no simple formal system which can take an essay and say it is correct. Because you're tending to basically look at the style characteristics rather than... In fact, if you have a beautifully written essay, which at some point of time has a fatal factual flaw, they're not going to be able to find it. Right. And yet, if in fact, then basically what they will do in this case is they will do human subject studies. And you ask humans, are these better essays versus worse essays? And they might find that somehow the essay quality has improved with this LLM critiquing itself. But that's the style improvement, not the correctness improvement. One of the interesting things is that you could have a correct plan that doesn't have the right style.

**SPEAKER_00** *02:13:05*

So I give this example of a correct travel plan to come to Vienna from India where I started is walk one mile, run for another mile, then bike for another mile, etc. etc. By the end of which indefinite number of these actions, I will be in Vienna. That is sort of correct. but it is highly bad style. Most people would not consider that as a reasonable travel plan because they tend to stick to like an airline flying or some other kind of standardized versions. So the style is something that LLMs are actually better at critiquing. The correctness is something that they cannot and you want the external verifiers. And it's a complimentary thing because classical AI systems are actually much better at correctness.

**SPEAKER_03** *02:13:53*

density if you actually think about rouse scenario run one mile bike one mile walk one mile run one mile is that really a style issue that seems like a profoundly wrong answer right i mean if biking 10 miles is a fast and usable option then why would you stop and walk that's going to be a slower journey what criterion are you optimizing for where that kind of switch of medium is helpful If there's a bridge where you have to walk your bike, and as a result it says, bike one mile, walk one mile because there's a bridge, bike one mile again, then suddenly there's no style issue, right? It's just correct. It found a good answer. So I find it interesting whenever somebody gives an example, and then their own example...

**SPEAKER_03** *02:14:36*

doesn't seem to be making a strong point here. I mean, I get what he's trying to say, that it's kind of a shallower property, right? If you're switching between transportation methods and people don't really expect it, LLMs can notice shallower properties, I feel like, because that's always his MO, is to be like, oh yeah, LLMs always just do things that you can notice in the blink of an eye because they're shallow and they're statistical. I get what he's trying to say, but the fundamental distinction between correctness and style, there is no fundamental distinction. An essay with a good style, that's part of having a correct essay. Like, however you want to define what constraints make a good essay,

**SPEAKER_03** *02:15:10*

one of those constraints is, for instance, being readable to humans, being logically organized. What he's calling style, from my perspective, are constraints that make something correct in its own domain, right? There are some domains where you characterize the correctness constraint as being style constraints. but like I could design a computer chip, which you normally don't think of as a style thing. You normally think about it more as a correctness thing, but I can always just arbitrarily characterize, oh, that layout is so beautiful. It has a nice style, right? We're not talking about a fundamental distinction here. Like it's correctness all the way down, right?

**SPEAKER_03** *02:15:43*

It's constraint satisfaction all the way down. It's scoring metrics all the way down. So when Rao takes his correctness versus style distinction and he goes on to say, LLMs are never going to get you correctness. They just get you style and you need a different system to get you correctness. He's neglecting what LLMs are doing, which is they're outputting things that not only have the correct style, but they have a good shot at being correct, right? They're not just brute forcing every possible output. They're actually narrowing down things that are both the right style and likely to be correct, right? That's the optimization work being done that he's just not acknowledging, right?

**SPEAKER_03** *02:16:16*

It's like there's this amazing feat of magic happening, right? There's complex joke explanation happening in front of his eyes. And he's not putting his finger on why it's amazing. So in my mind, he doesn't have the credibility to be dissing LLMs constantly the way he's doing when he can't even tell you how big of a miracle it is and why it's a miracle, right? What it's doing that's amazing. He hasn't put it into words.

**SPEAKER_01** *02:16:40*

Yeah, I mean, I agree with you. So I'm kind of like a philosophical rationalist. You know, I think we should be reasoning in the domain of certainty. You know, it's either correct or it's not correct.

**SPEAKER_03** *02:16:49*

I guess I'm not a philosophical rationalist then.

**SPEAKER_01** *02:16:51*

I guess I'm a Bayesian rationalist, but go on. So we agree with that. But devil's advocate for a second. There are folks who think we can do end-to-end predictive models and we can do this active inference and we can just keep leaning into the test instance and fine-tuning and fine-tuning and fine-tuning. And then we can't verify it. We don't know that it's correct, but we can build systems that work reasonably robustly and produce often the correct answers. I like that Tim's asking this question.

**SPEAKER_03** *02:17:17*

He's basically asking Rao, look, can't we just keep improving the LLMs and keep making them do useful things until they consume every task? And realistically, When you put them in a job, can't they just do the job? Because like, sure, occasionally you'll find some flaw that they can't do perfectly, but they'll just keep eating more and more of your job. And in practice, their accuracy rate will just keep getting higher and higher. And it's going to be so low that it's going to get below like the human accident rate, right? Which is already happening with like self-driving in San Francisco, right? Waymo. I can nitpick how Tim is describing the situation.

**SPEAKER_03** *02:17:48*

Kim is saying, they'll never know for sure that they're doing the right thing, but they'll just do it anyway and it'll be good enough. I would nitpick that and I'd be like, well, they're going to just develop strategies for using external tools to check on themselves to the degree that humans can. I mean, if you look at most humans in most jobs, it's not like they're that good at standing back and reflecting on themselves and being like, did I really do a great job today? Did I make all good decisions? I mean, they can do it to some degree. But it's not like they're geniuses at that, right? They have a bag of tools. They have certain procedures that they use to reflect on their own work.

**SPEAKER_03** *02:18:26*

And I think the system one of the AI or whatever magic it's doing, it's just going to get magically good at copying humans at the same kind of procedures that they use to convince themselves that they've done a good job. And the only way to do better might be to have a genius reflect on the whole organization, have Elon Musk fire 80% of the team and rethink everything from first principles. But that's just not what we normally expect from humans. That's like doing something extra. So anyway, maybe a small nitpick in Tim's question, but let's hear Raoul's response. Do you think that that's a reasonable thing?

**SPEAKER_00** *02:18:58*

Yeah, I think the point there is, first of all, the end-to-end correctness. You can use the world itself as a verifier.

**SPEAKER_03** *02:19:06*

Yeah, that's actually a really great point. The reason why we just have these big pattern-matching system ones in our head and we can just be really effective even without doing that much reasoning is because we constantly get feedback when we do stuff. And then we like look at what we just did. And that gives us a lot of signal about the logical causal consequences of what we just did. And then we can iterate, right? So that's actually a powerful feedback loop, a powerful supplement between the logic of external physics and the pattern matching that we're doing in our pattern matching brain.

**SPEAKER_00** *02:19:34*

Right. And that is an idea that works only in ergodic domains where, in fact, the agent doesn't die when it's actually trying its bad idea. Yep. Another great point.

**SPEAKER_03** *02:19:44*

When we think of something as, oh, it's just this iterative thing we're going to work on in the real world, sometimes what we're actually doing is fucking around and we're going to find out.

**SPEAKER_00** *02:19:52*

So good point. So even when you're doing end-to-end verification, there needs to be a signal as to whether the output is actually correct. Where is that signal coming from? In general, it You would like to have an advice taker to whom you can give very high level advice and they will follow it, right, in general. And Chain of Thought makes it look like LLBs can do that. But what they really wind up doing is, if you, for example, tell them how to solve like a three, four block stacking problems, they actually improve their performance on the three, four block stacking problems. But you increase the number of blocks, the principle remains the same. In particular,

**SPEAKER_00** *02:20:36*

for example, one chain of that idea is in the blocks world, you can always put all the blocks on the table and then just construct the stacks as you need in the goal state. If I sell this to a kid, they understand this and then they can do it for one block or 15 blocks or 200 blocks until they get bored. But LLMs basically don't get the procedure. They only do better for the three, four stacks. And then as you increase the number of blocks, they die. Nope. Sorry.

**SPEAKER_03** *02:21:03*

I don't think that's the case. I'm sure Rao is referring to some kind of research paper by himself or somebody else. And I'm sure that within that paper is some contrived example where they, you know, tweaked the LLM's input and the LLM didn't do the thing that seems obvious to humans. I get it, but I refuse to believe that today's state-of-the-art LLMs, you can't just put an instruction in their memory like, hey, when you're thinking through how to do this problem, if it's a block world problem, just make sure you get all the blocks on the table first before proceeding. I refuse to believe that there's no reasonable configuration of such an LLM that's

**SPEAKER_03** *02:21:40*

you know, maybe slightly tweaked, but not like super contrived. I refuse to believe that I can't set up something reasonable where the LLM won't follow my instruction to first put the virtual blocks on the table. I refuse to believe it. If you want to convince me, you know, pull up ChatGPT, pull up a reasonable system and show me how hard it's choking. I get that they sometimes choke, but they don't choke that hard. And I think it's leveraging these kind of contrived examples that I'm claiming is contrived, right? Go ahead and prove me wrong, viewers, if you think I'm misrepresenting them. But I think he's leveraging contrived examples to take away these huge achievements of these LLMs.

**SPEAKER_03** *02:22:15*

Now, I also know a type of pushback that he likes to give is he likes to say, oh, sure, yeah, the prompter is the really intelligent one because the prompter will just keep changing the prompt until he gets what he wants. I get it. I'm still just willing to die on this hill of saying, nope. LLMs can, in fact, listen to the advice of putting the blocks on the table first. Like, it is more accurate to say they can than to say they can't. So open challenge, anybody can come fight me or prove me wrong, but that's my claim. The reason I'm so confident is because I see how Claude has mastered the basic operations of this type of problem. So here is Claude 3.5 Sonnet.

**SPEAKER_03** *02:22:51*

I just typed, Hey Claude, when I asked you block problems, the first step should be to move all the blocks to be flat on the table. And then I continue, there's a tower on the left. A triangle block is sitting on a rectangle block on a circle block. There's a tower on the right. A red block is sitting on a green block on a blue block. Explain step-by-step operations to swap the position of the rectangle block and the green block. So basically the two middle blocks. So Cloud answers, let me first quote and understand the initial setup and constraints. Two towers, left and right. Left tower bottom to top, circle, rectangle, triangle. That's correct. Right tower bottom to top, blue, green, red.

**SPEAKER_03** *02:23:25*

Again, that's correct. Goal, swap the rectangle block and the green block, correct? Constraint, first move all the blocks to the table. So it perfectly took the constraint that I mentioned and put it under the label constraint. So like it's totally just understanding what I'm saying, right? Like there's no trick here. This is what real understanding looks like, the ability to do this, right? This is not statistically somebody writes the word constraint with a colon and then talks about what they do first next to it this isn't freaking statistics okay all right so claude continues let me solve this step by step deconstruct the left tower remove triangle from rectangle remove rectangle from circle correct deconstruct the right

**SPEAKER_03** *02:24:05*

tower remove red from green remove green from blue correct now all blocks are flat on the table in order circle rectangle triangle blue green red correct Build the new left tower, place green on circle, place triangle on green, correct. Build the new right tower, place rectangle on blue, place red on rectangle, yep, correct. Final result, left tower bottom to top, circle green triangle, correct. Right tower bottom to top, blue rectangle red, correct. The swap is complete, would you like me to clarify any of these steps? No, Claude, I'm happy with your answer. All right, I just correctly nailed everything. When you look at Claude performing something like this perfectly,

**SPEAKER_03** *02:24:38*

it's natural and accurate to say, hey, okay, look, yeah, it's good at this, like, toy problem, but the moment the problem starts getting bigger or more complicated, the moment you tell it to, hey, simulate this Python program without using Python, it starts to become less robust, right? It starts to break down. It starts to not notice its mistakes. Fine. But if you look at you and me as humans, right? I don't know about you, but when I was saying correct, correct, correct, I already had to read the problem beforehand and like spend a minute actually checking if it was correct, right? It took me a little brain power to be like green on circle, triangle on green, right?

**SPEAKER_03** *02:25:08*

Like this took some mental effort for me to check that it even was correct, right? And Claude barfed this out very quickly, right? In seconds. So... I'm already starting to reach the limit of what my brain can realistically do. Like, yes, I'm more robust than Claude. I can check over stuff, but it's just like, it's a strain, right? My brain is not going to stretch that much compared to a problem like this. So when I see Claude just walking on past, having apparently no difficulty with this problem, moving on to more and more advanced problems, I just don't see that many more notches that it can surpass me. Like... I think that it's very easy for me to imagine in a year or two that I could be

**SPEAKER_03** *02:25:44*

talking to Claude and it could just robustly get like huge problems, right? And then I'd be painstakingly checking and I'd be like, yep, as far as I can tell, it's correct. I am no better at checking Claude in two years, let's say, than Claude is at checking Claude, right? And so when I hear Rao be like, Oh no, when we told it to put blocks on the table and there's four blocks, it couldn't do that. I mean, I'm not saying I proved him wrong. Like, I'm sure he has some research paper where the data supports it, but like, he's clearly missing the point. It hit flick. Whatever it is, like that research paper, I'm just going to go on a limb and say it's a bad paper route.

**SPEAKER_03** *02:26:16*

Whatever it is, without even looking into detail, I don't like it.

**SPEAKER_00** *02:26:19*

And it turns out it doesn't even need the planning. It actually can be doing like the last letter concatenation is this much simpler problem where given a couple of words, you know, dog and cat, you want LLMs to say G and T because G is the last letter of dog and T is the last letter of cat. And original COT paper basically said, look, you know, out of the shelf, they can't do it. But if I give, you know, this advice about how to do this, they seem to do much better. And we basically did this experiment where we increased the number of words. Having given examples for two, three word problems, we increased the number of words. And that should be very reasonable.

**SPEAKER_00** *02:27:04*

If you want an AGI, it should at least understand that a last letter concatenation is a simple problem where the number of words, you just basically repeat the same thing. It dies. So I keep telling that this is sort of the advice taking in general. It sort of reminds me of this old capitalist probe that teach a man how to give a man fish and you will feed them for a day, and teach a man how to fish, you will feed him for life. And chain of thought acts as if it's a second, but it's actually a weird version of the second where you have to tell LLM how to fish one fish, how to fish two fish, how to fish three fish, etc., at which point you will basically lose patience because it's never learning the

**SPEAKER_00** *02:27:50*

actual underlying procedure. It is basically just taking the examples of the length that you gave and it's doing sort of a more or less pattern transfer there as against any sort of procedural learning.

**SPEAKER_03** *02:28:09*

Okay, so again, I'm not going to bother reading Ross's paper, but I am going to have a conversation with Claude. So I message Claude, I say, consider this example. Input, dog, cat, wolf. Output, G-T-F, the last letter in the words. Now process the following inputs. Input 1, apple, banana, pear. Input 2, sweet, sour, salty. In my conversation with Claude, I didn't even tell Claude we're looking at the last letter. I literally just gave Claude an example, right? Dog, cat, wolf, GTF. Okay, so Claude responds, let me understand the pattern from the example. It appears we need to extract the last letter of each word. Let me process the inputs. Input 1, apple, banana, pear.

**SPEAKER_03** *02:28:44*

Output 1, E-A-R. Yep, that's correct. Input two, sweet, sour, salty. Output T-R-Y. Yep, perfectly correct. And then I replied, I said, Input three, Rastafarianism, supercalifragilisticexpialidocious. And Claude said, Let me extract the last letter of each word. Input three, Rastafarianism, supercalifragilisticexpialidocious. Output three, M-S. Okay, so Claude just nailed everything, like, better than, you know, as good as the smartest human could do, like, 100% perfect. So I'm supposed to believe that there's some paper that says, hey, we tried to make these LLMs better at getting the last letter of the word, and they couldn't, and they didn't follow our advice.

**SPEAKER_03** *02:29:27*

So... I'm sure that you took GPT-3 or GPT-2 or some weak LLM or you set up some pathological conditions, right? Like you tweak things so that it failed. I get that, right? I mean, we're both on the same page that this isn't robust. Now, you might be like, you know what, Liron, this is your fault here. You're not being intellectually curious. Why don't you just go read the research papers so that you know exactly what Rao's even claiming? No. I will turn the tables and I'll say this isn't my fault for being intellectually lazy. This is actually Rao's fault. Because when he goes on a podcast and says this stuff, okay, both people aren't going to read his paper.

**SPEAKER_03** *02:30:02*

And he is taking the results of his paper and generalizing it to be like, oh yeah, these LLMs, you know, they're so fragile, they can't do anything. And that contradicts my everyday experience playing with Claude. So it's really Rao who's just misleading people. Like he's the one who's not addressing the elephant in the room of how is Claude this freaking savvy, this freaking on the ball. And maybe, you know, this is from like six months ago. So maybe the answer is just, oh, well, LLMs got better since Rao had this conversation. Fine. But in that case, Rao is kind of misleading everybody by not acknowledging the fact that LLMs might be about to get better.

**SPEAKER_03** *02:30:36*

Right. I just consider Rao to be almost distributing like disinformation here. I mean, again, I'm sure he's technically right about his paper, but he's just misleading people about what LLMs are so clearly capable of. He's giving the wrong impression, even if he's technically correct.

**SPEAKER_01** *02:30:51*

So a couple of things. I mean, first of all, many of these techniques, they brutalize the model in the sense that they make them quite domain specific, even if we do external verification, but also things like rag and tool use and chain of thought. You know, these things kind of make the models quite domain specific. But the bigger problem I wanted to point out is that we want to teach the models how to fish, but the models don't know how to fish in principle because they're not Turing machines. You gave the example in your paper here of, you know, like a semi-decidable problem. You know, and maybe you should bring that in, but these aren't solvable in principle in language models.

**SPEAKER_03** *02:31:23*

This sounds a lot like a claim that Tim's co-host Keith Duggar likes to make. If you're interested in that type of claim, then I recommend listening to the debate I had on my channel, me versus Keith Duggar, because I really did my best trying to point out that that is like not a good argument, that because LLMs are like finite state automata instead of throwing machines in like a very technical sense, therefore that's going to constrain what they can do. From my perspective, I totally counter-argued against that and basically called it nonsensical. But if you're in the Keith camp, you weren't convinced, right? So there's a faction of people. So maybe you want to join that faction and continue arguing against me.

**SPEAKER_03** *02:31:59*

But if you think the topic is interesting, go watch Me vs. Keith. Let's continue here with Rao.

**SPEAKER_00** *02:32:05*

So actually, there is an interesting... point there that people, many of the bad ideas in LLMs come because of the wrong connections people make between computational complexity and what LLMs do. Okay. In fact, for example, the very reason why people thought LLMs can be better at verification is generation is typically computationally harder than verification. So they just assumed that maybe they can't do the harder problem, they can do the easier problem.

**SPEAKER_03** *02:32:43*

I'm glad he's self-aware about the funny reversal that I mentioned earlier, right? Because I actually caught that earlier. I was saying, Rao is saying that creativity, like solution generation of solutions that actually have a decent chance of being correct. He's acting like that's an easier problem than verifying the solution is correct. Like he's just letting LLMs have the honor of being like truly creative because he's so intent on making his case that they can't truly reason. I thought it was an unusual choice. So it's nice that he's going to address it head on right now. So tell us, Rao, why can LLMs solve search problems when they struggle with verification?

**SPEAKER_00** *02:33:17*

The reality is they are not computing the solution in any which way. So, in fact, as many people have pointed out, if I give, consider the following thing. If I have five different prompts, let's say, the one prompt basically, implicitly, for those of us who understand English, it's implicitly asking for a solution for a constant time computation problem. another one is linear time, another one is polynomial time, and then all the way to another one is undecidable problem. And for all of these, the answer is yes or no, let's say. Except if you want to give the guarantee, you need to actually do the computation. Ask yourself, is LLM going to take more time coming up with the token yes or no, depending on the prompt?

**SPEAKER_00** *02:34:06*

No, it basically just takes constant time to come up with the answer. And so people try to say, let's just actually people basically try to say then that since it's anyway going to give it in constant time, let's make it put out more tokens so that altogether it will take more time.

**SPEAKER_03** *02:34:24*

Yes, obviously you get a weaker model of computation when you only let the LLM output the first token. If I give the LLM a huge number and I say, hey, is this prime? And it's like a thousand digits long and the LLM's never seen it before. Ah, primality testing is actually known to be in p so it's actually not going to take like longer than the end of the world it can actually be done pretty quickly but it probably can't be done in a single pass of the llm like you're going to need more steps than that there's a lower bound on how difficult this problem is and so there's just no way that in the general case the llm is going to correctly output prime or composite when you give it a huge prime like that right and in worst case

**SPEAKER_03** *02:34:59*

you can always just make the prime like ridiculously big and it gets so big and it overwhelms the minimum number of computation steps, right? So however many computation steps the LLM has during a forward pass, you just make the prime big enough that you can prove that primality testing takes more steps than that. Okay, anyway, I'm making this a little bit complicated, but my whole point is just blurting out a single yes or no in your first token without having more tokens to think. is obviously not always going to get you a good answer, right? If you go up to Einstein and you ask Einstein like this really complicated math question or policy question, whatever it is,

**SPEAKER_03** *02:35:32*

and you're like, okay, Einstein, you have three seconds to answer, three, two, one, you're going to get like a better than random answer, right? Like whatever Einstein blurts out, at least he's injected his intuition into it, but you're not going to get a thoughtful answer. Right. Einstein could never figure out the theory of relativity if you keep resetting his brain to a certain state before he done a bunch of work on it. And he said, OK, Einstein, figure out how the speed of light can be constant in every reference frame. Three, two, one. Time's up. Right. Like he needs time to think. Even if you're like, hey, Einstein, give me the first token that's going to be in your research paper of the theory of relativity.

**SPEAKER_03** *02:36:04*

Three, two, one, go. No, I mean, clearly the nature of thinking is that it reflects back on previous thoughts, right? So you need to create a structure of thought as you think. So it's a priori obvious that LLMs aren't going to be super insightful in just their first token. The much more interesting question is, hey, if we give them a couple thousand tokens to think, that's kind of the equivalent of giving a human an hour of time and a piece of scratch paper. And yes, the piece of scratch paper is finite. I know this is a big sticking point for Keith Duggar. Yes, you don't get more scratch paper than exists in the pages of the books in the Library of Congress.

**SPEAKER_03** *02:36:39*

You just have to use a realistic amount of scratch paper, which has never stopped a human before, the need to use a realistic amount of scratch paper. Yeah, so if you just give the LLM a realistic amount of scratch paper and tell it to think and tell it to take an hour, that's where the interesting thinking happens, right? I can tell you speaking personally, there's very few moments in my life where I've needed more than an hour with scratch paper of like hard thinking to come up with an insight, right? I'm sure it's happened like a few times, but it's very rare. I don't think it's happened in the last year. So if we're just talking about computational properties,

**SPEAKER_03** *02:37:08*

right, and provable lower bounds of models of computation, it's just a non-issue, right? Like an LLM just has enough tokens during chain of thought prompting or whatever it is. Like there's enough computation here. That's not going to be the ceiling that stops LLMs from being smart. They may have a different ceiling, like, you know, their ability to reflect on themselves. There may be some other limitation that prevents them from thinking effectively, but it's not lower bound on computation steps. Okay. Anyway, what is Rao saying here?

**SPEAKER_00** *02:37:33*

There's actually a paper, I forget, who said, let's pause. Let's actually put pause tokens in LLM hoping that then that way it will start reasoning because constant time it can't possibly be reasoning. So you just make it pause and maybe somehow reasoning will occur. That's like totally magical thinking.

**SPEAKER_03** *02:37:51*

What's wrong with that logic? How's it magical thinking? When you output a pause token, yeah, you don't have the advantage of outputting chain of thought, so you don't get to read over your own thoughts and use that to build up to the next thought, okay? So you're not getting that part of the benefit of chain of thought, but you're still getting the part of the benefit where you get to make another pass through all the layers of your neural network, right? The way each token comes one after the other, and every time you make a pass, you're propagating the different weights of these vectors of various stages right you've got a lot of matrices i mean look i'm not an expert on these details right

**SPEAKER_03** *02:38:20*

but you get to run like the attention blocks all over again and the current state of your vectors like where they've landed in this high dimensional space they get to influence each other and they get to make these different types of queries on each other and take the result of the query and like project that into some uh result space right i mean i'm just regurgitating what i've learned about lms but The point is computation is happening. Like you're letting more computation happen when you're injecting a BOS token. So Rao is just kind of dismissing that logic, but it just, the way he explained the logic sounds like perfectly good logic.

**SPEAKER_00** *02:38:51*

There is a very different question of can transformer networks, are transformer networks tuning complete? I tend to argue that that's an orthogonal question. You can make it. In fact, remember, there were neural Turing machines beforehand and you can actually transformers with external memory can be made Turing complete. Right.

**SPEAKER_03** *02:39:13*

And this is all trivial. Like this question about whether they're Turing complete or whether they can deal with arbitrarily large pieces of memory. Like the answer is obviously, yes, this isn't interesting. Sorry, Keith Duggar. This is like totally barking up the wrong tree if you're looking for a way to analyze these in a productive way.

**SPEAKER_00** *02:39:28*

But the real question, there are variations that people have talked about. But the real question is, I think that's not actually impacting how LLMs are generating the next token, essentially. It's not like they're actually doing Turing computation of any kind. They're just basically picking the next token in constant time. They're Engram models. Wait, what? What?

**SPEAKER_03** *02:40:01*

Logic Cop here. Sir, can I please take a look at your podcast? We got a report of somebody saying that large language models are not actually doing Turing computation of any kind. Can I see how he elaborated on that? He said they're basically picking the next token in constant time and they're n-gram models. What's the logical connection here, sir? Yeah, it doesn't look good. I mean, when you've got this big algorithm, the large language bottle inference algorithm, and it's passing through one token at a time, and each time it's outputting a token of chain of thought, And it can keep going and going until it reaches a stop token, but there's no fixed constraint to how long it can reason,

**SPEAKER_03** *02:40:45*

right? And then it can have a memory, and it can explain jokes or solve problems or propose candidate proofs or candidate conjectures, and it's doing all this stuff. you don't get to say that it's not actually doing Turing computation. Like it is very much doing Turing computation. That's not a high bar to clear. That's a ridiculous accusation to make against it with really no logical argument to back it up. And then to add icing on the cake, he goes and adds that they're just N-gram models when he himself established at the beginning that no, It would be way too big of a lookup table to actually have an n-gram model where n equals 1,000. And also, how can you use an n-gram model when the n-grams in the prompt are things you've

**SPEAKER_03** *02:41:25*

never seen before? So how are you going to do statistics on things you've never seen before, right? So he disproved his own claim at the beginning of the podcast, and he never resuscitated it. And for that reason, this has been Logic Cop. In this next segment, Raul gives a useful clarification about what he's claiming about what LLMs can do versus what AI systems as a whole can or can't do.

**SPEAKER_00** *02:41:50*

I do question this issue of later models will do everything. The real question is, if you're saying the later models offer different architecture than auto-regressive LLMs, I have no reason to disagree with you. because the world is wide. I mean, there's just so many different things you can do. And we never said AI cannot do reasoning. AI systems do exist that do reasoning. Like, you know, for example, you know, AlphaGo does reasoning, it's an RL systems do reasoning, planning systems do reasoning, etc. But LLMs, are a shallow, broad and shallow type of AI systems, they're much better for creativity than for reasoning tasks. And if you just keep increasing the parameters and the size of the system,

**SPEAKER_00** *02:42:37*

I have no rational reason to believe that they can do reasoning. They may be able to convert reasoning into retrieval for larger subclass and that may be practically enough

**SPEAKER_03** *02:42:50*

This is a useful clarification because Rao is setting himself up into a position where he can explain pretty much any capability that's going to come down the line. So if scaling up an LLM lets it just solve any puzzle really quickly without using Python, right? It can just be its own Python interpreter. Like you can imagine like, oh, here's my chain of thought. I'm just executing my own Python program step by step. Without literally using Python, I'm just using my brain as Python. So any workaround that larger LLMs do to just single-handedly solve any problem, Rao is already getting himself set up to explain that because he said, well, maybe they can convert reasoning into retrieval.

**SPEAKER_03** *02:43:27*

So they're just doing retrieval that tells them what they should do next, and it's not really reasoning, but they've converted it into reasoning, so they've solved the problem, and then they've destroyed the world. So Rao is already prepared to explain that. He maybe doesn't fully expect it, but he's not denying that that might happen. And he's also been very clear that he's not denying, okay, yeah, maybe you can attach an LLM to some other system like a Python interpreter. And yes, the LLM will do a lot of the heavy lifting, even though he's just downplaying it. It's just doing unconstrained generation according to him. But like I said, Rao is basically allowing any possible outcome of AIs getting extremely powerful

**SPEAKER_03** *02:44:02*

and ending the world. Rao would still be like, I'm not wrong. I didn't say they couldn't do that. I just said that they couldn't reason. So at this point in the conversation, I'm not really interested to have a semantic slap fight with Rao about what reasoning is. I mean, I told you my preferred definition, which is to just look at optimization power, look at what kind of input-output mappings it's capable of manifesting, it's capable of navigating, right? Look at what kind of power it has to make things happen or to know what needs to happen in order to make things happen, right? That's my own preferred definition. And of course, Rao's preferred definition,

**SPEAKER_03** *02:44:32*

I guess, is more like, well, it has to look more like what I'm used to from good old-fashioned age. I don't even know what his definition is, I guess. And I don't really care anymore because any input-output behavior is something that falls within what Rao thinks might happen in the future. And my motivation here is to just point out, hey, the increasing power of AI is what makes us doomed. And so I don't even think at this point Rao is claiming to be like, don't worry, we're not doomed because AI can't reason. I think he is retreating into semantics, being like, yeah, okay, we might be doomed, but AI still can't reason. I don't want to speak for him, right?

**SPEAKER_03** *02:45:06*

This is just my guess. I'm not entirely sure how he would respond to this kind of line of questioning, but I'm ready to say, okay, let's put to bed this question of can AIs reason? I don't think we're going to squeeze any more juice out of it between me and Rao. Let's see what other points Rao is going to make to finish this up.

**SPEAKER_00** *02:45:23*

If they're doing reasoning, then I shouldn't be able to come up with any diagonalization arguments of the kind that I was talking about earlier, such as changing the names of the predicates or looking at other offsets for the Caesar cipher test, et cetera. I don't see that going to change just by increasing the size.

**SPEAKER_03** *02:45:44*

Actually, this is a claim where we can make it falsifiable and we could probably find a prediction where Rao and I disagree on what's about to happen when we scale up the models. Because I'm seeing a trend where if you go from GPT-3 to GPT-4 or Claude 3.5 Sonnet, you are actually seeing these models become more robust so I can tweak the input in more ways and they don't get fooled. they still do get fooled by some tweaks but it's pretty clearly fewer tweaks i'm pretty convinced of that so i'm ready to extrapolate and be like hey i bet they'll be even more robust and you know and fewer things will throw them off But Rao is basically saying, no, I'm pretty convinced that there will always be small tweaks I can make that throw

**SPEAKER_03** *02:46:21*

them off. And that's an interesting prediction. I mean, it doesn't necessarily prevent them from taking over the world. I mean, you can have a mind that's like kind of glitchy, that can't fully fix itself, but is getting enough reinforcement from like the surrounding environment or from like having some other system check its work, right? Like a domain specialized math solver system or whatever it is. So Even if Rao's correct, that LLMs can never like robustly check their own work and they can always kind of be fooled. I think Rao and I both agree, well, there's still some other LLM plus X system, which is very powerful and dangerous. But I would love to have Rao come down with the prediction of like,

**SPEAKER_03** *02:46:57*

okay, what do you think literally the GBT5 chatbot can't do? Can you write down right now? You know, can you give us a hash, give us a cryptographic hash so you can save the timestamp of your prediction of a specific prompt that you just think is really simple and yet GPT-5 is going to choke on it or some next scale of LLM is going to choke on it. I would love to see that prediction and I might personally want to take the opposite side of that bet. I think that's a great separation of me versus Rao and it would honestly be the first time I've ever seen Rao put a line in the sand where he's not just willing to retroactively explain anything that's happening.

**SPEAKER_03** *02:47:30*

This would be the first time that Rao is sticking his neck out and doing the honorable thing of being like, I know something about what LLMs can do, and that's why I feel like I'm entitled to make this prediction. Same challenge I've issued to Martin Quesada that he managed to wriggle his way out of by saying that he can't tell you which data it's going to have access to, therefore he doesn't owe us any predictions. I would love for Rao to find a way to not wriggle out of that and to actually make a prediction because he seems to come off like somebody with a knowledge state that should enable him to make a prediction. So, balls in your court, Rao. Let's make a prediction.

**SPEAKER_03** *02:48:02*

Let's bet. Let's disagree. I think that would be a high-quality discourse. That would be a great way for gentlemen to actually make progress toward resolving a disagreement.

**SPEAKER_00** *02:48:12*

We actually play this game where whenever there's a new bigger and bigger LLM that comes out, we do the same plan bench experiments on them. And as of like, I mean, we haven't yet done the LAMA 3.1 that just came yesterday, but pretty much everything basically dies on the obfuscated blocks world problem, for example.

**SPEAKER_03** *02:48:34*

Okay, great. So he has this measure called PlanBench. I see there's a research paper for it. It has examples. And every time a new LLM comes out, he tests it. And I guess he's implying that he predicts that LLMs, because of their nature as n-gram models, according to him, They're just never going to solve plan bench, I think is the claim he's making, or that's the vibe I'm getting from him. So that's great if he wants to formalize that as a false viable prediction, like, hey, my plan bench test, you're just never going to have something whose architecture looks like an LLM that's going to solve plan bench. Now, I took a look at plan bench and it has some props that are like medium length,

**SPEAKER_03** *02:49:09*

like, I don't know, a couple pages of prompting. They seem like the kind of thing that Claude 3x5 Sonnet is quite good at, like the kind of thing that I'd expect it to get right. But it's going to be interesting for me to understand exactly why is it not getting it right. Like they just seem like maybe larger versions of the simple blocks world problem that I showed you in this episode. It would be great if Rao could just post a walkthrough of like, hey, I tried planbench and this is where it choked. Because I would love to debug why is it choking, right? It seems if it does choke on these kind of problems, it seems like it's really on the border of getting it right.

**SPEAKER_03** *02:49:43*

So maybe we can just put a stake in the ground where I say like, it's so close to getting this right. Like I bet the next one will get it right. And Rao says, oh, no, no, no, no. It's not close to getting this right at all. It's not robust. So to his credit, he does have a paper on it, although I wasn't able to ascertain from skimming. I just, I didn't come away from my skim with good insight about where it's failing on PlanBench. So I'd love to get more guidance from him. A quick Google, I'm just not seeing a lot of results on PlanBench. So maybe the viewers could educate me, like teach me why COD 3.5 Sonnet can't do Bloxworld, okay? Because from my perspective, it seems like it's got a pretty good handle

**SPEAKER_03** *02:50:17*

on easier versions of blocks. So educate me. Let's make a falsifiable prediction. Let's have something productive come out of this podcast. And I'm open-minded that maybe I'll even learn something. Maybe I'll even change my own prediction based on seeing some evidence. Let's see. Finally, we have Rao opining on agentic systems.

**SPEAKER_00** *02:50:35*

On the agentic systems, first of all, I kind of am like bewildered by the whole agentic hype because people confuse people acting versus with planning. My comeback to that is, you leave a gun in a house with a toddler, the toddler would act, but they are not planning necessarily. That's why we shouldn't have guns.

**SPEAKER_03** *02:51:03*

Hmm, that's actually not a planning versus agency distinction. That's actually more of a statement about where the optimization power is. So if you learn that a mom got shot in the arm, most of the optimization of that event happened in the design of the gun, right? The improbability of being able to get a bullet that quickly into her arm. It mostly just happened when somebody was architecting the gunpowder and the chamber and only a little bit of optimization and really was unintentional optimization unless the toddler had a scheme. But there's pretty much zero optimization happening when the toddler picked up the gun and fired it. So from an optimization analysis, yeah, the gun maker did the deed.

**SPEAKER_03** *02:51:44*

But from a planning versus agency analysis, nobody had a plan, right? The plan is non-existent. So I don't know if this is supporting the point he wants to make where planning does more work than agency. It's interesting that he chose this particular example.

**SPEAKER_00** *02:51:57*

Conversely, the fact that you can pick up something or you can press any little button or you can make function calls... doesn't guarantee that those function calls will actually lead to desirable outcomes. So most people in agent X systems essentially are just somehow thinking that if you can call the function, everything will be fine. That's only true in highly ergodic worlds where pretty much any sequence will kind of, none of the sequences will fail. So it's the only kinds of cases where planning almost is not needed. That's when You can basically get by, but otherwise, agentic systems require, in addition to planning, the ability to call functions.

**SPEAKER_03** *02:52:40*

I thought Rao was going to make a similar kind of point that I make about planning versus agency. The point that I make is that if you want power, then it comes down to optimization. Optimization comes down to planning. An agency is like a little detail. If you've got the plan, you're going to figure out somebody to go do the plan for you, right? Like if you're a super intelligent AI living inside the internet, you're going to bribe somebody to go do what you need them to do. Like the agency part is trivial, right? Coming up with the idea of who needs to get bribed when okay, there's one part where your code says, you know, go call up this API to send an HTTP packet over to this Facebook chat or whatever,

**SPEAKER_03** *02:53:16*

right, to tell somebody to do something. Like that is like a minor detail, right? The interesting part is what happened in the AI's brain to hatch the scheme and then, you know, simultaneously operate all the different tentacle arms of the scheme, you know, at lightning speed and playing people off against each other and building power. Like that's the interesting optimization that's happening. Like the agency part isn't really a separate part. but anyway that's not what Rao is saying right Rao is saying hey look you can have agency without having planning and agency just means like picking up a gun if you see it and also you can have planning but you might not get enough agency for your

**SPEAKER_03** *02:53:50*

planning if the world isn't ergodic enough world isn't ergodic enough just go bribe somebody man you can actually get your plans when you bribe somebody to do what you tell them to do like it's not that hard so yeah Rao just has separate points that he wants to make I guess

**SPEAKER_00** *02:54:03*

People obviously would like to have agentic systems, but to the extent since LLMs can't do planning, I don't expect that anything is going to change unless you can have LLM modulo agentic systems where the plan is kind of guaranteed there and then you do function calls. That's sort of a possible thing. So that's how I look at this particular generalist versus agentic systems.

**SPEAKER_03** *02:54:32*

I disagree with the claim that LLMs can't do planning. I mean, when you ask an LLM to do all kinds of tasks, like, hey, write me an essay arguing for some conclusion X, the ability to structure an essay and have it meet the constraints of like, yep, this essay is in fact an organized argument for that conclusion X. That is what you plan to do. Like, you know, you might not call it planning. You might just call it, oh, it's statistical magic. But the thing that it performs, the type of work that it performs is normally referred to as planning work. You normally think of a planning system being needed to perform it. So if you want to dismiss the type of, you know, feed forward, vector...

**SPEAKER_03** *02:55:10*

linear algebra that the LLMs are doing, you want to just dismiss it and count it as not planning. Okay, but it just did something that you would normally do planning for, so you might as well just call it planning. So I really object to him saying LLMs don't do planning. I get that he can argue why the type of planning they do isn't always robust. You can perturb it and then it stops working. Fine, but The kind of problems they help us solve, I strongly believe is accurately describable as planning. So anyway, we'll have to agree to disagree on that because we're coming up to the end here. Okay, that is my comprehensive review of Subarao Kambampati on Machine Learning Street Talk,

**SPEAKER_03** *02:55:51*

talking about his research and why LLMs can't reason according to him. Overall, the part that really sticks out to me the most is the way he doubles down on his claim that LLMs are just doing engrams with really no justification whatsoever. I mean, The one time when he made a clear attempt at justification was when he talks about diagonalization, which I think means, hey, we perturb these inputs and we don't get a robust result. I think that's good research to do. Those are good experiments to do. But that's your justification for saying that they're freaking engrams? Like, that's not rigorous. That's extremely concerning that he's talking like that about LLMs, right?

**SPEAKER_03** *02:56:28*

Maybe he can just eliminate that particular turn of phrase from his vocabulary. I mean, it's as bad of a slur as calling them stochastic parrots. Like, really? Yeah. really we're approaching the singularity and you're saying stochastic parrot you're doubling down on that language it just makes me question his credibility about other claims that he makes uh now to be fair i guess the the strongest point that he brings up i guess is when he talks about specific research he did right so it does sound like he's actually kind of an expert as to how you go perturb an llm to make it say the wrong thing like he's talking about having this benchmark plan bench And he thinks of himself as being like on the forefront of detecting what the next

**SPEAKER_03** *02:57:05*

version of the LLM can do. I would love to actually get more detail about that. I specifically marked that as an area where I can have my beliefs updated a little bit. I have actually in the past, a few months ago, gone and looked at some of the examples in some of his PowerPoint presentation. And I was, to be fair, a little bit surprised at how tweaking certain things about the LLM input made it choke. It was, to be fair, worse than I realized, so I had to update on that. But I still maintain that its ability to get things right, like the joke analysis example, like I don't care if tweaking that example makes it choke, or even if the next three jokes I give it,

**SPEAKER_03** *02:57:39*

it fails to explain. Just the fact that it was so good with that one particular joke, is incredible, right? And I just don't see enough appreciation when he uses terms like statistical, n-gram. I just don't see a proper understanding and appreciation of how this is possible. And then, of course, when he goes on to claim that they're not doing real Turing computation, I mean, he just raised some major, major red flags with me, right? And, of course, the general attitude where he just doesn't seem to expect much from LLMs. But you know what? That whole thing, the tug-of-war game where he's retroactively explaining everything... I feel like he kind of owned it when he said, look, I'm actually kind of optimistic about AI in general.

**SPEAKER_03** *02:58:17*

I don't want to restrain what I might expect to see from next. So it seems like he kind of owns it, that he's not particularly predicting an AI winter or anything. So if you want to get to a falsifiable prediction, I really would, I guess I would dive into PlanBench, right? I'd be like, let's talk about PlanBench. What exactly does PlanBench imply that GPT-5 probably can't do? Let's talk about that and let's try to make predictions, you know, on opposite sides. Let's try to make a bet. The other thing I'll say about Rao is I think he's a smart guy. I like listening to him talk. I find him pretty easy to understand. He's somebody that I could have a conversation with.

**SPEAKER_03** *02:58:49*

So shout out to Rao. If you want to come on Doom Debates, if you want to hash this out here in the lion's den, if you don't mind a little bit of a debate, please come on. I'd love to have you. I think it'd be a productive discussion. And it's like yet another episode of Machine Learning Street Talk where I disagree with a guest, but there's no denying that they've made a quality piece of content. That's it for this episode of Doom Debates. Please do your part if you support the mission of raising awareness about AI existential risk and raising the quality of discourse. You know how you can help. Share the show. Smack that subscribe button. Go to doomdebates.com.

**SPEAKER_03** *02:59:20*

Subscribe to my sub stack. And I look forward to seeing everybody next time on Doom Debates.

Source: https://lironshapira.substack.com/p/liron-reacts-to-subbarao-kambhampati#transcript
