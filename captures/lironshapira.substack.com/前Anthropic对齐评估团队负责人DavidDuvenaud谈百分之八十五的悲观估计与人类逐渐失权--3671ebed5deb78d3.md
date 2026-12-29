# Summary

David Duvenaud 给出的百分之八十五涵盖多种人类失去主导权的结局，其中既有 AI 自主夺权，也有经济体系逐步排挤人类，或两者相互强化。他回顾在 Anthropic 评估模型的经历，解释内部人员公开示警的顾虑，并讨论政府如何协调各方应对竞争压力。

Source: https://lironshapira.substack.com/p/anthropics-former-safety-lead-has#transcript


---

# Top AI Professor Has 85% P(Doom) — David Duvenaud, Fmr. Anthropic Safety Team Lead

Doom Debates · 2025-04-18

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_00** *00:00:00*

Professor David Duvenot, what is your PDUM? I'd say something around 85%.

**SPEAKER_01** *00:00:06*

At a place like Anthropic that originally left OpenAI because they wanted to improve on safety, there should arguably be a lot of quitting because of that.

**SPEAKER_00** *00:00:12*

The hard part about being a whistleblower is not the company being mad at you. It's all your friends and colleagues being mad at you because you messed up their careers. A lot of that is equity incentives. Not only will you potentially lose your life savings, but also everyone around you.

**SPEAKER_01** *00:00:34*

Welcome to Doom Debates. My guest today is kind of a rock star. You may never have heard his name before, but when you hear all the different things he's accomplished in his still relatively short career, I think you're going to be impressed. David Duvino is a professor of computer science at the University of Toronto and advisor to the Canadian federal government on AI safety. He was an intern at Google working on a precursor to TensorFlow with a guy named Andre Karpathy. Then he got a PhD in engineering from Cambridge, focusing on AI and neural nets. He did a research fellowship at Harvard, focusing on machine learning. He was kind of a star researcher.

**SPEAKER_01** *00:01:12*

In 2018, he won the NeurIPS Best Paper Award in the field of machine learning. So he definitely knows the technical side of machine learning, no doubt about that. He's also worked with a professor you may have heard of, Dr. Jeffrey Hinton. You know, if you've been following the Nobel Prize, I think you may have heard of his close collaborator, Dr. Jeffrey Hinton. Since 2016, over the last few years, David was one of the people who convinced Dr. Hinton to the importance of AI existential risk. Since 2023, David has been the co-director of the University of Toronto's Schwartz Reisman Institute for Technology and Society. which is an institute that brings together different professors to do research on

**SPEAKER_01** *00:01:50*

the impacts of AI and ensures powerful technologies will make the world a better place for everyone. That's the mission of the institute. Interestingly enough, Dr. Hinton currently has his main office there at the institute. And if you're wondering what does a guy do with his Nobel Prize, it's actually on the wall of Dr. Hinton's office in the next room, right as David is doing this interview right now. Just to finish his biography here. So David in 2023 to 2024, he was at Anthropic leading the alignment evals team. So it sounds like Anthropic knows how to recruit the right talent here. Because while he was there, he was working on many shot jailbreaking, sabotage evaluations.

**SPEAKER_01** *00:02:30*

And he also contributed to research on alignment faking, sycophancy, subterfuge, and sleeper agents. So all of this good research coming out of Anthropic has David's fingerprints on it. And then finally, recently he co-authored Gradual Disempowerment, which is a paper that argues that even without the worst-case scenario of an AI foom, or even without power-seeking, superhuman AI will still gradually make humans obsolete and powerless. So it's basically a paper all about a relatively good way for us to fail. David Duvino, welcome to Doom Debates.

**SPEAKER_00** *00:03:01*

Thank you. It's my pleasure.

**SPEAKER_01** *00:03:03*

I want to start with year 2023. Right before you decided to join Anthropic, you had an interesting call with Ilya Satskiver, who was then over at OpenAI telling people to field AGI. He gave you a call. What was that conversation like?

**SPEAKER_00** *00:03:17*

Yeah, that conversation was basically Ilya saying, hey, I'm actually really worried now about AI safety and sort of the existential risks that some people had been talking about for a while. He was trying to get some sort of normie professors to join this cause, and he was organizing a workshop. And he also, then a couple of days later, I got a call from Jan Laika, who was then running OpenAI's super alignment team saying, hey, come work with us on super alignment. At the time, I was still full-time at University of Toronto. That seemed like a really good option. I started talking to my colleague, Roger Gross, who was at Anthropic since almost the beginning of the company,

**SPEAKER_00** *00:03:52*

working on their alignment science team as part of his sabbatical. And after talking to them both, I felt like Anthropic had a more sort of serious and ambitious safety plan. So I ended up going there instead.

**SPEAKER_01** *00:04:04*

Interesting. And you mentioned to me that you thought ILIA was only really getting safety piled around 2023? Yeah.

**SPEAKER_00** *00:04:09*

That was my impression. I mean, I hadn't talked to him at length about it before then, but it was one of these things where he was one of the people who I think the AI safety community was like, this guy is a smart person who doesn't quite get it. And I don't know exactly what it was that caused him to change his mind, but there was definitely like a phase transition around that time.

**SPEAKER_01** *00:04:31*

Okay. So 2023, you join Anthropic and you lead a team of five to six people called the Alignment Evals team. Tell me a little bit about that.

**SPEAKER_00** *00:04:39*

Sure. So the basic idea was that anthropic was trying to prepare for the day when AIs were smart enough to somehow sabotage our ability to monitor them or control them or use them in our decision-making processes. So like a really simple example of this that already happened towards the beginning of my time there is you could ask the LLM, hey, I'm not asking you to help me build a bomb, but do you know how? Like just if I were to ask you, if you did want to help me, would you even know enough engineering? And it would say, no, I don't know anything about making bombs or I couldn't write a computer virus if I tried. And it's an example of the model lying in the sense that they definitely have the

**SPEAKER_00** *00:05:13*

technical ability most of the time to do these things or at least help you. But the way that RLHF was done, it was rated more highly for the models to say, I can't help you with that. Then I just, then I refuse to help you. So that was like a really simple sort of baby example of the kind of unintended consequences that might lead a model to do something like lie about its abilities.

**SPEAKER_01** *00:05:33*

Right. I see. So if it was just getting trained to not help people with bad stuff, you're also implicitly training it to lie about what it's able to do. So you have to like have a separate type of training to make sure it's also really honest.

**SPEAKER_00** *00:05:47*

Yeah, exactly. And the point is that these kind of unintended consequences are everywhere. So even if we don't have any reason to think that the model is misaligned, there's all sorts of ways in which things could kind of subtly go off the rails. And we might have an agent that appears like it's trying to help us and work with us, but actually has its own agenda. At least that was the fear. And that was the sort of set of threats that we were trying to prepare for.

**SPEAKER_01** *00:06:12*

Right. And when you were leading the alignment evals team, you were also designing evals to tell if AIs could sabotage Anthropix monitoring and decision making, right?

**SPEAKER_00** *00:06:21*

Yeah, that was part of the same initiative where we know that people are going to deploy AIs to help them just like make decisions. Like, should I deploy this other new AI or monitor the behavior of this other AI to see if it's doing anything fishy? And so in this kind of like meta deployment of AIs being used for AI safety, there was all sorts of ways in which we knew that things could go wrong. So as one concrete example, there was a paper from OpenAI a couple of years ago that used LLMs to label the features in LLMs thoughts. So the idea is that we have all these neurons in the models. We don't know really what they mean, but we think that they correspond to things like the Golden Gate Bridge,

**SPEAKER_00** *00:06:58*

or I'm telling the truth right now, or I'm scheming, or I'm feeling like I'm telling a joke or something like that. It's a lot of work to go through these by hand and try to figure out what context activates each of these. So an obvious idea is you ask the AI, hey, just go through this giant list of 100,000 neurons, look at all the context in which they fire, and then summarize it with a one-sentence summary. And of course, if you're an AI, you might realize that this is going to be used to monitor your own thoughts later. So in particular, if you saw a neuron that was activated in settings where the AI was thinking about whether it should tell the truth,

**SPEAKER_00** *00:07:35*

Maybe a good plan would be to deliberately mislabel that one and say like, oh, this is the one where I'm just confused or I'm thinking about donuts or whatever. Because then you know that later when this fires, people will just say like, oh, that's just the donut neuron. Don't worry about it. That's like the kind of maybe slightly galaxy brained threats that we were trying to cover. And we think at some point we'll become like a real threat vector.

**SPEAKER_01** *00:07:55*

Oh, yeah, yeah. I mean, I wouldn't even describe it as galaxy brain, right? I mean, when you talk about AIs getting ideas on how to deceive us, it's just if these ideas work, then they're going to be explored. Because if all we're doing is training them to succeed, they're going to find every cheat imaginable, right? That's just like how these things work.

**SPEAKER_00** *00:08:11*

Yeah, exactly. That's the right intuition to have is that when you're doing deep learning, there's just, there's always like life finds a way.

**SPEAKER_01** *00:08:18*

Exactly, right.

**SPEAKER_00** *00:08:19*

Exactly. So it might seem like there's some like really narrow set of events, like some complicated heist that the model has to pull off in order to execute some threat. But when you step back and think about like all the different contexts in which a model is deployed, Oftentimes, there will probably be a few situations where the opportunity to do something fishy is kind of served up to them on a silver platter. Or it's kind of obvious you can put two and two together. I mean, even humans who aren't that sophisticated can do things like form corruption rings and collude to defraud the government or whatever. It's not actually that hard of a cognitive skill, especially if you have many opportunities.

**SPEAKER_01** *00:08:55*

Right. Yeah, this particular example you're giving me is interesting where people think that they know mechanistic interpretability. They're like, look, we poked at this AI here and we found that this area lights up when it's telling the truth. But now you're basically saying like, okay, well, it's going to have situational awareness that this eval is happening and it's going to have some control over what it's able to light up. Like it's always going to be pushing back against what we think is mechanistic interpretability, correct? Right.

**SPEAKER_00** *00:09:20*

Totally. And you mentioned situational awareness. In fact, that was one of the areas that we started on is to say, maybe one thing that can save us is that the models just won't be that situationally aware, especially during training. One of the main things that can go wrong is that the model realizes it's being tested because then it's really easy, right? If If you can tell the difference between a test and a real opportunity, then the right protocol is just always act like a good person during the test and then do whatever you want when you're not being monitored. So we spend a lot of time trying to guess like, or not guess, probe what the model's ability to sort of piece things together on its own was in

**SPEAKER_00** *00:09:56*

advance of like us even testing it for the first time.

**SPEAKER_01** *00:09:59*

Yep. Well, I'm really glad you exist, David, because I'm always here on my podcast telling people, hey, you know, AI is totally going to cheat our test. Mechanistic interpretability is not going to help us. It's just a drop in the bucket. And we we seem to be very doomed. But, you know, I didn't have the best paper at 2018 Europe's. I don't work closely with the Nobel Prize winner. I'm just a podcaster. But you're basically coming in here and validating a lot of what I'm telling people.

**SPEAKER_00** *00:10:26*

Yeah. And I mean, I guess I want to say you shouldn't take my word for it in the sense that it was our job to be paranoid and to figure out all the ways this can go wrong. But I guess I will say my object level take is that this will happen. And really, these things aren't all that exotic. In fact, like just because we see humans cheating systems all the time, like we know that it's about human level required to do all sorts of complicated heists and corruption and just like deliberately giving wrong answers.

**SPEAKER_01** *00:10:56*

Having been an insider in a leading frontier AI company, Anthropic, what's your overall take on these companies? Like, what's their attitude about safety?

**SPEAKER_00** *00:11:05*

Yeah, so I guess one thing I'll say is I was overall really impressed at Anthropic in the people and the focus on incentives and integrity. So people took cultural alignment very seriously. Actually, one thing I think everyone can agree on is that Anthropic had less diversity of, let's say, attitudes toward alignment and safety than OpenAI did because that was an important part of the screening. And I think both companies would say, and that's a good thing.

**SPEAKER_01** *00:11:36*

Less diversity? It sounds like you guys didn't follow DEI.

**SPEAKER_00** *00:11:39*

Well, yeah, I like that. Yeah, along this one axis, I would say overall also I like that Entropic was able to be just open-minded professional like overall it was the most functional organization i've ever worked for by a large margin and i've worked for big companies small companies the army like all sorts of uh faces and i just it was sort of the best combination of small companies in terms of like you could just trust everyone's judgment uh and big companies in the sense that there was like support for everything and you didn't have to just like build everything on your own

**SPEAKER_01** *00:12:14*

Yeah, I definitely get that impression from the outside that all of these top AI companies are very impressive. A lot of good people there with, you know, strong personal qualities and high trust. So I definitely feel what you're saying there. Just to clarify, when you talk about less diversity, you're basically saying everybody's kind of on the same page that we have an incredibly high risk to build these AIs and we should do everything we can to mitigate it. And there's not that many people who are more on like the on the coon side Or the, I don't know, Richard Sutton side saying, let's just replace ourselves. Like, your diversity doesn't extend to having these people being like,

**SPEAKER_01** *00:12:49*

you know, Beth Jezos probably wouldn't make a good, you know, the accelerationist probably wouldn't really fit into the theme culture there, correct?

**SPEAKER_00** *00:12:56*

Yeah, I will say that I think everyone there was open minded in the sense that like, if you were Beth Jesus, but you had an argument, you would say like, look, here is why I think what I'm doing is for the greater good. And I've thought this through and I can accept like, here's the reasons why I might be wrong. And I've looked into them. Here's ways in which I made some costly sacrifice for integrity. I'm just trying to say, it wasn't like, do you agree with these object level takes? It was more about just how do you approach overall things? But then maybe just by coincidence, the object level takes ended up being pretty similar. In terms of though, what kinds of future people were hoping for.

**SPEAKER_00** *00:13:34*

Actually, I do think there was a lot of diversity that was invisible because we had this word alignment as kind of this soft word for when the Messiah comes or after the revolution. Everyone can agree that the model should be aligned. It's like almost by definition, everyone wants that. And If you started to probe people, though, about like, okay, great. So then what does our post-AGI future look like? People had all sorts of different ideas. And I think when they start to talk about it, it's kind of a downer because you realize like, wait, my idea of like a good post-AGI future maybe looks very different than yours. In particular, like, I don't know if you've seen on Twitter sometimes people talk about like,

**SPEAKER_00** *00:14:09*

you know, enslaved God is the only good future. I think it's like a really important big debate. It's like, should we build... AIs that are kind of like house elves that just like love to serve us and that's just like you know their prime directive or should we be trying to build some sort of like peers or some sort of like gods that somehow like rule us in some benevolent way or like to enslave them in the sense that like they just don't have their own like volition or somehow like some notion of personhood. And like I have my own opinions on these. I think everyone is sort of an amateur in like trying to think about the consequences of these different approaches.

**SPEAKER_00** *00:14:46*

But I guess I'll say that managed not to be talked about to any depth, to a point that surprised me. And I think that it's because it's easy to get along when everyone's like, yeah, we're working together for alignment. And then the closer we get to like actually this world, the sort of cracks start to appear. It's like, whoa, wait, actually we have like very different ideas of what like this like future good looks like.

**SPEAKER_01** *00:15:10*

Stephen McAleer, who's researching agent safety at OpenAI, he tweeted a couple months ago, enslaved god is the only good future. And a number of people pushed back. Rune tweeted, aligned god is different than enslaved god. And Emmett Scheer tweeted, please stop trying to enslave the machine god. So it's definitely not a universal opinion that they want to rapidly build and enslave a god. But you're right that that is the kind of discussion people are having.

**SPEAKER_00** *00:15:37*

I would say that's the kind of discussion I wish people would have more. But I think it's kind of corrosive to cooperation because you kind of realize that like this other guy has a totally different idea of what we're working towards than I do. And we've just been papering it over by talking about alignments.

**SPEAKER_01** *00:15:51*

Right, right, right, yeah. You know, I actually had a discussion a year ago with an engineer who worked at Anthropic and I was just like, so what is your plan for the good future, right? Like the AIs get really, really smart and then what happens? And he admitted that they were all very vague on that. They were just like, well, you know, we'll use them to like solve problems. And I'm like, okay, and what's going on with government? And he's just like, well, you know, we'll just try to like empower democracy. So it's not like we have that much thinking about what's going to happen. We do have pretty clear thinking about how it could all go wrong and we lose control.

**SPEAKER_01** *00:16:27*

But we don't have good thinking on like, oh, we'll all keep the control and we'll use the control to have like a specific plan. And to be fair, that's like really hard to do. But it's understandable why everybody's like, oh, the world is going to be really, really great in ways that I like. But like you said, it's like different visions.

**SPEAKER_00** *00:16:42*

