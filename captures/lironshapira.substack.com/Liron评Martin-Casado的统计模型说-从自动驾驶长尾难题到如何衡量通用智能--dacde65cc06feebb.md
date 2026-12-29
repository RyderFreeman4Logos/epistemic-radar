# Summary

Martin Casado把AI归为统计模型和模拟工具，预期技术渐进改善，对监管持怀疑态度。Liron从自动驾驶中的罕见情形入手，主张用算法在海量可能性中找到少数高价值解的能力衡量智能。他认为，这种衡量方式有助于判断机器何时会在广泛任务上超越人类。

Source: https://lironshapira.substack.com/p/liron-reacts-to-martin-casados-ai#transcript


---

# Liron Reacts to Martin Casado's AI Claims

Doom Debates · 2024-07-31

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:00*

I literally think this whole problem comes down to simulation and maybe it's just because my simulation background, like the only way to simulate the universe is to be the universe.

**SPEAKER_01** *00:00:17*

Welcome to Doom Debates. Today we're going to be unpacking the worldview of A16Z general partner, Martin Casado. Martin was a successful entrepreneur who had a billion dollar exit before joining A16Z. So obviously a smart, capable guy. I've seen Martin tweet a lot about how AI regulation is bad and AGI is in a threat and Nick Bostrom and Elias Yudkowsky are like misleading people about a threat that's not real. So I kind of have a sense of his position. But the first time I've really seen it fleshed out was in a recent podcast that he did with my friend Nathan Labenz on the cognitive revolution. Highly recommend it. I'll link to it in the show notes. So we're going to go through that podcast,

**SPEAKER_01** *00:00:56*

or most of it at least, and I'm going to give you an analysis of what he's saying and why I disagree. I think this is a pretty unique episode because Martine gets off the Doom train at a place that you don't really see that many people get off. His stop on the Doom train seems to be that he just doesn't see superintelligence being possible in our universe, as much as I can gather, because he thinks that computationally it's just so hard to simulate pieces of our universe and that's going to prevent a kind of superhuman engineer in the form of an AI. I hope I'm summarizing them correctly. You can listen for yourself. I think that's a good summary. And like I said, it's a pretty unique stop on the Doom train.

**SPEAKER_01** *00:01:33*

People mention it, but they usually don't double down as like that's where they're dying on that hill. That's usually not what you see. So this will be an interesting analysis. Hopefully you'll enjoy it. We'll kick it off with a very traditional question that Nate asked Martine at the beginning of his podcast, which is basically, what are your AGI timelines? How much time do you think we have?

**SPEAKER_03** *00:01:51*

How powerful do you think AI is gonna be over the next couple of years? You know, we've obviously heard AGI 2027. Is that a story you're buying? What do you think we're gonna see over the next two to three years? I think like all things, the past is probably the best predictor of the future. What is interesting is if you actually look let's say the past 80 years of quote unquote AI, it's been steady progress independent of there being winters and summers. It's been very, very steady progress. It's been progress on economics, progress on problem solves. And every time we like tackle a problem, like everybody's, oh goodness, this is it. We're almost at AGI.

**SPEAKER_03** *00:02:28*

And then it just turns out like that's one modality. And then we go on to the next and we say, oh, that wasn't really actually AGI or AI. So like this whole AGI thing has been a moving goalpost for 70 years. And so I would say, listen, it's been this kind of very steady progress. We've gotten good at many things. It's been a very useful tool. I hope it continues to be so. I think it's a very important thing for us to continue to develop and use. But I don't think that there's any step change or it changes the nature of computers or software in ways that we haven't seen before.

**SPEAKER_01** *00:02:57*

I don't think that. Okay, that's basically the Robin Hanson take. The idea that, yeah, AI progress looks like it's really exciting now, but it's actually such a long journey. And everything's incremental. And this is just the next incremental step. And for all we know, it's a hundred year journey or a thousand year journey. It's a fair point to ask why isn't that the case? What is special about this moment? But I have an answer, which is just we no longer can easily name what the AI can't do. So if you'd asked me 10 years ago, hey, what's AI progress looking like? I would have told you we're making good incremental steps, but AI definitely can't draw a picture based on a prompt.

**SPEAKER_01** *00:03:36*

AI definitely can't recognize images as well as humans. That wasn't the case 10, maybe 12 years ago. I would have said, hey, AI definitely can't chat and use English, right? So those were all very clear, cut and dried objective metrics I could have told you. Yeah, AI sucks at this. Today, I have to tell you look, AI is making incremental progress, but it definitely can't be a human employee that does like the full job, but it can do like moments of the job. But if you try to chain a few actions together, it kind of gets unreliable. Even me just describing what AI can't do, it's getting tough. I could be like, okay, yeah, I can't wash your dishes, but they are working on really,

**SPEAKER_01** *00:04:16*

really good dexterous robots. And what kind of dexterity does the robot not have? It's hard for me to even draw a box around what robots can't do these days. It seems like they're very much in production, kind of crashing through the last obstacles. so it would be kind of surprising if 20 years from now or 50 years from now a robot definitely couldn't open that dishwasher door and take out some dishes and hold them with the right amount of force like yes technically there's not a product on the market that will walk into your home and do that today but what's the bottleneck right this seems like a very much less than a decade away type of expectation so built into what martin casado is saying where he's saying yeah it's

**SPEAKER_01** *00:04:55*

all incremental he's building in these claims implicitly. He's saying, yeah, all these things that seem like they're really close might actually be a lot farther than they seem because I know some kind of limitations. So I don't share his perspective. This is all incremental. I think that we are so close. We're knocking on the door of human level to the point where it's even hard to say what obstacle is left. That's how close we are to just banging down that door. If Martine can draw a boundary around what he thinks AI can do versus what he thinks it's a long way from doing, maybe he can convince me that there's this whole separate realm that we're far away from.

**SPEAKER_01** *00:05:31*

I just don't see it. I think that the line has just become so fuzzy and we're recklessly walking through it. But let's see what kind of distinctions he makes.

**SPEAKER_03** *00:05:39*

So again, I think I'd like to draw from a historical analogy, because I think they're very useful in this context, because we see these very often, and they all look kind of the same, and it's played out. And so when I first joined Stanford to do my PhD, so I did my PhD in computer science and systems. It was in 2003. And around then, I don't know if it was 2003 or 2004, Sebastian Thrun had won the DARPA Grand Challenge. So the driver grand challenge is he drove a van autonomously, fully autonomously for 1200 miles. And everybody was like, hooray, like AGI is solved. Robo taxi is solved. This is amazing thing. And a hundred percent, we've hit one of these threshold moments, a hundred percent.

**SPEAKER_03** *00:06:20*

Like you could actually do things you couldn't do before. It was the start of a new era of vision and perception and self-driving. And now 20 years later, and about $100 billion invested, a little bit less than $100 billion invested, the unit economics of self-driving are still three times worse than Uber.

**SPEAKER_01** *00:06:42*

Wait, an AI driving a car has 3x more expensive unit economics than Uber? That doesn't really make sense to analyze it that way. Maybe what he's saying is today, if you look at Waymo, they have all kinds of overhead. They have a human support team. They have a lot of quality assurance. And so today it's unprofitable while Uber is slightly profitable. Maybe that's the point he's making, but that's such a weird choice of measure, such a temporary contingent data point that the unit economics are three X worse, whatever he means by that. However, he's analyzing that. Obviously there's a dichotomy of possible outcomes. Either we get to the point where self-driving works.

**SPEAKER_01** *00:07:18*

And it's better than a human driver. And it's robust so that I can drive many hundreds of miles before you need any sort of human intervention. And in that case, of course, it's going to be much cheaper to run a self-driving service than it is to run Uber, right? Because the driver cost is currently something like 60% of the cost of the ride. And now you don't have that 60%. And instead, maybe you have a small fraction of that, right? It's not even going to be close. So it seems like the point Martine is making about self-driving is almost the opposite of how he's using the evidence. The point I would make is like, yeah, we're probably a couple years away from self-driving that actually works.

**SPEAKER_01** *00:07:53*

And then at that point, all the billions that have been invested are going to easily pay off. I think it's almost the consensus opinion that the investment is going to pay off massively. I mean, a single decade of being able to have self-driving cars for everybody, for 8 billion humans, or whatever high fraction of those humans rides in a car, that's a massive return on however many billions have been invested into this. So I'm just confused about what the lesson is that Martin is taking away from this. Maybe to be charitable, he's saying, hey, we get excited that stuff is going to work for a long time, but then it takes a decade longer than we think. Okay, and I agree, right?

**SPEAKER_01** *00:08:28*

I'm not saying AGI has to happen next year. I agree it might take a decade, but that's just not the primary lesson here when we're talking about the end of humanity from superintelligent AI.

**SPEAKER_03** *00:08:39*

And so I am a systems person, meaning I all have been doing for the last 30 years of my life is building computer systems, large distributed systems. This is what I do. And I just know that. Scalar capabilities, a they're not necessarily parametric, so they don't necessarily just go up into the right. And there's so many examples of this and we can talk about that. I know that the universe is this very heavy tailed system and there's no single solution that tends to reign in its complexity.

**SPEAKER_01** *00:09:04*

I think he's going to come back to this point a lot, that the universe is quote-unquote heavy-tailed, like it has a lot of edge cases, or it can't be simulated, or something like that I think is the gist of where he's going. We'll see.

**SPEAKER_03** *00:09:16*

I know that the economics for these things are very, very hard. Like what gets lost in these conversations is AI has been better at humans for a very long time at many things. Handwriting detection, diagnosis for a very long time, game playing for a very long time, mathematics since the creation of the computer. And yet none of these things have resulted in kind of general success. economically viable solutions for everything, just for subsets, right?

**SPEAKER_01** *00:09:47*

Okay, because they didn't know how to speak English. They didn't know how to have a natural conversation. They didn't know how to see, how to process visual input. They didn't know how to generate visual output. These are all barriers that have now come down to the point where it's hard to say what they can't do. So again, in the past, we would always see all these important things that they couldn't do. Today, I'm looking at you, Martin, to tell me what exactly is it that they can't do? What's the last barrier?

**SPEAKER_03** *00:10:12*

And so we can talk about this language. So another way to rephrase what you said about the language stuff is these models are very good at predicting what a mean person would do next. A mean person would do that. So sure. They basically do kernel smoothing over positional embeddings. That's great.

**SPEAKER_01** *00:10:29*

Whoa, whoa, whoa. Who are you calling kernel smoothing?

**SPEAKER_03** *00:10:31*

They basically do kernel smoothing over positional embeddings.

**SPEAKER_01** *00:10:35*

That's not accurate. They're doing a lot more than that. But you know what? When he uses that term kernel smoothing, I recognize that dog whistle, Martin. What you really want to say is the SP word, right? Stochastic parrot. I gotcha. Think about like a racist guy who wants to say the N-word, but he doesn't want to be seen as racist. So he says, hey, look at that urban thug. Say what you want to say, Martine. That that AI is a good-for-nothing stochastic parrot. They basically do kernel smoothing over positional embeddings. He's trying to cloak the slur here, but I'm sorry, that's not what it's doing. It's not kernel smoothing over positional embeddings because when you have the

**SPEAKER_01** *00:11:10*

transformer architecture, you now get something that is qualitatively different. It's nonlinear, which is my same beef of people who try to say, look, it's just linear algebra. Why are you afraid of linear algebra? Well, hold on a second. Once you apply all these layers of the neural network, it's very much not linear. It's a totally different phenomenon, which... as you would expect when you have something that's never been done before, where it's talking English, doing better drawings, better essays than humans could do. Obviously, that's something more than being a stochastic parrot, something more than kernel smoothing over positional embeddings. So I just wanted to point that out because that is actually a low blow that he's leading off with.

**SPEAKER_03** *00:11:45*

Which means if you have a corpus of data, it'll give you the average response, which is great, and it's very useful for a number of things. Does that provide economic utility for a broad range of stuff? I mean, I'll tell you, I look at these companies basically full time and I have for three years, we probably have the largest portfolio of them. And I don't see that yet.

**SPEAKER_01** *00:12:03*

I get the temptation to say it's just the average response, but that's just so not accurate about what it's doing. When you tell it to draw you a picture with like a five sentence description and it draws something plausible, complete with plausible details and okay, there's six fingers on one hand, but it's like an entirely new scene. That's just giving you the average response. What does that even mean? It's frustrating to me because these people who are so smug about writing off what the AI is already doing as if they know what the limitation is, these same people were not saying five years ago, yeah, you're going to get amazing artwork. You're going to put artists out of business.

**SPEAKER_01** *00:12:39*

These people had no predictive power in their mental model. They're just retroactively looking at what the AI can do. and finding a way to dismiss it. They don't have a sound methodology when they're making the claims. They're very much just making it up as they go along. When they make claims like, yeah, it'll just give you the average response, they're actually not self-aware about the limits of their own knowledge and their own insight, which is frustrating.

**SPEAKER_03** *00:13:02*

Now, there are areas where they do work, but it's not that. It's not this kind of general knowledge worker. That's actually not working. And the areas where it is working is stuff like... the marginal cost of content creation goes to zero. So now we have like amazing new content or computers are creating an emotional connection with humans. That's new and that's exciting and that's amazing. But this idea of this general knowledge worker working, I haven't seen it yet and maybe it'll happen, but just like self-driving 20 years ago, like that's just not how the universe tends to play out.

**SPEAKER_01** *00:13:32*

Oh, okay, so the marginal cost of content creation goes to zero and creating an emotional connection with humans is gonna be a solved problem, but the general knowledge worker is the last barrier standing. How are you making this categorization? This is such a retroactive move. You would not have told me this five years ago. You would not have predicted this and you don't understand why it's happening now. Now, what about my own epistemic state? I've never claimed to know the order in which the last pieces of AI are coming. I've always just been saying that the end state is superhuman AI. I can't tell you if the last pieces are going to come in two months or two years or

**SPEAKER_01** *00:14:05*

20 years or maybe even longer. I don't claim to know that. I don't have special predictive power over how fast it's coming. All I can do is observe that all these different obstacles that we used to say would be extremely impressive if they were solved, they're pretty much all in the rearview mirror except these last AGI milestones, to use Martine's terminology, a general knowledge worker. Okay, yeah, we don't have that. That's one of the last things standing, right? I mean, we're already getting medical exams with case studies getting passed better than doctors. I'm not saying I literally want to trust my life to an AI doctor, but we're getting there.

**SPEAKER_01** *00:14:37*

We're getting there. I think we're all confused on why it has the set of abilities that it has. And in fact, researchers are actually discovering that you take the same AI that exists today, and you try different methods of prompting it, and you try chaining together different prompts, and we're still getting surprised at what today's AIs can do. This is very much a situation in flux. We do not deeply understand what's going on in these AIs. It's still very much a black box. And here's Martin with this fake distinction where he's like, Yeah, creativity is automated, of course. Automating human emotion, generating human emotion, of course that's easy. Knowledge work is hard.

**SPEAKER_01** *00:15:10*

It's like, where are you getting this distinction besides just retroactively describing what happens to be the case today? Okay, now Martin is going to explain something that to him is apparently a core belief that drives a lot of his claims about AI. To me, it doesn't really make any sense, but let's listen to how he tells it and see what the crux of my disagreement is.

**SPEAKER_03** *00:15:30*

I don't think people appreciate how heavy-tailed the universe is. I just want to describe this because it just comes up right now and it's going to be so relevant to what we're going to be talking going forward, which is there are many things that systems deal with that are heavy-tailed. What heavy-tailed means is if you draw an occurrence at random, just draw one at random, the chances are is that it's a very rare occurrence. So a very classic case of this is search. And so if you draw a unique search query, say Google at random, the chances are it's pretty unique, actually, even after all of this time. Now, this is unique searches. So if you take all of the searches that go into Google,

**SPEAKER_03** *00:16:07*

say, and then you don't dedupe them, so you can have a lot of repetitive ones, the vast majority of searches are the same. Let's say 90% of them are common. But if you reduce it to just singular intents, so you don't have any duplications, the majority are exceptions. And that's how the universe tends to be. I come from networking. It's a very famously heavy tail to discipline, a lot of things in the tail. So if you're building a general system, the majority of new things it has to do, not things it has to do, the majority of new things it has to do are exceptions. Now, it's very easy to get tripped up in these conversations because the majority of stuff that you're doing is not new.

**SPEAKER_03** *00:16:49*

The majority of stuff you're doing is very common, but anytime you get into new areas, then you have to come up with new stuff.

**SPEAKER_01** *00:16:55*

Okay, so the concept of a heavy tail distribution, that's obviously a coherent concept from statistics. The idea is that if you compare it to a bell curve, like the bell curve of human height, If you imagine skewing it to the right and having more weight on values on the right side of that curve than you would normally get from a bell curve, then you're looking at a heavy tail distribution. For example, if you look at the distribution of income, which is also the example that Nassim Taleb uses in his black swan analyses. If you look at the distribution of income or wealth, you have billionaires, right? So you don't just have everybody clustered around the $100,000 or $1 million range.

**SPEAKER_01** *00:17:33*

You have these billionaires that are off to the right a thousand times higher, and you've got a fat tail connecting the normal people to the billionaires. So that's an example of a heavy-tailed distribution. And I guess the way that Martine would think would be like, hey, if we train AIs to do a lot of analysis on people with average income, it's just not going to learn insights when it encounters a billionaire for the first time. And that's all analyzed on a single dimension, right? Because there's a single quantity of income or wealth. Imagine that there are many dimensions and then you're dealing with heavy tails across this multidimensional space. I think this is what Martin is getting at.

**SPEAKER_01** *00:18:11*

And yeah, that's a coherent concept, right? You can argue this is the problem with AIs is they're just connecting dots that are near the center of the bell curve and they get screwed up when you get a heavy tail. I think that I've paraphrased him accurately. He can correct me if I'm wrong. Now, the problem I see is just like, okay, what's the metric by which you're saying that things have never been seen before or things are part of the heavy tail? Because in the case of Google search, or in the case of prompting ChatGPT, you can give it a query or a prompt that it's never seen before, And in fact, with ChatGPT, presumably if you're writing a two-sentence prompt,

