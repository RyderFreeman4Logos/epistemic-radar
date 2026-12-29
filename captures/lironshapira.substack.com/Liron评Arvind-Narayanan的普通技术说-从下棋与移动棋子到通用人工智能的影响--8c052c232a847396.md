# Summary

Arvind Narayanan把AI视作类似互联网的普通技术。Liron借他在Robert Wright节目中的访谈，逐一讨论会下棋与能移动棋子的区别、模型能否从错误中学习、符号如何联系现实。他认为，如果认真考虑通用人工智能近期出现的可能，就得重新评估网络攻防力量的变化。

Source: https://lironshapira.substack.com/p/ai-snake-oil-prof-arvind-narayanan#transcript


---

# “AI Snake Oil” Prof. Arvind Narayanan Can't See AGI Coming | Liron Reacts

Doom Debates · 2024-10-13

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_02** *00:00:00*

the cybersecurity community has been very much on top of these emerging threats. Again, it's possible this will change in the future, but for every attack technique you can think of, the defenders have access to those same techniques.

**SPEAKER_00** *00:00:13*

If AIs can seize a botnet with a billion devices, then the act of defending yourself against that botnet is really the act of attacking that botnet. Welcome to Doom Debates. Today I'm reacting to a recent podcast with Robert Wright and Professor Arvind Narayanan from Princeton. You might be thinking, wait, Arvind Narayanan? You did an episode about him two months ago. That's true, but Arvind just published his new book called AI Snake Oil, which is the same name as his substack. So I wanted to take a look at the media tour he's doing. He went on a bunch of different podcasts and see if there's anything new and interesting there. And Robert Wright is one of my favorite podcasters.

**SPEAKER_00** *00:00:59*

I'm a premium subscriber to the NonZero newsletter. I recommend checking that out. So I'm taking a look at this. I found a few things that I wanted to react to, especially just reinforcing the idea of, hey, superintelligence is coming. And getting into the other subtopic of how do we balance attack and defense, and why I think attack is going to blow defense out of the water, while Arvind is highly confident that no, defense is going to win. So I wanted to get into that. And just by way of background, Arvind, in addition to being co-author of AI Stake Oil, both the book and the blog, together with Sayash Kapoor, Dr. Narayanan is a professor of computer science at Princeton and a director of the

**SPEAKER_00** *00:01:42*

Center for Information Technology Policy there. All right, let's dive in.

**SPEAKER_02** *00:01:49*

I'd like to think I'm an AI pragmatist. So if I were to summarize in a couple of sentences my view of AI, I would say it's normal technology. It's not utopian. It's not dystopian. It's kind of like the internet. It is an important technology. It's going to become more important in our lives. It makes us perhaps work more productively. It's also going to have risks, just like the internet had risks. And so guardrails are needed. Regulation is needed. It's not full speed forward. But more importantly, I think societal adaptation is going to be needed, just like we're kind of still adapting to the Internet. I think we're going to be adapting to AI for a long time.

**SPEAKER_02** *00:02:29*

And that's probably the number one reason we wrote our book, which is to help people with this adaptation process.

**SPEAKER_00** *00:02:35*

So this is a huge load-bearing crux. Arvind's claim that AI is just normal technology. I think that's true looking backwards. I mean, that's true about every technology, right? Arvind's going to compare it to the internet. Yeah, looking backwards, every technology is just normal technology. Like, yeah, just airplanes being able to fly in the sky. I mean, it's pretty sweet. But at the end of the day, it's just normal technology. It didn't upend society. So yeah, I mean, that's the critical question here, right, is are we just looking at a normal technology? And Arben actually never addresses the question, at least not in this interview. He never addresses the question of like, what would it take to not be normal technology?

**SPEAKER_00** *00:03:10*

What would it take to be an earth shattering event akin to the dawn of the human species? He never gets into that. So it's just good background info to know that everything he says is under the assumption that AI is just going to be, quote unquote, normal technology. Next, Rob asks Arvind if he's an AI doomer or an AI ethics person or an accelerationist or how he would classify himself. And Arvind basically takes a kind of centrist position. Let's listen.

**SPEAKER_02** *00:03:38*

So I got my start in the AI ethics community. In some sense, I am still a part of that community. But I think the different camps that have emerged in AI, I think, have really helped no one. So I try to not, you know, slot myself into any one particular set of beliefs.

**SPEAKER_00** *00:03:54*

Maybe AI will rapidly disempower humanity. Maybe it'll generate images of people with the wrong skin color. I like to split the difference, you know? I'm a centrist. So just to reiterate, Arvind likes to make the analogy between AI and the internet. Like, yep, it's a big technology. It's not going to totally upend everything. It's just like really big and cool. You don't want to buy into the snake oil. You got to put it in perspective. And the perspective is that it's not that big a deal. I think that's Arvind in a nutshell.

**SPEAKER_02** *00:04:25*

You know, I was comparing it to the internet a minute ago, and... The Internet, again, is not a utopian or a dystopian technology, but it is something that was pretty transformational in our lives. And I think, you know, it deserves to be AI deserves to be taken seriously for that reason, without panic and without panic. you know, undue hopes. But at the same time, I'm not quite sure. I agree with people who say this is, you know, close to useless. It's all a bubble. It's going to burst. I can't predict the future. You know, it might, there might be a reckoning in terms of the investment in DAI, but I can tell you just, you know, speaking for myself as a programmer,

**SPEAKER_02** *00:05:04*

the way it's been completely transformative to how typical programmers go about the business of computer programming. It is, you know, that alone for me is very impressive.

**SPEAKER_01** *00:05:15*

And so programmers are relying on that very heavily, right?

**SPEAKER_02** *00:05:19*

That's right. That's right. Programmers are relying heavily on it. And there are certainly some areas where generative AI has had a very clear impact. Language translation, for instance. But at the same time, there are many overhyped areas. The idea that we're all going to be using AI assistants to order our food or buy flight tickets There are a lot of companies that are working on this. OpenAI is reputed to be working on this. My research team is doing a lot of research on this. But I think especially as a result of that research, we think that people really underestimate how tricky this problem is. That's both AI companies themselves and you know,

**SPEAKER_02** *00:06:05*

influencers, if you will, who are talking up what AI is going to be able to do in a few months. I think, you know, getting it to do these messy things that require a lot of common sense and interacting with real world entities, I think that's going to turn out to be harder than expected.

**SPEAKER_00** *00:06:23*

I agree that there's still some problems that are harder than expected in the sense that it might require a super intelligent AI or it might require a full AGI to solve the problem. So even if you take driving, maybe you can drive 99.9% of the time or 99.99% of the time, but there's all these edge cases that come up in rare situations. I mean, a crazy case is like, okay, the other driver gets out of their car and starts talking to you, right? So now you have to understand the full context of what they're saying. Or there's like a bunch of people on the street telling you that it's like a special holiday. So you have to follow different procedures if you want to like get out of this

**SPEAKER_00** *00:06:58*

cul-de-sac because you're not allowed to be here. Right. I mean, there's just so many crazy situations that pop up. And if you want to navigate your car out of any situation, then you pretty much need human level intelligence. Right. Because there's an unbounded amount of context that you might have to bring online your full human faculties to process. Right. So you can get a bunch of different problems that seem like they might not be super hard, but then they end up dragging in a whole bunch of complexity. So I'll give them that, right? The only problem is I just think that we're getting close to being able to solve AI complete problems. I think we're close to having true AGI and the water level will just be over our

**SPEAKER_00** *00:07:34*

heads or AI will just be able to do pretty much everything we can do and then do it a lot better and do a lot more things, right? Like I think the water level humanity sticking its head up and being able to unilaterally decide, hey, you know what? I'm pressing the off button on you, right? That differential power is what I think is diminishing to nothing soon, right? That's the concern that I would want to talk about, but let's see what they talk about.

**SPEAKER_01** *00:07:57*

