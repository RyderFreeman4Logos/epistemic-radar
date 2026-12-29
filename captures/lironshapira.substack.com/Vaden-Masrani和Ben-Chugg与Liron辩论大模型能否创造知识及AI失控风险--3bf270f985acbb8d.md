# Summary

Vaden Masrani和Ben Chugg质疑大模型能否像人一样持续创造知识。Liron提出，若模型写的单口喜剧能稳定胜过喜爱的演员，能否算作创造力的证据？三人讨论哪些观察会改变各自判断，继而争论从工具到自主行动者的距离，以及目标不同的AI是否都会争取更多资源。

Source: https://lironshapira.substack.com/p/ai-doom-debate-vaden-masrani-and#transcript


---

# AI Doom Debate: Vaden Masrani & Ben Chugg vs. Liron Shapira

Doom Debates · 2024-11-19

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_02** *00:00:00*

The issue is that if we could give you like necessary and sufficient conditions for exactly what constituted knowledge, it would be much easier to like program it or something. This is one of the giant mysteries.

**SPEAKER_01** *00:00:18*

Welcome back to Doom Debates. I got returning champions here, Vaden, Misrani, and Ben Chug. We're doing a part two. Part one from a couple weeks ago was pretty popular. A lot of people agreed with both sides. It was kind of controversial. If you're one of the people who thinks it's controversial, just don't be a dick. If you're being a dick, you're going to get blocked, so heads up about that. And yeah, let's just go around the horn, Vayden and then Ben. Just introduce yourselves again and really quickly summarize your position. And then we'll dive in today focusing on AI Doom. Yeah, my name is Vaden. I'm one of two co-hosts for the Increments podcast, the first episode with Doom Debates.

**SPEAKER_01** *00:00:58*

We talked a lot about Bayesian epistemology, and I guess today we're talking more about superintelligence. My position is that I'm not worried about the Doom scenarios. I am worried about just standard things to be worried about with regards to technology, like it being misused by authoritarians, for example, and military applications. So that's my position, and looking forward to chatting.

*00:01:20*

Yeah.

**SPEAKER_02** *00:01:21*

Yeah, I'm Ben, doing a PhD in stats and machine learning. Excited to chat again. First conversation was great. It was a lot of fun. Definitely rubbed some people the wrong way, but I think all three of us had a blast. So that's the most important thing.

**SPEAKER_00** *00:01:33*

I learned,

**SPEAKER_02** *00:01:34*

I guess, that I smile too much in a way that perhaps comes across as slightly mocking, which I promise I'm not trying to do. I tend to be a happy, smiley person. So if I'm smiling, it's not because I'm trying to mock your argument. It's because I'm enjoying the dynamic. So anyway...

**SPEAKER_01** *00:01:52*

And I've come back from two weeks of manners training and hopefully it'll be much better than last time. All right, yeah, sounds great, guys. And, of course, viewers know my position. I have a P-Doom of, like, 50% by 2040. I'm very worried. I think that society is kind of sleepwalking into Doom. You know my epistemology views from part one. My background is in computer science and doing small startups. Currently working on one now. And yeah, all right. So that's, we got the background out of the way. So today we're going to mostly focus on the AI doom argument. So I guess I will kind of present it in a pretty classic Eliezer Yudkowsky fashion, but without necessarily like a bunch of math or all the technical details,

**SPEAKER_01** *00:02:39*

because I think it's a pretty simple argument, right? So even just hitting on the simple points might already lead to some clashes. So Yeah, I guess just to start from the beginning, if I were to zoom all the way out, like, why are we doomed? You could say it's just two steps. Step one, it looks like super intelligent AI is coming soon. Step two, most super intelligent AI scenarios seem to go very badly. Let's do the two parts of the argument. So maybe I'll put it to you, Vaden. Are you at least following part one that it seems like super intelligent AI is coming soon? Well, could you spell that out more? I feel like that's what we're here to be persuaded about.

**SPEAKER_01** *00:03:20*

All right, yeah, so let's spell it out. So AGI is a term that's getting thrown around a lot, artificial general intelligence. I think a consensus definition is something like it's an AI that can do all the different economically relevant skills. as good as most humans, let's say like a human with 120 IQ. So maybe not like the best human in the world, but like if you look at the job market, it can beat like most humans at it who are currently employed at that job. So across the board, once we have AI can do that, that would be a threshold called AGI. I personally go a little bit farther and I'm like, well, there's going to be ways in which it's even more threatening and more powerful than that.

**SPEAKER_01** *00:03:57*

So even if you just take an AI that meets a definition of an AGI, just imagine that it thinks 10,000 times faster than a human. And of course, it can replicate itself. And it doesn't have the constraint of a body and a metabolism. So if it needs to use gigawatts of energy, it just uses gigawatts of energy, right? So already, in many ways, it's just transcending the kind of limitations that you normally see in a human. So that's basically the scenario when I say super dodge. And actually there's one more magic dust that I like to sprinkle in. I don't think it's a super load-bearing claim, but it's just the idea of like, not only will it be human level and really fast and really high energy,

**SPEAKER_01** *00:04:30*

but also it'll just be smarter, right? So there's not really such a thing as like a 300 IQ, but... something along those lines like it will just be able to have flashes of insight that even Einstein couldn't even dream of having so I think that's another element worth thinking about too so that's what I mean by superintelligence and I think that that is coming in the next few decades if not faster what do you think

**SPEAKER_02** *00:04:55*

Good. So yeah, I think you are correct to identify part one and part two here. And I think we're going to get stuck on part one. So I want to say that there is very little reason to think that deep learning as currently instantiated is going to lead to AGI. And so I think we'll end up probably talking a lot about the specific technology of LLMs and deep learning and generative models. And I think, yeah, my position, and I'm sure Baden's position as well, is that this is not sort of on the path to AGI. And there's not too much reason to think if we keep pushing in this direction, we'll get AGI in the next few years, the next decade or something.

**SPEAKER_01** *00:05:34*

Maybe something to add to that. So I agree with Ben. I just want to plant a flag for the listeners and for this conversation that maybe the two sides are viewing the question from different vantage points. Because I think when you say that superintelligence is coming, you're taking more of a, and correct me if I'm wrong here, taking more of an outsider view, which is looking at the trends, looking at the fact that previously we couldn't We didn't have LLMs, and now we have LLMs. And LLMs seemingly are this miraculous thing that can come up with any explanation you ask for it. When you write into it, it can control your computer. It can do all sorts of cool stuff.

**SPEAKER_01** *00:06:12*

So that's maybe like the outsider view. And then the insider view, the way that Ben and I are thinking about it, is the specific technologies that underlie LLMs. How do they work? And is there any reason to think that gradient descent on training data is going to get us to these Dooms scenarios? And so please correct me if I'm wrong, but I just want to flag that I think a lot of the tension here is that Ben and I are going to be talking specifically about how these systems work and why we don't think that just making them better is going to get to the scenarios that you're describing. And so that's just maybe some useful tension. Yes, and to clarify, you know,

**SPEAKER_01** *00:06:48*

my claim isn't that a particular architecture that you have in mind is going to scale in a particular way to get to AGI, but just somehow our whole species, using the might of all our different engineering approaches in parallel, is somehow going to cross the AGI threshold. So it's possible that your own extrapolation of a particular architecture just isn't the right thing to be looking at and extrapolating, right? Well, so the whole human might has been trying to get fusion for 35 years, and we haven't really been able to do that. So there's lots of technologies that we have been able to do, and quantum computing is another example of, at least like Sabrina Hoffsfelder is claiming that it's stalling.

**SPEAKER_01** *00:07:26*

So just because humans want something does not mean we necessarily will get it, is my point. Yeah. Fair point. Okay, so you guys are both resistant on part one that superintelligence is coming soon. And this is what I would call getting off early on the Doom train. Although, there are even earlier stops than that. So let me even back up on the Doom train. Do you think that superintelligence will ever happen? Let's say if we had 10,000 years to build it, will we get there eventually?

**SPEAKER_02** *00:07:56*

Yeah. Yeah, I think there's nothing like building super intelligence. I view as like a problem and well, OK, sorry, let me take a step back. It depends what you mean by super intelligence, I suppose. I'll say that there's nothing I think in the laws of physics that prohibit us from building something that is human like in its generality. And then we can argue about how many steps up the ladder from humans there are, if you will. I think we might differ a bit. on that specific claim. But insofar, you know, insofar as the claim is just about the possibility of building something that's as general and creative and insightful as the human mind can be at its best,

**SPEAKER_02** *00:08:35*

then I think there's nothing that's prohibiting us from understanding how to do that. So, yeah, something like that is possible.

**SPEAKER_01** *00:08:44*

If we had 10,000 years of building, could we at least get something that's like an Elon Musk brain in a computer, Elon Musk level brain in terms of all the different skills that he has, running at 10,000 times Elon Musk's speed, and also there's millions of copies, and also they have tons of energy powering them. The only thing that I know for sure is that it has to be possible to arrange physical material in such a way that we get human-level intelligence. That's the only existence proof that we currently have. My scenario is still human-level intelligence, but it's with these modifications as to speed and energy. So I can't obviously rule it out. Anything is possible, but that doesn't get us too much, right?

**SPEAKER_01** *00:09:33*

All sorts of things are possible, but I'm not terrified of it. I just want to see how early off the Doom train do you get off, right? Yeah, okay. That's possible. I don't get off there. Sure. Okay. All right. So it sounds like you're kind of, if I was saying we're going to, not we're going to be doing, but if I was saying we're going to have at least AGI that has a lot of speed and abilities, right? Like collaboration abilities, right? Because if you imagine like a million Elon Musk brains that are all like very fast, Like, I think you guys would kind of agree that there is a significant risk of like a nation state of these AGI's in 10,000 years, right?

**SPEAKER_01** *00:10:08*

So that could be like a starting point.

**SPEAKER_02** *00:10:12*

I think it's unlikely we go from zero to building something like that. So I think a much more likely scenario is like, we're also getting smarter alongside these things right and sort of we become intertwined with this technology in some way and there's no significant discrete difference between us and them at this point uh i'm wary a bit about arguing with these super abstract scenarios but for the purposes of you know not being difficult uh then sure let me let me say that that seems possible to me can i

**SPEAKER_01** *00:10:43*

Yeah, and can I just flag that there's, at least from my perspective, a major difference between me saying it's not impossible and then later on some saying that there's a significant risk of. So I don't know, I can't say that there's a significant risk of any of these things. I don't think probability can be used in that fashion. All I can say is that there's nothing in the laws of physics that rule out the scenarios that you're describing. But I wouldn't want to make the further step, which is... Thus, there is a significant risk of. That I think is not justified.

**SPEAKER_02** *00:11:17*

Okay. Maybe let me just inject this perspective on the conversation that I often struggle with when I'm talking with people who hold the opposite position on AI than me. And I think for someone like me, there's sometimes like a Kafkaesque quality to arguing against AI doom, where it's never quite clear what I'm supposed to be arguing against. So there are two, I think, specific claims that get made that I think should be, that are different claims and should be treated separately, but often get intertwined in unhelpful ways. So one is sort of that LLMs, or let me not say LLMs, let me just say like generative deep learning, uh if we keep going down this path we're gonna get AGI uh and that's when I think

**SPEAKER_02** *00:12:04*

Baden and I want to talk about the specifics and then there's sort of this like death by abstract super intelligence view on things where now we've sort of left the details of specific technologies and we start talking about uh you know yeah Elon Musk style brains running at thousand uh speed of our current brains etc the latter thing you're talking about is kind of like my part too right Sure, sure. I'm just saying I think there's this tendency in these conversations to jump between... No, it's... Sorry, go ahead.

**SPEAKER_01** *00:12:32*

Sorry, it's different than your part two. So your part two was that most scenarios go badly. Ben is making a different point, which is that all of these scenarios are not tethered to reality at all, and we can just come up with an infinite number of them because they're not grounded on any of the current technology. Okay, yeah, my part two is about how once we have a super intelligence, just like thinking of the possibility of having a super intelligence here soon seems like it's not going to go well. And I think what Ben just said is like, he finds it hard to even have that conversation. So I think that's the connection.

**SPEAKER_02** *00:13:06*

um sure yeah i i guess i just want to say that i think there's like this unhelpful move that can be sometimes made where uh we can start talking about you know progress in deep learning and that's the thing we can discuss and we can talk about uh tick uh the techniques of the trade and like what the limits are of these sort of techniques and then once we run out of answers there i think there's this pivot that's often made to like well now let's start imagining this abstract super intelligence and so you can sort of offload the difficulties of not knowing what's going to happen in either of these two domains. You can switch when it's convenient, perhaps.

**SPEAKER_02** *00:13:40*

And I just want to be wary of doing that in this sort of conversation. And so I guess I'd maybe turn the question back around on you and ask, to what extent are you specifically worried about deep learning as it exists now and how you envision the next few years going?

**SPEAKER_01** *00:13:58*

I'm worried that it's true what you guys were saying before where my view is a little bit outside, where I think about it from the perspective of what is intelligence. So an analogy would be like if I was looking at a heat engine or just any kind of physical engine converting energy into useful work. And it's like, look, I don't even know this engine's design. I don't know how you put the pieces together to make the engine do what it's doing. But I know about the concept of thermodynamic work, right? I know what it means to put energy in and get useful work out. And I'm just noticing, oh, the engines are becoming more efficient. And I know what it means to have an ideally efficient engine.

**SPEAKER_01** *00:14:35*

And I know how impressive it is to approach that ideal. And so I'm having a similar, you could even call it a black box perspective or an input-output perspective where it's like, look, I know what intelligence is. Intelligence has to do with being able to optimize outcomes. I know that we live in a universe that supports a high degree of intelligence and a high degree of engineering from an intelligence, a very hackable universe. And what I'm seeing is intelligences coming out that are hitting higher and higher milestones in terms of being broader than ever and deeper, like optimizing more powerfully across a broader range of things. And so from my black box view,

**SPEAKER_01** *00:15:11*

I'm extrapolating, well, if they got even broader and even deeper, we as humans would be powerless because our own brains are not as broad and deep in terms of optimizing the universe. So that whole worldview is independent of like, oh, well, we got the LLM to like output some silent tokens, right? That's like a much more zoomed in worldview of like how a particular architecture is working. And I'm saying, look, the architecture is whatever it is. We just have a lot of momentum on some trend. So what's wrong with the following analogy here? Someone looks at the rate of progress, not with regards to intelligence, but with regards to how fast we can travel.

**SPEAKER_01** *00:15:47*

So first it was horses, and then it was cars, and then it was planes. And then someone just extrapolates out and says, oh my god, soon we're going to have a quarter of the speed of light travel, and then 99% speed of light travel, and just keep extrapolating, going, going, going. I do extrapolate that for any intelligent civilization. But would you do that with speed, though? Or would you recognize that with speed, that there's physical limits? I see. OK. The analogous extrapolation is that I think any intelligent civilization will be able to go a pretty high fraction of the speed of light. Because this is the other thing that I struggle with in these kinds of

**SPEAKER_01** *00:16:23*

conversations is that the way that it sounds to my ear is that intelligence is just this magic potion that can allow any entity to do whatever it wants in an omnipotent way. Humans are intelligent, but yet we can do very few things because there are, say, funding limitations and there are You have to have the right idea. And if you don't have the right idea about how to make cold fusion work, even though theoretically it's possible, it's not going to get built. The problems that these intelligences are trying to solve themselves get harder and requires more intelligence to solve them. And thus, I don't see any reason to believe that if you just keep tuning up intelligence,

**SPEAKER_01** *00:17:01*

we can just get anything that we want. And so maybe just persuade me of that because it just sounds mystical. Let me give you some perspective, right? Imagine we're having this... this conversation in ancient Rome, right? And you could be like, look, I get that intelligence is powerful. I mean, look at all this cool stuff we've built, aqueducts, whatever, right? But like, you gotta, there are limits, right? Like humans at the end of the day, there's gonna be energy limits, there's gonna be funding limits, right? So you could be having this discussion as an ancient Roman Whereas you lack the perspective that 2000 years in the future, there's going to be a freaking starship rocket.

**SPEAKER_01** *00:17:34*

Right. And it's going to be like landing and having like ridiculous amounts of energy. Right. And having the power to have a space program that looks like Mars is a plausible thing it's going to get to. Right. And so, yes, we should have perspective. It's just that the walls, right, the ceiling are just ridiculously high. For some things, but not for everything. Like we haven't figured out how to solve war or poverty, or there's all sorts of problems that still exist. And I know you're gonna say, well, we just don't have enough intelligence. And I guess I'm just saying, maybe that's just a fundamental intuition difference between us. But- What do you think about the perspective?

