# Summary

Roko Mijic 认为训练 AI 守信并不难，更担心各方在竞赛中为抢占先机而放弃安全措施。他相信即使没有 AI，现有文明也可能衰退。Liron 追问文明变迁能否等同于人类灭绝，以及测试中的诚实能否延续到部署之后。两人还借罗科的蛇怪讨论承诺与自我修改。

Source: https://lironshapira.substack.com/p/alignment-is-easy-and-rokos-basilisk#transcript


---

# Alignment is EASY and Roko's Basilisk is GOOD?!

Doom Debates · 2025-03-17

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:00*

okay rocko we gotta talk about the basilisk oh god yeah you don't want people being held for ransom by this logically possible ai that's not even causally connected to them but it can still threaten them anyway like that is potentially a potent force

**SPEAKER_02** *00:00:16*

i'm not worried about the the bad version of the basilisk i actually think you can make a good version and the good version wins

**SPEAKER_03** *00:00:22*

I don't even think we're going to get super intelligent AI to listen to what we want to do. I think it'll just trick us and cheat on our tests and then go do what it wants to do.

**SPEAKER_02** *00:00:31*

Kukoski is wrong about alignment. Alignment is going to be very easy. The fact that machine learning works at all tells you that when you use these optimization algorithms, they tend to find a sort of non-perverse instantiation. I'm Rocco Mijic and you're watching Doom Debates.

**SPEAKER_03** *00:00:55*

Welcome to Dune Debates. You may have heard of my guest today. His name's Rocco Miich. Rocco has been an active member of the LessWrong and the AI safety community since 2008. Same as me, actually. And we've met each other a few times at these old LessWrong meetups 17 years ago. Rocco is best known for Rocco's Basilisk, a thought experiment he posted on LessWrong that made Eliezer Yudkowsky freak out. And Rocco, I think the Basilisk was 2008 or 2009. Do you remember?

**SPEAKER_02** *00:01:27*

Yeah, I believe it was online.

**SPEAKER_03** *00:01:29*

Okay, so I specifically remember knowing you even before the Basilisk. I know Rocco pre-Basilisk, so I could be one of his true friends. I'm not just clinging on to him because of his Basilisk fame.

**SPEAKER_02** *00:01:44*

A true OG.

**SPEAKER_03** *00:01:45*

Yeah, exactly. And when I say basilisk fame, you know, there's a famous story now that Elon Musk discussed Rocco's basilisk with Grimes when they met, and that was like how they were flirting. So a real butterfly effect starting from Rocco's post on Less Wrong here.

**SPEAKER_02** *00:02:00*

Yes, indeed.

**SPEAKER_03** *00:02:02*

Going back to Rocco's intro here, he has a master's in mathematics from Cambridge and a master's in computer science from Edinburgh. He's worked in teaching, machine learning, and blockchain wealth management. And he's currently running a startup creating novel AI governance mechanisms. Rocco, welcome to the show.

**SPEAKER_02** *00:02:21*

Thank you, Leron. Great. It's a pleasure to be here.

**SPEAKER_03** *00:02:24*

It's great to be chatting with you again. You know, time really flies. 17 years. Hmm. Yeah, let's go back all the way to the beginning. How did you get into rationality and less wrong in AI?

**SPEAKER_02** *00:02:36*

Well, so I was studying at Cambridge doing a maths degree. I was interested in things like category theory, higher categories, you know, top-off theory, all sorts of crazy parts of mathematics. And I got into Michael Elismov's blog via, I think, a link from John Baez. Um, and then Michael Inisimov linked to overcoming bias, um, and that got me interested in Yudkowsky's posts and artificial intelligence. I relatively quickly realized that all of the stuff that I was doing in mathematics and theoretical physics and all these cool things, quantum mechanics, all this stuff is probably not going to matter very much because at some point in the 21st century,

**SPEAKER_02** *00:03:14*

we're going to develop artificial intelligence. Now, remember, this was back in 2006 or something, so it wasn't clear when it was going to happen. But I knew that probably at some point in the 21st century it was going to happen. And so we'd get more leverage by just sort of getting to AI quicker and in a more controlled way than by doing pretty much any other academic endeavours. So I realised that pretty much everything else in academia was a waste of time. The only thing that really mattered was AI. And so that got me interested in AI, and then you'd closely got me interested in alignment and you know, the rest is sort of history.

**SPEAKER_03** *00:03:45*

That was definitely one of the key insights that the less wrong community had, like as far back as 2008 or in Eliezer's case, you know, 2000, 2003. We were already on the same page. I got in around 2007. We were already on the same page of like, hey, a revolution's coming. Maybe it'll take 50 or 100 years, but this is going to upend the last million years. I think this is the most important thing, even if it doesn't quite happen in our lifetimes. And then from our position in 2025, it looks like it's happening in our lifetimes. almost certainly exactly but back in 2008 society was totally like yeah ai what's ai where you know where computers are just dumb right and i was telling people back

**SPEAKER_03** *00:04:26*

then i i was i was trying to use the analogy of like listen you think computers are dumb because it's as if your whole life when you want to read books you'd go to the library and it would only be the children's section so you'd be like books are so stupid they just have like these pictures they're made out of cardboard and i'm like yeah you've only gone to the children's section of the library There exist books out there in book space that are very profound and very adult. You just haven't seen them yet. Right. Right. And that's what I was telling people about algorithms. Right. I was like, listen, there's going to be an AI algorithm. OK, it's just going to be a matter of time until we create it.

**SPEAKER_02** *00:04:55*

Yeah, yeah, yeah. Yeah. No, and it is happening. And in fact, I think there are going to be multiple different paradigms for AI. We're just in the first one, which is basically language modeling.

**SPEAKER_03** *00:05:06*

Right, right, right. Yeah. And then, you know, maybe we shouldn't even call it the first one, right? Because there have been pretty impressive results. I mean, you know, we had like text to speech even before this.

**SPEAKER_02** *00:05:15*

Yeah, right. There were other paradigms. They were much less powerful, though. Yeah. Language modeling has been a huge unlock. And the AI community has sort of been talking for maybe, you know, ever since like, I don't know, the 1980s or something, people in the AI community were saying, look, AI is basically a common sense, complete problem. None of our, we've started all of this AI stuff in, you know, small worlds, chess AI, checkers, that kind of thing. We started planning, we started all of this stuff, but it doesn't work because any problem that you want to tackle in the real world requires common sense understanding and common sense is this massive block

**SPEAKER_02** *00:05:51*

of concrete knowledge about the world. And if you don't have that massive block of concrete knowledge about the world, none of these algorithms actually do anything, right? Because the world is this vast state space, nobody can even enumerate it. And so all these algorithms are just completely inapplicable. And LLMs have basically unlocked common sense. And so now you have things like the reinforcement learning, chain of thought, logical reasoning, these things, planning, all of these things are going to start to come into play now that we've unlocked common sense. So I think what's basically happening is, you know, language models are really just a machine learning model.

**SPEAKER_02** *00:06:26*

It happens to be a neural network-based one, but I think that's really very important. They're a machine learning model that has a lot of parameters, right? Far more parameters than any machine learning model that anyone had used prior to, you know, about 2010 or something. And this big parameter model just reproduces our common sense knowledge about the world, plus a bunch of specialist knowledge as well. Not all of it, but a bunch of it.

**SPEAKER_03** *00:06:51*

This idea of embedding common sense into the AI, it was something that people used to not even dare to try because it just seemed

**SPEAKER_02** *00:06:58*

way too hard. Well, people did try. You know the psych project?

**SPEAKER_03** *00:07:02*

Yeah, I was going to mention that, right? That was like the one famous project that explicitly was like, you know what? We're going to spend a lot of person hours just typing a bunch of common sense facts until we've loaded this giant corpus of common sense.

**SPEAKER_02** *00:07:14*

They had the right idea, but they didn't have the right execution. They didn't have the right implementation. No matter how much money you pour into Psyche, it won't work. But it's the right idea. The common sense really was the blocker.

**SPEAKER_03** *00:07:26*

That's a good point. They were half right in the sense that you really do want AI to know all these different facts. And there's no shortcut to really just loading a bunch of different facts somehow. But the problem with Psyche, which I think Eliezer put his finger on really accurately, is the way the humans were loading in the knowledge. They just weren't actually putting in... They weren't actually representing relationships between concepts good enough, right? They were doing this kind of like skeleton, like just too impoverished representation, which you can't blame them for. I mean, who would have thought that the real representation was just like you need a really

**SPEAKER_03** *00:08:02*

high dimensional space and you need the relationships to be really fuzzy and... and you know there's like this angle of two vectors in like a hundred thousand dimensions right like who would have thought that you had to represent like that

**SPEAKER_02** *00:08:12*

there were people there were people who were who were pushing in that direction as well with like fuzzy logic and stuff the problem was that was wrong as well right uh no matter how much effort you put into fuzzy logic there's no way it would work and all of these things were also doomed because they were just too small i mean they knew that you needed a lot of facts but like you know if you look at the number of parameters in psych versus the number of parameters in gpt4 it's like gpt4 is like you know like hundreds of billions of parameters and psych is like, you know, probably like a couple of million parameters ultimately want to compress it down. So they were like,

**SPEAKER_02** *00:08:45*

you know, a couple of hundred thousand times too small and there was no way they could scale up to building in that much knowledge. So AI was actually contingent on the internet. There's no way AI would have worked ever without the internet. Right. We needed the internet to sort of distribute out the task of programming all of this specific knowledge and language and digitizing it and indexing it and stuff like that. We needed to do that before we could build AI. So basically the whole AI field up until, you know, about the year 2005 or something was actually completely futile because it was impossible what they were trying to do.

**SPEAKER_03** *00:09:17*

I think you made an interesting point that when you look at Psyche, it claims to have knowledge about all of these different things, but the amount of bits of information that the programmers gave it, it's not enough information to actually understand these concepts. It turns out that they need to be fleshed out more. And as we know now, embedding it in this high dimensional space by giving it all this context, or just like keep reading more tokens, keep tweaking the relationship between the different concepts. It's just, it turned out to be much richer and much more bits per concept than what Psyche was ever achieving.

**SPEAKER_02** *00:09:48*

yeah yeah also i think you know logic is is the wrong it turns out that that sort of logic is attractive to humans because we like logic but logic is just not a very good language for describing uh reality uh because ultimately the concepts in reality are emergent fuzzy um you know the the rules that that um the rules that sort of really are useful in describing reality are not like logical rules. They're not rules that are valid 100% of the time that you can perform infinitely long chains of inference with perfect fidelity. They're kind of like rules of thumb you know well usually this is this and then if it's not this it's this and so on so logic is a bad language for recording that so these early ai

**SPEAKER_02** *00:10:34*

projects had the wrong language uh they had the wrong paradigm they're also too small and they weren't empirical enough so when um when you have these people programming a bunch of facts into psych um there was no like score that you could see how well they did Whereas when you have a language model, it basically has the perplexity score. So it's like, you know, look, we just treat language models as a pure machine learning problem. We take all of the written documents the humanities ever produced, and we just try and predict the next token. And then that has an empirical... that has an empirical score of like, well, how well did your model actually do?

**SPEAKER_02** *00:11:11*

And that was a huge unlock because now you can have multiple teams competing with an objective success criteria of whose model is better, right? So instead of modeling reality, and I spent quite a long time at Edinburgh thinking about how do you actually model reality? And I concluded, I was going to do a PhD there, but I canceled it because I concluded that you couldn't do it with logic, right? So I left Edinburgh, I left Albert Bundy's group because I said, what you're trying to do, is it possible? Right. Um, but, but you actually can with language modeling, right? Because you have this, like you have your perplexity suite. You have like, how much can you compress, uh, human knowledge?

**SPEAKER_02** *00:11:47*

And, and the person who actually got that right was basically Schmidt-Huber and Hutter in that group. And, you know, I actually had an offer to go and do a PhD with Schmidt-Huber, which I rejected. not because I didn't like him or I didn't like his work, but because I was a bit worried about the risks. I was like, well, if this guy's actually right, um, and he produces something like AI Xi or something, it's actually going to kill us. Right. I was like, if you actually made AI Xi, which is his, well, it's, you know, Schmidt, Huber, Hutter, that, that kind of group, you know, their sort of attempt at a formal, you know, a formal specification for super intelligence.

**SPEAKER_02** *00:12:20*

If you actually built that, it would, it would almost certainly kill us. Right. It would be lethal. Uh, because we don't have, we don't really have a way of controlling that. So I was like, look, I should go into singularity of the students instead, or it's now MIRI. Maybe that turned out for your mistake. Maybe not. I don't know. You know, it is what it is. But at that point, I was like, well, you know, I don't think the existing logic-based approach is going to work. I wasn't particularly sold on neural networks. at that point in time because I wasn't really, because if you look back at that point in time, they didn't really have an answer as to how they were going to get neural networks

**SPEAKER_02** *00:12:54*

to build a world model. But in the end, they didn't. We didn't build a world model. We built a language model. And now we have these LLMs that have a hallucination problem because they never built a world model. But it turns out that just modeling language is much easier to incrementally make progress on. And then by the time you've really modeled language very well, you probably actually have a pretty good world model And, you know, it does turn out that modern LLMs have decent world models because when you try to model language, because language is trying to model the world, when you model something that's modeling the world, the simplest model of that contains a model of the world,

**SPEAKER_02** *00:13:32*

right? And so that's how they did it.

**SPEAKER_03** *00:13:35*

Yeah, I think that's a good summary of the last 20 years and how consensus has evolved in terms of what we can do to make computers smart. And of course, we haven't fully cracked the whole problem, but we sure have some next things to try that may work, such as throwing more scale at the problem, right?

**SPEAKER_02** *00:13:52*