So this is the so-called agentic AI. In other words, AI that doesn't just talk to you or create pictures, but does stuff for you. You know, and in some of the more, well, the doom scenarios, but also some of the very optimistic sci-fi scenarios, there's no limit to what it can do. They wind up being CEOs of corporations. But you're saying that it's actually going to be harder than we think to even get one that will do a good job of making my plane reservations in any way other than the most obvious thing. Like if I say, get the earliest flight out of Newark on Saturday, yeah, I can do that presumably. But you're saying if you get much more complicated than that, it's going to be hard?

**SPEAKER_01** *00:08:40*

Oh, no, no.

**SPEAKER_02** *00:08:41*

Even get the earliest flight out of Newark or whatever is very, very hard. So the way you phrase that is very interesting. You're thinking about the parts of it that are hard for people, right? So that's not necessarily the parts that are hard for AI. Moving the mouse to the right part of the screen, that's an incredibly difficult problem for AI.

**SPEAKER_00** *00:09:02*

I guess he's saying, look, there's a long tail where you need to understand the full context of exactly why you're clicking when. So I'll buy that. I mean, I'm willing to believe that navigating a lot of websites really precisely and doing exactly what you want is potentially an AI-complete problem. Like, probably not, but I get that, like, some circumstances might have surprising AI-complete aspects. So, okay, fair enough.

**SPEAKER_02** *00:09:25*

And this goes back to... The same experience that AI researchers had, you know, 50 years ago when developing chess-playing AI. They started with chess because they figured, you know, that's the hardest problem. So if we crack that, we've cracked everything else. Let's take a swing at the hardest thing. And it turned out that making a chess-playing AI to beat Grandmasters was very easy. Just make it calculate a lot. But literally making a robot to move chess pieces physically turned out to be much, much, much harder. And I think we're finding the same thing again here.

**SPEAKER_00** *00:09:58*

Okay, just fact-checking here, when he says it was really easy to program computers to beat chess grandmasters, that project took 50 years from the first programmable computer to 1997 when Deep Blue beat Kasparov at chess in the World Championship. That was a 50-year project, and then it's been 27 years since that time, and now we're getting a pretty good handle on moving the chess pieces. So if you just look by number of years, then it's maybe you could argue it's 1.5 times as hard to move the pieces as to know where to move them. I mean, that's not that big of a difference now, is it? So this idea that chess was easy, it was never easy. It was just easier than certain other problems that we got to handle on later.

**SPEAKER_00** *00:10:42*

But just like everything is pretty hard. Like navigating the universe can't be done by a super simple system. You definitely need a few layers of moving parts. It's just once you have these layers of moving parts coming online, you don't get an infinite progression of difficulty. Like animals are all pretty similar to each other. They're all solving the problem of life on Earth at a somewhat similar level. AI is getting to that level. It's becoming competitive. So this argues more for a continuum where more and more capabilities come online. And yes, some of the parts where you run physical inputs through a certain kind of deep networks came online late because I guess they require a lot of parallelism.

**SPEAKER_00** *00:11:23*

And that's kind of an interesting takeaway. But to me, the most interesting takeaway is all of the different capabilities are falling like dominoes. Year 50, playing chess falls. Year 70 or 80, moving the pieces falls. Everything is falling. Like, what's left? What are you trying to take away in terms of the next couple decades, Arvind? How are you not even mentioning this larger takeaway? Why are you so focused on the fact that chess playing is a couple decades ahead of moving the pieces around? Like, so what in the end? So what? If it's the year 2100 and we're looking back at the entire progression of computers, so what that the moving the pieces came later?

**SPEAKER_00** *00:11:59*

Take the even larger view. Look, Arvind, your whole AI snake oil thesis is that extrapolating the progression of AI gets us AGI 20 years later than people think? That's the lesson from history? Or what? We're talking about human extinction here. What is your point? Your own historical analogy seems to indicate that we're on a steady progression toward AGI and beyond.

**SPEAKER_02** *00:12:23*

Here's another way to put it, if I may. So the reason chatbots are so good is that they have been trained on literally on the order of 10 trillion words online. And now if you want agentic AI to do things in the real world, you can't just take chatbots and ask them to do stuff. You can start from that foundation, but then you have to ask this agentic AI to actually try doing stuff and learn from its mistakes.

**SPEAKER_00** *00:12:47*

If you listen to my previous episode where I react to Arvind on Harry Stebbings' podcast, you've heard me push back against this point. Why do AI agents have to learn from their mistakes? I think Arvind is assuming that there won't be a ready-made set of training data about how to do a job. But if that's the case, maybe he can frame the problem as let's start collecting data from how humans are doing their job. Why does the training data have to come from AI making a mistake? Why can't the AI just be ready to do the job on day one because it already learned from mistakes that we caught humans making? Or it already just learned how to imitate the performance of the best humans?

**SPEAKER_00** *00:13:23*

I think it's kind of presumptive that that's going to be the bottleneck, but listen to the rest of his point.

**SPEAKER_02** *00:13:28*

Right. And that's where the big problem is. These mistakes that agentic AI is going to make in the real world in the process of learning to do it better are going to be really costly. Things like booking a flight ticket to the wrong destination. And so it's going to take, I think, quite a long time to have this feedback loop of getting it to work a little bit better so that you can deploy it a little bit more, getting more experience. And that's exactly what we've seen with self-driving cars. We had prototypes 20, 30 years ago, but to gradually improve its performance to the point where you can rely on it and thereby collect more driving miles of experience has taken way,

**SPEAKER_02** *00:14:04*

way longer than people expected. Mm-hmm.

**SPEAKER_00** *00:14:06*

I think Arvind is conflating two claims. Number one, some domains have lots of edge cases and they either need lots of data or a deep understanding or both. And then claim number two, AIs need to learn from experience because once they learn from their training data, they're going to make new mistakes that nobody ever made in their training data. And so they're going to need feedback about those mistakes. I guess that would be the second part of the claim. And look, maybe that claim is correct. Maybe AIs are going to make novel mistakes and so they can only get really good at some domain after they make their own mistakes and learn from that. But I'm skeptical.

**SPEAKER_00** *00:14:41*

I think that day one of the job, if they're trained really well and if they're sufficiently intelligent, they're going to hit the ground running as good as the human who previously did the job. I mean, I think that's naturally where things are going to get. I don't think they have to learn from their mistakes necessarily. I don't think anybody knows for sure, but I just don't see why that's a confident claim. It might be because of the intuition that humans always learn from this kind of feedback, right? Humans have to learn on the job. But in the case of humans, there's an explanation why humans naturally learn on the job, which is that humans have a tiny ROM,

**SPEAKER_00** *00:15:13*

right? We have a tiny birth memory from our genes because our genes are an information bottleneck. Natural selection can only maintain like a megabyte of genes for our brain that we can pass from generation to generation, which is an insane bottleneck. There's no such a bottleneck in AI, right? We bootstrap an AI with gigabytes or terabytes of information. So because that bottleneck isn't there for an AI, the intuition is going to be different. Like the AI is going to wake up on day one after its training already doing a better job than humans. In the case of self-driving cars, yes, it's true that we're using the AI's own mistakes to get them up to this point,

**SPEAKER_00** *00:15:49*

but that's also because we've been learning how to learn, right? AI has been co-evolving with these cars. I think if you started a project from scratch, but you got to use the training data of humans driving Teslas, and you got to use the same hardware as a Tesla, I think you could probably bootstrap a Tesla to drive as well as a human or better using just the data from humans driving and humans making mistakes. I don't think you need the data from autopilot driving and making mistakes and getting disengagements and getting accidents. I think that's nice to have, but I don't think you need it, right? I think Arvind is going out on a limb here when he's like,

**SPEAKER_00** *00:16:23*

the AI needs to learn on the job, not necessarily to be better than a human, right? I don't think that should be the default assumption. I don't know why this is the point he comes out with when he's asked about agentic AI.

**SPEAKER_01** *00:16:33*

Although we're kind of getting there, at least in the sense of like the Waymo model, where if you confine it to one city, it can do a good job.

**SPEAKER_02** *00:16:41*

Yes, totally. Yeah. And it's very impressive. And the latest crash statistics from Waymo show that it's safer than human drivers. You know, very much something to be celebrated. But my point is it took 20, 30 years to get there.

