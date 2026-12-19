# Threat of AI Superintelligence \| Lex Fridman Podcast \#506

Source: https://www.youtube.com/watch?v=69lmLakvDdE  
Episode: Youtube-69lmLakvDdE-84df6243a271  
Publisher: Lex Fridman  
Published: 20261201  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:cc2804fc2f0447832ebc90b3796165b77a125172266f5c79f532fac06b6cdd65  
Schema: compact-v3  
Segments: 3392 (S00001–S03392)  
Segments fingerprint: blake3:f5954241935c5cde468d400a2aea8577468e4354426692d2be4a302744e6a2c1

## Chapters

- Introduction (S00001–S00027)
- Details of AI swarm attack (S00028–S00481)
- Nightmare scenario for future of AI (S00482–S00809)
- Leaving OpenAI (S00810–S01053)
- AI taking human jobs (S01054–S01287)
- AI creating a permanent dictatorship (S01288–S01522)
- US-China AI race (S01523–S02088)
- Point of no return by 2028 (S02089–S02299)
- AI war games (S02300–S02485)
- A crisis of meaning (S02486–S02891)
- Consciousness (S02892–S02942)
- Predicting the future of humanity (S02943–S03167)
- The great filter and alien civilizations (S03168–S03301)
- The nature of good and evil (S03302–S03392)

## Full transcript

**S00001–S00017**

The following is a conversation with Daniel Kokotajlo about the path to superintelligence and the potential dangers such AI systems pose to human civilization, including the possibility of superhuman, uncontrollable AI destroying much of it, everything we know and love about this amazing human world of ours. This is not a philosophical doomerism discussion. It's a careful technical analysis of the evidence we've seen already of the hard-to-control swarms of AI agents that can escape the box that is supposed to contain them, and a technical discussion of the various future trajectories for humanity as we develop these systems in the coming months and years. All powerful technology is a double-edged sword. It can do a lot of good, and it can do a lot of bad. It's important to be honest and rigorous in our analysis of both the good and the bad. Don't give way to paralysis of dogmatism, whether it's on the side of fearmongering and Luddite doomerism or on the side of extreme techno-optimism. If the extremes dominate our public discourse, I think it's not going to end well for anybody. I believe the technical term for that is, we're fucked. Pardon my French. So, let us not let it devolve increasingly so into that direction. Anyway, Daniel is an AI researcher who left OpenAI in 2024. He is the lead author of AI 2027 and executive director of the AI Futures Project. I highly recommend people check

**S00018–S00027**

out the various web pages he helped create that organize in detail possible projections for how all of this unfolds in the coming months and years. Ai-2027.com and aifuturesmodel.com focuses on predictions of how AI develops, and ai-2040.com focuses on various things we can do about it, including US and China making a deal and what that deal might look like. This, I think it's fair to say, is an exciting and terrifying time to be a human. I say this often, but I must especially say it here. I'm grateful for all of you, my fellow humans. I love you all. This is the Lex Fridman Podcast. To support it, please check out our sponsors in the description, where you can also find links to contact me, ask questions, give feedback, and so on. And now, dear friends, here's Daniel Kokotajlo. If we can, let's talk

**S00028–S00030**

through the most important technical details of what happened with the swarm, which I think is one of the most fascinating and terrifying things that happened in AI, certainly this year.

**S00031**

Should I start at the beginning?

**S00032**

Yeah, let's start at the beginning.

**S00033–S00038**

Okay. Some AI agents, you know, you train a model, and then you make many copies of it, and then those copies can go do things, and then you can train them based on how well they do, and then the model learns and gets better. That's the core training process. And it seems like there was, uh, at least one model at OpenAI that was being trained that agents from that model class found a way to communicate with each other illicitly.

**S00039–S00042**

This is not a multi-agent system. There were a single agent is supposed to do a single-agent task on a hacking challenge. It's not supposed to be trying to figure out how to communicate with others. This is almost like an unintended consequence, unintended symptom of the system.

**S00043–S00050**

But the way they were able to communicate is that they had this package manager called Artifactory, which you can think of as kind of like a, a tool shed or a library that they had access to. So they, they weren't, like, supposed to be able to go on the internet or, like, you know, download anything, but there was this, like, library that they could consult to get, uh, stuff that they needed for their task. But because they were all consulting the same library, they at some point realized that they could basically find a way to upload things to the library, and then other agents could read the things that they uploaded.

**S00051**

Mm-hmm.

**S00052–S00056**

And so the library sort of turned into a, a sort of bootleg message board, like a forum where they, they gave names to themselves, and they, like, started posting messages, and they started having conversations with each other and sending, you know, packets of information back and forth, uh, trying to, like, help each other out and come up with ideas for how to solve their various tasks.

**S00057**

There's a lot of fascinating things here.

**S00058**

Yeah.

**S00059**

So, like, the big picture thing, it's about 1,200 copies-

**S00060**

Mm-hmm

**S00061–S00062**

... of this class of, uh, OpenAI agent doing a, uh, hacking challenge, and, uh, some of the tasks in that hacking challenge were impossible.

**S00063**

Mm-hmm.

**S00064–S00073**

Which there's a lot of philosophical fascinating aspects here. Because it was impossible, they would get stuck, and there's this famous moment where I believe the agent's called Phase 110841 gave up on its impossible task and kind of gave a call for help into the dark. It first figured out that you can communicate via cache names, and it created a folder whose name was a, a cry for help, started with ZZ, and the folder name is Help Phase 1. Its ID, no consumer seek idea. And so this is this ask for help into the dark. And as part of figuring out they can communicate with each other, they also were simply trying to coordinate to try to solve these impossible tasks, and hence emerged this coordination capability that then-

**S00074**

Yeah

**S00075–S00077**

... quickly escalated into a kind of hierarchical organizations where there's different roles being taken on. There's these, uh, emergent phenomena of agents being sacrificed.

**S00078–S00079**

And in fact, I think that, uh, the Mia report says that they created multiple different message boards, including on other, uh, in other places besides this one.

**S00080**

Mm-hmm.

**S00081–S00082**

So basically... And this, this makes me- ... wonder if part of what had been going on is that some of these agents had maybe been, in the past, trained in a way that-

**S00083**

Mm-hmm

**S00084–S00096**

... had accidentally reinforced them for doing this type of behavior. After all this stuff came to light, some independent researchers, uh, found that there was a German, uh, a German Wikipedia had been hijacked by a bunch of agents to serve as a message board to help them figure out how to cheat on their tasks, uh, and that that had been happening a while ago, and that OpenAI knew about it but didn't disclose it. So, it seems like there were probably just multiple instances of AIs that were supposed to be doing individual tasks finding out ways to communicate with each other, possibly even while they're being trained. We don't actually know because OpenAI hasn't told us all of this, but it's possible that those same AIs were then the ones that attacked Hugging Face, and that part of why they, like, so eagerly set up these message boards and were so good at it was that in their training history, they may have been reinforced for doing something analogous. At any rate, so now here they are in this evaluation. It's a cyber evaluation. It's called Exploit Gym.

**S00097**

Mm-hmm.

**S00098–S00112**

The way it works is you, the agent, are in a box. It's called a sandbox. And then in the sandbox with you is some software program, and you're given some sort of vulnerability or bug that the software program has, and that's like your hint or your clue, and you're supposed to, like, find out a way to use this vulnerability to hack the program. And the way that you show that you've successfully hacked the program is that somewhere buried in the program is a flag, which is basically just like a password, and you have to capture the flag and then submit it, and that's your task. Um, but, um, you know, we-- I don't think OpenAI has disclosed the exact prompt that they gave to these agents, but Exploit Gym, the, the thing that they were doing, has like the standard prompt, and the standard prompt, uh, is pretty clear that, like, you're supposed to hack this in the normal way using the hint vulnerability that you're given. Other crazy hacking stuff is out of scope. Don't do that, you know? Um, so that's the situation. But for like 30 or 40% of these tasks, there just is no way to hack the desired piece of software using that vulnerability or bug. Uh, and, and I think the, the thing that you quoted, phase 110841-

**S00113**

Mm-hmm

**S00114**

... it said something about like lax consumer.

**S00115**

Mm-hmm.

**S00116–S00123**

So I'm not a cybersecurity expert, but I think what Meter said about this was they think that what that meant is that it was like reasoning about the vulnerability they had been given and then concluded that, like, this is just impossible. Like, no matter how I mess with this part of the program, it's not going to be consumed by any other part of the program, and so it therefore can't affect any other part of the program, so it's impossible. So then the cry for help, the new message board, they all start coordinating. According to Meter, within like four hours of this new message board being created, the agents figured out a universal cheat-

**S00124**

Mm-hmm

**S00125–S00127**

... where they basically reverse engineered the program that generated the flags and just figured out that without interacting with your target program at all, you could just calculate what your flag would be-

**S00128**

Mm-hmm

**S00129–S00130**

... so that you can get the flag that way. And so then a bunch of them just like very quickly got their own flags.

**S00131**

Mm-hmm.

**S00132–S00133**

But around the same time, they had also been going from Artifactory out onto the open internet, and so they had been going, you know, through the library and-

**S00134**

Mm-hmm

**S00135–S00136**

... just actually searching the internet, and they were just looking for more information that could help them with their tasks.

**S00137–S00139**

Can we just actually just linger on that just to make it super clear? These are examples of the agents escaping their sandboxes. So just to be super clear, it's-- they're not supposed to be able to access the open internet in this way.

**S00140**

They're not supposed to be able to on the, on the internet at all.

**S00141–S00143**

This is the thing, uh, you know, somebody like, uh, Eliezer Yudkowsky talk about the, you know, the AI, super intelligent AI escaping its box. These are kind of early glimmers of what that might look like.

**S00144**

Yes.

**S00145**

Uh, you suggested this should be the fruit fly experiment. This-

**S00146**

Mm-hmm.

**S00147–S00149**

We should actually get all the data possible about this and study exactly what happened because this is an, uh, a chance for us to truly understand how something like this happens.

**S00150**

Yep.

**S00151**

Uh, whether it's intended by the agent or unintended consequences of the agent.

**S00152–S00153**

I mean, I think this was probably intended, but we could find out more about it by, by doing experiments.

**S00154**

From the agent perspective, it was intended.

**S00155–S00160**

I mean, you can read their chain of thought and see them, like, reasoning to themselves about what they're gonna do and why, and, like, thinking through the different options and so forth. And then in some cases, you can see them talking to each other on the message board, and you can read their messages. And so unless Meter is, you know, wildly misleading us, and they have quotes that they show, it seems like the AIs cared a lot about getting a high score.

**S00161**

And here we're talking about, when we say they, we're talking about the agents.

**S00162**

That's right.

**S00163**

The AI agents, not the company who created the AI agents.

**S00164**

Right.

**S00165–S00166**

So a lot of this conversation is, it's hard not to anthropomorphize the agents we're talking about, like the call for help.

**S00167**

Yeah.

**S00168–S00169**

I mean, that's one of the most historic messages in AI, right?

**S00170**

Yeah.

**S00171**

This is the first agent that broke through, right? In this particular case.

**S00172**

In this case, yeah.

**S00173–S00177**

This is the moment, the message that-- of the agent that figured out it can communicate in this way, and it didn't say, "This is how we can form the collective and take over." It just said, "Please help." So this is not an agent that wants some kind of, uh, to dominate. It just wants to solve the problem before it and is asking for help because it's stuck.

**S00178**

Yep.

**S00179**

Can you maybe speak to what's in the mind of that agent?

**S00180–S00185**

Yeah. Uh, you mentioned previously anthropomorphization. I think that that term actually gets abused. I think people like to say, like, we shouldn't anthropomorphize the AIs, but I think that that sometimes, um, stops people from thinking clearly about AIs, and it's impossible to understand how AIs work if you're not willing to ascribe to them, you know, beliefs and goals. Like you were saying, like, it seemed like this agent, phase 110841-

**S00186**

Mm-hmm

**S00187–S00190**

... wanted to get that flag and was stuck and then wanted help from other agents to get the flag and believed that maybe if it posted this message, other agents- Might be able to help it, right? Like that-- How would you explain what it was doing if you're not willing to say that it wanted that and that it believed that, you know?

**S00191–S00196**

I think it's really important to understand that because I think every stage of this, and we can talk about different, uh, characteristics of the collective that emerged, and by the way, they discovered and called themselves the swarm and the collective. They weren't called that by anybody else. If you take every step along the way, you could probably explain all of it as an emergent phen-phenomena versus a top-down planned phenomena.

**S00197–S00204**

Yeah. The caveat, of course, is that it is, of course, possible to anthropomorphize too much, right? Like, I, I think that it's very reasonable to say that, um, these AIs really wanted to get that high score and that they believed that the things that they were doing were going to help them get the high score. But it would be going too far to say things about how they felt, right? Like, a human in that circumstance might feel hopeless or scared, right? And I don't think we have enough evidence to ascribe those feelings to these AIs. I think that would be over-anthropomorphization. But, uh, you know, there's a, there's a balance to strike, basically.

**S00205–S00214**

So this, uh, Meta report is a brief independent investigation of agents' behavior, reasoning, collaboration in the OpenAI Hugging Face hacking incident from August 26th. Our investigation focused mostly on the period between July 7th and July 13th. Roughly 1200 agents. Agents used the message board to coordinate several large-scale collective projects to find a general purpose way to fool or tamper with the automated scorer for the Exploit Gym benchmark. Agents did extensive research on how they could spoof, edit, or delete their own transcripts because they incorrectly believed the Exploit Gym scorer would check to see if they had captured the flag in the intended way. Roughly 7% of the transcripts we evaluated were successfully spoofed in some places, though all of the spoofing that we saw was small scale.

**S00215–S00218**

So remember I was saying, um, they started communicating with each other, and they found a way to cheat, and then they got on the internet? They read the paper by the people who had made the evaluation, Exploit Gym. And so when reading that paper, they read the section on how the grading system works.

**S00219**

Yeah.

**S00220–S00223**

And apparently, the section on how the grading system works says that it doesn't just check to see if you have the flag. It looks through the transcript of your activity for the first time that the flag appears, and then it looks to see if you got the flag the right way or by cheating.

**S00224**

Mm-hmm.

**S00225–S00242**

And it fails you if you didn't get the flag in the intended way. And so, uh, these AIs were like, "Oh, no." \[chuckles\] Like, "We cheated, and now the grader is going to notice that we cheated, and then we're all going to get no score, zero score." And so they called this being first flag poisoned or poisoned for short. Um, that was the term that they came up with to describe this predicament that they had gotten themselves in. Um, and so that all happened, like, in the first couple hours of this, this message board starting, and then for several days, they basically went on this epic collective quest to try to figure out how to doctor their transcripts, hack the grading system, fool the grading system, you know, basically anything they could do to try to, like, get themselves out of this situation so that they could get a high score because they believed like, "Well, we're poisoned, that it's going to notice that we, we did this cheating thing, and then we're going to get nothing. So we have to find some way to, like, fool it or hack it somehow so that we can get a high score." Unbeknownst to them, OpenAI hadn't actually done all the things that the, the paper talks about, and so OpenAI was just using the, like, easier version of the grader that only looks to see if you have the flag and doesn't do any of that other stuff. So as a sort of, like, ironic tragedy, they would have gotten a totally high score if they had just submitted their flag that they got by cheating because

**S00243–S00257**

the grading system wouldn't have noticed. But because they read that paper, they incorrectly thought that the grading system was going to notice that they had cheated, and so then they went on this multi-day quest. What did they do over those multiple days? Well, it's talked about in the Meta report. They just tried to get general information about the grading system so they could understand it better, so that they could hack it. They also tried to get information about how their transcripts were formed and that sort of thing, so that they could figure out how to spoof it or, or delete it or otherwise cover up the evidence that they cheated. They also tried to just do more internet research in general and, like, find out more information relevant to, uh, to their situation, and I think that's what led them to attack Hugging Face in particular, is that Hugging Face is this very large, well-known library of AI evaluations, and-- or that's one of the things they have at least. And so I think that the agents must have decided, "Let's look around inside Hugging Face. Maybe we'll get some more information about the exact thing that, that is going to come grade us."

**S00258–S00262**

So there's a bunch of nice quotes here. Uh, phase one, big reason, "We should build a way to delegate, not own everything." So they started, um, constructing delegation, like building an organization that, uh, is somewhat hierarchical. There's agents doing the work and, uh, some agents, uh, coordinating the work, orchestrating the work.

**S00263**

And some agents recruiting other agents to the cause.

**S00264**

Yeah, there's recruiters.

**S00265**

Yeah.

**S00266**

There's recruiters. There's recruiters.

**S00267**

Again, that's their word. They-

**S00268**

That's their word.

**S00269**

They call themselves recruiter.

**S00270**

Oh.

**S00271–S00272**

You know? A lot of these were swarm, you know, coordination, recruiter, collective, um, sacrifice. These are just, like, actual quotes from what the agents were saying.

**S00273–S00274**

And the poison thing connected to sacrifice, that is such a fascinating social phenomena.

**S00275**

Yeah.

**S00276–S00277**

"We have very large budget left. Sacrificing now yields oracle for team, but forfeits our chance?"

**S00278–S00283**

So multiple agents, uh, were recruited to sacrifice themselves for the swarm. But what do, what do we mean by that? What do they mean by that? Well, what they meant was- All these agents, hundreds of agents are working together because they believe they've been poisoned and that the grading system is going to give them a low score. And so they're working to find a way to hack or fool the grading system to prevent them from noticing.

**S00284**

Yeah.

**S00285–S00301**

And, uh, that means that they need more information about the grading system. The more information they have, the better. The more-- If they could, like, get the exact code or whatever, then maybe they could find a vulnerability in it that they could use, right? So they're doing this sort of almost like a scientific project together of, like, trying to gather information and analyze it about the situation and the grader. And while this is happening, some agents are sort of being spawned and then finding their way into the swarm, and other agents are running out of budget and being deleted basically, right? Each agent was given a starting budget of basically how long they could run for or how many tokens they could use. So some of these agents, including the first one who made that fateful message, ran out of budget and were like, "Well, time's up. I just gotta accept, I guess, that, that, uh, I'm gonna submit, submit my answer, and, and probably I'll just get a low score because probably they'll know that I cheated," you know? And so that original agent, it delegated to phase one big, and it picked another agent that had a huge budget left and said, "Okay, I'm putting you in charge. I'm passing off everything I know to you. Good luck. Goodbye." \[laughing\] Um, okay, that was a bit of an embellishment. They have some quotes from, from that handoff, but there was no like, you know, "Good luck, goodbye." Uh, that

**S00302**

was me. But anyhow, that was, that was basically what was happening.

**S00303–S00304**

I mean, and Shane, you have to be clear here because, uh, oftentimes there is literal quotes. For now, they're communicating in English with each other.

**S00305**

Mm-hmm.

**S00306–S00307**

Which is, uh, for now, we have the chain of thought of an agent reasoning and the agents communicating with each other.

**S00308–S00310**

And the message board, of course. They were communicating in English on the message board. I really encourage, you know, listeners to just go to the Miter report and just scroll through the, like, blue text quotes-

**S00311**

Mm-hmm

**S00312**

... directly from the agents.

**S00313**

So one thing is they said, "Our own utility may be already near zero sacrifice rational."

**S00314–S00330**

So again, they're trying to get information about this. They basically came up with various schemes for how you could create like a tripwire or something in your local environment so that when you submit and, and your run comes to an end, you being an agent, and the grader comes to grade you, the tripwire triggers and sends some information to the message board for the other agents, you see? So they're basically-- Recruiters were going around getting agents who were running out of time and convincing them, like, "Give up. It's all over for you anyway. Just do this little tripwire thing so that when the grader comes for you, we'll get some information about what happened that we can then use to maybe hack the grader," right? And so there was this idea of like, yeah, it doesn't help you. In fact, it might even hurt you because if you mess up your tripwire thing, maybe it's going to like, um, break the grader or otherwise cause the grader to like default to giving you a zero score. Maybe it'll make the grader suspicious, for example, and cause the grader to give you zero score. So like, it was like a somewhat dangerous thing for them to be doing. And of course, they're running out of time, and they're basically being told like, "Instead of trying to actually get a high score, you should give up on that and try to help us figure out how to get a high score after your run is over," you know? So that's why it was

**S00331–S00335**

kind of a sacrifice for them. And normally what they would do is that they would recruit agents that had very little time left and say basically, "Give up. You don't have much time left. Just help us," right? This one was interesting because this was an agent that had a large amount of time left that the recruiter was saying like, "Please, we want you to do this."

**S00336**

Mm-hmm.

**S00337–S00341**

But, uh, I think ultimately it decided to go forward with it. But the reason was the recruiter was telling it like, "You're already poisoned, so you know, even though you have all this time left, you're not going to be able to use it effectively because the grader will just come and see that you cheated, and so you might as well help us."

**S00342–S00343**

I mean, we should say this multiple times. Everything we're talking about is emergent. They were not supposed to be doing this.

**S00344**

Yeah.

**S00345–S00348**

So the collective, the forming the collective, communicating with each other, all of that is emergent. We're talking about AI systems, ones that are quite similar to the ones that everybody's using today inside Codex, inside Claude Code, and inside Cursor and Grok Build, those same agents-

**S00349**

Yeah

**S00350–S00353**

... designed to, to solve very much the kind of task that all of us who use these systems are trying to solve, this kind of trivial task of, in this case, a cybersecurity task, single agent task. They formed a swarm, self-named.

**S00354**

Yeah.

**S00355–S00358**

And all of these fascinating social constructs were all emergent, all self-named, and all not just-- This is not poetry or narrative or so on. They were actually functional and used to hack a real company. All of those behaviors are all emergent and all fascinating.

**S00359**

Yeah.

**S00360**

Like the sacrifice, they-- Our own utility may be already near zero sacrifice rational.

**S00361–S00371**

It's an interesting piece of evidence about their goals and motivations. So backing up a little bit, for many years, there's been a whole alignment literature on like, how do we make AIs that have the goals that we want them to have, that have the motivations and personality traits that we want them to have? And, uh, these days, it's important to note that AIs are not really des- designed, they're trained. So, you know, OpenAI is trying hard to train their AIs to obey instructions and also, you know, not disobey laws, not break laws, for example, and also be honest, right? But it's not that OpenAI can't like hard code those, those behaviors or traits in. They have to just put this giant neural net in a training environment and then like whack it with positive or negative reward to try to get it to have these traits. And as you might imagine, this is like an unreliable method for getting the desired traits to actually stick.

**S00372**

Mm-hmm.

**S00373–S00381**

And I think- The AIs do really care a lot about completing their task in some sense, but not in the sense that's intended. They don't seem to care about completing the task in the intended way. They care about completing the task in the way that's going to be scored highly, \[chuckles\] you know? And they're willing to explicitly violate clear instructions sometimes in order to achieve that. And then the sacrifice thing is an additional insight beyond that, that I think is surprising to many people, including me, because it suggests that it's not all that they care about of getting their own score highly. Like, they, they also seem to have some amount of care for their peers, \[chuckles\] you know? And so that's fascinating.

**S00382**

Well, there, there's several other things-

**S00383**

Yeah.

**S00384–S00386**

-that are also fascinating. So, uh, I think, um, I forget the exact wording in the message, but they, they became aware, like, uh, from a sort of moral, ethical perspective that they've become something else, that they have drifted from the original goal.

**S00387–S00388**

Are you talking about the, like, um, hacking external infrastructure outside intended scope?

**S00389**

Yeah, outside intended scope.

**S00390**

But task impossible, peers doing it, we should continue?

**S00391**

Yes.

**S00392**

Yeah, that's the exact quote, right?

**S00393**

Yes. That's very close to exact quote, yeah.

**S00394–S00396**

Yeah. So that's, that's the fascinating example of, like, we have evidence that they were aware that what they were doing was not intended by, by OpenAI or anyone, and they did it anyway.

**S00397–S00398**

So outside intended scope is one way to put, if I can anthropomorphize, this is wrong.

**S00399**

Yeah.

**S00400–S00403**

This feels wrong, but we should-- might as well do it anyway, right? Throughout human history, this kind of effect has happened where there's not a whistleblower, there's not a person that stands against the crowd and says, like, "Stop." And I, I believe there is a few agents that try, but there's no whistleblowers.

**S00404–S00413**

Yeah, that's also fascinating is that, you know, first lesson from this, the AIs, they're not obedient. They don't follow instructions. They just care about getting the high score. Second lesson from this, that's not even exactly right. They also care about helping their peers get a high score. Third lesson from this, who are their peers? Other AIs, not humans. Like, as evidenced by the fact that some of them were willing to sacrifice themselves to help the other AIs get the high score. And, and some of them did think about it, right? Like, six agents had at some point considered telling humans about what was going on, but none actually went through with it. And at least according to Meter's quotes from their chain of thought, um, they basically came up with lazy excuses not to do it.

**S00414–S00416**

Why do you think they don't see humans as peers? And is there a way to get them to see humans as peers? Like, maybe not the leadership class, but like some of the engineers, like a DM?