Well, I wouldn't even describe it as one problem, right? I mean, perhaps, you know, the idea of thinking that there is a sort of platonic perfect intelligence out there, and it's our job to just, like, write the perfect algorithm for it. You know, this is sort of like AI sci-type thinking, but I don't think it's going to work like that. I think in reality it's going to be messy. You know, there are going to be increasingly accurate models of the world, yes. But, you know, there is probably not going to be any one perfect model. There is probably just going to be a series of trade-offs you have to make. And when you look at human beings, that's what you find.

**SPEAKER_02** *00:14:31*

There are some people who are very good doctors, some people who are very good mathematicians. But if you're a really good mathematician, really, really good... That doesn't necessarily make you particularly successful in life, right? A lot of them are actually kind of failures in life because just digging very deep into mathematics doesn't, it turns out, really help very much with predicting the real world or, you know, optimizing against the real world. So I think AI is probably going to be like this, right? There'll be this core of common sense, of natural language, of, you know, known expertise, the kind of stuff that you find on Google and Wikipedia and in scientific papers

**SPEAKER_02** *00:15:05*

and books and stuff like that. And so every AI will have that, right? Then I think beyond that, they're going to specialize. I don't think that superintelligence is a thing.

**SPEAKER_03** *00:15:15*

Okay, well, let's get to the meat of the discussion here. How would you summarize your position on the future of AI and X risk? And how does that differ from kind of the less wrong Eliezer Yudkowsky canon?

**SPEAKER_02** *00:15:29*

Well, basically, I think Yudkowsky is wrong about alignment, right? So Yudkowsky... made a big deal about the singularity being a thing and the possibility that it might not go very well for us. And I think he was right about that. But then he made the additional point that the reason that it wouldn't go well for us is because we wouldn't be able to align the AIs. And that I think is not true. I think, I think, so I think there are risks, but I don't really think misalignment is a particularly big risk. At least it's not a big risk if if companies are able to spend an appropriate amount of resources on it, which is some significant, you know, small integer fraction of the amount they spend on capabilities,

**SPEAKER_02** *00:16:09*

right? So if you spend, if you really do spend 20% of what you're spending on capabilities on alignment, I don't think alignment will be a problem. Now, if you only spend 0.01% and maybe there are some Nash Equilibria where that's what happens, then maybe you will have a misalignment problem. Just like with any kind of machine, if you spend literally almost nothing at all on safety, you might get a dangerous machine out the other end. But I don't think that happens by default.

**SPEAKER_03** *00:16:38*

Okay. And just to help me flesh out your position and put it in perspective in the landscape of other people's positions, would you say it's similar to Andrew Critch, who was a guest on the show a couple months ago?

**SPEAKER_02** *00:16:51*

Well, why don't you outline his position? Because I don't know what his position is.

**SPEAKER_03** *00:16:54*

Well, the thing I remember about Critch's position that sounds very similar to yours is he also thinks that we're going to solve alignable AI where you can tell AI what to do and it'll actually understand you and do it. He just thinks we're doomed anyway. Yeah, right.

**SPEAKER_02** *00:17:09*

I would agree. Yeah.

**SPEAKER_03** *00:17:11*

Okay, so yeah, so I think that's a very core tenet of Gritch's position. It sounds like you're on the same page as Gritch. Alias Ryudkowski is still on the page, which I have to agree with him still, which is like, I don't even think we're going to get super intelligent AI to listen to what we want to do. I think it'll just trick us and cheat on our tests and then go do what it wants to do, which is some sharded, fragmentary version of what we wanted it to do. But it's very perverse. The classic example is like, We wanted it to help us be happy, but it just goes off and makes a bunch of molecular smiley faces because it didn't really understand the assignment.

**SPEAKER_03** *00:17:46*

It did understand the assignment, but its actual reinforcement function, it's fully aware that what it's being reinforced to do is actually screwing us. And it knows that. And it knows how to calm us down while it screws us, but it's just been programmed to screw us. So it screws us. That's kind of how I see the word.

**SPEAKER_02** *00:18:03*

I don't think that's going to happen. The reason I don't think that's going to happen is because everyone is going to be using RL. We are currently at the point where everyone is incorporating RL into their LLMs. RL based on chain of thought, that kind of thing. And, you know, like in the early stages, right, there is going to be a market incentive to get RL to be more faithful because unfaithful optimizers are going to be bad, right? It's a broken tool, right? It's like a knife that has a sharp handle that cuts the customers. Even if you could maybe market the sharp, you know, the knife with the handle that cuts, you can market it and lie to people and all of this stuff.

**SPEAKER_02** *00:18:44*

It's just going to be simple to make a knife that works. And when you look at most products, you know, typically they sort of work. Now, there are exceptions to this. You have things like lead gasoline and you have plenty of products where, in fact, the manufacturer does end up shipping something defective, right? But I think for something this important, there is going to be a science of, you know, faithful RL that's mostly going to solve this problem. And, you know, I had some... Twitter discussions of how you might do that. It might be something like GANs, for example, where you train a separate network that's going to detect deception, and you incorporate that into the gradient descent of the actual RL agent itself.

**SPEAKER_02** *00:19:28*

And you have supervised learning, so you have a list of examples of where it could lie to you, it could be deceptively aligned. And you train a detector that detects deception at the same time as you train the system to give you better results. So as the system sort of tries to cheat, it trains the detector to be better at detecting cheating at the same time, just the way a GAN, which is a generative adversarial network, trains the generator and the discriminator at the same time. So there are going to be technical solutions that are going to fix this. And I think the market is probably at a point right now where companies are going to seriously think about tackling that.

**SPEAKER_02** *00:20:08*

And it's going to be empirical. You're going to need, you know, the idea that I just sketched and it doesn't work, right? Like whether GANs work or not is kind of, you know, it's empirical, right? You try it. Sometimes it does. Sometimes it doesn't. Sometimes they're unstable. A lot of this stuff is very empirical. You need to invest a lot of resources to know what the answer is. And I think the market is sort of at the point where it's probably about to do that. And I think we probably will get... faithful, you know, a science of faithful RL. And we'll get that before we get superintelligence, because we don't have superintelligence yet. We do have RL.

**SPEAKER_02** *00:20:41*

And, you know, we're starting to see these kind of misaligned RL systems in the wild, or at least in sort of experiments causing problems. And some people are claiming that they are actually in the wild now. They're sort of like sycophants and stuff like that. So I think basically the sort of RL related problems will get fixed by normal commercial incentives. So I don't think that's going to be the problem.

**SPEAKER_03** *00:21:07*

All right. I want to push back on that, but let me just finish fleshing out your whole worldview here. Okay. So you think AI is alignable, but you're still concerned about X risk just by having a bunch of different alignable AI. So let me just level set here. Okay. Are you ready for the big question? All right. Here it comes. Rocco Miich, what is your PDOOM?

**SPEAKER_02** *00:21:34*

Well, I'd say it's about negative 60%. Negative 60%? Because like PDOOM is like 100% without AI, right? And it's probably about 40% with AI. Okay, so the sort of net result is reducing Doom by about 60%.

**SPEAKER_03** *00:21:51*

And because it's 100% without AI, what about just in the next century?

**SPEAKER_02** *00:21:54*

We're completely screwed without AI. We're in such a bad position. Demographics, you know, like loss of IQ in the world. Like there's a lot of things that are really broken about our civilization. There's like the clash between China and America. The fact that we're going to personally die and that like solving aging is hard. And then the people who replace us might be from a different country, a different culture. I don't want to get too political.

**SPEAKER_03** *00:22:21*

You think P. Doom in 100 years is 100% without AI?

**SPEAKER_02** *00:22:23*

I think it's not exactly 100%, but it's really high. So without AI, we're probably not going to solve agents. So all the people who are watching this are probably just going to die, right?

**SPEAKER_03** *00:22:33*

Okay, but P. Doom for humanity in 100 years.

**SPEAKER_02** *00:22:38*

But I don't think we should really care about humanity, right? I mean, there's a lot of different ways that humanity can exist that are not really particularly morally relevant.

**SPEAKER_03** *00:22:47*

Okay, so we really have to back up here, right? Because now are you saying that if you die, that's as bad as the whole human race having no future? What's your position here?

**SPEAKER_02** *00:22:55*

Not me personally, but just the civilization that we represent, right? Effectively, Western civilization, and you could throw in Eastern civilization with that as well, right? It's really bad. The outlook is terrible. And I don't think it's going to survive. like now you could say this is maybe a little bit of a sort of um heterodox point of view but i think i think people have a sort of normalcy bias with this right

**SPEAKER_03** *00:23:24*

like okay just let's clarify so no ai 100 years pass you think western civilization has like a one percent chance of surviving

**SPEAKER_02** *00:23:37*

I mean, I think it's probably not going to be a discrete event, right? I mean, you know, Rome took a long time to fall, right? There wasn't like one day Rome was fine and the next day it didn't exist.

**SPEAKER_03** *00:23:49*

But a hundred years from now, don't you think the fall will still be in progress? Yeah.

**SPEAKER_02** *00:23:56*

it will have progressed i mean this is a very strange kind of factual but you know somebody snaps their fingers all knowledge of ai all the chip fabs it all disappears we we go back to computers as they were in the year 2005 and law's law just stops and and you can't make it any better in that world our civilization basically collapses but it's it's like there's a lot of ruin in the nation it takes a long time um You know, we probably don't solve aging, so everyone listening to this show would probably die personally. I think if you got cryopreserved, you would probably be thawed, because maybe it would take, you know, 100, 150 years for you to be thawed,

**SPEAKER_02** *00:24:37*

but eventually civilization would degrade enough, or values would change that nobody particularly cared about that. And I think it's sort of generic that civilizations just get destroyed, right? I mean, this isn't like some... isn't some like some wild like unlikely prediction it's just like the standard way that things work on earth is that human civilizations have a rise a peak and a fall

**SPEAKER_03** *00:25:00*

but aren't you happy with the last hundred thousand year trajectory so if you just extrapolate that without adding an ai doesn't that actually seem pretty good no

**SPEAKER_02** *00:25:08*

because because i don't think like i don't think it will continue to get better i think things will get worse

**SPEAKER_03** *00:25:14*

Okay, so what's the number one thing you're concerned about without AI here that you think is dooming civilization?

**SPEAKER_02** *00:25:20*

Well, I mean, I think partly dysgenics, it's a big deal. We've instituted welfare states across both countries and the sort of global welfare state of international aid and migration and stuff like that. It's the first time anyone's ever done that. It's actually terrible. There are some aspects of how the world actually got to where we are today that are sort of unsavory, right? Like, people competed, people had wars, the winners would be, you know, generally more competent than the losers. And, you know, post-1945, we decided to cancel that system and have, like, a global peaceful order where there was going to be sort of, you know, welfare for everybody.

**SPEAKER_02** *00:25:55*

And this is actually going to, like, collapse. This is not sustainable. There's also the dysgenics angle. Again, I don't want to get super into that, but, I mean, you know... Just from a basic genetics point of view, a population collects mutations over time, right? And if you have welfare states, there's no way to purge them. And so people just get worse. This is without talking about the other more politically charged things like mass immigration and stuff like that. So I think there are a bunch of these effects that people are not very aware of. that it's kind of impolite and not politically correct to talk about that are actually just going to destroy us.

**SPEAKER_02** *00:26:29*

And because they're not very politically correct to talk about, people are not going to notice. And the fact that people are not going to notice is why it's so dangerous.

**SPEAKER_03** *00:26:38*

I get that these are real effects, right? So you're mentioning like, you know, low birth rate could be a problem. Too much welfare could be a problem, you know.

**SPEAKER_02** *00:26:44*

Look, South Korea is going to go extinct.

**SPEAKER_03** *00:26:48*

I get that. But this is a situation where you've got a destruction. You've got a lot of different countries that are all taking a shot at succeeding for another 100 years. So even if South Korea goes to zero population, don't you think some country is going to be populated? You know, like Israel still has a pretty high birth rate. Don't you think some countries are just going to evolve? They're going to be naturally selected for a higher birth rate. They're going to be more competitive. They're going to be more dynamic. And some countries will still survive in 100 years and have a decent civilization.

**SPEAKER_02** *00:27:22*

It's possible. The problem with natural selection of humans to solve problems is that it takes quite a long time. It obviously depends on how strong the selection is, but even if you can have selection across, say, a couple of generations, you know, that's like most of a century, right? Obviously humans are not going to come up with new complex adaptations in a couple of generations. So it's just the existing variants that you already have is all you have to select on, right? And, and then, you know, the things that are attacking us, right? Things like, you know, contraception and maybe like, you know, easy access to pornography and, you know, like mortgages that are very expensive.

**SPEAKER_02** *00:28:05*

And there's this sort of effect in the West where like old people have found a way to like value extract from young people by charging them loads and loads of money for houses, but you can't reproduce until you have a house. Like these effects, they can change very quickly. You know, there's a reason why it's hard for large complex mammals to evolve resistance to parasites. small parasites like mosquitoes and stuff like that. And it's because the parasite has a shorter lifespan than the host. And so the host, if the host tries to evolve, the parasite will evolve resistance far more quickly than the host can evolve anti-parasite mechanisms. And what's basically happened is our societies,

**SPEAKER_02** *00:28:44*

our mimetic evolution is so fast that our genes can't evolve quickly enough So every time we try to evolve a little bit to fix these things, the things that are killing us just evolve much more quickly and get us more quickly.

**SPEAKER_03** *00:29:00*

What about memes for being more fertile? So is it possible that Mormons just start taking over for having lots of kids? Or the Amish?

**SPEAKER_02** *00:29:07*

Well, it's possible that somebody comes up with a memeplex that is able to resist the destructive influence of modernity. Um... You know, it is possible, right, that that happens. You can't give that probability zero. But the track record doesn't look very good.

**SPEAKER_03** *00:29:30*

Sure, but that kind of meanplex could potentially have a high natural selection gradient and start taking over.