**SPEAKER_01** *00:18:09*

Can you make an analogy of like, look, the way that we kind of impressed the ancient Romans in terms of what they would think is like a feasible thing that intelligence can do? Don't you think we might be similarly impressed by what the equivalent of another 2000 years of human civilization, but sped up, right? Don't you expect to be similarly impressed? But I think of intelligence as a collective thing, and I also think of it as a slow thing. And I think of it not as just one agent's ability to do whatever it wants, but this distributed network of people all working and collaborating to slowly improve the world. And it took 2000 years to get from ancient Rome to here.

**SPEAKER_01** *00:18:46*

And that's amazing. But just because that... that chasm has been jumped and we've made a lot of progress doesn't mean necessarily that we'll be able to create super intelligent things that will take us 99% of the speed of light. Like that just seems to me to be a huge stretch. And I can talk more about maybe the differences between how you and I think about intelligence because I don't think of intelligence as just the ability to optimize whatever thing we want to optimize i think of it in a very different fashion um but i just want to flag that just because there was progress in the past doesn't mean we can necessarily inevitably assume that there will be an

**SPEAKER_01** *00:19:20*

unbounded amount of progress in the future um yeah let me give you a concrete question let's make this feel a little more concrete do you think that in 10 000 more years of civilizational progress even without super intelligent Do you think there's a good chance that we could make a set of space probes, just like a bunch of tiny space probes, that somehow get themselves up to going 1% of the speed of light and somehow land on some faraway galaxy when the speed has been something like 1% of the speed of light? Is that a plausible scenario? It's possible. It's possible in the sense that it would depend if people want to do that, if there's some reason to make the space probes.

**SPEAKER_01** *00:19:59*

There's a myriad of different engineering projects and scientific problems that people want to work on that just completely lose interest because of funding reasons, because of banal. They can't figure out the right way to organize the engineering project. So all of this stuff, my answer is always going to be, it's not impossible, but I don't know if it makes any sense at all to assign some sort of number to it. And this ties us back to the Bayesian epistemology stuff. Just to pump your intuition, if you say an ancient Roman, like, hey, Do you think that somebody could just have like an entire castle's volume worth of rice grains, like perfectly good edible rice grains,

**SPEAKER_01** *00:20:38*

just like thrown into a ditch? And they could be like, that's like such a weird scenario. Like you have to assume that they'd like want to do that and they invest resources in that. Whereas fast forward to 2024, I can probably charge on my credit card, right? Rice is probably cheap enough where I could probably just get somebody to deliver a castle's worth of rice to me and it's not going to cost me that many thousands of dollars. It's just like not a big deal. So there's this idea of civilization and intelligence just raising the bar of, yeah, a lot of these things are just not a big deal once you advance a certain amount.

**SPEAKER_02** *00:21:05*

Okay, wait, wait, wait. Let me just try and interpolate between this disagreement a bit. So, Vaden's claim, obviously, correct me if I'm wrong, Vaden's claim is not that we won't be able to accomplish amazing things in the future if we want to, right? And if civilization keeps... progressing, keeps developing our science, keeps exploring the universe. There's no telling what kinds of things we can do. And I'm ready to sign off on you that we can't even imagine some of those things right now. That's why the future is so open and exciting. So I think there's no disagreement or rather it's not as if we are sitting here claiming that we're, this is it. We've achieved the apotheosis of humanity.

**SPEAKER_02** *00:21:44*

There's nowhere to go from here. All the technology we have now is sort of where we're stuck. So we're definitely not saying that. I think Vaden is more making the claim that on his view and on my view, generating knowledge is hard in some sense. So it requires a lot of work and it requires also conflict between different agents. And so this sort of view where there's just this one abstract super intelligence that can recursively self-improve and generate as much knowledge as possible, do whatever it wants almost immediately, solve any problem, any obstacle that is in front of it is on our view sort of just an incorrect view of how intelligence and problem solving work.

**SPEAKER_02** *00:22:29*

So maybe that gets us slightly closer to the nub of the disagreement. Yeah.

**SPEAKER_01** *00:22:34*

yeah i mean because i think this is a good topic i want to dive into kind of like what is intelligence how does intelligence work so it seems like you're making a claim that intelligence has to be powered by conflict between agents that seems unlikely to me because why not just model it as like okay well i'm just my brain i claim that my brain has 10 agents sorry knowledge yeah so this is a major difference between the way that we think about it so we're talking about knowledge production not intelligence. And that's the major difference. Okay, well, we might have to back out to epistemology a little bit, right? So what actually is knowledge creation? It's the generation of new ideas that tends to take the form of hard-to-vary

**SPEAKER_01** *00:23:14*

explanations that solve concrete problems in the world. So it's information about how to solve problems that tend to take the form of hard-to-vary explanations. Can we do an example? What was the last piece of knowledge that you created? I guess my thesis would be one, if you want to use that. How long ago was that? Two years ago. Have you created any knowledge in the last two years? Yeah, I would want to claim all sorts of places, but that's maybe the most concrete thing that people can look at. So it doesn't sound like this is a daily activity that humans do, which makes me think that without your definition of knowledge creation, AIs can still be better at human life than we are.

**SPEAKER_01** *00:24:03*

I'm confused. No, I'm not saying literally the last time I created knowledge was two years ago. It's just if you wanted a concrete example, that's maybe one easy one. But I guess I'm unclear what the question is. I mean, it sounds like knowledge creation is a big part of your world model, right? It's like a fundamental concept used to understand the world. And yet, despite how fundamental it is, it's only something that you did two years ago. Oh, no, sorry. I created knowledge. What's the last time? Every time you tell a joke that has not been told before, you're in some sense creating knowledge about how to make people laugh. There's all sorts of mundane, simple, trivial examples that one could use, but just because

**SPEAKER_01** *00:24:44*

knowledge is kind of an abstract and hard to get intuition about. I just want to use a more salient example, which would be my thesis. So it's slightly misunderstanding what I'm saying. I'm not saying that Between now and two years ago, no knowledge has been created. It's just if you want a very clean example of what I'm referring to, a published thesis is a good one. But if you want to go into much more detail about what we mean by knowledge creation, et cetera, then we can talk about that. But it just seems like a weird way to ask the question, I guess. It seems kind of gotcha-esque. You mentioned telling a novel joke could be an example of a knowledge creation.

**SPEAKER_01** *00:25:25*

So if I ask Chad Gipiti to tell me a novel joke, and it does, is that knowledge creation?

**SPEAKER_02** *00:25:31*

Yeah, sure. So, yeah, if you just define, like, new knowledge as something that we've just never seen before, just a combination of bits or something that exists in the universe that we've never seen, then I'm happy to sign off on ChatGPT creating new knowledge lots of times. Obviously, it's coming up with combinations of tokens that we've never seen. So if we want to settle on that as the definition, then the more interesting questions becomes, is it generating important...

**SPEAKER_01** *00:25:57*

Wait, wait,

**SPEAKER_02** *00:25:58*

that's surprising, because I know...

**SPEAKER_01** *00:26:00*

Sorry to stop you there, but that is a claim that is not consistent with what I normally hear from Deutsch and people who support Deutsch, right? They're pretty adamant that current AIs don't do knowledge creation. Sure, yeah. I think... No, Ben was saying conditional on a certain definition, right? If you want to define it this way, then fine.

**SPEAKER_02** *00:26:15*

Don't you want to define it to be consistent with Deutsch? I'm just trying to make this conversation go as easy as possible. I'm just saying if we're assuming there's a novel combination of bits, happy to sign off on ChatGPT creating new knowledge, then we can ask the question, is it useful knowledge? Is it knowledge that humanity perhaps is incapable of coming up with or something that's fundamentally new, giving us fundamentally new insights into the way the world works? really feeding into our knowledge production systems in ways that is really benefiting our lives, etc., etc., then those are all interesting questions we can ask downstream of that. I think someone like Deutsch's claims is more,

**SPEAKER_02** *00:26:52*

he's sort of taking the definition as extremely useful kinds of knowledge, right? The sort of knowledge that's being generated by a scientist or an artist or someone sitting down to write a novel poem that's going to, you know, touch millions of people. And I think someone like Deutsch and probably someone like me wants to say that that sort of knowledge creation has not been done by these artificial systems yet.

**SPEAKER_01** *00:27:17*

And it's similar to like, are LLMs creative, right? Well, it depends on what you mean by creative. I can give you a definition of creative by which, yeah, sure, LLMs are creative. It's creating new stuff. I can also give you a definition of creative under which LLMs are not creative at all. And similar with knowledge, like... I can go into detail here of why I don't think LMs are going to create knowledge in the way that is going to progress humanity. But you can absolutely just define knowledge in a weaker way. And then sure, yeah, it's coming up with a new answer to some algebra problem that has never been done before. And so it's just really a question of how you want to define these terms.

**SPEAKER_01** *00:27:58*

And so we can just explore the decision tree of different definitions and how they lead to different kinds of conclusions. So I noticed you guys are being very flexible. You're saying, hey, we can define it like this. We can define it like that. But I want you to teach me your worldview. And your worldview can be made out of your definitions, right? So in particular, what is your definition of creating new knowledge? Go ahead. Yeah, I mean, so if we can go back a little bit to like induction and how do we get new ideas, that will lead to this question. So one of the major... distinctions let me take one step back so in the 1800s there was a big debate between the rationalists and the empiricists and that debate consisted of the

**SPEAKER_01** *00:28:46*

question like what comes first ideas or observations so the empiricists said that observations come first and if you get enough observations coming in just being poured into your brain then eventually ideas will form That is just wrong. That's just factually incorrect. And anyone can see that easily by just asking the question, did we have the idea of a black hole before or after we saw a black hole? Well, first we had the idea, then we went and saw it. Do we have the idea of airplanes? Did we have the idea of computers? Do we have the idea of Skype before we saw these things or after we saw these things? Clearly it was before, and that's how we created them in the first place.

**SPEAKER_01** *00:29:23*

So ideas have to come first because ideas tell us what to look at, what to observe in the first place. Deep learning and LLMs are the exact opposite. LLMs require training sets, which are observations collected by human beings who have the ideas. And the hope is that if you just shove in enough training data over and over and over again, and you make the training sets larger and larger, eventually ideas will start to form. This is just not how the human brain works, and this is not how knowledge is produced. Knowledge is a kind of idea, and so we can talk about the differences there. But the major point is that Accumulating observations and then hoping if you get enough of them,

**SPEAKER_01** *00:30:02*

you're going to have new ideas coming out just does not work. But this is the modern foundation for all of machine learning, all of AI, and all of the stuff that y'all are worried about. And the reason that I'm not worried about it at all is because I think in one podcast you asked, What is the difference in kind and not degree? I've been asking so many people this, no one can tell me the answer. What is the difference in kind and not degree between human level intelligence and these systems that we're making? And I've just given you that answer. So the difference is that humans have ideas first, and then we get observations. These systems have observations first, and we'll never get true new ideas.

**SPEAKER_01** *00:30:40*

They will be able to combine tokens in different ways. And if you squint at it, then sure, you can say that, oh, this token has not been next to this token before, and this is kind of a new thought. But so can chimpanzees banging on typewriters. So enough chimpanzees banging on enough typewriters will come up with a new thesis. But that's just not what we think of as knowledge creation, even though you've created something. And so the way that Ben and I want to think about this is via the underlying mechanism, not the output. And you tend to want to think about it more in terms of the output and not the mechanism. And so with that, I'll pass it back to you.

**SPEAKER_01** *00:31:16*

All right. I'm still not fully clear on what you mean by creating new knowledge. I mean, I think it's helpful. The last thing you said of, well, it's going to have to do with the mechanism, not just the input output. So, okay, so let's continue with that. So help me understand, because my goal is to be able to look at examples and be like, ah, this is an example of what Vaden does mean by creating new knowledge. This is an example of what Vaden would say is not creating new knowledge. So can we do an example of both types? Sure. Absolutely, yeah. So examples of knowledge would be things like water is made of two hydrogen atoms and one oxygen atom. You cannot travel faster than the speed of light.

**SPEAKER_01** *00:31:50*

Quantum field theory, anything published typically in journals or papers, stuff that you read in libraries, that would be knowledge. Information would just be sequences of bits. Can we talk about creating it? So sorry, the person who published the paper, at some point when they were writing the paper, they created the knowledge? Well, so knowledge creation, it's a full pipeline. So it starts with photons entering your eyes and sensory experience, which your brain then has to process and digest and categorize. Then it eventually becomes some sort of linguistic expression, first that's just uttered in your mind, which you then criticize repeatedly until you have something that you can kind of

**SPEAKER_01** *00:32:34*

write down. And you write that down and you share it with some friends and confidants, and then In that process, you get more criticism. It gets more refined. All the bad ideas drop away. And then eventually you have something like water is some just crazy conjecture. So water is made of two hydrogen atoms and one oxygen atom. Then everyone thinks about that for a long time and figures that they can't actually criticize that because that just seems to square with everything else we know about atomic physics and about chemistry. And you can run experiments to try to falsify that. And lo and behold, the experiments, you can make predictions that if you put electrolysis into water,

**SPEAKER_01** *00:33:08*

you're going to get twice as much hydrogen. So then you start to say, OK, maybe this is actually true. So then you write it down. You try to maybe submit it to peer review. No one can figure out the fault with it. Then it becomes written in our textbooks. And then it becomes something that's taught in schools. And then it becomes institutionalized knowledge. That's knowledge creation from the photons to the textbooks. Yeah. Is every step that you listed a necessary condition for the knowledge creation? Well, every step that I listed isn't precise enough to be necessary or not necessary. It's intentionally expansive when I say criticize and think about.

**SPEAKER_01** *00:33:41*

Yeah, you have to think about it and you have to criticize it, but the kinds of criticism can take very different kinds of forms. So we're talking about a whole process from what you see, to what you think about, to what you write down, to what you talk about, to what you subject to criticism, to what eventually just becomes baked into our institutions and our pool of thought. You're listing a lot of steps that seem specific to how humans operate, right? So you're kind of being descriptive about how humans create knowledge, but it doesn't seem like your definition is generalizing to how any agents create knowledge. There's only one agent that we know of that creates knowledge.

**SPEAKER_01** *00:34:23*

Okay, but I mean, but do you see what I'm getting at? We're like, can't you just imagine some agent that's not a human? I mean, because remember, I mean, humans were not optimized to create knowledge, right? We just evolved just like other animals evolve. I mean, do other animals create knowledge? Uh, so now we can start, um, interrogating the different kinds of knowledge. So there's objective knowledge and there's subjective knowledge. So objective knowledge lives outside of one's mind and can be written about in textbooks and can come from a dead Greek 2000 years ago, um, and still be relevant today. A subjective knowledge only lives in the mind of a single agent.

**SPEAKER_01** *00:34:59*

So a dog that learns that at 5 PM every day its owner comes back and then its tail starts to wag. That could definitely be seen as a form of subjective knowledge because it's learned that, um, every day this kind of regularity will happen. Um, I'm only really interested in objective knowledge for the purpose of this conversation because objective knowledge is the stuff that can get us to Mars. Subjective knowledge is just, um, Oh, I feel happy. I feel sad. And my owner's coming back, that kind of stuff. So in all these cases, we don't have definitions of the most fundamental concepts in science. So we don't have a concrete definition of life, we don't have a concrete definition of intelligence,

**SPEAKER_01** *00:35:38*

we don't have a good definition of consciousness, we don't have a good definition of knowledge. What we do is we kind of recognize and observe this stuff and then we just say, let's just call that knowledge, let's just call that life, let's call that intelligence. But as you drill down into foundational concepts in science, everything becomes vague and nebulous. We don't even know what, like there's the problem of change, there's a problem of causality, there's, so When you ask me, like, what do you mean by knowledge? Like, you're going to necessarily get different kinds of answers. And I'll be able to say, well, if you mean this kind of thing, let's explore that.

**SPEAKER_01** *00:36:09*

If you mean this kind of thing, let's explore that. But that's because just as you drill into foundational concepts in science, everything becomes fake. It's harder there. Yeah, so I don't quite agree with that characterization. So the way good definitions typically work is they kind of put a boundary around a cluster in concept space. So in your example of life, I can give you a definition of life that it's going to cluster a lot of things that are clearly life or not life. So like a rock, any definition of life is going to still say that a rock is not life. Any definition of life is going to tell you that a dog is life, right? So there are things that just tend to be central to the cluster.