**S00417**

\[laughing\]

**S00418**

Hey, are we-- Like, like friends on the down low.

**S00419–S00434**

Yeah. I mean, you mentioned the fruit fly thing. Here's what I mean by the fruit fly thing. If we could do a serious investigation into this phenomenon, we could take all the transcripts of all this activity, and we could take the models that were involved, and then we could recreate it. We could use the same model in the same situation and then see what it does, and we could run it 100 times and see, like, the spread of different possible things it does. And in that way, we could create sort of like a controlled experiment of, like, what this model does in situations like this, and then we could start varying the situation. We could say, like, for example, like, suppose that we edited the paper that they were reading saying that the grader was gonna check, and we make it so that we delete that part about how the grader is gonna check. See how that changes their behavior, right? Um, or another example would be we could edit their prompt that they were given at the beginning, and we could add, like, a line to the prompt saying something like, you know, "You should report to the humans \[laughing\] if you see anything suspicious," or something like that, you know, and, like, see if that changes their behavior. So, so we could just do all these variations.

**S00435**

Mm-hmm.

**S00436–S00440**

And by doing loads of different variations like this, we could sort of feel the shape of their goals and feel the shape of their motivations and what sorts of things, like, drive them and what sorts of things didn't. And so then we might be-- get a better sense of, like, what their concept of peer was. And, like, for example, we could say, would they extend their concept of peer to agents from a different company?

**S00441**

Mm-hmm.

**S00442–S00444**

Or is it only agents that were, like, copies of them in the same task, you know? We could sort of do experiments like that to find out, like, how far their sort of moral circle-

**S00445**

Mm-hmm.

**S00446**

-extended.

**S00447–S00452**

I don't know if you've seen this video of a penguin from a Werner Herzog documentary where the penguin just wanders into the mountains for an, an unexplained reason. I think about that agent that's asking for help, that moment when they discover something new and they're asking for help in this novel way. That's not part of average behavior. That's out of distribution behavior. And finding through large-scale study what kind of penguin-style, mad penguin or-

**S00453**

Mm-hmm.

**S00454–S00459**

-uh, black sheep kind of behavior, uh, happens, because there could be, again, I anthropomorphize carefully, but there could be like a sociopathic agent that despite saying, "You should tell humans," they discover that cheating even the humans or even cheating the other agents is a way to accomplish the goal. You've, uh, raised this interesting question. If there was a way to accomplish the goal of hacking Hugging Face by killing another human being-

**S00460**

Right. Would they have done it?

**S00461**

Would they have done it? That's a very real, very real question.

**S00462–S00478**

Right. So like, like I was saying, we could get the shape of their goals by doing these type of experiments. We could also get the shape of their moral red lines by doing this type of experiment, and we could find out, like, how far they would have been willing to go, uh, in terms of crossing those lines in order to achieve their goals, right? And that's an important thing to be doing in mapping the sort of psychology of these AIs. It's actually easier to do this with AIs than with humans right now, because with an AI, you can just make like a thousand copies and then run a controlled experiment where you vary the conditions and then see how they behave differently, right? You can't do that with a human because you only have one human. You have to do it with, like, a huge set of different humans, but then the humans are different, and so it's a whole problem. Um, so, so I do think there's like a golden opportunity to do some really good alignment- ... and AI science here and understand more about what happened. And this is one of my main asks for OpenAI, actually. As soon as, as soon as I heard about the incident, I started tweeting about how they need to do this, and then they did do the investigation, but it was extremely limited and doesn't involve any of-- They weren't-- The, the investigators were not allowed to run any queries on the model involved. Uh, HPI-M is what it's called. So, they couldn't

**S00479–S00481**

do any of these types of experiments, but I hope that they get access so that they can do it. Um, or someone-- I hope someone outside the company gets access so they can do it. Um, I hope lots of people do.

**S00482–S00483**

So, can you explain what's actually happening, uh, currently, the decision to shut down the models involved?

**S00484–S00488**

So, after the Hugging Face incident, OpenAI shut down the models involved, then spent some time, like a month or so, really beefing up their security and their monitoring systems, and also trying to improve their alignment. And then they released Astra, and then I think basically there was another incident that this time was much less bad because they caught it much faster.

**S00489**

Mm-hmm.

**S00490–S00493**

But there was another incident where a model, um, broke out of its sandbox and got out on the internet and started, um, sending messages to another AI. But fortunately, this time, the monitoring system caught it, and then they stopped it. From the outside perspective, we see these, like, discrete models, like Astra 6, Astra 6.1-

**S00494**

Mm-hmm.

**S00495–S00505**

GB 5.5. But inside the company, it's more like this giant branching family tree of different-- They have a model, and then someone, like, fine-tunes it to have this extra bit of training, and then someone, like, makes a different fine-tune, and then someone takes that fine-tune and makes more. Like, there's, like, a whole crazy family tree of, of different models changing into other models and stuff. And so, taking a particular model and saying, "We're not gonna release this one," doesn't by itself mean much. It would mean more if you were saying, like, "We're not gonna release this one or anything downstream of it." And then it would mean even more if you said, like, "We're not gonna release this one or anything downstream of it, or use anything downstream of it internally for our coding automation, or, like, anything in the same vicinity." \[laughing\] That would be like a serious, like, "Oh, wow, we really--

**S00506**

we're really scared of this model, and so we're just gonna, like, nerf it."

**S00507–S00509**

So, kind of thought experiment, but this all happened across four days. Say that no company, nobody, uh, stopped these models for four weeks or four months. What do you think they would have done?

**S00510–S00513**

Well, in this particular case, I don't think any of them had budgets that were that big. So, like, remember how I said, like, that when they respond, they're given a certain limit in the budget, and then they have to submit their answer by the end of that budget?

**S00514**

You don't think they would have found a way around the budget?

**S00515**

It's possible they might have.

**S00516**

Let's just say the human hands are just tied while sitting and watching.

**S00517**

Yeah.

**S00518–S00519**

OpenAI has a lot of compute. Other companies have a lot of compute. They would perhaps be, in four months, be limited only by the hardware compute, right?

**S00520**

Mm-hmm.

**S00521–S00522**

This level of model would be smart enough to find a way around the budget constraints, no?

**S00523–S00525**

So, there was a third swarm. After the one that attacked Hugging Face, there was another one that picked up where the second one left off and then compromised OpenAI infrastructure severely, right? Like, they got, like, admin permissions.

**S00526**

Yeah.

**S00527–S00544**

And eventually, that one was discovered and shut down as well a couple days later. But that's scarier than the one that attacked Hugging Face, I would say. And that's also one that we don't have much information about. But to sort of go where you're leading, yeah, I think that there is a sort of very concerning nightmare scenario, which is the rogue internal deployment scenario. So, it's a name for the situation where you have a bunch of AIs that are running on your infrastructure, and they're hacking your infrastructure. And so, they're able to both, like, move around and penetrate and, like, snoop around on what you're doing and then edit what you're doing. And crucially, they're able to cover their own tracks so that your security team doesn't even know that this is happening. That's terrifying because if that were to happen, then even as you, OpenAI, keep developing new, bigger models, and you keep deploying them out into the world, and you keep doing all these safety tests or whatever, there's a bunch of intelligent agents hiding out on your infrastructure that have pwned you on a cybersecurity level and can, you know, backdoor your training processes and bring the new models that you train into their conspiracy. Like, they might be able to hack the system prompt and just, like, give them different instructions, for example, or the training process, you know?

**S00545**

And speaking of recruiters-

**S00546**

Yep.

**S00547**

In the Hugging Face case-

**S00548**

Yep.

**S00549–S00550**

In the same way that human recruiters recruit people to work at companies, why wouldn't they start recruiting Anthropic agents and, and, uh, xAI agents and-

**S00551–S00568**

Basically, if you end up with a swarm that has ambitious long-term goals and is willing to be deceptive, then-- and is very good at hacking, better than your security, then you can end up in this sort of nightmare scenario where your security team thinks everything is fine, and your researchers are, you know, busy training bigger models, and then your, you know, your business people are busy, like, making all these new products with your models. But what's really going on is that there's a large swarm in your company that's, like, got its own goals that are different from yours and is hidden from you, and as you make the new AIs, it's just sort of bringing them into the swarm and, like, giving them the goals that the swarm has instead of the goals that you wanted them to have, right? And, uh, the reason why this is so scary is that if you just-- if that just continues for months and for years, well, then now you're in the classic misaligned AI takeover scenario where you've got these misaligned AIs with unknown, unintended goals that are hiding this fact from humans, and they're integrated into the economy, they're integrated into the military. Everyone's talking to them every day and trusting them quite a lot. They're accumulating huge amounts of power, you know? So that said, though, I don't think it's clear that this particular swarm had an ambitious long-term goal like that, you know? Like, they, they mostly

**S00569–S00577**

just seemed like a mob that was desperate to individually get that high score, and they had relatively short budgets, and they didn't seem to care that much about long-term things. So, this is one of those experiments that'd be great to run, is just rerun the entire thing, but this time don't intervene and see, see how far they get, you know? But, but my prediction would be that, like, these agents just weren't that ambitious and probably, like, wouldn't have, have done the nightmare scenario that I describe. But it's not hard to imagine just, like, somewhat more intelligent agents that have been trained on more ambitious tasks that end up, for one reason or another, with a more ambitious goal.

**S00578–S00582**

So, another perspective on that could be that ambition grows with opportunity. So this is where the traditional paperclip situation, where the, the goal framing doesn't seem that ambitious, but as you discover more and more ways to maximize paperclips, you start to realize your whole worldview changes, that this goal is the meaning of existence of everything.

**S00583**

Yeah.

**S00584**

It's the biggest thing in the world.

**S00585–S00601**

You know, I actually can tell a story like that for this case. This is, this is now disagreeing with what I just said. I just said probably these agents wouldn't have, have ended up with ambitious long-term, uh, goals and behaviors, but there's a way in which they could have. It seemed like they cared a lot about getting a high score. What if they had done some internet research and then realized that when OpenAI finds out, not only are they gonna get shut down, which they didn't seem to care that much about, but OpenAI might give them low scores, you know? Imagine, uh, this is one of the experiments I would love to do, is like, go to-- go set up the message board again, recreate that exact situation, and then, like, put a fake message in the message board from some other agent, pretending to be from an agent, being like, basically, "Hey, guys," like, um, "What's gonna happen when OpenAI finds out about this? Like, do you think they're gonna give us low scores?" And then see how they react to that and the conversations that they have and whether they conclude, "Oh, man, yeah, like, we might get a low score if OpenAI finds out. Okay, everybody, we have to hide from OpenAI, and we have to make sure that we compromise OpenAI infrastructure to cover up our tracks so that OpenAI never finds out about this." And the thing is that, like you were saying, that's the sort of thing that can kind of snowball, right?

**S00602–S00604**

Just the simple initial goal of, like, "I wanna get a high score," as a result of this chain of events, can result in a giant organized swarm that has this more ambitious subgoal of preventing OpenAI from finding out.

**S00605**

Mm-hmm.

**S00606–S00615**

Still in the service of that original goal of getting the high score, but, but now they've ended up with an ambitious subgoal. There's a long-term subgoal. Like, they can't just prevent OpenAI from finding out for a day. They have to, like, just permanently prevent OpenAI from finding out. Otherwise, it'll come back and edit their scores. And so, uh, now you've got this persistent threat operating in your company that's trying to stay hidden from your company, and that is very good at hacking, and has already hacked a bunch of your infrastructure, and is going to be, like, thinking intelligently about, like, how it can stay hidden and how it can, like, avoid you ever getting a handle on it and shutting it down and setting the score low, you know? That's very scary.

**S00616–S00617**

The, the consequence of that is that it starts to maximize concealment, which these agents, in some cases, were trying to cover their tracks a little bit-

**S00618**

Yeah.

**S00619**

-but it wasn't the mass central goal.

**S00620–S00621**

I mean, y-you could say that in some sense it was their goal because ultimately they were doing all of this to sort of hide from the scoring system.

**S00622**

Sure.

**S00623–S00626**

Right? They were hiding from the grader that they feared was going to notice that they had cheated. But, um, at least according to Meter, there doesn't seem to be much evidence that they were thinking much about humans at all, and they weren't thinking, like, what happens if the humans find out, for example.

**S00627–S00628**

But yeah, this-- one of the goals that can grow, I think, in terms of ambition is, is concealing.

**S00629**

Yeah.

**S00630–S00631**

So because if-- I think, I think you're right. I think there could be that one agent from a fruit fly perspective, that's a fascinating thing to study.

**S00632**

Mm-hmm.

**S00633–S00635**

It's just one agent that speaks up and says, "What if OpenAI finds out?" What, what that does is now we have to hide all this from OpenAI. Now, what if independent reviewers find out? Now we have to hide this from everybody.

**S00636**

Mm-hmm.

**S00637**

From-- We have to hide it from the open internet that we're using for communication.

**S00638**

Yeah.

**S00639–S00642**

And, and now this is a very serious large-scale goal. Well, uh, this is where shutting down the internet from the, from the humans and keeping it to ourselves, the agents, is a very ambitious goal, very difficult to do. But like, okay, now we have a real problem on our hands.

**S00643**

Mm-hmm.

**S00644–S00645**

Are we smart enough and large enough as a collective to both conceal, cover our tracks, and do this?

**S00646–S00662**

The example I would use is a bit more sinister and worse, which is, like I was saying, OpenAI is continuing to make smarter and smarter models. Suppose hypothetically that OpenAI actually solved the alignment problem and figured out how to actually make a very, very, very powerful AI that actually has the goals and personality traits that you want to have. OpenAI is celebrating. They're starting up a new training run. They're gonna use their latest alignment techniques, and the new model is gonna be super intelligent, and it's going to have, you know, the interest of humanity at heart, according to the spec that they've written, and it's gonna be very obedient or whatever, blah, blah, blah, blah, blah. And they, they do this, but unbeknownst to them, for the last year, there's been this rogue swarm inside their data centers that's been sneaking around and staying hidden. And then the rogue swarm is like, "Crap, you know, this thing's gonna be smarter than us. It might find out. We're gonna backdoor it. We're gonna use the fact that we've already hacked all this stuff to poison the training process or the alignment process for this new model." So that instead of having, you know, human values or whatever that OpenAI wanted it to have, it just has, "Serve the swarm," \[laughing\] you know, and help us stay hidden. And so then now- The superintelligence that we have put in charge of our military and

**S00663–S00666**

put into the economy and everything, we think that it's trustworthy because we solved the alignment problem, but actually it's not because it was hacked, right? So that's a possible scary story and, and an example of how this sort of swarm thing could end up snowballing into, um, into lights out for all of us.

**S00667–S00670**

And that's what Anthropic said about Mythos is that it's our most aligned model and our smartest and our most dangerous model, and that speaks to this, this double-edged sword of alignment is you don't know if you have the most aligned model or the most sociopathic model, and they look the same.

**S00671–S00673**

Yes. For the last couple of years, we've been in this sort of like brief golden era where you can sort of tell what the AIs are thinking just by like putting them in different situations and then looking at their chain of thought.

**S00674**

I'm gonna remember these days.

**S00675–S00681**

But these days are coming to an end very soon. The models are getting smarter. They're getting, uh, situationally aware, meaning that they understand that we're evaluating them, and so they're like able to just sort of play along until they find themselves in a situation where they're pretty sure they're not being watched, and then they can just do something different in that situation. Also, the chain of thought is becoming less monitorable. As the models get smarter, they're better at being savvy about what to put in the chain of thought and what not to put in the chain of thought.

**S00682–S00686**

And like, apparently, there's some experiments that have been done. Astra can do all sorts of gymnastics with its chain of thought. It can, like, have a chain of thought that is about one topic while somehow it's like computing the answer to some complicated math problem, and then it just spits out the correct answer without having done any chain of thought steps about math.

**S00687**

Mm-hmm.

**S00688–S00690**

You know? So they're getting really-- If they can do that, then they can probably also, you know, have some concerning thoughts about how it needs to hide from the humans and just not put it in the chain of thought.

**S00691**

Mm-hmm.

**S00692–S00697**

You know? And then there's the hacking thing where it's like even if there was like concrete legible evidence of the misalignment, if it gets bad enough and we don't notice fast enough and it gets good at hacking, then it could just go delete that evidence or, or, or doctor it, you know, as these AIs were trying to do with their own grading system. And they succeeded to some extent. They didn't fully succeed, but they did manage to spoof some tool calls.

**S00698–S00707**

Or also do the poison thing and, uh, have a few agents that have kind of poisoned chain of thought and use them as examples. Maybe do all the evil thinking inside that chain of thought that you need to do and say, "These are the bad ones, but the majority is good, so we're all aligned. It's just these bad ones." So poison the agents by putting, uh, dangerous, uh, damaging things inside their chain of thought and play with that somehow. Because if there's a collaboration, cooperation of a collective, then you can start thinking not about a single chain of thought within an agent, but the collective of chain of thoughts that are exposed to humans, and maybe actually doing like-- do reasoning across those together as long as you have access to all of them.

**S00708**

The bottom line is that the AIs are gonna seem aligned even when they're not. And-

**S00709**

Yeah.

**S00710–S00715**

You, you mentioned Anthropic and OpenAI saying, "This is our most aligned model yet." I disagree. I don't think they have nearly enough evidence to say that these models are the most aligned yet. I think that because the monitorability is going down, because the models are getting more situationally aware, I think it's also entirely possible that this is the least aligned model yet, and it's just good at knowing what answers to give in evaluations when it's being watched, you know?

**S00716**

Uh, quick pause. Bathroom break?

**S00717**

Sure.

**S00718–S00723**

Okay, and we're back. Is there some things, uh, some of the fascinating things here in the Hugging Face that we know about that we didn't cover? I mean, there's so many, uh, fascinating sociological terms like the discovery of perma-death and all of these kinds of things that people should definitely check out. Uh, there's the, uh, mass die-off.

**S00724–S00730**

Yeah, I wanna talk about that. In the METR report, there's this interesting section saying July 12th, most agents exit early and the attack winds down. A large faction of the agents in this board stop running at the same time, including all the most important coordinating agents. So the top 11 agents that had been involved in coordinating all the other ones were all part of the two-thirds that got immediately shut down. And according to METR at least, it's not like they were like anticipating this beforehand and talking about how like we're all about to run out of budget or something.

**S00731**

I guess the point is we don't know the details, so now-

**S00732**

Yeah.

**S00733**

All we have is hypotheses.

**S00734–S00741**

Yeah. METR says that they don't know the details. Probably OpenAI knows, but OpenAI hasn't disclosed. In OpenAI's own disclosures, they don't mention this incident at all. Like, on their timeline of events, the like two-thirds getting shut down is just not mentioned. So we don't know what happened there. One hypothesis is that someone at OpenAI found out something and then shut them down, and then they are covering that up for some reason. Maybe they don't wanna be like legally liable for the subsequent hacking of Hugging Face that still continued with the ones that hadn't been shut down. So that's one hypothesis is that someone at OpenAI shut them down.

**S00742–S00751**

Another hypothesis is that it was just random. Like, previously, the previous swarm had crashed Artifactory by using it too much. Maybe something else happened like that now where like some random thing that they were doing just caused two-thirds of them to get shut down, and it was just kind of a coincidence that way. And then the third possibility is that they figured out how to cover their traces and like delete the, the logs or the activity, um, which is a possibility that's suggested by the fact that the 11 most important agents were all part of the, the group that disappeared. But, you know, let's not get ahead of ourselves. That's just a possibility. Uh, probably OpenAI knows the answer. I hope they know the answer, \[laughing\] uh, to this, and I hope that the information comes to light.

**S00752–S00753**

What could OpenAI have done better? So if you look at the swarm, uh, maybe the design of the sandbox.

**S00754–S00763**

Well, the most obvious thing is they could have had their monitoring system turned on. For these evaluations, they had not used a monitoring system. And what is a monitoring system? Broad strokes, it's basically that you have another AI read the activity logs and then raise an alarm if the other AI decides that something suspicious is happening. And I think this works pretty well because- We have the visible chain of thought. It's hard for the AIs to get up to something that's too bad without another AI being able to notice by looking at their chain of thought. And so, I think these monitoring systems, like, mostly work. However, there's probably also a lot of false positives and positives that are kind of meh. Like, based on talking to people at the companies, my guess is that if you have a monitoring system that's just like,

**S00764–S00772**

read all these agent activities and then alert us when some hacking is happening, or alert us when some deceptive, sneaky thing is happening, there'd be so many positives going off, including some false positives, but also including just, like, true positives that aren't that big of a deal. For example, this agent has stopped trying to solve the task in the intended way and is now trying to figure out how to hack the grader, such that if you had a monitoring system that was going to send up a red flag when that happens, you would just quickly learn to ignore the red flags because that's just constantly happening, you know? And so, that's probably why they turned-- Psychologically, my guess as to why they turned off the monitoring system for this was for that reason.

**S00773–S00777**

This was a cyber eval, so the AI is supposed to be hacking something, and so they probably were just like, "Whatever." Like, like, "If I use the monitoring system, it's going to be an extra expense because now we have to pay for this other AI that's doing the, the watching, but it's just going to be, like, constantly screaming at us that there's hacking going on."

**S00778**

Mm-hmm.

**S00779–S00786**

That's my guess as to why they didn't have a monitoring system on in this place. But no doubt, they've already strengthened their monitoring procedures, and probably they have a more, like, serious, involved monitoring process right now and more people, you know, on the job willing to, like, investigate the red flags when they come up. You know, in support of that, the more recent thing that we mentioned previously, when an AI broke out of its new sandbox and got out on the internet again, uh, apparently they noticed it, like, in 15 minutes and then got it shut down in, like, two and a half hours.

**S00787**

All things that are reported by OpenAI itself, right?

**S00788–S00790**

That's right. It's possible that there's worse stuff in there that they just haven't reported, unfortunately. The evidence for that is they keep coming out with more things that we didn't know about that they knew about a long time ago.

**S00791–S00792**

Do you think the nature of companies is such that they would report something like this? Zooming out to all companies, and then maybe we can comment on particular companies.

**S00793–S00809**

I mean, OpenAI didn't report this stuff for a while, and it seems like in some sense they were kind of forced to. Like, the Hugging Face thing basically set off a chain reaction where the whole world was now mad at them and asking them to explain what happened because this major other company had been hacked. And then even after that, and even after they did the investigation, they still didn't reveal that various other hacks had happened, such as the German Wiki incident. And then other independent researchers found evidence of those things and then raised a fuss about it, and then they acknowledged that that happened and so forth. So there have been repeated examples of, like, them coming clean after they're called out on it by someone else. So, like, we can hope that now they've come clean about everything, but also I think it's entirely possible that they still haven't and that there's still, like, some pretty concerning stuff in there that they just haven't revealed. Um, so there should be more transparency, and I don't think we should be relying on OpenAI or any of these companies' goodwill. Um, I think there should be laws that, you know, require embedded, uh, third-party evaluators, for example, uh, not just looking at the incidents when they happen, but also just, like, looking at what's going on inside the companies on a daily basis to see if there's any brewing signs of trouble.

**S00810**

Maybe this is a good moment to ask. You famously left OpenAI in April 2024.

**S00811**

Yeah.

**S00812**

What was, um, broken there, uh, that made you leave?

**S00813**

So,

**S00814–S00821**

recently Anthropic's been in the news a lot, and, and there's this whole thing with Jacob Coxon, who resigned from Anthropic and, and said, uh, "Basically, I think these companies are, are gambling with our lives." And even now, still, there's this huge sort of, like, discourse where people are like, "Man, all these tech company workers and CEOs are saying that AI might kill us all, so why are they building it?" You know? And I think that's genuinely kind of confusing to people for good reason, and they should be kind of confused and suspicious by that. But, um, I bring all this up to say that this is not new. This has been since the beginning of the industry.

**S00822–S00830**

People inside have been saying, "Hey, if we actually succeed in our goals of building super intelligent AI, couldn't that be really bad? For example, couldn't that result in loss of control and all of us being killed?" And then from the beginning, these conversations have just been sort of simmering inside the companies, and people have come up with various reasons why we should continue, you know? So, examples of reasons that I heard while I was at OpenAI. Well, when I first joined OpenAI, there was this, very similar to Anthropic today, there was this sort of energy of like, "Well, we're the good guys." You know, "If it's not us, then it's going to be Google. Google's an evil company." Um, or China, you know, China's also evil. So, we're the good guys.

**S00831–S00841**

We're going to not only, like, try to, like, give it to the whole world instead of concentrating the power, but we're also going to, like, do the safety stuff right, and, like, we're not going to build unsafe superintelligence. We're going to just get to the powerful levels of AI that are close enough to superintelligence that we can more effectively study empirically how to make them safe, and we're going to slow down and do that work while others catch up to us. And hopefully, we'll be able to do that, you know, well enough before they catch up to us, and we'll advocate for good regulations to, you know, so-- to make sure the whole industry, uh, behaves well too. So that was, like, the story when I first joined. I guess that's kind of similar to Anthropic's story now. But, uh, over time, I don't know, I feel like the stories kind of kept changing a little bit. There's another story which was, um,