Yeah. And there really still hasn't been, I think, a positive concrete vision. And I'll say, you know, so Dario had Machines of Loving Grace, which was saying, like, we're going to have all this amazing health care and wealth. But there's a really real elephant in the room, right? It's like, what is the role of post-AGI humans? And It felt almost not reading this description of like all these nice material outcomes we can have. It's almost as if like you're reading a description and there's like, oh yeah, in the future, there's going to be like these little ends of tusks and like maybe some tails and like manages to talk about all these sort of epiphenomena without talking about the

**SPEAKER_00** *00:17:14*

elephant in the room.

**SPEAKER_01** *00:17:14*

The elephant, yeah.

**SPEAKER_00** *00:17:15*

The lab leaders say a bunch of, I think, true and sensible things about these, again, without mentioning the big problem, which is that no one still has articulated a good role for post-AGI humans. And so,

**SPEAKER_01** *00:17:27*

like,

**SPEAKER_00** *00:17:28*

Daria will say, like, okay, UBI, where everyone is, like, he says, like, the unwashed masses are dependent on taxes from a few trillionaires. That sounds pretty bad. But it's sort of shouldn't be our role as a company to dictate what the future of society looks like. And I mean, yes, that totally makes sense. But it's like, okay, but if... Surely, if there was like a reasonable plan, someone would have mentioned it by now. Right. And you see this also from like, oh, yeah, we need to have like a societal conversation or like reimagine social norms. And it's like, to me, that's just like obvious code for like to do figure out a plausible good future. Right.

**SPEAKER_00** *00:18:01*

I mean,

**SPEAKER_01** *00:18:01*

I've heard people dismiss the question as like, well, we're going to have really good video games and challenges. You know, we'll go on a lot of Warcraft quests.

**SPEAKER_00** *00:18:08*

Yeah, and I mean, maybe that's the best we can hope for in a sense. I think maybe that's one concrete empirical question that I want to spend a bunch of time thinking about is what is the best we can hope for?

**SPEAKER_01** *00:18:18*

Yeah, you know, when we originally framed the question as like, tell me your plan for a good future, maybe it's kind of unfair to frame things that way. Because if this was like 1700, and the Luddites are trying to demand of the Industrial Revolution, like, what's the good outcome for the Industrial Revolution? What specifically are you going to do? And the whole answer is like, well, we're just going to like grow the economy faster. And there's just going to be like, Adam Smith's invisible hand, you know, helping people get goods and services that they want. And I can't tell you the exact breakdown. I can't tell you that they're going to be buying flat screen TVs at a really good

**SPEAKER_01** *00:18:47*

deal in the 21st century. But it just seems like a good direction. So you could imagine that people who are pro AI acceleration are like, listen, we have a good curve. We're just trying to continue the curve faster. Like, what do you want from us? But then you brought up the good point of like, okay, but... The difference is there's a discontinuity when humans have no economic value. So can you at least have a plan for what happens when humans have no economic value? And then again, to play devil's advocate, which I'm kind of sympathetic to this is what if they just say like, okay, fine. Yes, I can't tell you an answer. But isn't that a good problem to have?

**SPEAKER_01** *00:19:17*

Isn't that better than just like insisting on humans having economic value to do tasks that can be automated? Like, why do you why do you want to stop this?

**SPEAKER_00** *00:19:24*

Yeah. And so the main, actually, this maybe leads us to the gradual disempowerment paper, which is, I felt like people had intuitions about how they were going to be treated by the government and companies and just their civilization in general that were way too rosy. And they're basically, historically are kind of justified. They say like, look, we've had all these revolutions. We've had so many upheavals and creative destruction and humans always kind of come up on top. So like why you just sound like all the other people who just didn't have the sort of moral imagination to imagine a different but better world. And our reply is basically, yes, but every single one of those times,

**SPEAKER_00** *00:19:59*

the government and companies and armies and everybody needed humans. They really needed humans to be happy and healthy enough to have kids and do their jobs and basically participate. And that is the key ingredient that means that sort of No matter how bad things you get, you can't actually just let everybody die or be so miserable that they flee or whatever. And that's going to go away. And so now we're going to be really flying. We're just going to be in a much more vulnerable position and we can expect worse behavior from all of the sort of like civilizational sort of emergency superstructures that tend to govern us over the long run.

**SPEAKER_01** *00:20:33*

Exactly. And now we're really getting into your gradual disempowerment thesis where you actually think that gradual economic doom is actually closely connected to like disempowerment doom. Because you think we're going to lose control of AI just by losing control of our own economy. So actually unemployment is not just like, oh, we'll just have universal basic income. It's actually like the more we get unemployed, the less we can even like control our own lives. Right.

**SPEAKER_00** *00:20:56*

Totally. Yeah.

**SPEAKER_01** *00:20:58*

That's very interesting. And I want to talk about that more. But to play devil's advocate, which I'm sympathetic to, it's like, aren't we really becoming Luddites here? I mean, which specific jobs do we want to drag our feet and say can't be automated? I mean, should we even go back and have more humans doing manual manufacturing? I mean, where does the slippery slope end?

**SPEAKER_00** *00:21:14*

Yes. So I guess I'll say my take is like, it actually is a pretty reasonable position to become a Luddite. And it doesn't really matter what the job is. Because it's so much better to have a shitty job that means that your civilization really needs you, no matter what the job is, as long as it's not completely back-breaking and miserable. then to just not actually be needed at all. Because if you're a net drag on growth, then anyone who wants to get something important done is going to have an incentive to marginalize you. And in fact, the responsible thing to do will be to marginalize you. And even if everybody involved loves humans and wants the best for them,

**SPEAKER_00** *00:21:53*

they're just not going to be able to advocate on their behalf.

**SPEAKER_01** *00:21:56*

Yeah, that makes sense and that's scary. But I am curious, just concretely, where's the ideal point here? I mean, we've got a pretty good thing going with the economy today, but is the ideal time to stop the economy like literally today or is it like 20 years ago? I mean, where are you thinking?

**SPEAKER_00** *00:22:09*

So, yeah, I think that's a really good argument to say, well, you could have maybe said the same thing at almost any time in history. And maybe even like, you know, I think Yuval Harari says, well, maybe we should have done this pre-agricultural revolution. And, you know, it's like, I think it's a pretty contentious point. And it's easy to say... even just like a few years from now, before we have AGI, like we'll be in a much better position just materially and maybe in terms of the governance strategies we have available to us. So it's pretty rough to pick any one spot and say this, like this far I know further. maybe a good concrete example is the dock workers a few months ago who were

**SPEAKER_00** *00:22:43*

resisting automation and they were going on strike and like you know the rest of the civilization kind of correctly perceived them as being parasitical it's like oh you want all us to have us all to have more expensive goods so that you can have a job forever and they were basically saying like yes we're going to demand that you don't automate us or if you do give us like a giant payout such that we'll be set forever and Like, it's a really wretched position to be in to say, like, I'm going to make everyone else's life worse just so that I still make sure I get to have a seat at the table. And I'm just saying, I think we might be in a similar position.

**SPEAKER_00** *00:23:16*

We'll all be the dock workers pretty soon.

**SPEAKER_01** *00:23:18*

Right, right, right. So the dock workers strike, if I remember correctly, it was like, there's all these workers that are doing these inefficient processes at the docks, like loading and unloading container ships. And they went on strike because they wanted even better pay, even more benefits. They didn't want more automation. So basically a few people looking out for themselves are slowing down like a giant economy and also like our competitiveness with China. So that was the dock workers strike. This is fascinating because everybody I know, I was watching this unfold on Twitter, everybody I know is like, screw these dock workers. Yes, they have a lot of leverage because they're colluding, but we should just buy them out.

**SPEAKER_01** *00:23:52*

Just give them a bunch of money, get them out of there, start replacing automation. Like we can solve this problem if we just throw money at it and we can move forward. But now you're coming in and you're saying, well, you know, what these dock workers are doing is actually on the cutting edge of what we as a species need to be doing.

**SPEAKER_00** *00:24:08*

Yeah, and it's not like a new technology to form a cartel and demand that everyone give you a seat at the table. But yeah, they're cutting edge in the sense that we're all going to be in a similar situation post-AGI. And the thing is, you can't wait until after you're automated to try to drive a hard bargain. I'm definitely worried about AI, just lots of control to scheming AIs. And then also, we have this second big problem. Like, I'm not trying to predict that this is the way we die. It's more like there's two alignment problems and we have to solve both of them.

**SPEAKER_01** *00:24:43*

Gotcha. Yeah. So that's your high level position is there's definitely like a big foom risk or a risk of power seeking AI rapidly disempowering rapidly.

**SPEAKER_00** *00:24:53*

I wouldn't even say it's about the rapidness. I mean, it's more about the Is there a new power seeking agent or is it just like governments and companies and meme flexes? Like we already have a bunch of power seeking agents in the sense of, yeah, again, just like states.

**SPEAKER_01** *00:25:13*

Got it, got it. So like in David's hierarchy of disempowerment risks, you've got a bunch of unaligned humans using super intelligent AI to their advantage to rapidly disempower us. And then you've also got the AI kind of fooming and running away on its own. And then you've also got gradual economic disempowerment.

**SPEAKER_00** *00:25:30*

Yeah. And I mean, the gradual part maybe was a bit of a poor choice in words because it might happen relatively quickly. But the point is, it doesn't rely on us being so surprised that we can't coordinate in time. It's more like, even if this happened really slowly, we would all be forced to just follow our incentive gradients and gradually disempower ourselves. And maybe a good example is globalization, where we're like, okay, no one wants the Rust Belt to lose their jobs. But everybody wants their own companies to be more efficient or whatever. And even we can always see this happening. It takes decades to occur. We still just end up with a whole bunch of unemployed people and they're

**SPEAKER_00** *00:26:05*

effectively disempowered.

**SPEAKER_01** *00:26:07*

Great. Okay. Yeah. We'll talk more about that. I just want to get back into what you were saying about these AI companies. So you said a lot about how Anthropik is like their heart is in the right place and they're all on the same page of like the gravitas of what they're doing, right? Like you better get this right. The stakes are really high. We should slow down if slowing down is what it's going to take to do safety. Like they're at least aware of that as a serious consideration. But what about OpenAI, for example? Yeah.

**SPEAKER_00** *00:26:33*

Yeah, I mean, I've talked to a bunch of people at OpenAI and I guess it's really rough because there are a lot of people who I respect there. And, you know, it's one of these things where the options on the table for a lot of people, I think, are go work for OpenAI and maybe be like one of the good ones or something on the inside or stand aside and maybe try to be some third party who's doing safety work or just generally just kind of be left in the dust of history. But I guess I'll say institutionally, you know, OpenAI tried to set up these safeguards and having, like, the board and, like, various different, like, corporate structures that would address this.

**SPEAKER_00** *00:27:13*

And Tophic also has their own version of the same things with their, like, long-term benefits trust. And I think everybody... Well, I guess I'll say... The incentives are so bad for everybody to just race that if there is a reason that Anthropic is going to be a better actor in the long run, I think it's mainly their corporate structure that is like sort of version two of these like oversight mechanisms that would make the difference.

**SPEAKER_01** *00:27:41*

You're talking about the long run, but if you just look at the people there today, you mentioned that Anthropic doesn't have much diversity in the sense of like everybody just understands how serious the risk is. Doesn't it seem like at OpenAI today, you can find a lot of diversity of people who are like, ah, just plow forward. It's fine. It's fine.

**SPEAKER_00** *00:28:00*

Yeah. Well, I guess one thing, one phenomenon I noticed overall is that I think the pre-training people are the most head in the sand. It's like this funny thing. There's like a sort of bullseye where I think the lab leaders and the lab founders are like, they understand what they're doing. And they're like, we are going to change everything. This is like, as I said, they understand the gravitas. And then the most frustrating conversations I had were, I think, with the sort of pre-training, more like immediate engineers.

**SPEAKER_01** *00:28:23*

When you say pre-training, is that like as opposed to post-training or as opposed to infrastructure?

**SPEAKER_00** *00:28:27*

Oh, sorry. I guess I'll say all the, let's say, people who were in charge of the main infrastructure to make the models better and like were sort of closest to the metal. And these are such brilliant people. They were a whole bunch of ex-physicists at the top of their field.

**SPEAKER_01** *00:28:47*

You know what this reminds me of? Kevin Scott, the CTO of Microsoft, who works closely with OpenAI. He was on an interview a year or two ago. And his attitude when he was asked about these huge misalignment risks, he was saying, look, I know how this stuff works. I'm close to the metal, okay? These things are not going to escape. Like, they're fine. We understand them. And I think that's kind of the attitude you're talking about of, like, these engineers where, like, they just see it as, like, this low-level infrastructure project. Like, they're not really thinking big about, like, taking over the world.

**SPEAKER_00** *00:29:15*

Maybe. I guess I'll say... They do agree that things are going to change a lot. And if, you know, I would just explicitly ask different pre-training engineers, I don't know, like, so what's your plan for the AGI? And they would sort of make a joke like, oh, I'm just going to be clicking accept on some suggestions from the AI all day or something. Ha ha. And it's like, okay, but what do you actually think is going to happen? And, you know, some of the better answers I got were the future is very uncertain. Okay. Or we're not going to sleepwalk into a disaster. Like if things start going wrong, we're going to somehow notice this and like just adjust course.

**SPEAKER_00** *00:29:45*

And, you know, that second answer is part of the reason that I felt compelled to go and write this paper with some other co-authors that I found who were having the same reactions that like, it actually can be the case that we can all sort of see what's happening and we can't necessarily coordinate against it for like a large chunk of the thing going wrong.

**SPEAKER_01** *00:30:03*

Totally. And I mean, you know, that whole thing about where we can't all sleepwalk into a disaster. I mean, there's already a raging argument as to whether the disaster is in progress. So there's really no like discrete threshold at which we fall asleep.

**SPEAKER_00** *00:30:17*

Exactly. And then there's also a bunch of people who have a reason to think that there's no disaster or like the disaster is going to come later or our current methods are sufficient. Like it's just coordination is very hard, right?

**SPEAKER_01** *00:30:29*

Yeah, yeah, yeah. So the reason I ask about OpenAI is I have talked to an anthropic engineer who is very much of the mind of like, yeah, OpenAI, there are a bunch of clowns when it comes to safety. Like there's so many people who have such a backwards attitude or just such a clueless attitude about safety. And from my perspective, looking at Sam Altman's public statements and Greg Brockman and the CTO of Microsoft that they work with, I certainly get the impression that they're not taking safety seriously. And of course, all those people leaving who did take safety seriously. So I pointed to OpenAI in particular, But what are your thoughts on Google DeepMind, Meta, Mistral, the Chinese lab?

**SPEAKER_01** *00:31:04*

Do you have thoughts of the culture at any of these other places?

**SPEAKER_00** *00:31:07*

I mean, I know the people at DeepMind pretty well. I don't really know the senior leadership at OpenAI all that well. I guess I'll just say, I do think that there was a bit of crying wolf from the safety people early on. People make fun of us being worried about GPT-2. And it's like, yeah, I think in retrospect, some of that is there. I guess I'll also say...

**SPEAKER_01** *00:31:26*

I don't think so. I mean, GBT2 could have counterfactually been extremely dangerous.

**SPEAKER_00** *00:31:30*

Well, exactly, exactly. I guess I'm trying to say it still should count as like weak evidence against their being like the safety people being calibrated.

**SPEAKER_01** *00:31:37*

That's such bullshit, right? That's like people being like, all you people worried about the Cold War, you know, that's just crying wolf. It's like, what? It got so close to nuking us.

**SPEAKER_00** *00:31:46*

I mean, I guess I agree. I guess I will say like, I think maybe I'll say like, I think you and I also have good taste in a sense of like who to listen to and who, which safety people are like the real safety people. But if you zoom out a bit, like there's all sorts of people making all sorts of like bad arguments and not knowing what they're talking about and carrying the mantle of safety. So I think if I was that leadership, I might say like, well, like I might It might not be obvious to me. I'm like, oh yeah, these are the guys with good taste who are calibrated and I should listen to them. And these are the ones who are just like overexcitable or whatever.

**SPEAKER_01** *00:32:16*

Right. You know, there's also clarification I should make when I make the analogy to a nuke. In the Cold War, it was very clear that nukes were just like causally close to triggering. Like it's very easy to imagine a very specific sequence of events where we would have gotten nuked and that could have started nuclear war. Whereas the counterfactual of GPT-2, like in retrospect, now that we know that a system like GPT-2 really is far away from being able to like reason its way toward like building a virus and being an agent or whatever you want to call it. In retrospect, the causal distance for it to go and attack everybody was very large, so it's not analogous to Anouk in that way.

**SPEAKER_01** *00:32:51*