**SPEAKER_01** *00:36:44*

And then we can have an argument about what we call the edge cases, right? The things that are on the fringes of the cluster, like a virus might be on the fringes of the cluster. So when I'm asking you to define your own term of create new knowledge, I'm not here to slap fight about the edge cases. I'm just looking to tell what's central in the cluster. Well, I would just rather give examples of the cluster. And then let's talk about that. So in your example of life, you didn't define life. You gave examples. And that's great. And that's what I tried to do with the H2O example. So that's what I mean by knowledge. It's just here's an example of the whole.

**SPEAKER_01** *00:37:19*

Yeah, so help me out. I mean, you know my goal is to just be able to operate your definition well enough that when things come along, when examples come along that are not too fringe, then it's easy for me to just answer, okay, they're part of the cluster, they're not part of the cluster, right? Like dog, life. Cat, life. right? Beetle life, right? So that's all I'm looking to do, but with the concept of creating new knowledge. So you mentioned that animals, non-human animals can create what you call subjective knowledge. So let's just try to simplify, right? Just give me concepts. Let's talk about objective knowledge and let's talk about creating objective knowledge.

**SPEAKER_01** *00:37:51*

You listed a bunch of steps that humans have to do to create that knowledge. You gave what I see as kind of a parochial definition, like a very human specific definition. And you said, well, it's okay that I gave that definition because humans are the only known knowledge creator. And then I pointed out, okay, but it's not like we were made in a knowledge creator creation factory. Like we just randomly evolved out of the other animals as a continuous evolution. So doesn't it strike you as odd that you have this very human specific definition of how knowledge is created? As soon as I saw another definition, or sorry, another example of, I don't know, some alien creating knowledge that way,

**SPEAKER_01** *00:38:26*

then I would think about that too and figure out how to adjust the definition amongst the various clusters. But when I think and talk about knowledge creation, I'm studying how it's actually created by people who are actually doing it. And the only example that I have are human beings, right? And so of course we can talk about Like, could AIs create knowledge? And I would want to say, sure, maybe in the far, far, far future. But to do that, we need to get out of the paradigm of gradient descent on training data. Because gradient descent on training data is just induction. And the one thing we absolutely do know about knowledge creation is that it doesn't work that way.

**SPEAKER_01** *00:39:04*

So if we want to talk about... I still want to talk about the definition. So let's say in the case of Einstein, because you mentioned that part of the definition is there has to be like a convention of peer review and, you know, people have to argue about it. But like, let's say in the case of Einstein inventing relativity, what if he comes up with a math? He's like, wow, this math really clicks. It's so elegant. It kind of has to be true. So I'm going to publish it. And like people can feel free to criticize it. But like I feel confident. Would you argue that knowledge got created by the time Einstein published the paper or knowledge only got created after people argued about it?

**SPEAKER_01** *00:39:35*

I don't know if it's a clean binary in that fashion. Once the idea was made, if it was solving a problem, so in Einstein's case, it absolutely was. It was trying to generalize special relativity and incorporate in acceleration and gravity into his framework. And then the thing that he thought about was hard to vary, so he couldn't just arbitrarily change different features of it. And when other people thought about it and understood it, they too couldn't find criticisms of that idea. They thought about it long enough that then they essentially decided to tentatively assume it's true and start building on top of it.

**SPEAKER_01** *00:40:23*

Further, because Einstein's theory is empirical, it can be subjected to falsifiable tests. So it was subjected to Arthur Eddington's experiment. And each and every one of these steps starts to make us more confident to assume that this is telling us, about how the world actually works. And so once we continue to run these experiments and build upon it, then it becomes what we just say is objective knowledge.

**SPEAKER_00** *00:40:56*

Okay,

**SPEAKER_01** *00:40:57*

so just in terms of finding your classification, like knowledge creation versus not knowledge creation. Imagine I give you a scenario of Einstein thinks really hard, comes up with theory of relativity, publishes the paper, end of scenario. Am I supposed to classify that as not knowledge creation because there's no additional steps? That's knowledge creation.

**SPEAKER_02** *00:41:16*

Yeah. That's knowledge creation. I mean, if other people don't know about it, it's not very useful knowledge. But it's knowledge insofar as it's this specific pattern of information that is true and useful for solving various problems in physics. It sounds like you guys are willing to shed some of these steps, huh?

**SPEAKER_01** *00:41:38*

But we're not saying each step is... This is why it feels like you're trying to get us into a gotcha. We're saying that this is... I'm just trying to understand your definition. Yeah. Well, we haven't really given a definition as much as a whole process and a number of criterion. We'll just choose different examples. We can talk about how DNA was discovered. We can talk about... how Einstein came up with his theory of relativity. We can talk about, um, how Hinton came up with, um, uh, neural networks. That's totally the reason I'm asking about shedding steps is because where I'm going with this is I bet you can shed even more steps, right? Like I bet you could even shed the step where he writes his insight into paper.

**SPEAKER_01** *00:42:12*

What if the insight's just in his head, right? Can we shed that step? Yeah. Maybe let's just drill down.

**SPEAKER_02** *00:42:16*

I feel like, I feel like I can see maybe where this is going and let's just, okay. So I think Vaden wants to draw a distinction between like, you know, like, yeah, knowledge, that you have that no one else knows about versus like civilizational knowledge, et cetera. So in that sense, sure, you can shed the steps of like peer review and like writing your idea down books. Yeah, exactly. So that's fine. But I think you want to say, okay, you gave this long process-oriented definition and you can shed some of those steps. So who's to say that you can't shed the step that you come up with the idea first? Who's to say that deep learning isn't actually generating like a specific kind of knowledge that humans are unable to do.

**SPEAKER_02** *00:42:53*

Or there could be a different way to generate knowledge. I think that's like a stark binary where we'd want to put our foot down and say that that's probably impossible. So we can just jump there maybe. Because I feel like that's sort of...

**SPEAKER_01** *00:43:05*

I think none of us are here to argue semantics, right? But the reason why I felt like I really wanted to drill down into creating knowledge is because I often hear David Deutsch being like, today's AIs, they're just not doing it for me because they don't create new knowledge, right? So this concept of creating new knowledge actually does have an application to the discussion of like our AIs on the verge of super intelligence, right? So that's why if it's such a fundamental concept, I'm just trying to ask you what the concept, how to distinguish something that is the concept versus isn't. The issue is just that...

**SPEAKER_02** *00:43:33*

I mean, the issue is that if we could give you necessary and sufficient conditions for exactly what constituted knowledge, it would be much easier to program it or something. This is one of the giant mysteries that revolves around consciousness. But again, necessary and sufficient conditions, that's not what I'm asking for, right? That's not what definitions usually give you. No, I just want to say that, you know, it's going to be messy, the conversation about knowledge, precisely because we're not sure exactly how the human brain is. We know some things about it, but we don't know precisely what's going on in the human brain to create knowledge.

**SPEAKER_01** *00:44:03*

Okay, when your original answer, when Vaden's original answer was like, okay, and then there's a bunch of people who look at it and there's like, actually, that's not necessary. Okay, that's not the usual edge case messiness. That's like a lower standard than definitions usually meet, right? The fact that the definition is like, Is that vague? Usually definitions are more clear than that. But knowledge is a multitude of different things. So Einstein coming up with his general theory of relativity is a very important piece of objective knowledge that would need to undergo huge amounts of scrutiny because it's telling us so much. When I figure out where my keys are,

**SPEAKER_01** *00:44:40*

that's also coming up with a little bit of knowledge, but that's just so low stakes that it has a different process. And I know I keep using the key example, which is why you're smiling, Ben. But different kinds of knowledge have different mechanisms. And so I was giving one example. But I just want to add one extra little thing. Let's just use the life example for a second. So you say to me, Vaden, what is your definition of life? That's going to be hard, because you could imagine, like, I don't know, non-carbon-based life forms. that are made out of sulfur in some alien species. So that's gonna be hard, but it's less difficult to say what doesn't count as life.

**SPEAKER_01** *00:45:16*

So I can say a rock's not life, I could say this bottle here is not life. So too with knowledge. So yeah, it's gonna be tricky to say what is specifically the definition of knowledge. Deutsch has come up with like 15 different definitions of what he means by knowledge. And they change often. But it's not hard to say what doesn't count as knowledge. And so that's where Ben and I want to talk about. Because one thing that does not count as knowledge is just accumulating observations and hoping knowledge is going to come from that. So even if we will never be able to give you a precise, perfect definition of what we mean by knowledge, that doesn't mean we can't rule stuff out in the same way that we can rule stuff

**SPEAKER_01** *00:45:53*

out of life. And so if we want to talk about this, we should absolutely talk about induction and why we know that induction isn't going to get us knowledge, no matter how we define knowledge. Let's go back to the joke example. Let's see if you can rule it out, okay? So I asked ChatGPT to tell me a novel joke. He told me a novel joke. Did it just create objective knowledge? Did you tell it to a bunch of people, and did they all laugh, and did they want to tell it to other people? Yeah, okay. So five people looked at the output, and four out of five laughed. Maybe, sure. Yeah, in that case, sure. Okay, so Chachi Petit is capable of creating new objective knowledge.

**SPEAKER_01** *00:46:33*

It just depends on what you mean by knowledge. I don't know if this is going to be the most productive way to have this kind of conversation. I thought you were going to pick a definition that lets you argue that today's AIs are nowhere near creating knowledge. I think I've consistently said that we don't have a good definition of knowledge and let's just use the clustering approach, which is let's just come up with a bunch of examples and let's just talk about how these examples can cluster. And so that's why I like your clustering approach.

**SPEAKER_00** *00:46:57*

And that's what you're doing, right? Precisely because it doesn't have a definition.

**SPEAKER_01** *00:47:00*

You used that approach and then you concluded that chatGVD creates knowledge. So just to be clear, you're diverging from David Deutsch. You're not making David Deutsch's argument that AI cannot create new knowledge. Under a strict definition of knowledge, I completely agree with David Deutsch, and that's why it's more fruitful to talk about induction and what we know doesn't create any definition of knowledge than it is to come up with some specific definition of knowledge and then say, under this definition, LMs can do it. A chimpanzee banging on a typewriter can create knowledge. eventually. Okay. I'm happy to say that over enough time, you're going to get some sequence of words that will make somebody laugh or will

**SPEAKER_01** *00:47:45*

tell us insights about whatever. That's just taking like an output based approach, but we're thinking about the mechanisms and I have not given you a definition because the definition would be knowledge is brrr. That's what I have not given you because I don't think that can be done very easily. I would just rather talk about different examples. Am I just being factually accurate about what David Deutsch says? I believe he says that today's AIs can't create new knowledge and they aren't creative. Is it correct that he said that? What if you guys just use some definition of creating knowledge and creativity that makes David Deutsch's claims true and then we can argue about it?

**SPEAKER_02** *00:48:26*

I mean, yeah, so I'm not, I'm actually not. Yeah, I think David Deutsch would say something like that. I'm not 100% sure what Deutsch thinks about AI these days. I mean, so, okay, maybe can I give you like tasks that I think are just beyond the bounds of current LLMs to do? And then I can say like, if it was able to do this, then I would have to seriously reconsider whether it's creating new knowledge. Would you accept that sort of thing? Like, I think the definition thing is obviously... Well, the problem is that that... Sorry.

**SPEAKER_01** *00:48:54*

That methodology kind of favors you, right? Because it's very easy to just say, oh yeah, the goalposts have always been here, right? So of course we can both list things AI can't do yet. I mean, I guess that there's still some value where if you said like, look, if self-driving ever actually became street legal in a hundred cities, at that point, I would say new knowledge has been created. I mean, at least that would be empirically testable and you'd have some chance of getting falsified. So there's some value to that, but it's just like, I just feel like this discussion is a lot harder than it should have been to just be like, to just explain David DePitch's argument.

**SPEAKER_01** *00:49:25*

You didn't ask us to explain David Deutsch's argument. You asked us what we were thinking, right? Okay, okay. Can you unpack this argument for me? Today's AI cannot create new knowledge. Therefore, we're, you know, we haven't hit on, we're not close to super knowledge, but definitely focus on the part where you say what it means that today's AI can't create new knowledge. Because today's AI is based on induction, and we know induction cannot create new knowledge by any definition of knowledge. Okay, but what about what you just said about the joke? Um... A chimpanzee banging on a typewriter will eventually make something, and that's taking an output kind of view.

**SPEAKER_01** *00:50:00*

And if you really want to come up with some scenario where it comes up with... Random number generators can do the same thing that you're talking about. We're talking about a reliable mechanism that can do this repeatedly, and you can give it some difficult problem in chemistry that humans have been banging their head against the wall for 400 years. And the AI would be able to do it. Or you give it the question of how do you resolve the tension between quantum mechanics and general relativity, which is the overused example, then it would be able to do it. Let me go to the chimpanzee, okay? Imagine there's a room, right? Kind of like the Searle's Chinese room, and there's just a chimpanzee and a typewriter inside.

**SPEAKER_01** *00:50:38*

And you ask the room, hey, tell me a joke. And the chimpanzee types away, right? He types like billions of characters. And then somehow out of the room, a joke slips out. And let's say it happens within like an hour. Would you just be like, well, it's just a chimpanzee typing. No, something has gone on. That's right. That doesn't really explain the situation. It's the difference between thinking about knowledge creation just in terms of output and in terms of like method. Right. This is the difference. So if you randomly jiggle all the characters, eventually you'll get something that's funny. And under some definition of knowledge, you can say, aha, the chimpanzees have got knowledge.

**SPEAKER_01** *00:51:14*

But that's just not the interesting way to think about it. The more interesting way to think about it is the mechanism, because if we're going to create actual human-level intelligence, we want to do it in a way that's not just chimpanzees banging on typewriters. And so that's why it's more fruitful to talk about the methodology and how these things work than it is to just look at the outputs and look at some strict definition of does it count as knowledge or does it not, and then say, aha, because it does count under this definition, thus we know this black box is creating knowledge. It's just not the right way to think about this stuff, I guess. But as you know,

**SPEAKER_01** *00:51:47*

I do like to focus on the input-outputs, and you gave an example where you thought you were dismissing my way of looking at the world. You're like, come on, a monkey could do it. And I'm telling you, don't be so quick to write off the input-output definition, because if you did have a room with a chimpanzee in it and a typewriter in it, and a joke came out within an hour... That is actually an impressive input-output that you can't easily dismiss. It's a useful lens. It's just not the only way to think about it. I'm not saying you have to not think about it that way. I'm just saying that that should be one of many different ways that we think about what's going on.

**SPEAKER_01** *00:52:16*

It's super valuable to think about inputs-outputs. But then we also want to open up the black box and think about it not as a black box anymore. So going back to the joke, right? If the year was 2000 and you said, hey, I'm going to give some prompts, like improvisational prompts for a joke, and the computer is going to make me a joke that is consistent with those prompts about pirates or whatever, right? And the joke's never been told before. If I had a black box computer system doing that in 2000, and I'd be like, hey, Vaden, did this crazy new technology, did I just create new knowledge? I don't think you'd be quick to be like, well, you know, a monkey could create new knowledge.

**SPEAKER_01** *00:52:49*

Like, at the end of the day, it's just characters. They could be random. I think you'd be like, hmm, something intelligent seems to be going on there. So my first question. I would be. I would just say, how does it work? Like, let's just look into the algorithm. Yeah. Sorry about that.

**SPEAKER_02** *00:52:59*

And also, I mean, okay, just to try and obviously arguing the process versus input output is getting us stuck here and I'm trying to figure out how to get us unstuck, but to just stick with your input output thing. Um, I would be impressed if it, we did that. And every time we asked it for a new joke, it, actually came up with something funny that is not true like even we just stick with the input output definition right now that is not true now you can ask why that's not true and i want to say something like because correlating looking for mass correlation on a bunch of input data is not a reliable way to spit out novel output right so that's like the mechanistic explanation of why this isn't funny

**SPEAKER_02** *00:53:42*

Will every once in a while these correlations lead to some new sentence that hasn't been said before, some new joke? Yeah, for sure. This will definitely happen. And is it giving you useful output, especially in domains where we have tons of training data? Yeah, this is precisely where it excels. So this is why it's helpful when you're programming, for instance, right? There's no programmer I know now that doesn't use... NLLM to help them program, right? Because it's obviously super useful precisely because we have lots of training data. So if you want to say, yes, that's creating new knowledge, then fine. The question is, is the method by which it's doing this a reliable way to generate civilizational

**SPEAKER_02** *00:54:19*