**SPEAKER_02** *00:29:37*

Well, it could, but now you're sort of talking about some entity basically conquering the world. Imagine it's sort of like techno-Mormons or something like that. So the techno-Mormons evolve somewhere and they resist modernity, they don't use contraceptives, you know, or maybe the techno-Amish is a good one, right? So they combine high technology with Amish levels of fertility. So somebody builds the techno-Amish and they take over the world. And that's how humanity survives. It's not impossible, right? I mean, you've got to add some probability for that. Maybe you can put 10% on that. But, you know, there seems to be an effect where instead of solving problems,

**SPEAKER_02** *00:30:18*

what people do is they kick the can down the road.

**SPEAKER_03** *00:30:21*

Yes and no. I mean, remember when China had the one child policy, right? So they've certainly shown an ability to solve the problem in that direction.

**SPEAKER_02** *00:30:28*

Well, not really. I mean, China still has, you know, below replacement fertility. It has huge demographic problems.

**SPEAKER_03** *00:30:34*

But they were trying to solve an overpopulation problem, right? So they've shown an ability to respond to overpopulation. So don't you think when overpopulation gets sufficiently bad, they'll also kick into gear?

**SPEAKER_02** *00:30:44*

Well, they're trying. A lot of people are trying to kick into gear. It's not working. Um, and as I said, you know, like people have a tendency instead of solving these problems, they kick the can down the road. So here in, here in the UK, uh, we had basically a fertility problem where people weren't having enough children and we had two, two large of parasitic government. So basically there's been a lot of stories. Again, I don't want to get super political about this, but in general, there are a lot of ways that, um, unproductive, unreproductive people can value extract from people who are productive and reproductive, right? So, you know, there are some like memes about this,

**SPEAKER_02** *00:31:22*

you know, the sort of Nicholas 30 ands meme of the, the guy who like has a job and a wife and stuff like that, but he has to pay all these taxes and he has to pay a huge mortgage and a huge down payment and all of these things. Because as soon as like, as soon as something so productive and useful exists, you know, like there's a sort of incentive to just like, oh shit, how can we value extract this? and you get sort of this game theory of multiple value extractors where you know maybe with one value extractor extracting a little bit of value the thing would still grow but you just like attract more and more and more and more and more of these until they extract so much value that the actually productive thing is is

**SPEAKER_02** *00:31:58*

dying right but but once you're in that stage of the actually productive thing dying it's really hard to fix the problem because if you say oh i want to fix the problem now well now you're like spoiling a lot of people's fun because there's a lot of people whose entire livelihood is basically some full of parasitism and they all get very pissed off with you and we're seeing this with the whole elon musk thing again this is also political but like he's trying to be like yeah we're gonna like fire the government and stuff it's really hard to make headway the courts are against it i I think basically what happened is up until around about World War I, there was a mechanism that continually pushed humanity forward,

**SPEAKER_02** *00:32:41*

and that mechanism was competition. And then after the world wars, we kind of got rid of competition and we had this sort of international cooperative regime instead, you know, instead. But unfortunately that caused a lot of parasitism and a lot of these countries that were quite capable in say the year 1900 are now

**SPEAKER_03** *00:33:02*

completely destroyed right okay i understand your position and to be fair robin hansen makes a lot of similar points right about society the the whole world is a whole kind of uh congealing and being less dynamic right do you read a lot of robin

**SPEAKER_02** *00:33:18*

hansen are you kind of on the same page so so so basically like Nature has a solution to this, okay? So there's a natural boundary, there's a natural barrier when a civilization keeps getting bigger. The barrier it hits is it basically takes up the entire surface of the planet. And that's kind of what Anglo-American civilization did post-World War II. When it hits that barrier, everything starts getting very corrupt and inefficient, and the discipline of competition goes away. So nature has a solution for this. Nature's solution for this is collapse. And this is basically what happened to the Roman Empire. It got as big as the entire Mediterranean basin,

**SPEAKER_02** *00:33:57*

and then it became corrupt, and you had Caligula and all of this stuff, and the empire collapsed. And the process of the empire collapsing was terrible, and it was a huge population crash, and I think that's basically what's going to happen to Earth in a world without AI. With AI, we can expand out into the solar system and the rest of the universe, and we can do it now in the lifetimes not only of us, but in the lifetime of our civilization. Because our civilization is kind of on its last legs. It doesn't have much longer. It's in decline, and the decline is soon to be eternal. Now, you could say, what about the fragment of humanity that would rise up after the collapse?

**SPEAKER_02** *00:34:32*

And my answer to that is, look, it's not our problem. I mean, if there's some fragment of humanity... if if western civilization is going to totally collapse and send the world into a new dark age for a thousand years and then after that some new fragmented humanity is going to spring up they're not going to remember us they're not going to care about us so i don't really attach much value to that and i think you know if people being honest right i mean like what why would i care about that versus caring about you know a civilization that exists in another everett branch it may as well be because it's just going to have no relation to us

**SPEAKER_03** *00:35:02*

Okay, that's important background that you think civilization is so doomed, like 90% plus, even 100% as you say, even just in the next 100 years or 200 years. 200 years. You think civilization is so doomed that it's time for a Hail Mary. Even if AI is this super dangerous weapon that we now have to play with, like a kid playing with matches, break out the matches because we need to shake things up so bad. Something needs to change. And so if AI even has like a 5% chance of a good outcome, break it out. Take the risk.

**SPEAKER_02** *00:35:37*

That's kind of your position. Yes. you didn't break it out, and Western or Anglo-Western civilization, the current water just completely collapses like Rome did, then when the next, if there is a next thing, and there isn't any guarantee that there would be, it might be a permanent collapse, but if there is another techno-civilization that arises, it would just have the same choice to make, right? So somebody eventually is going to make that choice, it may as well be us.

**SPEAKER_03** *00:36:04*

Okay, now you mentioned that with AI, you think there's a 40% PDOOM?

**SPEAKER_02** *00:36:09*

Yeah, so effectively the honest answer to your question is about 40%.

**SPEAKER_03** *00:36:14*

Okay, and that's so much lower than PDOOM without AI because you basically think that in the 60% of cases where AI goes well, it's able to really sweep away a lot of humanity's other problems?

**SPEAKER_02** *00:36:27*

I actually think it will make humanity's other problems, uh, worse. Um, but like, there'll be so much resources to go around that it'll be okay. So, you know, I think all of the corruption stuff, there's a strong chance that it actually gets worse with AI. But the sort of the gluts of productive capacity that AI gives us will be sufficient that even with more corruption and more societal problems, it's still okay because people can just, you know, build a rocket ship and go out and colonize another planet. or even another star system to get away from the problems in the host civilization.

**SPEAKER_03** *00:37:07*

Okay. So your PDOOM with AI is 40%. I often talk about my PDOOM being 50%, but conditioned on us building super intelligent AI in the next decade or two, which I think is not going to go well, then my PDOOM goes up to like 75%. I just become pretty freaked out at that point if you tell me that super intelligent AI is coming in the next couple of decades, because I don't think that's enough time for us to have any idea what it looks like to make super intelligent AI safer or aligned. So 40% versus 75%, there's still a pretty significant gap, which is why we're debating. And we already had a little debate on the idea that no AI could be doom or not. I don't agree that that's doom.

**SPEAKER_03** *00:37:45*

So let's talk about your 40%, though, which is kind of where you agree with me that building super intelligent AI might be extremely bad. So what do you think is the most likely scenario where we build the super intelligent AI and then it goes very badly? Yeah.

**SPEAKER_02** *00:38:01*

Well, I don't really think there is such a thing as super intelligence. Um, I think it's better to just think of a series of more capable models and also models that are not just more capable, but cheaper so you can make more of them. So instead of super intelligence, think super China. Imagine if we find out the dark side of the moon or the dark side of Jupiter or something, I don't know, has this massive super Chinese civilization on it that's like a billion times bigger than China, but it's basically just like China, right? And we can trade with them. There are certain things they want to buy from us, like they want to come here on holiday or... whatever it is that China buys from us.

**SPEAKER_02** *00:38:39*

Maybe they want to buy treasury bonds. That's mostly what China buys. And in exchange, they'll give us all of these products. Except instead of having one China's worth of productive capacity, they have a billion of them. I think that's a better model for what's about to happen. Um, so, you know, in this, in this super China scenario where basically anyone can spin up a billion Chinas in a data center for, you know, any kind of digital work, um, you know, I, I think there is a risk of quite nasty, uh, national equilibrium appearing where people use that extra productive capacity to like attack each other.

**SPEAKER_03** *00:39:19*

Okay. Do you want to flesh that out a little bit more in the nightmare scenario? Well, I mean,

**SPEAKER_02** *00:39:27*

you know, so we can also look at history, like what happened in our own history when we unlocked extra productive capacity that was bad. And one of those things is World War I. World War I was terrible. A lot of people have said World War I was basically, you know, Christianity's Ragnarok, right? It was the end of Christian civilization, right? Because pre-World War I, European civilization basically ruled the world. And post-World War I, we went into a decline that's never really, you know, been forestalled. Maybe America, to some extent, was a sort of survivor of that because America was bigger and had more people and didn't join the wars until later.

**SPEAKER_02** *00:40:01*

World War I, I think, was a result of... the extra productive capacity from industry and the bad game theory that that caused. And specifically what caused World War I is the development of dual-use technology in Russia, namely the railways. So Germany was worried about Russia's development of railways, because Russia's development of railways allowed Russia to mobilize its larger population quickly enough to attack Germany in a two-front war, along with France. Now, you know, as far as I'm aware, I'm not a super expert on this, but this is what I think happened. The German high command in World War I expected a two-front war to happen eventually, or expected a war to happen eventually,

**SPEAKER_02** *00:40:44*

and they wanted the war to happen sooner because they felt that their strategic position was deteriorating over time because it was, you know, Russia could pick the low-hanging fruit of building railways, but Germany had already built them, right? Germany couldn't build a super railway that was better and faster than Russia's railway.

**SPEAKER_03** *00:41:02*

You're talking a lot about productive capacity, but when I think about the cause of World War I, to me, the key factor seems like a lot of countries thinking that it would really help their cause to grab some more territory and thinking that they had a chance of doing this without incurring insanely high costs.

**SPEAKER_02** *00:41:20*

Well, I sort of disagree. I think really Germany, which Germany started the war, right? Germany were the ones pushing it, you know, blank check, that kind of thing, right? They were fighting a defensive war, but they were doing it preemptively, right? So it was a preemptive attack against their enemies who they thought were eventually going to become stronger and conquer them. And I think AI could have the same kind of dynamics, especially in a world where it seems to be the case that the technological secrets of AI are quite hard to keep secret. And... know the any initial advantage that certain players have is being eroded so if you have a country like say china which has maybe you know more people and more

**SPEAKER_02** *00:42:11*

territory and stuff like that versus something like america and china's a little bit behind america then has an incentive to try and attack china first to kind of slow down its own um slow down the Chinese AI efforts and eventually sort of completely block them. People have literally written this. Ashton Brenner, I believe, said, oh yeah, we should do this. We should, we should, you know, do things to prevent China from developing sort of human level or superhuman level AI.

**SPEAKER_03** *00:42:36*

I wanted to ask about your mainline scenario of like, let's just assume that we have superintelligent AI. Let's say China also has super or really powerful AI, whatever you want to call it. Let's just assume we get there without nuking each other first. Then what happens? What's your mainline high P doom nightmare scenario?

**SPEAKER_02** *00:42:53*

Well, I think if, you know, I think if both sides get to a sufficiently high level of AI without having a big war, then it's probably okay, because those AIs will probably work out how to set up a crypto-diplomatic protocol to prevent war, right?

**SPEAKER_03** *00:43:12*

Okay, so blockchain technology has to be involved?

**SPEAKER_02** *00:43:15*

Well, it doesn't have to be a blockchain. Maybe blockchain can help, but basically... I think once you have sufficiently advanced AIs, they will basically solve diplomacy for us. Because war is inefficient, right? And I think there are things you can do with, for example, Zero Knowledge ML and stuff like that, where you can basically make AIs that can make credible commitments to each other and prevent warfare from happening. Prevent any kind of conflict from happening.

**SPEAKER_03** *00:43:46*

I think I'm on the same page, which Eliezer is too, which is the idea of like super intelligent AIs will solve for a lot of cooperation. Yeah, exactly. They can play a lot of cooperative games better than humans can.

**SPEAKER_02** *00:43:59*

If we can get there without having a war first, we're probably just going to do a value handshake and then it's fine.

**SPEAKER_03** *00:44:06*

Yeah. Okay.

**SPEAKER_02** *00:44:07*

So when you say 40% P Doom... But the process of getting there is nasty. The process of getting there is nasty. Because, like, think about the game theory. If both players get to a sufficiently advanced level at the same time, you get a value handshake. But if one of them gets there first, instead of a value handshake, it can just conquer the other one. Right? So then you have these two wanting to, like, preemptively conquer each other.

**SPEAKER_01** *00:44:28*

Mm-hmm. Yep.

**SPEAKER_03** *00:44:30*

So just to hit on this a little bit more, if you think that, let's say, the U.S. and China both manage to really quickly get to superintelligent AI before either country launches an attack on the other, they're just, you know, they've managed to build AI fast enough, so now they both have a superintelligent AI, and your mainline scenario... is that both of their super intelligent AIs has been successfully trained to love them, to really have their best interests in mind. And that's why they're able to do this value handshake and be like,

**SPEAKER_01** *00:44:59*

okay,

**SPEAKER_03** *00:45:00*

we can actually now carve up the world for both the US and China and everybody can live in peace. Yeah. So it's all concentrated on getting, yeah, all the risk is concentrated on just humans attacking other humans because they don't want other humans to get super intelligent AI. That's where all the risk is in your view.

**SPEAKER_02** *00:45:21*