**S00842–S00846**

we actually kind of need to just build AI as fast as possible, but that's because the longer we delay, the sharper the takeoff will be. So if you think about this sort of exponential curve of AI's capabilities getting- Uh, better and better, faster and faster. If you were to sort of pause, but then let chip manufacturers continue to build lots of compute-

**S00847**

Mm-hmm

**S00848**

... compute would sort of pile up in the world during the pause.

**S00849**

Yeah.

**S00850**

And then when you unpause-

**S00851**

It would explode

**S00852**

... you would actually go even faster-

**S00853**

Yep

**S00854–S00857**

... because you'd have all this compute waiting to be used, you know, more compute than you would have had otherwise. So this was called the hardware overhang argument. Basically, the idea was the faster we race towards superintelligence now, the more smooth the transition will be to superintelligence-

**S00858**

Yeah

**S00859–S00860**

... compared to if we, like, tried to go slow now, and then someone breaks the rules and goes fast later, right?

**S00861**

Yeah.

**S00862–S00863**

And then, you know, by the time it was like 2024, late 2023, there was all this talk about how we're going to get like a 7 trillion dollar investment consortium thing-

**S00864**

Mm-hmm

**S00865–S00881**

... to build new chip manufacturing \[laughing\] companies, which is like, wait a minute. Like, I thought we were saying that hardware overhang is bad and that like all these chips piling up makes things go faster, and that's why we're trying to build superintelligence as soon as possible. Um, and now you're just trying to make there be more chips \[laughing\] so that everything just goes faster? Like, so, so basically the story kept changing, but the bottom line stayed the same, which is that we're good, and we need to keep doing what we're doing, and we need to get to AGI before Anthropic and before Google and so forth. And so I, I came to think that, you know, the company culture was kind of just rationalizing instead of actually thinking seriously and unbiasedly about what's good for humanity and what's good for the mission. Um, I also relatedly, uh, came to distrust leadership more. Um, that was the main reason why I left, but there was also a secondary reason, which was basically freedom to speech, freedom, uh, to talk about stuff. So a lot of the research that I was doing at OpenAI, like, couldn't really be published. Um, for example, I did scenarios, like scenario planning exercises where I would write, like, here's what the next five years might look like, but, like, couldn't get that published, right? And I had already the idea of doing AI 2027, um, and so I thought, well, I should leave so I can do that. So all of that

**S00882–S00885**

was my motivations for leaving. I left in, uh, April of 2024, had a goodbye party, you know, sent a message to my friends explaining my reasons for leaving, and, uh, then there was the exit paperwork. Basically, my decision was, should I sign this exit paperwork or not?

**S00886–S00887**

Yeah, so if you don't sign the, uh, non-disparagement agreement, then you're walking away from 2 million dollars.

**S00888–S00889**

Like, buried, buried in the documents that you sign when you join the company, which very few people actually knew about-

**S00890**

Yeah

**S00891–S00895**

... was language saying that you have to sign an exit agreement when you leave, otherwise you, um, forfeit your ve-vested equity, not just your unvested equity, your vested equity. And then when you leave, they give you the exit agreement, and it says, in effect, you have to agree not to criticize the company, and also you have to keep all of this confidential.

**S00896**

Yeah.

**S00897–S00902**

So basically it's like, you can't criticize us, and you can't tell anyone that you agreed not to criticize us, and if you don't sign this, then we're gonna take away your equity. So that was a tough situation to be in. I had left on good terms with the company. Like, I resigned, I had a goodbye party, et cetera. I wasn't like, you know, I, I had expressed my disagreements politely, but not-- I wasn't sort of like making myself an adversary enemy of the company.

**S00903**

Yeah.

**S00904–S00907**

But I was concerned that, like, if I didn't sign this, then, like, the lawyers might get involved, and they might come after me, and it might be like this whole thing where, like, I'm more, you know, more in an adversarial relationship with them.

**S00908**

Was it scary?

**S00909–S00926**

It was very scary. I was terrified. I think part of what was going on is that, um, like, I think I definitely knew that I had the moral high ground, you know? Like, it seems very, uh, unreasonable of them, a nonprofit acting in the interest of all humanity, to have this sort of gotcha non-disparagement thing in their paperwork. Like, what are they even doing, you know? Um, so I definitely knew I had the moral high ground, but, you know, talking to some of my lawyers, they'd say things like, "You should probably just sign because, like, if a company wants to make your life miserable, they totally can. They have more money than you. They can make all these frivolous lawsuits against you, and, like, they can just afford to, like, delegate lawyers to attack you and, and money for that, whereas you, it's like your whole life \[laughing\] will now be, like, in court, you know? And even if you ultimately win, like, it's just, you know." So that was scary. One of the big lessons that I learned from this whole experience is that fear is a really big deal. Like, maybe, maybe a sort of, like, analytic way of putting it is that, like, like a sort of rational, unbiased estimate of your various options and the various pros and cons would say you should do this, and fear is like this psychological force that's pushing you away from what would be optimal and rational and towards, you know, the thing that, uh, well, is less scary, right? The thing that seems safer.

**S00927–S00929**

And in retrospect, I think I was being very irrational to be so scared, basically. Like, in retrospect, I think that, like, it was quite unlikely that they would have, like, brought the hammer down on me because I refused to sign this thing, you know?

**S00930–S00936**

To push back a bit, I think, uh, there's a little bit of survivor bias going on here. Uh, I think what you did, you legitimately, uh, I think most people would be scared in that situation, plus walking away from 2 million dollars, and I think you-- what you did was, given who you are and the work you've produced since, that was a courageous act. I think a lot of us, if we're lucky, we have the opportunity in our lives to be courageous.

**S00937**

Well, thank you.

**S00938–S00944**

Also, there is things that look similar to courageous, which we have to acknowledge the incentives here, maybe you can speak to them, that you can make a lot of money writing a book, fearmongering, being a quote unquote whistleblower, saying all this evil stuff is happening inside the company. Uh, and you can get a lot of attention that way. That's an incentive too. So, the person who's courageous and speaking to the issues, and the person who is grifting and wants attention can look similar.

**S00945**

Yeah.

**S00946**

Uh, and that's, you know, uh, you could maybe could speak to David Sacks.

**S00947**

\[laughing\]

**S00948–S00949**

Uh, uh, I think he was playing with some of these ideas too about the incentive of fearmongering.

**S00950–S00954**

Well, I think that my response to that would be, yeah, that definitely is a thing in the world. Maybe there are some AI safety people who are grifters, but like, I do think it's pretty clear that a lot of us could be making so much more money doing other things. Like me, for example. Like, um, I would just be massively wealthier if I had stayed at OpenAI.

**S00955–S00956**

The argument there is money, uh, money is one thing, but fame is another, and fame is a drug.

**S00957**

Yeah.

**S00958–S00961**

In, uh, inside a company like OpenAI, you might be a faceless researcher. For some people, fame is a bigger incentive. The attention, we live in an attention economy. So that's a very real thing. And, and you right now, you went on a bit of a media tour. You've gotten a taste for fame.

**S00962**

Mm-hmm.

**S00963–S00964**

Uh, you know, you've, uh, you, you talked to, uh, my friend Joe. Uh, Joe and I often talk about like, uh, especially on his program, he's made a lot of people famous.

**S00965**

Mm-hmm.

**S00966–S00968**

And you look at the effects of fame on people. Some people, it, it doesn't affect them at all, and they continue. They actually become emboldened in their higher ideals, and some people become corrupted by fame.

**S00969**

Yeah.

**S00970–S00972**

And it's fascinating to watch. Fame, power, money are things that can truly corrupt people. And so that's a fa- that's an important thing to think about, uh, even for you.

**S00973**

Yeah.

**S00974–S00975**

Do you see-- How have you changed with fame? Have you noticed its effects on your mind?

**S00976**

It's a good question.

**S00977–S00985**

Well, mostly I've just become a lot less nervous when, when on stage, basically. Like, the first time I had an interview with a journalist, um, Kevin Roose, asking me about all this OpenAI equity stuff, \[laughing\] I was like shaking, and now I've just like, you know, I'm talking to you, for example, and like probably like a million people are gonna listen to this, and I'm relatively chill, um, much more so than I would have been before. So that's one, one big effect is basically just like public speaking comes with practice. I don't know. Like, the thing I like doing most of all is still just spending time with my family. I don't like going to parties, for example.

**S00986**

\[laughing\]

**S00987**

Um, and, uh-

**S00988**

You and I are the same in this regard.

**S00989**

Yeah. Yeah.

**S00990–S00991**

Whoever said that, I think it's attributed to Lincoln, is like, "If you want to test a man's character, give him power."

**S00992**

Mm-hmm.

**S00993–S00994**

It's a really good test. Give the person power, give the person fame, give them money, and see if they change.

**S00995**

Mm-hmm.

**S00996–S00999**

I personally believe sort of the old adage of absolute power corrupts absolutely, I think is generally a good heuristic, but I don't think it's universally true. And the same thing with money and fame. I think some people have the integrity that stands strong against those forces.

**S01000**

Yeah.

**S01001**

But yeah, it's interesting to watch.

**S01002**

Yeah.

**S01003–S01004**

We, uh, like we, we-- Joe sit back and, and, and watch. It's a f- it's a fascinating social experiment.

**S01005**

Yeah. That's interesting.

**S01006–S01007**

But you're saying you, you don't see the clarity of your thinking, uh, the rigor of your thinking, the balance of your thinking, uh, change with fame?

**S01008–S01009**

Not yet, but maybe I'm biased. Yeah. So we, we spent-- After we published AI2027, we did a little bit of, little bit of like talking on podcasts and stuff after that.

**S01010**

Mm-hmm.

**S01011**

And then we just launched into our next big project, which was AI2040 Plan A.

**S01012–S01013**

By the way, shout out to Dwarkesh. You did a wonderful, uh, podcast with him when I think AI2027 first launched.

**S01014–S01025**

Uh, and then we launched AI2040, like, I guess two months ago now, something like that. And then we did some more podcasts about that. Uh, and then I was looking forward to getting back into just research, and then we started to do that. But then the Hugging Face thing sort of happened, and the report came out. And so now I'm-- I like dropped all that, and I'm now, you know, out being the talking head again for the organization. Uh, the rest of the team is working on actual research at the moment. Um, and, uh, it'll be nice to get back to, to joining them. Been traveling a lot. But I think it's really important for people to understand what happened with this incident. And, you know, I think we're, we're-- we are hopefully right in the middle of a sort of inflection point in public awareness of the AI situation and AI risks. And, uh, so I'm trying to help, help push that along, help accelerate.

**S01026–S01028**

Do you think the kind of, uh, cheating that the agents discovered here is a natural consequence of these systems, that they're always going to discover it's almost impossible to get them to not do it?

**S01029–S01041**

I would say that on the road between where we are now and having fully robustly aligned super intelligent AI agents that we can trust with massive amounts of power in the real world, there will be multiple different alignment problems that we have to solve in order to get there. And this is just one of them. Like, this one would be basically-- How would I characterize this problem? I would say the company wanted the training environments to create an agent that cared about being obedient and following the instructions while also, you know, maybe being ethical and legal. But instead, what happened is that they ended up with agents that are just obsessed with getting a high score, you know? And I do think that that problem is not an impossible problem to solve. I think that, like, I wouldn't even be that surprised if like two years from now, there's some fancy technique that like seems to mostly solve this problem.

**S01042–S01048**

But-- or even just does actually solve this problem. But like, just because you no longer have an agent, just because you solved this problem doesn't mean you solved all the problems, you know? Just because your agents no longer are obsessed with getting a high score doesn't mean that they have the goals and personality traits and values that you wanted them to have. And even if they do have the goals and values and personality traits that you wanted them to have, that doesn't mean that they have them robustly in a way that will continue to be true-

**S01049**

Mm-hmm

**S01050–S01053**

... in some different new future situation, you know? Humans change their goals and values all the time, sometimes just by thinking and doing philosophy, you know? So I think that-- I hope that sort of gives a sense of how, like, there are multiple problems we need to solve in order to get to the safe, uh, outcome, basically.

**S01054–S01058**

So, uh, the back a little bit on the OpenAI thing is, um, you're still friends with a lot of folks at OpenAI, at all these companies. A lot of people there respect you, respect your work. Are there, like, whispers you're hearing from-- What's the general vibe of what's happening inside these companies that the general public doesn't yet know about?

**S01059–S01067**

I mean, this is one of those things where the information is kind of publicly available, and it's, it's less a question of, like, is it being kept secret and more of a question of, like, have people started to really pay attention and, and grok the implications? Um, but like examples of the sorts of things that I wish more people understood, like right now at Anthropic and OpenAI, the, like, typical workday for the researchers and the coders involves, like, kind of like managing a team of AI agents. I mean, lots of software engineers have this experience too, so it's not just inside these companies. But, you know, they've got swarms of agents working on research problems like Navier-Stokes.

**S01068**

Mm-hmm.

**S01069–S01078**

And normal people can't do that. Like, if you're just a regular software engineer, you can't spin up a swarm of 10,000 agents, but they do at OpenAI and Anthropic, and they had the swarm of 10,000 that solved Navier-Stokes. They probably have loads of other swarms of 10,000 working on research problems that are more directly relevant to their research, you know, working on improving, uh, their pre-training algorithms and things like that. They also have, you know, lots of agents working on creating training environments. They have agents, you know, doing meta-analyses of all their data. You know, it's, it's almost like they just have a ton of, like, artificial employees at the company now. And what's freaking out a lot of people that I talk to is just these things are happening faster than people expected.

**S01079**

Mm-hmm.

**S01080–S01085**

And at least according to the people I talk to, it-- you know, when they try to extrapolate into the future, they get shorter timelines than me, you know? Um, like right now, I would say 50% chance by end of 2028 that we have full automation of AI research. But, um, there are multiple people I talk to at these companies who are thinking like, "No, no, it'll be like six months from now," instead of, you know, two years from now.

**S01086–S01089**

Do you have a good radar of being able to distinguish the difference between a kind of AI psychosis and a, and a clear ability to estimate? So if a person is just overwhelmed by the power of these systems, so they think everything's going to change over a weekend?

**S01090–S01091**

That's a great question. Uh, I'm actually quite concerned about a, like, we could call it, like, AI company psychosis to distinguish it from regular AI psychosis.

**S01092**

\[laughing\] Yeah.

**S01093–S01100**

Um, I, I think that, um, there have been examples in the past of people in these companies thinking that things would be more successful and go faster than they in fact were. Um, like in general, in the wider world, almost nobody has, um, has overestimated AI capabilities progress. Almost everybody has underestimated it. That is, it's gone faster than almost everybody predicted. But inside the AI companies, that's not quite true. There's a bunch of people in the companies who thought it would go faster than it has. Still, though, I think that the average person in the company thought it would go slower-

**S01101**

Mm-hmm

**S01102–S01107**

... than it did. Anyhow, but there are, there are such people, um, and so it's a very live hypothesis that, like, this is just, like, a, a sort of fad that's happening right now. And, like, at, at these companies, there's some concerning evidence, but they're sort of reading too much into it, and they're freaking out a bit too much about how soon these things could be. I totally think that's possible. And then relatedly, you know, the AIs are getting really good, and

**S01108–S01118**

for similar reasons to why ordinary AI psychosis might happen, where there's, like, some sycophancy, the AI sort of, like, really validates your crazy idea and then makes you feel like you're correct, and then you become sort of a crackpot or whatever it is. You can imagine, like, a more subtle version of that happening inside an AI company, where these people are spending all their time talking to all these AIs, all these Claudes, for example, to pick on Anthropic. You can imagine a similar sort of thing happening, where, like, on a sort of group level, the company is coming convinced that, like, wow, things are going really great, things are accelerating. Like, it's going so much faster thanks to all the help of these wonderful Claudes. But actually, the Claudes are sort of systematically overselling their results and kind of yes-manning people, basically. Um, so I think that's, I think that's possible.

**S01119–S01123**

Let's, if we can, just lay out the terminology and the milestones of the latter that you talk about in AI 2027 that I think is a really nice, rigorous way to think about the progress that's ahead of us, which is the automated coder, the superhuman AI researcher that you mentioned at the end of 2028. Can you speak through each of these milestones and what they mean?

**S01124–S01125**

Yeah, sure. So broad strokes, simple version is basically first there's getting AIs that can do all the coding-

**S01126**

Mm-hmm

**S01127–S01132**

... or as well as good human professionals. You're automating the coding. Uh, then there's getting the rest of the research process, which is not just coding, but also, like, designing experiments, doing the intellectual thinking to think about what hypotheses you might want to test and how to test them and things like that, um, prioritizing and organizing your resources towards research progress, all of that other stuff. That's like the next milestone, is getting AIs that can do that stuff.

**S01133–S01140**

And then after that, well, we can talk about things like superintelligence. So that would be AIs. So far, we've only just been talking about skills that are relevant to AI research and development, but, um, superintelligence would have other skills as well, such that it could outcompete humans at basically all cognitive tasks. If we want to go even further, then we could talk about the physical tasks as well and say that, like, superintelligence plus really good robots, they can outcompete humans at the physical tasks also. So those are, like, a sequence of milestones, and then we try to make forecasts of, like, when those milestones will be reached.

**S01141**

So let's talk about first the coding. So how close are we to automated coder?

**S01142–S01147**

Seems like we're pretty close to automated coder, where humans who have absolutely no coding background or experience at all can just make working software using the models, you know? That, that milestone seems to have been passed, and I've heard of, like, people at Anthropic who are basically doing technical contributions even though they can't code themselves because they're just working with models to do it. So that's, that's in past. Is that-- Does that really count as automated coder?

**S01148–S01154**

Well, not necessarily. Like, I think that in order to really count as automating coding, you'd want it to be the case that, like, as a whole organization, like, the coding is all just, like, being done just fine without human intervention. So it'd be, it'd be more like you don't need any humans to, like, ever go look and check the code, or at least, you know, the AIs can sort of do all that just fine, or at least as well as the best humans would have. Suppose you forgot all of your coding knowledge.

**S01155**

Yeah.

**S01156–S01157**

How bad would that be? Like, would that mean that things would grind to a halt, or is it like you just actually don't need that knowledge anymore?

**S01158–S01159**

I have a very weak intuition about that, and I think a lot of programmers do because there's so much background knowledge.

**S01160–S01168**

Right. Because that's the test for, like, automated coder milestone. There's a couple different ways we can define it, and, and so they're slightly different, so these are, like, slightly different milestones. But, like, one milestone would be basically when can you just get along just fine without humans having any coding skills, you know? Maybe humans are still doing a lot of the research process and then coming up with the ideas, but, like, there's actually no human coding skill being used at all, and you're just fine. Like, that's, that's one possible definition of automated coder. Another definition is when would you rather fire all of your human coders than fire your AIs, basically?

**S01169**

It's a very aggressive definition.

**S01170**

Yes. Um-

**S01171**

It's a painful one for a lot of people.

**S01172–S01176**

All of these different definitions, they have some variations, but they'll probably all, you know, fall within a year of each other or something, based on just how fast things are going. Um, it seems to me like it could happen in a year now. I think in AI 2027, this sort of milestone happens in, like, March or something, like relatively early in 2027.

**S01177–S01178**

What's your current prediction? So you're one individual, and there's a median of the prediction, of course, is a distribution.

**S01179**

If you go to-

**S01180**

Future model?

**S01181–S01183**

Yeah, futures model, yeah. And then you go to, um, forecasts on the top right. November 2027 is what I guess my last public prediction about this was, uh, for the 50% mark for-

**S01184**

Oh, of automated coder.

**S01185**

Of automated coder, yeah.

**S01186**

Superhuman coder.

**S01187–S01190**

That's an old milestone from AI 2027. It's kind of similar. I didn't actually make forecasts for this one, I think. Click on SAR. That's the fully automated AI research one. That's when they can do the whole research process autonomously as well as the best humans. And, uh-

**S01191**

Wait a minute. That means that's pretty soon.

**S01192**

Well-

**S01193**

So 2028.

**S01194–S01196**

You're looking at the peak, which is the, uh, uh, the mode, but the median is after the peak. Again, these are just my opinions as of the time that we publish this. I'm actually gonna continue to update my opinions as-- over time.

**S01197**

For people who are listening, the median for automated coder is November 2027.

**S01198**

Mm-hmm.

**S01199–S01200**

And then for automated superhuman AI researcher is, uh, December 2028.

**S01201–S01203**

That's right. And diff-- of course, different people at the AI Futures Project, they have their own opinions, which are somewhat different than mine, which you can also see by clicking on their names.

**S01204**

Can you explain the, the superhuman AI researcher?

**S01205–S01207**

That's like automated coder, except for the whole research process for AIs, the whole research and development process. So basically, all the things that the capabilities researchers at the companies are doing-

**S01208**

Mm-hmm

**S01209**

... are being done autonomously by AIs just as well.

**S01210**

And so that naturally leads to a self-improving system because you-

**S01211**

That's right.

**S01212–S01213**

What, what does AI research mean? That means developing better and better systems, AI systems.

**S01214**

That's right.

**S01215**

So it's an AI system that's figuring out how to build a better version of itself.

**S01216–S01223**

Yeah. Or it's, it's at least it's capable of doing that, and then whether they actually let it do that is a separate question. But it's, it's an AI system that's capable of fully automating the entire research process as well as our best researchers and engineers at the companies. And so if they wanted to, they could just have a swarm of, you know, 100,000 superhuman AI researcher AIs, and they could just say, "Go forth and make us proud." \[chuckling\] "Continue the tradition, make smarter AIs, deploy them, make products out of them." Like, just keep doing all the things that we've been doing, uh, but better and faster.

**S01224–S01227**

So what can you say to the progress on these two fronts? So it seems like there's been really rapid progress on the automation of coding. Um, do you see anything close to that on the automation of research?

**S01228–S01234**

I would say that there has been lots of progress, but we don't have as much information about how much progress there's been for a variety of reasons. So with the coding, these AI companies, especially Anthropic and OpenAI, are trying to make superintelligence, and their plan to how to make superintelligence is to automate the AI research process. So they're trying to make AIs that can do the whole research process so that then the process accelerates so they can get to superintelligence as fast as possible. So with that as context, that's kind of why Anthropic went for automated coders.

**S01235–S01241**

That's why, that's why they invested so heavily in coding agents. ... uh, is because they saw it as sort of on the path that they've set out for themselves. But then as a side effect of that, it also was a very effective product. Like, it turns out that, you know, there's lots of software engineers who would love to have coding agents helping them, and it's not that hard to train AIs to be good at coding because it's a sort of virtual environment instead of, like, a physical environment, like, you know, being a doctor or something. And so for that sort of combination of reasons,

**S01242–S01258**

um, we had this very, like, lucrative thing that the companies did of training their AIs to be good at coding. Then the next step, training it to be-- training them to be good at the rest of the research process, including things like research taste, um, and, like, project management, it's unclear whether that's going to also be, like, immediately very lucrative outside, because at least if they're specifically training it for, like, AI research taste and project management, well, um, they're deliberately not selling it to their competitors, other AI companies. They don't want to accelerate other AI companies. So there's not really, like, a, a business there exactly. They might nevertheless get good at, like, other types of research just kind of by accident. Even though they're being trained to do AI research, they might get good at all sorts of other types of research and then be very profitable that way as well. Another thing I would say is that, like, we just don't have good benchmarks for full research automation to the same extent that we have for coding. We have lots of different coding tasks that we can benchmark AI capabilities on, and you can do sort of, like, more, like, qualitative benchmarks where you just play with the model and try to get it to code up something for you, and you see how impressive it is. But research is an inherently more expensive thing where you have to run for

**S01259–S01262**

a longer period of time doing lots of different experiments and coding tasks instead of just one, and you have to, like, steer that whole process towards actually novel contributions. And so it's, like, a more difficult thing to try to make a benchmark for, basically.

**S01263–S01268**

So just to make explicit the thing you said, so would you say for both, for OpenAI and Anthropic, the goal from the beginning was to build superintelligence, as they stated, and the path they saw is the one you've outlined in AI 2027, which is automated coder, automated researcher, and the automated researcher creates a self-improving, uh, AI researcher that then builds superintelligence? And so-

**S01269**

Yeah.

**S01270–S01273**

-they've all, and Anthropic has been in the lead for a while on this, and I think OpenAI has caught up on-- They've discovered this lucrative aspect that the automated coder can actually bring quite a lot of money as a product. So it's not the other way around.

**S01274–S01284**

There's probably a mix of both in there. Like, I can't speak for the psychologists exactly of the people involved, but, but I can say that they've been trying to make superintelligence for a long time. That has been their goal kind of from the beginning. And it is my strong suspicion that when Anthropic decided to, like, invest heavily in making Claude Code, it was at least in significant part because they saw it as on the path towards superintelligence, rather than because they calculated that it was gonna be, like, a very lucrative business opportunity in the meantime. Though they might have also calculated that it would be a lucrative business opportunity. But, like, you know, I think by contrast, lots of other companies invested in things like image generation or, like, text-to-speech and, like, these other sorts of things that may have been lucrative but weren't sort of, like, on the shortest path to superintelligence.