**SPEAKER_00** *00:16:54*

Again, that's your point. All the different milestones that people think are going to get us to AGI are 20 to 30 years farther into the future than they seem. Okay, so we're going to have AGI in 20 to 30 years, are we not? Isn't that more important that we're going to have AGI rather than the difference between three years and 30 years?

**SPEAKER_01** *00:17:15*

Now, there are different kinds of agentic AI. One thing that I'm told is now kind of doable is that you can say, well, I want a website that looks like this and this and this and this, and it will generate the code that will give you that website. Is that, I mean, that would be impressive if true. I gather it's true.

**SPEAKER_02** *00:17:36*

So for me, I was able to build this toy app. And yeah, there's lots of people building. If you have a restaurant, you want to stand up a website, yeah, certainly you can use AI to do that. But imagine something more serious. Let's say an airline wants to build a website to do all the things that flyers want to do on the website. That's like tens of thousands of lines of code. And to be able to have to interact with that body of code by talking to AI instead of being able to directly edit the code, at that point, AI is probably slowing you down more than speeding you up. So that's the reason why we shouldn't get too excited about this. It's one reason, pardon me, it's one thing to be able to build a toy app or a toy website.

**SPEAKER_02** *00:18:24*

It's another thing to be able to automate the work of a serious 100-person team at a company that might be building an enterprise website or application.

**SPEAKER_00** *00:18:33*

I don't know why he's making this claim right now besides just general pessimism that AI isn't going to get sufficiently good. But if his problem is really just with the UX of managing an agent that works on a complicated code base for you and you have to talk to it, if that's really his only beef, which is what he's saying, Well, imagine you're an engineering manager and you have seven direct reports who are software engineers. They work on your code for you. You manage them. You tell them what you want to get done. And then you look at their check-ins, you look at their pull requests, and you review their code, and you give them feedback, and eventually you just merge in their changes.

**SPEAKER_00** *00:19:08*

Maybe sometimes you go in and make some edits yourself, but most of the interaction that you have with your team is this kind of workflow, right? And this is a kind of workflow that you could just directly swap in the software engineer for the AI, right? It's just a one-to-one replacement. And now the only argument is, okay, but does the AI map the input to the output as well as the engineer does? Does the AI truly understand the code base and the instructions that you as the engineering manager gave them? And today the answer is no. So the only question is just how good is it going to get at mapping the specification and the code base to the altered code base?

**SPEAKER_00** *00:19:46*

That's the question. I don't see Arvind addressing that question besides previously saying it needs to make its own mistakes. I don't see anything else that he said substantively on this question. So I tend to be more optimistic or accelerationist than him in terms of my expectations of when we're going to get this software engineer drop-in replacement. But both of us should have pretty high uncertainty on this question.

**SPEAKER_01** *00:20:10*

And I gather one thing that corporations either are starting to do or will start to do is actually monitor what their employees are doing so closely that that can become the data for the machine learning. Is that right?

**SPEAKER_02** *00:20:25*

That's, yeah, that's a possibility. I mean, we don't, there are lots of reasons why it might not happen. Obviously, there are concerns about surveillance and so forth. And it might also just turn out that even with all that monitoring, it's not that helpful for, you know, building AI to automate lots of actual real world jobs. We just don't know yet. But yeah, certainly companies are trying to do this.

**SPEAKER_00** *00:20:51*

Why didn't Arvind respond and be like, monitoring employees isn't going to work that well for training AIs because AIs have to come in and do the job and make mistakes and learn from their own mistakes? I noticed he didn't mention that. Presumably he still believes that, but does he believe it strongly? Like, what's his larger claim here? I'm just not getting a sense of a strong mental model here besides things are going to be chill. Like, that's... If you were to ask me to pass the ideological Turing test for Arvind, it would just be like... chill out, answer whatever sounds normal. But I'd love to understand him better than that.

**SPEAKER_01** *00:21:24*

I have one generic question about large language models in particular before we turn to some of your concerns about predictive AI. So, you know, one view of large language models, especially when it kind of first hit, GPT 3.5 first hit and then 4 and got all this attention, and this was especially common in the AI ethics community, I think, was to kind of minimize their power by referring to them as, you know, fancy, autocomplete, stochastic parrots, And then at the other end of that spectrum of being impressed is that, well, no, although they are trained to learn to just complete sentences, it turns out that to do a good job of this, they actually have to build kind of internal structures that in some ways are

**SPEAKER_01** *00:22:11*

functionally comparable to what's going on in the human mind. It's actually different. Pretty damn impressive. You can't even paraphrase well if you don't have some way of representing the meaning of words, for example, and so on. Where are you on this spectrum?

**SPEAKER_00** *00:22:25*

Rob brings up a really good and important point, which is, yes, today's AIs truly understand things. They have mental models that are comparable to the mental models that we make with our brains, as far as a lot of experts can tell. In philosophy, they talk about the symbol grounding problem. Let me read what Wikipedia says about it. The symbol grounding problem is a concept in the fields of artificial intelligence, cognitive science, philosophy of mind, and semantics. It addresses the challenge of connecting symbols, such as words or abstract representations, to the real-world objects or concepts they refer to. In essence, it is about how symbols acquire meaning in a way that is tied to the physical world.

**SPEAKER_00** *00:23:10*

It is concerned with how it is that words, or symbols in general, get their meanings, and hence is closely related to the problem of what meaning itself really is. Wow, what meaning itself really is. Well, ladies and gentlemen, we solved it. And now we know what meme itself really is. We know that if you just have a network of concepts in a high-dimensional vector space and a bunch of weights telling you how they all relate to each other, then that system contains meaning. It has captured the mysterious essence of meaning. I mean, it was always pretty obvious that meaning is a correspondence between the state of your brain or the state of your AI and the state of the outside world,

**SPEAKER_00** *00:23:54*

an isomorphism of some type. That was always obvious even decades ago before we built these powerful AIs. But now it's pretty clear what the internal structure of the correspondence looks like. these freaking high-dimensional vector spaces were the key. And of course, a handful of AI researchers suspected it all along, you know, Jan LeCun, Ilya Satskever. Those guys definitely get credit for anticipating where AI was going and which particular structures were going to be super powerful and generalizable, so props to them. But regardless... That does seem to be the answer. The kind of insights and power that AIs are showing just by scaling up transformers,

**SPEAKER_00** *00:24:33*

which do simple operations on these high-dimensional vectors, and then get out these deep models, and then give answers that are only possible with deep semantic understanding, that's pretty strong evidence that meaning the way the human brain uses it is a lot like meaning the way AIs use it. Like, it could even be virtually identical. The fact that the great symbol grounding problem got solved in my lifetime is insane. Imagine being alive in 1800 and wondering, who are we and where did we come from? It sounds like it's just something you want to repeat to yourself when you get stoned. You're not actually expecting an answer to a deep philosophical question like that, are you?

**SPEAKER_00** *00:25:16*

And then one day, Charles Darwin comes along, publishes on The Origin of Species, and you get the answer. We are evolved creatures. All the different drives and emotions we have, they're all an attempt by natural selection to maximize genetic fitness by programming you like a machine and weeding out the versions of you that didn't survive. It's suddenly a complete low-level reductionist explanation to this great philosophical question of who are we and where did we come from. It's a question that you didn't even think an answer was going to come your way. You didn't even think your ability to think would encompass the answer to a question like that. And then it turns out that it did.

**SPEAKER_00** *00:25:58*

So it's an object level question where the fact of having the answer revealed to you has implications on the meta level about what it's even possible to think about. It has philosophical implications. That was the who are we and where did we come from question. I think the simple grounding question has some of that flavor. It's a question where, wow, the fact that I now know the form of the answer hits back to the meta level of like, oh, so I guess I was allowed to ask this question of what is meaning since I was able to get an answer. And it's the type of answer that I'm familiar with. It's a reductionist materialist answer. Great. Okay, cool. So I have dissolved the philosophical conundrum of how are symbols grounded.

**SPEAKER_00** *00:26:39*