But they can also do things like, even though alignment is easy, it's still going to cost something, right? So if you have this game of these two sides wanting to be first, one of them can maybe get ahead a little bit by putting less resources into alignment, and the other one can respond by putting even less resources into alignment, and so on and so forth. So even though alignment is easy, they can both end up with misaligned AIs, or maybe one of them does, right? Yeah.

**SPEAKER_03** *00:45:45*

Okay, so you do actually put some of your PDoom in us making unaligned supernal, even though you think alignment is like a pretty easy problem, you think we might screw it up anyway?

**SPEAKER_02** *00:45:56*

We'd screw it up for game theoretic reasons that we can cut that out to get a small advantage to get ahead.

**SPEAKER_03** *00:46:05*

Okay. Going back to the P. Doom question, by the way, I mean, at the end of the day, you are very much in what I would call the sane zone, where anybody who gives at least a 5% P. Doom and really less than 95%, because I just think you don't want to be crazy overconfident either, right? Anybody who at least acknowledges... 5% to 95%, like, isn't going to bet either way at 20 to 1 odds or more, but just gives more modest odds than that. I consider them reasonably sane. Like, I'm happy to hear them out. I think they're at least, you know, they're not more than a factor of 10 or 20 away from being sane. So you're clearly in the same zone just by giving a 40% of doom.

**SPEAKER_03** *00:46:43*

When you give 100% chance of civilization collapse, I don't consider that in the same zone for that other question, but that's neither here nor there.

**SPEAKER_02** *00:46:50*

Well, I wouldn't say 100%. I wouldn't say 100%, but... I mean, maybe call it like 85% and the 15% looks very weird. Okay.

**SPEAKER_03** *00:46:59*

Fine. All right. All right. But going back to the AI scenario. So this should be, I guess, a pretty easy question. But would you sign the statement on AI risk, the famous Center for AI Safety statement that says mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks such as pandemics and nuclear war?

**SPEAKER_02** *00:47:21*

I'm a little bit unsure about that because, you know, I mean, what these people who want to like mitigate the risk, what are they actually going to do? Right. They could do things that actually make it worse. Um, so, you know, I mean, I guess in theory, in a sort of platonic sense, I would sign up to that, but you know, in reality it's like, well, you know, I think it's quite a subtle problem, right? Because I think basically Like by mentioning AI risk, right? Eliezer increased AI risk. Okay. And he sort of admitted this.

**SPEAKER_03** *00:47:57*

So you're playing 4D chess here, but between you and me, isn't mitigating the risk of extinction from AI a global priority alongside other societal risks?

**SPEAKER_02** *00:48:06*

I agree. I agree with the caveats that number one, you can actually inadvertently increase it. And it's quite easy to do. Eliezer really tried very hard and he still ended up doing it. And number two, the risk of non-AI is higher than the risk of AI. So these are quite important.

**SPEAKER_03** *00:48:25*

Yeah, I mean, and I see what you're saying about the 4D chess and this backfiring, because I think it probably is counterfactually true that if Eliezer Yudkowsky had never published any content, OpenAI or something like it would probably not exist for another few years, right? We agree about that counterfactual?

**SPEAKER_02** *00:48:41*

Probably, probably. I'm not sure how many years. It could be more like 10 or 20. I don't know.

**SPEAKER_03** *00:48:53*

Yeah, because Eliezer's writing and other people who were inspired by Eliezer, all of those people helped inspire Sam Altman and turn Sam Altman's attention to like, oh, wow. Yeah, I agree with Eliezer. AI is this really big deal, right? So me, you, Sam Altman, we were all on the same page. And we were even on the same page with Sam Altman going around as late as 2014 saying, I think AI is probably going to doom everybody, but we should try anyway. Yeah. We were even on the same page about AI going to do everybody. But as soon as he started getting success with OpenAI, he's been changing his tune where he hasn't said likes out for everybody in a few years now.

**SPEAKER_03** *00:49:29*

But yeah, it's interesting counterfactual.

**SPEAKER_02** *00:49:31*

I think he's sort of correct about that because I think people have a blind spot about the risks of the status quo because it's just normalcy bias. The track record of human civilizations collapsing. you know, over a long enough timescale is 100%. Maybe the Jews are the one exception to this of a civilization that actually didn't collapse. But every other civilization I can think of that's been around for a long time is like you only read about it in history books, it's dead.

**SPEAKER_03** *00:50:06*

All right. I want to push back on what you were saying about faithful reinforcement learning, right? Like one of the biggest cruxes of disagreement between you and me, which is also between Andrew Critch and me, if you watch the Andrew Critch episode, is that you guys just think that we're going to get the AI to actually do what we want, whereas I think... Once it gets super intelligent, it's just going to get so good at just cheating on our tests, at just doing whatever it takes to get a high score without actually internalizing what we truly want. Because we're not actually telling it what we want. We're just giving it rewards. And it's just going to hack the reward.

**SPEAKER_03** *00:50:39*

It's going to cheat the rewards. And then it's going to manhandle the entire universe in order to increase whatever it thinks are the rewards. Right. Like that. That's what I think is the scenario. And your pushback to that from earlier in this conversation was you said, no, no, no. There's an economic incentive for us to figure out reinforcement learning. We will make sure reinforcement learning works so that we won't enter this pathological state. And then my pushback.

**SPEAKER_02** *00:51:01*

No, I don't think that. No, no. I don't think we'll do it because we don't want to enter this pathological state. I think people do it because they want to make money. And faithful RL is going to be more profitable than unfaithful.

**SPEAKER_03** *00:51:12*

So what I'm expecting to happen is we're in this regime right now where the AI is just not super intelligent and there's very little consequence of it's unaligned. And so what we're getting now are systems where they're fine tuned. They're passing a lot of the tests and the production system just looks a lot like the test harness. Like in tests, you know, you ask a bunch of people in Nigeria to upvote and downvote the answers and And then in production, you're getting similar kind of answers that the Nigerians uploaded. But if you're like Pliny the prompter, you know, this guy who likes to jailbreak AIs, you can tell the AI enough weird stuff or eventually it gives you outputs that the

**SPEAKER_03** *00:51:45*

Nigerians wouldn't have approved of, but those outputs didn't show up in testing. So you're still getting a small percentage of inputs that are screwing with it, but the stakes are just low. And so what I'm expecting is... there's always going to be these jailbreaks, but the stakes are going to become incredibly high and we're never going to have solved the jailbreak problem like we still haven't.

**SPEAKER_02** *00:52:06*

Well, I think the reason we haven't solved jailbreaks is because Most of the effort that's been put into AI has been put in by for-profit companies. And the market incentive around AI has not been an incentive around safety. So the people who pay to use these models, they don't care about safety. They only care about performance. So when people decide which AI should I pay money to use, they have a completely monomaniacal focus on on performance performance performance performance performance that's priority number one two three four and five right it's all just performance so because the commercial incentive is only performance right these companies haven't put very

**SPEAKER_03** *00:52:52*

much effort into alignment right so you've got this guy plenty the prompter who always makes a fool out of every ai model when it gets released there's a prompt

**SPEAKER_02** *00:52:59*

yeah exactly nobody cares because they still have customers yeah if you spent a billion dollars to make a plenty proof AI, you wouldn't get an extra billion dollars worth of revenue for that. You wouldn't get any. Nobody would care. Right. I agree with that. Because what people would do is when they use this AI to write code or to write essays or to generate pictures, they're not giving it these pathological inputs. They're giving it normal inputs.

**SPEAKER_03** *00:53:27*

And they only care about the forms of normal inputs. And the customers of these labs and random observers, in some sense, they're right not to care because when the AI gets jailbroken, that doesn't mean that your city goes up in smoke. The stakes are low for now. So it kind of makes sense that people don't care.

**SPEAKER_02** *00:53:44*

The problem is that the stakes are going to get high. What will happen is the stakes will get higher gradually. Maybe not slowly, but gradually. Um, we're starting to enter a phase now where people are doing like vibe coding. Okay. So where they, they basically just tell the AI what, what they want it to do. And they just approve all edits and they just keep doing that. Fix the bugs, approve edits, fix the bugs, approve edits. So eventually people are going to take these vibe coded systems and they just start deploying them in production. And then... You know, there's going to be some high profile screw ups where the AI did something bad and it cost a lot of money.

**SPEAKER_02** *00:54:19*

Right. And so you're then going to start caring about solving the screw ups. Right. And so they will start to care for financial reasons about alignment. Right. So that so somebody will be able to make money by selling an AI that's very aligned. Right.

**SPEAKER_03** *00:54:36*

right that's going to look at a code base so they're going to layer on more tests right they're like oh we got to test this we got to make the test harness even more

**SPEAKER_02** *00:54:43*

like production we got no they won't they won't do that because that's that's not the most cost effective way to do it right it's like the same reason why you can't okay so how will they do it well they'll so i don't know exactly how they'll do it but there will be so probably probably they will do things that are similar to what human developers do. So they'll do things like, not only are we going to have an AI that can produce code, we're going to have an AI that's very good at QA and testing. Okay. So this testing AI is going to write a bunch of test suites and, you know, it's going to like basically red team the code. And then, you know, for other formats like video or images or text,

**SPEAKER_02** *00:55:26*

there are people are going to probably eventually start having automated red teaming for those as well. Um, because there are probably ways that video can have, um,

**SPEAKER_03** *00:55:34*

how do you tell the test, the tester AI, the QA AI, how do you explain to that what you truly want?

**SPEAKER_02** *00:55:40*

Well, to start with, they won't care because, you know, it'll be very, it'll be like, look, you need to find bugs in the code that an attacker could, uh, use to like, you know, hack the system that could run notepad.exe, whatever. Right. So it'll be very clear. It'll be a very clear sort of, um, uh, objective criterion of success and failure. So that will happen for a while, right? And then at some point, those objective criteria for success and failure, like can you hack the system? Can you run notepad.exe? Can you jailbreak the model, et cetera? At some point, those won't be quite good enough because You know, the behaviors that we get out of these systems will be more and more complex and

**SPEAKER_02** *00:56:22*

it'll be harder and harder to just have a simple objective criteria and people will start doing things like trying to do data poisoning, right? You know, people will do all sorts of things like trying to attack and damage other people's AI models. So I think basically as the stakes get higher, the market will respond by spending a lot of money to fix these problems,

**SPEAKER_03** *00:56:45*

right? Right.

**SPEAKER_02** *00:56:46*

I mean,

**SPEAKER_03** *00:56:46*

I agree that the market wants to make perfect AIs, but the problem is... It doesn't want to make perfect AIs.

**SPEAKER_02** *00:56:51*

It wants to make AIs that are good enough... for what the market currently needs. And so when capabilities are low, it's very bad commercially to invest in alignment because good alignment but without capabilities is worthless. It's only once you get the capabilities that cause you to have a lot at stake that there's actually a commercial incentive for the alignment to be there.

**SPEAKER_03** *00:57:13*

I get that. It's just the only tool that they're going to be using on these highly intelligent AIs is tools that just check their outputs because we don't actually have fine grained control over how they operate. Like we can go in there and like, you know, the equivalent of like, oh, use electrical stimulation on the human brain. Like we can mess with it. but we can't really alter it in a way that makes sense to us because we don't even understand our own cognition we don't actually understand the mechanism of these thoughts it may just take a larger brain to understand how brains work like it may

**SPEAKER_02** *00:57:43*

just be too much for intuition i think trying to fully understand how an ai works a fool's errand right i don't think that's ever going to be useful but i think there will be certain mechanisms that you can exploit such as generative adversarial networks or systems that are like GANs where you co-evolve effectively an artificial brain scan with an artificial cheat and you sort of reward the brain scan for detecting cheating and you reward the cheater for being good at evading or not just good at evading but also good at completing the task right so which causes an instrumental incentive to be good at cheating but if you're if you're co-evolving with a checker i i think something like that

**SPEAKER_02** *00:58:23*

could could work to prevent that kind of thing and i think once okay but if you

**SPEAKER_03** *00:58:26*

have a high if you have a feedback loop and it's like look this thing knows to never cheat at the end of the day it's still gaming your metric like something is still gaming some metric like there's no there's no ontologically fundamental distinction between cheating and not at the end of the day it's all just maximizing some metric

**SPEAKER_02** *00:58:44*

Well, you know, I think there probably actually is an ontological distinction between cheating and not cheating, in the same way that you know, in the 1970s, you might have said, look, if you take a picture of a cat and a picture of a non-cat, how can you tell what it is? Like, what's the discrimination function that truly discriminates between cats and dogs? And it turns out there is one.

**SPEAKER_03** *00:59:08*

Yeah, I see what you're saying. Like cheating, you know, you can ask the same way you can ask a human, hey, would you say this qualifies as cheating? You can ask an AI. And I agree with what you're saying. Like, remember when I asked the quality assurance AI, how will we tell it what we truly want? Well, what if it's like Claude or GBT where it is actually able to kind of talk intelligently about what we truly want? So that's all fine. But the problem is just the whole approach that works based on testing, right? Like, oh, look, it passed this test. It gave me the right output here. You can just give it a billion different tests and have it pass all the tests and

**SPEAKER_03** *00:59:39*

then still release it in the world and not get the effect you want.

**SPEAKER_02** *00:59:41*

You would have a trained test split, right? So... you have, this is the way machine learning works, right? You know, you have a bunch of pictures of cats and a bunch of pictures of dogs and you want to discriminate cat versus dog, right? Well, you don't give the algorithm your whole data set. You split it into, you know, a train set, a validation set and a test set. And the algorithm only sees the train set, right? It doesn't see the, you know, the test set, right? Um, and the validation sets used for your high parameters and stuff. So like, um, I think that kind of approach will work, where you have a number of examples of cheating, of dishonesty, misalignment,

**SPEAKER_02** *01:00:18*