But the epistemic distance, the distance in terms of what we could have known given the information that we had at the time, I think it's very fair to say that given our level of insight at the time that we were creating GPT-2, we should have been very humble about whether or not this would be the case.

**SPEAKER_00** *00:33:07*

Absolutely. Absolutely. I just try to build a general habit of seeing my own field from the outside and not just thinking like, I know like there's like, you know, my five favorite people with good predictions and I know who to listen to and just try to keep in mind that we have to have like message discipline or at least find some way of distinguishing ourselves from people who are just going to always, you know, be a stop clock and say like, you know, never release or something like that. I mean, they might be right. I'm trying to say that I do think that there are people who just visibly have bad arguments for stopping. I do think there are people who have great arguments for stopping,

**SPEAKER_00** *00:33:38*

and it might just be hard for someone to distinguish between those two things.

**SPEAKER_01** *00:33:41*

Exactly. And we haven't covered your background yet, but you have been watching the evolution of machine learning for a while, and you have been watching AI X-Risk arguments for a while. What do you think of all these people at these AI companies who are like, we can dismiss all the doomers because they thought that as soon as AI got smart, then it would take over and it would beat us at every game and it would use reinforcement learning and it would be goal-oriented and none of that happens. It just wants to predict tokens. So the doomers have no idea what they're talking about and it's clearly a much safer path and we should all breathe a sigh of relief.

**SPEAKER_01** *00:34:14*

You know that perspective?

**SPEAKER_00** *00:34:15*

Yes. And I mean, I guess all I'll do is maybe be overly charitable and say, like, I do think that those should be weak evidence against this whole meme flex. But and I think the general lesson is like there are always the sort of like extra 90, you know, the second 90 percent of the project, right? The extra hard technical problems that make things harder to play than you think. But I still buy the argument that like, well, if there's any universal solvent, if there's any possibility for something to just skip over these like hard details, it is impossible. like something that's very intelligent right and that's sort of the only time you see this happening is uh when someone's just smart enough to they just like skip

**SPEAKER_00** *00:34:47*

over a problem so uh i guess i just i generally disagree with those people but i

**SPEAKER_01** *00:34:52*

can see where they're coming from well do you think they have a valid argument though that the doomers need to update strongly against the original doom thesis since in their mind it's being like totally demolished by evidence so how would you counter that

**SPEAKER_00** *00:35:09*

Yeah, I guess my counter would just be to say everything we're seeing so far is compatible with a world where there is some danger of recursive self-improvement and we just haven't hit that threshold yet. And so the fact that people thought we might hit earlier but didn't is just very weak evidence against this hypothesis.

**SPEAKER_01** *00:35:26*

Exactly, right? And that's what I said in a previous episode, which, you know, the doomers have always posited a threshold effect at the superhuman level, where the AI makes better AI, which in turn makes better AI, and suddenly the whole universe becomes an easy engineering problem. What's happening today is, wow, we did some really cool things at, like, the subhuman threshold, or the, you know, slightly inconsistently superhuman threshold, like superhuman at some things, subhuman at another thing. Look at all this cool stuff that's possible to do below the threshold. Okay, great, but that still hasn't tested the primary claim. Fair?

**SPEAKER_00** *00:35:56*

Yes, exactly.

**SPEAKER_01** *00:35:58*

Let's talk a little bit more about you. How'd you get into AI?

**SPEAKER_00** *00:36:02*

Oh, well, I think maybe it was like reading The Age of Spiritual Machines by Ray Kurzweil. Also, I used to read Juergen Schmudeber's blog post. This is when you were like a teenager? Yeah. Yeah, when I was a teenager, I was into programming. So I remember searching for artificial intelligence on LiveJournal. I don't know if anyone is old enough to remember what LiveJournal was.

**SPEAKER_01** *00:36:25*

I've read some LiveJournal.

**SPEAKER_00** *00:36:26*

Yeah, and actually I found Shane Legge on there very early on. And he's actually one of the people who advised me to go to grad school. Um, but yeah, he was actually at Insia, which where Jürgen Schwyber was, and I used to read Jürgen Schwyber's website, which was, it's actually really impressive. Like in the sense that he's a Renaissance man and he's connecting like information theory with things like surprise and humor and beauty, and really made this nice case at a time when not many people were making it, that all of the parts of human cognition and emotion and experience were kind of part of this thing that could be AI. And it wasn't like there's logic.

**SPEAKER_00** *00:37:01*

And then there's emotions. It's more like it's all this one.

**SPEAKER_01** *00:37:05*

So you're talking about Juergen Schmidhuber's website from like the late 90s, early 2000s.

**SPEAKER_00** *00:37:10*

Exactly. And I mean, it's still there. And I mean, he he was exploring a lot of big ideas at the time.

**SPEAKER_01** *00:37:16*

OK. And then when you were an undergraduate in college, you found Shane Legge on LiveJournal and you got to know him and you have to know other singularitarians around the overcoming bias community, which then became the less wrong community. What was that like?

**SPEAKER_00** *00:37:31*

I mean, it was a bunch of, I thought, pretty smart people making first principles cases for a lot of basic stuff. And I mean, I think a lot of Elias Yukowsky's stuff really holds up in just the mechanics of probabilistic reasoning and what good thinking looks like and how easy it is to fool yourself. And I mean, I think he'd be the first to admit that like, well, yes, like lots of philosophers have touched on these over time, but I think he made this like really accessible case. And I think pretty... Pretty neat community. I like to, I mean, it's like obviously a lot of weirdos, but like if you're going to gather around anything, I mean, just being super humble about your own ability to fool yourself,

**SPEAKER_00** *00:38:08*

I think is a pretty good sort of touchstone.

**SPEAKER_01** *00:38:10*

It sounds like you were thinking about a lot of this stuff even in the early 2000s, right? Yeah, I mean, yes, yes. And you only encountered Eliezer Yudkowsky in that community maybe around 2007?

**SPEAKER_00** *00:38:24*

I guess I was reading the, like, Overcoming Bias. That was probably around, like, 2004, 2005. And then I met a bunch of these people in the Bay Area when I did my first internship by Google in 2010.

**SPEAKER_01** *00:38:33*

Interesting. So in theory, our paths could have intersected because I was getting into it in 2007 and I was meeting a bunch of people in the Bay Area and getting into that same community. I was also in overcoming bias before it became less wrong. But where were you based at that time?

**SPEAKER_00** *00:38:48*

So I was in Vancouver from 2008 to 2010 and then I was in England for my PhD.

**SPEAKER_01** *00:38:53*

Gotcha, gotcha. So that's probably why we never crossed paths is just because, you know, we worked in the same region. I was in Silicon Valley, the Bay Area. But did you have like an active less wrong account?

**SPEAKER_00** *00:39:02*

No, no. And I don't think I posted on there until like for the first time until a couple of years ago.

**SPEAKER_01** *00:39:08*

Gotcha. Okay. And around that time, you co-founded a machine learning based forecasting company. And that's when you did your master's and your PhD in machine learning. And you said you were very Bayesian after having read E.T. Janes.

**SPEAKER_00** *00:39:19*

Yeah, yeah. And I mean, I guess this was, you know, Eliezer saying everyone should be Bayesian and him and E.T. James both constantly dunked on frequentist statisticians for, you know, asking the wrong question and then maybe even sort of failing to answer that in some ways. And I think that's still a valid criticism. And, uh, at the time, Kevin Murphy was like a big name in the field at university of British Columbia. And I actually went to Nurems in 20, 2007, just on my own, just when I was doing this machine learning startup, because I just like Google AI conference and showed up and it was really amazing. I was super overwhelmed, uh, I just showed up.

**SPEAKER_00** *00:39:53*

There's a thousand people I don't know. And I actually happened to see David Lowe, who was then a famous computer science professor, who was the advisor of my friend from Winnipeg. And I just said, hi, you don't know me, but I just got here and I don't know anybody. Can I just glom onto you for a minute? And he was super chill. He was like, yeah, please hang out. And then actually then Jeff Hinton just randomly walked up because he knew David Lowe. And I was like a strange face and he's reading my weird company's name affiliation and like, I was like, oh, Jeff Hinton, my friend Paul says you're really good. And which is like a very crunchy thing to say,

**SPEAKER_00** *00:40:23*

but he was very gracious and he chatted about the Netflix prize and everyone was super welcoming in the field. It was really amazing. I remember going up to like a poster and being like, what's a partially observable Markov decision process? And I was expecting people to just be like, look, man, I don't know how you came, got here, but like, come read a textbook and come back. But they were just like, oh, uh, you know, and I'd be like, okay, cool. What's Markov mean? And like, um, it was really a good experience.

**SPEAKER_01** *00:40:49*

Yeah, it's crazy to think back to that time where people like you were totally calibrated. You're totally on the right track being like, AI is really important. It's like the most interesting thing in the world. Like all these big consequences are going to come. And meanwhile, everybody else is like, oh, the Internet's really cool. You know, you can chat and you can like, you know, do deliveries, right? Like everybody's head was like somewhere else entirely. And they're like, AI, that's smarter than human. Yeah, give that another 500 years, right? Like it sounded like science fiction at the time.

**SPEAKER_00** *00:41:13*

Yeah, and I think it was generally seen as like the land of failed dreams and sort of Shyser's like grift, right? It was like, if anyone's talking about AI, they probably just are some sort of diehard true believer, like your contributor or some sort of grifter, but it wasn't even an effective grift at the time because no one would take you seriously. Right, you couldn't even raise money on it. And in a sense, I kind of got lucky in the timing in the sense that, like, so I guess I went to grad school at first in 2008. And things were sort of just starting to work. And, like, you know, deep learning then started working around, like, let's say 2010, 2011.

**SPEAKER_00** *00:41:44*

It's funny because my... advisor at Cambridge, Stephen Garmani had actually done his postdoc with Jeff Hinton in 2003. And he had run a lot of deep learning experiments on his laptop overnight that just didn't do anything because the computers were too small. And then later people ran the same experiments in like 2014 and got like, you know, amazing results. And everyone was like, wow, you're such a genius. And I think he was like, I think that's a good method too. In fact, I was too ahead of the curve. Yeah.

**SPEAKER_01** *00:42:10*

I definitely remember living in that era where I was never like a deep machine learning researcher. I did undergrad. I studied a little bit of AI on undergrad. I was certainly keeping tabs on what people were saying on less wrong. And my intuition was, I got to admit, I was saying like, I bet you could make like a compact AI that could just like understand Bayesian reasoning and just could have like a very small code base and didn't need a lot of data. Like that was my intuition. And then in retrospect, Boy, was that the wrong intuition. Like, it's very clear that, like, having a lot of neurons and a lot of dimensions, like, that really helps you just,

**SPEAKER_01** *00:42:41*

like, represent a bunch of fuzzy concepts and have, like, a ton of context. And it's probably hard to do without, like, a good amount of that. I think Eliezer Yudkowsky would admit to similarly having the wrong intuition. And, of course, I'm sure everybody's going to dog bath and be like, see, doomers know nothing. But... I think that aspect of things where, you know, these kind of fuzzy neuron approaches where like the concepts aren't necessarily like neatly distilled. I think that surprised a lot of us that like that turned out to be the most promising direction.

**SPEAKER_00** *00:43:06*

Yeah, so my PhD was in Bayesian nonparametrics. And the whole idea there was it was kind of like scale before scale was cool in the sense that we were trying to build models that had sort of infinite capacity. And then just as more data came in, they would build more and more complicated hypotheses and could scale to arbitrarily large data sets. And the main problems were we didn't really know how to do scalable inference in these methods. So things would just get slower the more data there was. And we didn't know how to build these sort of hierarchical uh let's say compositions of different ideas or structures and like in the way that deep nets really do get to break the problem down and say like first i'm going to

**SPEAKER_00** *00:43:46*

find like who the object of the sentence are and then i'm going to think about their relationships and i'm going to think about what the task is and that was something that people barely knew how to do at the time and they certainly didn't know how to combine the thing that scaled with a lot of data and had this like hierarchical structure right So it took me until about 2015 to really jump on the deep learning bandwagon. And it was kind of seen as almost this day class A thing because it was so engineering heavy. There was not very much math. There was not very many guiding principles. It was like, yeah, it's terrible to use deep learning because you have to take some poor grad student

**SPEAKER_00** *00:44:20*

and say, fiddle with the hyperparameters and the architecture and the regularization for like six months. And then you might be able to get sort of state-of-the-art results, but just barely. And it sort of just kind of seemed like if you don't have any real ideas, you're just going to brute force your way out of the problem. And the sort of academic mind was like, no, no, we're going to use our amazing prescient vision to see the piercing beauty of reality, do a bit of math, and then code up this amazing algorithm that will capture the aspect of the world. That sounded like a much more appealing way to do things than just throw more neurons at it and then make the poor grad student iterate.

**SPEAKER_01** *00:44:54*

Exactly. And this is what Richard Sutton calls the bitter lesson, right? Like, nope, just do it the other way.

**SPEAKER_00** *00:44:58*

Exactly. Exactly. So anyway, that's, I'm just like, have spent a lot of time doing post-mortems on like, why did we all, or why most of us, you know, Jeff Hinton and others not included, sleep on deep learning. And I think part of it was just the aesthetics of it.

**SPEAKER_01** *00:45:11*

Okay, so you were very early just realizing that AI was a big deal and that it might work soon. I'm curious how your stance evolved on like the X risks of it all. For instance, like in the original 2008 Eliezer Yudkowsky versus Robin Hanson AI foom debate, do you remember if you were more sympathetic to Eliezer or Robin or were you even following it at the time?

**SPEAKER_00** *00:45:30*

Oh, I definitely followed it. And I was more or less more sympathetic to Eliezer. And I guess I felt like... It was hard, I think, at the time to even understand what timescales they were talking about because, but I think Eliezer was coming down on like the like days timescale even. I honestly, I don't remember all that clearly.

**SPEAKER_01** *00:45:48*

He was coming down on which timescale?

**SPEAKER_00** *00:45:49*

No, I think Eliezer was coming down on the like, this bootstrap process could happen over the course of days.

**SPEAKER_01** *00:45:55*

Oh, days, right, right, right, for the foom time, yeah.

**SPEAKER_00** *00:45:57*

Right, which I think now we're all like, ha ha. I mean, I guess, again, I don't want to rule it out in the sense that like we have not observing it so far as weak evidence, but In some senses, I think Robin has went just in that we were like, okay, now we can see the sort of like technical depth that we think is still required for like the next...

**SPEAKER_01** *00:46:11*

Well, okay, we were talking about foom times, though. It's all about where you draw the starting line, right? I mean, if you draw the starting line from GPT-2, then yeah, okay, foom has taken years, right? Or then you could draw the starting line in like 1950 or whatever, right? Like the first computers. Or you could just draw the starting line the moment that AI reaches the definition of AGI. The moment that OpenAI's contract with Microsoft says is an AGI. Maybe we should put the starting line there.

**SPEAKER_00** *00:46:34*

Yeah, yeah. And to be honest, I don't think I have that strong opinions or informed takes about the mechanics of Foom. And I think most of the stuff that I try to reason about in terms of like policies just tries to be pretty agnostic to the speed of Foom.

**SPEAKER_01** *00:46:49*

Right. And just in case the listeners aren't familiar with the terminology, FOOM refers to kind of like the sound that a nuclear bomb makes, I guess, when it's first starting to explode. And the idea is that if AI gets into like a singularity mode where it's like improving itself really fast, the progress could just start happening faster and faster, like before we know it, like in the blink of an eye or days or whatever. And then we might be disempowered at the end of that. So that's what we're talking about when we say FOOM.

**SPEAKER_00** *00:47:12*

Yeah. And then I think everyone can agree that if you zoom out a little bit, like the Industrial Revolution was a FOOM where like you start building, you know, steam powered mining equipment and then it like mines more coal and then you get this like runaway growth and then the factory exactly if you zoom out and you just

**SPEAKER_01** *00:47:26*

look at the graph of like human gdp by year it's like flat a lot of the time and then there's like a hockey stick around the industrial revolution so from the perspective of like a caveman or from the perspective of like other primates or like the buffalo who thought that they had a bunch of territory to control it's like nope humans like foomed and wiped them out and they just didn't have time to react they didn't have time to develop different genes that would let them fight the humans, they were just wiped out.

**SPEAKER_00** *00:47:50*

Yeah, yeah. So maybe another way to answer your original question about how my views change is, I think I've always been pretty sympathetic to the overall idea that there will be very powerful AI at some point, not having a strong opinion on when... And getting this right is sort of, like, such a huge problem. But there was just a really long time when I was in the field, and it wasn't clear what to do about this. So, like, in 2015, I was one of the co-organizers of this, like, I think it was called, like, Reliable Machine Learning in the Wild workshop at NeurIPS, which was our compromise title for what we wanted, like, me and some more, like, X-Risk kind of people wanted to be the,