I've dissolved it to be the same kind of question as like, how does a calculator add up numbers? Now it's ontologically epistemologically the same type of question. The philosophical mystery has been dissolved. That's my little riff on the symbol grounding problem. Robert actually has a better riff on this that he wrote up on his blog, so I recommend checking that out in the show notes. It's one of Robert Wright's blog posts from a couple months ago. It's called Yes, AIs Really Understand Things. I highly recommend reading that post. It says a lot of the same stuff that I just said in my riff, but focusing more on John Searle's Chinese room problem and the kind of tiffs that

**SPEAKER_00** *00:27:12*

were happening in philosophy departments and cognitive science departments. But anyway, worth a read.

**SPEAKER_02** *00:27:18*

I mean, language models clearly have these internal structures. A purely statistical text generator, we know what that looks like. It's called a Markov model. We've had those for, I don't know, 50 years, and they don't produce coherent text.

**SPEAKER_00** *00:27:35*

Yes, thank you for explaining that language models have internal structures. They're not stochastic parrots. They're not just pattern matching, unless you have a ridiculously broad definition of pattern. Thank you for giving LLM some basic credit where credit is due.

**SPEAKER_02** *00:27:49*

And also we can look inside language models. This whole black box thing is way oversold. They're not black boxes in the way that people often think they are. It's just that we have to put in the effort to interrogate what's going on inside. And people have done that. And there are clearly internal structures.

**SPEAKER_00** *00:28:05*

But the structures are ridiculously complex. Even structures that do something very simple are overly complex, and we can barely understand that. And the moment they start giving a complex answer, we really don't understand. It's the same type of hard as reverse engineering a cell, right? It takes decades to reverse engineer a cell if you're only working with human-level intelligence. The way that the parts of a learned AI model interact with each other to answer complex questions in a prompt, you're looking at the kind of organically evolved complexity that you see in a cell. You're not looking at a modular architecture here, like designed by human engineers.

**SPEAKER_00** *00:28:41*

You're looking at a giant mess where, yeah, all the moving parts work together and you can sometimes kind of understand how they're going and manipulate a couple variables at a time, but you can't deeply understand the whole system. You can't deeply predict it. You can't check if it's safe. So now he's totally oversimplifying. He's saying, oh yeah, no, people think that it's a black box and you can't look inside. You totally can't. No, you can't. You really, really can't. Or at least you can't with a reasonable amount of effort that's going to scale in any kind of way that you need it to scale to ensure safety as they get more and more intelligent.

**SPEAKER_02** *00:29:12*

But at the same time, there's also a lot of evidence that those structures are not necessarily the same kinds of things we have in our minds. And, you know, it works for the typical kind of text that language models encounter. But if they are provided a question that is called out of distribution as the technical term, then those structures that they've built up quickly break down and don't generalize in the flexible way that human minds can.

**SPEAKER_00** *00:29:42*

Let me repeat Arvin's claim here in my own words, because I think it's pretty flimsy. He's basically saying, LLMs don't learn the kind of structures that we as humans learn. We as humans learn these nice, elegant, general structures. LLMs learn these weaker, lower-level structures that are more like shallow pattern matching. And as a result... They don't truly reason the way we humans do. They can only reason about things that are within distribution, things that are sufficiently similar to the data that they've seen. Now, of course, this has a kernel of truth because it is empirically true that when you prompt an LLM with things that are similar to things that it's seen before,

**SPEAKER_00** *00:30:23*

it does tend to do better. There is, in fact, an empirical reality like what he's describing, but... But that whole notion of similar keeps getting fuzzier and fuzzier. That's the thing I keep pointing out in my podcast that I don't see adequately addressed. What is the similarity metric? We're not talking about an actual distribution here. It's kind of retroactively applying the term distribution. As if English prompts, like an English sentence, you know, there's more possible English sentences than there are atoms in the universe. So a space that big, when you scatter a few crumbs into a space that big, like as if you could talk about a distribution in a space like that,

**SPEAKER_00** *00:30:59*

you're already applying a lot of human judgment when you even talk about the idea of a bunch of sentences being similar. It's similar by your own high-level representation. There's no one true similarity metric. The true similarity metric is like actual intelligence. So it's very misleading to be like, oh, there's a distribution. They have to stay within a distribution. No, the nature of the distribution keeps getting fuzzier the smarter they get, and they keep getting smarter. So you're just dismissing them by saying, oh, they can't do things out of distribution. This is a pretty sneaky move that a lot of people pull who aren't scared of general intelligence on the horizon.

**SPEAKER_00** *00:31:33*

This is how they try to explain it away. They're like, don't worry. Something about me as a human is deeper and more general. I'm not such a shallow thinker that I can only do similar problems. I have something deeper. But it's like, no, you don't. Not fundamentally. Probably not. Like maybe, but I don't see it because every time the new LLM gets trained, the concept of similarity gets fuzzier, right? So it's not like there's a barrier. It's not like they can give you an example that the next version of the trained LLM definitely can't solve. So I feel like they're fooling themselves. Specifically, they keep moving the goalposts of what it means for an input to be in distribution.

**SPEAKER_00** *00:32:11*

depending on what level of insight about similarity the next AI has. You can't keep doing that. You're going to fail to notice progress toward AGI if you keep doing that. Okay, now Arvind is going to give an example of what he thinks it means that LLMs can't reason out of distribution.

**SPEAKER_02** *00:32:29*

So a great example of this is there's this puzzle that people may have heard. There's a person, a wolf, a goat, and a cabbage, something like that. And there's a boat you have to cross with all of these. There's a river. And if you leave the wolf alone with the goat, the wolf will eat the goat, et cetera. Right? This kind of puzzle. So these language models have seen many examples of this kind of puzzle online. So if you give them this puzzle, they're very good at doing it. But instead, if you say there's a person, a wolf, and a cabbage, right, you leave out the goat and you ask them what to do, they will invent a goat because they have seen, you know,

**SPEAKER_02** *00:33:09*

this puzzle with a goat so many times that they're unable to quote unquote reason instead of just parrots what they have seen. So there is an element of structure. There is an element of parotry. And it's a nuanced line. I think both extremes are oversimplified.

**SPEAKER_00** *00:33:27*

oh my god, those shallow AIs inventing a goat when you didn't ask them about a goat? Or thinking they've heard a different, more classic version of a problem when you just told them a modified version of a problem? Oh my god, so stupid. Okay, now let's look at how a human would react if you gave them a question like this. Have you ever heard of something called the Cognitive Reflection Test, or CRT? I'll read you the Wikipedia. The Cognitive Reflection Test is a task designed to measure a person's tendency to override an incorrect gut response, System 1, and engage in further reflection to find a correct answer, basically System 2. The original cognitive reflection test only had three questions.

**SPEAKER_00** *00:34:08*

They're all pretty well known at this point. Let me just read you one of them to give you the flavor. If it takes five machines five minutes to make five widgets, how long would it take a hundred machines to make a hundred widgets? As a human, it's very intuitive to just kind of complete the pattern and be like, a hundred minutes? I think the majority of humans alive today would say 100 and be like, that seems right, no? So if the majority of humans feel a strong temptation to say 100, and then you turn around and you ask a modified cabbage fox river problem to an AI, and the AI feels a strong temptation to complete the pattern, That doesn't indicate that it's fundamentally different at thinking than a human, right?

**SPEAKER_00** *00:34:49*

If anything, it seems like there's a lot of commonality there in terms of like wanting to blurt out some answer. And similarly, if you tell a human, listen, this is a trick question or like this is one of those questions that you have to think very carefully about. Try not letting yourself blurt out what you want to blurt out next. Try really thinking about it. If you similarly tell that to an AI, like, hey, reason this through. Don't just blurt out something that seems like something you've seen before. That same advice actually works for an AI the same way that it would work for a human. So look, I'm not claiming that AIs learn the same as humans. Obviously, humans don't crunch through gigabytes of text in order to get trained.

**SPEAKER_00** *00:35:25*