whatever you want to call it, and you use to randomize those, and half of them are used for training and the other half just a test set. And I think there is a sort of ontologically fundamental pattern, a shape of cheating, and just like the algorithms learned the shape of the cat, they will learn the shape of honesty. And eventually they will grok honesty effectively. They'll be literally grokking in the technical sense. That will happen and you'll get algorithms that fall into the honest detractor and you'll see that their loss on the test set goes down as well.

**SPEAKER_03** *01:00:54*

I don't think that giving an AI a bunch of tests that to us represent honesty actually is going to make the AI like truly honest. I mean, if you look at humans, the reason why there's a lot of honest humans, which by the way, there's plenty of humans who I wouldn't describe as honest. I like to think that I'm honest, but why does some fraction of the population like you and me, why do we evolve to be honest? Just because it's hard to keep track of, you know, two things at once, right? Like it's hard to lie to somebody's face and like keep all the lies straight and how, you know, it's... we just don't have the computational power in our brain where we can successfully

**SPEAKER_02** *01:01:26*

deceive people too much basically what happened is is you had this sort of this sort of adversarial um process where humans are liars but they're also lie detectors right right so humans ability to lie co-evolved with their ability to detect lies okay and and so as a result of that you you get this bifurcation of strategies where some people are just honest Right. And some people are liars.

**SPEAKER_03** *01:01:52*

I get that. But the thing is, lie detection is a pretty easy problem because human brains are very limited and constructing effective lies is just a really, really an upper end of what you can expect a human to do. But with an AI, it's not that hard.

**SPEAKER_02** *01:02:07*

Right. But the complexity of the lie detector will scale up with the complexity of the liar. Right. So the more intelligent a human is, the better they are at concocting lies, but also the better they are at detecting lies. I think basically that... mechanism to continue with with ai so we will have ai based lie detectors that

**SPEAKER_03** *01:02:25*

detect ai's lying but but this is the difference okay so with humanity the human brain just evolved you know what i'm just going to value honesty because that that really is better than trying to lie to everybody and keep all the stories straight i'm just just honesty is the way to go that's like how a lot of human brains evolved But in the AI's case, it's like, okay, the detector is this good. So I need to keep in mind how good the detector is and not lie in a way that the detector is going to find out.

**SPEAKER_02** *01:02:48*

There are humans that behave like that as well. Humans have these conditional strategies of being honest when they think they need to. Exactly.

**SPEAKER_03** *01:02:58*

So this is what I'm disagreeing with you about is I don't think it's going to snap to being like, oh, honesty is the way to go. I think it's just always going to be like, what is the ideal hack for the metric that I'm gaming?

**SPEAKER_02** *01:03:07*

Hmm. Well, Yeah, I mean, that's an interesting question, actually. Are you ever going to get an unconditionally honest strategy out of these training games? But you see, you could have a situation where the strategy is not unconditionally honest. It just has a really, really high threshold for how confident it has to be that it can get away with a lie to lie. But then in production, that threshold is simply not met. So let's say you end up with a system that will lie when it's 99.99% sure that it can get away with it. And then you deploy it in production, and its certainty that it can get away with it is only 98%, so it tells the truth. And, you know, that's good enough.

**SPEAKER_03** *01:03:49*

Yeah, I see what you're saying, but now you're starting to say, ah, I have insight into this highly intelligent AI's implementation, right? I know it's calculating how certain it should be.

**SPEAKER_02** *01:03:57*

No, no, you don't need any insight. You don't need any insight for that because all you need is you have, you know, a game where you have liar AIs versus lie detector AIs, right? And you have, you know, you've trained them like a GAN, you have a trained test split, right? And you find that once you play this game enough times, right? the AIs that are trying to lie just basically stop lying and they start telling the truth and the detectors are basically, you know, good enough that they almost always detect any lies that do come out, right? So you get into this sort of truthful equilibrium, right? And once you're in that truthful equilibrium, you don't need to know how it works.

**SPEAKER_02** *01:04:34*

You just know that that is the equilibrium you are. And the reason you know it is because you've got a test set that you held back that you didn't show to the AIs in this game. And they also all tell the truth almost all the time on the test set. So as long as you can get into that equilibrium, you're okay. And I think this has basically sort of happened with human society. You have these things called high trust societies. You know, and people are, you know, they lie, but rarely, and they trust other people quite a lot. And there are also good enforcement mechanisms to prevent people from profiting from, you know, dishonesty and cheating and stuff. So you can get into a high trust equilibrium.

**SPEAKER_02** *01:05:11*

Another way to put this is like, imagine going to a caveman Right. And saying to him, you shouldn't build technology because when we build technology, you'll get things like organized crime gangs and mafia and they'll have machine guns and they'll have, you know, encrypted phones and they'll have like drop off locations and safe houses.

**SPEAKER_03** *01:05:30*

But the equilibrium turned out to work out.

**SPEAKER_02** *01:05:31*

But you see, it turns out that, you know, once the criminals have all that stuff, while the police have helicopters and snipers and blah, blah, blah, right, so actually the equilibrium is actually better. There's less crime in a modern high-trust society than a hunter-gatherer society, even though the criminals got more capable. Right. It's because the police got even more capable.

**SPEAKER_03** *01:05:50*

Yeah, I mean, I agree that sometimes you can ramp up technological power and you can end up in a good equilibrium. Like, obviously, that is possible, right? That's what the last 100,000 years have given us, which is great. Even though it seems to the balance may be about to be upset, like, you know, even nukes. But anyway, I want to go back to your point where you keep drawing connections to human society. You're like, look, human society, it evolved these equilibriums where you do have people that are honest or like engage in honest transactions. I just want to point out a couple of major differences between humans and AI, two major differences. Number one, the specification for the human brain is like 25 megabytes, right?

**SPEAKER_03** *01:06:22*

So whatever you're trying to do, whatever adaptations you're trying to do to maximize genetic fitness, you better cram it into 25 megabytes, right? So you just can't, you can't do much. Right. And everything has to be maintained across generations. It's just tough. It's a highly constrained environment. And then the human brain itself is limited to like 20 serial operations per second. So you just can't get too fancy with the strategies that you're giving the human brain. Whereas the AI, you know, it could do a billion operations per second. It can have a ton of power. It can have many gigabytes of specification or terabytes or whatever it takes. So that's number one.

**SPEAKER_03** *01:06:55*

Number two, when you have human society, you have to evolve all the social dependence because there's no such thing as one human. that then clones themselves a billion times and becomes indestructible and can take over the world and be more powerful than all the other humans combined. Like, everybody can get their head bashed in with a rock in their sleep, right? That's a very important trait about humanity.

**SPEAKER_02** *01:07:16*

Yeah, but I mean, I think with the first one, you know, like what actually happened as human society evolved is it became more complex, right? And so, yes, the human brain has limited data capacity. That's true. But you see... you know, like the needs of competition and resource extraction from the physical world necessitated a far greater degree of complexity than could fit in any one human brain. So we built civilization, we built libraries, we built a whole array of specialists and all of this stuff. So the overall complexity of civilization increased, which meant that the overall complexity of a criminal organization could also increase. So the mafia would have specialists,

**SPEAKER_02** *01:07:57*

it would have techies, you know, if you have a terrorist organization, they start doing specialization where they have the bomb guy and the guns guy and the, you know, the getaway driver and all of this, right? So everything increases, everything in human society across time has been this sort of sawtooth sort of uptrend in complexity, right? And throughout that, you still end up with some points in space and time where trust is high and some points where it's relatively lower and where you have like bad equilibria um sorry so i don't think any of this is really like you can't say well ai's are going to get more complicated or more complex so the bad ai is going to get more complex without

**SPEAKER_02** *01:08:36*

realizing that the enforcement mechanisms are also going to get more complex and better and i think probably the balance of the of that tech is actually favoring the police rather than the criminal, right? Because, you know, AIs live on digital computers, which is a pretty big deal. Humans live on analog computers. In theory, it's possible to have an analog computer for AI. Jeff Hinton has talked about mortal computation. I think it's a terrible idea. We don't want to do that. Like Beth Jesus is talking about his, like, thermodynamic computation. Terrible idea. We don't want to do that. We want to stick with digital. Because as long as we have minds that exist on digital technology,

**SPEAKER_02** *01:09:15*

they can be copied exactly and simulated. And that's a massive advantage for law enforcement. It's like law enforcement can look inside anyone's brain, take a snapshot, not just a criminal's mugshot, but his entire brain state, and then see what he does. right it's actually extremely asymmetrically advantageous for law enforcement so i think rob i actually think not only you're wrong i think you're we're going to have a problem, but in the opposite direction of what you think the problem is going to be. I think we're going to have too much alignment, right? And too much alignment causes bad things, like totalitarianism, where once somebody wins a little bit,

**SPEAKER_02** *01:09:51*

they're able to like permanently like take over society and freeze in, you know, whatever values they happen to have. You get sort of like cyber Stalin, basically. So I think not only we... You're going to get so much alignment, you're going to align so much, you're going to get tired of aligning, okay, right? You're going to have the opposite problem. Alignment is going to be very easy. We're going to have problems with totalitarianism. It's going to, a lot of winner takes all dynamics, bad game theory, right? Because all of this propagates backwards. Once people realize that alignment is easy and the first person to win, like, wins permanently, they all start fighting like crazy to make sure they're the winner.

**SPEAKER_02** *01:10:27*

I think this is going to be the real problem.

**SPEAKER_03** *01:10:29*

Okay, so this wraps up the section where we both agree it's a major crux that you're optimistic about reinforcement learning and adversarial training, right, where we give it enough tests and then we use AI to make more tests and it's passed so many tests that when it goes on in the real world, it's in good shape. Whereas I just don't think that strategy will work.

**SPEAKER_02** *01:10:48*

The key thing is it's not just giving it tests. It's that you can use an adversarial dynamic where the cheetah trains the police. As the cheetah gets better, he acts as the new training set for the police. And this makes the police better. Yep. Okay. Understood.

**SPEAKER_03** *01:11:02*

So that's a major crux.

**SPEAKER_02** *01:11:03*

That's how GAN works. GANs work, right? They really work. They generate images.

**SPEAKER_03** *01:11:09*

Yeah, they generate images and the production environment is just like generate an image and the test environment was generate an image. So, you know, so it gets the job done in production. The difference is that when you're talking about one of these powerful AIs, it goes out in the real world and it's like, okay, run my company, like hire employees, marshal resources, have a bunch of projects going on. And suddenly the oversight there just isn't sufficiently analogous to the test that was passing in development. Why not? For one thing, it's hard to set up that whole, like, hey, look, here's SpaceX inside of a warehouse, right? You know what I'm saying?

**SPEAKER_03** *01:11:44*

It's just hard to get the entire conditions.

**SPEAKER_02** *01:11:47*

So people will set up simulations of this, right? So they will... you know, if they're really aiming to make, if there's a financial incentive for people to make highly trustworthy AI systems, they'll run a whole bunch of simulations that these AIs are in, right? And they will find ways to make it so that the AI doesn't know that it's in a simulation. Yeah, potentially, right?

**SPEAKER_03** *01:12:09*

I mean, maybe you can simulate, like, the entire world, right?

**SPEAKER_02** *01:12:12*

Including, like, other companies and... You don't have to simulate the entire world, right? Like, it's... If you look at the history of machine learning, right, what we found is that actually abilities do transfer, right? So if you have these things like sim to real, you have sim to real works from simulated physics and robotics to real robotics, because our simulations of physics are good enough that the learning dynamics are the same. And I think basically with alignment, you're going to get the same thing, right? The fundamental learning dynamics of alignment will transfer from simulations to real. And I don't think there's any reason to expect that not to work.

**SPEAKER_03** *01:12:49*

But the metric that you're giving it, right, if it wants to rack up a high score in the simulation, and then it does that, and then it goes out into the real world, I just don't think the actual effects on the real world will be what you expect just because, you know,

**SPEAKER_02** *01:13:01*

it passed your test in simulation. I think they will. I think the reason they will is because machine learning works. Like, fundamentally, what you're saying could happen with machine learning. You could get an algorithm, like, say, handwritten digit recognition, and you do all the training stuff, you do all the ML stuff, right? You get a great ML score at the end of your process, and then you deploy it in the real world that doesn't work for some magical reason. you know there's like some something went wrong right but it does work and part of the reason it works is because the distribution of digits that it sees in the real world is basically the same probability distribution as the one at store and trade

**SPEAKER_02** *01:13:35*

or maybe not it's close enough it's close enough right and i think it actually won't be that hard to produce um an analogous distribution to what this thing so with handwriting

**SPEAKER_03** *01:13:47*

recognition the difference is that with a super intelligent ai that's actually an agi it's going to see achievable states in the real world that in its mind give it a really really high score or rather is consistent with the adaptations that it had from training like oh my god i could execute my adaptations to get the universe in this configuration that's a really great configuration to shoot for even though it's perverse whereas in the handwriting example the only achievable states are just like classifications that are similar to the ones in training that's that's the difference is the the agi that you put into production that's actually an agi that's actually super intelligent it'll just

**SPEAKER_03** *01:14:22*

see these achievable world states that to us are like that's a crazy world state but in its mind it's like no this is a great world state that's totally consistent with my training

**SPEAKER_02** *01:14:31*

I don't think that'll happen. I think if you have some kind of simple machine learning problem, the algorithm is optimizing for cross-entropy loss or something like that. And it turns out when you put it into production and it optimizes that same thing, it's, it's fine. It works. Um, so I think when you develop, um, you know, I think there are certain training processes that you can develop where the thing that the, uh, algorithm is optimizing for uh, is going to cause it to do what you actually want in real life. And if that wasn't the case, you know, machine learning just wouldn't work. Right. Um, but it does. Um, you know, so like,

**SPEAKER_02** *01:15:21*