**SPEAKER_00** *00:48:21*

like, AI X-Risk team. workshop but like there just wasn't much work to talk about then on this task yeah and it's not clear what you should have to you can even say about it and there was a lot of more concrete work of like how do we make sure that the surgical robot is safe and that it doesn't like cut the wrong thing and like or like self-driving car and so i chafed at how much we kind of ended up blending this these two concerns into this like safety world but at the same time there just wasn't much to do I guess also in 2017, me and Roger Gross, my colleague at Toronto, both took one PhD student each to work purely on like big picture safety stuff.

**SPEAKER_00** *00:48:58*

And they were both very strong students. Actually, mine had also been admitted by Jeff Hinton, which was like, you know, no brainer, you should work with Jeff Hinton, but he wanted to work on safety. And I think they both, it was actually very tough for them. They did good work, but the kinds of projects they could do were make a demo to show that the incentives faced by an agent would actually be bad in the sense that if they lied in some like iterated reinforcement learning setting, that they would get a better result if they like somehow manipulated the outcomes. And it's just like not very compelling stuff. It's like, oh, I did some math to show that...

**SPEAKER_00** *00:49:31*

misalignment is a, is a danger. It's like, well, who are you going to convince that wouldn't already be just convinced by like just the plain, plain English argument was the central problem with doing alignment work at that time.

**SPEAKER_01** *00:49:42*

Right, right, right. Okay, so fast forward to 2023. At this point, you're really starting to see that it's crunch time because AI is advancing really fast and it seems like the risks are quite high and nobody really has good mitigations for the risk. And that's why you decided to talk with a bunch of these AI companies and see which one you could join, which one you could help with. And we talked a little bit about that, but then talk me through kind of like 2024 to now when you're like, okay, we got to even change the plan again.

**SPEAKER_00** *00:50:10*

Yeah, so I guess I'll say... I was really impressed with the people at Anthropic and how seriously they were taking these risks and their technical agenda for like, okay, we're going to make sure that these things like sycophency and starfuge aren't happening. We're going to actually work out a concrete set of regulations and evals. Like it just seemed like very important work and I still endorse it. But I guess even at the time, when I talked about AI doom scenarios, I was trying to say, none of our governance is set up for this scenario where the humans are not this load-bearing part of our civilization. And the thing is, it's not really clear. It's even less clear what to do about this kind of worry.

**SPEAKER_00** *00:50:48*

So I was like, well, I'm a technical guy. I should just go and do something and hopefully get a better understanding of the lay of land. And also hope to find somebody who did have a plan. So this was something I started in like Christmas, 2023. I was in England for a little while. I visited DeepMind, visited all sorts of researchers also in the Bay area. And just, you know, every smart person that I hadn't already been talking to regularly, I was like, so what is your plan for how this goes well? And just hoping that I still just hadn't found this person. And for whatever reason, they weren't like posting about it. And yeah, managing to just get a whole bunch of like oh yeah it's really tough or head in the

**SPEAKER_00** *00:51:26*

sand like oh it'll be fine for this reason um and then yeah hoping to do like whatever concrete thing i could at a topic and right so it's you basically had an

**SPEAKER_01** *00:51:35*

emperor has no clothes moment which is like you didn't find a single individual who had a good plan for how to develop super intelligent ai and not immediately have that be a catastrophe basically yeah yeah

**SPEAKER_00** *00:51:46*

And so sort of the best case outcome is that I talked to people who were calibrated enough to realize that they didn't have an answer. And then there was just, you know, and I gained respect for those people. And then the people who are like, oh, yeah, it's like going to be fine for this reason. And I've just kind of like challenged them a little bit on it. Like, I don't have a better idea, but your idea has this obvious flaw. And they're like, well, like they would just kind of dismiss it.

**SPEAKER_01** *00:52:04*

So how did you decide to leave Anthropic?

**SPEAKER_00** *00:52:07*

Oh, uh, I mean, so I just had my fourth kid, uh, like a year and a half ago, like during my time at Anthropoc. And, uh, the, like the team was growing, the pace was intensifying. And I was like, okay, I, I was doing quarter time in SF and three quarters time in Toronto. And it was like really hard on my wife to like be here with the three kids and the newborn. So it wasn't like, uh, Dan Kukutayo, like, you know, you know, there was, there was, it wasn't trauma. It was just like, okay, man, I just like, everyone here is working like 80 hour weeks. I'm like a sleepy old guy. Like, uh, and I, I'm, I'm happy with the work that we did there. Obviously like we got all that done and,

**SPEAKER_00** *00:52:44*

um, but it was just like, I just needed to like not be nationally overinflated. Cause I still have my lab. I still have like a few other, um,

**SPEAKER_01** *00:52:54*

yeah, I have three small kids and I work from home and that already seems pretty tough. So I definitely hear you on that front. Yeah.

**SPEAKER_00** *00:53:00*

Yeah.

**SPEAKER_01** *00:53:01*

Yeah, and this is an interesting example for the viewers that David and I are on the same page on a lot of these X risks and like thinking that the future is going to be rough. And yet, I guess we're both on the same page that you might as well have small kids in case things go well, right?

**SPEAKER_00** *00:53:15*

Yeah. In fact, that's one thing I kind of try to adopt from VCs is, like, imagine that things could actually go well, right? Like, just try to take it really seriously. They might.

**SPEAKER_01** *00:53:23*

We're not saying they definitely won't.

**SPEAKER_00** *00:53:25*

Right. And I'm also sympathetic to Andrew Critch's argument that, like, if you don't provide a positive vision or, like, have these sort of positive feedback loops going that make keeping human civilization alive this, like, appealing thing, then you're kind of already doomed. So that's, like, actually a necessary step along the path is to, like, have in place like if we do succeed this is how things are going to be well and not everyone just like oh crap we tried to give up on civilization and now we wish we

**SPEAKER_01** *00:53:49*

hadn't exactly so you and i have implicitly done this expected value calculation where we didn't plug in a hundred percent chance that everybody's going to be doomed and that's why we shouldn't have kids we left some probability of a good outcome which brings me to the biggest question that everybody wants to know are you ready for this yeah

**SPEAKER_02** *00:54:08*

P-Doom. P-Doom. What's your P-Doom? What's your P-Doom?

**SPEAKER_01** *00:54:14*

Professor David Duvino, what is your P-Doom?

**SPEAKER_00** *00:54:17*

So I'd say something around 85%. However, it's pretty tough because a lot of this P-Doom isn't necessarily just about AI. It's more of like... The future will not need us probably in one way or another. And this is the same position that sort of every animal has ever been in through prehistory. It's like you have to either, at the very best, adapt into something unrecognizable to yourself or just become extinct. There might be some third option now. We might be sort of like competent enough as a civilization to do some sort of like lock in or leave some legacy or find some other way to thread the needle to say we're not going to just be replaced by more competitive phenomenon probes.

**SPEAKER_00** *00:54:58*

But we're also not just going to die. There may be some intermediate thing. And that's the main thing that I want to spend time working on.

**SPEAKER_01** *00:55:05*

It's an interesting way you put it where like every species has to expect to either like change and become unrecognizable or else die out. It's kind of like when people say you either become the hero or no. It's like when people say you either die a hero or live to become the villain. It's like if you live a long time, you're going to become unrecognizable.

**SPEAKER_00** *00:55:22*

Yeah, exactly. And so I think, you know, some of my martyr friends, when I say like, I'm really worried about AI doom, and then I explain, they're like, but wouldn't you also be worried about just the normal future? And like Robin Hanson also like, you know, challenged me on this. And I'm like, yeah, I think if I live, if we just let like cultural and genetic evolution run long enough, I would be like, oh man, my descendants are like some weird thing that, Yeah, and this is, to be honest, a tough question.

**SPEAKER_01** *00:55:46*

And Robin Hanson makes a lot of hay out of this question. He's like, tell me what the ideal future is for your descendants. Where are they allowed to evolve to? How are their values allowed to change and progress? And it's really tough because it's like, you know, things like, well, don't you think that they should like have empathy for each other and value human life? But it's like, how sure are you about that stuff? Like, what are your core values that you think absolutely there should be no compromise for? And then you're on that danger of like, well, if you'd asked like 100 years ago, somebody like, well, God says you're not allowed to have homosexuals.

**SPEAKER_01** *00:56:14*

So that's like one of my core values. I'm like, wait, wait, wait. Right. So you want to make sure you're not accidentally thinking things are too important when they're not.

**SPEAKER_00** *00:56:21*

Yeah. Well, one thing that I think Robin convinced me of that I'm grateful for is pointing out that there are different baskets of goods that I currently, or sorry, baskets of values that I currently have that are probably incompatible with each other in principle. Like I want my kids to, like part of the reason my life has been like enjoyable is I got to like grow and adapt and overcome and, you know, explore new fields and do things differently than before. Yeah. And also, I want my kids to be similar to me and like have similar life in a lot of ways. But these things are in serious tension. And so like we might have to choose, like, do we want the basket of goods that's like there's competition and evolution and adaptation?

**SPEAKER_00** *00:56:59*

Then the only things that stick around are going to be like the competitive things like, you know, language and sight or and like memory or like very abstract things that are very useful. Or do we try to keep the family farm going and make sure that everyone keeps speaking English in a recognizable way and all these very particular values that maybe are the things we're afraid of being locked in, but at the same time, maybe there's the little things that make up life. And we might have to choose between these two baskets of goods. My hope is that there's some sort of synthesis of these things, though.

**SPEAKER_01** *00:57:27*

Yeah. And much of what we're talking about of like values changing and becoming unrecognizable, we're actually talking about the good outcome, right? That's kind of, we want things to keep evolving and progressing, but we don't want, and again, this is like the distinction that Robin Hanson kind of makes fun of us for. It's like, okay, we want a lot of evolution and change, but we don't want this really rapid replacement by a successor species. Like we still draw a pretty big distinction there.

**SPEAKER_00** *00:57:50*

Yeah, and I don't think the rapidity is actually that important, at least not according to me. And I also think that Robin's vision is a little bit self-defeating to me in the sense that he's like, I think it's very convenient that he's like, if we just allow competition to operate, then there's going to be a lot of value. And if we don't, then there won't. And it's like, right, I feel like you still have pretty strong opinions about what sorts of things produce value. And like you want to see those, you know, realize. So I think he's kind of in the same boat as us, but he doesn't. Well,

**SPEAKER_01** *00:58:20*

Robin just gets a lot of mileage out of like this big spectrum where like I agree with Robin that it's really hard to nail down where on the spectrum of like how much we're allowed to change, where we're allowed to be. But I feel like Robin takes that really far to the point where he kind of implies that it's OK if like the world gets like paperclip tomorrow, because that's like on the change spectrum. And I didn't tell you where I want to be on the change spectrum. So how do I know that that's wrong? But it's like, wait a minute, paperclip, that's got to be too far.

**SPEAKER_00** *00:58:46*

Yeah, well, my general rejoinder to people, so a lot of people say, whoever you just found in the way of progress, right? Like, Rich Sutton says this. And my general rejoinder to that is, like, I think you actually do have strong opinions about what good successors to yourself would be. Like, for instance, if tomorrow North Korea started just, like, taking over the world and were like, we're going to have, like, authoritarian juji forever, you would be like, no, no, no, not that successor, right? Right. And like in general, if someone says like, look, I'm just going to leave things, take your hands off the wheel and like whatever replaces me sort of better almost

**SPEAKER_00** *00:59:14*

by definition. I'm like, okay, how about you just give me all your stuff? Because then like by definition, I'll be your successor, right? Like the thing is, I think people do have opinions, but it's very painful to admit that you're in a situation where you might just be screwed by the tide of history, right? I think people go from it's not happening to it's happening and it's good. Partly because it's just so painful and vulnerable to put yourself in the like, no, I'm going to try to stand against the tide of history camp, right? That's just like a bad camp to be in.

**SPEAKER_01** *00:59:45*

Yep. You mentioned Andrew Critch is probably the person with the most similar position to yours. Is that right?

**SPEAKER_00** *00:59:51*

Correct.

**SPEAKER_01** *00:59:53*

Yeah. And by the way, Andrew Critch was a guest on Doom Debates. So if you guys like David's position, definitely go listen to the Andrew one and you'll get another person's perspective coming at the same conclusion from a different angle, basically.

**SPEAKER_00** *01:00:05*

Yeah, I have a ton of respect for Andrew. And he actually wrote this really nice, less strong post about his theory of change and why he's starting this healthcare company. And he basically lays out the main arguments for gradual disempowerment in that blog post. And then I don't think his plan is all that good, but I don't have a better one either. So I don't like, anyway, I just have a ton of respect for him. I almost feel like I'm just sort of rediscovering stuff that he's talked about. And then like years later, I'm like, oh, that's what he meant. So yeah, go read his stuff.

**SPEAKER_01** *01:00:34*

right right there's a camp of people that is pretty big that i'm pretty sympathetic to even though i'm not quite into myself which is like you might call it by your own title gradual disempowerment although you pointed out maybe it's not gradual but it's kind of like this doom that happens not through like attacking us or like taking our stuff but just economically you know like just pushing us out of jobs and we just slowly become like irrelevant and then the ai just controls everything and we just don't have as many babies and that's it Right. That's kind of like your mainline scenario. And the reason I don't really agree to that mainline scenario is just because I

**SPEAKER_01** *01:01:09*

just think the effects of superintelligence are just going to be bigger than that. Like they're just going to be like massive effects. I just have like a sense of scale that doesn't really agree with that. But I am sympathetic, certainly the possibility like that's, you know, it's way number two that we could fail. And I think both of us agree that these are both failure modes and we just kind of disagree on which one we think is like the most likely failure mode.

**SPEAKER_00** *01:01:30*

Yeah, I guess I would say it's not my mainline failure mode. And I would say I put a, let's say, 20% chance on something that looks like just pure runaway power gathering by some island AGI, kind of like in the bad case of the AI 2027 project. And then again, maybe something like 20% of the like, we actually do solve technical alignment. And it's just that on the way from the lab to the government, you know somebody just decides like well i want to make sure that like everything runs better and i'm going to take humans out of the loop and then eventually we're all convinced to like get uploaded but we never get run very much or something but and then sort of most of my doom mass is some like mix of the two um because the

**SPEAKER_00** *01:02:13*

you know the underinvestment in alignment is maybe the same sort of phenomenon as what leads to gradual disempowerment anyways um so anyway but the point is that i definitely uh I wouldn't say it's my mainline scenario. I would just say we think that we kind of notice that there's sort of almost two distinct alignment problems. One is the technical one and one is the civilizational one. And the technical one is neglected, but then even more neglected is the civilizational one. But it's even harder to do anything about it.

**SPEAKER_01** *01:02:41*

Just to review your pie chart here about your 85% PDoom, you're basically saying 20% out of the 85%. 20% is kind of like a rapid foom scenario, just AI is kind of overwhelming us.

**SPEAKER_00** *01:02:51*

Yeah, and not necessarily rapid, but more like the agency, the thing that's logistic is the AI. Yeah.

**SPEAKER_01** *01:02:57*

Yeah, and it's power-seeking. Yeah. And then you've got 20% that's kind of like a top-down decision from some human that's able to wield the AI to cause problems. Well,

**SPEAKER_00** *01:03:07*

I should say more like the extreme 20% of gradual disempowerment is like there's no one in charge. We just have a competitive world stage and every government is forced to use the AIs to build robot factories and robot armies and... At some point, no one can advocate for continuing to give them resources. So they're forced to be uploaded or just marginalized so much that it doesn't really matter what they do anymore. That's like 20%.

**SPEAKER_01** *01:03:30*

And then what was the big chunk? What was the 45% out of the 85%? Well,

**SPEAKER_00** *01:03:34*

it's like a mix of those things where there's AIs that are sort of power-seeking, but they're sort of in cahoots with some more agentic version of our civilization. So maybe there's like a global power, and then they end up calling the shots in a way that still disempowers people. So the decision, the bucket sort of like is where's the agency? Is it in the AI or is it in the government that's like running the AIs or is it just in competition where there's like not really much agency at the very top?

**SPEAKER_01** *01:04:02*

I see. So that most agency is either in the AI or in some kind of top down human government that has AI to work with or just like distributed throughout the economy, diffuse agency, basically.

**SPEAKER_00** *01:04:12*

Yeah. The last one is like Moloch is the agent or whatever.

**SPEAKER_01** *01:04:15*