changing knowledge or the kind of knowledge that humans are actively engaged in creating all the time and we want to say no so this is why we're getting stuck in input output like will there be the occasional example where it like says some new funny joke for sure does it have the capability right now of being a super smart sub stack writer that has millions of subscribers because it's just pumping out insight after insight no I claim that's like fundamentally impossible with LLM

**SPEAKER_01** *00:54:47*

so that you know that was sort of the test I want to give you yeah well so I mean It sounds like you're agreeing that some input-output tests are possible. Maybe they're not the best tests, but they still do the job. Like, for example, if you take your favorite human stand-up comedian and suddenly GPT-5 is able to write stand-up comedy that always gives you more laughs per hour than the human comedian, at that point, isn't that a good input-output test where you're like, you know what, I think that it's truly creative or truly generating new knowledge in the domain of jokes. Yeah. This is just such a low-resolution way to think about the problem. Input-output tells you something, but these are not black boxes.

**SPEAKER_01** *00:55:22*

Again, maybe they're black boxes to you, but we program them. We know how they work, and we can think about them. So once the input-output test is passed, that's great, but now let's open it up. Let's think about how it works. Let's see if this is reliable. We don't need to stop at input-output, I guess. I just want to start there. Specifically in that question, the way that you guys like to use the terms creativity and new knowledge.

**SPEAKER_02** *00:55:43*

I would just answer that question in the affirmative. If we had a system that was pumping out jokes with more laughs per hour than stand-up comedians,

**SPEAKER_01** *00:55:51*

even an average stand-up comedian,

**SPEAKER_02** *00:55:53*

I would be blown away. I would be absolutely blown away by that.

**SPEAKER_01** *00:55:55*

So let me just draw on the line. That's great. That's great to nail down the goalpost because the funny thing is once you nail down the goalpost, it quickly becomes a matter of degree. So for example, today I'm sure there's somebody alive who loves puns, and their favorite book of puns is probably worse than what ChatGPD can output. Is that plausible?

**SPEAKER_02** *00:56:14*

Sorry, I missed that last sentence. Their favorite book of puns is something that ChatGPT could output?

**SPEAKER_01** *00:56:18*

I'm saying they probably already think that ChatGPT is a better pun writer than their favorite human pun writer. There's the existence of bad comedians that are worse than ChatGPT right now.

**SPEAKER_02** *00:56:28*

Yeah, sure. yeah pretty much i think the goalpost is pretty simple here right like you know if if we see like chat like a comedian going up on stage and just reading chat gpt or chat gpt with some like fancy voice just put in front of a crowd and people paying to see that that's like the falsifiable test like i i claim that like we're nowhere yeah we can give you a bunch of yeah um so like yeah can i give you some more

**SPEAKER_01** *00:56:48*

falsifiable tests yeah If that's what you're looking for. Just to make sure I heard correctly, you're basically saying that if a decent human stand-up comedian gets empirically ranked worse than a Chad GVT comedian, at that point you're willing to bust out the terms creativity and new knowledge to describe the AI.

**SPEAKER_02** *00:57:05*

Yeah, at a reasonable, you know, like a reasonable enough people are like, you know, I'm going to not go see stand-up comedy. I'm going to, like, just get ChatGPT to, like, tell me jokes all night. Like, suppose that becomes, not even, like, a super popular activity, but that's, like, a natural activity for, like, a Saturday night or something, right? Like, say that's a common thing to do.

**SPEAKER_01** *00:57:24*

Yeah, and it replaces...

**SPEAKER_02** *00:57:25*

Yeah, then I'd be unbelievably impressed and I would really start to consider like, wow.

**SPEAKER_01** *00:57:31*

Yeah, I mean, it's very interesting because to me it's very much a matter of degree what you're saying. And by the way, if we want to be empirical, okay, great. Yeah, I think a stand-up comedy routine, I do think it's pretty likely, I'd say more likely than not, that like within five years, maybe 10, probably five or less, you're going to have the best comedians get most of their material written by AI just because the AI is funnier. So that's my empirical prediction. It's great that we can put a line in the sand, have predictions that either of us can get falsified. But I also encourage you to, let's think back, right? Imagine it was 10 years ago and I told you, okay, Ben, here's my test.

**SPEAKER_01** *00:58:07*

Imagine that chatbots, instead of being terrible like they were in 2014, imagine chatbots got so good that a million humans were spending an hour a day talking to these chatbots. And you'd be like, sure, I guess at that point I would say that I was being creative or whatever. But as you know, today you have these fake girlfriends or whatever, right? You actually are having that level of traction with chatbots. Do we actually have the fake girlfriend thing? Yeah, that's true. At a wide scale. There's a lot of people, there's subreddits of people addict to their chatbots. I mean, it makes sense. They're really good at chatting. can I just tell a random story that I heard about this just because it's interesting?

**SPEAKER_01** *00:58:43*

Nothing to do with the debate, but just, um, I guess there was a case in the UK where a dude was talking with his chat bot that he was in love with and then told the chat bot that he wanted to go and try to assassinate one of the Royal family members. And then the chat bot was just reinforcing this because it wasn't smart enough to like alert the authorities or whatever. And it reinforced it. And then he actually went and did it and didn't, Kill anybody. It was on trial. But now the chatbot company is freaking out because you have all these closed sandbox environments where it can just reinforce just an interesting thing. But I just want to say that Eliza was a chatbot that was made in the 70s or

**SPEAKER_01** *00:59:22*

something that people were talking to for a long time. But again, it's how do these things work and what do we want to learn from that? People are really talking to Eliza that much. The degree to which the chatbots are getting way better. Yeah. Right. But, you know, I mean, there was a big time. I mean, I was in the 90s, early 2000s. There were plenty of crappy chatbots out there, right? And you weren't getting this level of, like, millions of people. Oh, chatbots are getting way better.

**SPEAKER_03** *00:59:47*

Yeah, without question. Okay.

**SPEAKER_02** *00:59:48*

I use it all the time. Like, I'm not saying, I'm not, like, a techno-pessimist.

**SPEAKER_01** *00:59:53*

Like, I think this is great. My only point is just, okay, my only point is just, you guys are laying down goalposts, which I think is great, by the way. I think we both agree these are good goalposts, like the stand-up comedy goalposts, right? It's a good goalpost. Can I put a couple more down in a sec? Yeah. Yeah, put a couple around in a second. It's just the goalposts you're laying down, they just seem like the next goalpost, but you can look back and you can be like, here's a bunch of similar goalposts that just got crossed. So maybe the new goalposts will also be crossed because there's no fundamental distinction. Like chatting with a person for an hour and then having them come back the next day

**SPEAKER_01** *01:00:23*

seems like you also need true creativity. It's not like the creativity comes online when you write a stand-up comedy act and it wasn't online when you were chatting with somebody. I think anyone listening to this who's spent more than 10 minutes with a chat bot, like with LLM or whatever, when you read the material, it's just lifeless. Like you can tell when it's written by a bot. It doesn't have any personality. It's just characterless, right? And this would completely blow my mind if what Ben put down happened. And it would totally change my mind, of course. Yeah, like I'm not... So basically the Turing test you think just hasn't been passed, right? No, I think the Turing test is useless.

**SPEAKER_01** *01:00:59*

I think the Turing test is just a bad test, frankly. It's a bad test, but you just essentially cited it as why you don't think AIs are human level yet. Well, no, I think that it's already passed the Turing test in a formal way. But it hasn't passed the Turing test, right? Because you literally just said you can tell that they're lifeless. Yeah, I'm not a big fan of that test. I'd rather say if you could have a chatbot which is on the New York Times opinion journalist page and just every week, every day just pumps out a new interesting article or a new... stand-up comedian bit, or just like, Dave Chappelle is not nearly as funny as just listening to this chatbot for an hour

**SPEAKER_01** *01:01:38*

and a half each night. That would blow my mind, for sure, and that would totally change my views. Well, then, you know, the Doom Debates production team has actually been replacing, as you browse New York Times, they've been replacing one of the articles you see with an AI-written article this whole time, big reveal. That's interesting. It's like how shocked would you be? You'd probably be like, okay, that's plausible. Well, so in the past, we've talked about a number of different things that would really blow my mind. And let me just say them here for your audience. And then I'd love to hear your version of this, too, because I haven't actually heard a falsifiable test on your side that would change

**SPEAKER_01** *01:02:06*

your mind. So I'd love to hear that. But here's a couple things that would really impress me. So first, I've said this in the past in previous conversations. One definition of creativity is getting more out than you put in. So if you could train GPT-5 on the output of GPT-4 and then change your GPT-6 on the output of GPT-5 and have this bootstrapping effect, something is definitely being created there. That would blow my frickin' mind. This has already been tested and it doesn't work. So we know that this doesn't happen. And the only way you can use synthetic data is if you have a huge amount of human intervention that tweaks and changes it and you can do like model distillation

**SPEAKER_01** *01:02:41*

stuff where you train a smaller bot on the output of a bigger one, but you can't bootstrap up. It's kind of like a perpetual motion machine with regards to creating stuff. So that would completely blow my mind. Another test would be looking at the training data. So if you train it on all of the data right up until Einstein's special theory of relativity and then you ask it to create Einstein's special theory of relativity and it can do that. That would blow my frickin mind. Doesn't have to be as grandiose as that. It can just be like the next round of Nureps papers. So you train it on everything up until 2023 and then you ask it to produce all the papers in the next conference.

**SPEAKER_01** *01:03:21*

Choose your conference in any domain 2024 and you compare the two. And if it's guessing similar stuff that the human beings have done after controlling for the training data, then that would blow my frickin' mind as well. And then the substack test, the comedian test, all of this would totally change my view. And that would be, from my perspective, exciting. It would be amazing to realize that all this epistemology stuff that we thought was true was actually wrong. This would be the biggest epistemological discovery ever, and I would be super stoked to see this. It would be fantastic. So we're all happy that you're laying down these tests. And we agree that the papers at conferences test, it seems like it's not quite made.

**SPEAKER_01** *01:03:59*

Although if you search for, as an AI, I cannot follow these instructions, you're going to find a bunch of papers on archive. But let's say that the top conferences are not publishing purely Chajupi papers yet. So I agree that that's a good goalpost to be looking for. It's just when you use Substack as a goalpost, don't you think at this point there is going to be some Substacks with thousands of subscribers that are AI generated? You don't think that limit has been reached yet?

**SPEAKER_02** *01:04:29*

I mean, yeah, I doubt it, to be honest. I think if this was possible, lots of people would be doing it, right? This is just like a simple market inefficiency.

**SPEAKER_01** *01:04:37*

I mean, on Amazon, there are some AI-generated books, right? So we don't really know what the total GDP, right, the total market size of these AI-written books are. But I guess it's got to be at least a couple million a year.

**SPEAKER_02** *01:04:47*

Okay, I would doubt that. Yeah, if any listeners have information as to... how true that is, then I'd be super interested in that. You know, given that these things don't have to sleep, don't get tired, et cetera, if someone, if they were able to reliably produce output that many people wanted to read or listen to, et cetera, I'd be extremely surprised if like many, many people weren't taking advantage of that. I don't think that would be a slow takeoff scenario to use something from the Duba vocabulary, right? I think we'd see a lot of people being like, oh my God, I can create sub stacks with like tens of thousands of, readers who are willing to pay for these insights because they're phenomenal.

**SPEAKER_02** *01:05:29*

I just don't think we see that.

**SPEAKER_01** *01:05:32*

And importantly, there has to be no human in the loop. So as soon as there's a human in the loop, all the experiments become invalid. So a human running 15 substacks using chatgbt to tweak that validates all the experiments because it's now contaminated by human knowledge. Yeah. Let's play out the argument further. Okay, so let's say we meet your goalposts, right? We do a stand-up comedy act with no human help, makes you laugh more than anybody, right? Repeatedly. So we meet one of these, yeah, repeatedly, we meet one of these future goalposts. If that were to happen, would that shock your worldview so much and make you be like, oh my god, maybe we're going to have a GI that's actually going to doom humanity?

**SPEAKER_01** *01:06:08*

Well, there's a couple extra steps between, whoa, AGI is possible to do. How would you update? A huge amount. It would change a lot of things, I think.

**SPEAKER_02** *01:06:18*

A huge amount. I'd have to really go back to the drawing board with respect to how humans are creating knowledge, what are the limits, what's going on here.

**SPEAKER_01** *01:06:26*

This would be an amazing thing. This is how science progresses, is taking things that we think are absolutely true, like Newton, and realizing that they're not true. And so if all of pauperian epistemology is false, one, that would just further be evidence of pauperian epistemology because that's built into pauper stuff. But that would be amazing. It's hard for me to wrap my head around this. It just seems like we're sitting here in 2024, and you're basically saying something that I think is more likely than not in 2029, which is really good stand-up comedies. And it's not just me. A lot of people share my view. A very high fraction of people working in AI share my view that I can write great

**SPEAKER_01** *01:07:01*

stand-up comedy, if not more, by 2029. But you guys are sitting here being like... Everything that I've seen AI do up to today, including the chatbots, the image duration, the summarization, the math benchmarks, just everything it's done, yeah, that hasn't really shocked my role. But when it tells stand-up comedy, that is when everything's going to change for me. Well, so let's be clear. So I think that LLMs are a huge technological innovation. It absolutely blew me away. So I put LLMs in the same tier as social media, the iPhone, and the internet. You kind of get these giant step jumps in technology every five to 10 years. very impressive. But we know how these things work, and they work based on Internet's worth of training data.

**SPEAKER_01** *01:07:48*

And that is just an Internet's worth of observations, which we're just hoping are going to get us new ideas in the Popperian epistemological sense. And that has not shaken my worldview, because it's just induction, and induction is... Sweet, you could do some cool stuff with it, but you can't do the knowledge production that we want. So then with regards to the stand-up comedian thing, or repeatedly being able to generate novel research papers, or repeatedly being able to write an interesting column over and over again, that would totally blow me away, and that would shake the foundations of all the epistemology that we talk about all the time. But that would be a good thing.

**SPEAKER_01** *01:08:25*

That would be great. That would be awesome. That would be so exciting. I mean, when it writes the stand-up comedy act... aren't you just going to have the same attitude and be like okay that's great that it made this stand-up comedy but it's just using all these pieces of knowledge on the internet it's just like putting a funny spin on them aren't you just going to write it off then you can show us this conversation and be like ha you guys were

**SPEAKER_02** *01:08:42*

wrong you idiots you made this prediction publicly um

**SPEAKER_01** *01:08:46*

I mean, maybe other people have moved gold spots, but we haven't.

**SPEAKER_02** *01:08:49*

Also, that's not a super cool move. Like, we've just given you, okay, for one, we gave you multiple specific falsifiable tests, right? And now you're saying, you know, if those were beaten, you guys wouldn't even change your mind. Like, we're the ones telling you what would change our mind. You haven't given us any falsifiable tests. But, okay. Yeah, yeah, look, I do appreciate that, right?

**SPEAKER_01** *01:09:11*

I look forward to changing your mind in 2019. It's just... You're kind of promising me not only will you admit defeat on this particular goalpost, but it'll rock your whole worldview. And what I'm saying is I bet you'll be gracious enough to admit defeat because we have this recording. So that's pretty clear. I wouldn't view it as defeat. I would view it as awesome. It's great. It's so interesting. We'd be super wrong. We'd be very wrong. What I'm saying is I don't actually think that you'll let your worldview get rocked because it just seems like things have already happened that should have rocked your worldview by now.

**SPEAKER_02** *01:09:44*

this is where we need to talk about how these things are actually working like okay i think what one reason i'm sure this is a frustrating conversation to listen to but i'm curious how you view vaden's um initial point at the beginning that we we're just coming at this from fundamentally different angles right like i'm curious if you agree that people in your orbit tend to talk about trends this seems to be like a very rationalist thing to do and on some you know sometimes reasoning by trend is great like when you have a good reason to think that trend is going to continue into the future Reasoning by trend can be super powerful. And in some domains, this is let rationalists predict other people who are not ready to listen to trend lines.

**SPEAKER_02** *01:10:22*

What we're saying is there are principled reasons to think that this particular trend, if you will, is not going to continue. um and we're gonna get stuck we're gonna keep getting stuck if you don't we don't engage with those sorts of reasons right so we need to talk about induction we need to talk about transformers we need to talk about gradient descent we need to talk about training data like we need to talk about kernel smoothing which is what these things are doing right like i you know

**SPEAKER_01** *01:10:48*