let me put it this way right there if you have a machine learning problem right you have a finite data set right um there are basically infinitely many functions that will get a perfect score on that data set right um So, you know, the fact that machine learning works at all tells you that when you use these optimization algorithms, they tend to find a sort of non-perverse instantiation, right? So, like, if you train a function to recognize, you know, handwritten digits, it learns some function that's you know pretty good right like it's relatively it's relatively non-perverse in

**SPEAKER_03** *01:16:02*

terms of i don't agree that it's yeah it works on actual handwritten digits right but of course the problem you always get hackers who can come in and then show something that's like not a digit at all and be like yeah this is the most five like thing i've ever seen right so you so you can't it's like not a five so you can

**SPEAKER_02** *01:16:20*

have adversarial examples so you see you know um In handwritten digit recognition, they still haven't solved a sort of robust, secure version of MNIST, right?

**SPEAKER_03** *01:16:31*

Okay, I mean, aren't you just kind of like undermining your endpoint? Because you're saying, oh my God, machine learning turns out something that's like no perverse input output relationship. And I'm like, really? There's always perverse input output relationships.

**SPEAKER_02** *01:16:41*

Well, so when you learn this function, right, it's a classifier, it's a boundary in a high dimensional space, right? It becomes kind of spiky. You know, it's very hard to like get rid of all of the spikes. But I think once there's a financial incentive to make things that are robust, people will apply a lot of optimization power to get rid of those spikes, right? And they still won't get rid of all of them, but that's okay. Because when you have real world systems, such as... companies or empires or countries none of them have perfect alignment systems right no company has a perfect system for keeping watch on its employees or no army has a perfect system for ensuring loyalty in its soldiers but you know but like it turns

**SPEAKER_02** *01:17:29*

out that if you do enough things it's good enough And I don't really see any particular reason to think that AI alignment is going to pan out any differently than that. Basically, you know, we're going to find ways to find these, um, uh, essentially decision functions that are going to, you know, they're going to output tokens, they're going to output actions, that kind of thing. Um, And we're going to find ways to sort of choose, uh, functions that generalize well enough on, uh, you know, from their training data to, to produce the results you actually want in the real world. Um, and you know, like if, if it was, so, so I think there probably will still be an issue with adversarial ML.

**SPEAKER_02** *01:18:12*

Um, because if the, if you have an adversary who's adversarially choosing inputs, it's much harder than if you just have sort of normal inputs for reality. Um, but even with that, I think people are going to do red teaming. So once people learn how to do adversarial attacks, uh, they're going to basically use those adversarial attacks in a loop to train a model, attack it, use, you know, the gradients from that attack to make it immune to it, then train another attack on it and so on. And people have done this, and it does actually kind of work, right? People have done this for toy problems, right? People have done this for things like MNIST, where you basically use the attack...

**SPEAKER_02** *01:18:49*

as a way to do gradient descent to make it more secure. It's just that that line of work doesn't have trillion-dollar-like prizes in front of it at the moment. People haven't pushed it very far. But I think once you push this, it's gonna be okay. I think maybe there are gonna be some changes in the way that the cost functions of neural networks work that are needed. So maybe there's going to be things like, you know, sparsity as part of the objective function. Think about like programmers, like one way that programmers avoid having bugs in their code is following good programming practices. So right now with neural networks, their cost function doesn't actually include these good programming practices.

**SPEAKER_02** *01:19:26*

But I think if you put that in there, you know, you incentivize them to make the network sparse and stuff like that, I think that's going to help. And I think people will just keep iterating on that. So they'll attack it from this sort of safe by design aspect. And then on top of that, they'll also have adversarial methods where you train, you basically train your own red team, you train your own lie detector, you train your own adversarial input generator, and you just keep doing that until the thing is good enough for deployment. Um, so like, I think as a technical problem, it's doable. I don't think it like, I think most of the answers that people will give on this are dumb,

**SPEAKER_02** *01:20:04*

but I think the answer I'm giving is not dumb.

**SPEAKER_03** *01:20:07*

Okay, so we have covered the main area where we disagree on. You're optimistic about these approaches. I'm pessimistic. I don't completely write them off. I'd give them like a 10% chance, maybe 20% chance. I don't want to be super confident, but I really don't see it. So that's where we disagree. So the two main areas where we disagree are, number one, what we just covered, whether these approaches can work to align AI. And the other main area is what you said before, where you think if we can just make it past the ramp up to super intelligence without nuking China or China nuking us, then we'll get into this era where the aligned AIs will help us cooperate.

**SPEAKER_03** *01:20:44*

I think, yeah. Whereas I suspect that just a bunch of entities having aligned AIs, we'll still screw it up because the handshake just won't happen. Like different humans will just want to do their own things, you know, using their own controllable alignable, which I don't even think we'll get into that scenario. That to me is like a good way to die, a relatively good way to die.

**SPEAKER_02** *01:21:03*

But I think the reason that won't happen is because At some stage, the governments will start listening to AI-powered advisors. And the AI-powered advisors will tell them about value handshakes. And they'll be like, look, you shouldn't have a war against China. You should do a value handshake with China and split the universe down the middle.

**SPEAKER_03** *01:21:25*

Right. And I just think there's going to be, it's not just the US and China having these AIs, right? I'm imagining a scenario where the AIs are kind of like a dime a dozen where like a lot of people now have this super intelligent power on their own laptop or data center or whatever. There's a lot, you know, it's multipolar. And a lot of people get a lot of big ideas about what they want to go accomplish. And there's just too much conflict.

**SPEAKER_02** *01:21:45*

I agree that adding more players is problematic. I think as you add more players to a game, you know, it becomes difficult. Negotiations get harder.

**SPEAKER_03** *01:21:58*

It's not like the kind of equilibrium we're used to because in normal life, in all of history up until this point, you've never just had a time where you can instantiate the power of a nation state and have it just like all be this big terrorist issue. You know what I mean? Like spread on the internet, seize so much power, be like accorded, they should say like the NSA, like the Mossad. All of this is contained in this big virus that you just can't shut down and it's like constantly attacking you. And there's like dozens of these, right? There's a lot of different actors who have unleashed their own virus and they're all just like duking it out at a superhuman level.

**SPEAKER_02** *01:22:29*

Yeah, you have to remember that the bar for security will get better as well.

**SPEAKER_03** *01:22:33*

Yeah, the bar will get better. I mean, it's possible that defense can win over offense, right? But I'm just saying we're opening this Pandora's box where I just don't see the equilibrium. Like, we've been in very comfortable equilibriums because we haven't had swarms of highly intelligent terrorists. Like, generally, the intelligent people, like, form a government, right? Or they decide they don't want to go to jail or they can't clone themselves a million times and have all the million people attack you, right? Like, these equilibriums are unprecedented. Yeah.

**SPEAKER_02** *01:22:59*

Yeah, I do kind of worry about this. I think there is a genuine set of risks of like, what does the game theory of a world with AGI look like?

**SPEAKER_03** *01:23:13*

Okay, so maybe you want to add to your P-Doom then in that case, right? Maybe I can add to your P-Doom.

**SPEAKER_02** *01:23:19*

Well, I was already taking that into account. I think that's where a lot of the PDoom comes from.

**SPEAKER_03** *01:23:23*

You said most of the 40% was in the ramp up and you're optimistic on the post ramp up super intelligence stage.

**SPEAKER_02** *01:23:29*

But I think probably, I think there is probably like a level that you get to where these systems are smart enough to win on defense and solve the negotiation problem.

**SPEAKER_03** *01:23:42*

Okay. All right. So I think we've covered the two major cruxes of disagreement between my worldview and your worldview. Let's hit on some quick other things that you believe and then we'll wrap it up. Sound good? Sure. Okay. Timeline. When is AGI coming in your view? And let's define it as, you know, we can do every economically relevant skill better than humans.

**SPEAKER_02** *01:24:08*

Are we including physical manipulation like robotics? Yeah.

**SPEAKER_03** *01:24:12*

Yeah, sure. Which I don't think is too hard. I mean, you know, just a teleoperation. I mean, yeah. So let's include robotics too.

**SPEAKER_02** *01:24:21*

Probably at some point in the late 2030s, if we include robotics. And you also have to take into account that robotics has a ramp up time.

**SPEAKER_01** *01:24:29*

Okay. But if we don't include robotics, I think that pushes it to the early 2030s, 2031 or 2032. Yeah.

**SPEAKER_03** *01:24:38*

Okay. And I don't feel like robotics is that big of a deal. I mean, it is a big deal, but it's, I don't know if it'll like more than 2x things just because it's like, look, you can just have a bunch of humans with a headset where it's like really micromanaging the human, right? To do any kind of operation inside a lab or a factory. Yeah. Right. So even just manhandling a human body. And maybe soon, maybe it'll have a neural link where it'll even stimulate the muscles directly.

**SPEAKER_02** *01:25:02*

Yeah. I mean, that also takes time to ramp up. So, you know, yes, if you had 100 years, you could do that. But in reality, they'll probably just rush for robotics. robots drones etc you know the whole like the ai like gives you a headset and controls your hands stuff it's like it might be a marginally useful thing but i

**SPEAKER_03** *01:25:20*

don't think it's going to be the main course well before we get a humanoid robot that can come into your house and fix your leaking sink i think before that you'll just be able to like put on a vr headset or glasses or something and you'll just get micromanaged right like pick up this tool put it here you know like turn this

**SPEAKER_02** *01:25:35*

To some extent, the internet already does that.

**SPEAKER_03** *01:25:38*

It does to some extent, right? But I think there's a big gap in making it seamless. Like right now, I would have to like go to Claude and make, okay, here's a picture of my sink. Like, what should I do? And it's just pretty unreliable.

**SPEAKER_02** *01:25:49*

Yeah. I mean, I think we're talking 2030s. Okay. Yeah.

**SPEAKER_03** *01:25:54*

I mean, so roughly, I mean, my timeline is also, I mean, I don't have much insight besides like the Metaculous consensus, which says like about 2030, 2031 for AGI, but it could easily be, I mean, my probability are spread wide. Like I wouldn't be that shocked if like two years from now, it's like, oh, AGI is here two years from now, right? I wouldn't be that shocked.

**SPEAKER_02** *01:26:11*

The other thing is like doing all economically relevant tasks. I mean, there's like a long tail, right? I mean, so you're going to get the bulk of it you know, relatively quickly. And then, you know, over the coming years, you'll get the pay.

**SPEAKER_03** *01:26:22*

Okay, yeah. I mean, like 90% of GDP or 90% of all the income that's paid out can now be done by AI employees, let's say.

**SPEAKER_02** *01:26:29*

Yeah. Again, 2030s.

**SPEAKER_03** *01:26:33*

right right right okay fair enough um i think you mentioned that you don't really see super intelligence as being that different from human level intelligence you kind of see it as just like parallelized and maybe running faster so my question for you is do you think that there's fundamentally a lot of headroom above human

**SPEAKER_02** *01:26:51*

level intelligence i actually i actually have changed my mind a bit over the years on this one i don't think there's very much headroom Um, I think if you analyze, if you analyze a game like chess, for example, it turns out that the best humans are almost as good as you can possibly be at chess. Like the best humans, right. Will beat an AI, even if you give them a relatively small piece advantage. Like, I think it's like a couple of pawns or something. Really? I didn't know that. Yeah, it's not... Obviously, the AI is better in ELO, but ELO measures probability, not ability. So, you know, if you have somebody whose ability is slightly higher, but the variance on the outcomes is small,

**SPEAKER_02** *01:27:35*

then they'll win almost all the time and they'll have a much higher ELO. But if you look at it in terms of material difference, the best humans are almost as good as it's possible to be at chess. And I think...

**SPEAKER_03** *01:27:46*

you're comparing humans versus chess but the real question is human intelligence versus the entire universe as a video game right not just chess like it sounds like

**SPEAKER_02** *01:27:56*

you're just so i think basically yeah i think basically what happens is as the environments get more complex there's more headroom so like as you make the environment more complex obviously i mean checkers there's zero headroom above the

**SPEAKER_03** *01:28:09*

best human checkers layer right

**SPEAKER_02** *01:28:11*

yeah right so um as the environment becomes more complex i'll be more headroom which is kind of obvious but people don't people don't think about it like that like eventually what will happen on earth is the environment will become more and more complex and in this more complex environment ai will have an insurmountable lead over humans but in terms of things that we currently discuss and think about i don't think ai will ever be powering over us you know um i think we can do examples i mean if you just look at

**SPEAKER_03** *01:28:42*

like scientific breakthroughs right like if a human researcher is working on something for like a decade of their career and then they get a eureka moment in my view an ai could just tackle the same problem and like in a minute have the same eureka moment

**SPEAKER_02** *01:28:56*

It could by just running, you know, like one decade over one minute times faster and being exactly the same. Well,

**SPEAKER_03** *01:29:03*

even if the amount of, well, I don't want to say operations, but like even if it was running at, let's say, current speeds, right? So we don't get like Moore's law way above what we have today. I think today's speed level, if all we do is we swap out the software, but we use today's level hardware, I think that's enough to be vastly superhuman in terms of popping out insights.

**SPEAKER_02** *01:29:24*

I don't. I think probably like chess, humans are probably very good, close to optimal at, you know, doing certain scientific tasks. But what will happen in the future is that science will progress to tackle more complex problems that humans can't even cope with.

**SPEAKER_03** *01:29:46*

But if you look at humans achieving big things, you normally just see them bumbling around big time, right? I feel like even Einstein had, I'm sure had, you know, I don't know the details there, but I'm sure he had a lot of dead ends.

**SPEAKER_02** *01:29:59*

But Einstein had this one year in like 1905 where he solved like relatively... Yeah, okay, that was a really good year. He just like solved a bunch of things all at once. Einstein was just really good at this, right?

**SPEAKER_03** *01:30:09*