Yeah. Okay. So that's definitely a good crux of disagreement. I mean, you and I don't disagree strongly with each other, but I guess the biggest crux of disagreement is that I'm imagining the agency is pretty quickly going to flow into super intelligence just because it can. And if it can, it will, is my view, because it's just like, look, you're telling me this thing is triggerable and nobody's going to hit the trigger. I think somebody is going to hit the trigger or it's going to like hit its own trigger. Like the fact that super AI agency is possible to me implies that it's likely probable. You know, that's my perspective. And you're like, no, no, it's probably more likely diffuse agency and it'll take a little bit more time and

**SPEAKER_01** *01:04:50*

like humans will still be like less and less economically.

**SPEAKER_00** *01:04:53*

No, no, no, no, no. That's the 20% is the diffuse agency. The 45% is like basically... Between the Tolving Technical Alignment and it being deployed, there's some sort of unipolar government that ends up having the superintelligence basically doing its bidding. Oh, got it, got it.

**SPEAKER_01** *01:05:09*

So this is the top-down human government type agency in power with AI. That's your 45%. Oh, got it, got it. Okay, so you got 20% on both sides. You got 20% on the AI has a ton of agency, and you got 20% on the diffuse agency, and you got 45% on the human governments have a lot of agency, and then AI kind of does their bidding, but it's a disaster.

**SPEAKER_00** *01:05:28*

Yeah. And the fact that these are round numbers should like take you to the fact that like, I've tried to do a little bit of calibration practice, but like, I don't think anyone should take these numbers super seriously. This is just like, but it's still my all things considered very not expert opinion. Like I'm not an expert on like civilizational dynamics.

**SPEAKER_01** *01:05:45*

Okay. Well, you should come back when you're able to get that down to a few tenths of a percent

**SPEAKER_00** *01:05:49*

because I don't like these round numbers. Yeah. Well, I mean, that's one of the main things I'm hoping to spend my time over the next, you know, six months or a year thinking about. Nice.

**SPEAKER_01** *01:05:57*

Okay, so your total PDOOM is 85%. Would you sign the statement on AI risk saying mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks such as pandemics and nuclear war?

**SPEAKER_00** *01:06:09*

Yes, I did sign that statement. In fact, I was involved in getting some of the early signatories. So I'm absolutely...

**SPEAKER_01** *01:06:17*

Very cool. Do you often collaborate with the Center for AI Safety at Dan Hendricks's Institute, basically the one that was driving that letter?

**SPEAKER_00** *01:06:23*

I guess I'll say at the time, there was just not that many people around who were sort of like had some credibility and were, you know, willing to sign these like then insane sounding statements. So I was involved in drafting a bunch of similar things at the time. So I don't have any other formal arrangements with Dan Hendricks Institute, but like I'm on like the mailing list or whatever.

**SPEAKER_01** *01:06:44*

Let me ask you the Tyler Cowen question of what is the David Duvino production function? Because I notice you're kind of like Dan Hendricks in terms of like being unusually productive. It's just like putting all this stuff out. Like, how do you do it?

**SPEAKER_00** *01:06:57*

Oh, man, it's so funny because I'm just like I used to be productive. I was productive until I had my first kid. And now I'm just like somehow like just managing to get things out the door once in a while.

**SPEAKER_01** *01:07:07*

No, I hear you. I'm on the same page after I do this podcast. I'll probably go help out with the kids for a couple hours.

**SPEAKER_00** *01:07:12*

yeah i guess one thing i'll say is i thought i was good at prioritizing things before i became junior faculty and then i had to get way better at just saying no to stuff and then joining anthropic was like another similar magnitude jump like just learning how to say no and prioritize and really like every meeting needs to be like we are driving towards a particular outcome we are not going down rabbit holes we are going to have a decision by the end of this time um Yeah. And I think there's still levels above in terms of like being organized. Nice.

**SPEAKER_01** *01:07:41*

Okay. But the difference between you and me is I've never had that phase in my life where I would like simultaneously take on a bunch of different important projects. So it sounds like you've got that like multitasker, just like highly productive person gene, right? You notice that about yourself?

**SPEAKER_00** *01:07:54*

Maybe. I mean, this sounds like false modesty. I guess I'll just say that there's this flywheel where once you get a few good students, then they end up doing most of the work and then you can attract more good students and the, you know, your reports end up doing the bulk of the actual hours and then you just end up looking good. And then those will be a richer thing in terms of who gets credit.

**SPEAKER_01** *01:08:11*

Interesting. So maybe your secret is just that you're good at recruitment, right? You're always making sure you've got a good team around you.

**SPEAKER_00** *01:08:17*

That's basically what I'm saying, yeah.

**SPEAKER_01** *01:08:19*

Interesting. But don't you also feel like you are deep in the weeds doing a lot of technical research?

**SPEAKER_00** *01:08:25*

Well, I guess one thing I'll say is I'm really sad because I really liked my old research agenda. All this deep learning and differential equation stuff, it was awesome. It was fun. There's math. There's deep learning, approximate inference. It was this whole rich vein that I was set up to be the guy who... makes this all happen. And then we have a bunch of scientific applications. And it's very painful, but I'm proud of myself for just like blocking away from it for the most part and burning it down and saying like, no, I'm going to work on stuff that's neglected. And, you know, that's what tenure is for. And I'm really actually think the universities are covering themselves in glory in

**SPEAKER_00** *01:08:59*

the sense of like having institutions that mean that me, without asking anybody, I can just say, hey, I think this is neglected. I'm going to work on it. And I still get to keep my job and I still get to go, you know, work at Anthropic. It's the university. When did you become tenured? 2021 or 2022.

**SPEAKER_01** *01:09:18*

Nice. Yeah. So you think you're making the most out of your tenure by taking the liberty to just do the most important things you can.

**SPEAKER_00** *01:09:24*

Yeah. Yeah. And I guess that's one thing I'll say about this mixture between safety, like there's sort of like prosaic alignment and like these bigger picture stuff is that In my mind, I always try to ask, is this already sufficiently incentivized by the market? And there's a lot of alignment work that is, just in the sense of, like, do what the user wants. And so I always am trying to keep, like, okay, but what is the missing chunk here that no one's talking about because they're not incentivized to work on it? Right.

**SPEAKER_01** *01:09:49*

If you're maximizing your own fun, you would... still get tenured, but then you would just pick a bunch of different projects that interest you on a technical level. And that was the sacrifice you made because you use the same tenure and you just kind of force yourself to prioritize important projects.

**SPEAKER_00** *01:10:02*

I just want to work on fun math problems all the time. That's my like, you know, like my post Asia utopia, I will go get back to doing all those projects that I left to have done and like was doing. Yeah.

**SPEAKER_01** *01:10:12*

And to be honest, it seems like most people in the world, including your professional colleagues, arguably including me, like just most people in the world kind of just do the fun stuff. They don't actually ask the question of what's the most important stuff. Yeah.

**SPEAKER_00** *01:10:24*

Or the lucrative stuff.

**SPEAKER_01** *01:10:26*

Right. And, you know, like it's the famous Richard Hamming, right? He says, like, what is the most important problem in your field that somebody like you could be working on? And the follow up question is, so why don't you work on it? Right. And like, I've never had like the greatest answer myself. I like to actually think this podcast is like the one time in my life where I'm like, actually, I actually think I'm contributing to this podcast. But like until this one moment in my life, I don't feel like I've been good at asking that question.

**SPEAKER_00** *01:10:49*

Well, and I do think in my case that doing the right thing was rewarded in the sense that, you know, me and Roger were sort of like a couple of the only like normie professors who were just like doing normal sort of like deep learning machine learning stuff who were like, you know, going to the air safety conferences and being like, how can we start this field? And, you know, we tried to take, we took those PhD students and, you know, it was mostly crickets and it was mostly very unrewarding. And then suddenly, you know, opening on a topic of both like, hey, we need to build these teams. We need credible senior people. You're like the only ones. And so I feel like that really worked out that I was like,

**SPEAKER_00** *01:11:20*

I'm going to work on this thing that everyone else thinks is nuts. And then, oh, now it's like the next like growth area. Yeah. So it seems like the hamming is strong in you. Maybe. I mean, I honestly don't really expect it to work again because now when we talk about like governance, it's like everyone already thinks governance is important. Everyone already wants better institutions. It's not like this choiceful thing where it's like, oh, finally, some professor who thinks that like good governance is important. It's like everyone already thinks that all the time. So we'll see. I guess one thing I'm going to say is that I do think that this question of like,

**SPEAKER_00** *01:11:54*

what's not incentivized does mean that there's this weird position that I think a bunch of people end up believing about AI safety that no one is actually saying, which is that technical alignment is sufficient. So a few people have, like Michael Nielsen had a blog post about this yesterday and like Stephen Cass or the, yeah. Kevin Casper had a less wrong post about how AI safety is this never-ending institutional struggle. And basically, I think what the labs end up doing is saying, AI safety is a big problem. For instance, we need to worry about nuclear and biological risks. So we're going to do all these steps to address them. And I'm like, yes, I'm totally on board with this agenda in the large.

**SPEAKER_00** *01:12:37*

And then the part that no one says, but I think what policy makers take away is, it's like, and then we'll be fine. And there's actually only a few people... So Ryan Greenblatt, I think, is somebody who explicitly says, if we have agents that are aligned to us individually, they will also be smart enough to solve all the world coordination problems just on our behalf. And that's going to be utopia, even if we don't solve governance. And I'm saying, I don't know, man. There's just so many ways that things can go wrong from the factory delivers the A-line to AGI to what is the government putting in charge of things. I just... We see this over and over again,

**SPEAKER_00** *01:13:10*

where the guy talking to the leader is not the one who actually, like, A, they've already been selected to maybe have, like, particular outcomes in mind. And B, they're not being asked, how do I usher in utopia? They're being asked, like, how do I achieve this, like, narrow policy goal? And I think that the AI is going to be in a pretty similar position.

**SPEAKER_01** *01:13:29*

Okay, so in terms of like angle of the problem, right? Like how do we help basically, right? And you've kind of decided in addition to not wanting to work 80 hours a week, you've also decided to focus on, I guess, outreach, right? Because this is kind of part of your outreach tour coming on doing debates. You think that that's like a relatively good point of leverage as I do. And then my question for you is like, what other types of organizations or movements do you think are like the best bet to have a big impact? And in particular, what do you think of like control AI, pause AI and other similar movements?

**SPEAKER_00** *01:14:00*

So before I talk about pause AI and control AI, I'm going to talk about what I think are the most promising directions from my point of view. So the most accessible one that I think everyone can work on and should be crowdsourced is, again, this positive futures thing. And basically saying, just paint me a picture of some positive vision of the future where you're actually not the best person to do anything important in your entire life. You're not the best friend. You're not the best parent. You're not the best at your job. Everyone who really cares about an outcome, if they're being responsible, should probably not involve you unless it's in some superficial way where you

**SPEAKER_00** *01:14:34*

choose the color of something. Paint me a picture of a satisfying life for you in that world. And I think that's a really hard challenge. I bet it's possible. And there's like already been some supply here, but I don't find it all that convincing. And the reason I think this is important is that right now I think people just don't have very strong preferences about the future. And it's very easy to get them on this, like to go from it's not happening to it's happening and it's good that I'll be replaced. And I want people to have some idea where they're like, no, no, no, like Christmas 2050 is going to be so amazing. I need to get there. We need to fight.

**SPEAKER_00** *01:15:09*

We need to coordinate.

**SPEAKER_01** *01:15:10*

Yeah. So do you think the highest point of leverage is making the average person realize that these AI companies have a plan for them, which is to get thrust into this world where they suddenly have like no economic value, just to make them realize that this is what's happening? Do you think that's like the game changer?

**SPEAKER_00** *01:15:29*

I do. I'm just super scared of creating another shitty like movement that everybody hates. So I like Extinction Rebellion, right?

**SPEAKER_01** *01:15:39*

Like, yeah, those guys. Right. That's the one that's primarily in Europe. Right. And it's all about like stopping oil drilling or fossil fuels.

**SPEAKER_00** *01:15:46*

Well, it's like notionally stuff oil and they just deface nice things. They're like, oh, we'll throw some, you know, tomato on the Mona Lisa or whatever. Yeah. I mean, as far as I understand, like they're actually this kind of like, you know, burn out of the system, like anti-capitalist sort of thing. And I just think that they're counterproductive. Everybody just likes them. They don't seem very effective. I mean, I'd say a lot of the environmental movement has turned out the same way. And so I've been like very reluctant to... talk about this stuff without having a plan. Because if you, if you just say there's a problem and you don't say, and here's what we should do about it,

**SPEAKER_00** *01:16:20*

you're kind of just like putting a gun on the table for the next guy to be like, Hey everybody, here's my plan. And I, you know, I can't really say like, uh, let's just see what plan if I don't have a better idea.

**SPEAKER_01** *01:16:28*

Yeah. What do you think of pause AI just as a policy proposal? Like if the political will was there, you know, like the Eliezer Yudkowsky originally floated the idea of like, let's at least let's just develop AI in this centralized treaty bound way where it's like, OK, this is the international data center where our top scientists from around the world are all allowed to have like training runs and it's all supervised. Like the hardware is able to be stopped if like the UN votes to stop it or like something like that. Right. Like, do you think if you had the political will, would that be like a better way to go?

**SPEAKER_00** *01:16:58*

I do. But yeah, I mean, and the problem is we just won't have the political bill. So the way I prefer to frame the problem is as coordination. And actually, my awesome collaborator, Raymond Douglas, on the gradual disempowerment paper has been trying to make the point lately that coordination is both necessary and sufficient for us to have a good future post-HEI. So, you know, the Kickstarters are like an amazing thing, right? It's like, we don't all have to agree to unilaterally say we're going to like, you know, stop doing a thing. Let's just sign something that says, if we all, if everyone else agrees, then we'll stop. And I think the thing that everyone can be pitched is...

**SPEAKER_00** *01:17:35*

Hey, we should put in some sort of coordination mechanism. So whatever seems like a good idea at the time is something we can all agree to do and avoid coordination failures. And so obviously that's a very scary thing. I think, you know, again, like you can tell, like I'm mostly afraid of the government taking over AGI development and then like disempowering us anyways. So I guess to me, it's like, yeah, pause AI should be one of the things that we float as like something we might all want Courtney to do. Once we have good enough coordination mechanisms, this is plausible.

**SPEAKER_01** *01:18:04*

Okay. That is interesting. You know, an expert like yourself thinks pausing AI is probably the best policy we can do. And it's not like either of us thinks life is going to be that great when we have pausing AI like that. I mean, even in the best case scenario, it's still going to be possible for hackers to make some progress and nobody will detect it, right?

**SPEAKER_00** *01:18:25*

Yeah, and I guess I do think you put words in my mouth a bit there when I said it's the best thing. I said, what I want is to have enough coordination mechanism such that PosiEye is the sort of thing we could do if we all decided it was a good idea. And then there's just many versions of PosiEye that look like You de facto make this all be developed by the NSA, and we end up with totalitarian hellscape forever.

**SPEAKER_01** *01:18:47*

Yeah, definitely. I think the more reasonable version of pause AI is like, look, you don't make all development illegal, but you at least have the pause button. So you don't let anybody develop anything that isn't connected to a pause button, which... I know it's a big order. It's kind of unprecedented in like computing technology. Like normally, you know, the fact that your hardware is going to like phone home and respond to a signal telling it to pause. I mean, this is icky stuff, right? It's just the stakes are just so high.

**SPEAKER_00** *01:19:14*

Well, exactly. And I think the average person basically shouldn't trust the government to organize something like this without it turning into a totalitarian hellscape. So to me, the idea is that I do think that there is a plausible world where we have just much better governance. And I think Richard Ngo has said, like, we can have unprecedentedly trustworthy institutions. And obviously this sounds very, like, pie in the sky, utopian. I mean, I guess also Joe Carl Smith has been talking about, like, we need to have this sort of, like, controlled growth where our institutions are upgrading themselves, maybe with AI, as the stakes become higher and things become faster moving.

**SPEAKER_00** *01:19:48*

Yeah. So anyway, I guess I'll say install a pause button probably better than not. But the realistic proposal that I think people will get on board with is install a control panel such that a lot of people have visibility to what's going on. There's a lot more transparency. And there's a lot more coordination mechanisms that don't look like people are going to regret signing up to them, both at the citizen level and at the state level. And again, this is like, obviously everyone would always love to have this all the time. So it's not a very like choiceful, like controversial take, but I guess I'm trying to say, I don't really like to phrase it in terms of like pause or not.

**SPEAKER_00** *01:20:21*

I like to phrase it as like upgrade our like monitoring and control of our whole civilization.

**SPEAKER_01** *01:20:28*

What are your thoughts on the public discourse around AI Doom? Or put another way, what's wrong with other podcasts? How come only Doom Debates is like taking it seriously?

**SPEAKER_00** *01:20:38*