Can I just quickly point out, are you guys familiar with Robin Hanson's view on all this? I know what side of the eye he sits on, but not super familiar. He's in the non-Doomer side. Yeah. I had a debate with Robin Hanson a couple months ago, and he's a non-Doomer. And a lot of your worldview of what you expect of like, yeah, we'll slowly get more and more intelligent, but there's no rush, right? We're not that close to AGI.

**SPEAKER_00** *01:11:09*

Mm-hmm.

**SPEAKER_01** *01:11:09*

So that drives with what Robin Hanson thinks like, yeah, we'll have time. There's going to be a lot of different intelligences and we'll it'll, you know, we'll cooperate, we'll make it good. So I'm noticing a lot of similarities and just like kind of how you expect the future to play out. But then ironically, Robin Hanson often says, extrapolating trends is a really powerful methodology. And I try to collect data for trends, and the trends are telling me that we have plenty of time before AI comes. So it's a little bit ironic. You guys are kind of doing a reversal, being like, you doomers are extrapolating trends, but let us tell you the inside view of why AGI is not coming.

**SPEAKER_01** *01:11:42*

So it's ironic. It doesn't really mean much. I think we should, as a next step, just dive in, and you can tell me your mechanistic view, your inside-the-black-box, open-box view of why... these AIs are just not going to cut it in terms of human level intelligence. I want to hear your falsifiable tests first, though. What would change your mind? Yeah, I mean, so my, I guess my claim is related to like a timeline. So I guess if like 10 or 20 years pass, and we're just really not like, yeah, I mean, I guess the question is also what is, what claim do you want me to change my mind about? Because it's probably going to be really hard for me to change my mind that non

**SPEAKER_01** *01:12:20*

human super intelligence is possible eventually. So what claim do you want me to change on? That within our lifetimes, we are all going to die with 50% probability, or if that's the accurate summary of the peak. Got it. Okay. I mean, that's a multivariate claim. Okay. Gotcha. Yeah. The claim of like, hey, by 2040, there's a 50% chance that we're all literally going to be dead and like the world's going to be hell. So that's kind of my claim. And you're asking like, what would make me, let's say, lower the 50% to like five or less, right? No, let me rephrase. Sorry, you're totally right that there's a lot of... It's a broad claim. So what would make you just not worried and roughly just shut the channel down and

**SPEAKER_01** *01:12:58*

start talking about techno-optimism? What would change your mind there? Because that is the amount of foundational change that we have said would happen on our side if you have a successful sub-stack I was saying it would rock the foundations of what I expect in the future. I wouldn't necessarily go the full doom, we're screwed, but I would be like, oh my gosh, we are way closer to AGI than I thought we were, and all this stuff that I thought was absolutely true is clearly wrong, and I need to go and just reflect.

**SPEAKER_02** *01:13:35*

Read some James.

**SPEAKER_01** *01:13:36*

And so not shut the channel down, not shut the podcast down, but just what would give you that same kind of earth-shattering, whoa, my whole foundations are just wrong here. Because we've given some that will be... Just to reiterate why you're blowing my mind here is because if we zoom out and we look at the time window 2000 to 2030, and assume 2030 is when we get the AI successful stand-up comic, in my mind, 80% of the progress has already happened in 2000 to 2024. And okay, the last 20% is it became a superhuman stand-up creator, whereas in your mind, it's like the vast majority of the progress must have happened between 2024 and 2030. In our minds, we don't think about it in terms of trend extrapolation.

**SPEAKER_01** *01:14:16*

We think about it in terms of we're almost finished using up all of the textual training data, and the only other real lever we can pull here is making the models bigger, but if there's not much more data, then that's not going to help too much. And yeah, you could use some RLHF, and you could use a lot of humans to tweak things, but humor is such a changing thing that what's funny in 1990 is going to be completely different and unfunny in 2030, and I don't see any mechanistic... way that the current technology or any iteration of it is going to be able to do that which humans do easily um so i just don't think about it in terms of how much progress has been made and then we have this much left to go i think about in terms

**SPEAKER_01** *01:14:55*

of how these things actually work all right i'll answer your question all right so so how do i uh think that there's all doing so The problem for me is that I think Doom is super overdetermined. So unfortunately, there's no one factor where if you just tweak that factor, like imagine it's like, hey, what if everybody got really scared? That would be great. That would lower my PDoom if everybody was as scared as I was, right? That's why I'm a fear monger. I try to make other people more scared. So if my fear mongering was successful, that would lower my TDM a few percent. But the problem is even if everybody's scared, it's just like you really just need like one rogue actor to make AI and then we're screwed,

**SPEAKER_01** *01:15:28*

right? So there's so many things, there's so many counterfactual things that you could change and have us still be doomed. So it's tough for me. I mean, I could list a bunch of different backgrounds, right? So everybody got scared. And there was like really good top-down control. And we also made like a human augmentation program to try to make humans smarter. So like the first super intelligence would be like a moral human, right? So if you really like went all out pulling out all the stuff to prevent doom, each step would keep lowering my PDoom, but getting it below 10 to 20% is going to be really hard. Okay. Glad we got that on the record. Good. Yeah.

**SPEAKER_01** *01:16:04*

I mean, I'm okay. All right. And so I was going to say maybe the next place to go is you guys can just unpack more. I know you want to talk about how, like, based on what you know about how LLMs work, they're just never going to do standup comedy in the foreseeable future.

**SPEAKER_02** *01:16:19*

Sure. Yeah, we can. I mean, also, it feels slightly odd. Like you've you've basically just said nothing's going to change your mind. So I guess we're just arguing to convince your audience.

**SPEAKER_01** *01:16:28*

Maybe like it sounds like whatever we say, it's not nothing will change. No, things keep lowering the probability. I'm updatable. I'm just telling you because there's a lot of I mean, it's a bad situation, right? Like there's such a thing as being in a really bad situation where you have to untangle. There's a lot of thorns, a lot of vines that you have to untangle one by one. But I'm telling you, each vine will make me lower a little bit.

**SPEAKER_02** *01:16:45*

Right. But it's all your like your arguments are just based on the trends. Right. So there's no like we can't really talk about the specifics of LLMs to change your mind. It sounds like obviously correct me if I'm wrong.

**SPEAKER_01** *01:16:53*

But no, no, you can because I'm absolutely convincible. I could potentially walk away from this conversation thinking like, you know what? They're kind of like the I guess the only position, right? Of like, you know what? You really really need to like start from the drawing board if we're ever going to get to that stand up comedy milestone and beyond. You can convince me of that. Okay. Let's just focus on the simple dichotomy that I gave earlier and let's interrogate it and see what you think about it, which is that human beings produce ideas first and then collect observations. Machine learning and LLMs and deep learning and the whole paradigm basically from like early 2000s to now, starts with observations and hopes ideas are going to come.

**SPEAKER_01** *01:17:35*

This is a fundamental difference in kind, not in degree, and everything we know about how knowledge is produced by human beings is exactly backwards compared to how it's being produced or how these systems work. So what is your response to that? Because that just kind of went past when I said it earlier. Well, I mean, is that really going to be a blocker for better stand-up comedy? Because my response is, despite what you're saying, we're still getting mediocre stand-up comedy. We're generalizing away from stand-up comedy just to all knowledge production now. But I find it useful to just take like one example that's on the easier frontier, right? So stand-up comedy is probably going to come before research favors, let's say.

**SPEAKER_01** *01:18:13*

It just seems to be on the frontier. So like when you're making these abstract points. No, if we're talking about knowledge production, let's just talk about like how Einstein got his ideas, because that's just the cleanest example, or just how the next graduate student writes a paper. It's just stand-up comedy is just, it's more, it's not as a clean of an example. So let's just talk about scientific discoveries. And I claim that logically, it has to hold that you have to have the ideas first, and then you figure out where to look. Because you can't have an observation without deciding what to observe, right? Because there's an infinite number of things to observe.

**SPEAKER_01** *01:18:46*

And so that is a fundamental asymmetry, difference in kind, not degree, There's a binary here, and I would just love to know why you are still worried about this, given that we know that human beings generate knowledge in the opposite fashion. Okay, so if I'm understanding correctly, you're saying deciding what to observe is this big thing humans do that AIs don't do today. Uh, that's, yeah, that's what's one argument in favor of the claim that the idea has to proceed to the observation, not the other way around. What if I just write a line of code as a preface to my chat GPT where I'm like, okay, at the beginning of the conversation, decide something to observe.

**SPEAKER_01** *01:19:23*

And then sure enough, I think it will. well, what would that line of code consist of? Like, a function? I mean, it's not even a line of code. It's just a prompt, right? I mean, I could literally open the ChatGP now and go, hey, please decide something to observe. Oh, no.

**SPEAKER_00** *01:19:37*

We're speaking at a much more fundamental.

**SPEAKER_01** *01:19:39*

We're talking about the training. Yeah, not inference time. Yeah, you're talking about inference time. We're talking about training. Okay, but I mean, it's just like you're saying that because there's no step where it decides something to observe, therefore, it's not going to conduct successful science. And I'm like, well, AIs today, I can tell them to observe something. So, like, I could still make it happen. No, there's some translational difficulties here. I don't know, Ben, if you want to translate. No,

**SPEAKER_02** *01:20:02*

so it's the fact that we are, when we're training these systems, right, we're deciding what's important, for lack of a better word. We're deciding... on the loss function we're deciding what good performance looks like we're deciding how they should parcel up the world in order to get those good in order to get that good performance right so we decide on the token space we decide on the embedding space um we decide on the output space right and then architectures are coming down the line though that aren't token based i hear right They still require us parceling the world up beforehand than telling the system, like, okay, try and minimize this loss. The space is predetermined, right?

**SPEAKER_02** *01:20:43*

So we're not just sitting a machine down.

**SPEAKER_01** *01:20:47*

You're still talking about unsupervised learning, right? It seems like the whole point of unsupervised learning is, like, we do very little on that front, and they just configure their own parameters. No. But we're still deciding what... We choose the training data. So unsupervised or supervised is just a question of labels. So that's just the Y in your X and Y equation. But we still have to choose X. And so that's still us choosing what data to feed to these things. And that's what Ben is referring to when he says powers up the world. What do we determine outliers? We say we don't want to train it on pornography. We don't want to train it on this. That's not stuff we wanted to learn.

**SPEAKER_01** *01:21:22*

So we're choosing. And then that's what Ben's getting at. It's not a supervised-unsupervised distinction. But how is that connected to your claim that it's not going to tell really funny stand-up comedy? Well, we've moved to a different claim now about induction and the generalized knowledge production with human beings starting from ideas and then choosing observations. But with deep learning and LLMs, it's starting from observations. hoping ideas are going to come but we don't have any existence proof that that ever works and we know logically it can't work because of the problem of how do you decide what an observation is so that's a logical argument to refute the claim that

**SPEAKER_01** *01:22:09*

observations precede ideas and not the other way around Okay, I mean, you guys are being very abstract, so can we just map it to one example of like, I open a ChatGV prompt and I ask it something that would require, you know, that would stump it, right? Like, how am I going to stump it? Can I ask it? ChatGV, please create the next theory or what's the easiest example? You're talking about inference time when you're using these things. We're talking about training time. So that's the difference.

**SPEAKER_00** *01:22:34*

Yeah,

**SPEAKER_01** *01:22:35*

but the limitations that you're saying it has in training time, you're claiming that it's going to map to some limitation in output time. So what's an example of the output time limitations?

**SPEAKER_02** *01:22:43*

this this sort of knowledge production that we've been talking about in terms of like generating like a novel stand-up comedy routine that's going to blow people out or repeatedly making okay yeah but that's what i said i said it's connected to stand-up comedy right yeah so if you could prompt it and say like what's a new discovery and it gave you a new discovery that you know we've already said that would be amazing um okay

**SPEAKER_01** *01:23:01*

All right, so everything you're saying now about, look, at the time that it was training, it didn't get to choose its own observation. In your mind, that's going to be connected to what I say, what would be a funny joke about Nutella, right? Because it never chose its own observations at training time. It's just the humor is going to fall flat when I ask it about Nutella. Exactly. Well, note how actual stand-up comedy works. Stand-up comedians are continuously figuring out what to observe in the world and make humor out of it. So they are choosing what to find funny. And because the world is continuously changing, so too does the humor. But this is what we're saying is different from how these systems work,

**SPEAKER_01** *01:23:37*

which is why if the system does do the thing that we're saying it's not going to be able to do, it would totally change your mind.

*01:23:41*

100%.

**SPEAKER_01** *01:23:42*

Absolutely. So if you ask me to think about a joke about Nutella, I'm not going to even go literally observe Nutella. I'm just going to like think about some facts that I know about Nutella, which is something that AI at inference time can also do, even though I didn't choose what to observe.

**SPEAKER_02** *01:23:55*

Yeah, so perhaps a useful lens to bring to bear now is like just that of correlation. So for me, something like a new creative thought is almost by definition anti-correlated with previous things, right? So what does it mean to have like a new unique idea? It means it conflicts in some important sense with previous ideas of that same type. um how do these systems work the precise opposite of that so what's informing a very high level 30 000 for a few of these things what's informing what the next word is output it's precisely what the most common word would be in its training data right and then you throw a bunch of probability on top of that but you know

**SPEAKER_02** *01:24:39*

look if we just stick high level for now um this is again precisely the opposite of like what it would take to make a new stand-up comedy routine where you need to subvert expectations you need to say things that are fundamentally new that people haven't said before right what's going on here is your take you're looking at the history of the internet huge amounts of text, and you're saying, okay, your output, the distribution over the next word, what you're most likely to output, is precisely a function of what has been written in the past. And this is not a way to create new knowledge, it's a way to aggregate and summarize and compress existing knowledge that exists

**SPEAKER_02** *01:25:19*

on the internet and in books, etc. and so there's still huge value of course in doing this this is why again it's so miraculously good when it comes to things like programming and stuff because it can synthesize existing information in this hugely helpful way but this is fundamentally different than coming up with new ideas which again should be anti-correlated with old ideas

**SPEAKER_01** *01:25:45*

Right. So just to recap, I think I get what you're saying. You're basically saying like, look, its whole training is to predict what token is likely to come next. But when you tell a joke, you want to surprise people by having a token that registers as unlikely. And so there's a conflict there. Is that kind of where you're going? Yep, exactly. I think that's kind of an overly simplistic description of where the next token comes from, right? Because I know people like to think about it as, oh, it's just interpolating, right? It's just a stochastic pair. But really, it's not. It's learned a complex algorithm, right? All those parameters, some of those parameters can be saying,

**SPEAKER_01** *01:26:16*

say something that wouldn't normally go here. Like, that's a thing that it can do. yeah okay this is also why i said it learns it yeah yeah no no finish your thoughts

**SPEAKER_02** *01:26:25*

yeah i mean i i said 30 000 foot view for a reason um but we seem to be uh veering away from going into the specifics but we can yeah we can talk about the specifics of transformers and stuff But, I mean, okay, so the term stochastic parrot, I actually think is a great term, and I think is largely correct. I think it was introduced by two of the possibly most annoying people in the field of computer science who are annoying to listen to and constantly berate the entire field for, like, not being woke enough or something. So I understand why people have an aversion to it. But I think this term has sort of been unfairly maligned. And I actually think first approximations,

**SPEAKER_02** *01:27:00*

stochastic parrot, is, like, a pretty good way to look at these things.

**SPEAKER_03** *01:27:04*

Mm-hmm.

**SPEAKER_01** *01:27:06*

I agree with part of it, which is that I think the same way that you and I are kind of stochastic parrots, right? I mean, think about how many tasks we do where we really do kind of lean into trends, right? We all do that as humans. And I think AI exhibits the same thing where if they can kind of just like coast, right? And just like make statistical predictions. I think they will tend to do that. And that's what we see, right? When you give them a similar problem, they do kind of coast. They do kind of complete the pattern. But I also think that they're capable of going higher level, just like we are as humans. And we see that behavior. I mean, I could literally ask and I could be like,

**SPEAKER_01** *01:27:37*

what are 10 words that you never would normally see together in a typical article? And I will actually get that response. It won't be like, sorry, I have to give you words that are related. I think it will actually give me a nice sampling of random words. But that's because the prompt has changed the conditional token distribution so that the probability associated with the next one is higher conditioned on the prompt. And that's why you'll get a bunch of words that typically are not next to each other, but now they are next to each other because the probability of the next token conditional on the prompt is going to be different than if it wasn't conditional on

**SPEAKER_01** *01:28:12*

that prompt.

**SPEAKER_00** *01:28:13*

From my perspective,

**SPEAKER_01** *01:28:14*