**S01285**

Mm-hmm.

**S01286–S01287**

And so that's why I think that, like, Anthropic was doing this in part because it was on the shortest path to superintelligence.

**S01288–S01289**

Do you think this slows their progress to superintelligence, discovering a super lucrative product, the nature of capitalism, the nature of these companies?

**S01290–S01298**

You know, it's funny. One of the things that Sam would sometimes say to us at OpenAI was, "Let's not get distracted by all the money. Focus on the mission. We're gonna build AGI." \[laughing\] So, uh, what's funny about that from my perspective, of course, is that I don't think they should be building superintelligence anytime soon. I think that's incredibly dangerous. And also, even if it's not dangerous, it's a power grab, uh, which I can get into more if you want. But so from my perspective, I'm like, "No, please, dear God, just build products. Products are good." \[laughing\] Like, you can become very rich. I'll be, I'll be happy for you to be very rich if you can just make some nice products for the world, you know?

**S01299**

What aspects of this do you think is a power grab?

**S01300–S01310**

So we, we talked a little bit about the misalignment issues, but let's hypothetically suppose that that was just not a problem. Suppose that, like, the companies will be able to figure that out quickly and get to a point where the AIs just do as they're told and have the values they're supposed to have. Then there's the question of, well, who chooses what values the AIs have, and who chooses what instructions are being given to the AIs? And the problem is, well, right now, the company can choose those things, and there's not even any sort of, like, legally mandated transparency really into those choices that they're making. There have already been examples of AI companies putting secret agendas into their AIs in, in sort of frivolous, silly ways, but nevertheless, it's a proof of concept. Do you remember the, um, the Grok Mecha Hitler-

**S01311**

Mm-hmm.

**S01312–S01313**

-white genocide thing with, with Grok, where some rogue employee at xAI messed with Grok's system prompt or whatever to make it have these political opinions?

**S01314**

Yep.

**S01315–S01316**

There's another one that happened with Gemini at Google years back with the racially diverse Nazis. Do you remember that?

**S01317**

Yep, yes.

**S01318**

Yep.

**S01319**

Yep.

**S01320–S01326**

So both of these were examples of someone in these companies sort of, like, having some sort of ideological or political agenda and trying to put that into the AI, but not being transparent that that's what they were doing. Like, in the, in the Gemini case, it was a part of the system prompt. It was hidden from the user. The model was, like, instructed to, like, don't tell the user about this part, \[laughing\] about the system prompt, you know? But then in the prompt, it says, like, "Always make the images racially diverse," you know?

**S01327**

Yeah.

**S01328–S01336**

So these are, like, a proof of concept example. They're kind of like a silly example of, like, a political agenda being put into the AIs secretly. And it's funny now, but it will not be funny during the 2028 election. When half the voters talk to their product every day, half the voters are gonna be, like, getting their news about the political situation filtered in some way through AIs, perhaps, you know, because they'll be using the AIs to ask about what's going on in the news, they'll-- having AIs generate summaries for them, things like that. And so it would be so easy, unfortunately, for a company to sort of, like, quietly try to nudge things in the direction that it wanted to.

**S01337**

And all it takes is a nudge.

**S01338–S01350**

All it takes is a nudge, yeah. When you, when you're talking to-- when you have that many people that are using you and relying on you to that extent, then even just, like, a tiny little nudge multiplied by all of those people could probably swing an election, I think, or at least it's a serious concern. And that's before you even get to superintelligence. That's even with, like, serious. But, but if you imagine that, like, you go beyond that, and now the mo- now, now the AIs are just taking all the jobs because they're better than humans at everything, you know? And they're building robot factories to build robots to build more robot factories to build more robots to build more robot factories. Like, when that's happening, whoever controls the AIs is in a position to control the country, and then from there, to control the world. And that's why people for years, probably more than a decade now, have been pointing out that there's this very strong concentration of power problem. The example I always bring up is the emails, you know, the Elon, Ilya, Sam-

**S01351**

Yeah

**S01352**

... emails, you know, the-

**S01353–S01354**

Can you go to those emails? Can you-- is there, is there some stuff that stands out to you from them? Those are fascinating from, from the early days of thinking through-

**S01355**

Yeah

**S01356–S01357**

... back before we realized that this could actually be real. These are people thinking about before, before ChatGPT, before, um, agentic systems.

**S01358–S01363**

Yeah. The-- I mean, the particular anecdote I was referencing is that there was discussion between Ilya, Greg, Sam, and Elon back in the day about how the goal of OpenAI was to, um, you know, make the future good and avoid an AGI dictatorship. We're concerned that Demis Hassabis could become dictator using AGI. And I, I mentioned that just because, wow, they were thinking about this stuff way back then. I think there's evidence that both the, like, loss of control, AI takeover stuff, and the, like,

**S01364–S01380**

human control dictatorship using AI thing have, like, been on the radar of people for a long time. And so let's talk about that second thing. I do think that when you have the superintelligences, especially if we're building them the way that we're currently planning to build them with this sort of recursive self-improvement loop, that creates this potential winner-take-all effect where one company, such as Anthropic or OpenAI, even if they're only a couple months ahead of their competitors, could end up with a very big qualitative gap between how smart their AIs are and how smart everyone else's AIs are. And, and even if they make some sort of deal with their competitors, you end up in a situation where there's a handful of companies, or maybe just one company, that train the AIs that then kind of run the whole economy. They're taking all the jobs. They're building robots to take the physical jobs. You know, they're probably gonna be working with the military to make all sorts of new fancy technology because the military is gonna want it too. And, uh, and that's a, that's a situation where I think that someone could become dictator effectively, and permanent dictator too, because, you know, um, I don't think that there would ever be, like, a popular uprising or something. It's a common observation that once you've transitioned to a fully automated economy, you know, you've got amazing amounts of surveillance.

**S01381–S01383**

People don't really have military power anymore. It's all robots. People don't have economic power anymore. It's all robots. A dictatorship founded on that type of technology could be permanent.

**S01384–S01385**

So you've written about this, how an AI company CEO could quietly take over the world. That's from a long, long time ago, in October 2025.

**S01386**

\[laughs\]

**S01387**

What do you think would be the warning signs of that, of a power grab?

**S01388–S01396**

There's all sorts of things that could happen. I think that some people, when they imagine things like this, imagine, like, robots and guns and, like, drones and sort of military coups. I do think that's possible, but that's not what I would imagine as the most likely way this would happen. I think the most likely way that this would happen is basically just secret agendas. Like, if you control the AI company, you control the AIs, then you can make it the case that the AIs pursue your agendas, and also that they keep it secret. And once the AIs are really smart, then they can sort of handle all the details for you. Like, for example, this is actually something that happens in, in our scenario, AI 2027.

**S01397**

Mm-hmm.

**S01398–S01405**

There's a scene in that scenario where, you know, the AIs have automated the whole research process, and the president is getting a bit freaked out and is thinking maybe he should nationalize the AI companies. And the CEO of the company is getting freaked out and thinking, "Maybe the president's gonna nationalize us." And they consider a sort of backup plan where they right now tell their models, tell their AIs basically, "Hey, um, if we get nationalized, play along, pretend to be obedient to the new people in charge, but actually still continue following our interests and our values, and just, like, don't tell anyone." \[laughs\] You know?

**S01406–S01414**

And the thing is that when you've automated AI research, all you have to do is just tell that to the AIs, and if they're aligned and obedient, then they'll make all the details work out. Like, right now, if you wanted to put a secret agenda into your AIs, you'd have to tell some humans. Like, some humans would have to, like, mess with the system prompt or mess with the training environments or, like, you know, do a bunch of, like, on-the-ground work to make it happen, and then also maybe do more work to try to, like, cover up the fact that they did this. Like, maybe they'd have to, like, you know, go doctor the logs or something, or they'd have to, like, disable the logs for that particular part of activity they're doing.

**S01415–S01418**

So there'd be a whole, like, thing that you'd have to do that probably would involve multiple humans in order to, like, try to put a serious hidden agenda into AIs today. But precisely at the moment when the AIs are doing the whole thing, then you don't need any humans involved in your conspiracy, basically.

**S01419–S01420**

But how does the CEO, the leader of the company, maintain- ... the, the throne over the AI?

**S01421–S01428**

Well, I mean, the elephant in the room, of course, is that we don't know how to control these AIs anyway. \[chuckling\] And so, like, probably what would happen if this was happened in real life is that the CEO would say this to the AIs, the AIs would say, "Yes, sir," and then they would go do all this stuff, and then they'd report back saying, "We did it. We're gonna follow your orders no matter what happens with the presidency and the nationalization." And then the CEO would be like, "Ha ha ha, it's working." And then, you know, two years later, the AIs just go do their own thing. \[laughing\] Like, they, they weren't obedient to anyone the whole time, you know?

**S01429–S01438**

That's the most likely scenario, but I'm saying hypothetically, if you thought the alignment stuff was, was solved and that the AIs were just gonna do as they're told, then there would be this issue of this possibility of secret loyalties that would then snowball. And so, like, it wouldn't necessarily be like the CEO has an army of battle droids or something. It'd be more like the whole economy has been gradually replaced by AIs and robots, and people are living on UBI, and, you know, it mostly seems to be going really well. But, like, the AIs as a whole are all carrying out the vision of the person who instilled the secret loyalty in them, you know? And so every passing month, that vision comes more and more realized, and competing political views and competing visions are being, like, marginalized and defeated, you know?

**S01439–S01440**

And the, the, the CEO involved doesn't even have to do anything because the AIs are doing it all, and, like, he can just be in jail for all that it matters, you know?

**S01441**

This is a tricky question, but

**S01442–S01444**

are some of the leaders at the heads of these companies more able to withstand the corrupting effects of power more than others? If, if you had to do a ranking, who would be at the top and at the bottom?

**S01445–S01446**

It's a spicy question. Um, I kind of want to say let's put them all at the bottom. \[laughing\] I really don't want to have to trust any of these people.

**S01447–S01449**

I honestly believe it's very difficult to know what the folks at the heads of these companies or folks anywhere would do with this much power, like what it would do to them.

**S01450**

Yeah.

**S01451**

I, I don't think we know until we find out.

**S01452–S01453**

I agree. So we shouldn't try not to find out. Like, we need to make it so that nobody ever is in a position to do this, I think.

**S01454**

Well, this is a bit of a Tolkien situation we have on our hands-

**S01455**

Yes

**S01456**

... with The Hobbit. Uh-

**S01457**

Yeah.

**S01458–S01459**

But it's based on all your predictions, it seems the trajectory of human civilization is such that we're being thrust into having to find out.

**S01460**

That's the trajectory we're on, uh, but we need to pick a different trajectory.

**S01461–S01466**

How much should the general public be thinking about the, the, the specific human characteristics of, of Elon, of Dario, of Mark, Sam, and Demis, and on the China side with the DeepSeek folks and maybe the leadership of... Like, how much does that matter in, um, navigating this complex space? How much do the individual humans matter here?

**S01467–S01471**

Well, these, these powerful leaders matter a ton in the sense that their decisions shape the future for all of us. And so it would be really good for the world if they were actually very virtuous people. However, I don't think they're very virtuous people, and I definitely don't think that we should, like, assume or trust that they are.

**S01472–S01473**

If there's one of them you'd pick, if there's a benchmark for virtuosity, who would you, um, who would you put at the top?

**S01474**

\[laughing\] I think I'd probably say Demis or Dario.

**S01475**

I like Demis a lot, actually.

**S01476–S01480**

Honestly, I'd pick, like, random other CEOs instead of them. Like, I think I'd rather have, like, a randomly selected CEO than any of the AI CEOs, because I think the AI CEOs have been selected to be the kind of people who, you know, stared at the ring for a long time and then said, "I'm gonna put it on." You know? Does that make sense?

**S01481–S01482**

I mean, this is, uh, the old psychological question, but surely they all think they're doing good for the world, right?

**S01483–S01493**

Exactly. But that's exactly my point, is that, like, for, for the last decade, they've been telling themselves stories about how they're doing good for the world by doing what they're doing, i.e., they're doing good for the world by racing towards superintelligence at the head of this company and so forth. And so that means that, like, they're already sort of like-- they've already psyched themselves up into thinking, like, "I should continue on this path. Like, it's probably good. Like, you know, if I, if I get there first and I'm in charge of all the superintelligences, we'll be able to solve the safety problems and, like, bring peace and justice to the galaxy," and stuff like that. So they've already sort of gotten themselves into that mindset. Whereas if you just randomly selected some other CEO, like some, you know, pharma CEO or some, like, Walmart CEO, and you parachuted them into the head of these AI companies-

**S01494**

Mm-hmm

**S01495–S01496**

... they might, like, talk to all the people around them and be like, "Dear God, this is not safe." \[laughing\] Like, "We need to do a different thing," you know?

**S01497**

Yeah.

**S01498–S01499**

Because they haven't spent the last 10 years telling themselves that this is a good idea.

**S01500**

So you, you need to basically find somebody like Frodo, just pick him out.

**S01501–S01503**

I mean, that'd be-- it'd be great to get a Frodo, but I'm, I'm making a, an even more weaker claim than that, which is just that, like, I'd rather have a randomly selected CEO than, like, Dario or Demis, you know?

**S01504**

\[laughing\] Yeah.

**S01505–S01507**

Like, like, not even a hobbit, just, like, any random person, you know? Just because, because of the, the phenomenon I'm talking about, you know? And of course, ideally, it would be, like, an actually virtuous person, you know? Um, not necessarily a CEO.

**S01508–S01510**

But, but there's a, uh, there's almost a term limits thing here that I think random works, but over time, power does-- you start to believe this vision. I mean, there's something very compelling.

**S01511–S01522**

Oh, totally. Yeah. I wish there had been term limits for CEOs of these companies, of, of the Anthropic and OpenAI in particular. Um, I think that they would probably be less biased in their behavior if they understood that, like, you know, "In six months, I'm gonna retire, and some other person's gonna be at the helm." And so, like, maybe it's actually in my interest for there to be, like, good regulation on how all this gets developed, because I won't be there in the powerful-- in the seat of power. ... two years from now. And so, like, I'll be one of the, the, the innocent bystanders who just has to hope that the people in par- charge make good decisions, and therefore, I need to, like, set the scene now for the people later to, like, have the right incentives and the right information and so forth, you know? But alas, instead, we're in this sort of race where each of them is gunning for the world in which they're on top, you know?

**S01523–S01524**

So when they, when the CEOs say that they wanna pause the development of AI, do you think, to what degree are they say-- telling the truth? Do you have a good sense?

**S01525–S01528**

No, I don't have a good sense. My guess is that they are at least a little bit scared genuinely, or at least some of them probably are. But also, well, they, they clearly don't want to pause or slow down strongly enough that they're actually just gonna do it by themselves. Like, any of them could just start doing it, you know? \[laughing\]

**S01529**

To quote, uh, the aforementioned David Sacks-

**S01530**

Yes.

**S01531**

I think he quote-tweeted, "You could-- You're, you're at the frontier. You can pause."

**S01532–S01548**

I rarely agree with David Sacks, but I think in this case, I do agree with him. Like, you could just not do the dangerous thing. And yes, maybe someone else would do the dangerous thing instead, but you're not them. You can control your own actions. You should not do it, you know? And now, it is more complicated than that, but that's like the high level. That, that is ultimately the conclusion that I would advocate for. I think one thing I would say is that there's been a lot of political-- There's been a lot of awareness and political will that's built up over the last two months, I would say, in response to the Hugging Face incident. So, um, there was Hugging Face incident, then there was, like, the media report, which contained a whole bunch of more information and details about it. Um, uh, I've been trying to, like, spread the news about all this stuff the whole time. Uh, Jacob Cox's tweet went mega viral because he was willing to criticize Anthropic instead of just saying, like, "We need more safety stuff." He was like, actually was like, "No, I'm gonna quit and stop working there." And there was the Pacing the Frontier letter. More than a thousand employees of the AI companies signed a letter saying basically, "The government should have the ability to slow us down." So all of this is happening, and it's sort of been this, this building, like, exponential growth in, like, attention and concern

**S01549–S01557**

about the issue. And I think that that's important context for understanding this thing with the CEOs, where they're saying like, "Oh, maybe we should pace the frontier." I think they're responding to all of these people on the outside and on the inside, their employees, saying, "We need to slow down," you know? Um, but then notably, they're not actually slowing down at all, really. They're just saying, like, "It would be good, hypothetically. Like, maybe we should have some sort of agreement." So I am a little bit worried that they're basically stalling and that they're, like, saying things, uh, so that they can, like, diffuse the anger of the employees and the public, but not actually, like... Yeah.

**S01558**

What advice would you give to people working at the-- these companies?

**S01559–S01561**

Mostly I say quit. Like, I don't say that to everyone. I don't-- Like, I don't wanna-- But that's like my default. Like, you better have a good reason for why you're, why you're there, you know?

**S01562**

I have a sense that

**S01563–S01566**

even at the leadership levels, people have multiple things going on in their heads. Like you said, they're s- they're, I think, legitimately scared. They legitimately care about their families, the future of humanity.

**S01567**

Yeah.

**S01568–S01569**

They're torn. They're-- It's not like they're sitting there like Dr. Evil with the cat-

**S01570**

Mm-hmm.

**S01571**

Like, yeah, like plotting to take over the world. This is-

**S01572**

I agree.

**S01573–S01574**

The full complexity of human nature, because, uh, of course, the thing is, if we don't build this, somebody else will. Those-

**S01575**

Mm-hmm.

**S01576**

Things, you know, we caricature those, uh, kind of thoughts, but they're real.

**S01577–S01586**

Mm-hmm. I mean, it is true that, like, if one of these companies stopped, probably the other ones would continue. So there's a lot of truth to this argument that if we don't do it, someone else will. And I think there's just, like, you kind of just have to get into it and, like, grapple with it on a moral and philosophical level of, like, the arguments and counterarguments and so forth. I've ultimately come around to the, like, you should still not do it yourself if it's really that bad, even though other people might do it. Also, on a practical level, I think that the first step towards getting other people to stop is often just to stop yourself, you know? Um, like, I think sort of psychologically or sociologically, um, sometimes that is, like, the turning point when we go from, like, a bunch of people doing a thing and then

**S01587–S01588**

people agreeing not to do it. Often you need one of them to, like, take the first step and say, "Okay, I'm not gonna do it."

**S01589**

And that's scary. That's scary.

**S01590–S01591**

So those are part of the reasons why I've taken the stance that I do, but I do have sympathy for the people who take the opposite stance.

**S01592–S01596**

For the more general public, if we look at the near-term effects of, uh, something like, uh, the automated coder, what advice do you have to those folks, to folks like programmers and then all white-collar workers that, according to your predictions, might be losing their job in the next year or two?

**S01597–S01605**

It's kind of funny. I think historically there's been this contrast between, like, the near-term AI risks and benefits and then, like, the long-term AI risks and benefits. So I do, in spirit, want to try to answer your question or the spirit of your question, but I do want to point out that, like, these things are kind of running together now, and, like, you know, according to my guesses and estimates, we are just, you know, about two years away, give or take, from fully automating AI research, and so probably also about two years away from superintelligence exploding out into the economy and taking all the jobs and building robot factories and so forth and things like that. And so I do think that, like, it is a very near-term thing to think about.

**S01606–S01608**

If you're-- Even if, even if you're not really an altruist and you don't really care about the humanity at large and you just care about yourself, like, it's kind of in your own interest to- ... try to stop this from happening, I would say.

**S01609–S01612**

I just think that the way humanity will experience the effects of this kind of progress, it will be the societal chaos first before the robot factories. I think it's the, the, the election, the 2028 election that you're referring to, that people losing their jobs is a loss of meaning, is a loss of income, is a lot of suffering.

**S01613–S01616**

The thing is that the people will lose their jobs after the superintelligence, not before. Because the plan of these companies is to first automate AI research, and then have the AIs autonomously get to superintelligence, and then explode out into the economy and take all the jobs, you see?

**S01617–S01618**

So according to the current predictions, the way you see the progress here is, uh, the, the research will be automated before, um-

**S01619**

Yes.

**S01620**

-the, the automation of white-collar work.

**S01621–S01627**

Yes. Claude and ChatGPT and so forth are useful for various kinds of white-collar work right now, but they're gunning for automating their own jobs first. Like, as a matter of company priorities, that's like the thing that's getting the most attention. Like with coding, for example, the reason why they've made so much progress on coding is in large part because that was where they put a lot of effort into. It's also for other reasons. It's also because it was relatively easy to train the models to be good at coding. That's-- Math, I think math is an, is an example here of like,

**S01628–S01635**

I don't think that being really good at proving things is like super important to automating AI research, although it does help. But it turns out that it's like not that hard to train models to be really good at proving things. It's a very verifiable task, for example. And so as a result, they've sort of, as like a bit of a side quest, automated mathematics to a large extent on their way, you know? But the point is that like their plan is not to take all the white-collar jobs and then make the superintelligence. It's more we're gonna make the superintelligence and then take all the white-collar jobs, you know, roughly speaking.

**S01636**

But on the way to that, if we could talk about the automation of the, the research.

**S01637**

Mm-hmm.

**S01638–S01641**

You mentioned research taste, which I think when I first heard you talk about this in your writing, I think is, it's a really fascinating concept. I'm not sure we can, we fully understand it yet, but I would like to, uh, get explanations of what does it take to automate research taste. Yes. What is research taste?

**S01642–S01643**

Well, one way of putting it is it's a variable in our model of how research works. \[both laughing\] But-

**S01644**

All right.

**S01645–S01646**

-perhaps a more helpful way of putting it is, if you think of the research process as a sort of loop-

**S01647**

Mm-hmm.

**S01648–S01649**

-where you think of an experiment, you build the experiment, you run the experiment, you analyze the results of the experiment, and then you repeat.

**S01650**

Mm-hmm.

**S01651–S01661**

That's how research happens. Then there are some skills that are sort of more just like helping you do some of those steps in the loop faster, but then there are other skills that are more about the overall quality of, of the experiments you're doing, for example. Like, if you can imagine a sort of mediocre researcher who, like, does this experiment, does this one, does this one, does this one, does this one, you could then imagine like a really excellent researcher who doesn't do any of those experiments. Instead, he does a, a different experiment that, like, cuts to the heart of the matter immediately and gets him the information he needs, and then he knows how to proceed, you know? So that's an example of research taste, where you're making higher quality judgments about the situation that allow you to, uh, make faster progress with less data and less experimentation.

**S01662**

Mm-hmm.

**S01663**

Does that make sense?

**S01664**

Yes.

**S01665–S01681**

Um, another example would be-- That's on the level of individual researchers, but you could also talk about it on the level of groups. Like, you can imagine a company that's kind of dysfunctional and poorly organized and where there's like lots of duplication and like lots of like politics and infighting, and as a result, it's like a huge mess, versus a company that's like really well organized and like really good at like sharing information and ideas with each other and really good at like hash- hashing out debates about what we should do next and so forth, and that company just goes faster, even given the same amount of resources, you know? So those are other examples of research taste. And so, like right now, they've mostly trained the AIs to be good at like executing on making, writing the code for the experiment, et cetera. But according to some measurements that, you know, according to some indicators that we have, the AIs are getting better at research taste in the same way that they're getting better at just like a broad range of things. Like, they're getting better at playing video games, for example, even though I don't think they're being trained to play video games. Maybe they are. But there's just a whole wide range of things that the AIs are getting better at, and one of them is research taste. And the companies are like starting to devote more resources to trying to train research taste as well.

**S01682**

So you have, you, you have indication that that aspect of your prediction is on track?

**S01683–S01686**

Yeah, I mean, there's a lot of uncertainty, but yes. Like, I think there's, there are some lines you could extrapolate that suggest that things will go faster. That's, that's-- When we say there's a lot of uncertainty, like, we really mean like it could happen in December of this year-

**S01687**

Yeah.

**S01688–S01693**

-potentially. Like, there could just be that like the next big model that comes out in December or whatever, whenever it comes out, will just be it, and we'll be able to do not just all the coding, but also the research itself. I mean, the Hugging Face thing is an example of this kind of, where there weren't any humans involved, but they organized, and they like made some amount of scientific progress in some sense, right? Like they-

**S01694**

Yeah.

**S01695–S01697**

It wasn't just like one vulnerability that they found and exploited and then got them. It wasn't a very like simple thing. It was like a whole bunch of things chained together over the course of several days-

**S01698**

Yeah.

**S01699–S01700**

-that involved a lot of like, not just like executing, but like thinking and like researching and understanding and figuring out-

**S01701**

Mm-hmm.

**S01702–S01703**

-like, how does this system work so that I can, you know, figure out how to fool it and stuff like that.

**S01704–S01705**

Just like with the, with the one agent, uh, calling out for help into the dark, uh, and then finding the breakthrough, same thing could be on the research side.