There's a massive difference in how their weights were initialized compared to how a human brain's weights were initialized. And there's a massive difference between the types of inputs that come in to change those weights before they're ready to solve production problems, right? So I'm not saying humans and AIs are the same thing. I'm just saying it seems remarkable how similar they are. And I don't see people like Arvind successfully putting their finger on any fundamental difference. It sounds like any time they try to say a fundamental difference, all they point to is a small matter of degree. Like, okay, maybe a human with 130 IQ on the first try isn't going to blurt out Fox if there's

**SPEAKER_00** *00:36:01*

no Fox in the problem. Okay. That's your whole difference. That's your fundamental separator between human intelligence and AI intelligence. I'm just not seeing much there. And again, wait for GPT-5, right? Wait for the $3 billion version of the model instead of the $100 million version of the model. It's going to totally blow away these distinctions that you're building, right? They're not these powerful dikes against the river. They're sandcastles, right? They're going to get washed away. When somebody like Arvind points to a current generation LLM and says, look, it's choking on these problems because it's pattern matching. That means it's not truly reasoning like we humans do.

**SPEAKER_00** *00:36:37*

Well, if you look at a human with a 75 IQ, that human may never be able to learn how to do cognitive reflection test problems. That problem I told you about machines making widgets, they might never get it. Like they might learn to say five minutes instead of 100 minutes on that particular problem and maybe apply a simple formula to other problems, but they might never feel it in their gut why it is that those 100 machines can make 100 widgets in five minutes. It might kind of elude them. But you can imagine somebody like Arvin meeting these humans and pointing them and being like, you do not have the mental structures to truly reason. You do not learn like we humans learn.

**SPEAKER_00** *00:37:17*

But from our perspective, knowing that they're human, it's more intuitive to argue, no, it's a difference of degree. They're just not smart enough. Their brains just don't work as good. They need more connected neurons or whatever it is that some humans with better, more powerful IQ genes have. We're going to have AIs with more powerful AI IQ genes. I mean, I think the analogy is pretty strong is what I'm saying. And Arvind doesn't seem to see that as analogous. He seems to think something is fundamentally different. Here on Doom Debates, I keep searching for somebody to put a line in the sand, put an actual powerful dike on the river of AI progress versus dry land where

**SPEAKER_00** *00:37:55*

humans have our human intelligence. I'm trying to find that separator. And you saw last week with Dr. Keith Duggar coming on the program, he thinks he sees a computability theoretic distinction. He thinks that LLMs can't learn Turing-complete algorithms and only humans can because LLMs have a finite context window. If that doesn't make sense to you what I said, I agree it doesn't make sense to me, but I think that's a pretty accurate paraphrasing of what he's been saying. But anyway, from my perspective, one person after the other either does another podcast or comes and debates me, and they all feel confident that they know the essence of why LLMs are so far from

**SPEAKER_00** *00:38:32*

being as powerful as humans at reasoning, when all I see every time is a difference of degree, and I also see billions of dollars being invested to raise the degree. So I'm scared. Like, I'm uncertain, but I'm scared. And I think we should all be scared. So scared that we should pause AI. But let's see what else Arvind has to say. In this next part, Rob asks him to talk about AI alignment.

**SPEAKER_01** *00:38:57*

So you also don't put a lot of stock in alignment, which means, well, aligning AI with human values, human interests. Let's not forget that such alignment is only necessary if power-seeking behavior will naturally emerge in future AI, an argument we find highly dubious. Actually, let's stop there. Is that really true? I mean, you can imagine alignment that would make it hard for a bad actor to deploy the AI, right?

**SPEAKER_02** *00:39:26*

Sure. There are a few different types of alignment. The one is the growing child kind of alignment you talked about. And the one we were talking about in that particular sentence you quoted is about power seeking behavior. So that's the Terminator scenario. And then the one you just mentioned is a third kind, which is a bad actor deploying AI. And to me, that kind of alignment is like building a gun that will only kill bad people. It's, you know, I mean, it sounds like a flippant analogy, but I can give you specifics and it's really as incoherent as that in my view.

**SPEAKER_00** *00:40:01*

I actually agree with part of what Arvind's saying here. If we're not talking about aligning AGI by either making it want to do things that humans want, or by somehow making a robust off button, meaning either value alignment and or controllability, if we just have a subhuman AI, and we're worried about it protecting itself from humans doing things with it. I agree that the analogy of a gun that only shoots good people makes sense in that situation. Obviously, you want to have some safeguards. You don't want to make it easy to shoot yourself in the foot if you can avoid it. But if it's not AGI yet, I do think the usual considerations apply where you want to let a bunch of people

**SPEAKER_00** *00:40:43*

use it freely so you can't start making moral judgments about what's good and bad. Unless it's an AGI where you have no choice but to teach it moral judgments, but it's not AGI yet in my hypothetical. So in that case, I see Arvind's point. And the only other consideration that comes into play is, well, wait a minute, how destructive is it? It may not be AGI, but can somebody push a button if they get access to it and then have that button do a denial of service attack on the entire internet or on companies that they don't like? How powerful is it as a weapon of mass destruction would be the other consideration. But if it's not AGI... and it's not a weapon of mass destruction that doesn't have an off button.

**SPEAKER_00** *00:41:19*

In that case, then I'm sympathetic to Arvind's point, and I think the discussion of how to align a sub-AGI tool is probably kind of moot. Not to mention that the open source version will probably get hacked to not be aligned anyway, so it's also moot in that sense.

**SPEAKER_02** *00:41:34*

One of the things people are really concerned about bad actors doing with AI is hacking critical infrastructure. So maybe AI can be used to find vulnerabilities in software and use that to take over nuclear plants or something like that. And people want to align AI to stop it from being able to do this.

**SPEAKER_00** *00:41:58*

Yeah, so to reiterate, in this temporary regime where we don't have superintelligence yet, we just have powerful AI, it's still a domain where companies have incentives to put guardrails on their AI because they don't want chaos when they release an AI, right? The same way OpenAI is doing a good job now of not having their AI be bad or like insult children, right? It's trying to be well behaved. They're doing a pretty good job with that. I think that regime can continue. I think government has pretty good regulations that it can slap on. I sympathize with Arvin's perspective that if we're not dealing with AGI, maybe our existing regimes for regulating the stuff and incentivizing bad stuff not

**SPEAKER_00** *00:42:35*

to happen, maybe they'll still be the best that we've got. And I think a lot of technologists that aren't thinking ahead to AGI, they feel the same way. Like, look, just play it out. We've got systems for doing it. They're only going to need slight tweaks. I get it. I personally would just rather focus on the discussion to where this is leading soon. It seems to be leading to AGI, where the regime doesn't hold because the AI starts becoming independent. It starts becoming a virus. It starts becoming a botnet. It starts having no off button. It starts commandeering a billion devices, controlling humans and amassing the power of a nation state. That's the scenario that I'm talking about.

**SPEAKER_00** *00:43:11*

Not like, oh, does the gun have a safety when you point it at bad people? It's not a tool anymore at that point. It is a nation-state level power. So that's my concern. Another aspect we can talk about, even before we necessarily get to AGI, is the balance shifting between offense and defense in cyberspace. Let's listen to what Arvind has to say about that.

**SPEAKER_02** *00:43:35*

Here's what's interesting about this. If the worry is that automated methods are going to make it easier for hackers to find software vulnerabilities, that's a battle that we lost 10 or 20 years ago. They've long been using automated methods, whether you call them AI or not, and yet the world hasn't ended. In fact, the crazy thing is that these automated methods have helped defenders much more than attackers because software companies can use automated tools, including AI, to find and fix vulnerabilities in their software before putting it out there, before attackers can take a stab at them. And that's exactly what's happening. And that's why it has strengthened defenders.

**SPEAKER_02** *00:44:15*

And now... For an AI tool to know whether it's a defender using it or an attacker using it entirely depends on who the identity of the person is and which software they're using it to find vulnerabilities in. So that is information that AI doesn't actually have. That's not a decision you could even possibly delegate to AI. And we see this over and over. And so the idea of making safe AI that bad actors can't misuse It can only be done if you just completely remove a certain class of very useful capabilities from AI so that neither defenders nor attackers can make use of them. And I think that would be very unfortunate.