**SPEAKER_01** *00:18:44*

there's going to be so many words in that prompt that it really is the first time that that exact prompt has ever been seen, especially if you consider the preceding conversation, right? So it's a unique input if you consider the context as a whole. So does Martine just automatically grant that ChatGPT is successfully handling heavy tails? No, I don't think he would. I think he would introduce a metric and he would say, sure, that's a novel sequence of tokens, but it's still located close to other token sequences that have been seen before. So on my similarity metric, it's not part of the heavy tail. But that's really where he sneaks in his own arbitrary judgment,

**SPEAKER_01** *00:19:19*

just sneaking in this arbitrary label that he likes, heavy tail versus light tail, as if it applies to the kind of complex jobs that modern AI is doing. labeling ChatGPT as if it's light tail, it's like, come on, I've asked ChatGPT to come up with stuff that seems creative to me. When I asked for a new name for my podcast, it said, the singularity scenario, doomsayer's code, future fallouts, machine mayhem meditations, endgame AI enigmas, intelligence insurrection. So Martine can just dismiss all that stuff of like, well, it's just like taking words and it's like connecting the words and it's like encoding what the words mean. But it's like, from my perspective,

**SPEAKER_01** *00:20:01*

you're clearly just making up rationalizations because you want to put the current level of AI capabilities into some bucket that you want to call light-tailed, but I just don't see it. I don't see how you could have a priori told me what ChatGPT can't do. Could you really have a priori told me? Sure, ChatGPT can suggest new names for your podcast that nobody's ever invented before. That's totally the kind of task that doesn't have a heavy tail. How could you tell me that? I don't get it. What is the metric by which these suggestions are not heavy-tailed? And then Martine might say, well, if you look at the internet's corpus of data, there's so many examples where somebody was trying to name a podcast and there's a

**SPEAKER_01** *00:20:38*

bunch of principles for how to come up with a good name. And there's this idea of which words sound catchy and alliteration and which words sound novel and new. So I get why he might think, hey, it's a type of problem that's already been done. And that's really the crux of the issue is can you really take something the AI did that seems impressive and always just find some other thing that to you seems similar enough that you can then write off the AI as being like, ah, it really just connected these two dots. It really just interpolated this other thing that it found together with what you're saying. And it's a tough question because the thing is, it's a matter of degree.

**SPEAKER_01** *00:21:12*

So yeah, I agree that it probably did use some corpus of naming podcasts or marketing or like all these different related fields. But it's like we didn't know how to make this algorithm to interpolate five or 10 years ago, right? So obviously, it's easy to say that it's trivial now, but people have tried. People have had similarity metrics before. They've had embeddings before. They didn't have the transformer architecture and they weren't able to produce the output black box, these inscrutable matrices, right? That's the new thing here. That's the new insight that's able to make these connections that you're rationalizing away as being like, oh, it's just interpolating.

**SPEAKER_01** *00:21:48*

It's just kernel smoothing, but it's not. It's something that we don't understand. But I agree that you can point to any example and you can say, for me as a human, this feels similar. And AI can only do things that to me feel similar. You can make that argument. But of course, the problem is every time a new AI release comes out, every time a larger model comes out, it somehow seems to stray farther and farther away from what seems like short hops away from its training data. Like, I don't think GPT-2 could have made this hop to name my podcast. GPT-3 probably could have done it. GPT-4 definitely can do it. GPT-5 can probably do much harder problems, right?

**SPEAKER_01** *00:22:26*

And I don't think the Martine worldview saying that AI just interpolates things, I don't think it lets you make any predictions whatsoever in terms of how far away from its training data GPT-5 can hop. That hop distance can surprise us. It can be surprisingly short. It can be surprisingly long. Nobody is prepared to make a prediction. In fact, I don't see Martine on record with a prediction. I would happily make a prediction, except I don't know. I don't claim to know. My prediction is a high uncertainty distribution.

**SPEAKER_03** *00:22:53*

It's like self-driving is a very great case of this. It's like nobody... expected basically a 2D vision problem. Let's be honest, man. Like self-driving is 2D. It's not even 3D. It's like you have streets and you have signs. You don't really worry about the Z dimension really. And yet a hundred billion dollars in a hundred billion of investment. We're almost there, but not in a, in an economically positive way. The reason I want to make this point now is I think so much of these discussions is people, I believe, underestimating how heavy tail the universe is and how hard it is to make progress. And so we should be working as hard to make progress so that we can do stuff like

**SPEAKER_03** *00:23:35*

self-driving and not slow it down because the task is enormously complex.

**SPEAKER_01** *00:23:42*

Okay, I think I get how Martin's argument works. What he's doing is he's observing domains, like the domain of chatbots, the domain of self-driving, and he's observing, hey, there's a few percent of the distribution of inputs where you're not getting a good output. And then he's going from there to his preferred explanation that those outputs that it's failing at, they must be part of the heavy tail. They must be outside of the center of the distribution. They might be inputs that you can't just interpolate your way to solving. And those inputs are so far beyond the reach of what AI can do because AI is just an interpolator and there's some fundamentally different type of intelligence that

**SPEAKER_01** *00:24:22*

you need when you solve those last percent of inputs. Now, of course, he may be right. It may be that when we finally figure out how to make AI that can do the last 0.1% of self-driving or the last 5% of chat GPT queries or however you want to analyze it. It may be that we do it by discovering such a new type of AI. And Martine will have been right of like, aha, yes, this is just a matter of you can't interpolate your way to success. I personally don't see it that way. I don't follow him when he makes the leap toward there's a percentage of inputs that AI can't do to therefore some inputs can't be interpolated. I don't see it that way. I just think that the inputs that it can't do tend to be more like,

**SPEAKER_01** *00:25:01*

okay, it can't reflectively look back and kind of edit its own output. It doesn't do what humans do where it's like they kind of take a first stab at something, think back on how they should change it, take another stab, kind of a loop where you get iteratively closer and closer to the answer. And you can apply a certain robust logic, you know, because applying logic is also another type of interpolation, right? So when a human looks at something and it's like, aha, I made a mistake, there's kind of a logical inconsistency here. That process of a human doing that, you can still describe it as interpolation, right? It's not fundamentally different. I mean, AIs can do logic.

**SPEAKER_01** *00:25:38*

They can reason to a degree, right? They just don't reason in long, robust chains. It's not black and white like AI can reason versus AI can't reason. Most experts agree that there's some amount of reasoning or proto-reasoning going on. So I'm just not seeing the connection between what AIs currently can't do and some fundamental distinction of interpolation versus not. I think that's where Martine goes wrong here.

**SPEAKER_03** *00:26:01*

I always say... That the best systems are closing in on expert performance on routine tasks. And the word routine there definitely is critical because when you get outside of routine tasks, they are not comparable to expert performance.

**SPEAKER_01** *00:26:19*

Yeah, that's a good summary by Nate. That terminology of routine tasks I think is being used synonymously with Martine's terminology of in distribution. And then heavy tailed is just the idea of if you want to be economically valuable, there's always going to be so much that lies outside your distribution and you better get working on it. So the crux of disagreement is going to come down to basically this concept of the threshold of general intelligence, right? This thing that humans have, I mean, the human brain is lots of copy and pasting, right? It's a relatively small amount of genetic information, a small amount of genetic divergence from the apes that is letting us reflect on

**SPEAKER_01** *00:26:54*

new domains, go to space within one or two generations. So this extra module that the human brain has, I don't think that AI is going to be that far away from it. Maybe it needs a new architectural insight, but I think if you take the raw material of this magical high-dimensional interpolation that we've already cracked and you add a little bit of extra secret sauce of being like, oh, here's some extra logic, here's how you can really quickly train yourself on a new domain and start applying the new domain so you don't need a human trainer, whatever extra secret sauce we need to put into that AI, I don't think it's going to take that much secret sauce.

**SPEAKER_01** *00:27:28*

And then suddenly I think you'll be able to break out of a lot of different kinds of routines at once. So if people keep working on the self-driving problem and they keep doing 99.9%, 99.99% of situations, if they keep working on it, eventually there's no way to get 99.9999999% without just having core general intelligence. Because the amount of crazy scenarios you can encounter is actually as crazy as the amount of scenarios you can encounter period because you can just take any situation and embed it as a self-driving car scenario like you can take any kind of crazy celebration that humans are having in the middle of town square where the car is trying to drive and you could be like okay in this

**SPEAKER_01** *00:28:07*

celebration here's how you have to conduct yourself if you're trying to drive through here's like a bunch of rules you have to be respectful you can't make a left turn during this particular celebration Or you could be like, oh, here's a truck that has a bunch of traffic lights on it, but the traffic lights shouldn't count as real traffic lights. The amount of crazy scenarios that you can concoct is unbounded. Or like, okay, this other driver gets out of their car and they're trying to tell you something. You should really listen to what they're saying. Oh, okay, so now you just have to understand what they're saying about the world. And maybe they're arguing with you, but they're wrong, so you have to argue back to them.

**SPEAKER_01** *00:28:40*

So you're never going to fully solve self-driving before your full general intelligence just comes online. which is true about a lot of different problems. Whenever a problem gets complex enough, you're never going to fully solve it without just having general intelligence. So when you point at the problem and you say, hey, this problem has a heavy tail, I don't think that that's as good of an analysis as saying this problem is a Turing complete problem. It's an AI complete problem. It can only be fully solved with general intelligence. I think that's the useful framework here because general intelligence will come. We have it as humans, right? We as humans, even Martine would agree, we don't have a problem with heavy tails, right?

**SPEAKER_01** *00:29:20*

So something has snapped. Something has reached some threshold in the human brain. So why analyze it as heavy tails? I guess that might be an analysis that works when you preassume that AI has to work exactly like today's AIs. I guess if you want to draw a circle around all the things that today's GPT can't do, you can probably come up with a metric where you can accurately say, okay, yeah, it's part of the heavy tail. It's out of distribution. I think you'd largely be accurate. I think you'd be surprised how many times it can surprise you and go into that tail that you kind of made it out to be untouchable. I don't think it's untouchable. I think you're going to get surprised,

**SPEAKER_01** *00:29:55*

but I think that you're making sense when you talk about, okay, today's AIs do better in distribution, right? So we can split the difference. I can say, All right, fine, Martine. You're speaking some sense, right? It's accepted that AIs do better when things look more like their training data. There's some sense in which you're correct, but I also think that you're trapping yourself in this mindset where you're about to be blindsided by reaching the threshold of general intelligence. which is something that happened in human evolution. You would have been blindsided when the ape brain had a few genetic modifications and then you got the human brain. You would not have predicted the human brain, right?

**SPEAKER_01** *00:30:30*

So I'm here trying to tell you, wake up because something analogous to the human brain is coming with minor modifications probably to the AIs that we have today. You need to have a mental model that will not be blindsided when that happens. And of course, what I'm saying is similar to what a lot of experts are telling you, right? I'm just telling you the Jeffrey Hinton position, the Ilya Satskover position. I even think Sam Altman probably agrees with what I'm telling you right now, right? So it's interesting which sides form in different arguments, right? A lot of these people that I mentioned might not be quite as big doomers as I am, especially Sam.

**SPEAKER_01** *00:31:00*

He's more of an optimist, but he would take my side of this argument versus Martine in terms of how close we probably are to AI that's going to solve those heavy tail problems.

**SPEAKER_03** *00:31:12*

So as far as I can tell, what LLMs are doing, and there's actually papers that have shown this pretty concretely, is they take a corpus of data, they create positional embeddings, and they basically average over it. And based on that, they can predict what a human being would do or say, given a certain situation, right? And they do that basically via averaging.

**SPEAKER_01** *00:31:36*

Again, I think you're giving the wrong intuition here. It's true that token embeddings are a linear structure. So your intuition around, yeah, we're going to encode the meaning, we're gonna solve the symbol grounding problem using a high dimensional space. We're going to use similarity metrics in high dimensional space to relate different meanings. Your linear intuitions and the concept of an average, that all makes sense when you're just talking about embeddings. But when you're talking about an LLM that's using the transformer architecture to chew through thousands of tokens and a large prompt and then come up with a response, taking into account all of that different context and combining it in a

**SPEAKER_01** *00:32:17*

combinatorially novel way, Like, okay, I'm not just asking it to come up with a title. I'm asking it to come up with a title for my podcast, which is about people debating doom. And maybe I want it to be silly, right? Like combinatorially adding all these things in, it's more than just finding some point inside of the embedding space. It's more than that. It's, an operation that has a bunch of parameters and context. I mean, it's a black box, frankly, right? I can't really tell you how it works because nobody knows. I can just tell you that there's a bunch of parameters describing this multi-step nonlinear operation. And you're not describing that when you're just hand-waving and saying that it's

**SPEAKER_01** *00:32:54*

averaging and interpolating, right? You're missing a key part of what is actually happening here. And as a result, you're lacking the predictive power. You couldn't have told me in advance if I told you five years ago, hey, you're going to have AI that all it does is average things. All it does is interpolate. Now tell me what it can and can't do. Can it suggest names for my podcast? Can it write a poem that rhymes and is about maritime law but also makes you think of this other historical figure? Can it do that if all it can do is interpolate an average? Tell me, Martine, what does your analysis imply about specific input outputs that AI can do or not.

**SPEAKER_01** *00:33:30*

I don't think that he could have reliably made the connection between his own mental model, ah, yes, it only averages things, and the correct answer of like, why, yes, this is something that AI can do. It can make those kind of crazy novel poems. I don't think the connection is there. I think he's smoothing over a picture retroactively that he can sell. He can sell it to himself, he can sell it to others, but it doesn't logically hold together. He's not accurately describing what AI can currently do and where it might be going soon.

**SPEAKER_03** *00:34:01*

We're nowhere close to understanding what these distributions look like, how heavy tailed they are, and how they can handle that tail.

**SPEAKER_01** *00:34:10*

I agree that there actually is some uncertainty on what's going to happen when we train the next LLMs. How far into the heavy tail are they going to be able to reach? Is scale really all you need? Does a 10x or 100 or 1000x bigger GPT-4 get the job done in terms of cracking into general intelligence, in terms of full self-driving in every situation in terms of taking over the world. And I can't tell you. So I agree with Martine that we're nowhere near understanding what's going on with these distributions. So I guess we can see eye to eye in that sense. The only difference is I see us as being architecturally close or just close in design space to general intelligence and general super intelligence.

**SPEAKER_01** *00:34:51*

Because I think if you crack human level intelligence, you're very likely going to foom into smarter intelligence. I think it's not going to quickly stop at human level. I think we're screwed at that point, right? So I'm not suggesting that scale is all you need necessarily. I think it may or may not be. I think we may try to 1000X GPT-4 and we still get an AI that's having trouble with edge cases. That is very plausible to me. But I think just a few little tweaks, a few other modifications to the architecture that are as insightful as the concept of a transformer, just throw in a couple more concepts and And that's it. And then it's game over. I don't think that we're that many large concepts away from game over, from a super intelligent AI.

**SPEAKER_01** *00:35:31*

And part of the reason I feel that way, I'm estimating that way, is because when you look at the human brain, there weren't that many major architectural modifications between the ape brain and the human brain. And compared to the ape brain, the human brain brain has foamed. The human brain has taken over, has reached the point of no return where no other species can hope to control their niche. No other species can hope to defend their niche in the face of humans. The idea of competition between niches is now completely gone on the current trajectory of humans. Right? So that kind of escape velocity, I think it didn't take that many genetic modifications to go from the ape brain to

**SPEAKER_01** *00:36:08*

the human brain. And I don't think it's going to take that many architectural modifications now that we're at the point of LLMs. Probably not. Maybe it'll take 50 years, right? I just don't see it taking 500 years. I don't see us having that much time. And of course, we may only have like one year. So I guess that's where we disagree in terms of extrapolating what's coming next.

**SPEAKER_03** *00:36:29*

I actually think that's how it's going to play out is right now, anytime we're always at like beginning of what looks like an exponential, but there's actually a sigmoid. And what we think is like a fat head system, but ends a heavy tail system. It always feels like this. Like it feels right now. And everybody's saying all this stuff that they're saying right now. And we're like, it's amazing. You know, everything's going to work out. And then we're going to realize, oh my goodness, the universe is heavy tail. This is really hard. These things are good at 80% of stuff, but the 80% of stuff that it's good at is is not that hard.

**SPEAKER_01** *00:36:56*

And the stuff that I need it to be good at is really hard. I think we've figured out what's going on between Martine and me. Martine looks at problems like self-driving, where there's a few percent of situations that the AI hasn't figured out, and customer service tickets, where sure, we got to 90%, we got to 95%, but that last 5% is just still thorny, still requires a human. Martine's looking at all these domains and he's calling them fat tails, and he's referring to the idea that we haven't solved general intelligence, which lets us solve these fat tails. I'm looking at those same problems and I'm agreeing that like, yes, this is definitely a pattern that you're observing,

**SPEAKER_01** *00:37:31*

right? Like the idea that AI hasn't solved everything perfectly. Like there is definitely a key reason why, and it's the reason that I've been calling lacking general intelligence, right? It's not all the way to general intelligence. And so whenever you have an AI complete domain. Like whenever you have customer service tickets that are able to pull in an arbitrary amount of context of understanding different people or a bunch of different systems without like a clear bound, anytime you have a situation like that, I would frame it as like, okay, yeah, then you need to just use your general intelligence. You need to use intelligence whose domain is over a system as complicated as the universe.

**SPEAKER_01** *00:38:09*

not in terms of understanding every atom in the universe, but in terms of understanding some basic laws, like a little bit about physics and a little bit about human psychology and a little bit about reasoning and making arbitrarily long connections and doing it robustly. I'm just describing what it's like to have general intelligence. And I agree that today's AIs don't fully have it. They're not human-level intelligent. I do think it's worth noting, and I think Martine would agree, that when you look at domains like handwriting recognition or recognizing objects better than humans, I think that it is notable that there are domains where they're pretty much done

**SPEAKER_01** *00:38:43*