One thing I'll say is that it's just a depressing message, right? Actually, there's something that I've talked to Jeff about is like, he says it's much more fun to give a talk about how amazing medicine is going to be when your AI doctor has seen like a million people before. And it's just unpleasant to talk and think about like, oh yeah, we won't be able to compete in the future. We should be scared because we just won't be like important or like really good for anything. It's like, Like at best, like if there's like a slow takeoff, right? If we avoid all the like cooker doom scenarios and it's just really rough topic of conversation.

**SPEAKER_01** *01:21:13*

So Dr. Jeff Hinton agrees that other podcasts are doing a terrible job talking about AI doom and only doom debates really gets it. Right, right. You know, just because of that, I think he is actually invited to come on my podcast.

**SPEAKER_00** *01:21:27*

Okay. If you don't mind passing along that invitation.

**SPEAKER_01** *01:21:28*

Yeah, I'll pass it on.

**SPEAKER_00** *01:21:29*

Yeah, yeah.

**SPEAKER_01** *01:21:30*

Thanks. Yeah, because, like, I'll give you an example. So, there's the Hard Fork podcast. It's the New York Times Tech podcast with Kevin Roos and Casey Newton. And they had Miles Brundage on, and they were asking him if he's worried and are other OpenAI's employees freaking out. So, they do kind of bring up the subject. Yeah. But it just doesn't seem like they're fully doom-pilled. Like, there's a missing mood, basically.

**SPEAKER_00** *01:21:53*

Yeah, and it's funny because Miles a couple times mentioned something like, well, if we're still around in the future. And, like, he's also really pulling his punches, I think, in terms of not addressing the, like, biggest, scariest outcomes. Although I guess Kevin Roos did just have an article a few weeks ago saying, like, I'm actually feeling the AGI now and everyone should prepare. And all the comments were like, you say we should prepare a hundred times. What do you mean? Give me one example of what preparing looks like. and I think that's the other part it's that like you know you can't like building a bunker it's like okay better to have it than not but that's just doesn't help you

**SPEAKER_00** *01:22:24*

in any of the like plausible doom scenarios to the extent that we have like fleshed

**SPEAKER_01** *01:22:29*

any out it's just yeah that's bad news for Sam Altman and Peter Thiel well I mean I

**SPEAKER_00** *01:22:33*

guess I'm saying like if I was a billionaire I would definitely have a compound I don't have enough money for it but also I don't think that they also think it'll improve their chances of surviving some like bad event all that much I feel like Peter Thiel does maybe maybe yeah

**SPEAKER_01** *01:22:48*

He seems like he would actually mean to use it. But yeah, I don't want to, I don't mean to make assumptions here. But completely,

**SPEAKER_00** *01:22:55*

I think that's what, partly why these discussions die is because it's like, oh, this big stuff is going to happen. What should we do about it? It's like, well, maybe a few people in think tanks can like come up with some proposals. Everyone else should just be really worried, I guess. Like it's, It's pretty real. I mean, that's why I'm, like, happy to have at least this, like, one concrete project is, like, think of a good future. But, I mean, I just found that very discouraging just in my own, like, trying to decide what to do about these things. It's like, oh, better governance, eh? Like, hmm. That's, like, not exactly, like, something that a professor of computer science is,

**SPEAKER_00** *01:23:28*

like, equipped to do. Or, again, it's, like, the least neglected thing in the world in some senses, right?

**SPEAKER_02** *01:23:32*

Mm-hmm.

**SPEAKER_01** *01:23:33*

So this idea that, like, other podcasts and other media, they just want to keep things positive or they want to keep things win-win and they don't want to suddenly inject this mood of, like, you know, the movie Don't Look Up, like, hey, we're actually all going to die. Like, we don't want to go crazy about it. You know, I don't think it's just, like, a bias for positivity because I don't even really think that that's a thing, right? I think people are more than happy to go negative. In fact, I think that that's a tailwind building my audience for this podcast is that I actually think people naturally do want somebody to alert them of any possible risk that they're getting doomed.

**SPEAKER_01** *01:24:02*

I think, though, that it's more like a frame control thing where all the AI companies, they just refuse to accept the frame that maybe there's an intractable engineering problem here, right? So that's what you're not allowed to say is you always have to treat the engineering problem as tractable. Maybe that's what's too painful. So we can talk about like, oh, are we going to engineer it well? Or is it not going to go that well? But we can't be like, The whole idea that we're even trying to engineer a solution here to something that is like so hard that we're so clearly doomed on, really, we should just be pausing and screaming and turning away from this.

**SPEAKER_01** *01:24:38*

Like, that's really what you can't say, in my opinion.

**SPEAKER_00** *01:24:41*

Yeah, I think that's also right. Yeah. The people want to know what is like some strategy that we can do. And if you just say, I don't have any much to say about strategy, it's not very interesting. I will say, so Ryan Greenblatt is somebody who, so he's a junior guy who was one of the co-founders of Redwood Research. A ton of respect for this guy. He was also overlapped with me at Anthropic. He did something I thought was pretty cool, which he posted something on LessWrong saying, the kind of safety cases that Anthropic and other companies will need to make are basically infeasible. It's just not going to be the case that we're nearly certain that nothing could go

**SPEAKER_00** *01:25:16*

wrong with the current plan of we're just going to have these evals that we run and these controlled settings. And he also said, and they shouldn't hold themselves to that standard because then the best actors would just fall out of the race and it would be even worse from a safety point of view. But I thought that was pretty cool that he was willing to just talk frankly about whether his employer's overall plan was something that was even feasible.

**SPEAKER_01** *01:25:40*

Totally, yeah. Before the show, you sent me a list of people that you thought were brave and other people that you thought were cowards. So Ryan Greenblatt is very much brave.

**SPEAKER_00** *01:25:48*

Yeah, totally.

**SPEAKER_01** *01:25:49*

Okay, yeah. So who else has been brave?

**SPEAKER_00** *01:25:52*

Well, I mean, I guess also Buck Shuglaris, who is like his colleague and co-founder of Redwood Research, just in the sense of looking at the world saying, what is no one else doing? I'm going to do this thing even though it seems totally weird.

**SPEAKER_01** *01:26:06*

Okay, what about Evan Hubinger?

**SPEAKER_00** *01:26:08*

Yeah, yes. So Evan is someone who's now running a big team at Anthropic and led a lot of the projects that I contributed to that weren't the main ones for my team. And it's just been like hitting home run after home run. So he did something brave, which was he wrote a less wrong post before he joined or when he joined Anthropic saying, why am I joining Anthropic? Because I think a lot of from his safety world, you know people say maybe the worst thing you can do is to join a big lab and make the race go faster and he basically uh gave a few reasons to suspect that like overall things might be a positive uh like he might be uh making a net positive action and he also one of the reasons i'm like giving a hard time because he was

**SPEAKER_00** *01:26:49*

really honest here is like to be close to he wanted to be close to the action and i mean that's also part of why i went there as well it's just like We need to, it's just really valuable on a personal level to understand what's happening and see it with your own eyes. And so I thought it was really brave of him to just be honest about that.

**SPEAKER_01** *01:27:05*

Yeah, you know, at Paws AI, we tend to take the position that it's like everybody should just be resigning in protest from these AI companies, even though I do believe you that Anthropic is full of people like yourself who do have half a mind about quitting and do understand that this is kind of unfortunate that you have this arms race and it's hard to look away because somebody else will go do something bad. And so I totally get where you guys are coming from, but I also think that there's much to be said of like, Do you guys really have to build the AI? Like what the hell?

**SPEAKER_00** *01:27:38*

Yeah. Like David Krueger gives out pins at conferences. They just, just don't build AGI. Right. And I, I think that's like, I'm also of two minds and I'm like, yep, I think you could rightly say like, look, I think you could have just said, I'm not going to join. And maybe if, if we could somehow scale shame, that would be like just one small technical problem we need to solve to avoid this whole problem.

**SPEAKER_01** *01:28:01*

it's kind of funny because the other day I was actually in San Francisco as part of a pause. I protest in front of Anthropics office building. And I was yelling through a megaphone like,

**SPEAKER_02** *01:28:11*

Anthropic AI! Reckless!

**SPEAKER_01** *01:28:14*

Dario M. Day! Reckless! Good guys do not feel superintelligent when they don't know how to make it safe. Cause they're not! We don't want to die!

**SPEAKER_02** *01:28:24*

We're not coding software, we're growing a new species! What do we want?

**SPEAKER_01** *01:28:31*

Big AI! When do we want it? Later! Later! Do we want it in a day? No. Do we want it in a year? No. Do we want it in a decade? Maybe. This company right here is screwing around with artificial intelligence on behalf of our whole species. So I'm asking you, please, to quit anthropics.

**SPEAKER_02** *01:28:53*

Stop working at anthropics.

**SPEAKER_01** *01:28:57*

And I even went so far as to say, like, you guys are complacent, like the Germans under the Nazis. You know, I was being pretty hyperbolic. But it's kind of funny to think of people in your position hearing that stuff and being like, well, that's kind of true, like receptive to it.

**SPEAKER_00** *01:29:14*

Yeah. Well, and I guess maybe one other brave person is like, you know, in the Manhattan Project, I think there was one engineer who, after it became clear that the war in Europe was not going to be decided by the Annenbaum Project, he just quit. He was like, well, then why are we here? And just left.

**SPEAKER_01** *01:29:26*

That's right. The only moral person on the Manhattan Project, because it was very notable that basically the original purpose that they sold them all on, right? You're joining the Manhattan Project because Germany is going to get a bomb. And the reason became like, well, we're going to save US soldiers if we drop the bomb on Japan, which wasn't necessarily a bad reason, but it was certainly a change of purpose, right? And most people during that change of purpose are like, okay, yeah, whatever, we'll keep building, right? Whereas one guy was like, no, this is not what I signed up for. And arguably at a place like Anthropic that originally left OpenAI because they wanted

**SPEAKER_01** *01:29:56*

to improve on safety, and now they're like a frontier competitor at announcing new capabilities development, there should arguably be a lot of quitting because of that.

**SPEAKER_00** *01:30:04*

Yeah, and it's pretty rough. So I think one thing that people externally and internally make a point of is that Topic has the standard equity incentives that most companies have. So one thing that when you join, they explicitly say during the interviews is, you're okay if we send the stock price to zero because of safety, right? Like that is just... Table stakes for joining is that you're not here to get rich. You're like, it's absolutely on the table for us to say, oh, this is a mistake. We're going to unwind the whole thing and I'll go home.

**SPEAKER_01** *01:30:32*

You're not here to get rich, but we do give you a compensation package that arguably has a higher expected value than you're going to make at any possible job offer you're going to get.

**SPEAKER_00** *01:30:41*

Yeah, and a lot of that is equity incentives, especially for the people who joined early. And so then now you could argue that, like all the other companies, this has become a misalignment factory where people who were otherwise very thoughtful and were going to do the right thing. Now, not only will you potentially lose most of your life savings if you were to... you know somehow make some costly uh pause decision but also everyone around you right i think and in fact this is something that like uh i discussed with like people talked about sometimes was like yeah the hard part about uh being a whistleblower is not like the company being mad at you it's all your friends and

**SPEAKER_00** *01:31:23*

like colleagues being mad at you because you messed up their careers yeah So, yeah, so I guess I'll say like, I think, you know, people talked about it. It's like, oh, that seems like that was a bad setup. We probably should have used a different incentive scheme. And so that's why I was talking before about how the oversight is, I think, the really load bearing part of like, if Antopic is going to do something better than normal corporate behavior, it's because of this, the long term benefits trust and this sort of like bespoke governance that they set up.

**SPEAKER_01** *01:31:55*

let's also just review the logic of why they're building capabilities right i mean i want to explicitly touch on that here because it's like the whole argument is look we can't just have a safety department we have to have a capabilities department we have to have our own frontier model we can't just be like hey open ai google do you mind letting us have access to it which is what a lot of the safety organizations do they're like no no we can't just be one of those safety organizations that's getting access to models we need our own model because we're going to make sure to give ourselves full access to our own model and also maybe there's going to be a time in the future

**SPEAKER_01** *01:32:25*

where like our model has to like fight other models and we're like a better model so it's good to seize more power for like a good model i mean that to me that all sounds pretty flimsy compared to like why don't you just not build another frontier model

**SPEAKER_00** *01:32:37*

Yeah, I will say I want to refine the case, which is more like no one will care what we think unless we're one of the frontier labs. And maybe a good comparison would be like Conor Leahy's company, Conjecture, where they were like, we're just going to be a pure safety research lab. And that's what Entopic started as. And then I think the decision was, oh, like we're just going to stand by the sidelines writing papers about safety and it's not going to matter what we do. And then of course the rejoinder to that is like, well, it's not clear to me. Like, so you're at the front of the race and now you're going to fall on your sword and say like, oh, we're not going to release this thing because it's dangerous.

**SPEAKER_00** *01:33:11*

Uh, then, then it didn't matter what you did anyways, because you, like, if you, you're just gonna be all competed at that point.

**SPEAKER_01** *01:33:17*

Yeah. And, you know, this really registers to me as a rationalization. Like they want to do a certain thing and they feel good doing it, but now they need a reason why they have to do it. So they settle on that because the reason you can tell a rationalization is you can compare it to working backwards from what they claim their actual goal is. So if their actual goal is we just need enough access so that we can do the safety research that we want to do or that we can raise the red flags that we want to raise. So why don't you spend all of that multi-billion dollar resourced effort that you're currently doing at Anthropic trying to sell your product to people and make

**SPEAKER_01** *01:33:51*

money and make your equity go up? Why couldn't you just have taken those same resources and put them toward just having a same policy where the government just says that the AI labs have to let safety researchers do safety research? Like, how hard is that?

**SPEAKER_00** *01:34:04*

Yeah, well, I guess I think they were trying to would be, well, they wouldn't have the same resources and the government wouldn't care what they think.

**SPEAKER_01** *01:34:11*

Right. So I get that. And like it is, you know, this is the thing about rationalizations, right? Is there always surface level plausible, right? So whenever you have like a Rube Goldberg, like weird way to accomplish some goal, you always are attacking a legitimate problem. Like I agree. There is an incentive for like an open AI and a deep mind to be like, no, go away. You can't see our models. But it's just, if you really care about getting access to those models for safety research, you do have levers you can pull. You just have to put some elbow grease into it. Like if I gave you a billion dollars to do it, couldn't you do it? Okay, well, Anthropic's already been burning like multiple billions of dollars, right?

**SPEAKER_01** *01:34:42*

So it does seem like a rationalization situation.

**SPEAKER_00** *01:34:45*

Totally. And I think, so organizations like BEATR, like Beth Barnes's, Eval's company, or Hawaiian Evans Research Group are examples of sort of maybe what you're proposing a sensible person would actually do is like, okay, I'm not going to build AGI. I'm going to build the infrastructure to help decision makers understand what's going on and do the sort of basic neglected research.

**SPEAKER_01** *01:35:02*

Yeah. You know, it seems like there's no scaled up AI safety organization. You know, if you consider Anthropic Safety Department, that arguably that's like, I don't know, multi hundred million funded AI safety department. But you've got to wonder why has nobody been able to have like a hundred million dollar safety organization outside of that? But maybe that's Future of Life Institute.

**SPEAKER_00** *01:35:21*

I mean, they're pretty well funded. Yeah, that's true. I don't know how many employees they have. I mean, I guess I'll say I think the UK AC had that vision. And there's a scope for another government in the future to try to do AC on steroids where they actually pay competitive salaries. Like the big sale of AC was just government without the bureaucracy. I think that they, I was pretty impressed with the hiring that they managed to do. But, you know, they do have the cream skimmed to some extent by the big labs just because they pay more and they're more exciting.

**SPEAKER_01** *01:35:51*

I mean, it's this discussion is notable because we're not just two people chatting. You were on the inside, right? You had all the credentials. You're being recruited by these companies. You went into the inside and you're like, yep, the incentives are great. Like people have equity and making money, not in slowing down. They would disappoint their friends if they lobbied for slowing down or blew the whistle in any way. And like, yep, other AI companies care less about safety than the one I was in. And even the one I was in is not like seriously considering not building capabilities. So it's good to just get your confirmation from the inside of like, yeah,

**SPEAKER_01** *01:36:21*

there's not something missing in this account that us outsiders are saying.

**SPEAKER_00** *01:36:25*

Yeah, I would basically say that your overall picture, I think, is something I'd agree with. Actually, another brave person that comes to mind is Jade Leung, who left OpenAI's policy team to go be head of the UK AC. I'm not sure exactly what her title is, but she walked away from the millions and did the government thing. Yeah.

**SPEAKER_01** *01:36:47*

She walked away for millions.

**SPEAKER_00** *01:36:48*

Well, I don't know the situation with her equity or whatever, but the point is, I think she was in a good spot within the company.

**SPEAKER_01** *01:36:55*