**SPEAKER_00** *00:44:59*

So I can give a charitable interpretation of what Arvind is saying. If there's a hacking tool and it's not so powerful that it can go out on its own and become a virus and take over a billion devices and manipulate a bunch of humans to do its bidding and then be a weapon of mass destruction and attack humans in the physical world and augment its own intelligence. If it hasn't gone that far yet, it's just a better hacking tool than what we've had before. At that point, I'm sympathetic to Arvind of like, okay, sure, maybe it'll still be fine at that point. Maybe it'll even help defense win. Maybe companies that do cyber defense, they're better funded. Maybe they have smarter people on the team.

**SPEAKER_00** *00:45:35*

They have people that don't want to commit crimes and go to jail. That's kind of how the balance of power stays stable today. You just have more people that want to have lower stress lives in a country with a rule of law where they don't want to be criminals. They just want to work for an organization that'll pay them attractively to do defense. In that case, yeah, maybe put the hacking tool out there and let the good guys use it to outsmart the bad guys. Let defense win. Great. So no problem yet. But it raises the question of how is the equilibrium going to potentially shift? The equilibrium between malicious attackers that don't share our values and the good defenders.

**SPEAKER_00** *00:46:11*

You're going to hear that Arvind is very optimistic about that equilibrium.

**SPEAKER_01** *00:46:15*

You talk about defense in depth as a good example of an effective defense technique. And let me see if I can actually find the quote. Okay, another excellent technique. It's called defense in depth. It calls for designing systems with multiple layers of defense, each of which will ideally require entirely different attack strategies to penetrate it done right, it allows a relatively weak defender to stay above a much more well-resourced attacker. Now, I assume, I guess I'm imagining a day when AI, because it can be so adaptive, because it can say, okay, I ran into this wall. Let me just totally rethink this thing and come up with a solution.

**SPEAKER_01** *00:47:01*

And then once you've got one AI that can do that, it's cheap to replicate it. It may be the case that it doesn't take a well-resourced attacker to overcome a defense-in-depth attack. Because a sufficiently, well, autonomous or quasi-autonomous, and that's where, you know, that's the goal with a lot of this stuff. A more autonomous AI is better at tackling, at overcoming defense in depth. Does that make sense?

**SPEAKER_02** *00:47:34*

It's certainly a possibility, and I think that's an area where a lot of research is needed to see if and when that is happening. And if so, we should adapt our strategies. That's something I certainly support. But nonetheless, I'll give you, I don't know, five to one odds that that's not going to happen.

**SPEAKER_00** *00:47:54*

Whoa, five to one odds? I mean, I love talking in the language of probability. It really clarifies what your position is. But didn't you just say doomers use meaningless probabilities that have no relevance to policy? And now you're helping us understand attack versus defense by expressing your position as five to one odds? Was that like a slip up? Or you don't want us to take you seriously? What's going on here? Anyway, continue.

**SPEAKER_02** *00:48:17*

Over and over again, people have said, oh, this is the moment when the attacker-defender balance is going to flip. And I think just as attackers can get creative, we have found that defenders can as well. And that doesn't mean an everyday person using an iPhone. That means the developer of the iPhone who's putting in those defensive strategies. The success story of cybersecurity has never been told to the public, and I think that's really unfortunate. The number of defense-in-depth strategies that are in your iPhone right now, unknown to you, that are protecting you from hackers, that's a really remarkable story. And In a way, it's unfortunate, I think,

**SPEAKER_02** *00:48:56*

that we perpetually minimize the ingenuity of defenders and hype up the ingenuity of attackers. Again, it's possible that with AI this balance will shift, but I think it's far more likely that the current balance will prevail.

**SPEAKER_00** *00:49:13*

Five to one odds seems very overconfident to me. If you just take the outside view, it's not like the balance of attack and defense is always stable and consistent throughout history or throughout different domains. If we're talking about physical warfare, the Mongols were an army that had a big attacker's lead over everybody for a while. But more recently, we had a huge reversal when nukes came along. It's crazy to look back to just a century ago, where the conventional wisdom was the classic 3-to-1 rule, saying the attacker needs a 3-to-1 advantage in resources or manpower to succeed. Defenders have terrain, fortifications, familiarity with the battlefield,

**SPEAKER_00** *00:49:53*

they get shorter supply lines, and that's why if you want to attack, you better have a 3-to-1 advantage over the defense. That was the conventional wisdom. Now in the age of nukes, you have the mighty United States with all our defenses, and still Russia or North Korea can push a button to send a few nukes at us and take out New York City any day of the week. That's the world we live in right now. There's no three-to-one law of attack versus defense. We're totally vulnerable. Our pants are down. You may be like, well, wait a minute, what about mutually assured destruction? No, that's not defense. That's just both sides having poor defense and hoping that the other side is sane

**SPEAKER_00** *00:50:30*

enough to not attack you. But either one of you could attack the other because attack has a major advantage over defense. If you look at the laws of physics, I think it's pretty baked into the laws of physics that attack is easier than defense because when you dump a bunch of energy or entropy into any region of space, you blow it up. There's no defense against that as far as I know. The universe just has a huge tendency to evolve into states where everything gets blown up, right? Those are higher entropy states and the second law of thermodynamics said that entropy must always increase and eventually the universe will have a heat death. So when we build up useful structures,

**SPEAKER_00** *00:51:08*

it's just a question of how long those structures can hold before they get blown up. Like the natural way of the universe is for things to get blown up. And there's no similar law of physics that says, here's a way everything can be defended. Like there's only a law of physics that says, here's a way everything can be attacked, namely by dumping entropy into it. There's no such thing as a secure module within the physical universe. Everything is causally connected to everything else. Every region of space accepts energy that it'll take and blow itself up with. It's pretty unfortunate if you're just trying to defend some space. It's pretty unfortunate that the universe is architected like that rather than

**SPEAKER_00** *00:51:45*

being architected to seal off parts of the universe if you want them sealed off and not accept requests to feed an extra energy. Being like, sorry, I got enough energy. Don't feed me more energy. Nope. Regions of the universe are always just happy to accept a giant dump of energy that you send them and then blow up. As far as I understand physics, I think that's the case, unfortunately. So that means fundamentally, if things really come down to the metal of low-level physics, the only way to defend territory is to have preemptive countermeasures. So that means you neutralize known attackers. You're always scanning like who might attack me and then you just go preemptively

**SPEAKER_00** *00:52:21*

attack them or somehow neutralize them or make a deal with them or whatever you got to do. That's not really defense, right? That's just kind of preemptive attack. It's defense through attack, okay, which is still attack. And the other piece of your defense is to be what Robin Hanson calls grabby, to go and expand your territory as much as possible so that the boundary between you and everybody else gets pushed out as much as possible. And the resources that you have within your boundary that you can use to push off attackers to go back outside your boundary, you have the most possible resources. That's one reason to think that aliens will be crabby, because they can use simple logic to be like,

**SPEAKER_00** *00:52:56*

it's kill or be killed. We can't just defend a small area of space. That's going to be physically impossible against a capable attacker. The only defense is to expand as much as possible. When you occupy maximum space and you have maximum resources within that space, then you have the maximum power to absorb attacks and to counterattack. It's really the only way you can predict that you'll be safe. So when I take the larger physical perspective and I reflect on Arvin's five-to-one confidence that defense is going to keep being easier than attack, it's as if Clausewitz in 1800 is saying, listen, I know war, okay? Three-to-one attack versus defense, that's an iron law.

**SPEAKER_00** *00:53:36*

It never changes, trust me. The three-to-one law is so fundamental to military theory. Clausewitz doesn't expect that there's going to be some invention that turns over the whole game board and makes attack much easier than defense, which is currently the case with nuclear weapons. The idea that Kim Jong-un, whose entire country's resources are 0.1% of the resources of the United States, and yet he can push a button and kill 100 million Americans on American soil any day he feels like it, I don't think Clausewitz would have taught us that that's going to be the case. Clausewitz was known as one of the great theoreticians of war, but at the end of the day,