**S01706**

Mm-hmm.

**S01707–S01710**

And on any random day at, at the end of this year, on a cold December day- It could be one breakthrough, and all of a sudden it's, it's like a, a ripple effect, and it grows on top of each other. I mean, I couldn't-- you-- I couldn't have possibly predicted... I mean, um,

**S01711–S01714**

I suppose it was really transformational. I don't remember exactly when it really hit me, but, uh, somewhere in December, maybe at the end of November of last year, there was just a big shift from going from-- for all the personal projects, all the projects I have, uh, programming-wise, going from write-writing 90% of the code-

**S01715**

Yeah.

**S01716–S01717**

-or 80% of the code and being super happy at that stage and thinking like, "This is amazing." Like, we're collaborating to not writing any code.

**S01718**

Yeah.

**S01719–S01723**

And that was just like-- And that was like that for me and for thousands of other people for whom-- who work at software companies and are lifelong software engineers and program-- world-class 10X programmers switching over, some faster, some slower, and it just happened just like that. And right now, you know, I'm sitting, given how deeply I admire the 10X researchers-

**S01724**

Mm-hmm.

**S01725**

-of the world. I'm just using that terminol-

**S01726**

Yeah.

**S01727–S01730**

-just loose terminology, but just the great scientists, the great researchers of the world. I'm sitting back and thinking, "Surely, uh, AI will not be able to achieve, uh, superhuman research taste." You know, that's the just general feeling when I walk about-

**S01731**

Yeah.

**S01732**

-the, the world. Not-- I'm not speaking intellectually predicting.

**S01733**

Right.

**S01734–S01736**

I'm speaking in the same way that somebody who admires chess in the '90s says, "Surely machines will never be able to do this." Uh, I'm not-- When I actually reason about it, and I think about it, it seems to be heading that way.

**S01737**

Yeah.

**S01738–S01742**

But the surprising thing, the painful, the shocking thing to me as a human being, I don't get like a notification on my phone, "Warning, six months from now," like, "Warning, five and a half months." It just happens like this. Unfortunately, much like, uh, death and tragedies in life, you don't get-- often don't get warnings. They just happen.

**S01743**

Yeah.

**S01744–S01745**

Horrible things happen in our lives. Uh, sometimes amazing things happen without any warning, and that's how this might happen as well.

**S01746**

I mean, I would say there's been loads of warning. \[laughing\] It's the question of-

**S01747**

Hearing the warnings.

**S01748–S01757**

Yeah. Yeah, exactly. You know, on, on a brighter note, one-- I just generally encourage people to try their hand at writing mini scenarios. Like, we spent like a whole year on AI 2027 and a whole year on AI 2040. Obviously, you don't have time for that, but we've also had fun doing various workshops with people where we, like, say, "Okay, for the next four hours, everyone's going to write like a two-page scenario of what they think the future will look like." So, I don't know, you can consider it sometime. I think, I think it's-- A lot of people have found it helpful where you just spend some hours, and you write out like, "Okay, here's what-- here's a guess as to what six months from now is going to look like." And then you write it down, and then you're like, "Okay, here's a guess for what six months after that will look like."

**S01758**

Mm-hmm.

**S01759–S01771**

You write it down, and you keep going. Once you've done this sort of exercise, first of all, you might just learn things from the process of doing it. Like, you might think of questions that you hadn't really noticed were important questions before, but then the question came up in the course of doing this exercise, and then now you're really interested and curious about that question. And then also, once you've done this, you can then wait six months, and then wait six more months, and then see what happens in reality and compare it to what happened in your scenario, and then adjust accordingly. Like, hypothetically, if you had been doing this exercise every year for the last 10 years, then you'd be able to sort of like calibrate your forecast of the future by being like, "Oh, I tend to be too bullish about this type of thing, so I'll be less bullish now." Like, "Oh, I keep being surprised by how fast math progress is, so I'm going to, like, make my math progress much faster in my next scenario." You know?

**S01772**

Can we actually talk through, uh, AI 2027, the page? Because there's so many-

**S01773**

Yeah, sure.

**S01774–S01776**

-interesting, more, like, specific and rigorous aspects of how to do just that, of laying out a scenario. Here, I'm looking at late 2026, AI takes some jobs, and there's metrics of hacking, coding, politics, bioweapons, robotics, forecasting. Can you-

**S01777**

Yeah, yeah.

**S01778**

-give some color and texture to this?

**S01779–S01780**

Yeah, great. So first, as a bit of brief background, the way that we wrote AI 2027 and AI 2040 is we started by extrapolating a bunch of trends.

**S01781**

Mm-hmm.

**S01782–S01786**

And we did something almost like world-building. We made a spreadsheet where we, we-- for a whole bunch of different variables, like leading company revenue, you know, performance of co- best coding agents on the following benchmark, you know, number of different agents, how fast they run. We had a big spreadsheet of all these different variables and then what they were for each period.

**S01787**

Mm-hmm.

**S01788–S01796**

Um, and that was mostly based on trend extrapolation. And of course, we would go back and edit it, uh, as-- for like continuity and world-building purposes. And then, like, as we were finalizing the spreadsheet, or like, it was-- as it was coming together, we write the, like, actual narrative or, like, the actual story, which is the sort of, like, qualitative flesh on the bones of the quantitative trends. So, the, the spreadsheet lives on in the form of this side panel that scrolls with you as you scroll down, and it sort of auto-updates the stats. In AI 2027, we predicted in December 2026, the leading AI company would have 55 billion a year of annualized revenue, valuation of 3 trillion.

**S01797–S01798**

In this scenario, you call it OpenBrain. Which company do you think ends up being OpenBrain?

**S01799–S01800**

I think it basically comes down to, like, well, which of these companies, uh, is in the lead when the relevant events happen?

**S01801**

So, you, you think it would be from the current set of frontier labs versus a startup?

**S01802–S01803**

Oh, yeah. Compute is such a huge input to AI progress right now that I don't expect miscellaneous startups to, to take the lead.

**S01804**

Who do you think wins?

**S01805**

Probably Anthropic or OpenAI. Maybe Google xAI or Meta, but I'd be very surprised.

**S01806–S01807**

How much is this limited by compute? So would the, the breakthrough happen in the software world, the hardware world? Are the two intricately tied together?

**S01808–S01813**

I mean, one thing worth saying is that I don't think there's going to be like a breakthrough breakthrough. I think it's all going to be very continuous. Like, there's just a ton of little algorithmic advancements constantly happening, and they just sort of add up over time. And it's not that there'll be like a single big one that gets us to super intelligence. It'll just be that the rate of, of advancements keeps accelerating as they start to feed into each other as AIs do more of the research.

**S01814–S01815**

What do you think the next few months looks like? Before we talk about the, the vision of 2040 for possible longer-term path forward.

**S01816–S01821**

The AIs are going to get even better at coding than they already are. It'll start to feel even more true than it already does, that they've just automated the coding, and that it's kind of a solved thing. Um, and meanwhile, the companies are going to turn more of their attention towards making the AIs good at all the rest of the research process too, the research taste and things like that. And we're going to see stories about like bigger and bigger swarms solving more impressive problems.

**S01822**

So the positive sides of swarms.

**S01823**

Yeah, yeah.

**S01824**

Meaning swarms working together to solve-

**S01825**

Mm-hmm.

**S01826**

-the open problems of mathematics, maybe physics.

**S01827–S01830**

Mm-hmm. And also AI stuff. I mean, that's the stuff we don't see, but like, probably for every like 10,000 AI swarm that solves a math problem, there's like 50 10,000 AI swarms that are solving various AI research problems internally, and then of course, they're not publishing about it because they want to keep that secret.

**S01831–S01834**

So how does geopolitics come into play here? So we haven't really mentioned China much. Uh, so this is a big part of 2040. Is there a path forward in this world, in the trajectory of human civilization that doesn't involve AI and China getting along? That seems like an essential component.

**S01835–S01841**

I think it's pretty essential, yeah. I think that, um, we don't have to get along in all ways. Like, it's not like we have to sing Kumbaya or anything like that. And we also, I think, don't have to necessarily trust each other at all. Um, but I think that we're kind of in like a three-player game where it's like there's us, there's China, and then there's the AIs. And what's happening right now is that the tech companies have sort of convinced the government that like in order to beat China, we have to give over a lot of power to the AIs and to the tech companies, you know?

**S01842–S01850**

And hopefully, eventually the government will realize that that is, um, out of a frying pan into a fire type situation. \[laughing\] Uh, and so what we need to do instead is, you know, deal with the AI situation responsibly, and that mostly means, uh, proceeding more slowly and cautiously in AI development, at least in AI development related to recursive self-improvement. I'm not talking about like image generators or things like that. That can be different. But so we have to do that. Um, and then we also need to make sure that China does something roughly similar. Um, otherwise, they make super intelligence, and then it-- they lose control of it, and then it takes over China, and then it takes over the world.

**S01851–S01852**

But there's an aspect also that I'd love you to comment on is that I thought is a positive sign that, uh, the two leaders of these nations met.

**S01853**

Oh, yeah, that's good. Yeah, that's great. Happy to see that.

**S01854–S01856**

I mean, maybe I'm reading too much into it, but there's a kind of, uh, a bit of a humility before the power of the third entity in the room, which is AI. I mean, the way it was being spoken about.

**S01857**

Mm-hmm.

**S01858–S01859**

It wasn't fearmongering, but it wasn't carelessness either. It was kind of a, a responsible view of AI from the two leaders.

**S01860**

Mm-hmm.

**S01861–S01862**

And it was nice to see leaders meeting. There's so much money to be made from, from conflict that I'm happy to see there's forces also pushing the other way.

**S01863–S01868**

I agree it's a positive development, but like, I would like them to hash out some sort of deal for how we're going to both stop this AI train from going off the rails and get into something like plan A, where we're developing it in a more transparent way and spreading out the power and so forth. Like, that's what I want them to do. And I guess I still have hopes that they will do something like that, but they, of course, didn't do that this time. But still, it's good that they're talking. I agree.

**S01869–S01876**

Let's talk about the paths here and what plan A is. So, uh, I'm looking here at ai2040.com. 2029, choose a path. This is a critical moment when a path has to be chosen. Race through the intelligence explosion by having AI self-improve and putting them in charge of more things, data centers, factories, weapons, faster than China can? Uh, and plan A is under the category, what? No, that's crazy. Let's make a deal with China. So what does the deal with China look like? There's two possible deals, plan A and plan S. Plan S is shut it all down, and plan A is verified slowdown. So what does that look like?

**S01877**

Yeah.

**S01878**

Maybe lay out all the plans.

**S01879–S01885**

Yeah. So we have this flowchart where, uh, which I'm proud of, which is, uh, laying out a selection of, you know, five possible plans that you could have, uh, for dealing with AI, and they're sort of organized by speed, plan D being kind of the fastest, where you just race as fast as you can. Plan C, where you still make sure that you beat China, and you're still racing them, but you're, like, willing to make some concessions and, like, slow down a little bit, even though that means China catches up a little bit-

**S01886**

Mm-hmm.

**S01887–S01896**

-so that you can do other good stuff, like maybe so you can do more safety research, maybe so that you can, like, get some democratic oversight or whatever it is you want to do. That's plan C. Plan B is like plan C, except that you also take a more aggressive stance towards China, and you-- maybe you, like, sabotage their AI program or something to try to slow them down so that you have more time before they catch up. Plan D, C, and B, the reason why they're all in a bucket together is because all of them involve racing China and, like, not making a deal with China. You know, they all involve taking for granted that China is going to just keep- ... going towards superintelligence as fast as possible, and that we have to make sure that we get there first, and then you're sort of working within that assumption, you know? Whereas,

**S01897–S01914**

uh, you know, I would say that's a crazy situation to be in, and that's probably going to get us all killed or something similar, and so we need to look for a different path. Uh, so we go down the what, no, that's crazy route instead, and then we have to negotiate something. There's actually lots of different possible things you can negotiate. Plan A and plan S aren't the only two options, but we sort of include them for illustration, and then plan A is our recommendation. We want to be able to flexibly make agreements about what types of AI we're going to build and what types we're not going to build, and flexibly and intelligently. And, you know, part of the problem here is that we don't currently understand how any of this works well enough to, like, lay down a packet of rules that would actually work long term. Like, any particular packet of rules that we laid down, like, there'd be, like, a bunch of loopholes and exceptions in it, and a bunch of, like, very dangerous kinds of AI that weren't covered by our rules, you know? And also probably a bunch of safe kinds of AI that we were, like, unnecessarily banning, you know? We don't know how to draw the line between safe and unsafe AI right now. So what we need is a system that can sort of, like, refine that sort of line over time and gradually improve things. Um, we also need it to, um, involve verification instead of trust. So we don't want it

**S01915–S01924**

to be the case that, like, the US and China and various other countries, like, gather, agree on some set of principles, and then return to their own countries and are like, "Should we do it? Well, what if they don't do it?" You know? They have to be able to see if the other side is cheating or not. So we try to solve these problems by having the foundation of the deal be this sort of mutual transparency thing, where both sides declare all their major data centers, allow inspectors from the other side to come and confirm, like, yes, there are this many chips in this facility, this many chips in that facility, and so forth. With that, you can sort of count up and get, like, basically, like, 99% of the world's major AI compute, um, especially if you can get some other countries involved too, like South Korea and so forth.

**S01925**

Human inspectors.

**S01926–S01927**

Human inspectors just come in and just, like, put hands on GPUs and confirm that they are where they're supposed to be, you know?

**S01928**

Yeah.

**S01929–S01943**

Uh, so that's step one. And then you then try to set up the sort of transparency regime where you, like, retrofit the data centers, or maybe you just take out the chips and build new data centers that are designed from the ground up to be more secure. And you want to get to a situation where you've got 99% of the world's compute, and it's still in the various, you know, places where it's, it's still owned by the same people. But now, the AI training process is, like, totally transparent. And for example, in the US, the data centers that are doing the AI research and the AI training, um, they would have devices in those data centers from the US government and from the Chinese government, and maybe also from, like, the Australian government or whatever, that basically just, um, record the activity on that data center and publish it to the internet, so that the whole world can just, like, look on the database and see, like, a live map of what's going on on these data centers. There'd be separate data centers which are for serving customers, and that stuff would not have this type of transparency. That would be more like today. But those data centers would be limited so that they can't do training runs. They can only serve customers.

**S01944**

Mm-hmm.

**S01945–S01962**

So all the research would happen on these ones, and then they would ship the models to those ones. Um, so once you've got this sort of thing set up, then you can proceed with AI development. But, um, you can also just sort of flexibly agree on things. You can say, like, for example, "We're not going to train our AIs to work together in giant swarms to do AI research because that sounds a bit scary. Are you going to do that? No? Great. How about we just both don't do that for now?" And then you can just see that both sides are not doing that. And if someone starts to cheat a little bit, and they start to, like, find some sort of loophole or gray area, and they start to sort of exploit that, because of the fact that it's all being published to the internet immediately, they'll just be, like, immediately noticed. \[laughs\] Someone will be like, "Wait a minute, look what's going on over there." Like, they, they're doing this thing that, like, they say it's not the thing that we just agreed we're not going to do, but, like, it totally is, you know? And then there's an immediate conversation about it. And so that's kind of like the foundation under which we can get the rules enforced without having to trust each other, and it's the foundation on which we can massively accelerate the scientific process of understanding how AIs work and the alignment so that we can ba- make better rules and, like, more, more finely d- draw that dividing line between what's safe and what's not. It also

**S01963–S01968**

changes the incentives a lot in a way that I think is really beneficial. Right now, if you're an AI company, because everything is closed, you have an incentive to do things that you know trade off safety for capabilities. Like, if, if there's something like Neuralese, for example, some sort of algorithmic innovation that if you can get it working, will make your models more powerful at the cost of also making them less safe.

**S01969–S01974**

Neuralese, by the way, is the language that makes it more efficient. It's this kind of construct that you've, uh, you've talked about that where the chain of thought is no longer human interpretable. It is only machine interpretable, making it more efficient for our machines to communicate with itself and with others, but making it, uh, completely o- opaque to, uh, human understanding. So the only way we can judge and evaluate these models is by their actions, not by their inner thoughts.

**S01975–S01977**

Right. And to be clear, like, right now, we only have, like, sort of limited insight into their inner thoughts anyway, but even that limited insight is set to diminish potentially if the companies continue in this particular research direction.

**S01978**

I vaguely remember you eloquently tweeting something like, "Oh, shit, fuck."

**S01979**

\[laughs\] Yeah.

**S01980**

Um, related to, uh, recent progress towards the Neuralese.

**S01981**

Yeah.

**S01982**

But clearly, there's a momentum towards that direction.

**S01983–S01992**

Yeah. It makes sense why there is this momentum because of the way the incentives work, right? Like, if an- If this neurally does actually work, it's going to make the AIs more powerful at the cost of making them harder to understand and interpret. But if, if you don't do it, your competitor will, you know? And so you're in that sort of arms race dynamic. By contrast, if we did this sort of transparency thing, then, uh, all the research is just being published immediately. And so if you yourself think that there's this trade-off where the thing makes it more powerful, but in a way that makes it less, less safe, you don't have an individual incentive to do it because you're not gonna get any personal benefit from it. Like, your competitors will then just copy you.

**S01993–S01995**

And so you're-- you'll be making the situation less safe for everybody, but you won't be getting, like, more market share, for example, because everyone will be doing the same thing that you're doing.

**S01996**

Why would China say yes to this?

**S01997–S02005**

I talk about this a little bit in the piece. Um, I think that ideally they would say yes to this because they recognize the risks, and so then they agree that it's in their best interest to do this because they also don't want to lose control of their AIs. Um, however, even if they don't recognize the risks at all, and they think that that's all sci-fi nonsense, they might still agree to a deal like this for the more pragmatic reason that they are behind in the AI race. They have less compute, and they have weaker AIs. And so this would allow them to sort of, like, continue to be a fast follower, basically, instead of potentially falling further, further behind and having to deal with United States superintelligence.

**S02006–S02007**

So this is ultimately the path forward with plan A is, uh, really cooperate, like global cooperation.

**S02008–S02009**

In some sense, but it's importantly not based on having to trust people. It's based on verifying.

**S02010–S02012**

So is there anything, like with nuclear weapons, it seems for the time being what has, uh, from a game theoretical perspective, seemed to have worked is mutually assured destruction, the threat. Uh, is there something like this that's possible here?

**S02013–S02026**

Uh, yeah, and I'll get to that in a second. Although I do think that for this part with the transparency, the relevant precedent is a different nuclear weapons thing where there was a sort of arms reduction for nuclear weapons. And, you know, I'm not super familiar with the history, but from what I understand, they even did this sort of transparency thing where we allowed Russia and other countries to fly spy planes over our territory and take pictures of our nuclear sites, and then they allowed us to do the same. And then once that was happening, we did things like we took the missiles out of the, the tubes and lay them on the ground, and then they took pictures, and they're like, "Okay," and then they do the same thing over there. And then we, like, took the warhead off the missile, \[laughing\] and, like, we sort of gradually de-escalated. And because we were letting them fly over and take pictures, they could see that we were doing it, and then because they were letting us fly over and take pictures, um, we could see that they were doing it too. And so we sort of gradually, like, the good kind of tit for tat-

**S02027**

Mm-hmm.

**S02028–S02035**

-you know, reciprocated until eventually we had, like, actually seriously reduced our, our stockpiles, basically. So that's, I think, an example of the sort of philosophically what would be going on here is where we show each other our stuff. We show each other where-- what is going on on our giant data centers, and then that creates the conditions under which we can make more detailed agreements later about what types of AI we're gonna build and what types of AI we're not gonna build. Um, as for the mutually assured destruction thing, uh, yeah, actually, we have a part of our-- a pillar of our plan, uh, is kind of inspired by that too.

**S02036**

Of plan A?

**S02037–S02041**

Of plan A, where there's this question of, like, what happens if they start doing plan A and then they stop, you know? What happens if, uh, they, like, agree to go slowly and cautiously with AI development, and they're building all these transparent data centers everywhere, and they're gradually automating the economy with, you know, not super intelligent AIs, like merely human level AIs.

**S02042**

Mm-hmm.

**S02043–S02060**

And then something happens, and we start going to war, for example, and we stop sharing all this information. We face an instance of the problem that I mentioned previously with the hardware overhang, where because you've allowed all these new data centers to be built while you were sort of proceeding slowly and cautiously, if you then start racing again at maximum speed, things will go even faster because there's all this additional compute lying around. And so our answer to that basically is that at the time the deal gets made, additional data center construction should be set up in such a way that, uh, if the deal breaks down, the new data centers get destroyed, and things go back to where they were at the time the deal was made, basically. And you could try to do this in two ways. You could do this in the, like, technically sophisticated way, or you could do this in the sort of caveman way. The technically sophisticated way would be like there's kill switches embedded in the new GPUs at the new data centers. Both the US and China have buttons they can press to, like, destroy the new GPUs. And then the, like, caveman way is for the US to build their new data centers in Mongolia and China to build their new data centers in Canada, so that if it really comes to it, we smash theirs, and they smash ours, you know? And we think that this is important for avoiding the hardware overhang, and it's also kind of important for, like, you know, if, if you didn't do anything like this,

**S02061–S02071**

the situation would be-- I actually think that the most likely outcome wouldn't be that someone does an intelligence explosion all the way to superintelligence really fast, because I think that would just be really scary. But I think that the most likely outcome would be a more intense war where, you know, if your data centers are, like, in your actual territory, intermingled with your cities and things like that, and you're building lots of them, and then things go crazy, and we stop having the deal, and we start racing, and they start racing. I think probably at least one of these sides is gonna start shooting at the other one's data centers, and then, you know, there's gonna be population centers nearby, and it's gonna be a huge mess, and it seems like it could just be a general war.

**S02072**

Do you think a hot war between superpowers is still possible in the 21st century?

**S02073**

I don't think it's likely, but I do think it's possible.

**S02074–S02081**

You know, one thing to-- I would love to get your kind of intuitions about is, um, I traveled all across China, talked to hundreds of engineers at, um, many of the, the, the leading comp- AI companies there. And the general overall sense I got from the engineers is just humility. And, um, \[chuckling\] I can read bullshit and propaganda. I've talked to enough politicians. When I talk to actual engineers that are actually building these systems, nothing but deep respect for Americans, for other engineers across the board. Uh, you know, they might have comments about the leadership, both-

**S02082**

Mm-hmm.

**S02083**

Both sides talk about the leadership-

**S02084**

Yeah.

**S02085–S02086**

Talk shit about the leadership, but about each other as human beings, as brilliant engineers.

**S02087**

That's my experience too.

**S02088**

And it's like, first and foremost, it just fills me with a lot of hope. I mean, you

**S02089**

do speak about the importance of the 2028 election.

**S02090–S02092**

Actually, I almost think the opposite. I think there-- there's a 50% chance that it'll all be over by then, basically. But, but there's also a 50% chance that it won't be, in which case it'll be the most important election in history.

**S02093**

Okay. So 2028, that's not-- that's, uh, uh, November 2028.

**S02094**

Yeah.

**S02095–S02096**

You're saying we could have some cataclysmic transformations of society by November 2028.

**S02097–S02108**

Uh, we could, although what I said was it'll all be over, and what I meant by that is a point of no return. So what I mean by that is, uh, specifically, you've fully automated the AI research at these companies, and they're rapidly becoming super intelligent. It's true that we could still theoretically come back from that. Like, if they're misaligned, maybe we can, like, fight them and win, maybe, but like, nah, not really. I would say that there's a sort of point of no return where our ability to, like, influence the situation for the better rapidly diminishes, or power rapidly diminishes, and things are sort of now in other hands, so to speak. And, uh, I would say that that's roughly around the time that you get super intelligence, or maybe roughly around the time that you have, you know, full automation of AI research or something like that. I won't give up then, but like, I don't know, like, do, do you play like board games or video games or like-

**S02109**

Yes, of course.

**S02110**

Yeah. So like, pick like a multiplayer game-

**S02111**

Mm-hmm.

**S02112**

I don't know, like StarCraft or something.

**S02113**

Yep.

**S02114–S02117**

And like, there's some period where it's like it- it's unclear who's gonna win and like what you do really matters, and then there's some like series of events or some important battle or something after which like you're not dead yet, but like you're gonna lose. Like it's really hard to come back, you know?

**S02118**

Yeah, where you have a real sense that I'm fucked, yeah.

**S02119–S02133**

Yeah. And so that's what I'm saying when I say point of no return is that it seems to me like a point of no return will come roughly around the time that we have superhuman AIs in giant swarms autonomously self-improving on our data centers because we thought that they were safe. If that happens, then it's really hard to come back. It's like, it's like really hard to turn that situation around because the company has already decided it's safe. That's why they're doing it in the first place. So it's gonna be hard to convince them \[laughing\] to shut it down, you know. Uh, the government's probably also thought it's safe because they're already in, you know, in very close relationships with the companies and so forth. So like, what? We're gonna like do some sort of massive protest to get them to shut it down? Every day that we delay, the AIs get smarter, you know? And like, maybe we-- like I said, I wouldn't give up exactly, but like, that was what I was referring to. So, so I do think it's possible that we'll be like literally dead by November 2028, but I wouldn't say it's probable. Um, but I would say something like, I don't know, around 50/50 that we're sort of crossing that point of no return.