solving it, including domains that we used to think was really hard and thorny. So I do think like the only thing that's missing is this very large domain general intelligence, right? That last few percent of things where the only way to solve it is to solve everything in one fell swoop. There's no such thing as being able to master 99.99999% of self-driving situations without also mastering reasoning about the universe as a whole. There's no such thing as being able to solve 99.99% of customer service tickets without also being insightful about the universe as a whole. But here's the thing. The universe as a whole is still a finite problem, right? So it's not like this new, mysterious, different type of problem.

**SPEAKER_01** *00:39:21*

It's just a larger domain. It's still a domain. It's just larger than other domains, but we're getting there, right? The same way that we totally solved board games, at least the popular board games, right? Chess checkers go. The same way we solve those and we're solving video games, like we're going to solve the physical universe. The physical universe is not that hard. So talking about fat tails isn't a convincing reason to tell me that AI is not going to expand into solving problems in the domain of the universe. Like we are getting there. That's where the trend is going. Once you start being able to reason about the universe as a whole robustly, better than humans,

**SPEAKER_01** *00:39:59*

you're not going to be able to be like, hey, look, there's a fat tail here. This is out of distribution. That argument is just not going to reflect what's actually happening. What's actually happening is that the same way that humans think about strategic moves and answers to problems within the universe, the AI will be doing that too. It will now be going toe-to-toe with humans in that particular domain. The same way that it keeps going toe-to-toe with humans in other bigger and bigger domains. And so that's why the current emphasis on the fat tails, that's totally fine for now, right? If you're just investing in companies that are trying to make money in the next

**SPEAKER_01** *00:40:31*

three years, which is his job, right? Although he likes to think that he's investing for 10 plus years, so maybe not. But if you're just looking very short term, sure. But like zoom out and look what's going on here, right? Like you have to talk about general intelligence. You have to look ahead a few years and see where these things are going. Okay, in this next section, I'm not going to play everything that Nathan said, but basically he was coming around to the question of how do you make sense of high-level concepts that exist inside the AI's internal representation?

**SPEAKER_03** *00:40:59*

If you were to train, keep scaling and keep training these models on distributed systems or software or whatever, how do we know that they don't start to learn things that people don't know and truly generalize beyond AI? the training set? Because it does seem like that's happening in some profound way. I think this is a great question. I think maybe this is why I come to this from a different thing. Prior to my PhD, my life was computational physics. I worked at Lawrence Livermore National Lab. I did large physics simulation. I just lived this life. And I think the Occam's razor in all of this is distribution in, distribution out. These things are very good at learning distributions of the training set.

**SPEAKER_03** *00:41:37*

And so this is just into this kind of weird, quirky coincidence of this moment. I actually worked on protein folding at IBM T.G. Watson Research Center in 1999 on the Blue Teen Project. And at that time, there was a belief that we knew enough of the fundamental forces in order to actually, from first principles, calculate protein folding. That was the thesis and that we just didn't have enough compute. And so they actually built a whole computer to do this called Blue Gene. And through corporate machinations that ended up becoming an entirely new computer because they couldn't fund it, it never really happened. But there was the belief that if you had enough compute that you could do protein

**SPEAKER_03** *00:42:19*

folding and a bunch of other stuff. And so I think it's very reasonable. This is a strict Occam's razor that if you have enough compute and you have enough data and you're dealing with an axiomatic system that you can reduce to first principles, then you will learn that distribution and you can use it for predictive stuff. And if you want to call predictive emergent, that's fine. But it's just predictive like anything is predictive. Like I've worked on simulations codes that were predictive. Could I have predicted the yield of a nuclear weapon? No, I could not have predicted that as a human being. Only a computer can. But it's really just understanding first principles to create these things.

**SPEAKER_03** *00:42:55*

I very strongly believe these models are very useful. In science, where you've got fundamental laws of nature that are being learned that can be predictive, I think the models that are good at that is not going to turn around and solve a different problem, most likely, because I think you've probably learned one distribution from one domain, and that's a very useful tool that we should use.

**SPEAKER_01** *00:43:19*

Okay, so what does Albert Einstein's brain do? What does Elon Musk's brain do? They understand some principles, some axioms of how their universe works. They don't know how quarks work, but they know enough building blocks that describe their universe and the people in it and the objects in it. That's all they need to know to treat that as a well-defined challenge. and make powerful predictions about it and take powerful actions in it, that's it. So when you're describing, hey, these systems are possible, why does that not describe the challenge that you give to a human who's super effective in the world? And why does that not describe throwing computation at that problem and beating humans at their own game?

**SPEAKER_01** *00:43:55*

Where's the difference? Where's the distinction? Where's the firewall that AIs aren't going to cross? And you'd probably answer, okay, it has to do with the fat tails. But Where exactly are the fat tails? Because Elon Musk's brain understands enough building blocks that those building blocks can combinatorially combine and handle any situation in Elon Musk's life, right? So where does the AI stop being able to do that? You'd probably be like, ah, well, the AI under the current architecture needs to be fed so much data. But I guess I would point out that the AI is still crawling away from its distribution. Like you can still ask it to combine things in a novel way.

**SPEAKER_01** *00:44:32*

You just can't ask it to do it for 50 steps, right? But it can take a few steps. There's actually a lot of evidence that it can take a few steps. Sometimes you might have to hold its hand. You might have to be like, hey, what if you take this example and make a few modifications to it and then try to make an extra modification? Can you do that? It can to some degree. It's showing a willingness and an ability to crawl away from whatever you think is the center of its distribution of training data. It just starts to get bad at it after a certain amount of steps, right? And that's the whole problem right now is how many more steps of this kind of iteration before it's like,

**SPEAKER_01** *00:45:06*

oh, wait, hey, I'm just generally intelligent. I kind of know how to go back and edit myself when I made a mistake, right? That's what everybody's looking at. That's what everybody's wondering about. That's what humanity as a species is being kept alive by, the fact that we can't do this yet. But anyway, my question to Martine would just be, okay, you agree that computers can kind of master all these different problems that are based on principled systems, lawful systems, predicting what they're going to do. You agree that AIs can do that. So what's so hard about an AI reasoning about the universe? Why is that a fundamentally hard problem compared to other problems that AIs can solve?

**SPEAKER_03** *00:45:44*

Now let's go ahead and move that over to language now. So if my Occam's razor is these things learn structure in a data corpus, it's distribution in, distribution out, that means that they're learning structure of the text corpus that they've been They've been fed and a great example of this. There's a recent paper I saw, I don't know if it got accepted or not. I think it was just on archive, but that showed that if you could G zip a text corpus and the G and the compression was good, then like the accuracy was good, which suggests almost everything you need to know about this, that all it's doing is learning structure in the text.

**SPEAKER_01** *00:46:20*

So I haven't seen the paper he's talking about, but it seems to me like he's really missing the point when he says. Hey look, AI can operate better at things that have small gzips. He's missing the point that we've made a breakthrough in compression. The fact that we have more powerful LLMs means that we're finding deeper structure than ever before in the data we're getting. So we're processing a stream of text and we're mapping it down to like, this describes a world, the world has actors, the world has big chunks, the world has deep connections. And gzip is blind to that structure. So when Martin is saying, hey, look, I read a research paper that says gzip actually describes how the LLM is going to do,

**SPEAKER_01** *00:47:00*

he's missing the breakthrough that happened, that we're actually getting deeper in our ability to compress things, that the amount that we can predict the next token is a whole lot more than just saying, oh, yeah, we stored the gzip of it. No, no, no. We actually stored a deeper generator of the next token. And that's why I don't know if there's a single official contest that can measure this, unfortunately, but that's why if you were to just look apples to apples, how small can you compress text? And, you know, it's called the Hooter Prize when it's done with a relatively small corpus, I think like 100 gigabytes of Wikipedia. I think it's too small to really reflect the progress with AI.

**SPEAKER_01** *00:47:36*

Unfortunately, it's kind of a bad context for our needs. But if you had like a better version of the Hooter Prize, you would just see the Hooter Prize. It's getting one using smaller and smaller data sizes because as we make advancements in intelligence, we're making advancements in compression because we're seeing deeper, right? Intelligence is predictive power, which is compression. There's a deep connection here that it seems like Martine is not acknowledging in this segment of his interview.

**SPEAKER_03** *00:48:01*

There's nothing to do with underlying meaning. It's just structure that's in the text.

**SPEAKER_01** *00:48:05*

It has nothing to do with the underlying meaning. It's just structure within the text. Wait, but sufficiently deep structure is meaning. Like LLMs have already solved what was traditionally called the quote unquote symbol grounding problem. That's been solved. Symbols are able to be grounded. When you embed a token in a high dimensional space, especially with context, that's it. That's the meaning of the token. It's relationship to other symbols. LLMs have pretty much mastered that. Sure, they can't fully reason from those embeddings to output any problem, right? To take in all the context perfectly. I mean, we know they're not generally intelligent yet,

**SPEAKER_01** *00:48:43*

but in terms of knowing what a token really truly means for the purpose of writing essays about it and answering arbitrary prompts, they've got it. They're grounding those symbols. So I'm actually kind of surprised to hear Martine say, There's nothing to do with underlying meaning.

**SPEAKER_03** *00:48:57*

It's just structure that's in the text.

**SPEAKER_01** *00:48:59*

Because you can grant me that the structure that's been learned by today's LLMs actually does map to the meaning of the tokens that they've processed. You can grant me that and still make your argument that they can't reason about long tail situations, right? Those are two totally separate points. So it's interesting to me that Martin is making the separate point of like, no, the structure that it's learned is just structure. It's not meaningful structure. I think he's on very shaky ground there. Like to me, it's obvious that it is meaningful structure.

**SPEAKER_03** *00:49:28*

So you can understand the distribution of text, you can actually spit out text, but this doesn't say anything about learning fundamental principles of the world from which the text is based.

**SPEAKER_01** *00:49:39*

Wow, really doubling down here, you really don't think that the AI is seeing through to some of the depth behind the tokens that are being generated all over the web? Like when it processes this text, you don't think that it's mapping to something deeper that is actually real, is actually meaningful about how that text was generated? For instance, there is a famous example of Yann LeCun going on record saying, I bet an AI can't tell you the answer of what happens when I put a book on a table and then I shake the table or I move the table. I bet the AI won't realize that the book moves with the table. But sure enough, today's LLMs do realize when you ask it.

**SPEAKER_01** *00:50:15*

They do realize that the book moves with the table and you can try to make a bunch of variations of the problem and they'll still reason and give you an English explanation, but of saying, hey, this object, whatever you call the object is on the table and friction will cause it to hold with the table. So unless something unusual is going on, it will end up in the same position. And the amount that you can vary the prompt that you're giving it, you can vary it pretty deeply. Like the only thing that has to stay constant is a mapping to an actual physical model of something on top of something, or at least something like isomorphic to that in a deep way,

**SPEAKER_01** *00:50:50*

right? So I'm not saying you can't trick it no matter how hard you try, But I'm saying you can't trick it in a shallow way, right? It's non-trivial to trick it. So it's going so far beyond statistics. It's going so far beyond being a stochastic parrot. You have to give it credit for something that it's doing where like it actually understands some deep level of meaning. By the way, here's that infamous clip of Yann LeCun that originally went viral when I posted it on Twitter last year. If you're just listening on the podcast audio feed, what happens after Yann LeCun says that GPT-5000 could never solve a simple physics problem is that I type it into GPT-3.5 and it spits out the exactly correct answer.

**SPEAKER_01** *00:51:27*

And then I play the music from Requiem for a Dream to symbolize that he has kind of screwed humanity by not making these obvious predictions correctly.

**SPEAKER_00** *00:51:35*

I don't think we can train a machine to be intelligent purely from text. So for example, I take an object, I put it on the table and I push the table. It's completely obvious to you that the object will be pushed with the table, right? Because it's sitting on it. There's no text in the world, I believe, that explains this. And so if you train a machine as powerful as it could be, you know, your GPT-5000 or whatever it is, it's never going to learn about this. that information is just not present in any text.

**SPEAKER_01** *00:52:26*

Another example, you can ask to draw the situation. You can describe any arbitrary situation in words and then ask it to draw it. How is it mapping from words to an image? The only way to do that is with a deep representation, unless you've seen something very, very similar on the web, right? And that's like a go-to move of like AI skeptics or people who just don't think AI is that impressive. They're all like, ah, it's just repeating back a pattern it's already seen, but it's like... You can vary the input quite a lot, right? And so I guess the crux, it's always going to come down to be like, is it really that similar? Because your concept of similarity is a concept that five years ago,

**SPEAKER_01** *00:53:00*

everybody would have told you it's not that similar because we can't build an AI to do it. So some really deep breakthrough has been made where this level of similarity that you as a human can perceive and seems obvious to you is only obvious to AIs now. Now that they have these giant matrices of meaning and context, suddenly they've figured out what your obvious similarity metric is. That's where we stand today.

**SPEAKER_03** *00:53:24*

And so it almost seems to be that the magic in this sequence of texts is you've got these humans that have spent, say, 3,000 years looking at the universe. And the universe is, again, heavy-tailed, and it's nonlinear, and it's very complex, and it's fractal, and it's self-similar. And these are notoriously complex. complicated systems to simulate. So then the human brain is like, I'm going to abstract this out as a tree, and I'm going to abstract this out as like this concept. And so we're like these machines that take the universe and abstract it into things that are words, but it's a very lossy representation. You can't describe something and get back the universe,

**SPEAKER_03** *00:53:59*

but it turns out because we have those abstractions, they're very predictable. Like we've made the universe more linear. And we've made the universe less heavy-tailed. And we've made the universe less self-similar. And once we've done that, we've added structure that's predictable. So the fact that you can take a corpus of text which a human being has pulled from the universe and then made the universe much simpler and find structure in that is not surprising at all. But to think that somehow then you can go from that to the universe is a step that just simply has not been demonstrated. And actually, it doesn't even stand to reason.

**SPEAKER_01** *00:54:32*

I mean, there's no doubt that when you're ingesting words of text that humans have outputted, you're getting something that's a high information density compared to like a random pixel hitting a camera. If you look at a token of text, the amount of generality you can get, the amount of reasoning power you can get using that token as your starting representation, you've definitely got a head start, right? There's no doubt about that. But that said, we also do have camera systems that go from really messy pixels all the way to a tagging of everything you see in the scene. And that's now become human level and even superhuman level, right? So, okay, maybe it got bootstrapped by human labeling,

**SPEAKER_01** *00:55:14*

but we now have a system that can open its eyes, look out at the world, identify what it's seeing, and now reason about what it's seeing. So where do we go from here, right? This isn't really a new point that he's making right now. It's just entirely the question of like, okay, great. You've now got abstractions over what you're saying. And now it's a question of, can you combine those abstractions robustly, correctly? Can you reason? Can you have general intelligence, right? So we're just back to the original question. I don't get what the new point is besides just pointing out of like, hey, a single token conveys a lot of meaning, right? It's high information compared to a single pixel.

**SPEAKER_01** *00:55:50*

And like, I agree with him on that, But AIs can now generate their own tokens in many contexts too. Like you can ask an AI to output its internal state when it's playing a video game that it's really good at. And like, I'm sure it'll have some information dense tokens there too. Like, so what? Maybe Martine would extend the argument and be like, whenever you think that an AI is reasoning or making inferences or kind of trying to crawl its way outside of its distribution. It's just an illusion where it's just finding some tokens that a human has written, and it's like using those as a crutch, and it's just regurgitating those back out to you. I guess you could try to make an argument like that,

**SPEAKER_01** *00:56:25*

but I guess the reason that argument tends to be weak is just because these people never actually predict or describe what the boundaries are. They just use these hand-wavy terms that are mostly applied retroactively. and then kind of get broken in the next version of AI, right? There's no predictive power telling you what the next AI can't do, or even in some cases, what the current AI can't do, right? So there's been a number of challenges posed where people like Martine with the attitude of like, hey, I know what AIs can't do. They pose a challenge and then the challenge gets broken by current AIs. So they're not even experts in practice on what the current AI can't do.

**SPEAKER_01** *00:56:59*

Most recently, we have the ARC challenge, the abstraction and reasoning challenge by Francois Chalet and Mike Knoop. a really interesting challenge where there's like these visual puzzles that you can encode as tokens. And they're pretty easy for humans and AI struggle with them. But even that challenge, we've been slowly climbing up ever since it was posed 1% at a time, something like 1% every few days, uh, climbing toward a hundred percent, just using current AI models. So nobody in my view is wrapping their head around what current AIs can't do. They're just hand waving. And in this particular case, what Martine is saying of like, yeah, humans have done all the work to generate these tokens.

**SPEAKER_01** *00:57:35*

I consider that a hand wave. Like what's, what exactly is your point about the limitation of the AI?

**SPEAKER_03** *00:57:39*

The fact that you can take a corpus of text which a human being has pulled from the universe and then made the universe much simpler and find structure in that is not surprising at all. But to think that somehow then you can go from that to the universe is a step that like just simply has not been demonstrated. And it actually, it doesn't even stand to reason.

**SPEAKER_01** *00:57:57*

So there's two phases to the process, right? Phase one is you take the messy universe and you output some nice high-level structure like tokens or like three-dimensional vectors, right? Some high-level representation, that's step one. And then step two is you've got this high-level representation in your head and then you understand strategic action plans. Or you can reason or you can reach conclusions. So there's two different steps. It seems like Martine now is focusing on how amazing it is that humans, step one, they took the messy universe and they got these tokens, but we're seeing step one happening. We're seeing AIs take... pixels and output a bunch of objects right or we're seeing them look at a room and

**SPEAKER_01** *00:58:38*

output exactly all the nooks and crannies of every object in the room so i don't see what's the fundamental challenge with step one step one actually seems like you can do it using like system one right you can do it using simpler systems and you can rapidly surpass human abilities during the step one so it seems like all the magic all the secret sauce that we don't know the answer to yet is in the step two part like we don't know how fully general reasoning is going to work right that's still an unsolved problem That's the part that I can see maybe it'll take 50 years if we're unlucky or lucky as I see it. I just don't see why Martina's dwelling on part one of this right now.

**SPEAKER_01** *00:59:13*