**SPEAKER_00** *00:54:14*

understanding physics and intelligent science does trump everything. That's why we doomers are so arrogant, right? We're just noticing like, hey, I know you've got your centuries-long field of study, but look what's coming. You're about to see a singularity here, like the old theories are just not going to apply to this new regime. It happened with the three-to-one attack defense rule in nukes. It's going to happen again in cybersecurity soon, mark my words. So let's go back to talking about cybersecurity, though. Why does cybersecurity work today? Why has an attack already overwhelmed defense today in cyberspace? The problem is going to be when a super intelligent AI hacker knows how to do an

**SPEAKER_00** *00:54:53*

end run around any layer of defense. Like the types of defenses that people used to build against different types of attacks in the physical world, they pretty much all don't matter unless you have a very deep underground bunker, which you're not going to be able to put a sizable fraction of your population in. Like anything you build above ground is not going to withstand a five megaton nuke. It's not going to happen. Similarly with AI, you think you're really clever with your defenses, you use the top security, but AI is going to be playing dirty. It's going to be micro-targeting, like spear phishing, personally crafting attacks for every single human within a large radius of

**SPEAKER_00** *00:55:30*

anything related to the system that's being defended. So everybody who works on the system is going to be micro-targeted. Everybody in the family and friend and work group of The victim being targeted is going to have social engineering attacks 24-7 on them. It's going to be like everybody gets their own personal Israeli Mossad attacking them. Now, you can make an analogy. Well, wait a minute. There's automated scripts today that are scanning for vulnerabilities on the internet and trying to attack everything. No, it's not the same thing. You can't compare that to the Mossad. You can't compare that to bringing to bear the best we have of intelligent human attackers.

**SPEAKER_00** *00:56:05*

If you bring something more intelligent than the best human attackers, a big team of them attacking every little potential hole in the entire operational security fabric of every system that exists... I'm just not seeing a lot of companies fundamentally defending against that. At some point, you have to make some kind of assumption where you live in a world where there's reasonable backup plans. Like, okay, you forget your password, you can make a phone call or you can like visit some location and they'll know that it's you because they can see your body. And the person that you're talking to is not currently being furiously blackmailed. At some point,

**SPEAKER_00** *00:56:42*

you have to reach some sort of bottom layer where you get to make a simple assumption about the world that's going to hold, that's going to be the root of how you can reset somebody's password or know that you're talking to who they say they are. Arvin looks at the world today and he says, hey, look, defense managed to be easy enough against attack. But what does that mean, easy enough? Let's unpack what it really means today when we talk about cyber defense being easier than cyber attack, or at least when we claim that cyber defense is affordable, that cyber defense is sustainable today. There's a reason why our internet still works today. It hasn't been totally overrun by cyber terrorists.

**SPEAKER_00** *00:57:20*

Why is that? Well, the claim is actually a claim about cost structure. What does that mean to say defense is easy enough? It means the scarcity of the resources required to defend isn't too bad. You can get the IQ points. You can get enough engineers applying their brains to help you defend to do the job. You're not going to have overwhelmingly high IQ on the attacker side, overwhelmingly high effort, overwhelmingly high funding. The amount of funding and IQ points that you can apply on the defense side is going to be enough. The problem I see is what happens when IQ points become a commodity and suddenly if you want to spin up a Mossad-like team to work for you or your own personal NSA to

**SPEAKER_00** *00:58:03*

run for 30 seconds of clock time in Amazon's data center, you can do that and you can get this ridiculously powerful attack. And now is every single random website that you want to hack going to be defending against this hyper-targeted attack? Overall, I'm not super confident about cyber attack becoming easier than cyber defense until we get really close to AGI. I think if you just look at the next 5 or 10 years, assuming we don't quite get to AGI in the next 5 to 10 years, I would say that I'm like 50% confident that we can have defense keep holding out against attack. compared to Arvin's $5 on the odds, which is 83%. I'm not super confident one way or the other.

**SPEAKER_00** *00:58:41*

I just think by the time we get to AGI, you're going to have end runs around whatever you think is your defense. So you have these super powerful layers of defense that you build, but the AI is just going to launch a thousand social engineering attacks in parallel. And you just can't do red team exercises to fight against every social engineering attack happening constantly against the humans in your life. Right. Or the AI is just going to find other end runs. Maybe it'll do a side channel attack against the devices in the company's data center. Like that's the whole point about intelligence is it's outsmarting you. Before we get to AGI, if we only have subhuman or sub NSA level intelligences tackling the problem of

**SPEAKER_00** *00:59:23*

attacking you, maybe defense still holds out against attack. So once again, the fundamental reason why Arvind and I don't see eye to eye is that I'm constantly expecting superintelligence to actually come. And he seems to never feel like that's worth talking about. He's just like not predicting superintelligent agents that are more powerful than humans. He just doesn't see it in his worldview. And that's why he can find it plausible to be like, yeah, defense seems to have a good advantage over attack. Like we're going to be all good on that front. And he may even be right, but ultimately, I encourage him to just look at superintelligence coming down the pike.

**SPEAKER_00** *00:59:59*

Okay, so now Rob challenges Arvin to consider something like a superintelligent attacker. He asks about an autonomous AI that's kind of gone rogue on the internet, which to me seems to imply superintelligence, at least in the domain of like hacking or something. I mean, to me, that sounds like a pretty scary situation. Let's see Arvin's take on that scenario.

**SPEAKER_01** *01:00:20*

I'm imagining like a pretty scary rogue AI that could result. Once you have, let's say 10, 20 years now, pretty autonomous, flexible piece of, you know, machinery that a bad actor deploys and gives it a very broad swap. Like I want you to take over every, every power grid and do whatever it takes. Right. Uh, I would imagine that if something like a rogue AI is to be worried about in the near term, it'll be more like that, where you got a bad actor who wanted to give it a lot of autonomy and devastating goals.

**SPEAKER_02** *01:00:59*

Yes, absolutely. Yeah, we should be worried about that. And people who work in cybersecurity are taking that very seriously. There are hundreds to thousands of people working on this problem. They're constantly testing autonomous techniques for finding vulnerabilities. It's a very, very active area of research. We're not trying to minimize that problem. We're pointing out that I think the cybersecurity community has been very much on top of these emerging threats for the last 20 plus years, and they are on top of these emerging threats right now. And again, it's possible this will change in the future, but for every attack technique you can think of, the defenders have access to those same techniques.

**SPEAKER_02** *01:01:44*

And at least in the case of big tech companies and governments, they're very, very well-resourced defenders who can deploy them in ways that are really powerful.

**SPEAKER_00** *01:01:56*

Arvind is saying, yeah, you might have this rogue AI virus on the internet trying to hack into every power station and hospital and food supply chain and bank. But our top researchers are on it. We got a good handle on it. And we always have. Okay, maybe, right? Maybe that'll hold. But there's two load-bearing assumptions I see here. Number one, defenders have access to the same technique. Okay, notice that doesn't really get you far in the physical world. The United States understands exactly how it works to fire a missile into our territory and have the nuke explode. We're intimately familiar with what it takes. That doesn't mean that we have a working missile shield that can defend against a

**SPEAKER_00** *01:02:36*

bunch of missiles coming in and splitting off into decoys. You know, like a MIRV, which stands for Multiple Independently Targetable Reentry Vehicle. So a bunch of MIRVs coming in, some of which have real warheads, some of which fire out a bunch of decoys, all coming in at supersonic speeds. We have some missile defense, but last I read, we don't have nearly enough missile defense to hope that none of these large nuclear warheads are going to explode in our territory and kill many millions of us. We just don't have that technology, even though we understand plenty about nukes. So the load-bearing assumption that like, oh yeah, we'll just take a look at every attack and we'll build our defenses around it,

**SPEAKER_00** *01:03:14*

doesn't quite work like that in every domain. How does this translate from the physical domain to the cyber domain? Well, you can have people who work at your company who are really good at social engineering and they understand the range of social engineering attacks, but they still can't hope to fight off precisely targeted Mossad-level social engineering attacks when they build their systems. They have to be like, look, this system is just going to be pretty good, but I don't know a way to successfully fight off every attack that I can realistically expect. So it doesn't help me sleep at night that much to just know that defenders are getting access to the type of attacks that attackers are working with.