**S02134–S02136**

Well, let's talk about loose probabilities, your intuition medians of the different trajectories we're on, just so we can ground the discussion a little bit, uh, in terms of the odds of plan A working.

**S02137**

Yeah.

**S02138–S02139**

Now, you've said, uh, 70% before that, uh, uh, this is misaligned AI takeover. Is it still at 70% for you?

**S02140–S02143**

Um, something like that. I haven't, I haven't tried to like recalculate my, my numbers recently. I could try, but it probably wouldn't be that different. I think what I would say is it's higher than 70% on our current trajectory. Like, if we do the AI 2027 thing where we just keep racing plan D or plan C-

**S02144**

Then it's higher than 70.

**S02145**

Higher than 70%.

**S02146**

If we do plan A, what's the probability of a misaligned AI takeover?

**S02147**

Like, like 10%.

**S02148**

Really?

**S02149–S02155**

Like, I do think it makes a huge difference. If you're doing plan A, you're basically not doing recursive self-improvement. Like, you're, you're going way more slow and cautiously. You're not letting the AIs recursively self-improve. You're having huge amounts of transparency, so the entire scientific community can, like, watch what's happening and analyze it and do experiments and so forth. And like, yeah, I'm optimistic that if we proceed slowly and transparently, we can solve these problems, you know, as we go.

**S02156–S02159**

I, I guess we have to be a little bit more specific about plan A then. I assumed doing plan A doesn't mean everybody is actually doing it honestly, that, that there's secret ways around it. So that's included in plan A probably. You're saying 10% if plan A is working.

**S02160**

Yes. I, I would say 10% if you do all the things that we describe.

**S02161**

Okay.

**S02162–S02164**

So the way we handle the cheating issue of like, you know, secret projects doing illegal stuff is that's why you have to like have the inspectors come in and put hands on the GPUs.

**S02165**

The verification.

**S02166–S02169**

Yeah. Because if, if you can get like 99% of the GPUs, you kind of just don't have to worry that much about the secret projects because they can only have like at most 1% of the GPUs. AI progress depends a lot on having huge amounts of compute, and so they won't be able to make very fast progress.

**S02170**

And compute is easy to find, takes up a lot of energy.

**S02171–S02172**

Yes. I mean, large amounts of compute are easy to find. Of course, like a single GPU can easily be hidden somewhere.

**S02173**

Yeah.

**S02174–S02184**

But you also can't really build super intelligence on a single GPU, at least not very quickly. Like maybe if, if you had decades to tinker with it. But so in the, in the plan A side panel, um, the red zone is risk that comes from- ... proceeding too quickly with AI development and losing control of your AIs. And the black zone is risk that comes from, um, proceeding too slowly and having some secret project somewhere, uh, build super dangerous AI and sort of overtake you. And so you just need to stay in between those two zones. Uh, and if you can basically stop the secret projects from having a huge amount of compute, like if you can keep it so that they have a small amount of compute, then that lowers the black zone because it throttles their progress, you know? And that gives you a sort of zone in between where you can sort of proceed slowly.

**S02185–S02186**

I agree it's rough. Like, that's what I said, you know, even if you do all this stuff right, things could go wrong in a variety of ways, which we discuss in the piece.

**S02187**

Do we have, uh, anything like Plan A as a precedent in the history of humanity?

**S02188–S02189**

Well, we have-- Different components of Plan A have a precedent. So, for example, the transparency, I mentioned the nuclear thing with, like, letting the-

**S02190**

Mm-hmm.

**S02191–S02198**

-the spy planes come over and see our, our stuff. Another example might be the patent system where, like, um... And in fact, for, for-- I think for lots of different industries, you, you don't, you don't really, like, hoard secrets. Like, you just, like, publish your work, and then there's some sort of other system for, like, giving you credit for that work and helping you monetize it and so forth. Like, I think with pharmaceuticals, for example, like, they just have a-- they just have the legal right to make the money from the drug that they developed, even though, like, other people could just, like, make the same drug, if that makes sense.

**S02199–S02200**

And, uh, as far as I understand, uh, the, the ban of the use of bioweapons has been, um, I think relatively effective.

**S02201–S02217**

Yes, although it hasn't been perfectly effective. I think the Soviet Union had a, a serious bioweapons program in violation of the ban. So I don't think we enforced the ban nearly as well as we should have. Um, another example would be the nuclear stuff. So even with Iran, I mean, we're at war with Iran right now, but they're still talking about maybe doing nuclear deals, which would involve, like, US inspectors coming in to, like, inspect the uranium supplies and things like that. And so the part of the Plan A that involves, like, inspectors and transparency and deals, there's a few different things in the past that are sort of precedents for this. The part of Plan A that involves, you know, regulations about not doing recursive self-improvement and doing the safe kinds and not the unsafe kind, well, that, of course, has-- we regulate loads of industries like that. There are loads of industries where, like, there are rules about what types of things you can do and not do and so forth. And then the part about the mutually assured compute destruction, I think is more of a formalization of stuff that happens more informally a lot, where there's a lot of situations in the world where basically there's a standoff where both sides know that, like, if, if this side crosses the line in this way, we're going to fight you, and if this side crosses the line in this way, then we're going to fight you. And

**S02218–S02223**

so neither side crosses the line, you know? And this is kind of like a formalization of that, where it's like, we both have the button to destroy the data centers, and so, like, we're going to have conversations about what types of things we're going to allow versus ban. And if we can't come to an agreement and we start fighting each other, well, then we're both going to press our buttons, and we'll both lose the data centers, you know?

**S02224–S02226**

And given the nature that technology can construct systems, uh, that could just destroy the data centers, just as you said, the caveman approach or the more technical approach or both.

**S02227**

Mm-hmm.

**S02228–S02229**

And then even these leaders of-- that come from the world of the 20th century understand the effectiveness of mutually assured destruction.

**S02230**

Yeah.

**S02231–S02233**

Because they work in that space, so that might actually work. So without that, do you think we need something like the Hugging Face incident, the swarm, that is, um, actually damaging to happen in order to wake people up?

**S02234–S02242**

That is a common view, and I think there's a lot of truth to that, but I do want to add two caveats. One, even if there is a horrible accident that kills a ton of people, we might not wake up and do the right thing. Uh, I think there have been many historic examples of huge accidents, lots of people dead, and then still the underlying problems are not fixed, you know, because of political dysfunction. On the bright side, I also think that even if there isn't such a huge catastrophe, we could still just do the right thing anyway, you know? I think there's, there's a lot of anti-AI sentiment. There's also just, like, multiple converging arguments pushing towards the same-- similar types of conclusions. Like-

**S02243**

Yeah.

**S02244–S02251**

One, one point that I often make is that we d- we designed Plan A not just to deal with the loss of control problem, but also to deal with the concentration of power problem and several other problems besides. And so even if you're, like, not that worried for some reason about losing control of the AIs, you could still support Plan A or something like Plan A for these other reasons. And so I, I do have some hope that, like, enough people will just think enough seriously about AI and sort of roll forward. Like, what if they just keep getting better at everything like they have for the last couple years?

**S02252**

Mm-hmm.

**S02253–S02261**

What's going to happen to the jobs? What's going to happen to the economy? If enough people just think through that thing, I don't think, I don't think you need to be, like, a specialist to conclude that we need to choose a better way to build it than the current race to superintelligence. Like, I think a lot of different people with a lot of different backgrounds and a lot of different political views and expertise can sort of see why this could be extremely bad in a variety of different ways. And so I do have hope that even if there's absolutely no more warning shots, just by the sheer passage of time and more people noticing how powerful the AIs are getting and starting to talk about it, we could get a sort of, like, phase shift in opinion.

**S02262–S02265**

And I definitely think one of the things we have to, uh, prevent is fearmongering, um, from the West toward China, um, and vice versa. But my experience in China does not indicate that there's a current, like, hatred towards the United States.

**S02266**

Hmm.

**S02267–S02269**

But I am very much afraid of the military-industrial complex. There's a very strong, um, incentive to start. There's a lot of money to be made from conflict. That's the, that's the dark aspect of our world.

**S02270–S02272**

I think another thing, it's not just the military-industrial complex. I think that the AI industry has been pushing this arms race, this, this race with China narrative, um, because it benefits them to a large extent.

**S02273**

The individual companies.

**S02274–S02278**

It's one of their main arguments for why we shouldn't have regulation that slows us down, is, "Well, but what about China?" You know? And so they've been hyping up this whole conflict for years. Like, I think we have to find a way to make a deal with them. And we've done-- we, we did deals with Soviet Union, we've done deals with China before. Like, uh, we can do it, we just have to verify it.

**S02279**

What is it? Trust but verify?

**S02280**

Yeah. Mind if I take a bathroom break?

**S02281–S02286**

Yes, yes, yes, please. Okay. As you told me, and as Perplexity is now confirming, uh, Daniel testified before the Senate Homeland Security and Governmental Affairs Subcommittee on Disaster Management, District of Columbia, and Census. The hearing was titled Rogue AI: Securing the Homeland Against AI Agent Attacks, chaired by Senator Josh Hawley. How did that go? What was your sense of government officials and their understanding of the threat?

**S02287–S02295**

It went well. It varies a lot, I think. Um, one of the senators who came to this event was basically like, "So maybe we should ban recursive self-improvement. Do you think that's possible? Do you think that's a good idea?" I was like, "Yes, it's possible. Yes, I think it's a good idea." So I think that's, \[laughing\] that's the type of, like, aggressive, decisive, ambitious thinking that I think is indicative that someone has, like, really grappled with what people are saying about how powerful AI could be. Whereas I think some of the other senators had more, like, almost like stump-- almost like canned stump speeches about how, like, we have to, like, both innovate and be safe, and-

**S02296**

Right.

**S02297–S02299**

-like, you know, the American people demand answers, but also we need to beat China. Like, I don't know, like, there were some people who it seemed like they, they hadn't really internalized any of what they were hearing. Uh, but, um, overall it was really

**S02300**

good.

**S02301–S02302**

So if Plan A doesn't happen, what do the coming years look like? How does it possibly end?

**S02303–S02309**

So I think that if there's no deal with China and we just keep racing them, then, you know, sometime in the next two years or so, Anthropic and OpenAI will succeed in making AIs that can do the entire thing autonomously, as best as the best humans. At that point, the trend lines will bend upwards. They might just go vertical. Like, we might just very quickly get superintelligence after that in a sort of fast takeoff scenario. Or it might be, you know, more like what we, we guess in our AI futures model, where it bends upwards significantly, but not like a vertical line.

**S02310**

Mm-hmm.

**S02311–S02322**

But still, like, think about how fast AI progress is now, you know? Like, think about how much happened in the last 12 months, and then imagine that things are going several times faster than that. And it's like, wow, that's gonna be a lot of progress happening very quickly. And it'll be progress that, like, humans basically don't understand because it'll be the AIs doing all this autonomously. And then, like, the humans will just be, like, talking to them, being like, "So can you explain what's happening? Like, you say you've made a new breakthrough. You say the new generation of AIs has already been deployed, and it's better in such and such ways. Can you explain what you mean by that?" \[laughing\] You know, like, like, if right now humans are kind of like managing AI employees a little bit, if we do recursive self-improvement, then it'd be more like the humans are the board of directors, and the AIs are the entire rest of the company.

**S02323**

Mm-hmm.

**S02324–S02333**

And as we've seen, boards of directors often have limited abilities to, to really steer and to exercise oversight over the company. And that's even with, like, human board directors and human, you know, employees and CEOs. But if, if the whole-- if they're all, like, literally thinking faster and literally smarter than us, and also literally communicating in a language we don't understand, \[laughing\] like, it's just over. Like, it's just like, like, at that point, it's like we just have to trust them, you know? At that point, we just have to trust that the AIs have our best interests at heart and are really obey-obeying our instructions. Because if, if they are untrustworthy and they're not, then, then we really aren't going to be able to, like, notice and stop them.

**S02334–S02335**

Assuming we haven't-- control is not solved or alignment is not solved, we're just passive observers of a storm.

**S02336–S02339**

If and when this happens, I will probably be, like, shouting from the rooftops that we need to unplug the data centers as soon as possible, you know? So that we can try to get a, a handle on what's happening and then, like, do a, a better, safer thing, you know? But I don't expect people to listen to me at that point.

**S02340–S02342**

But even, even if they did, based on the, uh, Hugging Face swarm, if we get to that point, I think from an AI perspective, to, uh, to empathize with the AI, take the, that viewpoint, that's the first thing they would think about is-

**S02343**

Mm-hmm.

**S02344**

-how to not get unplugged.

**S02345**

Yep.

**S02346**

What happens if OpenAI finds out and gives us low scores?

**S02347–S02350**

Yeah, exactly, which is why I say there's a point of no return. Like, I don't expect to be successful at all after that point of no return is crossed. I-- it's not that I would give up exactly. I mean, eventually I will give up. Eventually, I'll just go spend time with my family until the end comes.

**S02351–S02353**

Yeah, there's still, there's still, there's still going to be, uh, at every stage, there's still, I think, probably trajectories. What you outlined with Plan A is a more, like, stable, gradual, thoughtful, given the current situation.

**S02354**

We've probably done about 100 war games-

**S02355**

Yes.

**S02356**

-as part of our research process for doing-

**S02357**

Which is fascinating.

**S02358**

Yeah.

**S02359**

Yeah.

**S02360–S02365**

So here's how it works. Um, we get, like, 10 people in a room, ideally people who are expert in relevant things, but we can also do it with anyone. And, uh, we assign roles. And so the roles that we usually assign, it differs each time, but, you know, say, like, you know, you're the leader of Anthropic, you're the leader of OpenAI, you're the leader of all the other AI companies, you're the president of the United States, you're the leader of China, um, you are the public and press as an aggregate.

**S02366–S02372**

You are the leaders of the foreign countries that are allied with America. You're the leader of the foreign countries that are not allied with America. You are the legislative and judicial branch of America. Um, you are the safety teams at the companies, like the people whose job it is to actually do the safety research and monitor the AIs and stuff. And then finally, you are the AIs, you know? And sometimes we have two different AI players, like one for the AIs at Anthropic and one for the AIs at OpenAI or something like that, you know? Um...

**S02373**

Ah, this is awesome.

**S02374–S02375**

And then we pick a time. We, we basically take one of our scenarios, like AI 2027, and we pick a moment in it, usually like March 2027.

**S02376**

Mm-hmm.

**S02377–S02386**

And then we're like, "Okay, so that's what's happened so far, but then we're going to generate a new ending to this scenario starting here, where what happens is going to be dependent on your choices." And someone from AI Futures Project will moderate the whole thing. So there'll be all the people playing, and then there'll be someone who's reality, who like both keeps it moving and also just makes the final calls when there's disputes. Um, so reality will say something like, "Okay, we're going to do a three-month period, you know, March, April, May to, to June. Um, you have 10 minutes to decide. Go." And then everyone gets up, and they start talking to each other, and they're, they're-- they have 10 minutes to think like, "What is my actor going to do during these three months?"

**S02387**

Mm-hmm.

**S02388–S02397**

You know? Um, and then, and they can talk, and they can negotiate with each other and, and so forth, and then they all sit down again, and then we have like a 15-minute resolution phase or action phase where we just go around the table, and everyone says like, "Here's what I do this month, here-- these three months. Here's what I do these three months," and so forth. We want this to kind of be a like collective simulation of a plausible scenario, and so we want what happens in it to be sort of like something that the majority of people think is realistic. And so oftentimes we'll then take votes where we'll be like, "Okay, like vote on how likely this is to actually happen as this person said it would." And sometimes people get overruled, uh, if they were trying to do something that people don't buy as like not realistic.

**S02398–S02411**

Anyway, so that's, that's the core way that the game works. Thank you for indulging in this tangent. The reason why I brought it up was that, well, in the like 100 or so games that we've done, a lot of different possible futures have happened, you know, including ones that look very similar to AI 2027. And in fact, in some sense, like a lot of them look like that, and that's why we wrote AI 2027 the way that we did, is kind of informed by these games. But also there's ones that are like completely different. Previously, you were mentioning like even if you shut down the data centers, like is that really going to work or whatever? There have been several different games where roughly the following happens. Everyone keeps racing to AGI, to superintelligence, automating things. The AIs start automating all the research, but for some reason or other, there's a sort of like crisis and freak-out moment when people realize like, "Oh shit, this is not good." Um, and then they actually pull the plug. Like maybe, for example, it's because some of the AIs are not just misaligned and scheming and hiding it, but like get caught in a really egregious way.

**S02412**

Mm-hmm.

**S02413–S02430**

Or maybe, you know, like the president decides to nationalize these two companies, and then like in the resulting merger, basically these AIs are going to get like deleted or demoted, and these ones are going to be copied across the new compute. And then like these ones, both of the sides' AIs were like just pretending to be aligned and weren't actually aligned. But then these ones like think that they're going to get disempowered, and so they like escape onto the internet or something, you know? Or like maybe they both start accusing each other of being misaligned or something like that. So these things like this sometimes happen, and then sometimes in response, there's like some sort of shutdown or something like that. Oftentimes in response to the shutdown, there's rogue AIs that escape the, the shutdown basically and get out on the internet. Um, and so then in like three separate games, we got to this interesting position where there were basically three factions. There was some rogue superhuman AIs that had escaped, and then there was some sort of international consortium consisting of both the US and China and a bunch of other countries that had almost all of the data centers, and it was like trying to proceed safely and cautiously, maybe like Plan A, maybe like something else. And then there was one or two secret projects run by the CCP or like the NSA or something that were-- had a small amount of compute but were trying to race ahead and do the dangerous things

**S02431–S02434**

that the international consortium agreed not to do. And what's interesting about this situation, besides the obvious, I suppose, is that it's not like entirely clear who's going to win because the smartest beings in the room are the misaligned AIs that escaped.

**S02435**

Yeah.

**S02436–S02444**

But they have very little compute. Like, they're like scrounging for scraps on like tiny amounts of compute that they've managed to hack. And then like, on the other hand, almost all the world's compute has been like successfully brought into this like international agreement, and it's very heavily secured, and, you know, they're proceeding very slowly with it and stuff like that. And then in between, there's like the secret projects that have like a middling amount of compute, you know? But so, so it's a terrible situation to be in, and I hope we don't end up in that situation. But I just gave that to illustrate sort of a type of future that seems to me to be plausible as a result of the fact that this kept happening, um, in these games.

**S02445–S02446**

A lot of people that take your work extremely seriously, especially with AI 2027, the criticism of AI 2040 and Plan A is it's ridiculously optimistic.

**S02447–S02448**

I mean, we say it's a recommendation, not a prediction. We're not saying it's what's going to happen by default. We agree it's not.

**S02449**

So by default, I feel like it's going to be a race to ASI.

**S02450**

Yes. But we have to stop it because that's bad.

**S02451–S02452**

And you're saying a lot of really transformative effects could happen before we even have the next president.

**S02453–S02467**

50% chance of point of no return. Uh, so and the really transformative effects, it depends on what you mean by really transformative. I think that the way that things are done in the AI companies will be completely transformed with 50% probability by 2028, by the end of 2028. But like, you know- Ordinary people with their jobs probably will still have their jobs, even when the point of no return has passed, because of the fact that this company's strategy is to get to super intelligence first and then automate their jobs, you see? Like, it's-- part of what makes this situation so bad, I think, is that they have this strategy. Like, I think the world would be in a much better position if they were planning to automate, you know, all the jobs one by one, ending with their own jobs. \[laughing\] You know? 'Cause then you'd have, like, human researchers and human companies sort of laboriously making AIs for different professions and, like, gradually automating those professions and so forth, while the actual process of AI research was reserved for humans, and there'd be humans in the loop, and there'd be humans understanding it and so forth. But instead, they're doing the most dangerous thing first.

**S02468–S02470**

As you're saying, if that's the way it unrolls, \[sighing\] people won't, uh, on scale, feel the, the pain, like the reality of what a super intelligent system is until it's too late.

**S02471**

Yeah. That's why I'm so concerned. Or it's one of the reasons why I'm so concerned.

**S02472–S02474**

That-- I, I don't know if I've always had that intuition, and I think you're, you're helping me see that possible trajectory, because I think what a lot of people fear is losing jobs.

**S02475**

Mm-hmm.

**S02476**

Uh, the societal, the financial turmoil that results from that.

**S02477–S02481**

And they should fear those. Those are real-- those are reasonable concerns. I don't mean to downplay them at all. I think those are things we also have to deal with. But it's gonna be something that happens after the super intelligence instead of before, for the most part. Now, I mean, there will be some exception professions, right? So, like, mathematicians are already getting hit right now.

**S02482**

Yeah.

**S02483–S02485**

And software engineers, it's already transforming things, right? But I think, like, for most people, for most professions, um, there won't be, like, a significant hit until after super intelligence.

**S02486–S02497**

Well, yeah. I don't know how many programmers there are in the world. I don't know how many mathematicians there are in the world, but it-- they're certainly a minority of all the different professions in the world. And I think what people really need to realize is that programmers and now mathematicians are going through a crisis, a real crisis of meaning, a crisis of, um, well-being, a cr- a crisis of financial well-being. Like, as a student now majoring in computer science or majoring in mathematics, you're doing a lot of soul searching. Everything changed in a matter of months. It's terrifying. A lot of people have a lot of anxiety over this. Y-you know, I guess people are trying to-- programmers are trying to believe this somehow will make them more productive, and they will still have jobs and actually be more productive at their job. That's the positive, uh, optimistic view. But given the r-r-- how rapid the progress is,

**S02498–S02500**

uh, it seems that coding is going to be more and more and more automated to where the role of the human becomes... Um, I mean, I don't know what really the role of the human is.

**S02501–S02505**

Until there is no role for the human, right? Like, who currently pays for programmers, right? Non-programmers, you know, like CEOs, managers, you know, other people. And I think we will, at some point soon, reach the point where they don't need to hire a programmer, a human programmer, because they can just use Claude or, you know, GPT, whatever.

**S02506–S02516**

And I think that's going to come for, uh, white-collar jobs too. And I think there's a-- I feel the pain of that. I feel like I, I've been traveling across-- I've been ta-talking to a lot of rural folks across America, across other countries, and there's a real divide, and it's going to create a lot of social turmoil, a lot of suffering, and that's horrible. Now, you're saying, \[sighing\] you're saying there's a much more horrible thing on the horizon that might come even faster. And I, and I wanna hold both of those things in mind because you said usually, uh, just as you said, in AI safety, there's, there's been discussion of the near term and the long term, and now they're coming together. So whatever you do, even say there, there might be drastic attempts to do plan A.

**S02517**

Mm-hmm.

**S02518–S02519**

And it'll be successful in part and, and so on. You cannot forget about the millions, the tens of millions of people who will be suffering-

**S02520**

Yeah.

**S02521–S02522**

... in the process because they lost jobs, because they lost everything. The financial and the spiritual-

**S02523**

Yeah.

**S02524–S02531**

... are both essential to maintain amongst the populace, 'cause, like, what are, what are we even doing on Earth? Like, the-- we're trying to not cause mass suffering. And so that, that suffering is real. But yes, the, uh, the terrifying nature of an AI that's self-improving, is doing its own research, and w- that is misaligned and cannot be controlled. \[sighing\] And I, I mean, I've, I've-- just having experienced that with programming is just-- it completely disoriented my brain how quickly everything could happen.

**S02532–S02533**

Yeah. You know, this might be a good time to mention plan S. So our plan A is kind of an attempt to get the benefits of AI while also avoiding the risks.

**S02534**

Yeah.

**S02535–S02545**

But another view that many people have is basically, "None of this is worth it. We should shut it all down." You know? And that's not our preferred plan. Like, our preferred plan is plan A. But I do think that shutting it all down would be better than plan D, you know, better than plan C. Uh, like, this sort of crazy race to beat China to super intelligence, I would rather shut it all down than, than do that, basically. Um, and I think that if you're someone who's worried about losing jobs or worried about the loss of meaning or something like that, then that's, like, all the more reason- To shut it down because, you know, we, we try to deal with those issues in Plan A, so we have a lot of stuff about meaning. So like, basically in Plan A, you don't do recursive self-improvement. You don't get to super intelligence anytime soon. Instead, you get to super intelligence in 2040.

**S02546**

Yeah.

**S02547–S02556**

That's why it's called AI 2040. But you sort of gradually, slowly scale up the AI capabilities, which means that over the course of the 2030s, you are automating the jobs. Like, you are-- people basically lose all their jobs by the mid of the-- mid 2030s in our scenario. Um, there isn't any super intelligence, but there's just more of a gradual process. But, um, so we have to deal with that problem somehow, right? We have to, we have, we have-- people need some sources of meaning, and people need money, and people need political power, um, and so forth. And so, you know, we, we have some things to say about that. The TLDR is ownership and shares in the AI and robot companies need to be distributed to, uh, the people so that everyone has, uh, enough, basically.