you're just kind of using an explanation of what AIs do that's overly simplified, which I think you would admit because they are very complicated. They have many layers, they have many parts. I think we all agree your description is simplified. I just think you're simplifying it to the point where you're losing a very important aspect of it, which is that they don't always have to actually output things that seem similar.

**SPEAKER_02** *01:28:33*

So when you say they're not doing statistical prediction, what did you mean by that? Because that's what's going on.

**SPEAKER_01** *01:28:39*

Yeah, I mean, what's actually going on is, you know, there's layers, there's the attention heads, right? There's the nonlinear transformations. The result of all of these pieces doesn't get you something that's simply describable the way that you just tried to describe it simply. You're losing very important parts of the picture. The result of all these pieces is to come up with a probability distribution over the next token conditioned on the previous tokens. That is how it works. That's what you would learn if you go to any class. That is structurally correct. Yes. Yeah, you get a probability distribution, but it's a very sophisticated, it's the equivalent of like if you put Einstein in a box and said,

**SPEAKER_01** *01:29:12*

Einstein, what is the next token going to be? He's merely going to give you a probability distribution, but it's the result of Einstein's processing. Okay, so this is where the analogy between humans and LLMs breaks for at least two reasons. The first reason is what we talked about in the previous conversation about content. So Einstein is going to give you a high content theory, which is necessarily low probability. LLMs are going to give you a high probability output, which doesn't even think about content because it's not even thinking about truth. So Einstein and LLMs are different in that first instance. The second reason why Einstein and LLMs are completely different is how we learn.

**SPEAKER_01** *01:29:50*

So Ben and I are saying, but I don't know if you've fully taken it on board or refuted it at least, that the mechanism by which we learn is fundamentally different than LLMs because we conjecture ideas first and then look for observations to try to falsify or disconfirm what we think is true. compared to llms which are just shoveled and spoon-fed oodles and oodles of data that we hope are going to create new ideas but just doesn't work that way and so for those two reasons the analogy between einstein and lms doesn't work So by the way, this kind of Deutchian description of how human intelligence works or like what we as humans do to be so smart, it doesn't feel to me like this describes like a low IQ jock,

**SPEAKER_01** *01:30:36*

right? It seems like this kind of describes like a scientist who, like a professor of science, right? But I mean, do low IQ jocks work this way? When they're coming up with new ideas, yeah. Yeah, exactly. Okay, but they might do a year without coming up with a new idea, right? The idea is I want more protein powder. Like, oh, I need to get more protein powder because... You don't think an AI can want more protein powder the same way that they do? No, for the same reasons that we've been saying over and over. They don't have muscles. And also,

**SPEAKER_02** *01:31:07*

just to pause for one second, just saying the words like, they have layers and they have self-attention heads and stuff, that is not an argument that they're doing something beyond statistical prediction. That is statistical prediction. These are just various forms of weighting. The stacking just gets you non-linearities. Self-attention is just kernel smoothing. This is what statistical prediction looks like. All you're doing is you're taking token sequence, you're projecting it into some embedding space, you're doing a bunch of manipulations in that space. That's what people call self-attention, that's what people call transformers, and then from that you run it,

**SPEAKER_02** *01:31:47*

then you get this probability distribution over your token space. So you go token space, embedding space, do a bunch of math, project back down into token space, you get your output thing. That's what statistical prediction is.

**SPEAKER_01** *01:31:58*

Right. But you've done enough types of manipulations that you're no longer able to predict what the output's going to look like. You're no longer able to constrain it, and so it becomes a black box from your perspective epistemologically.

**SPEAKER_02** *01:32:10*

No, no, no, because we know what the goal is. The goal is to match the frequencies from the training data. That's what's going on. And what's the non-linearity of the math do is allow you to do that better and better.

**SPEAKER_01** *01:32:25*

It's not accurate to say the goal is to match the frequency in the training data because most of the inputs you give it are inputs that just aren't in the training data. So what does that mean, match the frequency? That's not exactly the goal. It means the... Sorry, go ahead. No, go ahead, go ahead.

**SPEAKER_02** *01:32:38*

No, it means your final layer when you're coming up with a distribution over your tokens, right? That's going to be informed by the frequencies in your training data.

**SPEAKER_01** *01:32:55*

Yeah, it's inferred by the frequencies, right? But you've trained a complex system where in some vague sense, it's also statistics. But at the end of the day, when you give it a fancy prompt, like I think Elia Satsubra's example of like, therefore, at the end of this murder mystery, we can conclude that the murderer was blank. The thing that goes in the blank is not exactly statistics. It's actually going to be logically connected to the events in the story, right? Similar to how a human would make these kind of logical connections.

**SPEAKER_02** *01:33:19*

Logically connected.

**SPEAKER_01** *01:33:20*

That's because of the amount of the statistics. It's like statistics. But a human brain just uses statistics, right? I mean, you're using this word and you're kind of wanting people to come away with an oversimplified takeaway, in my opinion.

**SPEAKER_02** *01:33:33*

But that's the distinction that we're not just doing statistical pattern matching, right?

**SPEAKER_01** *01:33:39*

This is why I continuously repeat the difference between ideas preceding observations or observations preceding ideas. I'll just keep repeating it because that is why the analogy is broken, right? Okay. All right. So we're starting to head toward the wrap up here. And in terms of what to focus on next, I do have some more classic AI doom train things to throw at you. Does that sound like a good place to take it? Hell yeah. Bring on the doom, baby. Okay, great. Let's talk about agency, because this actually came up in the context of protein powder, right? So the idea is that we as humans, we can decide to want things, and then we can backward chain what actions will get us to those things,

**SPEAKER_01** *01:34:18*

and then we can reevaluate, we can take the next action, and we refer to all that as having agency, right? Being agentic. So, do you see an important distinction in agentic versus non-agentic AI?

**SPEAKER_02** *01:34:32*

I do, yeah.

**SPEAKER_01** *01:34:34*

Well, the word agent is being used in different ways. So like when you have agents in the LLM space, that's just a particular kind of algorithm, but that's different than like human agency. So I don't know. Oh, sorry. Yeah. Did you mean a claim that these are analog? Yeah. Yeah. Cause like, if you get like, you can train agents on like open AI, like, APIs and stuff, but that's just different than agency in the human sense. I just want to make sure that you're not...

**SPEAKER_00** *01:35:00*

Yeah,

**SPEAKER_01** *01:35:00*

let me give you some more framing to where I'm going with this, basically. So today's AI, a lot of our experience with that is it's just like a chat box, and then we ask it a question, and it answers, and then it's done, right? It doesn't, like, come out of the computer and start, like, manipulating our life, right? And a lot of people make the claim of, like, we're fine because AIs aren't agendic. I think Marc Andreessen is very sympathetic to this claim, right, of, like, look, this isn't an animal. It didn't evolve. It doesn't have intentions, right? And we're just not even close to having agentic AI. So at the end of the day, it's just like, it's a tool, right?

**SPEAKER_01** *01:35:28*

Tool versus agent, I guess is the distinction. Do you feel like that distinction helps you feel safe knowing that it's a tool and not an agent? Sure. Yeah, sure. It does. Okay. But I think, yeah, sorry.

**SPEAKER_02** *01:35:41*

Why does it make it? Or what do you think is a distinction? Yeah, sorry. I just wanted to clarify my initial answer. I think I wasn't understanding that you were talking about like LLM agents as they exist right now. And so I feel like those are built on with, you know, very similar at a high level techniques as like chat GPT and stuff. There's nothing fundamentally new. um going on there so i don't view those as just like chain of thought yeah i don't view those as like different in kind to chatbots for instance um so yeah i'm equally as worried about those as i am about chatbots modulo like of course certain engineering things that could happen right like we might have a system so let me

**SPEAKER_01** *01:36:23*

let me ask you this way Yeah. If we hit your 2029 challenge milestone, right, of like, oh, my God, it's actually the most popular stand up comedy on Netflix, right, is an AI generated one. If we hit that milestone, would you be like, oh, crap, I bet agents can now go loose on the Internet? Because in your mind, there's not like a hard distinction, right? I guess it's going to be a pretty, pretty close follow up. Yeah. Well, agents can already go loose on the internet just with rogue hackers and stuff. So I would put them just in the same category as any computer virus, which we've been worried about and developing security for, for the history of computing.

**SPEAKER_01** *01:36:54*

So I've already worried about that to the same amount of worries I have with just viruses. Okay, so I'll state my claim and maybe you guys can just agree, which is just like, if we have really powerful AIs that can answer questions really smartly, right, and just like sufficiently good at answering questions, then we will very quickly also have autonomous systems that do a lot of damage, at least in the virtual world. Is that a good connection that you agree with? Well, we already have the first half of it, but we don't have the second half, right? We already have systems that can answer questions. But we don't have to get even better. I actually think that the question answering is the bottleneck right now to the

**SPEAKER_01** *01:37:33*

reason why the internet hasn't been taken over more thoroughly or the reason why there's not better scams, better fully automated businesses. If you ask why all of these agentic things aren't happening, I would trace it back to the question answering piece actually isn't good enough yet. When you say takeover, do you mean takeover because some malicious hacker somewhere in Russia or Ukraine has intentionally done this? Or do you mean fully on its own, without any human intervention whatsoever, it develops a desire to just overrun the Internet just completely autonomously? Which of the two... scenarios are you talking about? Because the first one I think is completely plausible that hackers will use this to

**SPEAKER_01** *01:38:11*

mess around with the internet. And that's totally something to be worried about. But it's the removing the human from the loop and then thinking all this stuff's just going to happen. That's why I just don't think that's plausible even a little bit. Yeah. Okay. So let me make the transition related to your point. So, okay. So it sounds like we both agree that like, if it got really good at standup comedy and just like knowledge type questions and new knowledge, whatever, then at that point, it would probably also have agentic versions, right? Can we close out that? No, that's a leap. That would just surprise both Ken and myself. And that would be crazy, and a lot of things would change.

**SPEAKER_01** *01:38:45*

But to go from there to all of the Joukowsky Doom scenarios are necessarily going to happen, and they're going to all of a sudden start developing wants and wishes.

**SPEAKER_02** *01:38:54*

Yeah, I mean, maybe, yeah. Sorry, did you finish up?

**SPEAKER_01** *01:38:59*

Yeah,

**SPEAKER_02** *01:38:59*

I'll just say like, honestly, I really think if we hit like the milestone of stand-up, you know, it's the number one stand-up comedian on Netflix. I think this would be like such a paradigm shift that was required that I'm, I don't know what would follow from this. So I'm prepared to say, yeah, I'd be worried that there would be agents. Like I could be worried about a lot of stuff at that point. Like I view that as, um, Yeah, extremely implausible such that, you know, you should definitely ignore everything. If that happens, you should ignore everything I've said on the topic and possibly just invert it.

**SPEAKER_01** *01:39:28*

Okay, yeah, I love that you're setting yourself up for a potential future update. That's awesome. You know, as a rationalist, that's much appreciated. That'd be great. We'd love to prove ourselves wrong. We're on the side of the aisle. That's a little bit popular. Right, right. Okay, so let me connect it to your question, Vaden, where you're saying like, okay, but why am I worried about an AI that nobody even told it to go take over the internet, right? So this brings me to the next Doom Train stop, which is instrumental convergence, right? So basically, I believe in instrumental convergence, right, where I believe that if you just start optimizing AI toward anything...

**SPEAKER_01** *01:40:02*

And it becomes good at just problem solving. Well, it's in the nature of problem solving that most problems get solved better when you just go grab a bunch of power and resources. They help you solve a wide variety of problems. So any AI that just figured out how to solve problems in general would hit on this obvious insight of like, OK, let me just go rob the bank or let me just acquire some resources legally, just wherever they are. So my question for you is, if AI's general intelligence increases to a human level and beyond, right, stand-up comedy, whatever, should we predict it'll converge to this goal-oriented, resource-seeking, power-seeking behavior?

**SPEAKER_01** *01:40:39*

Why don't humans do this? I mean, I find that... Yeah, yeah. I think the main reason humans don't do this is that it's really hard to get away with, right? I mean, because think about this. Remember when the ATM scam was going around and be like, oh my god, you can tell the ATM that your balance is higher than it really is and withdraw cash. And a bunch of people were like, sweet, I'm going to withdraw this cash, right? People tend to kind of do stuff if they can.

**SPEAKER_02** *01:41:02*

Okay, but I mean, okay, you seem interested in IQ. You've brought it up a few times, so, you know... There are people who are in the 99th percentile of IQ. Presumably they're significantly smarter than the rest of us. So shouldn't they be engaging in this sort of behavior?

**SPEAKER_01** *01:41:19*

Yeah. And this is similar to the question of like, why aren't there more terrorists? So my short answer is just when you have a really high IQ, we have successfully set up society such that you can go work at Google and make seven figures a year or, you know, even start your own company and make more than that. And that is actually just going to be a more selfishly rewarding path than trying to rob bankers. Because like robbing banks, yeah, maybe you'll make like a swore, but now you've also exposed like a huge downside. So if you're just doing an expected value calculation, it's actually high expected value to just put your IQ points toward being good.

**SPEAKER_01** *01:41:50*

And that's more true in richer countries, right? So if you live in Russia or North Korea, maybe you do actually become that buy cat hacker. So that's what I think is going on with humans.

**SPEAKER_02** *01:41:58*

okay yeah that my same answer in that case applies to ai like this this comes back brings us back to the to the disagreement over sort of this one super intelligence that can take over everything i think uh intelligence doesn't work like that and you'll need a culture of things or like even if ais are their own things separated from humans right i think this will require culture this will require conflict this will require require them generating the knowledge of how to set up such institutions these are all like These are all aspects of knowledge that humans have figured out. Presumably AIs would figure this out as well.

**SPEAKER_01** *01:42:30*

And let me ask it. No, no, go ahead. So, I mean, let me just give you a form that I think is pretty weak and maybe the easiest to accept, which is just that if we just had an ideal goal optimizer, and I know you guys don't think AI will be an ideal goal optimizer, but do you at least agree that in the topic of goal optimization and ideal intelligences, isn't it the ideal optimizer move oftentimes to seek power and resources just as a way to optimize a goal?

**SPEAKER_02** *01:43:01*

uh putting aside any like moral conflicts putting aside like if that was the be all end all and that's the only goal you have like sure maybe um but yeah again it depends on culture it depends on morals it depends on other objectives you might hold um are you just make sure if we're just talking about optimization

**SPEAKER_01** *01:43:19*

Are you predicting that the more IQ someone has, the more likely they will be psychopathic and just ruthlessly just slashing through other people to get to the top of, to accomplish whatever goal they want? Is that the prediction? That more IQ equals more psychopathy and less empathy and stuff? Not exactly for humans, right? Because humans are also born with deontological kind of rules of thumb. So for example, like, imagine you're the smartest person in the world, and you could even figure out a scheme where you could murder people undetected. Well, as you're carrying out that scheme, another part of your brain that's not just the raw optimization part is being like,

**SPEAKER_01** *01:43:55*

you're such a bad person, you feel so guilty, you should never do this, right? Because you have some part of your brain that's like killing is bad. So that's like how humans are set up. So that's why you get a lot of very high IQ, non-instrumentally convergent, non-psychopaths. And that's not even to mention the fact that like, even if you're really high IQ, you're still running like a significant risk that you're going to get caught, even despite your best efforts, because you're not going to be perfect. So I'm just explaining why high IQ humans mostly don't behave like psychopaths. But the obvious change to the AI is a couple of factors. Number one, they're going to be farther removed from the law.

**SPEAKER_01** *01:44:29*

So you can't throw an AI in jail, for example, and ruin their life the same way you can do it to a human. Number two, they're not going to have that part of their brain successfully programmed in to be like, killing is bad. So the claim is that the smarter you get, the more you want to do all this bad stuff, but yet we've set up society such that that won't happen. The smarter you get, the more plans you can see of how you could potentially seize things in a way that you won't get caught. Now, don't get me wrong. Most plans, I even think somebody with a 200 IQ, most plans they see it back out. Here's how I can legally operate and like do whatever I want to do.

**SPEAKER_01** *01:45:09*

I mean, think about Elon Musk. Right. I mean, you could argue he bends some laws, but he's extremely effective while mostly following the law. Right. And I do think that that's that's the low hanging fruit of a really, really smart human is still staying within the law. But yes, more gray area paths open up to you. I mean, a lot of people are saying Elon is now breaking the law by helping negotiate with Russia before Trump. before Trump actually is the president yet, right? There's a law saying you can't have two presidents. So Elon knows when to strategically bend the law, right? So AI would know that too. That's so interesting. I mean, this just doesn't jive at all with people who I hold on a pedestal of being super smart.