**SPEAKER_00** *01:03:48*

Another example is, hey, the US has access to cheap drone technology. That doesn't mean that we can defend against a giant saturation attack with thousands of drones all coming at us, attacking an aircraft carrier or a tank or some of our super expensive military assets that are supposed to be usable for years, not expendable. This would be another example where understanding these types of attacks doesn't mean we have a plan for how to defend our territory against them. So that's load-bearing assumption number one, defenders having access to attackerist techniques doesn't necessarily help us. And then load-bearing assumption number two is the idea of being a well-resourced defender.

**SPEAKER_00** *01:04:25*

When you think about who's well-resourced, you generally think about like Google or the United States government or the Chinese government. Those entities are well-resourced for cyber defense in terms of money and IQ points. The problem is we may find ourselves in a situation where a super intelligent AI virus has commandeered so many resources in terms of computer chips and humans that are doing its bidding. It might have established such a firm foothold in these different ways that suddenly it's the one with the giant footprint. It's the one that's well resourced. And instead of modeling it as, hey, this giant AI is attacking the NSA, it's more like,

**SPEAKER_00** *01:05:07*

this AI has a really good foothold, and it's just trying to defend itself. So if you think defense is easier than attack, okay, the AI is going to defend itself because it got an early lead before all of our defenses were up. It's too late because now you have this more powerful entity in terms of like net IQ points and it's defending itself. So we're not even the defenders anymore. We're now the attackers trying to seize back that which we lost because it was the first mover. The botnet is the defender. See, I just painted a scenario where the nature of the attack-defense distinction totally dissolves. If AIs can seize a botnet with a billion devices,

**SPEAKER_00** *01:05:49*

then the act of defending yourself against that botnet is really the act of attacking that botnet. Even if you think, don't worry, defense can win over attack, you should still worry because there's a very plausible scenario where if the AI sparred enough, the tables are going to be turned, we are going to be the attackers, it's going to be the defender, and it's just going to keep defending. It's going to win as defense. Okay, so that's every part of Arvind's podcast with Robert Wright that I wanted to share with you. I didn't include the majority of what they spent their time talking about, which is stuff like AI is overpromising and companies are trying to use it to

**SPEAKER_00** *01:06:28*

filter candidates, but it's not working well. And it's so hard to get these systems to be robust. Like what if companies use AI to evaluate candidates for hiring, but there's a bias? Or what if social media censorship is based on AI, but it gives you inscrutable policy decisions and humans should write clearer laws to follow? Or what if judges try to decide penalties in the legal system using AI, but that's not robust? Basically, Arvin only likes to talk about situations where we don't have ASI yet. We don't have artificial superintelligence. So human intelligence still matters. We're still the ones in control. We're still the ones steering. If I lived in Arvin's world, I'd be happy, but I wouldn't be here making a debate show.

**SPEAKER_00** *01:07:14*

I wouldn't be squabbling over, oh my God, how do we fix privacy on social media in the age of AI? Or how do we fight bias and AI-assisted hiring? I'm not interested in those relatively minor problems. Conversely, if Arvind lived in my world, a lot of his claims don't make any sense. You don't get to say AI is just another technology when it's about to be smarter than its creators and it's about to potentially prevent its creators from ever turning it off. When it's about to potentially turn the tables and become the defender and put its creators in the position of being the attacker when attack is harder than defense, right? That's what we just discussed.

**SPEAKER_00** *01:07:50*

Those things are not just another technology if they happen. we suddenly find ourselves in a position that we're not prepared for, a position where we suddenly no longer have the power to steer the universe. We don't have the steering wheel. Suddenly we're like the snail crawling around trying to find snail food. And the AI is like the human now. The AI is the smarter agent. The snail is not going to be able to regain leverage over the human. It's too late. Once you snailify yourself, you're done. It's over. The other agent is going to ignore the snail. Or step on the snail. Or if they're French, they're going to eat the snail. That's what it looks like when there's an optimization power difference that's too great to overcome.

**SPEAKER_00** *01:08:31*

Getting back to my fundamental crux of disagreement with Arvind, which I think is just our expectation of superintelligence, I wonder if Arvind even thinks there's that much headroom above human intelligence that AI will eventually get into, or whether he thinks, no, human intelligence is about as close as we're ever going to get to the ultimate intelligence. There's just not that much headroom above humanity. I wonder if he thinks there will ever be agents who are to us godlike as we are to snails. And if he says, sure, yeah, at some point in a thousand years, those kind of agents will exist, whether they're our biological descendants with bigger brains or whether there's AIs,

**SPEAKER_00** *01:09:09*

maybe he'll agree that, yeah, at some point there's lots of headroom above human intelligence. But then if he agrees that there's a lot of headroom above human intelligence, and he looks at the trajectory of the last decade or two, you know, hey, Waymo cars are driving in San Francisco autonomously now. Chatbots have suddenly mastered language. They learn a concept and they can apply it pretty flexibly as if they actually understand it. That didn't used to be the case. If you extrapolate the trajectory of how fast things are going, how fast the impossible is becoming possible, and you also agree that there's headroom above humanity, you don't think that that headroom might be entered soon?

**SPEAKER_00** *01:09:45*

And my final question for Arvind is, what's the weirdest and the most game-changing or sci-fi thing you predict is about to happen with AI? I get that he's a skeptic and he leans toward calling everything snake oil and expecting normality. But if you look at the last 50 year period and presumably the next 50 year period, there's always going to be some crazy weird things. It's not like the next 50 years are going to be super normal. My sense of Arvind is that he has this comfort zone where he wants to treat AI as normal. I mean, he literally says it's just another technology. So he hasn't made any predictions that are super weird or sci-fi. If that's really your MO,

**SPEAKER_00** *01:10:24*

where you always only want to think about things as staying normal, then you're predictably going to get blindsided, right? Because the future is not going to be normal. There's going to be some weird sci-fi elements. So I wonder if he's ever made any specific predictions, if he has any specific expectations of something that's going to get unprecedentedly weird, of something that seems straight out of science fiction. What is he expecting on that front? I can imagine he might respond, look, I don't have any specific expectations. I'm just expecting something weird, but any particular weird prediction I make now is probably going to be wrong. I would respect him if he said that.

**SPEAKER_00** *01:10:57*

I just disagree because I think the obvious candidate for something weird in sci-fi is superintelligence. The trajectory seems to go straight there. But I'm still curious about his answer. It would help me understand how Arvin's brain works a little better. That's it for this episode. By the way, if you haven't seen last week's episode, I definitely recommend checking it out because a lot of people are saying in the comments that it was their favorite episode. It's a debate with me and Dr. Keith Duggar, who's one of the co-hosts of Machine Learning Street Talk. Keith was generous enough and brave enough to come into the lion's den and just go head to head,

**SPEAKER_00** *01:11:31*

taking me on on all the different points that I disagreed with him about. Keefe was a great sport, and the resulting episode I think was classic Dune debates, really the kind of debate I'm going for where we hit on the issues and we model what it looks like for two people who disagree to get the issues out there productively. Personally, I really enjoyed it, and I'm planning to host a lot more of those kind of debates on my show. Getting back to the topic of this episode and Arvind Narayanan's claims about the limits of AI and cyber attack versus defense... Sound off in the YouTube comments. Let me know what you think. And by the way, if you're only watching this on YouTube and you haven't checked out my sub stack or

**SPEAKER_00** *01:12:08*

subscribe to the podcast, consider doing that. DoomDebates.com, that's my sub stack. You can type in your email. I'll be able to email you stuff. Sometimes I email bonus content. You could also become a premium subscriber and then you can get even more bonus content. Check it out. If you're considering subscribing and you're doing an expected value calculation, let me tell you this. The downside is low. Thanks for watching, and I'll see you on the next episode of Doom Debates.

Source: https://lironshapira.substack.com/p/ai-snake-oil-prof-arvind-narayanan#transcript