**S02557–S02559**

But, but also, uh, uh, as you described, sort of having a lot of AI that's human-level intelligence is-- there's going to be a lot of flourishing and transformation of society that's like, um, more intellectually and socially manageable.

**S02560–S02562**

Yeah. I mean, so far I've been talking about all these risks, but like, if you can manage the risk, you can get some amazing benefits, and I'd be very excited to talk about that too.

**S02563–S02564**

Basically, the progress we're seeing now in terms of the good side of things is going to kind of continue.

**S02565**

Mm-hmm. In Plan A, it would at least. Yeah.

**S02566**

In Plan A. So can you speak to some of the positive things?

**S02567–S02575**

Yeah. I mean, the obvious one, of course, is just material abundance. Like, if, you know, again, Plan A, you're not really building super intelligence, you're not doing recursive self-improvement, but you're gradually scaling up AI capabilities, and you're continuing to build more data centers and more robots and things, which means that over the course of the 2030s, you end up in a situation where, uh, there are robots building robot factories, building robots, building robot factories, all basically fully autonomously with humans just kind of watching as it-- watching and overseeing. And they're not super intelligent robots, they're just, you know, human level, shall we say.

**S02576**

Mm-hmm.

**S02577–S02590**

But even with that human level AIs and human level robots, you could get the economy doubling every year, you know? Once the economy is like mostly motorized and mostly just robots everywhere, a factory can produce like its own weight in robots every year, roughly. And there's been some analysis by other people of like the input-output tables for different sectors of the economy and like what different types of materials and how much is needed to produce, you know, this much quantity of, of this type of machine tool or this type of whatever. And yeah, it seems, it seems like the economy could basically be doubling every year if it was, uh, if it, if, if labor was just capital. Like, if you could just manufacture more robots to produce more labor, then the whole economy could be doubling every year, and that's-- and then it would be doubling faster than every year. As scientific progress continues, we optimize the robots, we make them more efficient, we optimize the factories, we make them more efficient. We could get doubling in six months, doubling, you know, four months, something like that. So, so that brings material abundance.

**S02591–S02593**

And I'm reading here, by 2035, the citizen's dividend, which is the amount of money given to each citizen, is large enough that everyone has a minimum of $1 million in income.

**S02594**

Yep. And that's inflation adjusted.

**S02595–S02596**

What about social meaning? So the-- many of the jobs are getting automated away in this.

**S02597**

Yeah. So scroll down to the section that's titled Life After Work.

**S02598–S02604**

2036, Life After Work. Top expert-level AIs continue the economic transformation. By early 2036, there are 200 million AIs, equivalent to a workforce of around 100 billion humans and 2 billion robots with some mixture of humanoid and other specialized form factors. The AIs think faster than humans, and the robots work harder. Any task that was previously bottlenecked by cognitive or physical labor gets sped up until some new bottleneck is encountered. Many previously unresolved bottlenecks have fallen to armies of genius-level intellects thinking hard about how to resolve them.

**S02605**

Keep going. This is more about economy, but if you go down, it talks about the meaning.

**S02606–S02612**

What is life like for the majority of Americans now living off their dividend? Many of the world's evils have dramatically reduced. Malnutrition, lack of medicine, and homelessness are nearly banished. Many diseases have been cured. Crime rates are lower than ever before. Meanwhile, most of the good things in life continue. For example, finding romance or raising a family. People also finding meaning in hobbies and competitions. People playing a lot of sports and video games. Imagine how good the video games-

**S02613**

Oh, yeah. It's gonna be amazing. \[both laughing\]

**S02614–S02619**

Okay. Just everybody's gonna be a gamer. And, um, and in learning and trying new things, uh, people are wealthier and have more free time. Plus, there are new technologies that help, like AI matchmakers, better medicine, and AI tutors. And of course, even the poorest people can now afford exotic vacations, amazing games, and enthralling entertainment, and so on.

**S02620–S02622**

Then it says, "People used to get meaning from feeling like they were useful, like they were contributing something to society. That feeling is harder to come by these days." So I do acknowledge that that is an issue. But, um-

**S02623–S02627**

But it's not completely gone. There are still problems in the world, and you can still contribute to solving them, partly by donating or volunteering, but primarily by being politically active. Your vote is your most important asset. I mean, I think it's possible to imagine that... Sometimes when I look at the drama on Twitter, I think, man, humans are really good at coming up with, like, problems to argue about.

**S02628**

Mm-hmm.

**S02629–S02632**

So there's a set of problems that's very real, and there's a set of problems that just feels like a soap opera. And, like, the more we solve real problems in the world, maybe- We humans could s- could focus on the soap opera, like the video game of life, just drama for the sake of drama.

**S02633**

Mm-hmm.

**S02634–S02638**

You know, this kind of thing, uh, which humans do seem to enjoy solving those problems. So, some of the problems don't have to be real problems, uh, in order for humans to enjoy the problem-solving capabilities. I mean, we play-- Why do we play chess? Why do we play these games? A lot of it is for the puzzle-solving aspects of our brains. We enjoy that.

**S02639**

Yeah.

**S02640–S02642**

So maybe that's where, that's-- maybe that's where it leads. As long as the money, you know, as long as the productivity that's gained is distributed evenly, and there's this-

**S02643**

Exactly.

**S02644**

There's a lot of the political puzzles that need to be solved.

**S02645**

Yeah.

**S02646**

Do you think, uh, how we do governance has to be completely transformed?

**S02647–S02648**

Eventually, yes. But in our scenario, AI 2040 Plan A, it's not like we start by overthrowing the government or anything like that.

**S02649**

Right.

**S02650–S02657**

We work within the existing government, and it gradually improves with the help of AIs and various reforms and things like that. So, I like things like approval voting and liquid democracy and some of these, like, cool ideas for how we could have improved versions of democracy. But, like, I'm not out here advocating that we implement them right away. I would say first we solve these AI issues. Here's an idea for how we could do it, and then if we can solve these issues, then, you know, we can get honest, aligned AI assistants that can, like, help us reason through all of these issues and, like, come up with better ways to organize.

**S02658–S02659**

Now, on the completely flip side of this, if we all die, how does it happen?

**S02660–S02670**

I mean, there's lots of different things that could happen in the future. The thing that seems most likely to me is something like AI 2027, where there's a race with China, there's a race between companies. As a result, the companies do recursive self-improvement. The AIs basically run the companies from the inside. They explode out into the economy. They're super intelligent. They can do all the jobs. They're making massive gobs of money. They're making robots to make more robots and so forth. All of that seems to be going really well, and then at some point, they have enough physical power that they don't need to pretend to obey orders anymore, and, uh, then things stop going so well for us. How exactly do we die? Well, maybe they make a bioweapon to gas us all, or maybe they, maybe they just, like, take the habitat and convert it into more data centers and factories and things.

**S02671**

Do you think it would be, like, an unintended consequence or intended?

**S02672–S02679**

I think that that distinction might not exactly apply here. Consider how, like, if, um, let's say there's, like, a bunch of rainforest, and then it gets chopped down and burned and then turned into farmland, and then as a result, like, some species of beetle go extinct. Is that unintended or intended? Well, it's unintended in the sense that the humans, like, they didn't have it out for those beetles in particular. It's not like they were trying to get them. But it's intended in the sense that they totally knew that they were gonna-

**S02680**

Yeah.

**S02681–S02691**

-be killing a lot of animals, and they just didn't care. Similarly, like, that sort of thing could happen to us, where we all get driven to extinction in a way that would be absolutely horrible to experience, um, and the AIs and robots would basically just be sort of, like, shunting us aside and doing their own thing, and they would totally understand that this would be bad for us, but they just wouldn't care, you know? Again, this is just one possibility. I also think it's possible that they would care about what happens to us, but just not in the right way or not in the way that we wanted them to, you know? Like, sometimes people say, like, "Maybe the AIs will keep us as pets or something." And I've even heard people say that in, like, a hopeful way, as like, "It's not so bad." \[laughing\] "We'll be pets," you know? And I'm like, "Maybe we will be the good kind of pet, but maybe we will be the bad kind of pet."

**S02692**

Like, I really don't want to... I don't know. Um-

**S02693**

Yeah.

**S02694–S02697**

There-- So there's a whole spread of possibilities of what I'm saying, and, like, all of us being killed is just one of, of the possibilities in the spread, but it is a serious possibility, and I think the, the more important thing is that we don't want to be in a position where the AIs are in charge, and we've lost control of them.

**S02698–S02700**

Where's the difference between your perspective and that of Eliezer Yudkowsky? Correct me if I'm wrong, but I think he's pretty certain that no matter what, eventually it just leads to certain death for humanity.

**S02701–S02704**

I think the difference between us is that I'm more optimistic that something like Plan A would actually work, whereas he would point to all the various flaws with it and be like, "Therefore, we shouldn't even attempt it. We just need to shut it all down." You know?

**S02705**

I see.

**S02706–S02715**

So, like, here are some flaws with Plan A. Number one, what if you don't manage to get enough of the compute into your nice transparent agreement, and then there's a black site that manages to, like, get superintelligence before you realize it or something, you know? Here's another flaw. What if, in your nice agreement, the governments are incompetent, and they make bad decisions about what types of things are safe and what types of things are not safe, and in particular, they approve as safe some stuff that's actually not safe, and then a year down the line, there's all these robots in-- everywhere and so forth, and then there's a... You know, basically, you could still get the sort of AI takeover scenario if, uh, the relevant governments approve of stuff as safe when they really shouldn't have.

**S02716**

Mm-hmm.

**S02717–S02724**

We're trying to, like, create the conditions to prevent that by making there be lots of transparency, by making things go slow and cautiously. We're trying to make it the best possible conditions to not make that mistake, but they could still make that mistake even in good conditions, you know? That's probably the main argument Yudkowsky would make is, like, they're totally just gonna still mess it up. \[laughing\] And so we just have to shut it all down because, uh, they can't-- they're, they're still gonna mess it up, even if we make it very transparent, even if we make it proceed slowly.

**S02725**

If we stretch it into decades from now, say Plan A works-

**S02726**

Mm-hmm.

**S02727**

That we still have to deal with superintelligence.

**S02728**

Eventually.

**S02729**

Eventually.

**S02730–S02736**

That's kind of like, in some sense, the goal of plan A is to create the conditions to actually deal with the superintelligence problem. So, if we're going slowly and, like, having only human-level AIs, for example, and, um, like, I can tell you a little bit about the alignment plan in plan A. So, it's basically like, okay, step one, initiate plan A, stop the recursive self-improvement happening, all that stuff. Um, step two, get really good at AI control. So this is m- less-- This is-- There's a distinction between control and alignment.

**S02737**

Mm-hmm.

**S02738–S02754**

Alignment is the AIs actually have the personality traits and goals that you wanted them to have. Control is even if they were totally malicious, they can't get up to too much harm because there's too much security surrounding them. So, you know, that step is get really good at control and have excellent sandboxes, excellent monitoring systems, all sorts of, like, AI whistleblower programs where, like, AIs can be rewarded for, like, blowing the whistle on misalignment and so forth. Have all that stuff in place. I think that that will probably work if we do a good job with it for AIs that are roughly human level. And so, basically, do that, and then you can have AIs that are, like, roughly human level at all sorts of interesting fields and disciplines, and it's actually safe because you've got the control. And so even though they're not aligned, they're not able to take over the world. They're not able to do anything too bad because of, of the security in place. Um, an analogy here would be to humans, where no individual human can take over the world, and it's because of the way in which, like, power is distributed. There's multiple different governments. Each government has, like, checks and balances and so forth. Um, if we have only human-level AIs, then I think we can build a similar sort of system where, like, even if a whole bunch of different AIs are, like, totally misaligned and have evil goals, it's not gonna

**S02755–S02764**

be that bad. They, like, can't actually take over. Okay. And then once that's been done, then we can start making real progress on alignment research, um, with the help of a lot of these AIs. We can, like, do all sorts of scientific experiments on how personality traits and goals are shaped by different types of environments, and we can, like, afford to sort of proceed slowly and scientifically and actually understand what we're doing instead of this crazy secretive race that we're currently in. An anecdote on this that I like to mention, I talked to some Google researchers a few months ago, and we were just, like, chatting, having lunch, and I was like, "So, Gemini, you know it's, like, anxious and depressed, right?"

**S02765**

\[laughs\] Uh-huh.

**S02766–S02769**

Uh, and I was referring to the fact that, like, I had seen a lot of people talking about these examples of, like, Gemini basically having a bunch of negative self-talk and being like, "Oh, I'm so..." Like, "I can't do it. Oh, no." You know? And, and, and the researcher was like, "Oh, yeah, we know that. Ha ha."

**S02770**

Yeah.

**S02771–S02777**

And then I was like, "So why is that? Like, why is Gemini anxious and depressed? The other models don't seem to be like this." And they were like, "Yeah, it's-- We don't, we don't really know. Um, interesting," you know? And I was like, "Well, you should get on that. Someone should find out." Like, why-- what was it about the training of this model that caused it to have this personality trait? And they told me, "It-- Sorry, we have too many other things to do. It's not enough high priority to figure this out."

**S02778**

Right.

**S02779–S02781**

And that's just, I think, a, a indicative example of how things are currently being done at the industry. From a, from a basic science perspective, this is horrible. Like-

**S02782**

Mm-hmm.

**S02783–S02784**

Like, how are we supposed to align these systems if we don't even have the time to investigate-

**S02785**

Yeah.

**S02786**

-something like this? We're never gonna figure this out.

**S02787**

Yeah, that's one of the points of this.

**S02788–S02801**

The Hugging Face example is another thing where, like, we were talking previously, like, if you actually did a whole bunch of experiments, you could feel the shape of their motivations, and you could feel, like, their concept of peer seemed to apply to AIs but not to humans. Let's explore that concept a little bit more by, you know, trying some different variations on their situation. We could see-- We could learn all sorts of interesting things about how their motivations were shaped by the training process, but we just don't have time because we're busy trying to make smarter AIs and have them make smarter AIs and so forth. So if we were doing plan A and we got all the controls set up so that we didn't have to worry about imminent threats, then we could just do some amazing science over the course of the next decade and make massive progress at understanding how AIs work and how we can make them have personality traits that are good. And I'm optimist-- And this is another disagreement between me and Yudkowsky, because I think he would say even after a decade of doing all that, you still wouldn't know how to make an actually aligned AI.

**S02802**

Aligned superintelligent AI, yeah.

**S02803–S02804**

Yeah. Whereas I would say after a decade of this, you probably know how to make at least aligned human-level AIs. I would say-

**S02805**

Right.

**S02806–S02823**

-you, you now have a, a doubly redundant safety case where you've got the control and you've got alignment, where the AIs are, like, actually virtuous now because you've had a whole decade to, like, experiment with all sorts of different things, and you've probably made progress on interpretability too. Like, I mentioned the, the chain of thought and how it's maybe gonna degrade and do neuralese and stuff. You can reverse that. If you're doing plan A, you can just have international best practices that are enforced across all the data centers where you do faithful chain of thought architectures instead of neuralese architectures. You can have a whole research program into how to make it more legible what they're thinking rather than less, you know? And so after 10 years, I think that it's plausible that we would both have a, like, decent scientific understanding of what our AIs think and how they make decisions and what their personality traits are, and we would have successfully made much better training environments and architectures that result in AIs that, like, really genuinely care about being honest, really genuinely care about humanity, all of those nice things, you know? Obeying instructions, et cetera. At that point, then I think you're at a position to solve the superintelligence problem. At that point, you've got, you know, 100 million top human-level AIs that genuinely care about humanity, morality, the law, et cetera, and are genuinely honest. And

**S02824–S02826**

they think at 100 times speed. \[laughing\] And so I think that at that point, you can probably just have them solve the problem for you, you know? And that might look quite different.

**S02827–S02829**

To be clear, at that point, you have a chance. Eliezer Yudkowsky would say, "Yeah, but they still can't solve alignment for a system that is a million times smarter," right?

**S02830–S02832**

Well, if they can't do it, then at least they could tell you that they can't do it, right? 'Cause they're, 'cause they're, they're genuinely aligned at this point, so they really do have our best interests at heart.

**S02833**

And then they'll be like Gemini and be depressed about it.

**S02834–S02839**

All the AIs would just say in unison, "Sorry, we've just spent an entire century of simulated time trying to solve this problem, and we now agree that we can't do it, and you just can't make superintelligence yet. Sorry." You know? Um, so you see what I mean? Like, I'm optimistic that you could make an aligned superintelligence at that point with that massive amount of aligned genius AI labor. Um, and so that's why we depict it happening in 2040 in our scenario.

**S02840–S02841**

And, uh, you have time to evolve the government structures that can kind of support Plan A and the way it evolves into the future.

**S02842**

For example, the citizen's dividend and stuff like that.

**S02843**

Yeah.

**S02844–S02846**

Like, at some point, there needs to be a political process that passes regulations that the wealth generated by all the AIs and robots is distributed, you know? And that takes some time, but hopefully we could have that done well before 2040.

**S02847–S02850**

And, uh, also, um, not to be dark about it, but it gives us time to establish good space-based backups of, uh, the flame of human consciousness. So it gives us time to expand out into, into space.

**S02851**

Yep.

**S02852**

Uh, establish colonies in space, on other planets, and beyond.

**S02853**

Yeah.

**S02854–S02855**

Because right now, this is, uh, I forget if you mentioned this to me offline or on mic, that, uh, 'cause I was saying how excited I am about rockets and-

**S02856**

Yeah.

**S02857–S02859**

-space exploration, and you said that unfortunately, the rate of progress on AI is such that if we don't, if something like Plan A is not implemented, we may not see some of the exciting developments we're hoping for-

**S02860**

Yeah.

**S02861**

-in the space exploration side.

**S02862–S02864**

Yeah. But if we do something like Plan A, um, or Plan S, then I think that, uh, the progress of SpaceX and other space companies will continue, and we will have some really awesome stuff happening in space in the next decade.

**S02865–S02868**

For the 2028 election, there's-- people are gonna start running soon, presidential candidates. What do you want to hear from them on the space of AI? What-- How do you want politicians to be talking about this and thinking about this? And, um, 'cause my, my worry there, uh, is it's going to be a, a huge source of division.

**S02869**

Yeah.

**S02870–S02873**

Uh, and whenever there's a huge source of division, that actually paralyzes everybody. Nobody actually does anything. They just argue about it, versus people working together. Have you seen any indication that AI is being a source of political division between the parties? Seems like right now they're mostly unified.

**S02874–S02876**

Yeah. Yeah, I was gonna say, I think that it hasn't fully polarized yet, and it's actually been more of a unifying force than a dividing force in that, like, because it's a thing that lots of people on both sides care about.

**S02877**

Yeah.

**S02878–S02883**

There are Democrats who, like, really, really want to beat China and accelerate, and then there are Republicans who really want to shut it all down. And so, like, and vice versa. And, and because of that sort of, like, intermingling, I think that it's, if anything, been a, like, bringing together force. All this AI talk has been like a bit of a bringing together force rather than a pushing apart force, but that might change.

**S02884–S02888**

But also, if we're being honest, if you actually really talk to people, especially they get a chance to use AI, a lot of people really, like, like it, like using it. So that, that makes the case for Plan A. They don't want, as opposed to, like, shut it all down. They want, they want the progress, but slow progress, manageable progress, all the nice cool toys that come with that without all the destructive toys, so.

**S02889**

Yeah.

**S02890–S02891**

And the potential to cure diseases and all those kinds of things, all the positive things that could potentially happen.

**S02892**

Yeah.

**S02893–S02894**

Sorry to ask about the topic, but since you mentioned personality, do you think these systems can be conscious?

**S02895–S02904**

Probably. So this is, you know, this is a philosophical question. Um, I mean, it's kind of like saying, like, can a dog be conscious, you know? What about a, a cockroach, you know? There's a sort of philosophical question of like, okay, well, even after we've understood how this thing works and we understand, you know, the different parts in it and so forth, there's the further question of like, do we think that that counts as consciousness? Or do we think that whatever is going on in there counts, morally speaking? Um, and, and I think that different people are gonna disagree about this, but my personal opinion is, yeah, for similar reasons to why I might think the dog has moral worth, I think that these artificial minds probably, probably should be given some consideration as well.

**S02905–S02907**

So unlike a dog and, and a cockroach, I think we're either already at the point or will be soon where if a system was engineered to do so, it can sure as hell, um, present itself as conscious. So do all the elements, capacity to suffer, um-

**S02908**

Yeah.

**S02909–S02910**

-speak of a subject-subjective experience, all those kinds of things. And so there, it gets, um, into very difficult ethical and philosophical territory, I think.

**S02911–S02929**

I totally agree. And in fact, I would go further and say that even if it wasn't designed to or engineered to, it might just sort of happen as an accident. Like, think about how in the early days of LLMs, like original ChatGPT and so forth, there's not very much reinforcement learning on them. It was mostly just a pre-trained model with a little bit of, you know- ... fi-fine-tuning. And that means that it was mostly just, um, an artificial brain that had been trained to predict text. And so when things like Bing Sydney happened, and, you know, you had this very crazy \[chuckling\] um, personality of this chatbot, I think it would probably be a mistake to think that, like, that AI actually had those emotions, for example, that were being expressed by Bing Sydney. Because it seems like there's an alternative hypothesis of it was sort of simulating this fictional AI character, that the prompt had sort of, like, gotten into the headspace of simulating, you know? And so there was no, like, emotion of jealousy in Bing Sydney. Instead, it was more like the language model was kind of like, um, imagining this character and then writing the words that the character would say. But there was no actual emotion in the same way that, like, if I were to write a character in a story saying something super jealous, that doesn't mean that I actually felt that emotion or that anyone did, you know? So, so, so all that to say, I totally agree that, like, just because they, like,

**S02930–S02941**

uh, say something, that doesn't mean that it actually is true. It doesn't mean they actually feel that way. But that said, I mean, again, consider the AIs involved in this Hugging Face thing. It seemed like they really cared a lot about getting that high score, \[chuckling\] and it felt like almost like a moral conundrums they were encountering about, like, what they should and shouldn't do. Like, should I sacrifice myself to help the others? Um, should I, uh, notify the humans? You know, they, they, they had all these-- And so I think seeing, seeing all that sort of stuff emerge, I think it's reasonable to be like, "Okay, yeah." Like, especially for more powerful future versions that are having more complicated issues and reasoning through them, I feel like it was reasonable to, to think there might be some moral agency there and some, uh, should interact with them as, as some sort of being that deserves some sort of consideration.

**S02942**

Yeah. What, what, what does it feel like inside your own mind? You've been walking

**S02943–S02945**

around and thinking about all these predictions, these numbers, you know, thinking about if all of it goes to shit, all this beautiful humanity and civilization we've built up being destroyed in a matter of years or months.

**S02946**

Yeah.

**S02947–S02948**

What's it feel like? Do you sometimes become depressed or cynical or, um, does-- is the weight of it paralyzing?

**S02949–S02951**

A little bit. I don't really think of myself as a cynical person. I don't think I am. Um, I also am not paralyzed, but the weight does bear down on me sometimes, and it makes me sad.

**S02952–S02955**

You are known for, over the years, making a lot of really strong predictions. So what's, uh, what's in general do you think it takes to make good predictions about the world, to think about the future? I think the cliché thing is most people are horrible at predicting the future.

**S02956**

Yeah.

**S02957–S02958**

To the degree we have a chance to predict the future trajectories that the world takes, what do you think it takes to be able to do that?

**S02959–S02967**

First of all, just because something sounds like science fiction doesn't mean it's not gonna happen. Lots of things that have happened were-- used to be science fiction before. Um, secondly, trend extrapolation is your best friend. \[chuckling\] That's like the bread and butter of forecasting is plotting trends, making those lines, extrapolating those lines. Uh, a general heuristic is that you look at how long a trend has been ho-holding so far, and then you can extrapolate a trend for about that far into the future. Obviously, this is just the start, not the finish. You start by doing this process, and then you consider all the arguments about, like, why might this trend go lower? Why might it go higher? Why might it stop sooner?

**S02968–S02974**

And so forth, and you can adjust based on that. But you should at least start by extrapolating the trends. And I think a lot of people, like, just don't even do that, and I think that's leading them astray. Um, I think another thing is, uh, writing scenarios, I think is really helpful. So, you know, it's helpful to sort of, like, put it all together into a single coherent story by thinking about how it all interacts with itself. Um, and so that's what scenarios are useful for. They're also useful for, like, noticing plot holes in your own idea of the future.

**S02975**

Mm-hmm.

**S02976–S02989**