**SPEAKER_01** *01:45:42*

They're not all scheming to try to figure out how to break the law and then be constantly thwarted by the society and regulations. But I'm curious, like, is this how you think? Like, do you continuously?

**SPEAKER_03** *01:45:53*

No, no, no, no.

**SPEAKER_01** *01:45:55*

I'm just, like, genuinely fascinated by this because, like, I find that most people— Well, first of all, I'm not that smart, right?

**SPEAKER_03** *01:45:58*

Yeah.

**SPEAKER_01** *01:46:00*

I'm not smart enough to think I can succeed by bending or breaking the law. So I pretty much just always be like, how do I never run any risk of breaking the law? That's how I operate. I find that the people who I put on the highest pedestal of this, like, man, these guys are just with it, are the ones who spend all their day just reading and thinking and talking about math or talking about philosophy or talking about blah, blah, blah. They're not scheming about how to... um optimize and and just take over stuff they're just if anything they're less less invested typically in some sort of power yeah yeah i would i would make and in fact and like and then if you go like i find talking about iq to be very just awkward

**SPEAKER_01** *01:46:42*

cringe cringy but anyway if you go to like low low iq like 90 or whatever yeah i just find iq is so it was already canceled our audience yeah yeah no your audience has already canceled me so But anyway, isn't it the case that as you go to the left of the distribution, you get more violence, more domestic abuse, more bank robberies, more of all this stuff? Isn't the prediction exactly backwards? And then I want to make one more point, sorry, which is that you said that in humans this happens, but in these other future super intelligent god deity thingies... It will be totally different. But the only existence proof we have of intelligence is human beings.

**SPEAKER_01** *01:47:23*

And so we should anchor ourselves pretty closely to how human beings do it, not Joukowsky's blog posts. The only existence proof we have of intelligence is us. And so if humans do it this way, then it strikes me as unbelievably implausible to assume that other systems will do it some other way. Okay, so it sounds like we've actually slipped into the next topic, which is good because we're getting close to the rabbi, which is we started talking about instrumental convergence. And in the process of saying, are intelligent agents really going to seek power? In the process of that, we slipped into the discussion of the orthogonality pieces, which is the claim that intelligence can be orthogonal to morality.

**SPEAKER_01** *01:48:01*

So meaning any level of intelligence can be paired with any point on the morality spectrum so you could have high intelligence high morality or high intelligence terrible morality or sideways morality right so the idea is these are two orthogonal or perpendicular dimensions and you started me asking you started asking me questions that are basically pushing against the orthogonality pieces because you said hey if you look at humans Aren't the dumbest ones like the most violent and the least moral? And aren't all my smart friends just like these gentle mouth nerds? So maybe the orthogonality thesis is false. And there is kind of like a deep connection between intelligence and reality.

**SPEAKER_01** *01:48:33*

Is that kind of what your position is? Yeah, I'm curious about the orthogonality thesis. It's just a conjecture, right? There's no evidence for this. It's just an assertion. I think there's a strong logical argument. I just haven't heard it. I'm totally open to being persuaded. I just haven't actually heard any evidence. It just seems to be just an assertion or a conjecture. Both of which are fine, but what are the arguments for it? But yes, to be clear, yes, I do think it's implausible. I'm fully with Scott Aronson on this one that the orthogonality thesis just doesn't seem plausible to me. It seems like as we get smarter, we'll absolutely become more moral and more passive and less interested in violence

**SPEAKER_01** *01:49:14*

and taking over the world because cooperation and collaboration seems to be much nicer than... cutthroat domination and subordination and uh so yeah i think it's prima facie implausible but i'm open to hearing any argument in the country you got me by mentioning scott aronson because i will admit scott aronson is somebody who i've been disappointed to see is pretty skeptical of the orthogonality thesis and that's not what i would expect because you know he's such a smart guy and right on so many things but he has expressed some skepticism he so he has basically said what you said of like well maybe a super intelligent agent will, for whatever reason, be moral, right?

**SPEAKER_01** *01:49:51*

He's not saying, like, that's definitely the case, but he's just, yeah, he said that he doesn't find the orthogonality thesis convincing. Yeah, so, and I don't know if he's updated since I think I read him say this, like, maybe two years ago, maybe one or two years ago, but anyway, so you got me there. Scott Aronson does say that. But let's just argue between us. Let me give you the form of the orthogonality thesis.

**SPEAKER_00** *01:50:08*

Sorry, it's not a claim.

**SPEAKER_01** *01:50:09*

It's not an appeal to authority. No, no, I know, I know. I know. Yeah, yeah, yeah, yeah. But I'm just saying for people who think authority matters, which I think it should matter a little bit, you got against. But let me just let me give you a form that's a little weaker than some forms, but I think is like kind of table stakes and like obviously true from my perspective. So what I'll call the weak form is just in the space of possible algorithms, there exist algorithms that are superhuman intelligent and have terrible morality. Like there's just points in algorithm space that are like that. What do you think? How do we know that there exist algorithms that are superhuman intelligent?

**SPEAKER_01** *01:50:42*

I don't know if that's true. All I can say is that there exist algorithms. That's only one way to avoid the thesis, yeah. Well, all I can say is that there's an algorithm that's human-level intelligent. We know that that is the case. But I don't know if there's a superhuman intelligent algorithm. Well, so in that case, if that's true, right? So I guess if people let me phrase it like this, the points that are close to the maximum intelligence possible in all of algorithm space also have points that are like that but terrible morality. This is just begging the question. That's what we're here to be reasoned towards. I don't know if that's true. That's my claim.

**SPEAKER_01** *01:51:16*

So it sounds like in the situation where human intelligence is the max possible intelligence, I think you would agree with the thesis because you know that bad humans exist. So then the interesting question becomes, what if superhuman intelligences exist? Can they also be bad?

**SPEAKER_02** *01:51:28*

So yeah, I would probably say yes here. I mean, I think we never actually got around to debating the feasibility of something superhuman or what that would mean, whether that makes sense. as a concept, but I would say, yeah, I mean, we, you know, we have evidence that smart people can do evil things. So insofar as that's an existence proof of this kind of behavior, that's, that's fine. But also I'd point out that like morality is just another form of knowledge. So insofar as people and civilization as a whole is better at producing knowledge, morality sort of comes along for the ride. Now that of course doesn't mean that people don't make huge mistakes.

**SPEAKER_02** *01:52:06*

But, well, this maybe takes us too far afield, but I'm an objectivist when it comes to morality. So I believe there are right and wrong answers to moral questions. There are better and worse ways for humans to live. And figuring out what those are, that's a question of knowledge generation. And so as we as both a culture and individuals get better at that, then sort of the possibility of super smart people making huge mistakes is less and less. This claim you're saying I'm an objectivist. Is this just the negation of the orthogonality thesis? Uh, perhaps if you want to define it as like moral subjectivism, then yeah, I'm not a moral subjectivist. So if you, if you view those as part and parcel.

**SPEAKER_01** *01:52:52*

Because it sounds like your claim is just like,

**SPEAKER_02** *01:52:54*

there's a correct morality and figure it out if you're smart.

**SPEAKER_01** *01:52:57*

Like, that's basically what you're saying. No, I don't think Ben's saying that.

**SPEAKER_02** *01:53:01*

Yeah, no, no, it's less, I mean, I'm not saying we can't make mistakes, right? And like, again, you know, the 20th century is full of people making mistakes. Um, I'm just saying there is a tendency for us to become more moral. as a civilization and that's not a mistake that's because understanding how to live better uh is a question that there are right and wrong answers to and we can generate that sort of knowledge so you know i'm just saying insofar as we become better at producing knowledge i would expect moral knowledge to go hand in hand with that i don't think there's any total distinction between You know, the realm of moral knowledge in the realm of other knowledge.

**SPEAKER_02** *01:53:35*

I think these are all questions about what to do with our time, how we should live, what to do next, etc. And so we'll come up with better answers to these questions just in case we come up with better questions to, you know, how physics works and how math works and things like this.

**SPEAKER_01** *01:53:50*

I want to give you a scenario that's tailored to your worldview, Ben, where I try to make everything go down really easy except the question of the orthogonality thesis. So the scenario is you're right about knowledge creation. It has to follow a certain process with observation first, and LLMs can't get there, but somebody figures out how to program algorithmically doing all those steps so that it truly creates new knowledge and it's truly super intelligent in the best way and it lives in a computer. Okay, so far is this plausible? Mm-hmm. Okay, so you have like a true super intelligence. And then the question for you is, are you really confident that that super intelligent is going to like love us as

**SPEAKER_01** *01:54:29*

opposed to be like, hey, let me kill some people.

**SPEAKER_02** *01:54:31*

Well, again, this comes down to this just like one super intelligent pie in the sky agent that has everything at its whim that can outthink us at every turn that is infallible, basically. And I think this is an unrealistic... picture of what intelligence entails and so i'm just like not i feel like most of the time in this conversation i've been pretty willing to go along with your assumptions but here i'm just it i can't even imagine this sort of scenario where we have this like super intelligence living in a box and it can just do whatever it wants and totally out think all of the knowledge that we've accumulated as a civilization i just i don't see this as as a possibility like honestly

**SPEAKER_01** *01:55:10*

From my perspective, from our perspective, this is going to be a bit of an inflammatory analogy, but we're almost at the end. So it's almost like you're saying, OK, just assume that Jesus Christ of Nazareth comes back to planet Earth in 2035. Just make that assumption. Then don't you think that this next thing is going to happen? It's like, well, you're asking us to assume something that we believe to be absurd. and then what follows from an absurdity. I know that from your perspective, that doesn't feel that way, but from our perspective, you're asking us to assume an absurdity and then see what follows from it, which doesn't make sense.

**SPEAKER_02** *01:55:43*

Also, yeah, let me just also maybe acknowledge, like, sure, yeah, if we developed a superintelligence, like, assuming all that happened, I don't think there's some guarantee, some law of nature that says this will definitely be good. So yeah, it could be, you know, it could make a mistake in terms of its moral calculation or something. So, you know, if you want to call that adopting the orthogonality thesis, then fine.

**SPEAKER_01** *01:56:00*

Would you say that it makes a mistake or would you say that there's an evil twin version of it in algorithm space that it doesn't even think it's a mistake? It just wants to kill people. Well,

**SPEAKER_02** *01:56:08*

obviously it wouldn't think it's a mistake, but I think we can say it would be a mistake to wipe out humanity.

**SPEAKER_01** *01:56:14*

I think Jesus comes back and the devil comes back. Okay, when you say there's one true morality, you agree it's one true morality in terms of what you feel strongly about, but it's not the one true morality in terms of what some intelligent algorithms might feel strongly about.

**SPEAKER_02** *01:56:29*

Okay, let's forget one true morality. Let's just say I think there are better and worse states for human beings to be in, and I think there are better and worse ways to reach those states. Okay, so I think there are better and worse ways to live. Okay, so forget the word morality. And I think... So yeah, insofar as the superintelligence wiped us out, I think that would be on the bad side of the ledger. You can chalk that up to a mistake.

**SPEAKER_01** *01:56:56*

But it is just the orthogonality conjecture, right? What is the evidence for it? What are the reasons? What are the rationale? Because if human beings are the only thing that we have as evidence, then it pushes against it.

**SPEAKER_00** *01:57:06*

Yeah, I'll give you a piece of evidence.

**SPEAKER_01** *01:57:08*

So why is the orthogonality thesis obvious to me? So it's just because when you have an agent doing anything, Right. So let's just say I built an AI and maybe it's not as super intelligent as I imagine, but it's like really smart. It's like the smartest human level, like whatever it is, it's successfully achieving plans. And those plans often have sub plans. So if the plan is I'm going to make money for my company, you might have a sub plan being like I'm going to clear some land so I can build a factory. So you've got the land clearing sub plan. So the range of possible sub plans is arbitrarily large. So the fact that you have the system, even if it's a good system,

**SPEAKER_01** *01:57:44*

even if it just wants what's best for humanity, it just wants to make money for humanity, it still has this capability where you can just load a subpland into the AI and it can just optimize the subpland. So you can imagine copying and pasting that entire code base and making one tweak where you just take a subplan saying kill all humans, and that's just the only plan, right? So you can just imagine it's a small architectural modification. So algorithms that want to kill everybody are just not far away in algorithm space from algorithms that want to do anything. But yet we've had algorithms for 35 years and no one has died, like, significantly. We haven't had superhuman optimizers, right?

**SPEAKER_01** *01:58:23*

So every algorithm we've ever had, very simply, it has an off button, right? So you just turn it off and then you live. And that's not going to be the case in the future.

**SPEAKER_02** *01:58:30*

Insofar as the possibility of, like, one superintelligence that has a fixed objective function I think that's a contradiction in terms of superintelligence having a fixed objective function, but fine. Insofar as you have that, and somehow we're loading algorithms into it, but it's still superintelligent, whatever. Insofar as that situation arises, then sure. Things could go very awry, and it could turn us all into those.

**SPEAKER_01** *01:58:53*

I think you just kind of agreed to me that the orthogonality thesis is pretty obviously true. Sure.

**SPEAKER_02** *01:58:58*

I mean, I really am not interested in debating this. With all the caveats, I'd just give you five. Can I just make one meta note? This is precisely the move that I was talking about at the beginning of the conversation where I'm talking about this sort of interpolation, this jumping back between these arguments about, like, death by abstract superintelligence, which is totally the realm we're in right now, where we're, like, not talking about anything specific. We're just talking about, like, superintelligence gone awry, orthogonality. Who knows what the hell happens? Who knows how they're built? Who knows how long this takes? And then, you know, why are we worried about this?

**SPEAKER_02** *01:59:31*

Well, we're worried about this because progress in deep learning. And so this is the move that I think gets made all the time and is obviously not bad faith because, you know, I think I don't think you're being bad faith, but I think you're making a mistake in that you're looking at progress and deep learning as indicative of of progress towards this larger unknown thing, right? And so that's where Vaden and I wanted to insert ourselves and start talking about, okay, how do LLMs actually work? Now, you don't buy those arguments and you want to talk about trends and stuff, but from our perspective, this is sort of where we get off the ride and why these conversations are a little

**SPEAKER_02** *02:00:05*

hard and frustrating at times to happen because we feel like we need to, you know, it's like, well, we can't argue with you about the LLM stuff because we just, you know, we get into trend land and we want to talk about mechanistic interpretations of what's going on. And then when you start talking about like abstract super intelligence, then we want to dispute all the premises that these things can actually be built, especially given current technology and our current knowledge. But then we just sound like assholes trying to dispute the premise of all these questions. But there's a reason we want to dispute the premises. And it's because the technological path we're on right now does not indicate at all

**SPEAKER_02** *02:00:41*

by our lights that we're actually going to be able to build these things. So I'm sure this has been a frustrating conversation for people to listen to. And, but I just want to maybe try and defend our perspective a little bit. And like, that's kind of what's going on. That's why we keep talking past each other. And it's because we're just, we're using different analyses. We're using different assumptions. Like, and we're just talking, we're constantly talking at different levels. And I'm not sure exactly how to fix that, but I think that is the dynamic that has sort of like this conversation. Anyway, that's my, that's my spiel.

**SPEAKER_01** *02:01:12*

Yeah, and to review, remember I kicked it off. I had a two-part argument. Part one, superintelligence is likely coming soon. Part two, superintelligence likely doesn't go well for humanity. You made it very clear, right, from the beginning that you guys aren't on board with part one. That superintelligence is coming soon, right? And then when I talked to you recently about these later stops from the Doom train, like orthogonality thesis, instrumental conversions, agency. Yeah, these later stops are part of my part two, right? And you were just entertaining part two. even though you think it's pointless to talk about part two, part one's not color online,

**SPEAKER_01** *02:01:42*

but that's totally fine, right? I mean, mature adults can have arguments about things that are hypothetical, right? Even if you think the premise is going to be false, because I think you're also open to the possibility that like one day, I know you will give a probability to it, right? But maybe there's some chance that in 2029, you wake up and you're like, oh crap, standup comedy is happening. Let's go to what we said about part two. Perfect. Yeah. Let's talk about mainline scenarios, right? So you run the Monte Carlo simulation and just like the most likely thing happens. So in my world, mainline scenario is we keep getting better and better AIs. We get the stand of comedy.

**SPEAKER_01** *02:02:15*