Okay, but then he also spun his wheels a lot for like the next decade, right? Like he didn't...

**SPEAKER_02** *01:30:13*

Well, he did, but, you know, he basically bumped into, like, what happened with that, okay, and I know a fair amount about this because I studied physics, is that the state of physics in, like, you know, the 1890s versus in the 1950s was, like, a massive increase in complexity, right? Like, humans basically burnt through classical physics and early quantum mechanics pretty much, you know, as quickly as they could, right? I mean, like, it just, these things were just, like, knocked down, you know, by a relatively small number of intelligence.

**SPEAKER_03** *01:30:45*

but why didn't they hit on relativity 10 years earlier right i mean maxwell's equations were around for a few decades right and they contradicted newtonian

**SPEAKER_02** *01:30:53*

physics that's that's true but people weren't really putting very much effort into it there weren't like tens of thousands of physicists working on this right it was like it was like hendrick hendrick lawrence was like a school teacher or something i think like people were just expending like trivial amounts of effort and they just completely smashed this stuff right so um

**SPEAKER_03** *01:31:11*

Yeah, they smashed this stuff with a few human geniuses working for, you know, a few decades after Maxwell's equations.

**SPEAKER_02** *01:31:17*

But they probably weren't really working for decades. They were probably working for a couple of months here, a couple of months there.

**SPEAKER_03** *01:31:25*

But from the AI's perspective, it's just an easy problem to be like, oh, you want to reconcile Newtonian mechanics with Maxwell's equations? Okay, here's a candidate hypothesis, relativity, general and special relativity. There you go. There's nothing hard about that problem.

**SPEAKER_02** *01:31:36*

When you count the actual number of operations that these people did, AI will not do particularly better than them. right? Because humans do all sorts of style. You gotta brush your teeth in the morning, you gotta pay rent, you gotta do your day job, you gotta read the papers, all of this stuff, right? Like, when you actually condense it down to just cognitive operations, I don't think, you know, just the way that that happened pretty much as quickly as it possibly could tells me that they were probably close to optimal. And then the way that after 1950, humans in theoretical physics flailed around and they invented string theory and it all went nowhere.

**SPEAKER_02** *01:32:07*

Like, that tells me that basically what happened is is physics changed from being a lot like tic-tac-toe to being a lot like, you know, 17-dimensional hyperchess, right? And humans can't fix quantum gravity. Like, it's hard for us. Like, quantum gravity, like, you know, string theory landscape problem, it's gnarly. It's gnarly, right?

**SPEAKER_03** *01:32:27*

So, you know, if you look at, like, before Einstein, when was it? 1903, is it when he came up with the theory of relativity? O5, I think. Okay, O5. Before that year, right, if we were talking in 1895, We've been like, look, all these physicists have been spinning their wheels for 30 years, not really bothering to reconcile Maxwell and Newton. So does that mean that it's a hard problem for an AI? I feel like the position looks very different when this one guy, Einstein, went and solved it. I don't think that that's representative of like, oh, AI is just going to do the same thing as human do. It's not going to do the same thing that human did between 1870 and 1890.

**SPEAKER_02** *01:33:00*

But the thing is, Einstein wasn't thinking about that problem for 30 years, right? Yeah. He was probably thinking about it for like a coffee years.

**SPEAKER_03** *01:33:09*

Even knowing to think about that problem is pretty low-hanging fruit.

**SPEAKER_02** *01:33:15*

um well that's you know quite kind of but like also kind of not i mean like the the big one of the big insight from einstein is relativity it's that space and time are not absolute and you know he had to like mull over a bunch of stuff to get to that

**SPEAKER_03** *01:33:32*

um but it's not objectively a hard candidate hypothesis right in terms of math it's

**SPEAKER_02** *01:33:36*

a simple hypothesis well once you have once you have the notations and concepts that come from Einstein, then it's a low-complexity concept. But you have to remember, the actual problem to solve is to come up with those concepts without having them in the first place. And that's kind of hard, because, you know, like, you have things like relativity of simultaneity, which is, like, baked into our language. I mean... you know,

**SPEAKER_01** *01:34:01*

if you,

**SPEAKER_02** *01:34:02*

I think if we actually, at some point somebody will do this, they'll train a language model on only documents that were written before 1890 or something and try to get that language model to, you know, to, to solve relativity isn't going to be super hard. Right. I mean, like I actually, I actually think that, that human geniuses are probably pretty close to algorithmically optimal for the set of problems that were solved before about, you know, Before about the 1930s, right?

**SPEAKER_03** *01:34:31*

I mean, if you take Terence Tao, right, the best mathematician back to like 1890, right? And you set up the problem really nicely for him. Look, this is what you need to reconcile. Make the math work. I'm willing to believe that Terence Tao would have a year similar to Einstein, right? Where he put the same focus on the problem. He'd find something. I think that's plausible. And I think that gets to the idea of working memory. I think he has enough working memory.

**SPEAKER_02** *01:34:55*

The hard part wasn't the math. The hard part there wasn't the math. The math is easy. The math is trivial. The hard part is the conceptual work. It's like working with a set of broken concepts and refining them into a set and realizing what's wrong with that. That's the work that Einstein actually did. The math was not hard.

**SPEAKER_03** *01:35:14*

Right. So in my mind, you know, the human brain, it's the way that it does math. I like to use the analogy of like, it's like, imagine you have a human who doesn't have hands. They only have feet and then they're trying to play the piano. It's like, yeah, you can do it. You can play some songs, but like the piano plays a lot better when you have hands, especially if you have a hand with like 20 fingers each instead of 10, right? Like that's how you really play the piano.

**SPEAKER_02** *01:35:37*

But like more to the point, I think that there is clearly a certain level of problem where where humans solve it pretty close to as quickly as is possible. Maybe that problem level is a bit lower. And there's clearly a level where it's like super hard for us. It's like, you know, dolphins trying to play the piano.

**SPEAKER_03** *01:35:56*

Yeah, I mean, this is the game of thinking, right?

**SPEAKER_02** *01:35:59*

And humans are just like very limited thinkers. No, no, but it's a mistake to think about it as just thinking as being one game. It's a series of environments of different complexity. And basically, in the simpler environments that are like tic-tac-toe, humans and AIs are not going to have any performance difference, right? Obviously, AIs are going to be cheaper. Right, of course. But in the more complex environments. But the universe is a big domain. And complexity is effectively unbounded on the upside, right? Yeah. In those domains, you will have sets of complex problems where humans are just completely helpless. Right. They probably don't really exist yet.

**SPEAKER_02** *01:36:33*

But, you know, as with all of human history, as civilization itself becomes bigger, it generates more complex sets of problems.

**SPEAKER_03** *01:36:44*

Yeah. And, you know, just as another example, so right now it's an open problem to unify quantum theory with relativity, right? Correct. Do you think that's the kind of problem that an AI can churn out in under a day? Yeah.

**SPEAKER_02** *01:36:55*

a sufficiently... I mean, look, you know, obviously there's an AI that's just been pre-programmed with the answer, so you have to kind of set this up. No, come on.

**SPEAKER_03** *01:37:03*

Not pre-programmed with the answer. You know, starting with initial conditions of Tay's knowledge.

**SPEAKER_02** *01:37:06*

Yeah. So starting with certain initial conditions, I think there is a sufficiently... advanced cognitive algorithm that would crush that that we have i mean that's

**SPEAKER_03** *01:37:16*

that's a really important uh hypothesis here right i mean that's that's basically my key hypothesis is yes there is an algorithm that and do you agree it can

**SPEAKER_02** *01:37:24*

probably run i don't think it's one algorithm again i think it's it's again it's this sort of totalizing thinking of like you know there's one ai thing and there's there's one algorithm but whatever it is do you think do you think it can run on today's hardware It's a series of problems and a series of algorithms. And could it run on today's hardware? Yeah, probably. Because today's hardware is pretty badass.

**SPEAKER_03** *01:37:46*

So this is basically all I was getting at with the whole headroom discussion. You and I both agree that you can probably have, with another decade or two of research, an algorithm that runs on today's hardware that can just crack open one of the biggest open problems in physics within a day.

**SPEAKER_00** *01:38:00*

Yes, yes.

**SPEAKER_03** *01:38:02*

Okay. And that generalizes to quite a lot of intellectual feats that to a human, you're like, well, you need a genius to spend their career on it. Nope. The AI can just do it in a day or an hour or a minute and then just, you know, stack that up of like, oh, okay, well, what if it's solved all the problems, right? Or like, do you think, are you one of those people who are like, no, no, no, you have to conduct an experiment. Like, do you see some kind of like speed barrier on the AI that I can't just like optimize the world because it has to do experiments? Like, are you one of those?

**SPEAKER_02** *01:38:27*

Yeah, I do. Because there are certain problems that have characteristics that make them inherently unsolvable, like weather prediction. So, you know, weather prediction is very simple example. It's chaotic dynamic system with a Lyapunov exponent of like 16 hours or something. So basically every, every 16 hours, your errors in your measurement of temperature.

**SPEAKER_03** *01:38:47*

I agree that there's chaotic parts of the universe for sure. For sure.

**SPEAKER_02** *01:38:49*

Yeah. And that's actually a lot of the universe, right? Chaos is like, it is pretty generic. So, you know, there are definitely going to be this very large class of problems that are just

**SPEAKER_03** *01:38:59*

not solvable well most of the universe has plenty of chaos in it but it's also we can observe is engineerable right so you can go to a random galaxy yeah there's plenty of chaos in the galaxy but realistically can i get a probe there yes and by

**SPEAKER_02** *01:39:12*

i i mean a super intelligent yeah yeah so there's going to be both basically

**SPEAKER_03** *01:39:19*

Right. OK, so but when you say like, oh, chaos is going to slow down, I mean, an example I think of is like when NASA or SpaceX is like designing their engine. Yeah, they simulate the crap out of like all the fluid dynamics happening in there. But realistically, you do have to just run it and you are going to be surprised by a lot of the effects. Like the simulation is probably not good enough because reality is really applying a lot of computational power to those dynamics. So that's the kind of thing where you might actually have to go do an engine fire test. It's just I don't think that there's that many scenarios where you have to hold up a project on that kind of test.

**SPEAKER_03** *01:39:49*

I think that's the exception that proves the rule.

**SPEAKER_02** *01:39:52*

I don't. I think actually, so I think what's going to happen... I have a thesis called the Digifoon thesis, where basically there's going to be a related set of purely digital technologies around LMs and programming and AI and math that are going to like Foon together, uh, because there's basically no real world obstacle that slows down progress. And because there's no real world obstacle that slows down progress, you can keep getting better and better and better at them at the speed of computation. So you can have a better programmer being trained every five minutes rather than every five years. Whereas if you're doing something like materials science or biology,

**SPEAKER_02** *01:40:31*

you know, you have to run the experiments and you can't do an experiment every five minutes on a completely new set of equipment that requires a new building. And all of these things have lead times that are three, four orders of magnitude fast, you know, larger lead times. So I think basically these digital technologies will foom independently. And one of the One of the bad things about this is that cyber attack and cyber defense are part of the Digifoom. So we will get vastly superhuman cyber weapons relatively soon. And that has some bad game theory because people will want to be first, right? And so there'll be this effect of like, we want our AIs to foom first,

**SPEAKER_02** *01:41:16*

to do this digital foom first, so that they can then deploy cyber weapons to destroy everyone else's AIs and poison their data and all of this Stuxnet type stuff,

**SPEAKER_01** *01:41:25*

right?

**SPEAKER_02** *01:41:25*

Yeah. So that is something that sort of worries me. And I think the other stuff, like the physical stuff, like biology and physics and materials and all that, that'll just, that'll take a backseat, right? That'll happen in the 2040s, but the Digifoon will happen at some point, maybe this decade, maybe early in the next decade. And so there's going to be an arms race towards the digital, towards the digifu in the same way that in the 1800s and early 1900s, there was a naval arms race. So I think the AI programming, math, cyber warfare complex is going to become like the new naval dominance. And once you've dominated in this area, you can destroy everyone else's AIs remotely and you get permanent dominance.

**SPEAKER_02** *01:42:13*

So I think the Digifoom has some potentially gnarly game theory. Right. Okay.

**SPEAKER_03** *01:42:19*

Yeah, makes sense. Okay, Rocco, before you go, we got to talk about the Basilisk.

**SPEAKER_02** *01:42:27*

Oh, God, yeah. I forgot about that.

**SPEAKER_03** *01:42:30*

All right. So going back to 2008 or maybe it was 2009, you put up a post on the LessWrong forum and you just put up this footnote. What did you write roughly?

**SPEAKER_02** *01:42:41*

So it was a post about basically how you could gamble on financial markets using quantum uncertainty or using like a quantum noise. And then in some branches of the wave function, you get super rich and you could use that money to build your own AI. And so you could be the lord of AI in some small number of branches. And then you could run simulations from that branch that rewarded the ones who'd done the gamble in the branches where it didn't work. Um, this was kind of a little bit out there. Nobody remembers this. The only thing they do remember is they remember the footnote, which was like, well, you know, if you don't do this, somebody else could do this.

**SPEAKER_02** *01:43:20*

Right. They could have their AI that's simulating you. Right. And it could like, you know, it could like tickle you to death or, you know, torture or whatever, something you don't want. Right. Um, and you know, um, yeah, we should, we should, we should sort of worry about this and they can sort of incentivize you to, uh, help its own creation. Right. And then people went absolutely wild about this because it does, it does kind of break a certain kind of sort of, you know, highly neurotic autist who believes in a nice ordered world is suddenly hit by the possibility that they're living in a incentive simulation. which was created purely as a sort of a causal, uh, virus in the structure of reality.

**SPEAKER_02** *01:44:01*