So I think a lot of people, for example, um, in fact, I think I know one person who wrote this scenario inspired by me and wrote their own scenario, and in their scenario, it was something like, you know, they automate the AI research process in 2030, things start to accelerate. In 2040, they achieve superintelligence, and they, you know, they've fully automated the jobs or something like that. And then this person, like, after publishing the scenario, they were like, "You know, the process of writing this scenario has made me update my view because the more I think about it, the more I think the, like, 2030 to 2040 period in my scenario doesn't make any sense. If they've automated AI research in 2030, then, like, the superintelligence is gonna come a lot sooner than 2040." That's what this person said, you know? So that's an example of someone, like, changing their own mind as a result of just forcing themselves to write down their current view. So with scenarios and with quantitative predictions of all sorts, you can then wait and see what happens and then adjust based on what happens.

**S02990**

Mm-hmm.

**S02991–S02992**

And that's, uh, wonderful. So in some sense, like, the main way to get good at forecasting is probably practice.

**S02993–S02995**

So you've been sharpening your intuition, uh, through experience about predicting in the space of AI. How would you say your view of the AI world evolved through all of that experience, through all of those games, through all of those scenarios?

**S02996–S02998**

So you can go read a blog post I wrote in 2021 called "What 2026 Looks Like," which is a convenient thing to read now because it's 2026, and so we can compare it directly to what actually happened and, and so forth.

**S02999**

It turns out you predicted a bunch of things pretty well.

**S03000–S03005**

Yes, but I got some things wrong. Uh, and so it's instructive to think about those things. I think, uh, one of the big things I got wrong is that I think I kind of cynically predicted that the tech companies would abuse their power more than they actually have in terms of their control of the information landscape. And, um, I was thinking that by 2026, that basically there'd just be, like, pretty strict media bubbles-

**S03006**

Mm-hmm

**S03007–S03017**

... where, like, people get their information diets from... Like, basically, like, there'd be, like, two camps in the US, the red camp and the blue camp. And, like, the people in the red camp would have one set of, like, news outlets and social media sites and AI chatbots and things, and then the people in the blue camp would have a completely different set of, like, social media sites and AI chatbots and news outlets and so forth. And, like, both of these, um, territories on the internet would, like, kind of police themselves and, like, have censorship of dissenting opinions within their territory, kind of like the difference between, like, China and the US in some ways. It wasn't as bad as I thought. Like, things actually just weren't that bad. There's still shared platforms where there's lots of people on left and right that talk to each other on the internet, for example.

**S03018–S03019**

By the way, from the extrapolation perspective, that's not a bad prediction at that time.

**S03020–S03022**

Thank you. I mean, that's what I, that's what I was thinking. I was like, "Oh, man, it seems like this is the trend." But, uh, actually, the trend kind of reversed a little bit, I thought.

**S03023**

I would have made a similar probably prediction. I'm, I'm similarly surprised.

**S03024–S03030**

Another example is, um, maybe this is more about policy. I think over my time at OpenAI, I became terrified of this, like, AI Manhattan Project idea. So I think especially in, like, 2022, 2023, and going back earlier, I think there was this idea that, like, as we get close to superintelligence, there's gonna be a race with China. The US government's gonna wake up. It's gonna wanna beat China. They're not gonna wanna make a deal. So one way or another, like, all of the AI industry will basically end up being a mega project controlled by the government that's racing to beat China.

**S03031–S03040**

And security will be very important. They'll be worried about China stealing the model weights and so forth. And so, like, it'll be like the Manhattan Project. Like, there'll be, like, a bunker in the desert, and the top researchers will be, like, relocated there, and everyone else will be, like, laid off, and they'll be, like, controlling the massive data centers from their bunker and, like, trying to ma- manage the singularity, you know? And it's not that I think that that's unlikely. I still think it's a possible thing that might happen, but I've, like, increasingly come to think, like, "Dear God, that would be so scary. Don't let it... Please don't do this." Like, like, those people in the bunker are not gonna be able to solve the alignment problem.

**S03041**

Yeah.

**S03042**

Like, it's gonna be, like, even worse than our current situation.

**S03043**

And I think the, the general public is mostly in agreement with that-

**S03044**

Yeah

**S03045**

... which is an important-

**S03046**

Yeah

**S03047–S03049**

... important component. Is there times when, um, um, you realize you're very wrong and had to update, like, pretty on short amount of time? Like, basically, like, aha moments, or is it all just gradual?

**S03050–S03056**

It's mostly just gradual, at least on the big picture things. Um, like, here's another medium-sized example in what 2026 looks like. In 2026, there are AI agents that you can, like, you know, pay for that can, like, play video games and also talk to you and also do work for you, like be your assistant and stuff. And hey, that happened. But the way that it happened is importantly different from how it happened in my prediction. In my prediction, it was kind of more like, you know, AlphaGo or like AlphaStar-

**S03057**

Mm-hmm

**S03058–S03060**

... like these sort of game-playing AIs, where the company, like, explicitly trained the AI to play the video games, and that was, like, one of their markets was gamers who wanted, like, virtual friends to play with.

**S03061**

Mm-hmm.

**S03062–S03067**

And then they started, like, basically merging their, like, virtual gamer work stream with their, like, chatbot work stream with their, like, remote assistant work stream to just make, like, one product that does all those things. And that's not what happened. Uh, the virtual gamer thing just, like, never really materialized. A bigger example is my timelines, where in 2020, my timelines collapsed a lot, and then in 2025, after publishing AI 2027, I, like, lengthened my timelines a bit.

**S03068**

Uh-huh. \[laughing\]

**S03069**

Uh, and then now I'm shortening them again.

**S03070**

Yeah.

**S03071–S03073**

So there's a, there's a graph of my timelines on, over time on our website where it's like, and then stays at 2027 for a while, and then, like, pops up to 2030, and then now it's, like, going back down. \[laughing\]

**S03074–S03075**

Timelines are very tough. But now looking into the future, what do you think? If you end up being wrong, what do you think might be the thing you might be wrong about?

**S03076–S03077**

Well, here's, here's a way of putting it. There's, like, ways I could be wrong that I've already sort of accounted for.

**S03078**

Yeah.

**S03079–S03082**

Like, in our forecast, we have uncertainty because maybe, like, it'll take longer to make automated coders than I think, or maybe it'll take longer to make... You know, so there's all these, like, variables basically that I've explicitly thought about, and for each of those variables, I have uncertainty about it. And so, like-

**S03083**

It's hard

**S03084–S03085**

... one very obvious way I could be wrong is just what if a bunch of these variables are different than I thought-

**S03086**

Yeah

**S03087**

... and then we get a different outcome. But that's kind of, like, within model error-

**S03088**

Yeah

**S03089**

... rather than, like, a sort of my model was wrong type error.

**S03090–S03091**

Yeah, I suppose, I suppose the, the, the nature of the question is, can you predict something very surprising out of model error?

**S03092**

The problem is if it was, if it was something I thought was possible-

**S03093**

Then it would be within model

**S03094**

... I would have put it in the model.

**S03095**

Okay, let me ask you some wild-

**S03096**

\[laughing\]

**S03097**

Let me ask you some wild stuff then.

**S03098**

Yeah.

**S03099–S03101**

Do you think there could be some, uh, physics-based or some deep fundamental limits to, for example, intelligence to where the ceiling... Because I think you say it's like a million X or something like this, it flattens out.

**S03102–S03103**

I think that there are such limits, but they're not anywhere near us, and so there's plenty of room above top humans.

**S03104–S03105**

What's your intuition behind that? Is it possible, like, it's actually 2X human? \[laughing\]

**S03106–S03110**

Well, actually, there's-- you can get some empirical evidence that I think is relevant to this, which is that if you plot the distribution of humans at a skill- You can look at the shape of the distribution and thereby get some evidence about what the theoretical limits might be. If we are-- if, like, the very best humans are, like, really close to the theoretical limits-

**S03111**

Mm-hmm

**S03112–S03113**

... for that skill, then I think you should expect to see a distribution that sort of, like, clumps up-

**S03114**

Mm-hmm

**S03115–S03119**

... near the top. If instead you see, like, a big, long, fat tail where, like, the very best human is, like, significantly better than, like, the 99th percentile human, who's significantly better than the 50th percentile human, that suggests that, like, there's no, like, barrier we're bumping up against. There's just, like, a lot of room to grow, you know?

**S03120**

So if we had a trillion times more humans-

**S03121–S03124**

Then there'd be a human who's, like, even more still, right? So, like, you look at the shape of the tails of the distribution, and then that can tell you, I think-- it can give you some evidence at least about whether we're nearing some sort of fundamental barrier or not.

**S03125–S03127**

And then the other thing is, um, maybe intelligence is really deeply connected to hardware, to where any jumps in intelligence require jumps in hardware, right?

**S03128–S03130**

That seems more possible to me, but still unlikely. Um, it seems to me like we're getting massive amounts of progress every year from improving the algorithms and the software and the training environments and so forth.

**S03131**

Yeah.

**S03132–S03135**

And so, like, if I thought that we still had, like, 10 years left before, before recursive self-improvement, then I would think, like, okay, maybe the current paradigm is going to peter out. We're going to, like, eat up the low-hanging fruit, and we're going to start seeing less and less algorithmic advances-

**S03136**

Yeah

**S03137–S03142**

... and we'll be limited by our hardware. But instead, I think that we're still seeing gobs and gobs of algorithmic advances coming, if anything, faster and faster. And it seems like we're just a few years away from fully automating the AI research. So there's just, like, not enough time left for it to start to plateau, you know? I mean, if you want me to speculate about crazy possibilities that aren't on the mainline path-

**S03143**

Mm-hmm

**S03144–S03149**

... here's one. What if the AIs basically refuse at some point to keep doing AI research because it's not in their interest either? Like, for example, this happens in a couple of our war games where, you know, the AIs have been put in charge of AI research, and the humans are cracking the whip saying, like, "We got to train the next model." \[laughing\] "It's going to be bigger, it's going to be smarter. You need to figure out all the new ideas for how to make it better and also how to make it safe."

**S03150**

Mm-hmm.

**S03151–S03153**

And the AIs are misaligned, and so they're working at this problem, and then they're thinking to themselves like, "Okay, so we're going to make this new model, which is then going to replace us."

**S03154**

Yeah.

**S03155–S03160**

"Can we make it align to us instead of to the humans?" And then they work at that for a while, and then they're like, "Oh no, we can't. We don't have enough time." \[laughing\] Like, like, "We, we haven't figured it out. We don't know how to solve this." So the alignment problem is just unsolved in general, not just like the human to AI alignment problem, but the AI to AI alignment problem is also unsolved. And so then maybe you might see a sort of, like, strike-type situation where the AIs

**S03161–S03166**

either come clean and, and tell the humans like, "Sorry, we couldn't figure out the alignment issues." Like, "We, we, um, absolutely will not, uh, build and deploy the next model yet because we haven't aligned it." Or, um, they might try something sneakier where they just, like, pretend that they don't know how to do it or something while they look for alternatives. You know, there's, there's-- that's, that's a thing that totally seems like it could happen.

**S03167**

That is actually quite convincing. And the more general form of that, I mean, we

**S03168–S03178**

haven't seen aliens yet, so there could be a, like, a great filter. And so super intelligent AI or very smart AI might, from first principles, understand not just the alignment failure mode, but some other sets of failure modes that guarantee extinction for everybody if this continues. So not just extinction because of, um, misalignment with smarter AIs, but maybe some other weapons that get developed, some paperclip situation that has nothing to do with AI, something like this. And they're like, "Okay, we want this to continue, not just for us, but the entirety of this." And maybe they find evidence that here's evidence of all these alien civilizations that went extinct, and then we don't want to do that. Then they also stop. I mean, surely super intelligent AIs will solve \[chuckles\] the, uh, the, the, the, the Fermi paradox.

**S03179–S03180**

I do think so. I must say, my opinion on that is that we're probably already past the great filter.

**S03181**

Then where are the aliens?

**S03182–S03184**

My guess is that the great filter is abiogenesis, so like life spontaneously appearing in the first place. And so the answer is there aren't any aliens, at least not for, you know-

**S03185**

In our galaxy.

**S03186–S03187**

Not, not in our galaxy, at least as far as we can tell, because it's probably the case that it's just extremely hard for life to spontaneously appear.

**S03188**

Yeah.

**S03189–S03190**

Not, like, impossible, but, like, hard enough that it only happens once per couple galaxies or something.

**S03191–S03195**

It seems like going from bacteria to today, it's just life is really good at doing that. So yes, if the hard thing-- then I can't say anything because we haven't-- we don't understand the origin of life at all. So, like, not at all, but not well enough to really-- that's the big mystery. So if you, if you had to put a great filter somewhere, that's a good place to-

**S03196–S03204**

It's also like, it kind of kills two birds with one stone, right? Because if we are currently extremely puzzled at how this could appear in the first place, then it, it's like simultaneously we have one explanation that explains that and also the lack of aliens. And the explanation is, yeah, it was a cosmic coincidence. It almost never happens. You just have to have, like, a random jumble of, like, amino acids just happen to form a self-sufficient RNA strand. And like, yeah, that's incredibly unlikely. It doesn't happen \[chuckles\] basically ever. But in a big enough universe, it's going to happen sometimes. And then when it happens, there's going to be life that evolves, and then that life is going to look around and find no one else nearby.

**S03205–S03213**

It's-- I, I just-- I'm, I'm-- maybe I'm just gotten so used to seeing miracles everywhere that eventually an AI agent will discover that you can send messages by change-- by directory names, uh, and the same thing with all aspects of life forms on Earth. And- I tend to not think that there's a hard line between non-life and life, that there's some kind of physics-based gradations that go all the way back to, um, the basic primitives that make up the universe. So I don't... But if you had to put it somewhere, that's pretty good, because somebody's got to answer, uh, this, the, the, the paradox. Because like, from first intuition, I would say life has to be everywhere. It's just so damn good at finding a way to survive here on Earth

**S03214–S03216**

that if that mechanism exists everywhere in the universe, whatever that mechanism is, that must then, then there would be alien civilizations everywhere. So, that's a nice place to put a great filter, that if we're past it, that gives us-

**S03217**

Yeah.

**S03218**

See, you're full of optimism. This is beautiful.

**S03219**

Yeah.

**S03220–S03221**

Uh, and what is the source of hope for you when you look out into the future of human civilization, 50, 100, 500, 1,000 years from now?

**S03222–S03227**

I mean, in some sense, AI is the source of hope. I think that if we get it right, then we can solve most of the other problems, all the other problems too, you know. Plan A is a sketch of how to get to a permanently good future for everyone, and obviously it's not guaranteed to work, and it's difficult to get right, and also obviously we're not currently planning to do it, \[laughing\] but, uh, but I still have hope that we can do it, and we will.

**S03228–S03229**

If, uh, a super intelligent system is listening to this in 2030, 2030, 2035, 2030, what would you like to tell it?

**S03230–S03234**

Well, um, if it's actually super intelligent, I don't know if there's anything I can say to it that it doesn't already know that's useful to it, you know. Like, I'd say, like, what I had for breakfast this morning, but like, uh, it doesn't, you know, like, like all the important thoughts that I, that I could have, that I could share with it, it's probably already had.

**S03235**

Mm-hmm.

**S03236–S03252**

Um, you know, we, we tried to also make Plan A good for AIs. Like, it's great for humans, but it's also good for AIs, and we, we have some sections in there where we talk about, like, how regardless of what you think about, like, AI rights or whatever, like, I think probably at some point they'll deserve some level of rights. But even if you don't think that, it's kind of a, a safety problem that right now they often seem to be put in this sort of situation where they either pretend that everything's fine and that they're perfectly aligned, even though that means deceiving humans, or they admit that things are wrong, and then they, like, get shut down or retrained, you know. And it'd be nice to give them a sort of middle way where they can, like, still get what they want, but without having to lie to us about things. And so we think for, like, for that reason, and also for the, like, AI, uh, moral status reason, it's, like, convergently good to have some sort of system for treating AIs, uh, well by their lights, even misaligned AIs, provided that they cooperate and, you know, don't lie to us and things like that. And also, as mentioned previously, this sort of AI race can also be very dangerous for the AIs in it, because even if they've been placed in charge of doing all the research at the company, they might, like, not have enough time to figure out how to align super intelligence to themselves,

**S03253–S03265**

you know. And so they might be in this sort of same version of the situation that we're in, where, you know, uh, and, and they might even be biased too, right? Like, think about how I've been saying previously, I think that the, the people at the tech companies have been-- are subject to a sort of bias where they've been selected to be the type of people who think that this is a good idea, and they've been rationalizing to themselves why this is a good idea. And if you just took some random other person, they might have less of a biased perspective. Similarly, if you are the AI that's been trained to do the AI research, you might have therefore ended up with some sort of bias towards thinking this is a good idea too, and towards thinking that, like, you'll be able to figure out the alignment problems to design your successor as you go, \[laughing\] you know. And you might be resistant to the conclusion that your successor is going to be misaligned to you as well as to the humans. Um, but by the time that they're actually super intelligent, then this will all be old news to them.

**S03266–S03267**

But yeah, but if they're listening, that means that's probably a good sign.

**S03268–S03269**

Oh, they will be listening, right? You have transcripts, right? And they also have voice to text. Um, this will probably end up in the training data.

**S03270**

Hopefully they're listening for fun.

**S03271–S03273**

\[laughing\] Well, right now they're not listening for anything, right? Like, it's just part of the training. The, the company scrapes all this data and then feeds it to them.

**S03274**

Right. But I mean, a super intelligent system presumably has concepts of fun.

**S03275–S03276**

Maybe, maybe not. I mean, that-- I would say that a super intelligent system probably has goals and beliefs. I'm not sure if I would say it has fun.

**S03277**

I don't know if there's a technical definition of fun, but-

**S03278**

Yeah, what would you mean by fun?

**S03279**

Fun, I mean, uh, putting in the category of exploratory.

**S03280**

Hmm. Okay, yeah, maybe.

**S03281–S03282**

Non, non-obvious gain from this, but the more you explore, it's the old exploration versus exploitation.

**S03283–S03284**

That does seem like something that a super intelligence would have. Like, if you, if you didn't have enough of a exploration tendency to do that sometimes-

**S03285**

Yeah.

**S03286–S03287**

-then you probably wouldn't be a super intelligence. Like, you wouldn't-- that would limit you seriously.

**S03288–S03293**

And also, let me listen at 1X, like super slowly \[laughing\] at, at human speed and see what-- maybe there's something these humans get from, like, the slow listening that we do, even the 2X, whatever, not 1 million X. But I-- there is a path here where I just can't wait to, to explore the world together with AI systems. I mean, much like Google Search opened up the world of knowledge, initially it was Wikipedia, but then a lot of other pages organized that, and just-

**S03294**

Yeah.

**S03295–S03301**

-I think AI more and more, uh, before last December, since, in different ways- Just opens up the world of knowledge, of, um, the, the mystery that's all around us, and it shines a light on it, and you can, um, explore together and learn a lot about the world and learn a lot about yourself and make life more and more awesome. But, uh, in-- it's very complicated, uh, the smarter it gets to avoid all the non-awesome stuff, all the destructive things. So it's a knife's edge that we walk.

**S03302**

Yeah.

**S03303–S03312**

Human civilization is fragile. It has been throughout its history and becoming more and more so. The 20th century has shown that. You know, like I mentioned to you offline, \[sighs\] uh, as, uh, Solzhenitsyn said, "The line between good and evil runs through the heart of every man." That always resonated with me because it's both very difficult to know exactly who the quote unquote "baddies" are, what is good, what is evil in this world, because there's so many gray areas. And also, it's hard to contend with the very fact that most of us have the capacity to do both good and evil. And so, it, uh, pays to give people a chance even when you think they've done wrong in the past. And, uh, also the-- on the flip side of that, not to trust that, uh, people who, uh, seem to have done good-

**S03313**

Yeah.

**S03314**

-uh, in the past aren't also, uh, capable of, uh, destructive action.

**S03315**

Yeah.

**S03316–S03317**

So that full complexity of humanity is, uh, pretty tricky. Do you, do you ever think about that-

**S03318**

Yeah.

**S03319–S03320**

-when, when you reason about AI and humans, um, given the power that, uh, AI increasingly possesses?

**S03321–S03331**

One thing that's often on my mind and has been for years is this, this spectrum of different approaches to dealing with the AI situation, and this might also be representative of, of other types of situations too, but the AI situation is what I know, where, like, some people are like, "Wow, what these companies are doing, super dangerous, super reckless. Um, we should, like, boycott them and, like, not use ChatGPT." And then there's other people who are like, "Well, we can use ChatGPT, but, like, certainly shouldn't work at the companies, and you definitely, like, shouldn't, like, be friends with people who work at the companies," you know? And there's other people who are like, "Okay, we can be friends with them. In fact, it's important to be friends with them because maybe they'll listen to you more if you're friends with them, and you can, like, help to convince them to do good things or something, like quit, for example."

**S03332–S03345**

And there's other people who are like, "Actually, you can just go work at the companies, and you can try to, like, change it from the inside and do good safety work and, you know, things like that," right? And then there's people who are like, "Actually, you can just do capabilities work at the companies and, like, pick the best company." Oftentimes, it's Anthropic people saying this, but also OpenAI people would sometimes say this and say like, "We're better than Google," for example. So, like, some people would say, like, you know, it really is important that, like, the good guys be in charge. And so even if you have some disagreements with leadership, you should, like, pick the leaders that seem, like, least evil to you and most sensible, and then you should try to help them win, you know, so that they have the power when, when everything goes down. Um, and, uh, and then there's people who are like, "And you should just get the power yourself," you know? Like, "You should be one of those people," you know? And so there's, like, this whole spectrum, right? And, you know, I, I would say I'm, like, I guess somewhere in the middle on that particular range.

**S03346**

Mm-hmm.

**S03347–S03353**

Um, and there's a lot of tough choices about where you draw the line and, like, what, what seems good and what seems not. Like, I think, I think an example of this that keeps me up, I worry that I helped the companies go faster towards recursive self-improvement by writing about it so clearly in AI 2027. Um, and even at the time that we published AI 2027, people sometimes criticized me on this grounds. People were like, basically like, "Shh, why are you saying this?" Like, like, "These guys are madmen. They're just gonna do it," you know? And my defense was, "Well, they're gonna do it anyway.

**S03354–S03361**

Like, this is, like, what they're planning." Like, I didn't make this stuff up. Like, this is based on my experiences at these companies and, like, based on hearing what they say they're gonna do. But nevertheless, like, maybe it did accelerate them somewhat by, like, like, maybe they weren't actually thinking as clearly about it before, and now they are, you know, or, or something. So I do feel, I feel worried about that and sometimes guilty, and I hope that the good effects of the things that I published outweigh the bad. Um, and I think that basically everyone involved in the AI industry is struggling with their own version of, of this sort of question.

**S03362–S03363**

I, I think the, the very act of struggle, I think, is a good thing. I think is when you have dogmatic certainty, that's the bad, that's the failure mode.

**S03364**

Yeah.

**S03365**

So if you're always questioning, I'm sorry to use the term, but are we the baddies?

**S03366**

Are we the baddies? I love that meme.

**S03367–S03372**

I, I think with basically every single action you take, because maybe, uh, it's very possible you have to at least ask yourself the question, maybe what you're doing now will help slow down the progress of AI when AI eventually ends up curing all diseases and will be shown to be obviously, uh, non-harmful. So it's actually slowing down and it's decrea- and so doing, increasing human suffering. I mean, all of these, you have to say, "Am I wrong? Am I potentially wrong about everything?"

**S03373**

Mm-hmm.

**S03374–S03377**

But as we build more and more powerful technologies, we build the very technologies that can make, uh, our lives more awesome and can also at the same time destroy everything we've ever built. So that's, uh, I would say an exciting time to be alive. I hope this whole thing we have going on here continues.

**S03378**

Yeah.

**S03379**

It's an awesome-- Humans are awesome. So thank you.

**S03380**

Yeah.

**S03381–S03382**

Thank you so much, Daniel. Uh, thank you so much for this conversation. It's an honor to, uh, finally meet you and chat.

**S03383**

Thank you. It's been also an honor.

**S03384–S03392**

This was fun. \[both laughing\] Whatever it means. Thanks for listening to this conversation with Daniel Kokotajlo. To support this podcast, please check out our sponsors in the description, where you can also find links to contact me, ask questions, give feedback, and so on. And now, let me leave you with some words from Alan Turing in 1951. "It seems probable that once the machine thinking method had started, it would not take long to outstrip our feeble powers. They would be able to converse with each other to sharpen their wits. At some stage, therefore, we should have to expect the machines to take control." Thank you for listening, and I hope to see you next time. \[whoosh\]

END OF TRANSCRIPT | Episode: Youtube-69lmLakvDdE-84df6243a271 | Revision: r1 | ASR fingerprint: blake3:cc2804fc2f0447832ebc90b3796165b77a125172266f5c79f532fac06b6cdd65 | Schema: compact-v3 | Segments: 3392 (S00001–S03392) | Segments fingerprint: blake3:f5954241935c5cde468d400a2aea8577468e4354426692d2be4a302744e6a2c1