Okay, now Nate asked the question that I had about why aren't you granting that the AI is mapping these symbols to structure that's worthy of being called meaning? Like it's correctly associating internal mental models in a way that's corresponding to structures in reality. Like that's basically what meaning is, right? That's symbol grounding.

**SPEAKER_03** *00:59:33*

If I understood you correctly, you're saying like that doesn't mean that they have any understanding of meaning. How would you square that with like a sparse autoencoder or line of research or sort of Golden Gate Claude, if you will? Like they're able to now say, through these sparse encoder sparse autoencoder techniques that they can isolate. I think it's 30 some million different features, each of which is a direction in activation space and then inject those at runtime. Right. And they're starting to create these sort of control mechanisms where it's if they jack up the golden gate bridge feature, then all it wants to talk about is golden gate bridge.

**SPEAKER_03** *01:00:09*

or more practically insert kindness or insert deviousness or whatever. There seems to be some meaning there, right? There's structure. That's very different than meaning. So we're talking about three things. And this is a great conversation because I think it gets to the heart of it. So the universe... is self-similar, it's fractal, meaning no matter what zoom level you look at it, it has the same stochastic properties, right? So like you can spend an entire life studying a cell and a planet, right? That's how much complexity is in the universe.

**SPEAKER_01** *01:00:41*

I'm not sure I understand what Martine is saying here. You can spend your life studying a cell or a planet, yeah, because those have a lot of moving parts and they have a complex interplay. But if you study the laws of physics, the laws of physics actually describe things at a much simpler factored level. So like you can understand all the different rules that govern an electron and then you're done. And yeah, you can start combinatorially putting different electrons in the universe's memory and now you've got a complex system, sure. But writing down all the laws of physics and talking about fundamental interactions is going to be simpler. But I don't know why he's saying self-similar.

**SPEAKER_01** *01:01:18*

I don't know why studying a cell or a planet is self-similar to studying a small number of fundamental particles when you're just doing base-level physics. Or there's also parts of the universe that just don't necessarily have that much detail. Like if you're just studying how to play chess—chess is part of the universe— And the level of detail is constrained. So both the outer walls of the universe, like the fundamental laws of physics, the beginning of everything in that sense, that has a very finite amount of complexity in terms of bits of information. And then you also have regions of the universe that are limited to a finite amount of complexity, like the game of chess played within the physical universe.

**SPEAKER_01** *01:01:59*

You have these different regions with different amounts of complexity, so I just don't know why he's choosing to use the word fractal or the word self-similar. There's a distinction where some parts are simple, and he seems to be neglecting that when he says that the universe is a fractal, but I may be nitpicking.

**SPEAKER_03** *01:02:14*

The universe is heavy-tailed, which means the exception is the norm if you dedupe. And it's nonlinear, which means that you can't computationally predict out too far just because we don't have closed-form solutions for nonlinear stuff, and it's just a very hard computations problem. That's the universe.

**SPEAKER_01** *01:02:31*

Okay, but at least the entropy is low as fuck, right? I mean, don't forget to name that advantage, right? Because most universes that are possible to define have much higher entropy than our universe. They just have much more chaos. They don't factor into these super simple laws, right? And it's these super simple laws. It's this low entropy that lets an ape in the savannah, or an ape in a suburb, look out into the stars and make a ton of correct predictions. I mean, we know the motions of the planets, for God's sakes. That's not something you could know in an arbitrary universe, right? So let's not neglect the advantage of how easy mode this universe is, given its low-ass entropy.

**SPEAKER_03** *01:03:09*

Now, human beings have had to navigate this crazy universe. And so we've created this amazing engine, which is the brain. And it has reduced this universe to concepts and words and stuff that we use and we talk about that kind of makes it a little bit predictable. And so at least you and I can communicate about it. But if I tell you... like this is a tree there's a concept tree in my brain but it's almost an arbitrary distinction that it's a tree i could say talk about branches versus leafs i could talk about networks of trees that's actually one tree like the big aspen grove i could talk about cells of the tree it's like this kind of arbitrarily useful distinction.

**SPEAKER_03** *01:03:46*

So it has some semblance to the real world. But if I say a tree, it's probably not an accurate relative to how the world is. Is it one tree? Is it a family tree? It's just a useful abstraction. So these models will a hundred percent recover the abstractions that we've put in text because the structure is all there. That's not surprising. Like compression would do that. All that's doing is taking advantage of structure and that structure is real. But let's say that it's finding a tree. Does a tree actually map to the universe in a meaningful way?

**SPEAKER_01** *01:04:17*

Wow. Okay. He doesn't seem to be aware that the low entropy of the universe is what gives it joints that you can carve it along. So if you're an AI or an alien looking at planet Earth, looking at the landscape of a forest, you're going to circle the trees. The trees are very clearly the correct factors of that landscape. as opposed to like taking 2.5 trees and drawing a circle around that and splitting the tree down the middle, that is clearly the wrong circle to draw, right? Like you're going to want to put a whole number of trees in the circle that you're drawing when you're just trying to reason about a forest. An alien can spot a tree. It's not a human specific concept.

**SPEAKER_01** *01:04:57*

It's not a culture specific concept. You can see humans from different cultures don't have a problem agreeing on what a tree is. Now, of course, there's edge cases. Is a sufficiently big bush a tree? Blah, blah, blah. Okay, fine. But realistically, in a forest, most trees, we all agree where the tree is. The alien is going to agree. Why? Because all these different properties, like, hey, it has a life cycle, right? It reproduced. It started from a single cell. All of these different properties... they apply to this unit of one tree. And it's the same with a cell, right? Aliens are going to analyze life forms in terms of their cells because cells are a layer of abstraction,

**SPEAKER_01** *01:05:31*

just like a module in software. A cell has an input output, right? The cell wall keeps its contents together. Why would you not draw a circle around a region in space-time where the contents stay together? So my point here is that the universe is low entropy, and as a result, it factors into units that any intelligence is going to recognize, right? I may have never looked in a microscope and seen cells before. I may have never opened a textbook and seen cells before. But the first time you show me, you can be damn sure I'm going to be like, oh, okay, this looks like modular units, right? right, because I've done software engineering, I know what a module is,

**SPEAKER_01** *01:06:05*

I know why abstraction is useful, I know why a black box that has input output guarantees is useful, right? I mean, this is how the universe works in a way that's understandable to intelligence. So to me, it's kind of a red flag that Martin is kind of talking past this whole low entropy module structure, and he's just saying, hey, there's probabilistic long tails. Yeah, okay, but intelligence is sensitive to the low entropy factorable structure of the universe around it. That's the game being played here. That's the nature of cognitive work is to carve reality at its joints, to model reality, to use high-level representations that map to how the universe is simple in those

**SPEAKER_01** *01:06:41*

same ways as your representations are.

**SPEAKER_03** *01:06:44*

It's a human created concept that has some vague semblance to something we all agree on. Unless you're a scientist, then you probably disagree with the common understanding. And oh, by the way, my concept of a tree also includes like a toy and a cartoon picture of a tree, which is entirely different, right? And so text is a way that we as humans represent the world that's very different than the actual universe because we find it useful. There's structure there. And these LLMs are exploiting that structure just like compression would or anything else. And it's very useful for us. But it doesn't necessarily mean that these things can enact on the world, right?

**SPEAKER_03** *01:07:23*

These are very different domains.

**SPEAKER_01** *01:07:25*

If I understand Martine correctly, I think what he's saying is we humans are the ones who originally made the mental connection between different types of tree. Like I, in my mind, have connected the idea of a biological tree with a cartoon tree, with a toy tree, and the LLMs wouldn't be making those kinds of connections by themselves, but they're ingesting tokens that humans like me have been putting out. And that's why they can reason about this stuff, because now it's in their distribution. I think that is a good recap of what Martine is saying about like the different kind of trees, for instance. The problem with that is that I'm here talking with GPT-4,

**SPEAKER_01** *01:08:06*

and it seems to have abstracted the tree concept beyond its distribution. For instance, I just asked it to invent a new type of tree within the domain of music, just to show that it's understood at some deep level what it means to be a tree. And sure enough, it came up with a couple different ideas like the rhythm evolution tree, or the harmonic growth tree. And it's basically saying, hey, when you have a musical composition, the way you have your tonic and like your main harmony, and then it kind of evolves into other harmonies that then branch out into sub harmonies, but then they collapse back into like their parent harmony but it might branch off to another

**SPEAKER_01** *01:08:45*

child harmony i don't know how accurate this is as a matter of musical analysis but as a matter of just understanding what a tree is and what it would mean to have a tree in a different domain and of course this is just one abstract conception of a tree you know root leaves branches but it sure is a popular one The point is it's working with the concept, right? It's applying the concept in a domain where I search Google. Nobody's ever talked about the harmonic growth tree before, right? So it is using a few leaps of reasoning here, right, as far as I can tell. And Martine's point about how like, hey, we humans, we're the token generators. We're the only ones who could ever tell it what's a tree and what's not because

**SPEAKER_01** *01:09:23*

that connection was made in our head. If I understand that that's Martine's point, I don't see that as a robust claim. Maybe that's true about the dumber LLMs, but I think we're just about past that point where you can say that only humans can invent the structure behind these tokens. I think the AI has got a good grasp of the structure of what it means to be a tree at a very high level, such that it can work with that concept as flexibly as many humans can, especially humans with two-digit IQs. Do you really think that a human with a two-digit IQ is going to be... working with the abstract concept of a tree better than the ai just did that proposed the idea of a harmonic growth tree like that seems pretty competent by

**SPEAKER_01** *01:10:06*

human standards so bringing it back to the high level disagreement between me and martin as far as i can tell like i'm just not seeing robust distinctions right it seems like he's throwing out this terminology and acting like It's a useful way to think about AI, but it just seems rough, and it seems like it's not going to hold when the next AI comes, even assuming that it's still holding today. I just don't see the accuracy and robustness of the distinctions he's making.

**SPEAKER_03** *01:10:30*

Yeah, I guess I'm not quite getting the gap. There's so many interesting results to point to recently. Did you see the one about GPT-4 finding and exploiting new zero-day exploits? This was just in the last week or two. And it's increasingly impossible to keep up with everything, so I don't expect you've seen everything. No, that one I have. I think... When you're dealing with this much compute and this much data, I think the human intuition just totally fails. And we as humans are really bad about thinking in distributions anyways. That's not how we think. We kind of assume the world is parametric. And like, by the way, which is why the text that we create is so well structured and we could be

**SPEAKER_03** *01:11:06*

exploited by LLMs. Like you have to navigate this universe. You have to make the simplifying assumptions, which we do.

**SPEAKER_01** *01:11:11*

Again, the key word that's explaining what's going on here is low entropy, right? The reason humans are able to specialize in having low entropy mental representations is because they correspond to low entropy parts of our low entropy universe. Like that's the reason why you can have a cognitive engine. Cognition works in a low entropy universe. That's why the neurons in our head are able to successfully perform cognitive work And that's why AIs are able to perform cognitive work with increasing success on a broader and broader domain, up to and including the physical universe.

**SPEAKER_03** *01:11:42*

And so it's good to actually come up with mental frameworks about how these things work. So I'll tell you a few of mine. The first one of mine is, as far as I can tell, these things are exploiting structure in whatever data that they're reading. And like we've mentioned before, and it's not clear whether that distributions extends beyond that. And if it does, then you're basically back to stimulating the universe, which I've spent a lot of time with. I think that's very tough.

**SPEAKER_01** *01:12:05*

I think this is a key point that Martine is going to be making repeatedly. He hasn't really fleshed it out in this podcast, but I've seen him tweet similar things. So just keep an eye out for the dichotomy. He likes to draw between interpolation within a distribution. and simulation. I think for him, those are kind of two sides of some spectrum. We'll see.

**SPEAKER_03** *01:12:25*

The second one is the actual mechanisms. We're talking about transformers. The actual mechanism is basically kernel smoothing. It's averaging, which means to me is the further you get out to where the data is rare, the greater the inaccuracies come. And that doesn't mean that for systems that you can actually extrapolate from, that you don't get great results. That would be quote unquote out of distribution. It turns out some systems are linear or you have enough data. You can map the distribution. So that one is totally fine.

**SPEAKER_01** *01:12:54*

Yeah. He's really committed to using concepts from statistics and linear analysis to make predictions about AI or rather refuse to make predictions, but make retroactive analysis. He's pretty committed to doing this. And I think he's in for a rude awakening. I mean, my daily experience using chat GPT just doesn't match this idea that it's only picking things within a distribution. I get that it's better when it can find examples that are similar to what I'm asking it, but I'm asking it to do novel things. I'm asking it to process inputs and map them to outputs in a novel way. And I think his mental model, which is very attached to probability, linearity,

**SPEAKER_01** *01:13:33*

He's missing it. He's missing something important, and he's just going to get increasingly blindsided. And once again, he's not making any predictions about what GPT-5 won't be able to do. He's only retrodicting, which is much easier. So I invite him to make predictions since he's so insightful, apparently. about how limited this LLM architecture is, please be my guest, make a prediction. I'll happily take your bet if you put any kind of attractive odds, like if he thinks something is like three to one likely or unlikely, and I have the more like the one to one uncertainty position, something like that, maybe we can set up a bet.

**SPEAKER_03** *01:14:06*

Now, the third one is this in-context learning one. And I think Vishal Misra, who's a professor at Columbia, did the best work on this, where he actually shows that for in-context learning, where you actually put the context in the prompt and you can move the posterior distribution to get interesting results, he mapped it specifically to Bayesian learning. And it's a beautiful paper. I don't know why more people don't read it. So listen, we know that these things can do some basic Bayesian reasoning. And this is where the prompt is basically the new evidence, which changes the posterior function. So you'll get new stuff there. We know that if you average enough stuff,

**SPEAKER_03** *01:14:38*

you'll get new stuff there. It just has to be linearly interpolatable. If it's not linearly interpolatable, you're not going to get new stuff. So none of these things suggest that you're not going to get new stuff. It just puts constraints. We know how Bayesian systems work. We've got 20 years of understanding convergence properties to them. We have a work that's specifically mapped ICL to Bayesian learning. So let's just go ahead and use that corpus of work to understand the properties. It doesn't say it's out of distribution or in distribution. It doesn't say that at all. It just bounds what that means. And then we also know the mechanics of the way transformers works, which is this kernel smooth.

**SPEAKER_03** *01:15:15*

I mean, it's more complex than that. And so that can create new things, but it means there's a linear interpolation.

**SPEAKER_01** *01:15:21*

It's just linear interpolation, but it's Bayesian, and also there's kernel splitting. Yeah, there's a lot of stuff you threw into the mix there, and I don't think that it adds up to somebody who just listens to what you're saying and tries to use that to understand an AI that they haven't seen yet, tries to make predictions into the future. Like, again, send a message like that with that insight that you have here. Send that message, package it up, send it to Martine from five years ago, have Martine from five years ago try to predict what the AIs of 2024 can and can't do, I think that the Martine from five years ago would be stumped because I don't think

**SPEAKER_01** *01:15:54*

that you're making sense when you say descriptions like that. You're just saying descriptions that you can say, look, my description maps to the AI we see today. And people who are already familiar with the AI that we see today can nod along and be like, sure, sounds like you're making sense. But I think that these words are meaningless the way that you're using them. and they have no predictive power. And given the stakes that being stuck in a description like that can blindside you to the emergence of superintelligence that destroys humanity, I would encourage you to try saying a description of AI that actually compiles into something that lets somebody predict something.

**SPEAKER_03** *01:16:27*

I feel like when we have these discussions, it should be a bit more principled as opposed to, I've got this anecdote that seems something's new because nobody says that you're not going to see new stuff. I mean, it's very obviously if you're doing interpolation is new, very obvious if you're doing Bayesian reasoning, like something's going to be new and talk more about the distributions and the theory of why we're doing that. But as far as I can tell, that's totally missing. Nobody's come and said, here's my theory of out of distribution stuff. Here is my thesis for what is going on functionally to create this new data.

**SPEAKER_01** *01:16:59*

Yeah, my thesis is that you've got an architecture with a shitload of parameters. and that architecture is capable of learning any function and principle, and then you get a bunch of data from a low entropy universe, and then you learn a bunch of deep patterns in the data, and then you just truly understand a bunch of concepts from the universe around you. And the last question is, how much can you extend your reasoning robustly so that you have general intelligence? And that part isn't answered yet, but the fact that you can pass the freaking Turing test when you couldn't before, I would call that potentially out of distribution. It certainly wasn't in the distribution that any AI was able to extrapolate before

**SPEAKER_01** *01:17:36*

we had this totally new transformer architecture. So Martin is now trying to shift the burden of proof to the camp that's saying we're getting close to general intelligence. He's saying, why would you think that this can reason outside of distribution? I'm the one with the default hypothesis, which is it's just stuff that we know before. It's like really passing the Turing test is just stuff that we know before? you use the term Bayesian reasoning. That's a very, very powerful term, Bayesian reasoning. I'm guessing that you meant some simplified version of it, like just like a single neuron doing like one layer Bayesian reasoning or something. I don't know what you meant, right?

**SPEAKER_01** *01:18:11*

You're being kind of hand wavy. The thing that is less in doubt is the frontier of applications. We are now at this new frontier of applications, right? What AI is doing with language, with images, right? With being useful as a question answering engine or writing essays to a degree that we've never seen before. This is new stuff. You can't deny that this is new stuff. This is stuff that we used to be confused about building and it's all coming fast. It's all coming from the same architecture. We're running that architecture on a low entropy universe. it's going to keep absorbing stuff, and we just don't know where that leads. Hand-waving and saying, ah,

**SPEAKER_01** *01:18:45*

yes, I understand everything, it's just part of a distribution of stuff, that's not reassuring. Like, you may be right, but it's not like you should be confident in what you're saying here.

**SPEAKER_03** *01:18:55*

And on the other hand, you've got mounting and tons of evidence that map these to existing systems that we know. that people just seem to not want to follow. And I just feel like, listen, humans love to see things in clouds and complex systems. There's so many facets, and they're so complicated, and they're so huge, and they're so ethereal, and then we see things. And we just do this historically. And we've got these kind of amazing compute elements that are huge. and they surprise us and they're amazing, but we can map them to formal systems and we know how they work. And that doesn't mean that they're dangerous or not dangerous. I'm not saying that. I'm just saying that we can actually map them to reasonable systems to have a discussion.