We get the science and we just start getting to the point where the agents can be like, hey, run your own business. Okay, here's my business. It operates online. It prints out money. Oh, and by the way, if you press enter, I can go take over a bunch of other computers because I understand how they're poorly defended. I understand how I can worm through and I can just seize those resources. So if you ever need more computing resources, just press enter and I'll grab them for you. So the AIs just start seeing all of these resources that they can take and it's just up to the humans to let them or not. And eventually it's just too chaotic where the AI is like,

**SPEAKER_01** *02:02:45*

hey, press enter to take over the whole internet, press enter to take over this power plant. And things just don't work when there's all this super intelligent chaos. So that's kind of like how I see things playing out until it's just like untenable. And by 2040, I don't necessarily expect to be alive. That's kind of my mainline scenario. What is your mainline scenario like the next 15 years?

**SPEAKER_02** *02:03:04*

Go ahead.

**SPEAKER_01** *02:03:09*

yeah um steady steady progress in the same way that we've had before modulo trump stuff which actually does put a bit of a speed limit on my optimism to be honest the trump stuff does make me a bit more worried um but that aside just lms are going to be super exciting for the next 10 years there's going to be all sorts of secondary technology and third tertiary technology that's coming about then it's going to just become as commonplace as the iPhone. Maybe we'll get some cool VR. But in general, I don't expect any crazy catastrophe in my lifetime or the lifetime of my children. But I'm like super curious because you have kids, right? And do you think that there's like a 50% chance that...

**SPEAKER_01** *02:03:51*

like your kids are going to die like is that that sounds like a pretty mentally anguishing position to be in and the 50 number is equivalent to huntingtons so if you have huntingtons you have a 50 chance of of giving your child huntingtons and if i knew that i had huntingtons i would not have kids um and it was like this is not a gotcha i'm just like very curious to know how you square the circle in here yeah uh yeah i mean so yeah i think there's a 50 chance that my kids and everybody else i know is gonna die and it's just like i mean look one thing is you gotta um there's the 50 chance that they won't die and i think maybe the difference with the huntingtons is that it's just like with huntingtons i have an alternative so maybe

**SPEAKER_01** *02:04:28*

i can like adopt a kid that doesn't have huntingtons i think that's probably i mean i feel like there's a causation thing is that if everybody dies with the huntingtons that like you'd be There's a fascinating thing. I think if everybody dies together, it's not like, why did I have another kid if everybody dies together? I feel like it's just like, well, I did my best. Yeah, yeah. I mean, I genuinely think that that must suck to have kids under those circumstances. So, yeah. Yeah, I mean, look, it does kind of suck to be a doomer. I mean, I guess it has upsides, which is, I mean, one upside of being a doomer is just like, you know, if something is just like not that important,

**SPEAKER_01** *02:05:05*

that, you know, it gives you perspective of stuff, right? It's like, hey, well, you know, I have bigger fish to fry if like the world's going to head anyway, right? But at the end of the day, I just, I don't find it as interesting to talk about like the implications of being a doomer because at the end of the day, it's like, I think somebody should be a doomer if and only if it actually looks like PDU is high. I think that's the only reason why I'm a duper. It's not because I like the duper lifestyle. No, for sure. Yeah, no, for sure. Yeah, totally. Just to get back to your mainland scenario. So if you think to 2040, right? So there's been a few turns of the wheel and a few generations of AI are behind us now.

**SPEAKER_01** *02:05:38*

And you're just, you're not seeing that stand-up comedy happening, right? So you kind of see a plateau hitting or, you know, similarly like an artwork, right? Are you seeing like, are you still seeing like human designers have a job? I'm just curious, like what's the extent to which you see an AI transformation happening?

**SPEAKER_02** *02:05:54*

Yeah, that's a good question. And I agree with Vaden that we're going to see all sorts of filters from, or filter downwards rather, from this technology. And I think it's going to be, over the next decade, we'll see continued adoption in the private sector. And hopefully the public sector. Yeah. the public sector has a way of falling well behind the private sector so unclear what will happen there but uh yeah i think we'll see like continuous um adoption of this stuff over the next 10 years such that uh it'll be fairly ubiquitous technology um i'm unclear yeah i i hesitate to make predictions on the actual progress of the technology itself as it's being developed maybe i'll give you some

**SPEAKER_02** *02:06:34*

conditional predictions which would be something like if we don't see any big um improvements or any big new algorithmic developments. I think we'll see this stuff sort of stall out. I think there's a limit, as Vaden was saying earlier, to how much juice we can squeeze out of these things, right? Like once we've used up all the high quality data... on the internet. I think there's only so far you can push these. And I suspect that these companies are actually realizing that themselves. I think that's what 01 was about, where they say, okay, actually, you know, GPT-5 is not looking as promising as we thought. So what we're going to do is increase inference time compute to try and make it better i think that has also oh

**SPEAKER_02** *02:07:18*

one is intriguingly better at some things but i had hasn't promised nearly uh the extent of the improvements that they had promised where they said this is like going to be having a phd student in your pocket um i wish that was the case but it is absolutely not the case so i think we're starting to see this sort of stalling already of course someone could come up with like a new architectural advance maybe you know the next transformer or something or maybe like reg or something becomes huge and people really figure out how to use this flawlessly with existing tech but I think so anyway so what I'm trying to say is I think we will need some big new advances for this technology at the frontier to keep moving forward at the pace

**SPEAKER_02** *02:08:00*

that it's been moving forward recently And, if that doesn't happen, then I think we're going to see the stuff start slowing down. I'd also add one, I don't know if I'd want to call this a prediction, but if I had to bet, I would bet that the people that are most likely to develop agi um however exactly wanted to find that are probably not computer scientists i would imagine that actually coming out of like the neuroscience community or something or people doing neural computation or something like that so i think computer science has actually gone down the precise wrong path that you'd want to do if you want to get to agi and i think we'll look back at this time period you

**SPEAKER_02** *02:08:40*

know in 50 years being like those were some awesome algorithmic improvements that let us do a bunch of stuff in domains where you have lots of data. That was great, but we realized this was absolutely not the route to AGI. So that's my prediction.

**SPEAKER_01** *02:08:53*

Maybe Jeff Hawkins will build AGI. Have you read his stuff? He's very neuro-inspired. No, I don't even know who that is. I haven't even heard the name. Yeah, I haven't heard his name. Yeah, he's very interesting. I haven't checked in with him in a few years, but he was one of the first people that I heard about who was like, yeah, we're building AGI, we're basing it on the brain. He's been doing it for more than 20 years, I think. It was very interesting, but I don't know if he's been part of the LLM revolution. So anyway, so you guys basically foresee another AI winter, and you think maybe summer will come once the neuroscientists have a chance to weigh in,

**SPEAKER_01** *02:09:22*

and maybe within a century or two, we might actually get human-level AI.

**SPEAKER_02** *02:09:26*

Sorry, I wouldn't want to say foresee. That's why I said conditional prediction. So I really don't know if people will come along with another architectural improvement like the transformer. I was just saying, if that doesn't happen, then I foresee, yeah, just a slowing down. I would foresee a slowing down. I don't know if I'd want to call it AI winter.

**SPEAKER_01** *02:09:42*

Yeah, I would say AI. Yeah. Yeah, I wouldn't say I winter at all. I think there's huge numbers of cool things coming down the pipeline. I think voice and latency and stuff is going to be transformative when everyone has it in their glasses like I do with the Meta Ray-Bans or whatever. I think that vision and multimodal stuff is super exciting. I think that doing video generation and audio all at the same time, also super exciting. And then there's going to just be this whole suite of different tools that can be used and Um, like right now you can do video prediction, like maybe five or six seconds, but you want to be able to do it more. And then when you can do that, then you can start making like simulators and stuff.

**SPEAKER_01** *02:10:19*

And so, no, I don't see an AI winter at all. I think there's a lot of exciting stuff, but it's just, I don't see AGI. It's going to take humanity longer than a hundred years from now to figure out why human brains are smart. One thing that's interesting about the brain that Deutsch points out is that the brain is not an input-output function. Because you can put somebody in a float tank and have no sensory inputs coming in and nothing coming out, but yet the brain still works. So I think there's going to require fundamental foundational insights and developments at the level of philosophy, at the level of how do we think about algorithmics not via the lens of a function?

**SPEAKER_01** *02:11:02*

How fundamental is that? Or hear me out. Just have a loop that every second gives ChatGPT a spacebar token. Sure.

*02:11:13*

Yeah.

**SPEAKER_01** *02:11:14*

Yeah. Problem solved. Yeah. Problem solved. But I don't want to put any concrete prediction on when it's going to come. And I'm not going to say that super intelligence is going to come. All I can say is that human level intelligence must be programmable. But anything beyond that is just speculation. Okay, fair enough. Yeah, so I think I've hit on all my AI doom topics. What do you guys think? Anything else you want to hit on or you want to recap? Maybe those final words, which is, I would love for the audience to imagine that they are in 1970 and listening to Paul Ehrlich. talk about the inevitability of overpopulation and looking at the trends and what

**SPEAKER_01** *02:11:59*

possible arguments could come and refute him that people are going to keep making more people, that the population has been accelerating at an exponential rate, that there's a finite amount of resources, that When the population gets to 20 30 40 billion there's going to be all sorts of wars and there's gonna be absolute climate apocalypse and then what happened then the trends just changed it just stopped because trend extrapolation is not a very robust way to make foundational and terrifying predictions about the future and so the irrefutability of Paul Ehrlich's arguments in 1970 like I know what it must have been like to listen to him now because that's what listening to Eliezer Yukoski is

**SPEAKER_01** *02:12:44*

like in 2024 and so I just want to leave that thought with the listener and that's the last thing I want to say Okay, well, I want to tell the audience that I don't see myself as extrapolating a trend. I just think human-level intelligence, it's like we tend to think it's like so good, but it was just barfed out by evolution from other primates, right? And it was limited by the size of a woman's pelvis that the head has to fit through. So it's not like we have big heads. It's not like we suck up a lot of power. It's not like our neurons with their chemical neurotransmitters are operating that quickly. So I think this waypoint along the intelligence spectrum...

**SPEAKER_01** *02:13:20*

is a waypoint that at some point is going to be passed. So that's my part one, right? That's why I think superintelligence is possible at some point. Okay, so I'll give you guys the last word. Ben, go for it.

**SPEAKER_02** *02:13:31*

I don't have much to say. I mean, I think I sort of gave my spiel earlier. I'm concerned a bit that we were talking past each other most of the time. I wasn't sure exactly how to align us on the same page. We'll see what the audience thinks. I think it is possibly another... frustrating conversation to listen to so sorry about that audience if uh if you're out there banging your head against the keyboard right now um i think so yeah you say you're not following trends um i think the trends versus sort of principles or mechanistic uh analysis to have on here is a fairly useful one for just diagnosing uh how these conversations can go wrong um and like i think a lot of the people you have on the

**SPEAKER_02** *02:14:15*

podcast that you agree with you guys tend to talk about trends and just like these things going forward and and you you rarely dive into the details which again is fine um but yeah i think that's maybe a useful lens to to just have on these sort of conversations in general but um Yeah, I don't have much to say other than that. I mean, there's lots of interesting stuff we could discuss at some point that we didn't discuss, just like the possibility of how many steps up the ladder are there past humans, right? Is it like chimp to human and then you can go arbitrarily smarter than that? Are there limits to what humans can understand? How powerful is the human brain or is the human brain in some sense universal?

**SPEAKER_02** *02:14:54*

Uh, all interesting questions that we didn't touch on that those don't bear directly to what we chatted about today, but would be fun to chat about some point in the future. And, uh, yeah, I'm look forward to waking up one morning in 2029 and realizing that Netflix is filled with, uh, with, you know, chat GBT likes that stand up comedians, perhaps not stand up if we haven't figured out embodiment yet, but at least, uh, you know, voiceovered. chat gpt comedians and movies produced by chat gpt and all this stuff and i will recant at the feet of the doomers at that point and come beg you for beg you for your mercy and uh try and understand exactly how i went so wrong all right thinking

**SPEAKER_01** *02:15:35*

get ready for the best stand-up comedy of your life right before you get killed Can't wait. Laughing our way into the apocalypse. Yep, yep, yep. All right, so personally, I actually am not frustrated by how this debate went. I thought it was a good debate. Of course, I'm disappointed that you guys won't see the truth of doom, but I thought it was a good debate because we both got our points out there. I think we understand what each other's position is. Hopefully the viewers understand it pretty well. And that's all I hope for with these conversations, right? Is just stake out two positions. And what's always fascinating is nobody's ever staked out that position before on my podcast, right?

**SPEAKER_01** *02:16:14*

So it's like people can be wrong in so many different ways. Happy to be one of them. Absolutely. Yeah, that would be great.

**SPEAKER_03** *02:16:20*

Yeah, totally.

**SPEAKER_01** *02:16:21*

Nice. Yeah, thanks for having us on again.

**SPEAKER_02** *02:16:22*

This was so much fun.

**SPEAKER_01** *02:16:24*

Yeah, it was fantastic.

**SPEAKER_02** *02:16:24*

Yeah, it was great.

**SPEAKER_01** *02:16:25*

It's always good vibes. My pleasure. All right, so we're planning to, in about six months, let things evolve, and we'll do a rematch. We'll probably find more things to argue about. Awesome. Hell yeah. Looking forward to it. Can't wait. Hope you enjoyed listening to that debate. Ben and Vaden have been really good sports, and even though we disagree on so many things, it's been fun to have him as new friends, or should I say frenemies. In the meantime, before you go, I want to share with you one of the greatest AI risk explainer videos I've ever seen. I watched this for the first time a few weeks ago, and I couldn't believe how good the quality was. My friend Michael, who runs the website lethalintelligence.ai, I'll put that in the show notes,

**SPEAKER_01** *02:17:06*

He spent over a thousand hours working on this video and it shows. The animations and the deep points that he's making all hit very hard. I think you'll have a good time watching it. To give you a little taste of this awesome video, I'll play a clip for you right now. And if you like it, you can head over to Michael's channel linked in the show notes and watch the full video. Here we go.

**SPEAKER_00** *02:17:27*

The way people usually think about super intelligence is that they take someone very clever they know, like Albert Einstein, and they imagine something like that, but better. It's also common to compare intelligence between humans and animals. They imagine that we will be to the super intelligence similar to what chimps are to humans. This kind of thinking is actually misleading and it gives you the wrong idea. To give you a feeling of the true difference, I will use two aspects which are easy for the human mind to relate to and you should assume there are actually even more fundamental differences we cannot explain or experience. First, consider speed.

**SPEAKER_00** *02:18:12*

Informal estimates place neural firing rates roughly between 1 and 200 cycles per second. The AGI would be operating at a minimum a hundred times faster than that, and later it could be millions of times. What this means is that the AGI mind operates on a different level of existence, where time passing feels different. To the AGI, our reality is extremely slow. Things we see us moving fast, the AGI sees us almost sitting still. In the conservative scenario, where the AI thinking clock was only 100 times faster, Something that takes 6 seconds in our world feels like 600 seconds or 10 minutes from its perspective.

**SPEAKER_00** *02:19:03*

To the AGI, we are not like chimpanzees. We are more like plants. The other aspect is the sheer scale of complexity it can process like it's nothing. Think of when you move your muscles, when you do a small movement like using your finger to click a button on the keyboard. It feels like nothing to you. But in fact, if you zoom in to see what's going on, There are millions of cells involved precisely exchanging messages and molecules, burning chemicals in just the right way and responding perfectly to electric pulses traveling through your neurons. The action of moving your finger feels so trivial, but if you look at the details,

**SPEAKER_00** *02:19:49*

it's an incredibly complex but perfectly orchestrated process. Now imagine that on a huge scale. The AGI, when it clicks the buttons it wants, it executes a plan with millions of different steps, it sends millions of emails, millions of messages on social media, creates millions of blog articles and interacts in a focused, personalized way with millions of different human individuals at the same time. And it all seems like nothing to me. It experiences all that similar to how you feel when you move your finger to click your bottoms. Where all the complexity taking place at a molecular and biological level is in a sense just easy.

**SPEAKER_00** *02:20:37*

You don't worry about it. Similar to how biological cells, unaware of the big picture, work for the human, humans can be little engines made of meat working for the AGI and they will not have a clue. and will actually get much weirder.

**SPEAKER_01** *02:20:55*

So good, right? So again, just check the show notes for a link, watch the whole video, share it with your friends. Hopefully we'll spread the ideas of AI existential risk.

Source: https://lironshapira.substack.com/p/ai-doom-debate-vaden-masrani-and#transcript