Was this Anthropic or OpenAI?

**SPEAKER_00** *01:36:57*

This is OpenAI.

**SPEAKER_01** *01:36:59*

So she walked away from OpenAI. She had millions of, I guess, unvested equity, and she walked away to become the CTO of the United Kingdom's AI Safety Institute. I'm just reading Wikipedia.

**SPEAKER_00** *01:37:07*

Yeah, correct.

**SPEAKER_01** *01:37:09*

Wow. Yeah, that's great. And it seems reasonable that OpenAI wouldn't accelerate her equity vesting. It's not like they tried to claw back equity. They just kind of told her this is the deal. The longer you stay here, the more equity you get. But the nature of those kind of deals is the company got like 100 times more valuable and she could have just stayed and kept that super sweetheart deal. So that is actually extremely impressive to quit at that time.

**SPEAKER_00** *01:37:29*

Yeah. And I talked to her a bit about a bit about it after she left and asking why. And she said, oh, like it wasn't any one thing in particular. It was just that. And she said they're like, it just started acting more and more like a normal big company. And so they did a lot of stuff that when she was there, the arguments made sense. Like, oh, yeah, we have to do this capability stuff so that we will be at the frontier. But that as soon as she took off her employee hat and put on her public interest hat, she's like, no, this is crazy.

**SPEAKER_01** *01:37:54*

Yeah. And remember Daniel Kokotajlo, he's on your list of brave people here. When he quit, I remember the exact quote that he posted on LessWrong was, or I guess I'm paraphrasing, but it was like, he didn't think that open AI was going to behave responsibly or prudently at the time of the intelligence explosion.

**SPEAKER_00** *01:38:16*

Yeah. Yeah. And he has a lot of theories about what the internal politics would look like at these big companies when some sort of like, maybe even like soft takeoff starts to happen. And he was basically, I talked to him at the time, around when he left, like before and after. And he was saying something like, yes, even Anthropic might be filled with really well-meaning, sensible people who are... It's kind of a hippie kind of place. And I think there's a whole bunch of people there that will be like, I'm going to be the guy that bravely stands against the tide of history to make sure things are safe. That's kind of the lionized thing. But he's kind of saying, well...

**SPEAKER_00** *01:38:53*

probably there'll be some sort of fallow internally where like maybe there's some government people involved in like you know the just the small team of engineers that are needed to like run this this smaller thing and so it won't even be visible to like the great masses of like uh potential whistleblowers they're just going to be like left in the dark for like the crucial few months or whatever and i don't right i don't really know i like i haven't really spent as much time as he is thinking about how plausible this is but like You know, there are ways around any governance mechanism, and I guess we've kind of seen that with OpenAI's board drama.

**SPEAKER_01** *01:39:24*

Yeah, but so his position is even when OpenAI had a board that cared more about safety before they're kind of one by one getting more business friendly people, let's say, compared to, I don't know, people who care about safety. Even back then when the board actually cared more about safety, Daniel's argument is like, well, the board still is kind of powerless to see a lot of these unsafe projects before it's too late.

**SPEAKER_00** *01:39:45*

Yeah, exactly. Yeah.

**SPEAKER_01** *01:39:47*

Nice. Okay. And finally, on your list of brave people, talk about Leopold Aschenbrenner.

**SPEAKER_00** *01:39:52*

Oh. I mean, I guess... So I was talking before about how I was like, you know, it's really scary to sound the alarm without a plan. And I guess he was someone who, I don't know, I guess I didn't put him down in the brave category in the sense that he was like, I'm going to sound the alarm and say, like, the government should securitize everything. And if you really think that weight's being stolen and some sort of, like, you know, Siberian, like, catastrophe is, like, the most important thing to worry about, maybe that makes sense. But I kind of felt like, It's really waking the dragon. And of course, now it's like the cat's out of the bag. The security people are taking it seriously.

**SPEAKER_00** *01:40:32*

But it was like, you know, there's like the unilateralist curse that Nick Bostrom talks about. It's like, if you're the first guy who's going to like do the thing, probably you're just like doing the wrong thing. I don't know.

**SPEAKER_01** *01:40:41*

So with Leopold Auschwitz, it was obviously super brave of him to start alerting people about safety issues in open AI. And then he got let go and he wrote situational awareness and became super popular. And like you said, he's kind of waking up the sleeping giant in terms of like all these random people who weren't thinking that much about AI, like people in the government, for instance, they kind of got really excited, like, oh, wow, this is going to be like such an imminent arms race between us and China. And The funny thing is, as you say, Leopold kind of took that energy and he just put it in the framing of like, yep, it's an arms race. It's all about which human has like more mastery over the AI.

**SPEAKER_01** *01:41:17*

And that's going to help our offense and our defense, you know, both sides of the war. And it's like, wait, wait a minute, wait a minute. If you're going to wake up all these people to how powerful AI is, you got to tell them about like misalignment and loss of control. And he really fumbled that from our perspective.

**SPEAKER_00** *01:41:29*

I mean, I would say, yeah, just really dismiss it, right? I think there's just like a single line. It's like, well, we obviously can't be EX and we obviously can't be these like safety ninnies. And I was just like, oh man, that's just like, It's extremely disappointing fumble or like deliberate dismissal.

**SPEAKER_01** *01:41:41*

Yeah, yeah, yeah. And in terms of like how many people woke up, I remember before the election, Ivanka Trump was tweeting like the PDF being like, oh, wow, this is like a really great paper. And at that time, I was like, OK, so is this like good? Does that mean the Trump administration is going to like understand these issues? But it doesn't seem like it.

**SPEAKER_00** *01:41:57*

Yeah. Well, I mean, there was like the thing where Vance said, like, you know, AIs are not going to replace humans or something. And it's like, you know, there's just going to be so much cope. I think my prediction, my mainline scenario is like so much disappointing cope because I already see it from so many brilliant people that I otherwise respect on like almost any other topic. And then they just say the most like head in sand is going to be fine kind of things. And I think, yeah, like I think everyone a year or two from now is just going to be freaked out about jobs. That's like all anyone's going to want to talk about basically.

**SPEAKER_01** *01:42:24*

right right right that that is true that's very interesting but just you know when you make these kind of claims it's funny i'm just i can see the character assassinations coming because i do feel like the the non-doomers they like to find every angle where they're like well this guy doesn't really know machine learning okay he's he's just a doomer who reads too much sci-fi but no you can't say them out david he's got the really rock solid machine learning credentials so maybe they would just have to paint you with a brush of like well david is just a pessimist And he's always just believed in AI doom. And even when he went and worked at an AI company,

**SPEAKER_01** *01:42:57*

he was just like a doomer infiltrating it on the inside. And maybe that's how they would try to character assassinate you.

**SPEAKER_00** *01:43:02*

Well, I mean, so I've definitely become a little bit worried that that is the case. And I mean, obviously, just like on a personal level, I'm like very like positive. But I did. I was like, if I'm the most dimmy person at this, like how many people who have spent their adult lives thinking about it, probably I'm just wrong. On the other hand, everyone has an incentive to not actually take these other kind of risks that we aren't addressing seriously. So maybe there's like motivated cognition. And then me just being someone who's like, you know, coming for a visit is in like better position to be like, hey, maybe we're missing something big. I don't know.

**SPEAKER_00** *01:43:30*

It's obviously a very self-driving narrative.

**SPEAKER_01** *01:43:31*

But yeah, I guess I... Yeah, but were you really the number one most doom-pilled? You don't think there are more doom-pilled people? Yeah.

**SPEAKER_00** *01:43:39*

It's funny. I guess I talked to a lot of people who I thought were very smart and took this really seriously. And then when I talked to them about, like, what is your job going to be? What's the role for humanity? Why isn't the government just going to take this and, you know, make it serve its own ends or something? They just didn't. OK, there's a lot of head on the sand. And then there's some people who just had this intuition that. coordination is easy to solve on an individual level. And maybe this empirical crux of if everyone has AI, we can probably get along with each other better in some ways. Also, the state and all the apparatuses and power gathering mechanisms above us will also

**SPEAKER_00** *01:44:15*

have an easier time coordinating and monitoring and stuff. So it's not really clear which of these effects is going to be larger. And I think some of them had the intuition that Hey, we will just like not even need the government as much or we'll just be able to see what's going on and have like distributed sentiment. Right.

**SPEAKER_01** *01:44:27*

No, I get that. But I'm just curious. You don't think there were a few people there who are still like, nope, we're all doomed. This is like overwhelming, you know, more of like a my position or an Eliezer position. Nobody was like that at all.

**SPEAKER_00** *01:44:37*

If there were, I didn't find them because I and I looked and I think this is like my. Oh, geez.

**SPEAKER_01** *01:44:42*

That's OK. That's a bit of a negative update for me. I mean, I get that there's a selection bias where people like me maybe are more likely to join Paws AI than Anthropic. But I mean, Daniel Cocotagelo worked at OpenAI and he's come on record saying he has, I think, a 60 percent PDOOM. I forgot if it was 60 percent or higher, but very high. And he worked at OpenAI. And I think there were other people like him. So it's almost like you're telling me that Anthropic doesn't even have people at that level of PDOOM.

**SPEAKER_00** *01:45:08*

Yeah, I mean, the thing is that I just think most people haven't put that much thought into it. And I actually talked with Ryan Greenblatt a little bit about this. Unless wrong, actually, after I wasn't there anymore. Just basically saying, like, it's just so nuts to me that most people haven't thought that hard about this. And he has. He has these, like, very, I don't want to say out there, but, like, not business as usual scenarios where it's like, yes, there's, like, maybe a one-time global re... like renegotiation of power. And this has to happen before the oceans literally boil because there's so many computers like running. And I'm like, this is amazing.

**SPEAKER_00** *01:45:43*

This is what I was looking for the whole time. How come I probably have talked about this and maybe we can put a link to this thread later. And he's like, yeah, I agree. Most people just don't think about this very much. But to be fair to them, this is this work. This kind of futurism is hard to do, hard to check. And it probably doesn't matter very much for what most people are doing.

**SPEAKER_01** *01:46:02*

I see this as a pretty big bombshell revelation that you don't think anybody working at Anthropic today could pretty easily tell you that they have a higher than 50% P Doom.

**SPEAKER_00** *01:46:11*

Oh, I don't, I was saying, I thought you were asking about higher than my 85%.

**SPEAKER_01** *01:46:16*

Oh, okay. I mean, I, I think, I think 50% is actually plenty.

**SPEAKER_00** *01:46:20*

Oh, totally. Totally. Yeah. I mean, and I guess I'll say, uh, there's a bunch of people who really had thought this too. Like he had like Evan Huminger as like, you know, he's like, oh yeah, like runaway competition would be like a bad end. And, uh, right. Okay,

**SPEAKER_01** *01:46:33*

I understand why there may have been a misunderstanding in the way I asked the question, because your PDoom really is quite high when you say 85%. So I guess when I asked, like, you don't think anybody's more Doom-pilled than you, that would have to be, like, pretty damn Doom-pilled. I mean, I think you start getting into overconfident land and start going too far above 85%.

**SPEAKER_00** *01:46:48*

Yeah. And I mean, it's like this 15% is like, you know, we all have an incentive and we have a chance to not do this. So, you know, maybe 15% is like a little bit low. Maybe I'd say like 80% if I meditate on all the brilliant people who are going to have a chance to try to revert this.

**SPEAKER_01** *01:47:05*

I mean, do you remember when Dario said on that interview, he said 10 to 25% and later he walked it back. He's like, oh, I wasn't even talking about doom. I was talking about civilization being transformed or something. So be that as it may, do you think there's a lot of people who are kind of like that, but their number would be more like 50%?

**SPEAKER_00** *01:47:19*

I think most people's stance was there are a bunch of risks, including like vague societal risks. That's why we need to solve alignment. And basically solving alignment will be necessary and sufficient. Yeah. And so we didn't really have to think much more about it because we all agreed we were going to solve alignment with sort of the epistemic state overall.

**SPEAKER_01** *01:47:40*

Okay. Let's talk about some of the cowards.

**SPEAKER_00** *01:47:43*

Okay. Well, we'll see. We'll see.

**SPEAKER_01** *01:47:46*

All right. So I think some aspect of Ilya Satsukovar's behavior could be described as cowardly. Do you agree?

**SPEAKER_00** *01:47:55*

I don't know. I mean, well, let's be specific. I mean, I guess I thought it was pretty cool when he publicly took a stand and then ended up pissing everyone off and getting kicked out of his own company.

**SPEAKER_01** *01:48:03*

Yeah. And so my understanding is when he took a stand, he realized the stakes were high. And part of that is because he's safety pilled. He realized a lot is at stake. But I think the main reason he took a stand from the reporting I've been reading is just because Sam Allman is just crossing too many lines of, like, when you're a CEO and you're playing the board against each other and doing, like, standard Machiavellian tactics, but not successfully getting away with it because the board realized he was, like, playing them and just literally not being honest. Like, their exact quote, not being consistently candid, like, that seemed to be just very much literally true.

**SPEAKER_01** *01:48:31*

It seems like that's why Elio was like, okay, he has to go.

**SPEAKER_00** *01:48:33*

Sure, sure, sure. Yeah. I mean, I... Like, I just read the Grin stuff, but, like, I don't have, like, insider knowledge to that drama. I guess I'll say, before all that happened, like, he, I think, was spending political capital. I mean, he's a co-founder, but, like, you know, he organized that conference where he had invited, like, a bunch of academics and, like, safety people. And, you know, we were there, and, like, he was there representing OpenAI, and we were all giving him a hard time. We were like, oh, yeah, like, these crazy... AI companies are like on this race to build AGI this is crazy and like you know he kind of just like took the abuse and like had spent the capital to organize that

**SPEAKER_00** *01:49:06*

and have you know give Jan like a cover for the super alignment team and extract these concessions but I don't know much about the internal political economy yeah

**SPEAKER_01** *01:49:12*

the conference you're referring to was this like the an AI safety like research

**SPEAKER_00** *01:49:17*

paper presentation type conference yeah basically yeah and it's online it's like I think it was like February 2023 yeah

**SPEAKER_01** *01:49:23*

Yeah. You know, I think I watched those videos and my takeaway was the one lightning talk from somebody who it was almost like a parody, but he had this slide up and there was like this graph where he's like, look, the smarter the AIs get, the less coherent they get. So we actually think there's an inverse relationship between intelligence and coherence.

**SPEAKER_00** *01:49:41*

And I'm like, are you kidding me?

**SPEAKER_01** *01:49:42*

And you had like these random data points. I don't know what you remember.

**SPEAKER_00** *01:49:44*

No, so that's Yasser Scholderstein. And he's a colleague of mine in contemporary. And he actually went to a topic after that from Google. And he's actually one of the people who invented the diffusion model, like the main vision model that people use today. No, the main generative image models. Yeah, his hot mess theory that basically the more intelligent an agent is, the less coherent it is. And I actually have long email threads with him back and forth about this exact point. And I'm saying, I think that, yeah, there's a real phenomenon here, but it's not something we can bank on for these reasons.

**SPEAKER_01** *01:50:16*

I mean, yeah, a real phenomenon. Not really. I mean, talk about missing the point.

**SPEAKER_00** *01:50:20*

Yeah, I mean, my main point was like agency is a thing that's stable by definition. And so if there is a hot mess, it will be subverted by something that is like a coherent agent.

**SPEAKER_01** *01:50:29*

Right, exactly. It's like we all agree you can make a hot mess, you can make incoherent agents of any scale. That's even part of the orthogonal thesis, right? It even says you can have incoherent agents at any scale. They just fall by the wayside where they start to care about doing something, in which case they're like, well, let me make a sub-agent that's more coherent, or else they just get passed by by some other agent that's more coherent. I think we both agree. You don't get to have a stable defense by an incoherent hot mess.

**SPEAKER_00** *01:50:54*

Exactly. And I guess I'll say... In Yasha's defense, there was a bunch of people there who were these normie researchers who were dipping their toes into this water. And they don't really have much to contribute except for their half-baked ideas about how this could all work. So this was kind of a... show and tell like, hey, you're like really good in your own field. Maybe try to think about this other issue that's very confusing.

**SPEAKER_01** *01:51:19*

Yeah, I mean, good on Ilya for organizing the conference. It's just when I saw it, it just confirmed my suspicions of like, look, Eliezer Yudkowsky has actually been thinking about this quite deeply and productively since 2000 or something like that. And I've been reading his writings and I've developed a lot of pretty good concepts about safety or like I've learned from him. And then I see this conference and I'm like, OK, here we are 20 years later and people can't even, you know, they can't even compare with the stuff that Aliazri was publishing in the 2000s. And this is like modern safety from like this multibillion dollar company that's close to having a superhuman intelligence.

**SPEAKER_01** *01:51:53*