**SPEAKER_03** *01:19:30*

And that just seems to be missing. This conversation is a great example. I'm very happy to map these things to formal systems. We understand and have that discussion, but it's always this kind of anecdotal whack-a-mole instead, which I just don't know how to answer to every instance of what seems like emergent behavior, when of course emergent behavior is expected anyways.

**SPEAKER_01** *01:19:46*

I mean, what I would like to know from you is just be clear about what your boundary is when you talk about being out of distribution. Because my subjective opinion is I get plenty of stuff that's out of distribution. Every time I use ChatGPT, I'm not just looking for stuff that's in distribution. I'm looking to connect things together in a novel way. So you need to be clear. You need to have a criterion for how to distinguish things that are outside versus inside distribution. Like what's your similarity metric? Because the naive metric of just like a new token string, obviously you would agree that things are outside distribution, right? So you need to clarify what your similarity metric is to define what's outside of distribution,

**SPEAKER_01** *01:20:22*

something I asked earlier in the podcast. And then if you can do that, then go ahead and put down a prediction of what GPT-5 definitely can't do because of your insight about it not being able to go outside of distribution. Go ahead and predict what that would mean for GPT-5. I would be very impressed if you did that. Hell, I would update my beliefs. That's what I'm here for. I'm here to learn from your insight. Teach me your insight in the form of a prediction. Let me update on your wisdom. Thanks.

**SPEAKER_03** *01:20:49*

On the sigmoid question, I tend to also agree that It does not seem like there's reason to believe that this is going to be an exponential forever. It does seem like it probably levels off. But then I'm also reminded of the old joke of two guys in the woods and the bear is coming and the one's putting on his shoes and he says, I don't have to outrun the bear, I just have to outrun you. And so I do wonder if we imagine... continuing to scale up as we have been scaling up and there's all these trend lines and x times more compute and however much advantage from algorithmic efficiency or whatever let's imagine we continue to scale up and it's a few more orders of

**SPEAKER_03** *01:21:25*

magnitude and let's say we don't just put in the text but we also put in like this sort of low level solution data and the protein you have the dna data and the protein and the gene expression and we work our way up all these levels of orders of magnitude, and then it's like computer systems, like all the cloud logs from AWS and Google Cloud and all this stuff gets in there and you've got all these different self-similar, but overlapping orders of magnitude of ways of understanding the world. Even if it asymptotes or levels off at some point, I have a hard time imagining that doesn't level off at a higher point than human is able to achieve today. But I feel like you probably see that differently still.

**SPEAKER_03** *01:22:09*

So a lot of this reduces to how you view the universe. If you don't view the universe as fractal self-similar, and if you don't view it as heavy-tailed, and if you don't view it as nonlinear, then you could imagine that. But it is all of those things. We know it is all of those things. And so there's no... distribution of data that we know of that's not the universe that will produce something that's predictive of the universe.

**SPEAKER_01** *01:22:32*

Really? What about a description of Elon Musk's mental model of the universe? If you can operate that, can't you be quite powerful and have quite high predictive power about our universe? Seems like it. And again, the thing that makes this possible is that the universe is low entropy. So looking at Elon Musk's model of the most of what you need to get from looking at the real universe. Now, can you surpass Elon Musk just by having that model? Not necessarily, but this already climbs you up to a human level just for a start, right? So before we even talk about the secret sauce of general intelligence, there's already evidence that you can already suck in a lot of the distribution

**SPEAKER_01** *01:23:12*

that you need to operate in the universe. Even before we get to the essence of general intelligence and what's missing there, the idea that like, oh my God, the universe is so big, how can you ever ingest enough data to be in distribution? I think that a good intuition is look at how little data you need to ingest everything that Elon Musk has ever seen and everything that Elon Musk's genes have ever stored from their evolution. It's just a few megabytes of data for God's sakes, right? So appealing to like the vastness of possible distributions doesn't move me very much when I see how humans barely know anything and it still makes them very powerful.

**SPEAKER_03** *01:23:50*

It's really that simple. That doesn't mean that we can't focus on an area and reproduce that distribution. I could become very good at predicting whatever protein folding. I could get really good at playing chess, but it's distribution in distribution out.

**SPEAKER_01** *01:24:06*

I mean, I don't agree with distribution in, distribution out, right? I think there are reasoning steps being made, and there's a few right now. There's going to be more later as the models get more sophisticated. I guess at this point, I'd be interested to ask Martine, like, okay, so what do you think is going to happen when we tweak the architecture, right? So let's say I even grant you, okay, yeah, the transformer architecture will plateau because it'll always stick relatively close to its distribution in some sense. Let's say I even grant that. I think it would be a pretty wild sense that I don't think you can get as much amazing stuff as we've seen and have that be an accurate description,

**SPEAKER_01** *01:24:40*

but okay, I'm granting it to you, okay? It's staying within its distribution. So what do you think is going to happen next? Do you think maybe somebody will have a way to take a few reasoning steps and get out of distribution that way? Like, you do seem kind of frozen in the status quo. Well, in the beginning of the podcast, Martine referenced the idea that it's always in incremental progress, and it always takes longer than you think. So I guess I'm just curious, like, what timeline are we working with in his mind? Does he think it's going to take this insane amount of time, like 20 years? Or like, is he thinking 100 years like Robin Hanson? I'm just curious where he's going with all this, right?

**SPEAKER_01** *01:25:13*

Because he's dwelling a lot on the limitations that you can argue exist today.

**SPEAKER_03** *01:25:17*

If you notice that ones that like stuff like recursive self-similarity works and control loops work and simulated data works like synthetic data works, there are these axiomatic areas where the axioms like the constraint, the search space, and you're basically converging on search. And you can get very good at those. I can get much better at arithmetic. I can get much better than you at game playing. I can get much better at humans at all of these things, but none of that talks to the fact that can you find the right level of abstraction in a fractal system? And can you tackle a heavy tailed universe where not by occurrence, but by uniqueness, the complexities in the tail.

**SPEAKER_03** *01:26:02*

Even in this discussion, the use cases that you view tend to be these kind of axiomatic, you know, of course we can do full, like we thought in the late 90s we could do protein folding by fully searching the search space. It's just not surprising to me that we can learn distributions and spit them out.

**SPEAKER_01** *01:26:20*

Okay, this seems like an important issue to take up with Martine. When he talks about protein folding being a problem that's obviously just one of distribution, and obviously we're going to make some AI that's going to interpolate the correct prediction of a protein's folding just by looking at other data about protein folding. Like, of course we're going to get there. It's that type of problem. That's quite a distribution with quite a lot of degrees of freedom that we're now treating as like not a big deal, right? I mean, this was an unsolved problem for a very long time. for a good reason. I mean, it's even an NP-complete problem, right? But of course, we're not solving it in the general worst case.

**SPEAKER_01** *01:26:51*

We're using heuristics and it's not always accurate. But point is, protein folding was not a statistical distribution problem, okay? And I know that modern AI approaches use an architecture that you think is heavily statistical distribution-based, but I just don't think that's right. I think you're seeing a new power that's more than just statistics. It's parameterized learning of a nonlinear system, of a system that's incredibly flexible, what it can represent. And it's defying your simple description. I think you're missing something important that's happening and you're brushing it off just because we did it. I mean, you're acting like you predicted it.

**SPEAKER_01** *01:27:25*

Because you were familiar with this problem, I guess it didn't come as a surprise to you when it was solved, but I don't understand why. NP search problems aren't tractable and don't necessarily allow heuristics based on statistical distributions. So I just, I would like to unpack what he's saying here because I think he may just be confusing himself.

**SPEAKER_03** *01:27:45*

I feel that's a very different statement than saying, now we have a model that can navigate the universe in a way that is predictive of all of the complexities of it. Maybe another way to think of this is we've spent 3000 years doing our best and writing it down. And we can create a model that can learn from all of that and do what the mean human being would have done in the last 3000 years. But the problem is the stuff that we're doing tomorrow by uniqueness, a lot of it's going to be new. And that's just how the universe works. And we're going to have to either build a machine that can do that, which we don't know how to do, or we're going to have to do it ourselves and let these machines do the mean task.

**SPEAKER_01** *01:28:23*

But I didn't do anything today that was new, did I? I was just like home all day, took care of my kids, used my computer, recorded this podcast. What am I doing that's new? And why can't I have an AI come and do this? What's the issue? Why are we talking about the full complexity of the universe? Isn't there enough data in the last 3,000 years of what humans have done to let the AI come and take care of my kids and record this podcast? I think Martine is wrong to dwell so much on the idea that the universe is big and has fat tails. I think Martine may not have a healthy respect for search problems if he can see them as being like well-defined. So he sees what ChatGPT can do today and he's like, eh, I have enough data points in that distribution.

**SPEAKER_01** *01:29:06*

It doesn't matter that you're searching this exponentially large combinatorial space of possible essays that you could write me because you've seen other essays. It's like, hello, other essays? You can see a trillion essays and that's a microscopic fraction of the entire space of essays, right? I mean, microscopic is an understatement, right? I think Martine doesn't have a healthy respect for how crazy it is that you can locate an acceptably good essay in that kind of vastly combinatorial space. I think he thinks that's a lot less impressive than to predict how a simulation is going to go down in a heavy tailed universe. Like he has like a higher level of respect for that for some reason.

**SPEAKER_01** *01:29:43*

but I would encourage you to have more respect for searching in well-defined yet exponentially vast spaces. When your search space is exponentially vast, you know, like 10 to the power of a million, much, much larger than the size of the universe, that's your search space, and then you have a mere trillion examples. That's not interpolation, okay? That is true creativity when you can do a search like that on just a trillion examples because finding the answer is highly, highly improbable relative to any kind of naive algorithm. Relative to the best algorithm that humanity could field five years ago, the search base was intractable. Even if you'd given humanity those same trillion examples five years ago,

**SPEAKER_01** *01:30:24*

the search base was intractable. So you're missing an actual achievement of creativity. an artificial intelligence advance that we still don't fully understand because it's achieved not by just multiplying a bunch of matrices, but also by applying non-linearity and also by preserving context using the trick that is transformers and by using billions of parameters that are capable of learning any function. Like there's a lot going on here, right? So you gotta stop dismissing this amazing feat that's happening when ChadGBT spits out an essay, even though it's seen other essays. You gotta stop dismissing that. You gotta stop focusing on the universe. Having fat tails and having the three body problem and chaotic systems, that's not where the action is.

**SPEAKER_01** *01:31:06*

That doesn't explain why AI can't live Liranjabira's life, which takes place mostly at home in a suburb. You're just distracted by the wrong thing.

**SPEAKER_03** *01:31:15*

Do you have an account of or a theory of what it is that you think humans are doing that the models can't do today? I mean, two things. One of them and the most important one is we experience the universe and we abstract it into concepts.

**SPEAKER_01** *01:31:31*

That's very common. Abstracting things into concepts does seem like something that current chatbots can do, but even if they can't, I mean, we've given them tons and tons of concepts, right? So just being able to operate the concepts that we gave them, you would think would make them good at different jobs. I mean, how many jobs require a new concept creation? Is that really the bottleneck displacing people concept creation? I thought it was more like reasoning. So it's interesting that you're going with that as the differentiating quality of humans.

**SPEAKER_03** *01:31:58*

What I would argue is models are very good at taking the output that humans create and being able to reproduce that distribution. They're very good at that. That's not the game. The game is looking at the universe and creating the supervised data. That's the game.

**SPEAKER_01** *01:32:14*

Yeah, that's the game if you're a physicist, maybe. But is that the game if you're a software engineer? You really have to look at the universe. You can't just look at tokens created by humans. It's getting kind of funny how he's so obsessed with the physical universe having like long tail chaotic phenomena while ignoring that other professions may not need to construct their own concepts and tokens, but they certainly need to be creative to find an optimal solution in an exponentially large search space. That's where a lot of cognitive work happens. Okay. So. I definitely recommend reframing intelligence to searching vast combinatorial spaces, even if they don't have fat tails,

**SPEAKER_01** *01:32:50*

as if it matters in an exponentially sized space.

**SPEAKER_03** *01:32:53*

And so I think one model to look at this is, again, human beings have been around, let's say, in a capacity for writing things down for 5,000 years. So you've got humans for 5,000 years that have been looking at the universe and doing this thing that models cannot do, which is making a decision like, that is a rock, and that is a dust, and this is a concept, and this is a relationship, and I'm gonna write it down. And then as a group, we're gonna synthesize these ideas and work at these, and so we've got this kind of, almost kind of platonic representation in our heads of the universe. And that is very structured. So we did all the hard work. That is hard work to take this untamed universe and reduce it into words and concept.

**SPEAKER_03** *01:33:35*

That's hard. No LLM that I know can do that. Not even close. But then once we've done all of that hard work, is it surprising to you that there's structure? We did all this work. Of course there's structure. So you take that structure, you put it into an LLM, it learns the structure, and it can spit it back out. So the very specific thing that these LLMs can't do is look at the universe and recreate this kind of structure.

**SPEAKER_01** *01:33:58*

Okay, how did the human brain figure out that the pixels coming into our eye are often pixels that have bounced off three-dimensional objects? Did we figure that out using our intelligence? No, it's hardwired, right? So the brain already comes factory installed with some firmware, like the idea that three-dimensional solid objects exist in our universe, and light is going to be a surface-level representation of those 3D objects. That's firmware. Animals have the same firmware. We can bootstrap the AI with that firmware. In fact, if you use Oculus or Apple VR, you're getting a construction of your surroundings using a really good AI algorithm in addition to your camera,

**SPEAKER_01** *01:34:33*

right? So that level of... mapping low-level input to high-level concepts, that is clearly a solved problem. And you've got another solved problem that LLMs can do, which is when you describe a scene, you can get out a drawing of that scene. You can talk to ChatGPT and you can say, hey, the furniture is here, the room looks like this, okay, now draw it. Even if you describe it in a very roundabout way, in a very novel way, it's going to draw what you described. It has a mental model. It has a world model. So I don't know what you think is unique to humans on this front. I'm willing to acknowledge that maybe humans are better at it, but don't you think that the AI is nipping at our heels?

**SPEAKER_01** *01:35:12*

Like how much of a lead do you think we have here?

**SPEAKER_03** *01:35:14*

And to be super clear, that structure is not the universe. That's very different. Like a rock is a rock. is an idea in our head. It's not representative of any single thing. Is a grain of sand a rock? I don't know. Is a boulder a rock? I don't know. These are concepts we've created in order to navigate the universe. They're not the universe.

**SPEAKER_01** *01:35:33*

Yeah, but it's the natural way that the universe factors. So aliens would also have that idea of the grain of sand. And it really does only take one universal algorithm, one general intelligence algorithm, to map the visual stimulus of looking at the beach to the 3D model of grains of sand, where you treat an individual grain of sand as a concept in your model, because it's a useful high-level concept to have. And it's not just humans, it's a convergent concept. And yeah, how big does the grain of sand have to be before it becomes a rock? Who knows? But concepts, it's in the nature of concepts to have those kind of fuzzy boundaries. That doesn't change the fact that many grains of sand are just obviously grains of sand and not rocks.

**SPEAKER_01** *01:36:11*

And that's what makes it a useful concept. And aliens would know that too. So human beings take the universe and create the concepts.

**SPEAKER_03** *01:36:17*

And that's structured because we need structure in order to do anything. The LLMs learn that structure. It feels like the only thing that works is basically you can do exhaustive quote-unquote AI, which converges on search to learn distributions, or you do supervised learning, which human beings are doing the hard work, in my opinion, by labeling things and everything else, and then you just learn what the human beings have done. But to take the universe and actually to reign structure and all that complexity, that's what we do. And it would be great if machines can do it. I have never seen any evidence that they can. Yeah, maybe some glimmers of it. That's just not where we are.

**SPEAKER_01** *01:36:53*

I mean, again, a neural network is all about creating higher and higher levels of representation in the different layers of the network, right? I mean, creating concepts is what it's doing. When you put a weight inside of a neural network, that weight is saying when to activate a concept, right? I mean, that's what neural networks do. If you're really impressed by the fact that humans invented rocks, guess what? A visual object recognition AI is training itself to have all these different concepts, and that's how it recognizes things. So it's very much doing the same kind of concept instantiation that the human brain is doing. I don't know why you're picking on this, the example of a human chunking the universe into a rock.

**SPEAKER_01** *01:37:27*

I don't know why you're picking on this as the ability that AIs don't have yet. That doesn't seem to be what's missing right now.

**SPEAKER_03** *01:37:31*

I just want to be super clear because you asked me a very specific question and it would be a very specific answer. Look at the universe and then come up with these concepts that are useful that are not the universe. They're concepts. They're totally separate. Like a rock is not a thing. It's a human concept. But to take the universe and decide something is a rocket, that's actually all of the complexity and all of the energy is that step, which LLMs just don't do.

**SPEAKER_01** *01:37:55*

I mean, the training step of an AI where it processes tokens and tries to predict the next tokens and repeats and trains all the different weights in this huge neural network, that whole training process is designed to encode high-level concepts in those neuron weights. And nobody knows if all of those concepts are similar to what we as humans would have as our concepts. We know for sure that some of them are going to be human-like because, after all, the universe does naturally factor in many ways. But if you look at the more complex abstractions that humans use, nobody knows for sure whether GPT-4 is using the same high-level abstractions, how it does its complex reasoning.

**SPEAKER_01** *01:38:32*

Like when you ask it to write an essay and it just spits out this brilliant essay really quickly, nobody knows if the high-level types of reasoning that are happening within GPT-4 are the same as the ones humans are doing. But the point is, it's doing it. I mean, when we talk about training in AI, we are talking about creating inside the neural network a high-level concept given only low-level tokens as input. Now, of course, you can say the tokens were high-level in the first place, humans thought of the tokens, fine, but the concepts are even higher level than the tokens, right? So when he's saying LLMs can't take the universe and come up with a concept that describes it,

**SPEAKER_01** *01:39:07*