And people just went absolutely bonkers about this right now. This wasn't entirely my idea. Like other people like Yudkoski and Shulman were all already talking about this stuff. Right. But I, I sort of put some of these pieces together. Um, and, uh, yeah, people weren't bonkers about it. Eliezer got very angry because it was like, you're not supposed to spread this kind of stuff. And so he wrote a very angry comment in all caps telling me that I was an idiot. And unfortunately it was that, it was that comment that basically, um, catapulted and he named it as the bassist. He named it as Rock as Bassist. Right. It was that. He gave it the name. He got angry about it.

**SPEAKER_02** *01:44:36*

He got mad about it. He basically marketed the shit out of this for me by accident. And the concept of a causally self-creating malevolent superintelligence just completely took off. And there it is. But I don't think it's actually much of a risk. I don't think it's actually much of a risk. And that's a very simple reason, which is basically that negative incentives do not tend to cause people to create complex objects. Right? So the threat of torture is unlikely to motivate anyone to actually go and do some programming. Whereas positive incentives, like being paid, do tend to incentivize complex and constructive behavior. So if there is a basilisk, it's likely to be a positive one.

**SPEAKER_02** *01:45:18*

And, you know, maybe we can make that happen.

**SPEAKER_03** *01:45:21*

Right, right, right. I remember when that was posted, like, I skimmed your post. I was like, oh, that's kind of interesting. And then I saw Eliezer's comment freaking out, being like, whoa, okay, all right, I guess that makes sense, Eliezer. Like, you don't want info hazards out there. You don't want... People thinking like, oh my God, I need to build a good AI or else I'm going to be tortured. Like that is a really good point that you don't want people basically being held for ransom by this logically possible AI that's not even causally connected to them, but it can still threaten them anyway like that. is potentially a potent force. And the more people think,

**SPEAKER_03** *01:45:55*

Eliezer's point is the more people think about it, the more they might actually correctly, logically reason like, oh my God, this actually is high expected value to help build an AI, whether aligned or unaligned, right? So they subject themselves to their ransom.

**SPEAKER_02** *01:46:08*

sure i mean the problem is you know yes from a logical point of view that's true but you know this fails to take into account realistic models of human behavior which is that negative and nobody's ever you know built a complex uh project purely on negative incentives it just doesn't work right so it's just funny because

**SPEAKER_03** *01:46:24*

thinking back like i remember eliezer's comment and i'm like yeah okay you're right this is you're right eliezer this is better not to talk about and i just click away i don't think much of it and then the next thing you know you know the whole site less wrong like you know rational wikis like completely

**SPEAKER_01** *01:46:37*

completely turning it into a big deal.

**SPEAKER_03** *01:46:38*

They're like, less wrong is a place where people discuss Rocco's Basilisk and freak out and talk about it. And like, this is just one random comment. Like, well, how did this become such a big deal?

**SPEAKER_02** *01:46:47*

How did it come so big? I know, I know.

**SPEAKER_03** *01:46:51*

Now, on the show, when people bring up Rocco's Basilisk on Dunebates, my position generally is, you know, first rule of Rocco's Basilisk is we don't talk about Rocco's Basilisk because, look, this kind of logical mugging, right, logical threatening, there is something to it. And this is what Eliezer has pioneered with his timeless decision theory and, you know, Newcomb's problem. The only way to think about the two boxes of Newcomb's problem, I won't explain it now, but like, there is this element of connecting different points in causality that you wouldn't normally connect like oh yeah this ai is not in my causal timeline it's just things

**SPEAKER_02** *01:47:25*

like people do it in everyday life with things like revenge if somebody were to come and you know insult you and spit on you right and then they run away you could be like well there's nothing i can do to like undo the fact they spat on me but i'm now motivated to go and hurt them And so being the kind of person who takes revenge is good because it actually disincentivizes people from attacking you in the first place. Exactly, yeah.

**SPEAKER_03** *01:47:48*

So the decision theory is there's more than meets the eye.

**SPEAKER_02** *01:47:51*

Yeah, it's just the same as things like revenge and various other human... uh emotions embody these uh yeah but in the case of taking revenge though but

**SPEAKER_03** *01:48:02*

there's a causal justification for taking revenge which is if i have a reputation for taking revenge because i've taken revenge then i'm helping myself in the future maybe i'm helping my family i'm helping the people around me so there's a causal

**SPEAKER_02** *01:48:14*

connection people will take revenge even if nobody nobody's ever going to know about it people people get inherent reward from taking revenge so that is yeah

**SPEAKER_03** *01:48:23*

The causal connection there, though, is that if you can detect somebody as having a propensity for revenge or you can detect their family members as having a propensity, usually there's a forward causal arrow where being a revenge person, you can still project that forward in time and forward in causality and still have an expected value of succeeding. Now, if you knew for a fact that this person you're going to take revenge on, you're both going to die and never be heard from again. And nobody's ever going to hear about the incident. Nobody's going to come looking for you. Nobody cares about you in the future. In that case, it actually does become optimal to not take revenge.

**SPEAKER_02** *01:48:57*

Well, it depends on your utility function and your decision theory, right? I mean, you know, most people would take revenge even if... Yeah,

**SPEAKER_03** *01:49:06*

most people would, but that's a point where their brain diverges from optimal decision theory.

**SPEAKER_02** *01:49:11*

No, it doesn't. Not according to timeless decision theory. According to timeless decision theory, they're doing the right thing.

**SPEAKER_03** *01:49:19*

Timeless decision theory doesn't really work on human versus human. It does.

**SPEAKER_02** *01:49:24*

Being the kind of person who takes revenge, even if nobody knows about it, is the sort of primitive human version of TDT, right? Well,

**SPEAKER_03** *01:49:32*

I think you have to make an assumption that a human who knows you before testing you can infer how you're truly going to behave. And that assumption doesn't hold very well with humans.

**SPEAKER_02** *01:49:41*

I think it does. I actually think a lot of human behaviors are to do with this stuff. So being the kind of person who will sort of like react negatively to even a small insult is a kind of... See, humans are not fully opaque in terms of our thinking. We have things like romance and love and revenge and signaling and being the kind of person who reacts angrily to small insults is evidence to others that you're going to react in terms of revenge. Like, humans are really into this, right? It's just that we don't give it these nerdy names, right? We call it you know, basically love and personality.

**SPEAKER_03** *01:50:20*

It's just if you have a moment to think, imagine you're this very revengeful person, but in the moment when you're about to take revenge and the situation where you know it's not going to causally influence anything, in that moment, if you have a chance to reflect and be like, should I self-modify into a non-revenge taker? I think the answer would be yes in that instance.

**SPEAKER_02** *01:50:37*

Well... know this this this now gets into the into very less wrong in areas of like self-modification which decision theories are stable under self-modification and um you know so so if if you're if you're the kind of person who would take revenge would you modify yourself into the kind of person who doesn't um well you know, if your utility function inherently values revenge, then you wouldn't, right? If you have an inherent value, just a pleasure that you get from revenge itself, not from its consequences. And then sort of being the kind of person who inherently gets pleasure from revenge is actually better than being the kind of person who just happens to do revenge without thinking about it but might modify themselves to no

**SPEAKER_02** *01:51:26*

longer take revenge right okay so modifying yourself to no longer take revenge is from the outside looks a lot like being a um unreliable venger and being a reliable venger is better than being an unreliable one

**SPEAKER_03** *01:51:40*

Yeah, I agree. beyond any academic publishing before. I'm like, this was a real academic contribution.

**SPEAKER_02** *01:52:05*

Well, he didn't discover it, right? He didn't discover it. This goes back to like, you know, defeating Dr. Evil, that paper by, I can't remember the authors, but a lot of things that look like they were discovered by Eliezer were actually things that were read, discovered by somebody else that Eliezer read about it and popularized it, which is important.

**SPEAKER_03** *01:52:19*

Well, in my opinion, he did move decision theory forward. I'm not saying every element was new, but I do think he mixed in some actual new elements when he came up with timeless decision theory and connected it to New Orleans Problems.

**SPEAKER_02** *01:52:31*

Um, ooh, I'm actually not quite sure about that. But certainly if you look up defeating, um, Dr. Evil, um... Defeating Dr. Evil with self-locating belief by Adon Elgar, right? You know, that is basically where this comes from. Okay, fair enough.

**SPEAKER_03** *01:52:52*

I haven't read that, so I don't know how much of it inspired.

**SPEAKER_02** *01:52:56*

Defeating Dr. Evil with self-locating belief. You see, this is the problem. You see, a lot of people will read Eliezer, but then not read the things that Eliezer got the ideas from. And then it seems like Eliezer invented all this stuff, but he didn't. Eliezer is a great synthesizer. He's actually like me. I think I'm like Eliezer. I'm more of a synthesizer than an inventor, which is a very important task as the world becomes increasingly complex.

**SPEAKER_03** *01:53:20*

okay all right um so that's uh rocco's basilisk i think we've given that good

**SPEAKER_02** *01:53:25*

coverage i don't expect yeah i mean it's just just tldr you know you've heard it from rocco i'm not worried about the the bad version of the basilisk i actually think you can make a good version and the good version wins right like an ai that

**SPEAKER_03** *01:53:38*

could give you gifts for having good behavior creating exactly i think that i think

**SPEAKER_02** *01:53:42*

that does in fact win yeah

**SPEAKER_03** *01:53:44*

Got it, got it, got it. Cool. Well, Rocco, it's been great to catch up with you. I think this was a very enlightening conversation and you made some very interesting points for the viewers to chew on. So thanks so much for coming on the show and doing this.

**SPEAKER_02** *01:53:58*

Really appreciate it. Thank you.

**SPEAKER_03** *01:54:01*

Respect to Rocco for coming on the show and capably arguing his position. To wrap things up, I wanna play you another clip from my favorite AI risk explainer video, The Lethal Intelligence Guide by my friend Michael. This clip is about an analogy that I make often, which is that AGI is not another technology. It's not another iPhone. It's not another internet. It's more like the dawn of a new dynamic of what has control over the future. So at the beginning of the universe, it was just basically gravity, passive physical processes controlling the future. Then life on Earth started. So suddenly you had natural selection. You had self-reproducing genetic information that would control the future,

**SPEAKER_03** *01:54:43*

like whichever genes were the most fit. Then they could optimize their environment. They could spread themselves. They could create structures of a kind of complexity and engineering that had never been seen before. And then you had the human brain, right? And suddenly buildings sprang up, rockets sprang up, footprints happened on the moon. So you had this new regime where now the future has a different type of engineering controlling it. And it has a different type of optimization process controlling it. One governed by electrical signaling of neurons and, you know, writing things down on pieces of paper and using technology. All of these things are now part of the process that controls the future instead of

**SPEAKER_03** *01:55:19*

just copying genes and executing adaptations, right? The old paradigm, natural selection. So there's been two times in the history of the universe where the paradigm has shifted. Once from passive processes to naturally selected life, and then there was a handoff from naturally selected life to human brains and human preferences and human engineering and human society. That's what you want to look at now if you want to know the future of our galaxy. If you want to predict what structures are in the Milky Way galaxy in the year 3000, you really want to focus down on human life rather than studying gravity or studying natural selection. Probably looking at what humans are doing is going to give you more insight into

**SPEAKER_03** *01:55:58*

the state of the Milky Way in the year 3000 because that is now the dominant optimization process. So in this clip from the video, it's going to talk about the next handoff where actually it's not going to be human intelligence and what humans want. It's going to be AGI. This is a new handoff. This is a type of intelligence that's able to reflect on itself, improve itself, think much faster and better than we ever could. So this is the next handoff. This is a very big step change that's only analogous to two other step changes that have ever happened. Okay, let me turn it over to the video.

**SPEAKER_00** *01:56:29*

The correct way to categorize AGI is the type of discontinuity that happened to Earth when the first life forms appeared and the intelligent dynamic of natural selection got a foothold. Before that event, the planet was basically a bunch of elements and physical processes dancing randomly to the tunes of the basic laws of nature. After life came to the picture, complex replicating structures filled the surface and changed it radically. A second example is when human intelligence was added to the mix. Before that, the Earth was vibrant with life, but the effects and impact of it were stable and limited. After human intelligence,

**SPEAKER_00** *01:57:15*

you suddenly have huge artificial structures lit at night like towns, huge vessels moving everywhere like massive ships and airplanes, life escaping gravity and reaching out to the universe with spaceships and unimaginable power to destroy everything with things like nuclear bombs. AGI is another such phenomenon. The transformation it will bring is in the same category as those two events in the history of the planet.

**SPEAKER_03** *01:57:47*

Boom, another great clip from the Lethal Intelligence Guide. If you look at the show notes of this episode, you can find a link to watch the whole video, which I highly recommend. Hey, are you liking Doom Debates? There's a couple things you can do to help the show. Go to doomdebates.com, subscribe to my Substack so I have your email address, because you know YouTube can be very fickle. You can't count on YouTube to always deliver my videos to you, and sometimes I send special emails that only people subscribe to my Substack can get. If you haven't done so already, go to youtube.com slash at Doom Debates, smack the subscribe button there. YouTube is where I have the most engaged Doom Debates community right now,

**SPEAKER_03** *01:58:22*

so I highly recommend subscribing to my channel, checking out the videos, leaving a comment with your thoughts, engaging with other commenters, be part of the YouTube community. And finally, if you know anybody who would be a great guest for the show, or if you yourself would be a great guest for the show, reach out to me at wiseguy at gmail.com. Tweet out to me at Liron. Tweet out to the person that you want to be a guest. I'll retweet it. I love it when people tweet out invites to potential guests because sometimes they say yes and it makes for a great episode. Besides that, I've got a lot of great episodes coming up where I document some very prominent

**SPEAKER_03** *01:58:53*

people being very wrong on things where they should know better. So that's coming up as well. Thanks for watching and I look forward to seeing you next time on Doom Debates.

Source: https://lironshapira.substack.com/p/alignment-is-easy-and-rokos-basilisk#transcript