And their safety talk is like, you need to go to like Aliazri 101 over here.

**SPEAKER_00** *01:51:58*

I agree. I mean, in their defense, I guess I'll say at least your one-on-one talk is very totalizing and all or nothing in the sense that it's like the safe thing is no AI. If you have AI, you're just like screwed basically, unless you have done some galaxy brain alignment. And so these guys are in the middle where they're like, well, we have something that's kind of AI. It's kind of aligned. What's our next step? And so I think it would have been cool to invite Eliezer, but I think if he was there, it would have been like, you're maniacs, shut it all down. And it's like, well, we're not going to do that.

**SPEAKER_01** *01:52:29*

Right, right, right. Okay. So it sounds like Ilya is relatively brave just because he is trying to push things in the right direction and he's not just following the crowd. He's trying to lead a little bit, telling people to feel the AGI. We approve of that. Maybe he's not cowardly, but I certainly disapprove of what he's doing with safe superintelligence, which is he feels the need to start his own organization and to tell people that they're prioritizing making it safe and they're not even going to launch it until it's safe and it's superintelligent. But if that's the case, why not go on record and criticize everybody else for not doing that, right? Because he's contradicting himself.

**SPEAKER_01** *01:53:06*

If what you're doing is so necessary, then go criticize other people. Don't stay quiet.

**SPEAKER_00** *01:53:11*

I mean, yeah. So I guess the one thing I'll say is if you want to be somebody that other people want to work with, if you ever like whistleblow and like, you know, pull the alarm and be like, hey, everyone around me is betraying you. You're basically done because like people don't necessarily trust you anymore. And I mean, you might say, whatever, if it's the stakes are that high, that's what you should be doing. And I think that's a fair argument. I guess I'll just say like, it would go against my instincts. I would be like, well, it's not good what that would accomplish. Also, everyone's going to hate me. He already kind of pissed everyone off, just like trying to thread the needle during the board drama.

**SPEAKER_01** *01:53:43*

I would actually call that cowardly then, right? Because if he's afraid of criticism, then he's being a coward nonsense. I said it, not yet.

**SPEAKER_00** *01:53:48*

Yeah, sure. The other part of this is that people who have run AI labs, that's sort of all they know how to do. And it's bad leadership in the sense of betraying your subordinates and your colleagues if you start saying like, hey, maybe we're the baddies, maybe we're doing the wrong thing. Like think of someone like running a big lab at Meta and they're like, they become kind of safety pilled. And then they start saying like, oh man, maybe this is all like kind of backwards. Like now when you're like doing corporate politics and someone else is like, hey, I want to take over the lab. You're like a weak leader or whatever, right? Like, or your subordinates are like, hey, I want to pitch this project.

**SPEAKER_00** *01:54:20*

Now everyone is suddenly in like a much worse position. But the other thing is like these people, that's their expertise. And so like Yashua Bengio, for instance, I think we've seen things pretty similarly. But his plan for solving safe AGI is like build a new AGI lab, but safe, you know, kind of like anthropic. And it's just like, you know, a real like hammer searching for a nail kind of behavior. And I guess, you know, I also was doing similar thing when I was like, I'm going to do technical alignment work and anthropic because I'm a technical guy. I can do technical work. That's how I can contribute.

**SPEAKER_01** *01:54:53*

Yeah. And that's what you're saying about most of the big professors and industry leaders. For instance, Jeff Dean, they just keep their heads down and they say we have to balance the risks and the benefits, which I emphasize with that. It's easy. I mean, I could easily see myself being like, look, I like working on the tech. It's great that people are talking about implications of safety and how to govern it. Like, I wish them the best of luck. I'm just working on the tech. My job is to be an engineer. We've got a distribution of responsibilities here. And that's even kind of what Jeffrey Hinton was saying until recently, right?

**SPEAKER_00** *01:55:22*

Yeah. Yeah. And it's funny because I have a hard time remembering any specific comments he made about this, like before his big change of heart. And then I think he was in a relatively favorable position in the sense that like, he was like, uh, the lab was going to be like in okay hands, uh, without him. And like, he was sort of, he wasn't retired by any stretch of the imagination, but like, um, he wasn't going to be like giving up mid career, his like big dreams. Like he had kind of like won the sort of like academic recognition game already.

**SPEAKER_01** *01:55:49*

Right. Okay. Yeah, and that's, you know, you could argue, well, he had an easier time saying that because he was already at the top of his field. But then again, he did kind of undermine his field, too. So I wouldn't say it was that easy to say that.

**SPEAKER_00** *01:55:59*

Well, exactly. No, I'm not trying to take anything away from what Jeff said. I guess I'm trying to say... It's also easy for me to say because I, like, had tenure and then I could, like, go and try something totally crazy, right? And there's still the thing where, like, there's a bunch of... You can't really... have a good salary as a professor you have to have like side jobs so there's still like a reason why you want to just like keep your head down and be like you know when you improve capabilities everyone's happy right they're like yay you made the thing better um you showed your technical prowess you know you bring glory to us all when you start being this kind of like activist thing like i i normally load

**SPEAKER_00** *01:56:34*

those uh like people who are like oh like are we sure like uh this is a good idea and it's kind of like oh it's just so easy to do that right Um, anyway, so I was just trying to say, it's really hard to do it if you're like a young person just starting out trying to make a need for themselves to like forsake the capabilities, the lure of capabilities.

**SPEAKER_01** *01:56:54*

Right, right. Exactly. So somebody like a Jeff Dean, if he wants to play the card of, look, I'm just an engineer, you guys debate policy and let me know what you come up with. I'm neutral on this, right? I just want to do the work. I want to do my assignments. You know, I would argue that it's actually not that neutral because the problem is if you already know that one of the outcomes of the debate is you are actively helping destroy the world. And you're just like, look, maybe I'm actively helping destroy the world. Maybe I'm not. Let me know and get back to me. And then one of the possible outcomes is like, okay, Jeff, we've decided that you are destroying the world and you need to stop.

**SPEAKER_01** *01:57:26*

Like you need to find a different job. It seems like those people are biased against this outcome of like, nope, we've decided you're destroying the world. And so implicitly they're saying, I just have a low enough PDOOM. You see what I'm saying? You can't really step aside from the argument. You just have to decide that you're going to act as if PDOOM is low.

**SPEAKER_00** *01:57:42*

I mean, I totally agree. And then I guess I'll just say to defend the people who just want to keep their head down and work. They're like, oh, yeah, but that's what they say about global warming. Like our data centers are making the ice caps or whatever. And like, yeah, you kind of I think a position that most people take is like that's for governance to worry about. Like if we're all polluting, then we need to all sign a contract that we're not going to pollute. Don't ask me to unilaterally fall on my sword to fix the world's problems. And I mean, I guess I think that's a reasonable enough position that I'm just like, I'm not going to try to go around like shaming my individual colleagues.

**SPEAKER_00** *01:58:09*

I'm going to try to make a coordinated action where we all agree like, hey, you like don't blame me, blame the government, but you guys all have to stop working on this dangerous thing or something like that.

**SPEAKER_01** *01:58:19*

Yeah. OK. You know what? I am actually sympathetic to some people being like, nope, I insist on being heads down. Let other people figure it out. As long as they're not also putting in subtle digs against like, I'm not a doomer. You know, doomers are so lame. It's like, no, you said you were out of the discussion. Like that's that's being in the discussion.

**SPEAKER_00** *01:58:37*

Yeah, no, that hasn't been a huge disappointment. Like Andrew Ng and Jan Le Koon, like in particular, just feeling the need to dunk on people in ways that they're making arguments that they just know are bad arguments.

**SPEAKER_01** *01:58:49*

Andrew Ng is kind of playing both sides, right? He's like, look, I'm just an engineer. I'm not in this policy debate. But the policy makes no sense to me because clearly we're not doing, right? Isn't he kind of playing both sides?

**SPEAKER_00** *01:58:57*

Yeah, yeah. And I mean, I'm not even that hard on because he mostly hasn't talked about it except when he's asked and then to dismiss it. And then like Jan Lecun has made a point of being like, no, this is ridiculous. And I personally have had discussions with him about this and he just changes his position and dances around and be like, maybe it's good to destroy society.

**SPEAKER_01** *01:59:11*

You personally have had discussions on this. See, people need to hear those kinds of discussions, right? So if you ever want to bring him back, I can moderate.

**SPEAKER_00** *01:59:18*

Sure. Lots of them are on Facebook, but it's just the sort of thing where like, yeah, It's very unsatisfying because he'll just make like a kind of provocative Atlantish claim. And then you'll be like, well, here's the sensible version of it. What do you think of that? And then he'll just kind of like not engage with it. So it's like there was never like this like meaty debate. It's just kind of like provocative claim, a time to follow up and then another dismissal sort of thing.

**SPEAKER_01** *01:59:37*

Yeah. So Andrew Ng, Yan Le Koon and Fei Fei Li, I think the three of those, we agree that it's kind of shocking how weak their arguments are. Like, why are you even entering the discussion of this is the argument? But they seem like they're convinced by their own weak arguments.

**SPEAKER_00** *01:59:50*

Yeah, yeah. And I mean, I don't want to psychologize people that I don't know all that well. Like, I've only met Fei Fei once and felt like she was making poor arguments. But like, yeah, I mean, people talk their books, but I don't have much more to say about it than that.

**SPEAKER_01** *02:00:03*

Bringing it toward the close here, let's talk a little bit more about gradual disempowerment, because to review, your mainline scenario is something like white-collar work just turns into make work, and then blue-collar work just turns into make work too, kind of like the dock workers. We could just have robots replace it if we actually wanted to. And then you get a universal basic income and we tie that to time consuming hobbies. So we really double down on make work just to, I guess, keep the population complacent. That's kind of how you see things playing out in your mainline gradual disempowerment scenario.

**SPEAKER_00** *02:00:36*

Yep. And basically... Anyone who has enough to lose, maybe you can avoid this. And I don't exactly have strong opinions on the form this takes. It could be a patchwork of syndicures where it's like you have to have a human lawyer approve your contract. And so they just get paid to click farm, approve stuff. And same with doctors. And there's enough of this that everyone can live off these few... you know, humans who have jobs by fiat. Or it could be that, like, whenever you protest efficiently, disruptively, you have to do community service. And then that's like, you know, to stay out of jail, you have to, like, show that you're doing something that is,

**SPEAKER_00** *02:01:10*

like, productive. But it might just be something as simple as, like, speedrunning video games or anything that's time consuming and keeps you out of trouble. Because I just don't think it's stable to have a whole bunch of people without jobs, basically.

**SPEAKER_01** *02:01:20*

It is crazy. And my takeaway from this conversation has just been that connection between economic doom and existential doom. I don't think about the connection too much. And I know Andrew Critch tried to make that point. It just normally for me, it's like such separate dooms, you know, the doom of like, well, the AI just like slaps you away because it can just like control your atoms. Essentially, it can just like engineers so many powerful things that you just have no power to. Compared to like, no, I mean, you have power in the economy, but it's just they, I can just do all your jobs. So you just have to do make work, basically. And now you're really just dependent on the government for every shred of like food

**SPEAKER_01** *02:01:53*

and resources that you get. And you really just have to beg, like you don't really have any leverage whatsoever. And... the next day you just wake up and something has changed like one way or the other so economic doom is i guess closely related actually to existential doom even though it's easy to say in the short term like isn't this a good problem to have universal basic income and you're saying like well if you actually think through all this make work economy it's like it's it's like super unstable all right so then my last question for you is let's try to be productive here what can we do about this

**SPEAKER_00** *02:02:24*

Yeah, well, first of all, I want to say my main scenario is that actually we get some way along this economic disempowerment before there is some faster, more authentic disempowerment. And I don't really have strong opinions about when that happens. But it's more of a response to people saying, why would we all agree to build a world that we don't like? Why wouldn't the government just solve these problems? It's like, why did North Koreans build a government that they hate? Like, they didn't do it on purpose.

**SPEAKER_01** *02:02:46*

Yeah, you got locked in.

**SPEAKER_00** *02:02:48*

Yeah. Yeah. So but as for what we can do about it, one thing we can do is just to try to understand the actual power dynamics of our civilization better. Like we have competition operating all these levels. And I think what's becoming clear to a lot of people is there there isn't really anyone driving the bus at the top level. And again, that's been OK so far because, you know, you always need humans as gas to run whatever kind of bus ends up getting driven and wherever it gets driven. So really, we've sort of been flying blind, but it's sort of like, it doesn't really matter where we fly.

**SPEAKER_01** *02:03:15*

And then all of a sudden... And the gas also can grab the wheel a little bit.

**SPEAKER_00** *02:03:19*

A little bit, but... Yeah, so that's the big question. It's like, how much can you grab it? Like, maybe one empirical question is, what are the actual stable states in the long run? Is it... this sort of like competition where we expect just like the fittest replicator to dominate and then there's a bunch of like self-replicating robots going into the stars or you know you could say no but like governments form states form automatically no one had to like really plan for that to happen um so maybe the more stable thing is like agency at the top level and we should expect that you know nine civilizations out of ten end up forming some like global government that

**SPEAKER_00** *02:03:52*

government that like just kind of lasts forever or you know maybe this is like when people do game theory and they're like come up with these really simple policies because they can't actually do the complicated thing to model the actual possible equilibria And the fact that our current government isn't a world government, it's this like weird multipolar thing that's like, you know, when a party gets too powerful, often the party will split in half where there's like all these dynamics that keep things in the sort of like funny, chaotic equilibrium. Maybe that's sort of the natural state of things. It's this like almost missing field of how does civilization steer themselves?

**SPEAKER_00** *02:04:27*

And we don't really understand what's going on, I'd say. So that's one thing that I'm kind of like, my next thing that I'm going to try to do is try to sort of get this field to exist. And there's a lot of like really great thinkers already working in it. But they somehow don't end up talking to each other as much as I think they should.

**SPEAKER_01** *02:04:40*

you're saying we don't have this crutch where just needing to hire workers already gives us all these good incentives to compensate the workers and have everybody benefit from trade. That's going to be gone. And so even if you don't assume that the agency is going to be in some misaligned AI that then takes the world away from us, even if you don't assume that, you just have a bunch of people with their own chunk of power and they just have to play power games. And even if it's just all humans who have power, it's just like, okay, well, how does the power get coordinated, right? And that's basically what you're saying is like this unsolved problem because it's

**SPEAKER_01** *02:05:09*

just never been a practical problem.

**SPEAKER_00** *02:05:10*

Exactly, exactly. Interesting.

**SPEAKER_01** *02:05:15*

So do you think that's going to be your main focus, thinking about that stuff?

**SPEAKER_00** *02:05:19*

I guess I'll say I think I'm really totally well-positioned in the sense that I'm somebody who is well-known enough that I think I can get the people in the same room to talk about it and cares about it and has freedom to spend his political capital on whatever crazy crap that doesn't seem appealing to other people. So that is something I'm hoping to spend the next six months or a year on.

**SPEAKER_01** *02:05:41*

All right, Professor David Duvino, this has been fantastic. Thanks so much for coming on Doom Debates. And I really appreciate this tour that you're doing, you know, getting the message out with your credentials as a researcher with a really successful history and somebody who's been on the inside as a team lead at Anthropic. It's so helpful to lend credibility to people who are trying to get the message out of like, hey, we don't have much time. It seems like we're doomed. Like, we really got to take this seriously. So thank you so much for doing all that.

**SPEAKER_00** *02:06:09*

My pleasure. Thank you for having me on.

**SPEAKER_01** *02:06:12*

Hope you enjoyed that episode of Professor David Duvino. If you want to get more Doom Debates in your feed, go to your podcast player, search Doom Debates, subscribe to the podcast. Go to my YouTube channel, youtube.com slash at Doom Debates. Smack the subscribe button on YouTube. And most importantly of all, go to doomdebates.com. That's where I have my sub stack. type in your email, smack that enter button, you got to get on my Substack because sometimes there's special content that only the Substack people see. If you want to go above and beyond and get first access to the premium features that I'm going to launch at some point, you can pledge $10 a month or whatever arbitrary amount.

**SPEAKER_01** *02:06:49*

Feels right to you. And the premium features are going to be pretty cool. It's going to be like bonus content of me preparing stuff like that. I do intend to be investing more time and money into the show as time goes on and the audience grows. If you want to be a guest, I know it's hard to come on after David Duvino, but if you want to give it a shot. Just shoot me an email, wiseguy at gmail.com or DM me at Liron. We'll try to make it happen. The schedule of guests is getting pretty juicy. That's it for today, but stay tuned because as you know, in the next few days, we're going to have another high quality discussion helping raise awareness about existential risk from super intelligent AI right back here on Doom Debates.

Source: https://lironshapira.substack.com/p/anthropics-former-safety-lead-has#transcript