That's literally what it means to train a deep learning algorithm, right? It's to take a low level stimulus and come up with a high level representation that makes sense of it and reflects the underlying low entropy of it. That's the name of the game. That's cognitive work. Humans do it. Evolution did it when it built us. Neural networks do it when they're training. Do they do it at inference time? Maybe not as much. I would argue they still do it. But if you need to think about it this way, just imagine an AI that can do a training run in the course of running itself. If that makes it easier for you to think about the idea that AIs can instantiate new novel concepts,

**SPEAKER_01** *01:39:45*

just imagine it does another training run while it's running.

**SPEAKER_03** *01:39:47*

We know enough about... the natural sciences to build predictive models than we have for a very long time, right? Like, I can simulate a supernova on a computer pretty accurately. I think it's phenomenal that we have an approach to throw a computer at a problem that learning a fundamental law of physics. But again, how is that any different than the fact that we've been modeling physical systems for a very long time, other than the fact that in these cases, it allows us to apply more compute at the problem and we can solve problems that we don't have close form analytics solutions to. It almost feels to me like an extensive of simulation, which would be very different than the claims around general reasoning.

**SPEAKER_03** *01:40:33*

It's literally learning laws of physics, which we've been doing since the beginning of compute, right? The creation of computers was for ballistics. So the reason that we created computers is because ballistics are nonlinear. The trajectory of ballistics are nonlinear. So we had people in rooms that would create logarithm tables by hand. They were called computers. That's where the name came from. ENIAC shows up. ENIAC does it four orders of magnitude. It's about 5,000 times faster than a human being does it. And we have a computer. And this is a perfect example of a nonlinear system, which is a trajectory with gravity. Being done by a computer. Why is this not just a straightforward extension of exactly that?

**SPEAKER_03** *01:41:11*

Like we've been doing for the last 80 years.

**SPEAKER_01** *01:41:13*

So yeah, I've diagnosed Martin's problem, or at least the crux of where he and I disagree. He keeps underestimating what a breakthrough it is when you have a problem in a giant exponential search space, and suddenly you can solve that problem. He's acting like an AI playing Go is just an extension of the ENIAC computer running a brute force search. He's like, oh, look, computers are faster now. It's like, no, when you can play Go, at that point, you're actually getting into creativity. The essence of creativity... is to take an exponentially vast search space that a brute force search can't even begin to search efficiently, can't even begin to find acceptable solutions,

**SPEAKER_01** *01:41:49*

and then to somehow come up with acceptable solutions anyway. To somehow find an ordering in this vastly exponential search space, an ordering where you can pluck something out in the top of your own search ordering, which seems like it should be way far down a naive search ordering. Somehow you've flipped the search ordering, you've narrowed down, you've overcome the a priori improbability of finding a certain satisfactory point in the search base, you've somehow done it, you've beaten the exponentially tiny odds. And there's no way to explain it other than to say there's a bunch of complex algorithms, like there's true artificial intelligence, there's the same kind of tricks that the human brain is doing,

**SPEAKER_01** *01:42:25*

where you're noticing the low entropy of the universe, you realize that the exponential search base has a bunch of deep types of structure, you model the structure, you have interplay between the elements of the structure you have a lot of different context shaping how you navigate the structure i mean we're just talking about the essence of intelligence here he's really just trying to reduce the problem he's trying to write off all the different problems that ai can solve and be like yeah that's just search that's just search it's like no i'm sorry the way that gpt is able to converse with me and build models based on the words I say and create novel constructions,

**SPEAKER_01** *01:42:58*

do a little bit of inference at least using the concepts that it knows, operate high-level concepts, know what I'm talking about when I refer to something obliquely, like understand what I'm even talking about, make sense of it. The way that it's doing all of these things is not an extension of other types of computing algorithms that we've had. It's really a new type of algorithm. Like we have made actual breakthroughs with LLMs. And yes, we're not 100% of the way there. They can't fully reason robustly. I get that something is missing, but he's not putting his finger on it.

**SPEAKER_03** *01:43:26*

Here's my expectation. Tell me if you, maybe we can make a little friendly wager on this. I think that over the next year, we are going to start to see scaled up foundation models for biology that are going to start to understand the super complicated concepts interactions between genes, between proteins in cells, in ways that are inferred from inputs and outputs, learning these higher order concepts in the middle, which we could not simulate because it's computationally just intractable and which we certainly don't have a closed form solution for either. If that does happen, that would seem to constitute to me an instance of

**SPEAKER_03** *01:44:15*

looking at the world, looking at basically raw data of sequences and just laced cells and what proteins are found in them and whatever, and learning meaningful abstractions. And I would expect that we'll start to discover stuff by doing counterfactual experiments on those models. In other words, tweak a thing, see what happens. Find medicines, find disease patterns by make a tweak, see what happens. What if we change this counterfactually and then go validate those things in the wet lab? If we start to see that happening, would that to you represent the phenomenon? I fully expect that. But how does that not constitute looking at the universe and figuring out what's what?

**SPEAKER_01** *01:44:55*

I'm glad Nate is asking Martine to make a prediction because as I said before, I do think that the way he thinks he's explaining things has no predictive power. And I think he's deliberately refusing to make predictions. So let's see if he tries to take his mental model and say, aha, I know what AI can't do. AI can't form a deep understanding of what's going on inside these cells because it doesn't have enough concepts. I wonder if he'll make a prediction of some kind of limitation that AI has where it can never tell us what's going to happen inside these cells because it doesn't have enough deep concepts the way a human scientist would have. So it's blocked on doing human level science.

**SPEAKER_01** *01:45:27*

I wonder if he'll apply his model to make a prediction like that, or if he'll just keep hand waving and refusing to make a prediction. Let's see.

**SPEAKER_03** *01:45:33*

Oh, for sure, for sure. For specialized subdomains, you absolutely can learn distributions. 100%, right? Listen, I've implemented Navier-Stokes fluid dynamics. And this is a turbulent, chaotic system. So we've known how to implement very complex systems with computers. For sure. And especially in very specific domains where we can reduce these things to a few fundamental forces or we can reduce these things to mostly linear systems. Like the previous version of this is just all the computational methods where we would kind of take a problem that we know and we'd actually experimentally determine, like, It says experimentally, we'd say, okay, this material behaves this way under this pressure and this heat and it has these properties.

**SPEAKER_03** *01:46:17*

And we take what we learned experimentally and we'd create these models and they would do pretty good at simulation. And I would say this is a very straightforward extension of that, which is you look at how the world works in a constrained situation. And then you can predict what would happen in the constrained situation. But just like simulations, remember, we could do this with simulation. We've been able to do this for a very long time. Right. So we could experimentally determine like how different materials work and then you can actually simulate a new system based on those. This is how we do most industrial design today anyways. So my question to you is, how is this fundamentally different than that?

**SPEAKER_03** *01:46:54*

or not a natural extension than that, where you're giving it a system, you're learning some fundamental properties, you can do something new, but that doesn't mean that you can disobey the laws of physics in predicting stuff that computers can't predict. It's not obvious to me that it can simulate complex nonlinear systems that are chaotic for long periods of time. I think this is just yet another step on this kind of like we have computers simulate things physical stuff and we're simulating the next thing with the next tool. Does the parallel making make sense?

**SPEAKER_01** *01:47:29*

Let me try to recap what I'm hearing. He's saying, sure, you can build this new type of AI that can analyze a cell and go beyond human scientists and coming up with conclusions like, hey, I think this is what's happening in the cell. I think this drug might work for this reason. Basically surpass human scientists in the domain of coming up with practical solutions to get stuff done inside the cell. but he can write that all off because he's like, look, we have enough equations that describe these low-level phenomena, so it's actually just kind of like running a simulation, and we've had simulations before. This isn't a novel breakthrough in that sense.

**SPEAKER_01** *01:48:01*

After all, I one time worked on a Navier-Stokes system, so a system that would simulate currents in the atmosphere, like how the air flows, And I was able to parallelize that, have a bunch of different chips, and I was able to get a decent approximation of what's happening in the air. So therefore, I'm not going to be impressed when the AI comes up with good answers to what's going to happen in the cell. But wait a minute. He's once again missing a very important concept, the concept that when you want to narrow down an exponential search space that has some kind of deep structure into it, if you can do that successfully, that is true intelligence. There's nothing else to it in terms of observed behavior.

**SPEAKER_01** *01:48:35*

And intelligence is that which can look at a non-trivial exponential search space and then somehow get to that tiny, tiny point in it, which is surprisingly good, that there was no naive way to get there. That's the essence of creativity, the essence of intelligence. And in Martine's mind, that's not really a concept that he's invoking to explain what's going on. It's not really part of his mental model. His mental model is like this dichotomy where... some algorithms create concepts or do whatever secret sauce humans are doing, and then other algorithms merely simulate using concepts we have or merely do statistical interpolation. So he's not really seeing this other thing that I'm seeing,

**SPEAKER_01** *01:49:14*

which is intelligence is somehow modeling an exponential search space and then getting to the good parts. He's not really seeing it that way. But to me, It's very revealing that he's describing the do-cell-science problem as something that's just like doing a computer simulation of Navier-Stokes. It's like, no, that's not what it's doing because that would require too much computation, right? He's not minding the gap. He's not realizing how much computation it would take for his description to be accurate as to what the computer is doing. It's taking a shortcut. It's taking an exponentially powerful shortcut that no human knows how to take. I've just described actual intelligence.

**SPEAKER_01** *01:49:52*

Okay. So I just, I don't get why you won't grant that that's intelligence. Now on the subject of prediction, I guess he actually is predicting that this could happen. This isn't something that's going to surprise him. I thought he was going to be like, oh yeah, sure. AI could never do that. But no, he's going the other way. He's saying AI can do that, but I'm not going to be impressed. So it is still interesting to see where he draws the boundary of what AI can do and what it can't do. If he's just going to answer that, oh yeah, I can do that. I can do that. I can do that. At some point it's like, okay, can it just like, take over the earth, like what's going to stop it?

**SPEAKER_01** *01:50:22*

So now I'm interested to ask him to make a prediction of where he would draw the line. What's the least impressive thing that he thinks that I can't do in the next two years? I would love to know what he thinks that answer is.

**SPEAKER_03** *01:50:31*

Like if you go to like in the 80s and 90s, we would literally empirically test physical matter, we didn't know how the physical matter worked because it's empirically tested. It has this opacity under this heat. It has this tensile strength. We'd use that to build databases of materials, equations of state we call them. This is how they interoperate. We'd use those when we're doing simulations and we'd simulate what happens when a car explodes, what happens if an airplane runs into a building, like all of these things. None of those instances worked. They were simulations and they were very accurate. And none of them came from like first principles. They are all empirically.

**SPEAKER_03** *01:51:08*

But that has its limits because it didn't solve climate prediction past 15 days. It didn't allow us to simulate life. And so to me, this is just computers being attached to another domain, which thank goodness we've come up with a great tool that's going to give us a little bit more insight. but it's a little bit more insight is what it is whoa hold on a second you think

**SPEAKER_01** *01:51:30*

nate's scenario about an ai doing cell science is just a little bit more insight that's all you think it is here's the scenario again scaled up foundation models

**SPEAKER_03** *01:51:38*

for biology that are going to start to understand the super complicated interactions between genes between proteins in cells in ways that are inferred from inputs and outputs.

**SPEAKER_01** *01:51:57*

One of Martin's main points that he keeps repeating is that the universe has heavy tails. You can't just use a computer simulation to predict what the universe is going to do, according to Martin, because it quickly diverges into chaos, into non-linearity, right? That's a major point that he likes to make. And he says the universe is self-similar. It has this fractal structure where there's a surprising amount of detail on every level. He even specifically used the example of a cell.

**SPEAKER_03** *01:52:21*

You can spend an entire life studying a cell in a planet, right? That's how much complexity is in the universe.

**SPEAKER_01** *01:52:26*

And now Nate is asking him the hypothetical of like, hey, what if AI gets really good at predicting what's happening in the cell? Kind of the essence of intelligence, the problem that's supposed to be like the hardest problem that Martine is saying AI doesn't have a handle on. And that's Nate's scenario. So it seems like Martine is flip-flopping and saying, yeah, if AI could pull that off, that would be a little bit more insight compared to what we have today. It's a little bit more insight is what it is. No, it's more than a little bit more insight. That is the exact prediction that's supposed to reveal whether your mental model is useful or not. Like you got to help us make your prediction falsifiable here, right?

**SPEAKER_01** *01:52:56*

So there's a general pattern where Martine is just not drawing the boundary of what he thinks AIs can't do. He's just saying like, yeah, maybe it'll do that and that'll justify my model. Maybe it won't do that and that'll justify my model. I think unfortunately that his MO is to just retroactively justify everything that happens as if it fits his model, but his model is incoherent.

**SPEAKER_03** *01:53:15*

This is why, by the way, we stopped PlayStations from going to the Middle East. It was exactly this. So again, I actually worked in the nuclear weapons program at Livermore. So I was very close to the previous version of these discussions. We're like, oh my goodness, if Saddam Hussein gets PlayStations, he's going to be able to simulate nuclear weapons, right? Like just totally misunderstanding that the ability to simulate something is not some runaway process that's going to allow you to recreate a world or anything like that.

**SPEAKER_01** *01:53:43*

But simulation isn't an accurate description of what's happening in Nate's proposed hypothetical scenario. Nate's scenario is we're going to tell you what happens counterfactually when you do different things to a cell and essentially how to engineer a cell more powerfully than we could ever engineer before. So you're telling me that... upgrading human engineering on a fundamental level better than any human could ever do with their own brain. That's just simulation to you. Simulation normally describes when you have a set of low-level operations and then you just run them with a ton of computing power and then you just see what happens as an output. But that doesn't work for the cell.

**SPEAKER_01** *01:54:17*

You can't use a simulation algorithm to get that many high-level insights about what's happening in a cell because as you yourself say, it's a chaotic phenomenon. That's why we've never had giant clusters that we use to simulate cells and get that many useful results out of. It's just never been a tractable approach because... The cell has too many moving parts that have too many complex relationships, right? So we don't have computers big enough to do actual simulation. It's crazy to me that he is dismissing Nate's scenario as just simulation. It's obviously using shortcuts that no human being understands. It has created its own shortcuts. The shortcuts work by using different levels of understanding that the human brain doesn't have.

**SPEAKER_01** *01:54:55*

it might have a concept, it presumably has concepts in it like protein, organelle, Golgi apparatus, right? Those are the kind of concepts that it probably has something close to when it analyzes a cell because they're so useful to humans and the universe really does kind of carve like that. But inside of these giant neural networks with so many billions of parameters, it's going to have other concepts that you're not going to find in any human textbook that are useful concepts. It's doing a version of science that's a sped up, much more subtle version of what the human brain will ever be able to do. And Martine is looking at this hypothetical scenario that Nate is throwing at him.

**SPEAKER_01** *01:55:29*

And he's just saying, oh, yeah, it's just simulation. I've done simulation before. It's like, how can I give you a more intelligent scenario than doing cell engineering? How is he not seeing this?

**SPEAKER_03** *01:55:39*

It's a very specific tool for a very specific situation. But we were here before when it was 25 years ago.

**SPEAKER_01** *01:55:45*

So in addition to using the word simulation as a way to dismiss this upcoming breakthrough, he also wants to dismiss it as being too specific. Like, oh yeah, cell engineering, that's just too specific. It's like, I often talk about domain expansion, how we're seeing AI be able to surpass humans in optimizing larger and larger domains. Look, when you're getting into cell engineering, a domain that you yourself said is incredibly complex, has incredibly fat tails in the distribution, when you yourself said it's that kind of nightmarish domain and the AI is now crossing it, how many more levels of domain expansion do we have before it's at the whole universe?

**SPEAKER_01** *01:56:22*

Imagine you're sharing the world with an AI that can engineer the crap out of cells to the degree that it can basically make its own bacteria. Like you're not getting any ideas about what this bacteria might do when let loose on the world. That's not troubling to you. It's just a specific domain. It's just cell engineering. It's just like extrapolate a little bit, please.

**SPEAKER_03** *01:56:39*

I'm still a little confused around what would count. What would be the evidence of the fundamental thing that humans can do and have done through our history that the AIs can't do?

**SPEAKER_01** *01:56:49*

Exactly, because I think Martin is starting to contradict himself or kind of show the incoherence of his model and kind of flip-flop on what he says is hard and what he says is easy, specifically when he said, oh yeah, cell engineering, that's no big deal. So I like that Nate is asking him to be like, okay, tell me what's actually hard, right? Like show me the boundaries of what your mental model actually says AIs can't do so that you won't just retroactively say everything counts as what you predicted. So this is a good line of questioning by Nate.

**SPEAKER_03** *01:57:15*

If the fundamental thing that humans can do and have done through our history that the AIs can't do is look at the universe and figure out the right abstractions and come up with the right concepts that compress it in order to make sense of it. And I agree, it's very hard to say what they're doing in the language domain because we already did that work and they're learning it from us. I tried to describe something in the biology domain where it's like, it seems like they're starting to show signs of doing that. And I could believe that they would. And then you sort of agreed, but then now I'm confused as to wouldn't that count as doing that? And then it seemed like the response was,

**SPEAKER_03** *01:57:44*

well, that's just in one domain, but it doesn't seem like there's anything that would prevent it. Certainly there's a huge leap in generality with this latest generation of So I do imagine just shoveling all the modalities into one model. We've already got text, vision, and audio in GPT-4.0. Why not the true GPT-5.0 would be like biology data and weather data and like pictures of deep space and solution simulations and just battery simulations, material science, whatever. Throw that all into one thing. And if it can do that, then it's definitely not going to be constrained by one domain anymore. So I'm still a little lost as to like exactly what the limit that you see is in

**SPEAKER_03** *01:58:23*

terms of why it doesn't become a system that's more powerful than people. I'm so glad you reduced it to this. I think this is great, right? And there's two things. There's this notion that language reasoning is general, which a lot of people believe, but you don't seem to be on that kind of... So let's put that one aside. And you're more on the learning properties and simulating properties of the universe side, which is totally fine. So what I would do is I would just bring you back to everything we've learned about simulation, which is even when you know all of the properties of the system and you can simulate, You just don't have the computational capacity to simulate nonlinear systems.

**SPEAKER_03** *01:58:59*

We don't have the materials or the energy or anything. It's literally like a compute problem. We have code bases that have been around for 20, 30 years that simulate all sorts of crazy stuff. And yet they've got limited utility for exactly this reason. The universe is just so complex that they're useful for a little bit.

**SPEAKER_01** *01:59:19*

Okay, but the scenario Nate gave you was asking about a very high utility scenario. Remember, this is the scenario Nate gave you.

**SPEAKER_03** *01:59:25*

Scaled up foundation models for biology that are going to start to understand the super complicated interactions between genes, between proteins in cells. in ways that are inferred from inputs and outputs.

**SPEAKER_01** *01:59:45*

I described it as cell engineering. Like we can just ask the AI what we want to output out of a cell and it'll tell us how to engineer it and make it happen. That kind of scenario. It sounds like you're dismissing it as like, oh, I don't have to answer about it because it's not going to happen. So let's be specific. What's going to surprise you when it happens? Because that's what Nate was trying to ask you is, would you be surprised when this happens in as little as one year?

**SPEAKER_03** *02:00:05*

If it turns out that these models somehow change that compute trade-off where it can simulate nonlinear systems in ways that traditional stuff can't, I'm 100% with you.

**SPEAKER_01** *02:00:20*

Okay, I'm glad that you're admitting that the scenario Nate proposes is outside of what you predict is allowed to happen. So you're allowing yourself to lose base points when that happens, even though you're being kind of vague. I object to you describing that scenario as requiring simulation. You're making an assumption that a system that can relate inputs to outputs the way Nate describes must be doing simulation. And of course it's impossible to do low level simulation, but you can't just have a few simple building blocks combined to get the simulation you need. So the only way to describe it is deep intelligence, right? It's a multi-layered simulation that requires making inferences.

**SPEAKER_01** *02:00:55*

Like there's not even a compact way for me to explain what's going on, except to say The AI is intelligent and it's using its intelligence to figure out what's going to happen. It's really hard to reduce it beyond an explanation like that. It's a very complex, smart system that Nate is describing if it happens. So don't just call it a simulation. If you see the kind of outputs that Nate is describing, then you're not witnessing a simulation. You're witnessing something fundamentally different.

**SPEAKER_03** *02:01:19*

But that's not what they're doing. What they're doing is they're inferring stuff that we haven't been able to infer by looking at data. That doesn't mean that they can be predictive in a way that kind of disobeys our understanding of compute requirements.

**SPEAKER_01** *02:01:34*

Just to repeat back what Martin is saying, I think he's saying, okay, maybe you can figure out the cells outputs without simulating it, but it's never been done before by humans using the data set we have. So maybe it will never be done, but It will be done. Like Nate's prediction is probably correct that we're going to see AI pulling off these kinds of feats because at the end of the day, despite how complex cells are, they're still very low entropy machines compared to the maximum entropy possible. Cells are low entropy, which is how evolution is able to successfully mutate them and select the next generation of genes to build better cells, there's enough structure that you can understand well enough to just select better

**SPEAKER_01** *02:02:11*

genes and have them predictably perform well in the organism's niche in the next generation. The fact that that process works is already plenty of evidence that the entropy of a cell is still relatively low, And AI, the algorithms we have to learn, parameterize these giant AI models, those algorithms are very good candidates to start making really useful predictions about the cell, even though a human looking at that data is not going to have the right complicated models to give you the same predictions. And even though it's quote unquote out of distribution on whatever kind of distribution of human text on the internet you think it's looking at or whatever

**SPEAKER_01** *02:02:46*

kind of distribution of like other cells doing other stuff, like I don't think you can usefully describe it as like, oh yeah, it's just finding something in a distribution. I think the only way to describe it is it built up a model. All these different concepts that the relationship between these concepts and the structure of those concepts is somehow similar, isomorphic, to the low entropy structure patterns that are happening at very different levels, at high complexity, high interconnectedness, and patterns nonetheless. Low entropy nonetheless, right? It's modeling the universe's low entropy inside of the AI model's low entropy. And again, that's the essence of intelligence, right?

**SPEAKER_01** *02:03:22*

That mirroring process, that multi-level low entropy mirroring process, that's the good stuff, right? It's not everything. It's not reasoning. It's not self-reflection. It's not everything, but it's a lot. And Martine is just not giving it credit for what it is. He keeps using the, you know, he's using his hammer to try to hit the nail. Everything to hit the hammer that he likes to use is it's just a simulation and it's just interpolating. He's missing something very deep and important that's happening.

**SPEAKER_03** *02:03:46*

Let me just give you a specific, so Raleigh-Taylor instability is basically if you have two liquids that are on top of each other with different densities, and that is one Raleigh-Taylor unstable system. And if you perturb it, like you get these kind of like just amazing kind of chaotic turbulent things that happen. We have been looking at this problem for 30 years and we have no idea how to actually predict what will happen. We just know roughly what they will look like, but we don't know like the specifics. And AI systems are way less efficient than an actual code written for simulation. So to think that it can tackle those types of problems, I just don't see any indication.

**SPEAKER_01** *02:04:24*

Okay, so this is the common argument people make where they say, look, the universe is chaotic. All you have to do is take a pendulum, connect another pendulum under it. It's called a double pendulum. Swing the double pendulum and then wait 30 seconds and suddenly the motion of that double pendulum is going to depend on like the exact positions of the air particles all around the room. So even just a little pendulum is a chaotic system or even just three gravitational bodies are a chaotic system. The universe is just so hard to predict. How will AI ever take over the universe when it's so hard to predict? So this is a common type of argument people are making.

**SPEAKER_01** *02:04:55*

Martine is making the same argument using the case of Rayleigh-Taylor instability. Yeah, I agree. If you want to model that exact system, you better have a lot of really precise measurements. You better have a lot of context if you want to model the evolution of the system, and your model is probably going to become inaccurate. But here's the trick. You just wall off the parts of the universe that you can't predict, and what you find left over is a ton of parts that you can predict. So I live in my house. The air is super chaotic. I have no idea where the air particles are going to go. And guess what? I can walk down to the kitchen and get a tasty snack, right?

**SPEAKER_01** *02:05:29*

That's not a problem. And guess what? I can run an online business. I can make money. I can do quite a lot, right? Even though I have no idea what a lot of the universe's chaos is doing. I have no idea what the gravitational interactions between all the objects in my house and all the objects in the solar system are doing. i have no idea how to predict that on a fine-grained level and it doesn't matter because the universe is a combination of parts that you can predict with very high accuracy and then parts that you can't now you might wonder okay in practice which part wins but you just have to look at the human world and the biological world to conclude

**SPEAKER_01** *02:06:01*

Ah, there's plenty that you can predict. Engineering is possible. It's a settled question that you can engineer things. There's no doubt that humans can terraform other planets, that humans can conquer the galaxy the same way that life has conquered Earth, the same way that humans are conquering Earth. There's no doubt that our particular physical universe is a universe in which engineering can succeed over chaos. Now, we're never going to perfectly micromanage the position of every atom. There's always going to be some heat, some waste. In fact, you know, the second law of thermodynamics says there's going to be an increasing amount of heat and waste.

**SPEAKER_01** *02:06:34*

That's fine. There's still plenty of stuff that we can engineer and build. Now, in the case of cell engineering, Martine is basically saying, look, if we can't solve Rayleigh-Taylor interference, how are we ever going to tell you exactly how to engineer the cell to do whatever you want the cell to do? The answer is just, there's plenty that we know about cell engineering. Humans already do some small amount of cell engineering successfully, or like, you know, we give each other medicine, gene therapies are coming out, CRISPR is coming out. So, you know, it's just small, it's hard to deal with, but we're getting there. But the AI, we're predicting that the AI is going to take a big leap because the AI specialty

**SPEAKER_01** *02:07:08*

is modeling a system that has a bunch of low entropy that is understandable, but it's just hard for the human brain to understand because there's degrees, right? A cell just has so many moving parts. There's some chaos in a cell, but there's also a lot of order. The genetic code, the parts of the genetic code that natural selection has decided are worth selecting on and passing on, all of that structure is low entropy. All of that structure is modelable because it works for a reason. Otherwise, natural selection wouldn't bother copying it across the generations. That reason is a reason that's really hard for the brain to model because there's so many dependencies.

**SPEAKER_01** *02:07:42*

The answer to why it works could be like a 50-page explanation, a 50-page proof. with a lot of detail. The human brain is not optimized for that. Natural selection can handle it fine because it uses the physical universe to play it out. But you don't need the whole physical universe to understand what key pieces of the structure, like why it works, right? You don't need the whole universe to understand why engineered systems work as long as those engineered systems are low entropy and they work across contexts. So the same piece of DNA, it can work for your parent and it can work for you and it can work for your child. In that case, it must not be that hard for an AI to understand why that piece of DNA is useful

**SPEAKER_01** *02:08:18*

because there's enough structure to it. There's enough regularity to it. So I think Martin is making a common type of mistake when he brings up chaotic systems like Rayleigh-Taylor interference and he's not looking at how hackable the universe is and how limited the human brain is as an engineer by the fact that our brain is like kind of small. We don't have the billion parameters. We don't have the capacity to just grok an entire cell and be like, okay, I get how the cell works. I get how to engineer the cell. We have very limited working memories. We have limited visual imaginations. We're better than the animals, but we're not that great. And we're about to get surpassed.

**SPEAKER_01** *02:08:53*

Okay, next we're going to hear another one of Martin's mental models about the current generation of AIs.

**SPEAKER_03** *02:08:57*

Now we're in AI where you don't even know what the end state is. You're just like, I have a whole bunch of data and I want you to find patterns in that data, right? That requires even more compute. So it's even less efficient. So it's another modality of compute. It's one we've been refining for a long time, but it doesn't change the nature of computers. There's still systems and there's still computers and they still have the same limitations independent of what distribution that they learn. And so if it turns out that these things can like simulate systems for a period of time longer than normal simulation, then I'm with you. I'm like, this is breaking the laws of physics.

**SPEAKER_03** *02:09:32*

But until then, it feels to me like simulation where you just don't know all of the rules, but it's learning some of the rules.

**SPEAKER_01** *02:09:39*

I disagree with that analysis. I disagree that what AIs are doing is fundamentally inefficient. For instance, when they write an essay, sure, they're using a lot of H100 GPUs for now, but that essay sure does come out fast. And these models sure are getting optimized to be smaller and smaller. At the end of the day, I think the best way to understand the optimization or the compute resources of an ai is to see that it's trending toward the architecture of the human brain human brain runs on 12 watts seems to have a lot in common with the architecture of the new ais we're seeing so i don't really get what he's saying now about this ai being inefficient i don't get what

**SPEAKER_01** *02:10:11*

he's saying now about like oh my god can this say i simulate stuff like i just don't think he's using useful abstractions right now

**SPEAKER_03** *02:10:16*

Yeah, I guess I think about it less in terms of simulation and more in terms of how effective the choice of actions can be at any given time step. Like I'm not simulating the universe. Humanity as a whole is not simulating the universe, but we're all just taking our local conditions and our sort of general sense of our own selves and goals and like trying to do the next step at any given time.

**SPEAKER_01** *02:10:44*

Yes, thank you. The idea of calling AI just simulation or just interpolation is just ignoring this capability that the human brain is doing. I mean, you can claim that the AI is not doing the secret sauce that the human brain is doing, but you at least have to acknowledge there's this big secret sauce that the AI could be doing. If it's not doing it today, it might be doing it soon. You have to at least explain the secret sauce and not just call everything simulation and interpolation.

**SPEAKER_03** *02:11:06*

And it seems like our overall efficacy through our lives is the integral, if you will, over how good our choices are at each given time step. And that doesn't depend on any huge simulation of anything like irreducibly complex. So then if I imagine an AI, it seems within reach to imagine an AI that can do something very similar to what I'm doing, which is have a goal. look at its immediate surroundings, look at what it just did, look at whatever other context it may be given and pick a next action and potentially be better than me at it and potentially quite a bit better. And then that to me seems like enough. If it can do that, then I feel like we're in an unprecedented

**SPEAKER_03** *02:11:48*

environment where we now have fundamentally pretty alien and not super well understood things that can take more effective actions in many given contexts than I could. And then that to me is like where I start to turn the conversation toward what sort of safeguards should we have in place? Just again, because this is, these conversations tend to be so modeled. If that action requires interacting with the physical world, it has to simulate the physical world. It just does, right? Like it has to understand like dynamics and ballistics. It has to understand what happens if someone throws a rock at it or if it's like in water or if the weather's like, I mean,

**SPEAKER_03** *02:12:28*

that's how you navigate the physical. That's really why we created computers, right? It was because these are very hard things to do.

**SPEAKER_01** *02:12:34*

But there's a difference between simulating something and understanding something. When you understand, you just have something isomorphic in your own mental model. You have high-level pieces, and you can operate interactions between those high-level pieces. And what you get is isomorphic, sufficiently isomorphic, to the states you're going to observe in the real world. So you don't have to simulate atoms. You don't have to simulate molecules or even cells to effectively navigate the world. So even using that term simulation is highly misleading. Understanding how to navigate the world does not mean you have to simulate the world. Now, if you want to abuse the terminology and say,

**SPEAKER_01** *02:13:07*

ah, yes, the fact that your brain contains these representations of 3D objects that you're trying to navigate around, that's simulation. Okay, but you're abusing the notation because the dynamics of these high-level objects and your choice of high-level objects, Martin himself said that it's so amazing that humans are able to chunk these objects like rocks and sand and trees. If that's amazing to you, then it's not simulation, right? So why are you saying now that the human's ability to navigate the world requires simulation?

**SPEAKER_03** *02:13:33*

If that action requires interacting with the physical world, it has to simulate the physical world. And then if it's not that, if it's not interacting with the physical world, then it is interacting in this kind of language domain that we've created. And I agree, it'd be very good at some subset of those things. There's zero indication it'd be good at new things. And that's what we're actually very good at. And again, without actually having a model for all of these things that we understand, like the distributions, we understand the mechanisms. I feel like we just use words and the words all make sense, but like complex systems, we never know convergence and divergence.

**SPEAKER_03** *02:14:08*

without actually specifying the system. And I feel like for these conversations, we just don't have a system we talk about. And so it's always, we live in the world of like rectangles and arrows and somebody takes a rectangle and they have an arrow that goes back to the rectangle. They're like, ah, we've got a virtuous cycle without actually specifying that if you have diminishing marginal returns, you don't go anywhere or you're doing the same stuff or whatever. And so I think this is incumbent on all of us to actually understand the systems we're working with and then come up with these basic views and properties to make sure at least we understand what the convergence properties are.

**SPEAKER_03** *02:14:42*

I'm sorry, that was a very muddled thing to say, but I feel that until we talk about specifics, it's very hard to make concrete statements in this.

**SPEAKER_01** *02:14:48*

Yeah, I also find that too muddled to respond to, so let's move on.

**SPEAKER_03** *02:14:51*

Let's change gears, because I think this probably certainly gives everybody enough to get at least a good intuition for our relative philosophies on this. So what do you think we should do right now in practical terms to regulate AI, if anything? The regulation one is sticky for, to me, for two reasons. The first one is we don't even have a definition of AI.

**SPEAKER_01** *02:15:16*

Okay. Feel free to use my definition systems that can map inputs to outputs better than humans and broad domains.

**SPEAKER_03** *02:15:22*

And so I think it reduces to regulating software. And then for that, I would say we've been regulating software for a very long time and there's a broad, robust discourse around that. And I think we should make whatever conversations we have part of that broader discussion.

**SPEAKER_01** *02:15:38*

No, most pieces of software like Microsoft Word, Google Chrome, these are pieces of software that you can look at their domain and you're like, okay, it compiles this code, right? It parses HTML, it parses JavaScript, it does word processing of arbitrary docx files. Those domains are much narrower than the universe. And yeah, it's going to get a little bit fuzzy when you're talking about like, okay, this system helps you do a medical diagnosis. Can it help you engineer a medicine? That seems pretty broad. It's going to get fuzzy, but at least we know where it's black and white and where it's fuzzy. And then we can spend more effort on the parts that are fuzzy.

**SPEAKER_01** *02:16:08*

But like, that's the name of the game, right? I mean, that's just how regulation goes. To just use AI synonymously with software, you're just ignoring the important thing happening around you, right? It's almost like a head in the sand approach.

**SPEAKER_03** *02:16:20*

I don't know what the distinction between AI and software is. I really don't. I have seen the definition used in these regulations. It's so broad that really could include all non-trivial software. And I don't say this to be a polemic. And I don't say this to be difficult. I'm saying this very clearly. They literally say a system that can, whatever, navigate and change a virtual or physical system. I mean, these are so broad, right? So we're really talking about software. That's what we're really talking about. We have... what, 70 years of history regulating software in many domains. And I think that regulation is very important. I'm not a libertarian.

**SPEAKER_03** *02:16:57*

I'm a lifelong liberal, like a very moderate person. I'm just saying this discourse has been around for a very long time and we should continue. And if there's an area that software is being pushed an area that we need to have some sort of protections, we should add them to it. Right. But that's a very different statement than a saying AI somehow paradigmatically different. There's just like literally zero indication that it is. And then try to somehow regulate a computer science premise, like regulating a database.

**SPEAKER_01** *02:17:25*

I mean, maybe there's some similarities to software, but it's ridiculous to me to say that there's zero indication that AI is different. I mean, if you have a virtual girlfriend who starts manipulating people, isn't that different? If you have a super intelligent virus that takes the entire world a week of lost productivity to clean out, isn't that different? And yeah, that hasn't quite happened yet. I mean, the girlfriends are getting scary, but the virus hasn't quite happened yet, not that I know of. But isn't that something that we should get ready to regulate? Like, what do you mean that there's no difference, right? It does seem like there's something new brewing here.

**SPEAKER_01** *02:17:55*

Not to mention what I'm worried about, which is a permanently uncontrollable super intelligent AI, where in that case, regulating a punishment is useless. You just have to regulate the prevention of it ever being created in the first place.

**SPEAKER_03** *02:18:07*

I guess to venture a distinction or what makes the technology paradigm shift. I would probably zero in on the fact that they are trained, not engineered, and that maybe a better thing even than that would be that the creators of the models generally don't know what they're going to be able to do. and even at deployment time, don't have a very robust account of what the capabilities of the systems are. You could point to things in the past and be like, oh, you didn't expect this out of whatever, but this does seem to be qualitatively different that they just train, train, train, train, train a long time, you know, Especially if you look at base models, right?

**SPEAKER_03** *02:18:51*

Base models are totally unpredictable and nobody really knows. I think one of the reasons that people are putting so much resource into post-training is to try to get control and it's only sort of working.

**SPEAKER_01** *02:19:02*

Yeah, that's another great distinction you could use. If you really don't know what's AI and what's other software, you can definitely throw in that criterion of like, does it get trained and then not give you an account of all its different capabilities? If so, then it's potentially dangerous AI. That's a nice distinction.

**SPEAKER_03** *02:19:16*

Yeah. So this is the thing is when you're talking to a internet guy and a distributed systems guy, it's just like none of the systems that we worked on, we understood the implications of. Think about the internet. Like every sociopath becomes your next door neighbor. What does that even mean? What does it mean to put kids on the internet? What does it mean to have your business on the internet? What does it mean to put critical infrastructure in the internet? There is no model for how any of this behaves. There is no way to make computer systems provably correct.

**SPEAKER_01** *02:19:46*

So it's often a good approach when you have a new technology to be like, ah, crap, all these different things can go wrong. But let's just take it step by step. Let's move forward. Let's deal with the consequences. Let's iterate. So I'm all for that approach. I mean, normally I'm a techno-optimist. Look, when it comes to VR, go hog wild. Make a bunch of VR worlds. If there's problems with some of them, recall them. Punish the people who made them. That's fine. That's a typical technology. The internet was, I guess, a little bit more dangerous than VR in the ways that Martine is describing. Fine. Of course, the disanalogy here is that experts are warning,

**SPEAKER_01** *02:20:17*

not all but many of them, experts are warning that you might have an uncontrollable extinction scenario in the near term. So that is qualitatively different. You're not going to find a large fraction of serious experts warning that the internet is going to cause human extinction within a couple decades. So I don't know what to say. That breaks your analogy. When that's the downside that we're dealing with, potential imminent human extinction, that some people like me think has a very high probability, like 50%. Jeff Hinton, his personal probability, he said, was more than 50%. To be precise, he updated it down to 10 to 20% because he said a lot of his friends are saying 10

**SPEAKER_01** *02:20:54*

to 20% or lower, and he wanted to update down to be with his friends. But He said that he independently assessed the risk as being more than 50%. So when you have a situation like that, bringing out your analogies of how some people had some worries about the internet and we managed to overcome those worries, it's just not analogous, right? It's almost like, why are you even bringing that up?

**SPEAKER_03** *02:21:13*

We weren't putting compute limits on databases. And we weren't regulating computer science primitives. And we weren't inhibiting innovation of startups. And that's what we're doing now. And that is a paradigm shift. And that is a doctrine shift. And it's really scary.

**SPEAKER_01** *02:21:28*

I agree. It's a paradigm shift. It's a scary scenario. I agree with that. I mean, if the government's coming down on regulation, I mean, the government sucks in many ways, right? It's not necessarily staffed with all competent people. Absolutely. I hear you. It sucks. It's scary. It's a paradigm shift. Of course, we have to deal with the issue that experts are warning about near-term human extinction. So I get that Martin's position is like, well, there's a very low risk of near-term human extinction. So I agree with him that if you accept the premise that there's a very, very low risk of imminent human extinction, then these regulations are so crazy. What are you so happy to regulate everything?

**SPEAKER_01** *02:22:02*

Everything's fine. Like, I agree. But if he grants my premise that there's a near-term human extinction risk, a high one, if you grant my premise, then you got to do something, right? You got to prevent some hacker in a basement from taking the latest llama model that's on the verge of super intelligence, pushing it all the way over and losing control. and then goodbye for humanity forever. You have to do something. So at this point, the argument is getting less interesting to me because when you live in a rental model like Martins, where there's just a low risk of extinction, then I agree regulation is bad, right? We don't disagree about that stuff. The crux of our disagreement, I don't think is...

**SPEAKER_01** *02:22:37*

on the topic of regulation i think the crux of our disagreement is just are we doomed because if we are i like to think that martine would then be on the same page as me being like okay let's do something about the possibility of being imminently doomed and that's why my whole podcast is called doom debates because i think that if we can get on the same page about doom then a lot of other things are going to fall into place right to me it's a little ridiculous to have a policy discussion with somebody who doesn't realize that we're very likely doomed Okay, so I'm not going to play you the last third of Martine's podcast with Nate, because that whole section is operating under the premise that like,

**SPEAKER_01** *02:23:12*

yeah, we're not imminently doomed. So let's just talk about good ideas for regulation. And when you pre-assume that we're not imminently doomed, that there's no large human extinction threat, at that point, I actually think Martine makes reasonable arguments. I don't really have a major crux between his worldview and my worldview. after conditioning on the assumption that we're not doomed. So if you go and listen to that discussion, I'm actually sympathetic to a lot of Martine's points. And I think it's a high quality discussion. It's just not interesting to me because I don't think that we live in a world where we're not doomed, right? So it's just like talking in fantasy land, but they're perfectly fine points.

**SPEAKER_01** *02:23:45*

Like the points make sense if we're just talking about regulating VR or regulating the next social network or hell, even regulating crypto, you know, go wild. I don't care that much. The only other content I want to show you from Martine is the back and forth that we've had on Twitter. There's a Twitter thread from July 27th where Martine tweeted, LLMs don't reason. They're a reason cache with fuzzy matching. The extent they generalize is a function of how prior reasoning applies to future knowledge and configurations of the universe. I suspect the answer to that is not very much. And then a follow-up tweet by Martin, he says, Game playing in an axiomatic system like Go can be exhaustively searched with more compute.

**SPEAKER_01** *02:24:28*

Clearly some problems fit in that domain, e.g. protein folding where there is a relatively constrained set of solutions or maybe even code, but it's not at all clear this generalizes broadly. So I didn't really get why he thinks there's a dichotomy between playing in an axiomatic system and playing in a non-axiomatic system. I think he's barking up the wrong tree. I think he's looking for a distinction that's going to explain what AIs can't do, and he's just going to be wrong about that distinction. So I replied to him. This is what I wrote. When you say can be exhaustively searched with more compute, do you mean orders of magnitude more compute than could ever be physically realizable?

**SPEAKER_01** *02:25:07*

Because that's trivially true about every problem we know how to recognize solutions to. So my point was basically like, if you can win at chess, if you can win at Go, you're already not exhaustively searching. You're already doing something smarter. You're doing the essence of intelligence to some degree. The essence of intelligence is to search an exponential space in a way that a brute search could never begin to search, but your search can somehow prioritize some really good candidate options within that space. Somehow, right? The algorithm may vary. You look at what it's doing, you look at the input-output relationship, and that's sufficient for you to conclude there must be intelligence here.

**SPEAKER_01** *02:25:43*

So even a black box is something that you can look at and you can conclude that it's intelligent. And the axiomness of the system, the fact that chess has rules or Go has rules or Starcraft has rules or driving on the road has rules, it doesn't really matter. It's just that mapping from inputs to... candidate outputs located within a giant exponential space. That is the essence of intelligence. So again, this is why I'm just confused why Martine thinks he's really onto something with like axiomatic rules. When I asked him about why he's so fixated on the game Go having axiomatic rules, he replied, basically, it converges to simulation, which we understand the bounds of very well.

**SPEAKER_01** *02:26:21*

And I replied, I don't understand the distinction, e.g. is reasoning about Conway's Game of Life on the exhaustively searchable side of your distinction. Why or why not? The reason I ask that is because I see Conway's Game of Life as a perfect intermediate between the dichotomy that he's trying to set up. He's trying to set up a dichotomy where on one side you have things like the game of Go, and on the other side you have things like the physical universe, which he thinks you can't axiomatize the rules of, which I'm not even sure that's true. I think it's probably false. But in his mind, you know, we don't understand string theory yet, so you can't axiomatize the rules of the universe,

**SPEAKER_01** *02:26:52*

and that's what makes life in the universe hard, I guess, according to Martine. I'm not sure. But anyway, the reason I threw out the Game of Life is because the Game of Life is It does have axioms, right? It does have very simple rules. We can describe exactly how it evolves, and yet it's chaotic, it's Turing complete, so you can't really make predictions about it, you can't really solve problems about it in the general case, or there's arbitrarily hard problems within the Game of Life universe. So that's why I asked him to analyze Conway's Game of Life, and his response is this. Conway's Game of Life is an entirely different class. There's no end state.

**SPEAKER_01** *02:27:23*

So there's a new distinction, no end state. Put it this way, initial conditions described axiomatically, e.g. positions on a chessboard, plus fixed rules for evolving state, e.g. chess moves, plus well-defined end state, game won or lost, equals search. contrasted to initial conditions described via physical phenomena, e.g. a car, plus physical laws for evolving state, e.g. materials, fluid dynamics, heat transfer, chemical reaction, plus end state described over physical phenomena, does the car catch fire, equals simulation. We have 50 plus years of computer science that has tackled both of these domains, and we very well understand the bounds, compute requirements,

**SPEAKER_01** *02:28:04*

etc. So very interesting. He's just doubling down on this distinction. Now he's calling it search versus simulation. That doesn't seem to map really nicely to what he was saying in our podcast. I felt like the distinction he made in the podcast with Nate was more like there's simulation, but on the other side, it's not search. It's like interpolating patterns, right? I felt like that was the distinction he was emphasizing during the podcast. But now it seems like he's making a distinction between search and simulation, which I frankly don't understand. I feel like it's a very fuzzy distinction. So I followed up on Twitter. I wrote, How about the problem of design a region of size n by n in life,

**SPEAKER_01** *02:28:40*

neighboring a randomly initialized region, and at time step 10 trillion, have over G gliders gliding? I'm asking this test case because I'm still not clear on why your distinction is meaningful. And he says, which distinction between rules and physical rules based in physical. And I said, you just defined a particular distinction, right? I think you would term it search versus simulation. It just doesn't seem like it has any fundamental distinctions to me, which is why I'm trying to understand how the seemingly hybrid example game of life gets analyzed by you. And he replied. Well, for one, we don't know all the laws of physics, which is why nearly all simulation relies empirical equations of state.

**SPEAKER_01** *02:29:18*

Further, for all practical purposes, physics is non-discrete. With cellular automata, we know all the rules. Game of Life is a cellular automaton. He's saying because we define them and we have full understanding of the state. And then I'm answering... If I understand correctly, your claim is that we can classify problems into two buckets and AI is stuck only being able to do problems in the first bucket, right? The one that he called search in this thread. And your answer to my latest question is to add rules to your distinction so that my problem, the end by end gliders problem goes into your easier bucket. So that was where I left it and he didn't reply.

**SPEAKER_01** *02:29:52*

So I don't know exactly where he's going with this, but honestly, I think it's the same situation that we're seeing with Martine in Nate's podcast, where He has a distinction. He has a background working on simulations. He thinks he's constraining today's AIs to fit into buckets that he's familiar with, but he's missing this important abstraction of the essence of intelligence being somehow taking shortcuts in an exponential output space, right? He doesn't seem to focus much on that mental model. He doesn't seem to focus much on the idea of an agent in a low entropy universe making a multi-level low entropy model of that universe and then engineering it.

**SPEAKER_01** *02:30:28*

He never talks about that, which to me, that is what's going on. You're missing what's going on with AI. And at least, if you don't think that that's what's going on in AI, at least that's how you need to talk about what's going on in the human brain. And then you need to answer the question of, well, why isn't AI catching up to the human brain if that's what's going on in the human brain? So I never see Martin talk about that. He left the Twitter thread at that point, so I don't have anything else to report to you there. I'll just to close it out, I'll just play one more quote from the last half of his podcast with Nate. I didn't play the last part of the podcast because it's so much about policy in a

**SPEAKER_01** *02:30:59*

world where we're not doomed. But let me just play this one little bit where Martine kind of gives a closing statement about simulation.

**SPEAKER_03** *02:31:05*

I literally think this whole problem comes down to simulation. And maybe it's just because my simulation background, like the only way to simulate the universe is to be the universe. Like it literally comes down to the universe is a big computer that's simulating itself.

**SPEAKER_01** *02:31:18*

And I'll reiterate my response, which is that he's talking past what AI is, what intelligence is. He's just pointing to one particular type of limit, one particular type of ceiling. Yes, you can't use finite resources to model arbitrary chaos. That's true. Complexity theory also tells us that you can't use finite resources to crack any type of encryption or to solve arbitrary problems that can be stated in a relatively compact form. Like I can give you a traveling salesman problem or an NP complete problem, various types of problem where I can write down a problem that looks easy enough and there's just no way to solve it in the length of time that you have in the universe,

**SPEAKER_01** *02:31:57*

right? So there's all these ceilings that tell us what we can't do. That's great. But now let's look at reality. You have these agents called humans. They engineer stuff in the world. They transform the whole world to their liking. We're about to have AIs. They're also going to have this amazing superpower called engineering, called intelligence. And the fact that this universe has these limits, the fact that complexity theory has these limits, the fact that the speed of light is a limit, great. We're entering a universe that has all these high ceilings. That's great. It's not going to affect what we actually come and do, how we're actually going to take over the universe.

**SPEAKER_01** *02:32:30*

So it's mind-blowing to me that he thinks that he's explaining what's going to happen with AI when he's just obsessed with fat tails in simulations of low-level physical systems. That's just not how intelligent agents go and take over the universe, go and engineer, build what they want to build. So I encourage him to just look at the relevant thing you need to look at if you want to have a hope of staying alive, having utility in the hierarchies of concepts that are self-trained, right? LLMs are self-trained on low-level inputs to create high-level concepts to a degree that, as Jeffrey Hampton says, it's already beyond humanity's ability to do that. So they're already doing it in a more subtle way.

**SPEAKER_01** *02:33:12*

They might prove themselves, as Nathan says. We might have biological engineering systems that surpass the best human scientists and the best human engineers. And from there, we might finally get to general intelligence, where they connect everything together, they reason robustly, they plan toward goals, Which is the funny thing, by the way, is normally in all my podcasts, I'm always talking about goal optimization. I'm always talking about utility functions and optimizing the universe. But Martine got off the doom train at such an early stop, the stop that you basically can't do engineering at a superhuman level because of this idea of fat tails. And this idea of like, oh, everything has to be in distribution.

**SPEAKER_01** *02:33:47*

He got off at such an early stop that I never even got around to talking about instrumental convergence, taking over the universe. I just had to spend the whole podcast just explaining what it looks like when you have an intelligence, explaining what it looks like when the human brain is doing what appears to be the impossible from the perspective of like other animals or for the perspective of a naive analyst, the human brain appears to be doing the impossible. So I'm just explaining, I'm giving them the tools to analyze the phenomenon that you're seeing inside of your head. And it also helps you analyze the phenomenon that you're seeing inside of AIs.

**SPEAKER_01** *02:34:17*

These are the tools you need if you want to extrapolate successfully into what's going to happen. And I'll also reiterate my point that his own model is rather vague and refuses to make predictions. And the one time that he had an opportunity to make a prediction about what AI potentially can't do, maybe AI can't engineer biology as well as humans, he actually said, oh yeah, that would just be a specific problem. So he kind of dismissed the one impressive thing that Nate brought up as like not even being that impressive. So I encourage him to reflect on the quality of his own epistemics of whether he's even saying something meaningful or whether he just likes talking about a certain thing.

**SPEAKER_01** *02:34:52*

He just likes talking about the universe. He likes talking about fat tails and simulation, and he just keeps going back to those because those are topics that he's familiar with, but he's getting blindsided. He's just missing the actual phenomena that are happening around him. And of course, those phenomena have huge implications. Now, that said, to say something nice, I think that he's giving a perfectly capable analysis of the economics of AI in like the next two years. And if you want to go listen to that part of the podcast, that's like the last half that I didn't really excerpt many clips from. So overall... I think he's a smart guy. He's making many capable points.

**SPEAKER_01** *02:35:26*

I just have to highlight the part that I disagree with, which is like, hey, you have an intelligence. You don't know what the boundaries actually are. You're about to get surprised, and you should be humble about that. You shouldn't think that you understand because of these two hammers that you have, the hammer of distributions and the hammer of simulation. You really got to update your understanding of what's going on because you're not being accurate. Okay, that's all I got with Martine. Stay tuned for more episodes where I go and review other people saying stuff on other podcasts. You might call it a takedown episode. Of course, Martine, if you want to come on the podcast and debate me, I'm game anytime.

**SPEAKER_01** *02:36:00*

I think it would be a productive discussion. I wouldn't throw any gotchas at you. It would be a high-quality discussion. We can get a moderator if you want. And then one more thing, Martine is pretty closely associated with Marc Andreessen, who I've written about on Twitter in the past. So at some point, I'll be doing a Marc Andreessen review episode where I go through all the stuff that he said on podcasts and what I think about that. Spoiler alert, I'm going to strongly disagree in many ways. Okay, that's it for today. I think this is the longest episode so far, so let me know in the comments, is this a good length? What do you think? I always love the feedback.

**SPEAKER_01** *02:36:34*

I find it very motivating, so keep it coming. And of course, if you're watching this on YouTube, smack that like button. If you're listening to this in your podcast player, leave a review. go to youtube.com slash at sign doom debates, subscribe to my channel, go to doom debates.com, subscribe to my sub stack, go to x.com slash Leron, subscribe to me on Twitter. You got a lot of homework. Okay. And Hey, how about this? Tell a friend, huh? Huh? It's a good idea. All right. That'll be all for today. And I'll see you back here for the next episode of doom debates.

Source: https://lironshapira.substack.com/p/liron-reacts-to-martin-casados-ai#transcript
