# Summary

Keith Duggar用有限自动机与图灵机的区别说明固定上下文带来的限制。Liron追问，这些限制在实际推理任务中有多重要，人脑又有何不同。Duggar估计人类丧失长远发展机会的概率约为25%至30%，他尤其担心人类滥用超级智能。两人还讨论不同目标能否催生相似的权力追求。

Source: https://lironshapira.substack.com/p/dr-keith-duggar-has-a-high-pdoom#transcript


---

# Dr. Keith Duggar has a high P(doom)?! Debate with MLST Co-host

Doom Debates · 2024-10-08

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_01** *00:00:00*

You have kids. I think they're relatively young, right? Yeah, one, three, and five. Okay. So I don't know what your plan is, you know, to kind of protect them. I don't have a plan.

**SPEAKER_00** *00:00:18*

Hey, everybody. Welcome to Doom Debates. Today, it's an honor to have a special guest, Dr. Keith Duggar from Machine Learning Street Talk. We're going to debate the issues that I raised in my previous episode where Keith was talking about how theory of computation relates to LLMs and whether LLMs can truly reason. He's been generous enough to say that he wants to push back with me live. He's coming into the lion's den. So before we get started, Keith, thanks for coming on. Tell us a little about yourself and your background.

**SPEAKER_01** *00:00:50*

Well, I have kind of an eclectic background. I think, you know, when I was a kid, I loved everything. I've realized now that my passions are really learning and problem solving. And so when I went off to school, basically, I just I looked in a book of the these, you know, top starting salaries for four year degree engineering majors. And the top two at the time were, I think, electrical engineering and chemical engineering. And so I chose chemical engineering. So I ended up studying that both in engineering. undergraduate and graduate school but over that period of time there was just more demand for software work so i ended up minoring in computer science and my research

**SPEAKER_01** *00:01:27*

really gravitated more towards applied math and and uh computation i became disillusioned with with the state of kind of let's say corruption and academic research so i became essentially like a failed failed academic. I just couldn't ethically do it. So I decided, hey, if I'm going to have to deal with corruption and politics, I'm going to go somewhere where that's just openly and explicitly the goal. So I defected to the dark side, went to Wall Street. I was one of the kind of evil rocket scientists or whatever for eight years or so. One day, my kids asked me what I did for work. And I said, Oh, well, I take other people's money and I move it around.

**SPEAKER_01** *00:02:08*

And every time I move it, I take a little bit. And they thought that was an amazing job description, like, you know, best possible job ever. But it got me thinking about just kind of how really empty what I was doing, you know, was. So then I went to Microsoft and did a bunch of research. you know, technology strategy for manufacturers, people doing real things. I met Tim there. So the co-host of Machine Learning Street Talk, him and I were both at Microsoft at the same time. He had this cool, like, paper review call that he had. I showed up there one day. We hit it off. You know, he built this YouTube channel that I was really lucky to be a part of. And that's how we ended up here today.

**SPEAKER_00** *00:02:49*

Awesome. Cool. Yeah, thanks for the background. I'm glad you found your way to computer science. For people who don't know, I studied computer science in college and then have been some form of entrepreneur or code monkey my whole life. Somewhat similar backgrounds. So, Keith, to kick things off, I think a lot of my viewers really want to know, what is your P-Doom?

**SPEAKER_01** *00:03:11*

Yeah, so when you ask me that, and by the way, I do not want to pretend I'm a doom expert, okay? I mean, I've gotten involved in these conversations lately, but I had to look up, okay, what does doom really mean, right, in that scenario? And I see it means sort of different things to different people. And so if I take it as kind of Bostrom's original definition, which is essentially we lose out on our, what do you call it, the cosmic endowment, right? You know, something really kind of catastrophic happens to the human race. I actually think it's 25% or maybe closer to 30%, but I don't think it's going to be due to a superintelligence. I don't think it's going to be directly due to a superintelligence that decides to

**SPEAKER_01** *00:04:00*

causes harm. I think it's much more likely that human beings are going to misuse superintelligence and kind of use it to destroy ourselves, if you will. We're already harming ourselves significantly by superintelligences, at least narrow superintelligences. So narrowly superintelligent Ad machines and attention, you know, grabbers and things like that. So, yeah, it's definitely something that should factor into our our politics and planning. And actually, one of the questions you had asked me, right, is whether I would sign that. that statement. And as soon as you you sent it to me, I'm like, absolutely. You know, I completely agree with it.

**SPEAKER_00** *00:04:45*

Right. Yeah. The the famous statement on AI risk from the Center for AI Safety, you know, mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks such as pandemics and nuclear war. So we had this conversation offline and I was like, what do you think of that statement, Keith? And Keith literally went on the website and signed it and showed me the email confirmation.

**SPEAKER_01** *00:05:08*

Yeah, yeah. I don't know if they're going to accept my signature. I guess, you know, I don't know if I'm important enough or big enough to add it to their document, but absolutely I agree with that statement and signed it. So thank you for pointing me to that.

**SPEAKER_00** *00:05:23*

I got to say, yeah, thank you for saying it. I got to say, Keith, I was pretty shocked when we talked offline and you told me what your PDoom is because have you ever said that on Machine Learning Street Talk? No.

**SPEAKER_01** *00:05:33*

So, again, this doesn't come up so often. And two things about Street Talk. So, first of all, it's a really contentious or maybe contentious isn't the right word, but this rancor that we talked about. Right. Like if you say if you get involved in this conversation, you know, you can definitely expect some abuse. Right. From from from any side. And so I think we sometimes tend to steer away from those particular areas likely where we'll get abuse as much as we can. But also a lot of times I'm there to play kind of a devil's advocate, right? Like to at least interrogate arguments or to expose what I see are maybe the weak points,

**SPEAKER_01** *00:06:20*

weak points of arguments. So I just think there's never been an opportunity for me really just to come out and state my own, you know, personal position on it until now, you know.

**SPEAKER_00** *00:06:30*

fascinating the other day i was talking on my podcast about like a taxonomy of doomers and it starts with the first tier which is like you know alias rudkowski miri which i kind of count myself in that tier but then we talked about people like dario amadei who seem very cheerful seem very normal they're working on ai like everything's fine but you might call them closet doomers Right. Like you never know that underneath the, underneath the surface, they have like a 25% P doom. Right. What do you think, what do you think about that? Do you think people should wear doom on their sleeve a little more explicitly?

**SPEAKER_01** *00:07:03*

Uh, well, I mean, I think, I think more attention is, is obviously being directed towards, towards doom. I mean, it's almost, you know, phrasing it in terms of, of doom is maybe part of the problem, honestly, because, because. Doomerism is nothing new, right? Like there's been all kinds of, you know, the Mayan calendar sort of spells doom and, you know, some religious rapture is coming and it spells doom. And so I think in a way it almost kind of tarnishes the conversation because it gets associated with things like that, you know? So apart from that, it absolutely needs to be a big part of our conversation. Like maybe it should be called, you know, AI harm.

**SPEAKER_01** *00:07:47*

Because I think almost nobody could deny that AI is harming us, you know, now. I mean, it's, you know, if you've watched The Social Dilemma, right, the great documentary, like, you know, it's harming us now. And these tools will continue to get more powerful. If they're misused, the harm will increase. So I think, I don't know if people should wear doom on their sleeve, but people should absolutely be talking about the harm that AI is doing now and how

**SPEAKER_00** *00:08:15*

it can get much, much worse. When you say AI is harming us now, would you still say that it's net positive? Oh, boy.

**SPEAKER_01** *00:08:27*

That's a tough question. That's a tough question. I think that's a really tough question. I think I would say yes, but that may just be my bias for working kind of closely adjacent to it or in AI. And I think it may also be my failure of imagination to imagine alternate worlds where there was very less AI. So I honestly can't answer that question, but You know, there's a great uncertainty there. I just think it's inevitable. So I don't think there's any way for us to put the genie in the bottle. And so we have to wrestle it.

**SPEAKER_00** *00:09:08*

Well, this has gone in an unexpected direction because if you ask me whether I think AI is net positive, I'd be like, yeah, definitely. It's great, right? Like I use AI products all the time and like, okay, sure. Yeah, there's like some deep fakes coming out and we got to deal with them. But like in my mind, I think that it is just increasingly positive until we reach some threshold where it becomes uncontrollable or too destructive. And then at that point, the graph kind of shifts from like up, up, up to like permanently down. That's how I see things.

**SPEAKER_01** *00:09:35*

Well, you could entirely be right about the net positive of AI. I think that's probably maybe even the consensus. I'm just saying I haven't done that analysis, and I haven't even really looked at an analysis of it. So I just don't know. And... And I do agree, again, that there will come a point where these tools, well, let's just put it this way. They're going to become increasingly, increasingly powerful. There will be an increasing chance for harm and misuse. i don't think there's going to be this this fume event of super ai which i think is maybe what you have in mind there and then we can get into you know later i think

**SPEAKER_01** *00:10:20*

after we clear up some of the turning things yeah why i think that um but i i don't think it changes the policy implications which is we have to we have to take this seriously we have to invest uh, money into it. You know, we have to tax the industry to have enough money to do that. We have to put in place mitigation. So I, I have a lot of agreement actually with Joshua Bengio. So he, I think he called himself, um, uh, maybe a doom agnostic or, or something like that. But, but because of the, the probability of it and the uncertainty of it, he, you know, he advocates for these mitigations, planning, taking it seriously, et cetera. I think that's probably where I would put myself.

**SPEAKER_01** *00:11:02*

Though I think I actually have a slightly, I'm less agnostic. I think human beings are absolutely capable of destroying ourselves, and we're already in that situation, and we should try to back out of it and not get into it with super, super intelligence either.

**SPEAKER_00** *00:11:17*

Awesome. And by the way, Yasuo Benjo is on record implying that he has a 20% PDU, so that checks out that you're in the same ballpark. We're slightly more pessimistic because I think I said 25, maybe 30, right?

**SPEAKER_01** *00:11:32*

Like, for example, there were some estimates that the Cuban Missile Crisis basically was, I mean, it varies between 5% and 50%, but I think Kennedy was around a third of a chance that that could have gone wrong, right?

**SPEAKER_00** *00:11:47*

Yes, absolutely. That's not good. So, Keith, I think this is a major point of consensus between our two worldviews, which is it sounds like you don't think that humanity has plot armor, right? You think that we're allowed to die, correct? Like the author is allowed to kill us. Oh, yeah.

*00:12:02*

100%.

**SPEAKER_00** *00:12:02*

Okay. Right. Because I've definitely heard a lot of people. Yeah.

**SPEAKER_01** *00:12:06*

Let me just say, not only are we allowed to die, actually one of the other sides of this debate is if we don't develop super intelligence that we can adequately have aligned and controlled, we will die. I mean, we need super intelligence to escape all the various cosmic death timers that we're on. So it's a funny thing. We have to straddle this. We have to walk this tightrope.

**SPEAKER_00** *00:12:36*

It's a great point that on a billion-year timescale, everybody's a doomer. I mean, it's just an obvious scientific theory that, you know, the sun is not going to make the Earth habitable in a billion years. Right. So the only question is, the question is when, not if, right?

**SPEAKER_01** *00:12:51*

Yeah, when, not if. You know, I agree with Elon Musk. We have to become a space-faring, you know, civilization. We're going to need superintelligence for a bunch of tasks. And sure, on a billion years, you know, the sun's going to turn into a red giant and engulf the earth or whatever its fate. But I think there are even shorter term things. You know, there are things like blowing ourselves up with nuclear weapons, some jerk getting enough ability to, you know, print a pathogen that kills off a lot of people, billions of people maybe. I mean, there's a lot of ways in which we can die. Yeah.

**SPEAKER_00** *00:13:29*

Okay. All right. So now let me try to find a major disagree because it sounds like we've hit on so many points of agreement. Like we both agree human existence is kind of fragile. Doom is a question of when and not if. Nukes are super scary. We might nuke ourselves. You know, we might pandemic ourselves to death. Like I think we agree on all these background assumptions. And we also agree that it all nets out to a pretty high PDU. I mean, you say 20 to 30. I say 50. I'm happy to just say 20 to 30. I don't think there's that big of a difference. It's not like I have a lot of digital of precision when I say.

**SPEAKER_01** *00:13:58*

It certainly doesn't change the policy implications.

**SPEAKER_00** *00:14:01*

Yeah, exactly. That's right. So let me try to dive straight into trying to get you to disagree. I think the heart of the issue is you kind of make claims about a boundary of what LLMs can and can't do. And I don't really see it as a hard boundary. I don't have that same confidence and crispness that you seem to bring to the table. So do you want to just repeat the claim that you made on your podcast about what's the current boundary of what LLMs can do?

**SPEAKER_01** *00:14:30*

Sure. And we have to be we have to be a bit precise here because LLM now has come to mean a variety of things, OK, to to a variety of people. And so let me just be more specific about What I mean by LLM, OK, is, you know, so to me, an LLM is a single neural network that has a finite context window that's run either once or auto regressively. OK, until it generates some some stop token itself until it outputs sort of an end of end of story, you know, token token, if you will. Okay, so just let's accept for now that's my definition of LLM.

**SPEAKER_01** *00:15:21*

Okay, those things, okay, are finite state automata. And primarily the reason why is because they have this finite, you know, context window and a finite sort of set of neurons. So they can only explore kind of a finite set of states. And therefore... they belong to a class. And this is where I have to be super careful. And I kind of want to slightly reframe what I talked about in machine learning and street talk for this conversation, because you have the background to get it. And I think it actually be clearer for other people is that, you know, by historical accident, okay, the field of computer science, refers to machines, you know, all the time, right?

**SPEAKER_01** *00:16:07*

So there's finite state machines or automata, there's Turing machines, et cetera. Okay, and why is that? Well, it's because those were the machines, and these are nomological, you know, or nominal definitions of a machine. They're not physical.

**SPEAKER_00** *00:16:22*

I think I know what you're getting at, right? Are you going to, like, talk about, like, lambda calculus?

**SPEAKER_01** *00:16:27*

Well, no, what I was going to say is, you know, they're, they're called machines. Okay. But what's actually more important, like the more important thing to focus on is these classes of algorithms. Okay. So you have algorithms, which we can just call finite state automata algorithms. And then outside of that, you have, you know, context free grammars, push down automata. These are algorithm kind of classes, right?

**SPEAKER_00** *00:16:51*

Right, right, right. So computability theory divides functions into these classes based on whether they're computable by certain models. So I'm following you, yeah.

**SPEAKER_01** *00:17:00*

Yeah, yeah. So it's not like what I'm trying to say is LLMs are limited because they've got finite memory, and of course you could just go get more memory and add it. What I'm saying is that the class of algorithm that we end up training on LLMs belongs to the class of finite state automata. And therefore you can't just give it more memory. So for example, if we, if we suppose we have an LLM and we go try to do some, you know, some problem that I claim it can't do, like give me the nth digit of pi. All right. So somebody, hey, everybody, I've got an LLM. It gives you the nth digit of pi. Cool. Somebody comes in and asks for whatever the, you know, one billionth

**SPEAKER_01** *00:17:40*

digital pie and it runs for a while and maybe it gives the wrong answer or it outputs a token that says, hey, I've run out of memory, give me more memory. You can't give it more memory because in order to expand its context window, what you have to do is retrain it. That's just the way in which we construct these LLMs and the way in which we train them. So I'm not saying that a neural network, so a Turing machine, a thing that can run algorithms of a more powerful class of algorithm, it's actually, and I really hate saying it this way, like it's just, but it literally is just this, it just doesn't do justice to Turing and the real genius behind this revelation.

**SPEAKER_01** *00:18:25*

It's just a finite state automata that has a unbounded read-write tape, okay? And I am not trying to say, and in fact I've said in the show more than once, that that finite state automata that's sitting there as the controller of a Turing machine can in fact be an NNN. It can be a neural network. It can be an LLM. It can be whatever, right? Right. I'm just pointing out that it has to be able to utilize this unbounded read-write memory. And every time people have tried to train them to do that, they've failed because we just don't yet have the optimization methods, the training methods to search the space of Turing-complete algorithms efficiently.

**SPEAKER_02** *00:19:09*

Okay.

**SPEAKER_00** *00:19:09*

I want to give you some credit where credit is due. I'm going to concede a sense in which I agree you're right. And furthermore, I'm going to concede a sense in which I was wrong. I feel like it's like so rare in debates for somebody to call themselves out and be like, I was wrong. That's like something missing in debates. So, but yeah, so I will give that to you. You deserve it. So here's the technical point that I messed up on last podcast. I was saying that if you look at something like GPT-4, where it just starts printing out output tokens, the claim that I made was if you just let it keep outputting token after token and you don't put a maximum limit on how many tokens it can output,

**SPEAKER_00** *00:19:45*

I incorrectly said before that you can model it as a Turing machine because you have this unbounded output tape. My mistake was when I thought of it looking back on what it's already written, I forgot about the finite context window. If it only has a finite context window, then the output tape isn't really infinite from its perspective because it can't look back infinitely far. It can only look back, whatever, a million characters back, and then it forgets what's before a million characters back. So it has this limited window. And the problem with a limited window is when the output tape gets really, really long, What you end up seeing is you get cycles because there's only like two to the power

**SPEAKER_00** *00:20:22*

of a million possible states that a million size memory can be in. Right. So you ultimately get a cycle. So I absolutely concede that's not a Turing machine. That's a finite state automaton with a pretty generous finite memory size. But like I was wrong. You were right. Fair enough. Okay, yeah, sure, sure.

**SPEAKER_01** *00:20:42*

I mean, I appreciate that. So, I mean, look, I don't mind being wrong either. You know, in fact, it can be kind of fun, right? Because we learn new things and really, like I said, my passion is learning. So I really respect that you said that. And I think more of us should, you know, more of us should absolutely just be like, it's not... you are not personally a bad person because you disagreed with somebody and they happen to be right you know i mean it happens folks like it's better just to oh cool i didn't know that and then just move on right and let's let's make progress

**SPEAKER_00** *00:21:17*

let's advance that's right losing points in an argument happens guys okay but now i want to come come back out swinging because i still feel like i'm right in spirit okay now that i've conceded the technical point In the example I used with like a million bit context window, that's a large context window. That's a million bits of state. I mean, two to the power of a million is much larger than the size of the universe, right? So like in practice, when you're doing anything useful, like when you as a human are thinking, do you really ever use more than a megabyte of context?

**SPEAKER_01** *00:21:48*

Well, let's, I mean, maybe let's shift away from humans and just talk about our machines that we have now, because there it's really kind of crystal clear. You know, so for example, you know, if you're a scientist at Los Alamos and you're trying to do simulations of... you know, these nuclear weapons, for example, that we've built and put all over the world that could kill us, right? You're going to be having terabytes of processing, right? I mean, even if you want to play a decent video game, okay, you're going to need 32 gigabytes of processing. So I think my pushback would just be that. Yeah, so I think my pushback is just that, look, I get it. There's tons and tons of very awesome things you can do with a megabyte.

**SPEAKER_01** *00:22:36*

I'm just saying it just as a matter of empirical fact, many scientific and business and economic problems that we're trying to solve, they require more memory, you know.

**SPEAKER_00** *00:22:47*

Yes. I mean, you're absolutely right. But I mean, you use factoring as an example, right? If I gave you a pencil and paper and I said, Keith, factor this six-digit number, right? So you'll get it eventually with a pencil and paper. In the entire process of you factoring that number, what would you roughly estimate? How much of that paper are you going to use in terms of bits of information? It seems like a lot less than a megabyte.

**SPEAKER_01** *00:23:08*

Well, I don't know that I've used factoring as an example because factoring is actually, you know, factoring a number is something that you can do with, you know, reasonable amounts of memory, right? Because you can do it very slowly. You can just sort of go through and try kind of all the prime factors. And as long as you can just perform the factoring calculation on a 256-bit number or whatever. I think examples I've used are like arbitrary precision numbers. you know, math and these, these things come up. So they don't come up in a lot of our everyday experiences. Tim, Tim challenged me this on, you know, on the, on the discord. He's like, okay, LLMs can search program space, right?

**SPEAKER_01** *00:23:47*

Because they can output programs. Give me an example of a program that, you know, that can't be, can't be output by GPT, whatever its current sort of maximal non-repeating output is. And I said, okay, anything larger than its, than its window of stability, like how about the Linux operating system? Because the Linux operating system is a massive, many, many megabytes of characters, right? And okay, fine, it can't output an operating system, but it can still do a lot. And I'm like, but see, these matter, right? Like these things are real programs that matter. But of course, you're right in the sense that there are many, many, many things that we care about.

**SPEAKER_01** *00:24:28*

many important problems that don't require those extreme amounts of memory. But if you were a superintelligence that wanted to take over the world and develop your own science and defeat the entire combined power and capability of humanity, you're going to need more than a megabyte of memory, a lot more.

**SPEAKER_00** *00:24:48*

Yeah. Okay. Fair enough. But let's keep it to simpler examples first. Remember you had this really interesting puzzle at the end of your episode a couple weeks ago. I don't want to repeat it now, but it's the one with like the rotating pillar. And it was fascinating. I tried it myself and it made me feel dumb for a little while because it was like so perfectly set up as such a simple puzzle. And yet the answer took me like an hour to finally get. But even though I used my whole human brain, right. And, and you showed how today's LLMs couldn't do it. Right. So you, you, that was a nice separator right between AIs and humans for today. I don't think that I used a megabyte of space during my thought process.

**SPEAKER_00** *00:25:27*

No, no, no, not at all.

**SPEAKER_01** *00:25:28*

Not at all. So yeah. And, and, and there, there, I was making, um, a different point, but okay. So. What I was talking about, my intuition, let's say the intuition that led me to think that that particular problem, and by the way, it was just the first, the first problem I tried. Okay. So there's, there's something about my intuition, you know, that's right here. Like I understand that LLMs where they currently have difficulty is they have difficulty in, um, computations that need to unfold precisely over. windows. Okay. Like I can't, you know, right now, right now, let's say it struggled like this, this column problem sort of,

**SPEAKER_01** *00:26:14*

you know, has five steps. It can be solved in five steps or at first I tried to give it some leeway and let it do it in like eight steps. And that just made it like more confused. Right. So, so, uh, it can unfold over only five steps. Right. But these five steps have to happen. precisely and they're, and they have to happen in a dependent order in which they can, uh, in order to be a solution. Right. And I just thought, Hey, maybe it'll have a problem with this. Right. Because of that, that structure of the problem, we try it out and it had a problem with it. I am not, so there will be GPT-O something that I would bet could solve this problem because it's a,

**SPEAKER_01** *00:26:53*

it's a sort of, you know, very finite number of steps, right? Like it's just five steps. I would hope that that 03 or something like that, we'll be able to solve this problem.

**SPEAKER_00** *00:27:02*

So do you think that this particular example that current LLMs are failing on, does this illustrate the profound insight that you're trying to share that current LLMs are not Turing machines or is this illustrating something else?

**SPEAKER_01** *00:27:21*

it's kind of illustrating, it's illustrating both elements of Turing machines, but on the other hand, any finite problem, you know, can eventually be solved by finite. I'll tell you what it's illustrating is, so I get a lot of pushback actually internally, even in the MLST community about, okay, fine, right? Like these things are not Turing machines, but it just doesn't matter in practice. It's just, it's irrelevant in practice because all the, Right. So all the problems I care about, and this is what I, this is my argument when it comes to that, which is, okay, I think it does matter in practice and I'll tell you why, which is on the one hand, you have a class of algorithms,

**SPEAKER_01** *00:28:01*

say those outside of finite state automata that can sit there and iterate on an unbounded you know, amount of memory, the critical thing there is not so much that it's a potentially infinite amount of memory, it's that the amount of memory is variable. It doesn't know ahead of time how much memory it's gonna need. It gets a problem in, maybe it needs 500 kilobytes, maybe it needs a megabyte, it doesn't know in advance, right? So it has to have this capability to kind of go back and forth and perform these computations. And if instead you try to decide ahead of time, right? Like how much memory do I need to solve all the problems I care about? Okay, what you end up needing is an exponentially large amount of memory, right?

**SPEAKER_01** *00:28:41*

So you can probably remember from computer science that every time step that you allow, you get an exponentially larger number of states, right, that you can explore because you always just want like a factor more, you know, sort of per time step, right? And so therefore, any circuit that we try to build in this way, like as these finite state machines, is going to have this exponential blow-up problem, which means the depth at which they can kind of think, right? The more you want them to think, you need exponentially more circuits per time step, you know, if you will, right?

**SPEAKER_00** *00:29:17*

Right. I mean, yeah, if you model it as one big circuit, but, I mean, isn't there an element of recurrence? I mean, we're looking at the model of, like, it's outputting tokens. Yeah, but it gets to read what it outputted, so...

**SPEAKER_01** *00:29:28*

Well, that's exactly the whole innovation, if you will, behind 01, right, is allowing it more time so it could do more with its, and maybe even off. Yeah, go ahead.

**SPEAKER_00** *00:29:40*

I'm just confused because I think you just invoked this mental image where a single circuit to do a computation has to grow exponentially larger with the length of the computation. But in the case of an LLM, it's not a single circuit. It just feeds back the current state of the tape into the original LLM. So you don't have to keep growing the circuit. You just keep having the circuit process the tape.

**SPEAKER_01** *00:30:01*

Yeah, yeah. So first of all, it is a single circuit. Like that was my definition of LLM, right? Like it's finite state automata that's run autoregressively. So it's a single circuit that's run on this tape with a finite context. So I wasn't quite done. So I'm just saying, I'm saying to people like, A, if you try to take an algorithm that's a higher class than finite state automata and project it into finite-state automata, it grows exponentially, okay? Okay, I understand. And OpenAI knows this, and that's why they're like, okay, we're going to start doing more inference time compute. This way we can do more with... So any particular circuit of a given size,

**SPEAKER_01** *00:30:42*

if you can train it to run iteratively for a period of time, you can do more. Right.

**SPEAKER_00** *00:30:47*

And so I think I get what you're trying to say. And I think I agree with your technical point, which is that if you wanted to ask GPT-4 a factoring question, right, if you wanted to input a 10 digit number and you wanted the zero shot output, right, you wanted it to just give you the answer on the first token, then you're correct that assuming factoring is NP hard, then you just need an exponential size circuit. Right. Is that basically the point you're making?

**SPEAKER_01** *00:31:13*

Well, if you want to do it in one shot, you need an exponentially large circuit. If you allow it to iterate for every kind of number of iterations you do, you cut that down by a factor, right? But then my point, which gets to the kind of rotating pillar problem, right? and is that we haven't yet mastered this ability of training an LLM that can reliably operate over longer context windows. It sort of approximately operates over longer context windows. And so if you give it a problem that requires these sort of multiple precise steps, Those are the types of, or one class, that's one class of problems that it will struggle with,

**SPEAKER_01** *00:31:59*

was really my only point in that teaser. And actually, by the way, Yudakowsky makes the same point. He was asked in an interview maybe a year ago or something like that, Are LLMs the path to AGI? And the point he brings up is, well, they're not reliable enough to be. And it's kind of the same point I'm making here, which is if you have to unfold your computation over a bunch of steps and each of those steps is unreliable, the longer it is, the more likely you fail.

**SPEAKER_00** *00:32:30*

Right. So I still think that when you use computability theory to analyze what LLMs can't do because of their finiteness compared to a Turing machine, when that's the type of analysis you're doing, I think you could just do that exact same analysis about human brains. You could just say, hey, look, human brains can't really think because they're just finite state automata, right? A human brain can only ever get into a finite number of states, correct?

**SPEAKER_01** *00:32:58*

Well, so let's remember, and this is why I desperately want to reframe this in terms of algorithms rather than the machine, you know, it's, it's sort of, and again, it's really just, if you're in the know and computer science, like this never really causes a hiccup, but when you're trying to communicate externally, it does, which is of course my brain is a, you know, finite mass and has a, you know, more or less constant number of neurons, et cetera, like what's up here. in machine sense, like, or in physical sense is finite, but it's running an algorithm. It's running an algorithm from the class of Turing complete algorithms in that it can use external memory.

**SPEAKER_01** *00:33:42*

So I can go grab a stack of paper. I can write down some symbols. I can use a chalkboard. I can use all this kind of stuff. In LLM, like the physical brain there can, could do, could do the same thing if we knew how to train it.

**SPEAKER_00** *00:33:56*

Could do. Okay. Let me also, let me ask you from this angle, just in terms of like, I still want to pick at your, you know, finite versus infinite automaton versus Turing machine distinction. Let me ask you this way. Sure. Imagine the smartest human alive, like Terence Tao, the mathematician, let's say. Terence Tao can get a lot done in one hour, right? Like people report, they give him like their hard PhD problem and he's just like, oh, here's the answer, right? And oftentimes it takes him less than an hour. In that one hour, does Terence Tao really need more than a megabyte of working memory?

**SPEAKER_01** *00:34:29*

Well, to be honest, I've forgotten what the numbers are, you know, in a human mind. I think it's a lot larger than that. I think it's more like petabytes. Right. But, uh, you know, I don't know. I mean, he definitely doesn't need, he doesn't need, um, he doesn't need an unbounded amount of memory. It appears if he's able to do it all in his head. Right. I'm sure there are things though, that, that he does that require paper. Like I'm sure whatever he's working on.

**SPEAKER_00** *00:34:57*

Okay. But what I'm saying is like, if you just model a one hour Terence Tao system, isn't that just a finite state automaton?

**SPEAKER_01** *00:35:08*

As long as it's not using external resources, it's, you know, yeah, but the algorithm he's running is a Turing complete algorithm, not a finite state automata algorithm. Does that make sense?

**SPEAKER_00** *00:35:20*

I mean, but that's what computers are in real life, right? Computers are finite state automata that LARP as steering machines.

**SPEAKER_01** *00:35:27*

Right. So this gets back to what I tried to point out earlier is the focus right now that you're on is on the machine rather than on the algorithm that it's running. Right. And I'm trying to say it's not so much the machine that matters. It's the algorithm that's running on that machine. And and so, you know, if I just imagine the old days, right, where I've got a machine, whatever, a Turing, let's call it a Turing machine, a giant box. OK. And there's two classes, not two classes, but let's just only consider two classes of algorithms that can run on there. finite state automata algorithms and Turing machine algorithms, okay? And it has a tape deck. I know that the finite state algorithm will never ask me for another tape because

**SPEAKER_01** *00:36:14*

it's just an algorithm that only needs like this finite amount of memory. Whereas the Turing machine is gonna say to me, I need another tape. Put it on there. Add the next one. Add the next one. Go back to the previous one. Go back to it. So it's not the physics of the machine. It's the nature of the algorithm that's running it.

**SPEAKER_00** *00:36:33*

But if we talk about it from a complexity theory standpoint, like I'm going to ask Terence Tao a question.

**SPEAKER_01** *00:36:38*

Complexity or computability? Which are we on?

**SPEAKER_00** *00:36:40*

Yeah, I'm actually going to shift to complexity a little bit. Okay. So, yeah, so if we talk to Terence Tao, He's not going to spin off an algorithm that requires an exponential search, right? He's not going to do two to the 100 operations during the one hour office hours that you have with him. So if we just know that whatever he's going to do is a reasonable like polynomial time or just like, OK, I gave him like a kilobyte of input and he's going to give me like a few kilobytes of output and he's not going to spin off any super long process. It's just like, yes, you can say, hey, if we generalize the class of functions that he's doing, it needs infinite memory.

**SPEAKER_00** *00:37:18*

But realistically, you just need an hour of Terrence's time. You just need a few sheets of paper. You just need a few Google queries. You don't need anywhere near infinite memory.

**SPEAKER_01** *00:37:28*

I mean, I feel like you're just trying to say we can do amazing things with a finite amount of memory. And I don't deny that.

**SPEAKER_00** *00:37:36*

Well, what I'm saying is just like the distinction, like when you try to use computability theory to say that LLMs are only finite, I'm really struggling to understand how that exact same claim doesn't apply equally well to Terence Tao's brain.

**SPEAKER_01** *00:37:49*

Because he's running an algorithm that he has demonstrated empirically, in fact, can go and access as much external memory as he wants to. LLMs cannot do that.

**SPEAKER_00** *00:38:03*

I have one more angle to throw at you. Let me go to the next angle. You take the LLM and you give it access not to full Python, but just to a single hash table, an arbitrarily infinitely growing hash table. As it's writing, it can just say, hey, remember this, remember this, or even simpler, it doesn't even explicitly have to ask to remember there's a special token it can output where it just says like revisit and then a token index and then next on the tape will be written what was in that previous token index right so now it just because of that we just smashed through the context window limitation because it's able it's now able to effectively look back on the tape if it wants to so with that

**SPEAKER_00** *00:38:41*

simple modification does that just completely make your argument irrelevant

**SPEAKER_01** *00:38:46*

No, it just makes it some different architecture where in which it is Turing complete. So if you can do that, so if you can modify an LLM to access, you know, just some lookup store, you know, Azure Table or whatever, right? And take advantage of it, like actually take advantage of it algorithmically.

**SPEAKER_00** *00:39:08*

Now you have a Turing machine. I mean, you're calling it a different architecture, but like I could just go to the opening a opening API right now and just patch together something where I can explain to GPT. I can be like, hey, by the way, feel free to write look up open parentheses 55 if you want me to print the next token for you, if that's going to help your thing. So I can basically explain the game to GPT and I can also implement it and I can do that all in like 15 minutes. Right. So when you talk about a new architecture, it seems like a slight modification.

**SPEAKER_01** *00:39:38*

It's a slight modification to the architecture. Getting it to do something useful with that new capability is the problem. So, I mean, sure, you could go do that, and then when we try to get it to, for example, solve the pillar problem, it's going to fail.

**SPEAKER_00** *00:39:52*

Right. So imagine I make that augmentation, and then now I'm going to ask it to factor a number, and I'm going to tell, you know, don't use Python. You have to use pencil and paper, but if you need to use the special lookup feature, you can. What is it going to do? It's probably not even going to bother using the lookup feature, right? In what sense? It's going to do what? Give you a Python program that it asks you to go run on a Turing machine? No, no, no. Imagine I say, hey, go factor, you know, 100,579, right? Factor that number and don't use Python. You have to do it using quote unquote pencil and paper. And if you ever use too much paper and you need to go revisit a previous token that

**SPEAKER_00** *00:40:28*

you've outputted that's behind your context window, you know, in the output stream, it's more than a million tokens back or whatever, then here's a way to do it, right? Just the one augmentation I'm giving you. If I give it that input, I would just expect it to take a stab at the factoring problem using a small amount of memory and not even bother to use this new capability I'm giving it.

**SPEAKER_01** *00:40:49*

I mean, that could be your expectation. Go try it.

**SPEAKER_00** *00:40:53*

No, I could try it.

**SPEAKER_01** *00:40:54*

My expectation is, you know, my expectation is, and again, I don't focus on factoring because factoring, I talk about things like, let's say, arbitrary multiplication of two integers. So, I mean, today, if you give it, If you get, it's, you make your modifications, okay, to 01 or, or whatever. Okay. And it's, it's not allowed to go run a piece of Python code on a Turing machine. Like, of course, now we have a Turing complete system, but it has this, you know, hash table of yours, right? This little database that it can write to and look up or whatever. It's going to fail to do the multiplication. It's not going to fail because in principle it will always fail.

**SPEAKER_01** *00:41:32*

It's going to fail because it wasn't trained to be able to utilize that that store right and that's going to be where the challenge lies let's talk about

**SPEAKER_00** *00:41:42*

that in a second but like this thing i'm trying to say now right this this hypothetical i'm trying to set up i mean isn't this supposed to be like super useful i mean can you think of a specific problem where this new capability now that it has this revisit function like which specific problem is it now going to be able to do now that i've solved your whole issue right your whole issue was it didn't have access to an infinite tape well now it does so what can it do differently

**SPEAKER_01** *00:42:05*

Are you asking what it, what O one specifically, or what a hypothetical thing that we train to utilize this, this new architecture could do.

**SPEAKER_00** *00:42:15*

Okay. So I, I think the claim you're making is like, if, if I'm just, let me summarize you. You're basically saying, okay, if you give GPT, uh, GPT four, oh, not even oh one, let's just say four. Oh, you give that GPT this ability to revisit tokens, but it's probably not going to get much value out of it because it didn't have it at training time, but if it added a training time and we change the architecture of training, suddenly you're going to unlock more intelligence or eventually somebody will unlock more intelligence. Okay. So that's basically your claim.

**SPEAKER_01** *00:42:43*

One, 100%.

**SPEAKER_00** *00:42:44*

Yes.

**SPEAKER_01** *00:42:45*

Okay.

**SPEAKER_00** *00:42:46*

Okay. I mean, one thing that comes to mind for me is if you go to Terrence's office and you're like, Hey Terrence, you know what? I'm going to give you, um, I'm going to give you, here's like an extra stack of paper to work with beyond like the five white sheets of paper that are on your desk. He's pro don't you think he's largely just going to be like, I can do it in five pieces of paper for many problems.

**SPEAKER_01** *00:43:04*

Well, again, for many problems, absolutely. So there are, there are many, there are many useful and interesting problems that can be solved with, let's just say small or whatever amounts of, you know, Terrence, you know, Terrence, uh, what's his last name again? Terence Tao, I hope I'm saying that right. Terence Tao, okay. So whatever amount of memory he has plus five sheets of paper, there's tons and tons of problems, okay, that that system can solve under those constraints. There are more problems it can solve if it has 10 sheets of paper. And there are more problems it can solve if it had, you know, 100 sheets of paper. More problems it could solve if it had a very large database.

**SPEAKER_01** *00:43:43*

And here's the really cool thing. You don't have to retrain Terence Tao. Because Terence Tao is running an algorithm that can already utilize unbounded external memory.

**SPEAKER_00** *00:43:54*

I just, I don't feel like I've ever used more than a megabyte of working memory to do anything in my life. What about you?

**SPEAKER_01** *00:44:01*

Oh, so working memory, I don't know, probably not. I mean, again, I'm not an expert on neuroscience. External memory, 100%, because I've written, you know, so for example, I've written large, large bits of software that are larger than that. And I have to go back and revisit this file and rewrite that one and coordinate it with some other file. And so there's this large expanding, you know, mass of spaghetti code, right? That's much larger than what I can hold in my head.

**SPEAKER_00** *00:44:29*

Okay. And you agree that that's what you did is analogous to giving an LLM, let's say Python, right? And I think you've said, okay, yeah, if you give an LLM Python, then I can't make a confident claim on what kind of computations it can do. But because it wasn't really trained with running Python programs, it's probably just not going to be good at it, even if computability theory says that it could do it, right?

**SPEAKER_01** *00:44:50*

Yeah, yeah, that's, that's right. So, I mean, if you give, if you give an LLM, uh, if you give LLM Python plus a machine that can run it on, on there, you know, you give it a Turing machine. So you have an LLM and it has a Turing machine and it can run stuff on that Turing machine. Then that's a Turing complete system. Um, the difficulty is in training it to. Got it. To take advantage of that.

**SPEAKER_00** *00:45:12*

Yeah.

**SPEAKER_01** *00:45:14*

Okay, one interesting... And I think we will do that. So that will happen. You know, I mean, well, I mean, you know, people will get to the point where, and again, this is why I like to think about in terms of the algorithm space, right? So we will get to a point where we can efficiently search over a much larger space of algorithms, including algorithms, you know, outside of FSA.

**SPEAKER_00** *00:45:37*

Okay, so you can factor numbers using pencil and paper, you, Keith. What was your training process? Like, did you really need a training process that was like Turing complete and use unbounded memory to train you how to factor numbers?

**SPEAKER_01** *00:45:53*

Well, evolution's already baked in, into me, the recursive mind. So, I mean, like this, this is the, the important thing about Turing, you know, Turing machines is that they're, another way to think about them is that they're recursive, recursive, recursively enumerable, you know, computations, right? And so that's already been baked into me by evolution. So I just had to learn how to adapt that inherent capability to factor numbers or to multiply them as the case may be.

**SPEAKER_00** *00:46:23*

Okay, it seems like when we factor numbers as humans, we just, I mean, there's fancier algorithms to do it, but let's say we just learn the algorithm of, like, try to divide by 2, try to divide by 3, try to divide by 5. It's like, okay, we learn that algorithm.

**SPEAKER_02** *00:46:34*

Up to the square root of the number, yeah.

**SPEAKER_00** *00:46:36*

Right, exactly. So we learn that algorithm, and then we just do it. So, like... We didn't really need a feedback loop where like some long process played out and then like updated our weights. It's more like, okay, this is what factoring is. Here's an algorithm we could run. Let's run it. But it sounds like you're trying to draw a distinction that like the reason LLMs are stumbling on factoring is because their training process didn't include a feedback loop after running Turing complete programs, right? So it seems like there's a disconnect here.

**SPEAKER_01** *00:47:06*

Why is there a disconnect? It seems kind of obvious to me. So again, human architecture already has baked into it this recursive mind, this recursive capability to use external memory. What I'm saying is LLMs, they don't have that, and we don't know how to train them to have that capability yet. And so I don't see the disconnect. It's just like, yeah, they can't.

**SPEAKER_00** *00:47:34*

Okay, if I asked GPT-4 to factor a six-digit number, I asked, factor 301,701 without writing code. And this is GPT-4-0. It said, the number 301,701 can be factored into its prime factors by manual steps. Check if it's divisible by small primes starting with 2. Since it is odd, it's not divisible by 2. So first of all, it's following the first step of the algorithm perfectly. And it kept going and going. And, um, I think in this case that actually got the answer, right. Uh, which is, which is rare, right? It gets it right. Like one out of 10 times, a lot of times it makes a mistake. Um, but my question to you is, is, does this represent your claim about how,

**SPEAKER_00** *00:48:13*

like, in this example, do you think that it could do a better job if something at its training time had a Turing complete feedback loop or like explain what's needed to make this example go better?

**SPEAKER_01** *00:48:28*

Yeah. So it, it definitely, you know, could do better if, if at a training time, um, it had access to, to a, so here it generates to you kind of a program. I mean, you, you asked it not to write code, like maybe, um, uh, Like what's the right way to say this? How about we just say like it can generate code just to make it a bit more, you know, because these steps or whatever that it's outlining might as well just be specified, you know, in Python. So more like let's say it can generate limited code. So code that's clearer than English, okay, but it's saying like basically like it's putting out all the steps. You know, it can do arithmetic and sequence or something.

**SPEAKER_00** *00:49:08*

Yeah, like what if you as a human get to punch in, you have a four-function calculator, so when you need to do your trial division, you can just use your calculator. Right.

**SPEAKER_01** *00:49:15*

There you go. So some small set of operations, okay, that it can do. And so if during training time, right, we gave it a bunch of problems, you know, here, factor these numbers, here's the right answer, okay, and we allowed it to... generate code, go run the code on the Turing machine. Okay. And then if it, if it got the right answer back, it would remember, or that would be one of its samples in training that this, this is the kind of code that gave the correct answer. Okay. I 100% believe that if it had that at training time, it would generate, it would do better on this task. So it would generate code that was more reliable, more correct for larger numbers of

**SPEAKER_00** *00:49:57*

Wait, but if we're talking about writing code, that's a solved problem, right? I mean, the reason I said don't write code is because if I let it write code, it just writes the correct code to factor a number. So don't you think we should analyze the problem without writing code?

**SPEAKER_01** *00:50:09*

sure but i mean we're writing something like step that's why i said like some limited steps like you can divide you can do this you can't just write a piece of python code that says like call you know lib dot you know yeah okay numpy dot

**SPEAKER_00** *00:50:22*

factor right oh god you know this would be fascinating maybe i can ask in a real time here so what if i go to gpt and i basically ask it like don't write code except if you want to do division how about that

**SPEAKER_01** *00:50:34*

Well, I mean, just tell it basic arithmetic operations. Right, right, right. Like the only code that you can do is basic arithmetic operations, yeah.

**SPEAKER_00** *00:50:42*

Great, okay.

**SPEAKER_01** *00:50:43*

And then see if it can give you a working factoring piece of code. And of course, these kind of problems, right, are talked about in elementary school. So I'm sure it will find lots of examples online, right?

**SPEAKER_00** *00:50:59*

Yes. Here, I just told it, factor 301701, but don't write code, except you can use simple bits of code to do basic arithmetic. Yeah, there you go. All right, so first it's trying to do trial division by two. It hasn't even written any code yet. It's just starting to do trial division. It claims it's divisible by three. I mean, it has the confidence to try to do math without writing code, so that's interesting. You know, a lot of times it's overconfident about that kind of thing. Let's see. So it said three is a factor. Let me see if I got that right. Uh, it did so far. So without writing any code, it just happens to be right. Like maybe this exact problem was somewhere in its dataset.

**SPEAKER_00** *00:51:38*

I'm going to tell it to please continue. Cause it just factored it into three times 100,506 down. All right. So it's continuing. That's interesting. So it hasn't written any code yet. Um, but like, I, I guess, you know, I can't get it to write the right amount of code, but like.

**SPEAKER_01** *00:51:54*

Well, I mean, look, I'm just trying to make a very simple general point, which is if you want any machine to be better at any task, but let's say in this task, you know, writing algorithmic steps to factor numbers, you need to give it that in its training data, right? And you need to give it that capability of training time.

**SPEAKER_00** *00:52:16*

So I feel like GPT-4-0 understands factoring as well as I personally understand factoring, right? If you want me to factor something, I'll try writing Python. If I can't, I'll take out a piece of paper and I'll try doing my own manual division. The only difference is that GPT-4-0 just can't actually do division reliably without a calculator. That's the only difference, isn't it?

**SPEAKER_01** *00:52:41*

I mean, in a simple case, right, like factoring, where it, I mean, there's plenty of examples for it to have learned from on the internet, like how to factor all kinds of factoring algorithms, Wikipedia's, you know, written about it, all this kind of thing. Sure. I think what I'm saying is that if you want it to be able to write general purpose code, right, or to be able to solve more general classes of coding problems, and in order to write Turing-complete, you know, programs, that needs to be baked in at training time. Like, we have to actually give it that capability and examples so we can learn to optimize, you know, for that skill.

**SPEAKER_00** *00:53:23*

Yet let's try to find an example of a specific problem where GPT-4-0 stumbles on it today. But if something in its training was somehow a more Turing-complete feedback loop, then we should think that it'll do better. Because I think that's an interesting claim you're making. It doesn't make sense to me, but I would love to work through an example.

**SPEAKER_01** *00:53:44*

I mean, and none of the examples I've given, you know, already are helpful, like arbitrary digit multiplication or, you know, that's not helpful.

**SPEAKER_00** *00:53:55*

So the input is like, here are two numbers, just multiply them out. Nth digit of pi. Nth digit of pi. Is that not helpful? So if you want an AI or a human to calculate the nth digit of pi, I think GPT will understand probably better than I do what algorithm you should run. So isn't it already trained correctly to get the nth digit of pi if it knows what algorithm to run to get it?

**SPEAKER_01** *00:54:19*

It depends on, on, on what we're talking about. Like, cause you know, any, um, I, I feel like where we want to get to eventually is, is we're talking about super intelligences, right. And, and sort of general intelligences. And so any, any problems that are very well represented in the training data set are kind of sort of beside the point, right. Cause, cause, cause then you could accuse it of being a stochastic parrot. Um. Yeah, because it's just giving you the basically it grabbed the code from Wikipedia and gave it to you like the article on, you know, you know, how to how to calculate the integer to pi.

**SPEAKER_00** *00:54:57*

Right. Yes. But, you know, just to frame the reason why I am drilling down into this. Yeah, what we're trying to get to. Yeah, and I do think this is productive because the larger point I'm trying to make is when I see human brains think, it really seems similar to me from a theory of computation perspective as when I see LLMs think. And the only difference I see is just one of degree, like the LLM was thinking great, but then it messed up. Why did it mess up? I don't know. But the type of thinking it's doing seems very similar. But then you're saying, no, no, no, it's so different because at training time, it didn't have the feedback of what would happen when an algorithm with an

**SPEAKER_00** *00:55:36*

arbitrarily long tape runs. And if you're making that claim, if you think that you see a difference in the fundamental nature of the thinking, I would like to just work through a good example to illustrate your point.

**SPEAKER_01** *00:55:49*

Well, so, I mean, you've said so yourself, and everybody notices this, and OpenAI notices this, which is that beyond a certain kind of point, they just start to break down. So they have this problem with long-term stability, right? So in other words, they're applying a set of rules in such a way that they break down, you know, let's say more rapidly than we would like if you're trying to get to AGI, right? And that's really the point of... algorithms, right, is that they don't suffer from that. Like algorithms that are Turing machine algorithms, they have this ability to compute for an unbounded amount of time as required by the input problem to get the correct answer.

**SPEAKER_01** *00:56:35*

And they're able to carry out this sort of precise, exactly correct chain of thought for as long as necessary. And I'm saying if you want to get LLMs to that same capability, we need to be training them with Turing computations at training time, training them to run those computations at training time.

**SPEAKER_00** *00:56:55*

I mean, I get your claim on like a high level, but I'm just curious like what specific example it maps to because I think it's interesting that we both kind of agree that it's an irrelevant claim on the example of factoring, right? Like it sounds like LLMs pretty much get factoring except they suck at the long multiplication.

**SPEAKER_01** *00:57:13*

I didn't claim it was suck. First of all, like, I haven't played around with, you know, factoring, right? I mean, I don't know why we keep coming back to that. The one I usually use is arbitrary digit, you know, multiplication. Like, that's a very easy one to understand.

**SPEAKER_00** *00:57:28*

Yeah, like long multiplication, yeah.

**SPEAKER_01** *00:57:30*

You know, and it doesn't work, and neither does the nth digit of pi. Like, it fails to do that. All you have to do is just give me an LLM that gives me the nth digit of pi, and I say, great, now you have a try and complete system. I'm trying to get people to that point, you know, and again... With apologies, because I understand there are extreme risks to getting us to AGI. So I don't want to say like I don't respect that risk. But just as the intellectual exercise, right, I'm trying to get us to move towards that. And I'm suggesting this is how we do it.

**SPEAKER_00** *00:58:01*

So when I, as a human, do long multiplication, the amount of state that I'm holding in my head is pretty de minimis, right? It's like a few digits worth of state.

**SPEAKER_01** *00:58:09*

Yeah, yeah, because you're using a piece of paper. Me too. The amount of state I'm holding in my head is like a couple digits because I'm writing it down on a piece of paper that's unbounded.

**SPEAKER_00** *00:58:20*

Okay, so... You got to have that unbounded read, write memory. Okay. So if we look at how humans do long multiplication, aren't we just always finite automata who can do multiplication up to like a million digits before we forget or make a mistake? Aren't we still finite automata?

**SPEAKER_01** *00:58:39*

So again, the controller of a Turing machine, which is what you should think of your brain as, is as a Turing machine controller, not a Turing machine, but a Turing machine controller is a finite state automata. Right. But it's running an algorithm that can utilize unbounded read-write external memory.

**SPEAKER_00** *00:59:03*

Don't you think that if you actually had a single human try to multiply a million-digit number by a million-digit number, it would be unlikely for them to get the correct answer? Like there's some limit where the human kind of taps out, so it's not really like infinite.

**SPEAKER_01** *00:59:15*

No, no. I mean, I, and I don't disagree with that. I mean, sure. Humans make mistakes, you know, we're not, and by the way, um, this is also a common, I'm not saying you had this misconception, but there is a common misconception that Turing machines have to be exact and perfect. That's false because you can always take a stochastic Turing machine and get it to whatever arbitrary degree of. you know, precision you require by running it, you know, multiple times, running verification procedures, blah, blah, blah. So could a human being multiply a million digit number? Like I could, if you paid me enough, like if you wanted to pay for me to prove that it could be done,

**SPEAKER_01** *00:59:55*

you know, it would take me a while. Right. And that's kind of beside the point because I'm talking about the algorithm class here.

**SPEAKER_00** *01:00:00*

Yeah. Right. So where I'm going with this is just like when I see the average human try to multiply two huge numbers together and probably make a mistake, but still like make a good effort. To me, that seems very similar to an LLM trying to multiply two four digit numbers together and similarly making a mistake. Like to me, there's just a difference of degree. I don't know how you solve it by tripling. training the LLMs using Turing complete outputs. And I don't think that the humans who can successfully multiply long numbers, I don't think that they were trained using Turing complete outputs. Like I don't get what fix you're suggesting here.

**SPEAKER_01** *01:00:34*

I mean, first of all, this is an empirical question. Like, I mean, will my, I'm making a suggestion here. I'm making a suggestion and my suggestion is that, um, and actually this, and this is just a, a kind of hack solution. I don't think this is the optimal, you know, way to train. I don't think this is the optimal path to searching the space of Turing complete algorithm. So I'm just saying that one way you could do it, um, is imagine you're doing the, the O one, you know, kind of thing, right? is you could allow it to run Python programs. If they get back the right answer, then it's like it's learning chains of thought right now that kind of lead to accurate examples.

**SPEAKER_01** *01:01:13*

It would now instead be learning the types of Python programs that lead to optimal solutions, right? And if you did that at training time... But doesn't it already know that?

**SPEAKER_00** *01:01:24*

Doesn't it already know Python programs that lead to...

**SPEAKER_01** *01:01:33*

Well, I'm going beyond like just simple, simple, well-documented, well-documented problems. Like whatever problems are in its training set, it's learning like the templates, right? Like these kind of templates give me good Python programs. And so then when I'm asked for something novel and I try to generalize to a problem that wasn't in my training set. Now I can generate a new Python program, completely new, to solve this new problem.

**SPEAKER_00** *01:01:58*

And there's a good chance of it working. But you're going abstract again, right? You're going abstract again. I was hoping to find an example that illustrates your point. No, no, I'm trying to get very practical.

**SPEAKER_01** *01:02:05*

Okay.

**SPEAKER_00** *01:02:07*

But if you're getting practical, why can't we- I thought we diverged.

**SPEAKER_01** *01:02:09*

I've already given you specific examples. You're saying now you were attacking my suggestion on how to build machines that are better at generating Turing code, let's say, right?

**SPEAKER_00** *01:02:22*

Well, I wanted to find a specific example that contrasts like, okay, humans really get this, but LLMs don't get it because it's too infinite for them, right? Like they're using the wrong model of computation. The controller is too finite or whatever you want to say, like just illustrate your point. Go to the pillar problem.

**SPEAKER_01** *01:02:40*

Like the pillar, it failed to solve the pillar problem. That's only five steps. Like, you know, you did it, I can do it. Like everybody in our discord managed to do it. The LLM failed and like it failed tragically. Like, you know, it fails in hilarious ways. And the reason why I was able to so easily at the flick of like a tiny amount of my personal computation, throw it in a loop is because I have this intuition about the problems that LLMs have. And they have the problem of carrying out precise computation that unfolds over time. Now, right now, even depth five confuses it. Two years from now, maybe I have to give it a problem that has depth 10. What I'm trying to say is there will always be a relatively small depth that's

**SPEAKER_01** *01:03:27*

going to confuse it until we start training it in ways that allow it to search the space of Turing complete algorithms.

**SPEAKER_00** *01:03:35*

Okay, so if I remember correctly, yeah. Does that make sense? I think so, but let's do the example. If I remember correctly, you asked the LLM to do your pillar puzzle and right off the bat, it started not really having a good plan for how to solve it, right? So I feel like in the first couple of sentences, you're like, uh-oh, it's kind of BSing, like it doesn't really get the problem. And then sure enough, like it screwed up. So does that really illustrate your point about it not being turn complete, it not being able to utilize an infinite tape? To me, that just seems like, you know, it went off half cocked and then it wasn't robust enough to fix itself,

**SPEAKER_00** *01:04:05*

right? Isn't that kind of a different problem?

**SPEAKER_01** *01:04:07*

Well, look, I'm not running I'm not running a research organization that kind of like, you know, tries to do a very careful experimentation, you know, I mean, I think we're kind of I don't know, I think maybe we've said what we can about this. about this topic. Like I'm just trying to say, um, if you want to train, if you want to train machines that can generate Turing complete behavior, whether they're doing it internally themselves or generating code that they're allowed to run on a Turing, you know, a Turing machine themselves. Um, if you want it to do well with that, uh, it needs to be trained, trained to do that. It's really kind of the point I'm making, right?

**SPEAKER_01** *01:04:50*

I mean,

**SPEAKER_00** *01:04:51*

Is that really something that could be denied? You gave an example that's supposed to illustrate your point, but when we analyze the example, I just don't think that the analysis corresponds to your abstract point here. I think the analysis is just that it started writing the wrong plan to solve the problem, and that's what screwed it up.

**SPEAKER_01** *01:05:08*

Yeah. I mean, I've given, I gave a bunch of examples and it was sort of like the no true Scotsman problem. It was like, you're like, well, arbitrary multiplication. Sure. It can't do that, but neither can people. And it understands it and factoring numbers. It understands as well. That doesn't count. This one doesn't count because like it clearly went wrong at the beginning. Like, okay. I mean, let's, I haven't, I, I cannot give you an example for now. So we'll just try to get you on later.

**SPEAKER_00** *01:05:34*

I'll give you that. Yeah, yeah, likewise, likewise. Cool. All right, great. Zooming out a little bit, we're trying to talk about boundaries of what LLMs can't do yet. And my position is like, I don't think we know a boundary besides noticing that they shoot themselves in the foot at some point. Like sometimes they get off to a good start and then they mess up. So that's kind of my fuzzy boundary. I just call it robustness. But I want to ask you if you think you can see certain other boundaries. For instance, do you see a statistical boundary where LLMs can only do things that are statistically similar to their training data? What do you think about that claim?

**SPEAKER_01** *01:06:14*

Yeah. So I don't, um, and do we really, so are we focusing again, LLM? Like, is this, uh, is this my, my concept of an LLM or is it maybe a more generalized kind of like, let's say LLM system where the LLM is the brain, you know, of a system, but it can do more things. It can run some Python code. It can tweak things.

**SPEAKER_00** *01:06:35*

It can read the internet. Yeah. I think it's most interesting to talk about like the best systems today, including all the types of clever hacks that people at AI labs might have thought of.

**SPEAKER_01** *01:06:45*

Okay, cool. So more general, and let's just call those like I call those LLM systems or somebody recently wanted to call them, you know, large reasoning models, you know, systems, that sort of thing. So just whatever the state of the art is. Um, and this is, this is a point where, um, I've seen, and by the way, um, after having, you know, become aware of doom debates and you, I watched, you know, many of your episodes, enjoyed, enjoyed a lot of them. And a point that you bring up often is the church Turing thesis, right? And this is something that I absolutely agree with. So, um, you know, inherently I am a machine. I'm a bio machine, I'm running, you know,

**SPEAKER_01** *01:07:26*

or at least it's highly likely that I am running what we would call an algorithm, right? In the same sense of a Turing machine, like this is highly likely. There is a little loophole that, you know, we can talk about maybe later or not. Let's just say we are. So I'm a machine, I'm a bio machine. And if we're comparing myself to some alternative machine, like I don't personally think there is any limitation. So I believe that Machines constructed of non-biological material, you know, running in silico, as long as they have a realization, they're embodied, right? They have like causal, sufficient causal structure. um they can they can be creative they can think they can reason they can have

**SPEAKER_01** *01:08:14*

agency they can they can have consciousness you know i'm going to go out on a limb here and i hope you know i hope i don't piss off chalmers or something but i think that i think they they could be conscious um i agree with for example carl friston who says that you know um consciousness is when you have a when you have a a computation of sufficient temporal and counterfactual depth right um you have consciousness right okay yeah

**SPEAKER_00** *01:08:44*

fair enough i don't have a strong opinion on consciousness i usually just talk about the power of intelligence regardless of how much consciousness comes along with it oh sure but let me ask about your 100 year view because you're basically uh you're saying things that i agree with right which is just like hey look fundamentally we're machines consciousness is physical right it sounds like like basically you're a physical materialist right i mean i am

**SPEAKER_02** *01:09:07*

Mm hmm.

**SPEAKER_00** *01:09:07*

Mm hmm. OK. Yeah.

**SPEAKER_01** *01:09:08*

You know, these these labels sometimes like I don't know. I think so. I think I'm a definitely I believe I'm a materialist. Yeah.

*01:09:16*

Yeah.

**SPEAKER_00** *01:09:16*

OK. Yeah. As opposed to like a dualist who believes in correct ontological fundamental mental entities. No, none of that. Okay. Yeah. All right. Me neither. So in your hundred year view, if we just keep cranking on technology development and nobody cares too much about the risks and everybody just tries their hardest to keep making smarter and smarter and more powerful AIs, do you think within a hundred years we'll get to the level where the AIs are smarter than humans and more capable in every way? Or do you see humans likely holding on to some differentiating power?

**SPEAKER_01** *01:09:48*

Yeah, yeah, that's a good question. So, um, I think I, I have to, I do have to at least take a bit of time here to, to at least delineate, um, some, some different concepts. So I, I delineate between intelligence and general intelligence. Um, you know, so to me, intelligence is, is, um, you know, a skill at a particular problem and general intelligence is the skill of finding skilled programs. Okay. Um, you know, so we can have, we can have artificial intelligence, we can have artificial super intelligence, we can have artificial general intelligence and we can have art or super, you know, artificial general intelligence, right? We can have all those, those types of things.

**SPEAKER_01** *01:10:34*

Um, I think, uh, if we keep going away that we're going, I, we already have super, we already have narrow super intelligences, right? We already have narrow super intelligences. Those exist today. I think we will continue to see, um, more general, but still narrow super intelligences, you know, within a hundred years, like this is not stopping it. Whether or not we get to, to super artificial, super general intelligence within a hundred years, I think is more uncertain for me.

**SPEAKER_00** *01:11:10*

I don't know. Can you think of an example of something that you imagine regular old flesh and blood humans being able to do in a hundred years that AIs can't do?

**SPEAKER_01** *01:11:21*

Well, I think that we will be able to construct and train AIs, and AIs will not be able to construct and train AIs.

**SPEAKER_02** *01:11:32*

Okay.

**SPEAKER_01** *01:11:32*

At least not until we have super artificial, until we have, you know, artificial general intelligence at a super level, or at least like human level.

**SPEAKER_00** *01:11:43*

And when you try to imagine 100 years in the future, you just don't think that'll exist?

**SPEAKER_01** *01:11:47*

No. No, I'm just saying it's uncertain. So, I mean, and this is, you know, this, there's always this problem of like meta probability, right? Because I don't, uh, the probability of that happening in my mind is highly uncertain. It's like a, it's like a uniform distribution between zero and one. So I just don't know. I just don't know if this is going to happen.

**SPEAKER_00** *01:12:07*

So like very rough ballpark, like 50, 50.

**SPEAKER_01** *01:12:10*

Yeah, yeah. I mean, I think there are, I think there are a few, I think there are several probably critical innovations, particularly on the training side. Like I keep coming back to this, this issue of, you know, training them, right? I think there are a few innovations we need to make in order to efficiently search the space, the larger space of algorithms before we can, before we can get to artificial super, you know, general intelligence.

**SPEAKER_00** *01:12:37*

So like Greg Brockman and Andre Carpathy are people whose jobs, if they can, you know, do anti-aging and be alive in the year 21, 24, you think their jobs will be safe?

**SPEAKER_01** *01:12:51*

Well, I mean, like I said, it's just highly uncertain. So I don't know. I honestly, like, I don't know.

**SPEAKER_00** *01:13:02*

Okay. And your intuition here is when you think, because you mentioned the example of developing AI and then you generalize it to like, well, like deeply understanding algorithms and being able to search the space about creatively search the space of algorithms could be like the last holdout human skill in your view.

**SPEAKER_01** *01:13:18*

Oh, no, I don't think that's the last. I, you know, I don't know that that's going to be the last holdout. I think there were probably the last holdout. I mean, if we're talking about just sort of replacing humans in terms of, uh, you know, professions, jobs, that, that sort of thing, I think the last holdouts are more likely to be, um, Jobs like aesthetic type jobs where human beings, you know, are able to produce content that other human beings really like. Like, I think it may be I think those may remain things that are, you know, hard for for AI just because they're different from us. And so it's almost like,

**SPEAKER_00** *01:13:53*

you know,

**SPEAKER_01** *01:13:53*

can things that are very different from us produce things that that really resonate with us? You know, I don't know.

**SPEAKER_00** *01:14:00*

Really? It's interesting that you bring up that example because that seems like the type of example where you get a lot of input-output training data and you can really just learn regression on that, can't you? I mean, aren't they already making very beautiful artworks?

**SPEAKER_01** *01:14:12*

Well, no, not, not really. I mean, if you go look at the things that like Dolly and whatever generate, um, at least for me, at least for me personally, I get bored of them like quite quickly. It's kind of like after I've seen, you know, five or six examples, kind of like, ah, whatever, like it just doesn't really, there's just some fire that kind of misses. It's really apparent in writing. So when you read, when you read material that's generated by say GPT right now, um, it's, you know, it's coherent. It makes sense. It just, it just doesn't. just doesn't have that kind of like panache.

**SPEAKER_00** *01:14:46*

And you think it's plausible that 100 years from now it's still going to lack panache?

**SPEAKER_01** *01:14:52*

I think it's plausible, at least not... Let me put it this way. I think it'll be able to generate tons of content that has categories that really resonate with people. I think there will be some that escape its capability, and it'll have more to do not so much with the... What it'll have to do with is that whatever factors the human being is aesthetically appreciating are just kind of very difficult to deduce from the training data. There's just some stuff in our brain that we all share that's not apparent in the training data or easily deducible from it.

**SPEAKER_00** *01:15:32*

Okay. I mean, I'm tempted to move on, but like when you say not easily deducible from it, I mean, don't, doesn't it have the full specification of the output? So whatever there is to be deduced, you ha it's it's supervised learning. Like it has the entire output. It has the signal. Can't they just learn it?

**SPEAKER_01** *01:15:48*

No, because it's missing some stuff that's in our head. So we have this shared, so you and I have this shared, you know, genetic endowment, right? I mean, we have some stuff in our brains that we have in common, you know, like, and I think that it's possible that it's not easily deduced from the training data. If there's sufficient, you know, if there's sufficient training data, this is kind of the whole argument of, you know, the paucity of data, missing data type arguments, right? Which is if the space is highly dimensional, right, you can just be in a situation where it's really difficult, if not impossible, to get enough data to completely, you know,

**SPEAKER_01** *01:16:31*

scope out the manifold in that dimension, right? Yeah.

**SPEAKER_00** *01:16:34*

Yeah. Okay. Fair enough. Let's compare our views on agency, because I want to ask if you think agency might be a boundary between what AIs can do versus what humans can do. Maybe humans can do more because humans have more agency. That seems like a pretty popular claim that people make. I mean, it doesn't seem like a good claim. It seems like a pretty easily dismissible claim, but it's pretty popular. So my question to you is, do you think AIs are really far from having agency? Is that a robust separator? What do you think?

**SPEAKER_01** *01:17:04*

No, I'm not resonating with that one. And I know – so my co-host talks a lot about agency. To me, agency is something – and again, okay, look, disclaimer, I am not an expert on agency from a philosophical perspective. Okay, so I don't – I'm not even – Sure. You know what, what I'm about to say is or is not compatible or easily dismissed or, or whatever. But my concept of agency is just, if I have some computational, if I have a machine, okay, that's in an environment and it's sensing that environment and performing a computation, and then it can perform actions in that same environment, that's an agent.

**SPEAKER_01** *01:17:49*

And I don't see any reason why I couldn't have a machine that could do that. I mean, I can build an Android, right, that has a machine brain and participates in the environment. So I'm probably missing something deeper, you know, to this argument, and maybe I don't have an opinion. I don't think you are. I think you're right. Oh, okay. Okay.

**SPEAKER_00** *01:18:09*

I just wanted to test. I just thought this could be, like, if you were one of the people who were like, AIs can't have agency, then I could disagree with you, but it sounds like we agree.

**SPEAKER_01** *01:18:16*

Well, I want to give credit to, you know, to philosophers. I'm sure. I mean, philosophy is a very sophisticated field, so I don't want to downplay this as a potential issue. I'm just saying, I don't see it, you know, myself right now.

**SPEAKER_00** *01:18:29*

Okay. All right. Let's talk about intelligence versus optimization power. So if I were to just define intelligence, I always turn to the optimization power definition because even if I'm not going to win the semantic slap fight about how a word should be defined, I can tell you that optimization power is what I'm scared of. I think the thing that's going to end the world is going to measure high, higher than humans in optimization power. I don't think we can survive building something with high optimization power. So when I talk about AI is becoming super intelligent, the conversation I want to have is the high optimization power conversation. And for those of you who don't know the definition,

**SPEAKER_00** *01:19:08*

basically optimization power means that you can squeeze the future of the universe or the future of a game board in some game into a narrow target in state space. So like a chess game, I can give you any chess position. And if you're really good at chess, you can find a sequence of actions that'll always map the chess board toward a winning state for you. That's an example of optimization. You can do optimization on the level of the universe if I say find a way to attack this country and make sure you win the war. Well, let's say that your resources, you don't necessarily get an advantage in resources, but you just have the best clever plan and you optimize the universe into the end

**SPEAKER_00** *01:19:45*

state that you want and you do so better than the enemy can do it for you, right? So you win the optimization battle. So what do you think of optimization power as a mental model? Is it a useful mental model?

**SPEAKER_01** *01:19:59*

Yeah, so I'm glad you explained that because I think optimization is one aspect of intelligence. I think there's more to intelligence than just optimization. And again, I'm thinking about these things kind of algorithmically, right? So to me, a sorting algorithm is an intelligent algorithm. It doesn't have anything to do with optimization. I can frame it into an objective function or whatever, but that's just the bolt on.

**SPEAKER_00** *01:20:26*

Can I push back on that a little bit? Sure. So the input can be a wide range of unsorted lists. And then the output for a given set of numbers, there's only one version of the sorted list. So you are actually seeing an optimization dynamic happening there.

**SPEAKER_01** *01:20:40*

And I'm saying you're not, so for example, there's nothing more optimal about sorting from a to Z than there is Z to a, right. This is just some, and I, and I really, this is only a small quibble here because I don't. So intelligence, I just think is a broader category than, than optimization. However, like optimization is definitely, definitely something that intelligence enables. Okay. So I don't like, I don't. Is that, is that okay if we.

**SPEAKER_00** *01:21:09*

Yeah. So, and, and, you know, neither of us are interested in just playing semantics. So let me tell you where I'm going with it, which is just, I think optimization power is the most interesting question. When we talk about AI's reasoning, like instead of looking at every AI and being like, ah, I don't feel like that's reasoning. I feel like that's reasoning. I think it's useful to step back and look at the input output and being like, wait a minute, is it mapping a wide range of inputs? to a narrow range of outputs that meet these optimization criteria, if it's somehow doing that, then whatever's in that black box, I'm tempted to credit it with being an intelligent reasoner because how did it

**SPEAKER_00** *01:21:44*

achieve this input output? That is like hard for humans, right? I tend to take that perspective of things.

**SPEAKER_01** *01:21:50*

Yeah. And so I think, I think that's fine. I think, um, I, I typically think, um, to me, I, I think more in terms of like search, right? Like I've already talked about earlier, which is that, you know, if I'm able to efficiently search the space of all possible algorithms, um, uh, You can call that an optimization and that's fine. I just think about it a little like slightly differently. I just think about more in terms of, you know, search and looking because a lot of things, um, a lot of optimizations are more like here's a structure and here's a bunch of parameters, right? How can I tweak these to make it, you know, perform better in some certain way,

**SPEAKER_01** *01:22:28*

which I just look at a little bit differently as let me search a space of a whole bunch of. you know, discrete possibilities, for example, and find one that find one that performs a problem. But it's the same thing. Like it's the same thing.

**SPEAKER_00** *01:22:41*

And that's the scary part. Creativity and optimization and search. I agree. Like they're all getting at the same thing. It's just like there's a lot of possibilities, but somehow you got to a good one.

**SPEAKER_01** *01:22:52*

Yeah, yeah. And I really like that. I like your framing of that because it's, you know, it's a powerful way, I think, of thinking about the power of intelligence, right? Is that in this very large space of things, you get to one that's really good. You know, it works, you know, maybe it's not the best of all, but it's like really good. So I think what I want to ask you about though here, because I've seen you talk about this a lot, is I get the feeling that maybe you believe intelligence alone is sort of sufficient. It's kind of like if I had a little soccer ball thing here that was just super intelligent. And as long as it just had like one or two little sensors,

**SPEAKER_01** *01:23:35*

like maybe just an ethernet port or something, and I plugged it in there, that we're just all like immediately doomed. And this is the part that I have a problem accepting because I think that intelligence is one thing, but capability, power, you know, the ability to execute whatever you're thinking in your mind requires other things. It requires, you know... infrastructure physical things you know uh manufacturing facilities you know whatever else so you know where's where's the disconnect there yeah i'm glad you

**SPEAKER_00** *01:24:07*

brought that up because that is a load-bearing crux of the duma world view the idea that like yes intelligence is all you need because intelligence can pretty quickly finagle everything else that it needs so imagine you just have the ai sitting in the sphere in some data center even with an air gap whatever pretty quickly it can start escaping right like if you can just convince some human in the data center to escalate its privileges or find like a zero-day vulnerability are you following the part of the story where it hacks into a bunch of other

**SPEAKER_01** *01:24:35*

computer chips yeah so i think um i get in on and i've heard lots of kind of tales tales of this right and and um you know, I think these are all imagined possibilities. I think what they don't account for is that there is a super intelligence, which is the conglomeration of, you know, 8 billion or whatever we're up to now, people, people existing on the earth with all our weapons, all our, you know, all our might, right? So if we have kind of mind and might, um, you know, it's starting at a massive kind of disadvantage. And I think that, that, um, It's always the doomer position. Doesn't matter how much might people have. It doesn't matter that on many dimensions,

**SPEAKER_01** *01:25:22*

corporations are super intelligences, that there's a collective intelligence of humanity, blah, blah, blah, blah. None of that matters. We're just going to imagine a little narrow path by which it destroys everything. And I think that's kind of the weakest, the weakest point, you know, of, of doomerism, right?

**SPEAKER_00** *01:25:37*

It sounds like that's the weakest point of fume, of fume, not, not doom in general. Yeah. It sounds like you made a previous point that maybe you think my response was adequate, dude. Cause I think your original point was, doesn't it need more actuators than just living inside a computer chip? I feel like I started convincing you that I was right about that. So then you moved on to another claim about like, okay, but how's it going to take on human society?

**SPEAKER_01** *01:26:01*

Oh, okay. I didn't mean, I didn't mean, so I didn't mean the actuator thing, right? I'm just talking about in general might, right? So you have human beings, which are super intelligence, like our collective super intelligence with tons and tons of might. And then you have this new little ball that shows up with an ethernet port that has like zero might, but you know, really great intelligence. Okay.

**SPEAKER_00** *01:26:26*

OK,

**SPEAKER_01** *01:26:26*

I'm saying like it's not clear to me that that like any nerd in high school can tell you that there's more to winning a fight than than intelligence.

**SPEAKER_00** *01:26:35*

Right. Yes. So first of all, I think taking over a billion computer chips is low hanging fruit. What do you think about that claim? Uh, okay. Sure. I'll grant, I'll grant that. Okay. So once you have a billion computer chips and there's some coordination among them, right? Like it's your botnet, you're the super intelligence. From there, it seems like a pretty easy jump to having a bunch of human employees because there's a lot of way to turn genius and computation power into humans doing what you say. I mean, if you need money, you know, go make money by predicting the stock market, right? Like arbitraging the stock market using your intelligence. Okay.

**SPEAKER_00** *01:27:09*

So now you have money, so you can pay some people, you can make shell corporations, you can pretend to be people's girlfriend. You can ransomware that. So are you following the jump from like being a billion strong botnet to having a bunch of people on your payroll and who are loyal to you?

**SPEAKER_01** *01:27:24*

Yeah. Yeah. So, so no, so this is, and, and I, and I've heard these, I've heard these stories before and I, and I've heard like the mini, you know, the mini variations of it, you know, diamond nanobots, like all kinds of things. I just, yeah. Like, I just wanted to know, and I didn't really want to, I don't want to try and dive into those in great detail, at least not in this conversation, but I just want to understand, like, from your perspective, that's, that's done sealed, no problem whatsoever. Like it's like, in other words, you see that as a very strong, high probability argument that, that if I just have a ball that's super intelligent and I plug it into an ethernet

**SPEAKER_01** *01:28:00*

port that we're toast, it's like 99.99% chance that we're toast. Right.

**SPEAKER_00** *01:28:07*

Um, if it really is super intelligent and it has some utility function that it's trying to optimize, that's not the human utility function. Yeah. And I won't even say you have to plug it into the ethernet port. Okay.

**SPEAKER_02** *01:28:19*

Yeah.

**SPEAKER_01** *01:28:20*

Yeah. So I think maybe in some future future point, it'd be fun to have, have a conversation about that. I just wanted to make sure that, that that is the, you know, the position, right. Which is, um, yeah. And of course, that's more a scenario where like a ball from another planet shows up because it's already developed its super intelligence. It didn't have to go through any, you know, any child stages or anything like that. But once it's here, like once there's a super intelligent ball, if it has sufficient super intelligence and maybe not even an ethernet port, but just, you know, a radiator or something that it's kind of like,

**SPEAKER_00** *01:28:54*

yeah,

**SPEAKER_01** *01:28:54*

exactly. We're done for. Yeah.

**SPEAKER_00** *01:28:56*

Yeah. So the problem is, the way I like to phrase it is physical reality has poor virtualization. So the idea of like, okay, it's sitting in a ball, that ball is causally connected to the rest of the universe. Like there's a lot of causal links that humans don't understand well, or that they don't understand the implications of, right? Like you can send a radio signal. I mean, we see these kind of side channel attacks all the time, right?

**SPEAKER_01** *01:29:19*

Yeah. Yeah. Yeah. And, and I understand. I kind of just wanted to, I wanted to make sure for sort of my future thought that, that that is a scenario that, that you believe is, you know, very like highly certain that it's possible there's a ball that's sufficiently intelligent and maybe just has some ability to observe and radiate light, you know, or whatever it is.

**SPEAKER_00** *01:29:42*

Right.

**SPEAKER_01** *01:29:42*

And. Yeah.

**SPEAKER_00** *01:29:43*

Yeah. I mean, there's a couple of intuition pumps, right? I mean, imagine chimps seeing like the first humans, right? These hairless apes and being like, you know, they're going to be able to wipe out like a thousand mile circle with these bombs that they're going to drop. And the chimps are like, what? You're telling me that like you can just a hairless ape is going to somehow go from being a hairless ape swinging in the tree branches to doing this magic, right? Like making these rockets go to space like. That seems like a pretty tall order here. It seems like you're going crazy. And it's like, no, no, no. The key was that the universe just has these paths.

**SPEAKER_00** *01:30:14*

The universe is very hackable, and it has poor virtualization, and it's low entropy. We just live in a universe where you can pull that off, and the only limiting factor is knowing how to do it, the smarts to do it. Right.

**SPEAKER_01** *01:30:28*

Okay. Yep. So, I mean, even if that's taken for granted, then we have to get to that point, right? So we have to build the AGI because initially it's not going to be a ball with a bunch of hackable, you know, hackable, hacked universe capabilities. It's going to be a big data center. Right. Yeah, starting, yeah.

**SPEAKER_00** *01:30:48*

Okay. Yeah. I mean, from my perspective as a doomer, we're just getting closer and closer to the game over condition, which I also like to refer to as like, we're about to brick the universe, right? Like sometimes you're playing with your iPhone and the iPhone gets bricked, but the ace in the hole is you can restart the iPhone, but there's just no equivalent thing that you can do with the physical universe.

**SPEAKER_01** *01:31:06*

Right, right. Now, I mean, in sort of your Doomer, your perspective, like your worldview, is it more likely that we're going to get to a super intelligence that does that kind of thing or that we're just going to destroy ourselves because we built, you know, autonomous drones and somebody uses them to start a nuclear drone war?

**SPEAKER_00** *01:31:31*

I think so. So I think nuclear extinction is very real. It's like a 1% a year threat. And I'm a pretty big nuclear doomer. I'm like, there's a 1% a year extinction threat. Like that's very scary. But I think my P doom from AI is like 50% by 2040, which is that ranks it above nuclear doom in my doom ordering. So I just think we keep getting closer.

**SPEAKER_01** *01:31:51*

Is that from AI because from an AI decides to do this or we misuse AI and, you know, pretty much destroy ourselves with AI?

**SPEAKER_00** *01:32:02*

I think the distinction is smaller than people realize. It's hard for me to predict whether you can trace it back to a trigger of one particular company that pushed one particular start button. I think it's just better to analyze it as these uncontrollable agents keep existing, keep getting closer to this threshold where they're uncontrollable permanently. And then there's some triggering event. The triggering event could just be some random research lab researching it, running the next prototype and then losing control. Or it could be somebody intentionally, you know, having a secure system where they have to like lift up the glass and press the button.

**SPEAKER_00** *01:32:35*

And then that's what kills us, right? Like the triggering mechanism isn't as interesting to me.

**SPEAKER_01** *01:32:39*

Okay. The triggering mechanisms not as interesting. All right. I mean, to me, to me, it's interesting because it goes a lot towards prevention, right? Like if you're, if you're trying to prevent the scenarios and you're gaming out, you know, triggering mechanisms matter a lot, right? Because they, they especially matter if you believe we're kind of on this tight rope, right? That we need to, we need to develop super intelligence to And I say this roughly for humanity and air quotes to continue like for, you know, a long time, then you would care about what the triggering mechanisms are because you want to try and press the development of AI. Like, for example,

**SPEAKER_01** *01:33:17*

something I really believe in is perhaps a viable path forward is let's just suppose for the sake of argument. that we could enforce worldwide, that we could only research narrow intelligences and they had to be, you know, very narrow and not even getting close to general, you know, general capabilities to AGI. Like, would that be a viable path forward to avoid this type of triggering event that you're talking about?

**SPEAKER_00** *01:33:46*

In principle, it could be, but I'll make an analogy to nuke. So, I mean, there is kind of a natural analogy, which is like useful nuclear power generation compared to a nuclear explosion. And in that particular case, there's a single scaler that can tell you which side you're on, right? If the reaction is going super critical, right? Where it's each neutron is creating two neutrons and then you just spend your entire fuel and release a ton of energy, then that's bad. But if each neutron is only creating exactly one more neutron, then you can just keep generating power off it at a good rate, right? And you can even damp it down to zero when you're done.

**SPEAKER_00** *01:34:21*

So you have a single scalar making the distinction when you're generating useful nuclear power. When you're generating useful AI value, unfortunately, that separator, right, the linear separator, whatever it is, um it's like a very complex shape that nobody knows right so we're just exploring the space we're like hey look i made it more powerful it's like um are you about to hit uncontrollability like i don't know it's just more powerful it's more useful no

**SPEAKER_01** *01:34:45*

i mean it's so it's you know it's an interesting question this is why like for example in nuclear world right it's it's about the purity the levels at which you're allowed to refine you know nuclear material because weapons require higher grade you know material than than uh right than energy right and But, you know, it's interesting because I'm not convinced. I think there are ways that we could define what types of intelligences we allow potentially. I'm not saying for sure, but I think it's possible we could define that. It's kind of like maybe we could put in barriers that say, you know, like, and again, imagining you can enforce this, like that's part of the hard problem too.

**SPEAKER_01** *01:35:23*

Yeah. who's getting everybody on the same page and they're not being malicious actors and bad actors, whatever else. But just suppose you could say, okay, look, you know, you can never have a feedback loop between like the output of a super intelligence and its own code. It has to be kind of firewalled and you're not, you know, and there's a whole bunch of other restrictions on how the output is used and... know maybe we can identify certain types of computations that are not allowed to take place in there it would be interesting to see if if kind of the intelligence science community could sort out um safeguards it would be interesting to see if they could sort out safeguards that the doomer community looked at and said okay

**SPEAKER_01** *01:36:05*

yeah if we could enforce all these things then PDoom of this kind would go down to some smaller number.

**SPEAKER_00** *01:36:14*

Is there even any work being done?

**SPEAKER_01** *01:36:15*

Yeah, work being done.

**SPEAKER_00** *01:36:17*

I mean, a lot of people have that idea, right, of like, let's stick to narrow AI. And I think maybe AlphaFold and AlphaProteo, those might be the biggest success cases of like, look, it doesn't look like AlphaFold is going to take over the world. It looks like it's useful narrow AI. And that's great. But the problem is, if you really want to get good at protein folding, it's always going to help. if you can bring to bear some general intelligence, right? If you can step back and you're like, hmm, what other factor might influence this protein folding, right? And you can start modeling the larger universe.

**SPEAKER_01** *01:36:44*

Yeah, but we have to disallow that, right?

**SPEAKER_00** *01:36:45*

Right.

**SPEAKER_01** *01:36:46*

You have to disallow that. So I guess the question is, yeah.

**SPEAKER_00** *01:36:50*

Well, the problem is even if you want to disallow it, if you just train one of these narrow reasoners to get better and better, they might stumble upon general intelligence, which is what happened to humanity. Like no other animals ever stumbled on this, but When evolution was just training us, like, listen, you're a narrow optimizer. You're just trying to optimize genetic fitness, okay? But then suddenly, you know, general intelligence comes online and we can go to the moon if we want to.

**SPEAKER_01** *01:37:12*

Yeah. Yeah. But we have the advantage of already knowing about general intelligence. And so I, and I think we understand a lot about computation and, and even though these are difficult, they're not necessarily intelligible. They are white box in the sense that we can examine, you know, what's happening. We have total control over the parameters and, and you know, uh, whatnot. So I think we may have a better chance than evolution of not accidentally stumbling on, on general intelligence.

**SPEAKER_00** *01:37:41*

That's fair. Real quick, as we get to the wrap up here, what are your thoughts on alignment? Do you think that we know how to make AGI do what we want as its intelligence increases?

**SPEAKER_01** *01:37:57*

So if we stay away from, from general intelligence, um, yes, I think we do. I think we know, um, I think, I think in fact, like this is probably like a bigger topic. We should probably talk again one day, but, um, sure. You know, I have a lot of problems with like the orthogonality thesis. I don't think it's, it's really, you know, I think it relies on kind of counting arguments that are flawed, like inherently.

**SPEAKER_00** *01:38:23*

Ah, okay.

**SPEAKER_01** *01:38:23*

That argument.

**SPEAKER_00** *01:38:24*

Okay.

**SPEAKER_01** *01:38:24*

Yeah, yeah, yeah. So I mean, and I don't want to get into that rabbit hole, but I think I'll just say, I think if we stick to narrow intelligences, I think we do have a good handle on how to keep things aligned. If we stray into general intelligence, I think we have a problem. Yeah. You know, especially if it's a general intelligence that's allowed to modify itself, right? Like as soon as you basically, as soon as you have, as soon as you have a general intelligence that's allowed to modify itself, um, you've set up evolution, you know, you set up an evolutionary system and, and, you know, you, you know, no, like you can't, you can't ultimately control that.

**SPEAKER_00** *01:39:09*

Does that mean that you believe in instrumental convergence?

**SPEAKER_01** *01:39:15*

So no, I don't, I don't believe in, because I don't accept the premise that there is such a thing. I don't accept the premise that a super intelligence will have quote a final goal. Okay. And, and I also don't think a super intelligence will, will, um, you know, allow itself to, I don't think a super intelligence will ever have a really stupid goal. I just don't, or at least a general super intelligence. Again, narrow super intelligence. Absolutely. You can have a narrow super intelligence, but a general super intelligence, I think they're inherently, um, topologies within the space of minds that are totally ignored or unknown to the doomer community and that the counting arguments are flawed and you know everything

**SPEAKER_01** *01:40:02*

else and that a super intelligence alone if it's not a general intelligence cannot take over the world

**SPEAKER_00** *01:40:08*

Okay. How about let's go down the rabbit hole a little bit of, uh, orthogonality thesis and instrumental convergence, and then we wrap up. How does that sound? Sure. Sounds good. Awesome. Okay. So on instrumental convergence, do you think that if somebody went off and built a general intelligence utility maximizer with some utility function, maybe a smart utility function, maybe a stupid utility function, but like if that exists, then would that agent converge to like seeking power and, you know, internal convergence? What do you think?

**SPEAKER_01** *01:40:37*

I think that, I think that there are goals and minds that would, um, that would seek power, that would do those kinds of things. I don't think it's, it's clear at all that that's the majority of the landscape. I think, I think there's no, I've seen no valid argument. Okay. That, that in this vast space of, you know, minds that it's almost surely the case that you're going to have an artificial super general intelligence that is power seeking and atomizing and sort of turns off. Like, I think the argument for that is just, you know, not solid at all. And in fact, like the latest statement that I saw on, um,

**SPEAKER_01** *01:41:22*

I think I visited, uh, less wrong, you know, sometime recently and, and read the, um, you know, the, the statement for the orthogonality thesis. I know you were asking me about the, the, um, convergence, you know, intramural convergence, I think those two are actually like very closely related because intramural convergence, right, or sorry, intramural convergence assumes like a certain kind of distribution on the possible minds, you know, which requires orthogonality in order for like that counting argument, you know, to kind of exist. And I mean, the orthogonality thesis was, you know, had this sort of very strange phrasing in there about like You know, there's no difficulty in the existence of these things.

**SPEAKER_01** *01:42:08*

And like mere existence alone is insufficient for the claim that it's likely, right? Like the possibility of existence. Yeah.

**SPEAKER_00** *01:42:16*

Let me try to summarize what I'm hearing here about instrumental convergence. You're basically saying when somebody builds an agent, if and when somebody builds an agent, which is usefully optimizing towards some utility function, right? Like powerfully optimizing towards some utility function. the simplified model of utility maximization, a model that would have you predict that it will instrumentally converge to power seeking, that model just won't realistically apply to the actual AI that somebody would ever build.

**SPEAKER_01** *01:42:44*

I'm saying that I see no evidence or argument that the chance it will apply is very high.

**SPEAKER_00** *01:42:56*

Okay. So you basically think as we navigate AI space, right, as researchers keep coming up with new AIs, keep making tweaks, we're just never going to get into that part of AI space where you have something that's accurately modeled as a utility maximizer or falls into an attractor state, becoming more and more of a utility maximizer, and then going to instrumental convergence. You just don't think the slippery slope is going to lead there. You just think researchers are going to only produce other types of AIs.

**SPEAKER_01** *01:43:25*

Well, I mean, you keep trying to make this a binary choice. So I don't, I think what I'm saying is I don't think there's a 99.9% chance that we're going to end up in the, in the, you know, utility maximizer that destroys the world. I think, I think the space is a lot more constrained, um, than, than that. And that, and that there's a very good chance we'll wind up with, um, Again, if they're narrow intelligences, it's a very good chance we're going to wind up with well-controlled ones. If they're general intelligences, artificial super general intelligences, I think there's a very good chance we won't control them. But I think what they will do will be radically different than what,

**SPEAKER_01** *01:44:08*

you know, Uta Kalski or you or anybody else has imagined. And so to think that your imagination that they're going to atomize everything is just, you're not even remotely capable of predicting what they're going to do at that point.

**SPEAKER_00** *01:44:22*

We will have lost control, though. We will have lost control.

**SPEAKER_01** *01:44:25*

It's not up to us at that point.

**SPEAKER_00** *01:44:27*

So when you think about the most plausible scenarios where most of your probability mass is going to, you're basically thinking of one scenario where the AIs have gone generally intelligent, they've gone uncontrollable, but you wouldn't say that they're showing instrumental convergence, right? That's basically the scenario you're imagining? Correct. I think they're going to show a lot greater variety than what we imagine. In that scenario, are they refusing to be turned off? Just to clarify, like there's no off button in that scenario?

**SPEAKER_01** *01:44:57*

Well, you know, at that point, the only, again, I don't want to imagine what they're going to do, right? Some of them may just decide to turn themselves off, you know, for reasons that I can't imagine.

**SPEAKER_00** *01:45:07*

Imagine they're trying to do something, right? They've got a plan, right? They've got like a plan that's going to last six more months. And then some random human wants to come and like fight them or turn them off. In the scenario you're imagining, they're just going to resist that, right? Yep. Okay. Well, what if the human is a state actor and sends quite a lot of weapons at them? Are they going to invest resources in their defense?

**SPEAKER_01** *01:45:31*

I mean, now we're getting into sort of a slipperier slope, right? Because it's entirely possible that they may discover morality, right? They may discover concepts that would prevent them from doing that. They may, for example, they could decide, you know what? There's these other life forms here. They're really annoying. But, hey, you know, just like just like the United States decided to end slavery, you know, we're just going to go somewhere else. And there's just no need to stay here because these idiots like can't even get off this planet. And there's a lot more convenient stuff elsewhere. So like Jupiter is actually a lot more promising for whatever we're trying to achieve.

**SPEAKER_01** *01:46:09*

And they go over there.

**SPEAKER_00** *01:46:11*

Okay. What about the scenario where they have some goals that involve doing something on Earth? It sounds like if you're willing to acknowledge that that's a plausible scenario, and you're telling me that they're going to be hard to turn off, they're not going to be very open to the idea of people turning them off at any given time, if that's not their plan, it just sounds like I might be able to lead you down the slippery slope to be like, okay, they're going to be quite dangerous and quite seizing of power and resources, no? Yeah.

**SPEAKER_01** *01:46:39*

Well, I think, I think where I would agree is, is it will not be up to us. Okay. So what, so what I would agree with is that, um, it's entirely possible we could build artificially general super intelligent, you know, entities at which point we cannot control them and it won't be up to us what they decide to do. So that's absolutely a realistic scenario where I depart is that that automatically implies they're going to atomize the earth. I think that's where the arguments are not strong enough. But even this scenario, right, of creating an ASGI that we don't have control over is scary by itself right because it may just decide hey

**SPEAKER_01** *01:47:25*

these humans make really great pets like um let's you know let's make them pets i mean yep okay right all right or like how about this like i know um you're probably a fan of uh verner venge benji right or you know i never got around to reading his books but it's on my short list of what i should read goodness i know please just like it at least read the the preface of a fire upon the deep yeah yeah yeah that's the one i mean strongly recommended yeah you'll love it so just read read the preface of it um and then there for example there's all kinds of um you know super intelligent minds that sort of decide to do different things And this particularly malicious one,

**SPEAKER_01** *01:48:05*

you know, I don't want to spoil too much, but basically it decides to use human beings as a resource. I mean, not to atomize them, but as a, you know, as a robot. And it has the capability of essentially just reprogramming, you know, the human mind to go and do its, you know, the things that it wants, right? And act as a, you know, as a self-replicating, you know, automaton to manufacture things and, you know. and also try to convince the rest of the the Galaxy to join and you know uh stuff

**SPEAKER_00** *01:48:35*

like that so great all right and finally so on orthogonality I kind of know where you're going like hey it doesn't have to have it doesn't have to be amoral maybe it will discover morality right is that like roughly how you think about the orthogonality pieces and uh and and maybe just remind people what is the orthogonality pieces

**SPEAKER_01** *01:48:56*

Yeah. So the orthogonality thesis, at least as, you know, Bostrom presented it, right, is that you can have any arbitrary degree of intelligence, okay, combined with any arbitrary goal. So it's just, you know, goals and intelligence are orthogonal. It can have any combination of that, right? Which I agree with. Yeah. And, and, and I, I don't, so I don't, I don't agree at least, especially if you're talking about again, general intelligence. So I think there's a, again, this word intelligence kind of like has a little bit of an ambiguity, right? Are we talking about general intelligence or, uh, you know, narrow intelligence? So I would agree. You can have any degree of narrow intelligence focused on any goal, right?

**SPEAKER_01** *01:49:42*

We're doing that today.

**SPEAKER_00** *01:49:43*

Okay.

**SPEAKER_01** *01:49:44*

Where I disagree is that you can have any degree of general intelligence focused on a, on a goal. I think there's a manifold there, you know, there's a landscape. Um, so in other words, the designs, if you, if you take the design space of, of a. Super general intelligent minds. Okay. The, the manifold of mind of that kind cross goal is a very small dimensional, you know, subset of that. Okay. And so you can't just make a counting argument and say like, therefore, almost all generally intelligent minds are bad because they've got these like stupid goals of, you know, building paperclips or whatever.

**SPEAKER_00** *01:50:30*

Let me just clarify your claim. So when you quoted what the When you quoted what the orthogonality thesis is, I would say you quoted a pretty weak version of it. I mean, I don't even know what's the official version, what's weak versus strong, but I consider it a weak version because you just quoted it as saying that you can have an arbitrarily intelligent mind that can have an arbitrary morality or an arbitrary set of values. So it seems to me weak to just say can because can is just in the sense of like in the space of possible algorithms, can it exist? So are you pushing back that it can't exist even in the total space of theoretically possible algorithms?

**SPEAKER_01** *01:51:10*

So I looked it up here. Let's just read the strong form of the orthogonality thesis from Less Wrong, which I'm assuming is our Bible for this purpose, right? Like our one true leader. Okay. So it says, there's no extra difficulty or complication in the existence of an intelligent agent that pursues a goal above and beyond the computational tractability of that goal, okay? And first of all, like I can't, it's hard to even make sense of what extra difficulty or complication in the

**SPEAKER_00** *01:51:47*

existence means.

**SPEAKER_01** *01:51:48*

Like that's really kind of unintelligible.

**SPEAKER_00** *01:51:51*

Let's just say exists in algorithm space. No, no, no.

**SPEAKER_01** *01:51:53*

Let's stick with this thing here. Because this really importantly summarizes my objection, which is there's no extra difficulty in the existence. What this means to me is that we have a design space of of minds and again i'm going to have to substitute in here intelligent to general generally intelligent okay so we had this design space of generally intelligent minds i think what no extra difficulty and complication what that means is this is uniformly distributed right that they're all kind of equally likely and that's what i disagree with i don't think okay the distribution of design space is uniform i think it's highly structured along a manifold in which the vast majority of general intelligences are

**SPEAKER_01** *01:52:40*

not are not mindlessly pursuing some stupid you know make paper clips goal is my point

**SPEAKER_00** *01:52:48*

Yes, so I understand that you have objections to a somewhat strong form, which may be the default form of the orthogonality cases. I just wanted to clarify, what do you think about the weak form, where I say, if I can navigate the entire space of possible algorithms, will I find algorithms in the entire Cartesian product of intelligence levels and values? General intelligence or narrow intelligence? General intelligence. No. No. No. So, so you disagree with the weak form of the earth. So for example, like you don't think that there is an algorithm in the space of all possible algorithms, which loves death and murder, but it's also like extremely intelligent.

**SPEAKER_00** *01:53:30*

So you think that's like an unlikely algorithm that could ever exist.

**SPEAKER_01** *01:53:34*

So, so I'm sure that again, general, general intelligent, right? So we're talking about, is there, is there somewhere in the space of all possible algorithms, a generally intelligent homicidal, you know, algorithm? Yes, that exists. There is not in the space of generally intelligent algorithms, a paperclip maximizer.

**SPEAKER_00** *01:53:57*

All right. In the space of, so what's the bottleneck? Because it seems like there definitely is an algorithm space, no? Why is that fundamentally impossible?

**SPEAKER_01** *01:54:07*

Well, I'm saying there's a manifold in there. I'm saying there's a relationship between goals and general intelligence. That, for example, the hypothetical paper maximizer is just almost by definition, you know, not generally intelligent. Because a generally intelligent super intelligence that decides to make, you know, paper clips is just stupid. like by definition. And so this is my point is that I don't buy the orthogonality thesis at all. I think there's a manifold structure in there, okay, in which there's relationships between goals and super general intelligence.

**SPEAKER_00** *01:54:48*

Let me just repeat back to you. Tell me if I'm getting this right. The whole concept of caring to make the universe into paperclips is not intelligent, right? Therefore, you can't have every possible goal with every possible intelligence levels because some goals are not intelligent. Correct. Okay. So that just seems like you can't really entertain the orthogonality thesis because we have a disagreement about the definitions of the words used in the statement of the thesis, right?

**SPEAKER_01** *01:55:18*

Well, what I'm saying is, what I'm saying is that first of all, at least the. Orthogonality thesis that's currently as of right now up on less wrong is unintelligible. Okay, he's done a poor job of explaining in English whatever it is he's trying to get across because the phrase extra difficulty or complication in existence is not intelligible. Okay, so A, I'm saying it's unintelligible. B, I'm saying if we try to make it intelligible, what I'm saying is that in the distribution of minds, it's not uniformly distributed. so therefore there's a manifold structure of some kind in there which implies it's

**SPEAKER_00** *01:55:59*

not orthogonal there's a function okay and you see why i'm asking about the weaker form because we're not even agreeing on the weaker form right so why jump to the stronger form let's keep talking about the weaker form okay i mean so in the weaker

**SPEAKER_01** *01:56:12*

form well if we take if we take here's my my hypothesis right is that There's not orthogonality because there's some manifold in there. So of the possible minds, if we restrict it to the subset that are generally intelligent, um, not all goals. Or on that, you know, I would even actually take issue with the concept of a goal for a general intelligence, right? Like I think a general intelligence has a multidimensional goal, but let's just for the sake of argument say it could have single-minded goals. I'm saying that not all single-minded goals fall on the manifold of general intelligences.

**SPEAKER_00** *01:56:54*

If we redefine intelligence as optimization power, or if we just restate the thesis and we say arbitrarily high optimizing power agents can have arbitrary goals, if that's another weak form of the orthogonality thesis, do you agree with that weak form?

**SPEAKER_01** *01:57:11*

So so the way I would phrase that, if I'm understanding correctly, is we want to sub out general intelligence for just intelligence.

**SPEAKER_00** *01:57:18*

Right. For for general optimizing power, because basically you took issue with the definition of intelligence. Like in my definition of intelligence, I defined a paperclip maximizer as potentially highly intelligent. But you said, no, no, no. By the definition of intelligence, I don't think it should count as being intelligent if it's really, really good at maximizing paperclips. So I'm like, OK, well, let's use a term that we both agree on its definition. So that's why I threw out optimization power.

**SPEAKER_01** *01:57:45*

Yeah, so maybe can I phrase it this way, which is you can have very optimal paperclip maximizers. You can have very optimal paperclip maximizers. But there will always be more optimal machines that refuse to be solely paperclip maximizers.

**SPEAKER_02** *01:58:14*

Okay.

**SPEAKER_00** *01:58:15*

Okay. So it sounds like you are disagreeing with the most recent weak form of the orthogonality thesis. So when I state arbitrarily high optimizing power agents can have arbitrary values, you're pushing back and you're saying, nope, the absolute highest optimizer power ones are never going to be paper clippers. Do I understand you correctly? That's correct. Yeah. And when I say never going to be, that's a statement about A perfect search through the entire algorithm space is never going to find a top-level intelligence paperclip maximizer.

**SPEAKER_01** *01:58:47*

Well, really, what I'm trying to get out here is that even if those you know, exist in principle, or they're even there in reality, what I'm trying to say is they're a vanishingly small portion of the space of

**SPEAKER_00** *01:59:05*

accessible minds, right? Okay, but that's a very different claim, right? A vanishingly small portion, that's a very different claim from it doesn't exist in the space of possible algorithms.

**SPEAKER_01** *01:59:12*

Well, then whatever. Then take it as don't exist. I don't care. Like, I mean, if you really are that hung up on...

**SPEAKER_00** *01:59:17*

Why? I think it's very interesting. Even the weak form of the orthogonality thesis, I think, is an important thesis. Like the claim that somewhere in algorithm space, there is an algorithm that is as intelligent as you want it to be, but also cares a lot about maximizing favoritism.

**SPEAKER_01** *01:59:32*

Explain to me why. So for example... If I say the probability, you know, is zero of that existing versus a probability is one times e to the minus 30. Okay, what difference does it make to you for your argument, for your policy, for what? Like, what's the practical difference?

**SPEAKER_00** *01:59:49*

The difference is that we can factor out how we disagree about the strong orthogonality thesis, because I think the probability is a lot higher than you think it is. But before we have that argument, let's at least both agree that it's not zero, because from a... From a computer science perspective, there's a lot of branches of computer science that just talk about a single best possible algorithm and don't try to do probability of algorithms existing, right? It's a separate question of like, does an algorithm exist? And then we can have a separate discussion of like, okay, but will researchers ever create the algorithm?

**SPEAKER_01** *02:00:19*

Okay, so for the sake of argument, right, I'm going to continue to deny that it's possible for now. At least, like, I don't think you presented an argument that it's possible, okay?

**SPEAKER_00** *02:00:30*

Okay, so you think a perfect search through algorithm space is not going to find it. The probability is zero.

**SPEAKER_01** *02:00:35*

Correct.

**SPEAKER_00** *02:00:35*

Okay.

**SPEAKER_01** *02:00:37*

That's what I think right now. You haven't convinced me otherwise. But let's suppose for the sake of argument, it's there with some probability. Choose whatever low number makes you happy. I want to know where you want to go with that for the strong orthogonality thesis. So let's suppose that there's three minds in the space of all possible Turing machines that are... Paperclip maximizers of the highest possible optimization power. Now what?

**SPEAKER_00** *02:01:07*

So I get to assume that they already exist.

**SPEAKER_01** *02:01:14*

No, no, not that they already exist. Like, well, you can't make that claim. You can't possibly make that claim. Like they're just in principle possible. Oh, okay. We could stumble upon one, right? So there's, in the space of all possible Turing machines, there's some handful of Turing machines that are paperclip maximizers of the highest possible, you know, optimality but not generally intelligent okay i see what you're saying yeah so yeah

**SPEAKER_00** *02:01:43*

you're making a perfectly reasonable claim you're saying look maybe all of these orthogonal agents exist maybe really smart agents that have really bad or really amoral i'm not saying they exist they're pot they're possible yeah yeah right they exist in a sense of like being uh elements of the set of possible algorithms in a mathematical sense okay Yeah, and then you're asking a very reasonable question of like, okay, how will the universe actually evolve, right? What algorithms will physically exist compared to the space of algorithms that could exist in that mathematical sense? Very reasonable question. And for that, we have to dive into the question of like,

**SPEAKER_00** *02:02:16*

well, how are the AI labs doing getting AI to do things that we value, right? I feel like that's kind of an empirical question and also, you know, try to project, extrapolate that trajectory. Okay.

**SPEAKER_01** *02:02:26*

Okay, well, I don't think we have time to get into that. We should one day, but how does it relate to the strong orthogonality thesis? Because you told me that if we resolve this, so we're now, for the sake of argument, we're in agreement that in the space of all possible algorithms, there are algorithms that are paperclip maximizers of the highest possible optimality, but not generally intelligent. How does that now bear it all on the strong form of the orthogonality argument? As posted on LessWrong.com.

**SPEAKER_00** *02:02:57*

The strong form of the orthogonality on LessWrong, which I endorse, is that I think there's a good analogy you can make, an accurate analogy, where if you want to guide an AI to have a utility function that cares about human stuff, it's analogous to the problem of guiding a rocket to go land on Mars for you. Like there is a lot of guidance required. And if you don't use the appropriate guidance, you're not going to gently land on Mars, right? You're not going to get an AI that cares about it. You're going to get an AI that cares about something else.

**SPEAKER_01** *02:03:24*

So that's the counting argument, though, right? So it's not enough that there's only three of them in this entire space. It's like there's so many of them that guiding it is a very treacherous course, right?

**SPEAKER_00** *02:03:35*

I mean, I think it's more complicated than the counting argument. It's an argument about, like, the nature of guidance, right? I mean, is it a counting argument to say it's hard to guide a rock to Mars? I mean, in some sense, yeah, but...

**SPEAKER_01** *02:03:45*

Okay, sure. So I think like, and I heard it, and I forget who said this once, but I thought it was a great analogy. They said like, right now, the way that we're kind of chimping along with our development of artificial intelligence is we're trying to land a rocket on the moon without understanding orbital mechanics. Right.

**SPEAKER_00** *02:04:06*

Right, yeah. It might even be sourced to Eliezer. He's got a whole post about that, which I love, by the way. He makes a lot of analogies.

**SPEAKER_01** *02:04:11*

I think Conor Levy may have said that to me, but somebody said that. That's kind of what you're talking about, right?

**SPEAKER_00** *02:04:21*

Yeah, I'm going to link this in the show notes. Eliezer Yudkowsky has a great post called The Rocket Alignment Problem, where he really takes these analogies really far, and I personally love it. Okay.

**SPEAKER_01** *02:04:30*

Yeah. So I think, um, is it, I mean, again, I'm not going to buy, I'm not going to buy the argument. However, I think the policy that it, that it points to is that we need to be spending a hell of a lot more time and resources on learning AI mechanics, right. Or AI alignment mechanics. Like, is that, that's where we would get to in terms of action that we should take. Is that correct or? Yep. Okay. Yeah. And I think, I mean, so I agree with that. I don't even need the, the orthogonality thesis to get, to get to that point. I mean, we definitely, you know, I mean, that's why I said I've been in favor of things like taxes and, you know, civil liability and,

**SPEAKER_01** *02:05:15*

and I'm not sure what else, but. Great.

**SPEAKER_00** *02:05:18*

I think that's a good place to wrap it. What do you think? Perfect. Enjoyed it. Yeah, likewise. So yeah, I mean, to summarize, we tried to hash out our disagreement about Turing machines versus finite automata, models of computation. It feels like we didn't get far in convincing each other, but at least we exposed enough of why we disagree that at least the audience can make up their mind. Fair.

**SPEAKER_01** *02:05:42*

Sure. I guess. I mean, yeah, I think we definitely talked enough that the audience can.

**SPEAKER_00** *02:05:48*

Yeah, I don't feel like there's much more we can say to each other. Right. It's in the audience's hands now. Yeah.

**SPEAKER_01** *02:05:53*

Yeah. That's curious. Yeah. OK.

**SPEAKER_00** *02:05:54*

And then I thought it was really fascinating to talk to you about, you know, Doomer topics because. It sounds like, you know, you're not coming in with a stuck position, right? You're willing to engage in the arguments. You're willing to update your view. You have that larger background of like, yeah, life is fragile. We don't have plot armor, right? So we're coming at it from the same side of the table here.

**SPEAKER_01** *02:06:16*

No, absolutely. I mean, I think, and interestingly enough, I think even though we have obviously like quite different perspectives, we actually want the same thing in terms of, in terms of, of policies, which I think is, is interesting. I mean, you know, I think, I think too much time is wasted on, on doomers and not doomers or whatever, whatever we're called, whatever labels exist. arguing about the differences in theory, right? Rather than just focusing on let's, what do we agree with on policy? I mean, and just get it implemented sooner rather than later. Absolutely.

**SPEAKER_00** *02:06:54*

Great. And, you know, the fact that you came into the lines then and you were such a great sport and you offered to have this conversation, I just want to let everybody know if I've ever done a reaction episode or named you in Doom Debates, you're automatically invited to do the same thing that Keith did. Come on over. You got a right to reply. We'll have a friendly back and forth and you can make your best case. And, you know, I won't interrupt you or, you know, maliciously edit or whatever. You can make your full unedited case to the Doom Debates viewership. Thank you for having me on. Yeah, thanks so much for coming on. Really enjoyed it. I hope to keep the conversation going.

**SPEAKER_00** *02:07:29*

I love the work that you're doing with Machine Learning Street Talk, by the way. So if you guys like Doom Debate, I definitely recommend at least checking out Machine Learning Street Talk because they're constantly putting out good quality discussions. And some of them I agree with, some of them I disagree with, but there's no question they're doing great work. Yeah, thanks again. I appreciate it. Thank you. Once again, I'm really grateful to Keith for agreeing to do this. I think the back and forth we had was super friendly and productive. It's not just about hashing out our particular disagreement. It's also about proving to the world that this is how discourse can work.

**SPEAKER_00** *02:08:00*

That people have very different beliefs about something like the limits of LLMs, when the stakes are so high that whoever's right might have a much better mental model of how doomed we are. Even in that situation, we can just have a friendly conversation anyway, and we can just honestly tell each other where we agree and where we disagree. It's not that hard. You just have to have a social norm and expectation that people do it instead of just retreating to their own camps. So luckily here on Doom Debates, we're starting to see a snowball effect where the show is getting more and more popular. More and more guests are interested in coming on, and that makes the show even more popular.

**SPEAKER_00** *02:08:32*

And so by this time next year, I'm expecting a lot of very high quality debates, not necessarily all of them involving me. Sometimes I'll even bring on two other guests to debate each other. Because as you know, the whole mission of Doom Debates is to raise mainstream awareness and urgency of near-term AI extinction risk. and to create the social institution for high-quality discourse and debate. People like Keith, who are coming on and being good sports, even without the social expectation that you have to do that, they're really helping the cause, and I appreciate it. Now, as for you, the Doom Debates listener, You have to do your part by not being a dick in the comments, okay?

**SPEAKER_00** *02:09:11*

Normally, I'm proud of my audience. You guys leave mostly great, supportive, productive comments. But I have seen a few stray dickish comments go by, and I'm not going to tolerate that. So if you're being a dick to Keith in the comments, I'm going to ban you from commenting, okay? I'm not a pro-censorship guy. The last thing I want to do is ban. But if you can't follow basic rules of good discourse, if you feel like you have to be a dick instead of just arguing object level, then you can't comment in my forums, okay? Because it's too hypocritical to be like, yeah, let's have high quality discourse and then have comments like, Keith can go to hell, you know,

**SPEAKER_00** *02:09:44*

no comments like that, okay? And it's really not even the right vibe because I like Keith, I like machine learning street talk, I like keeping the dialogue open, and Keith and I have a lot of common views and interests, as you heard. So thanks for remaining civil. And also, the other way you can do your part in case you've forgotten is you can smack that subscribe button. You can share this episode. You can do all kinds of things to get us to that 2,000 or 100,000 YouTube subscriber mark. You know, just when I was feeling so good about myself for crossing the 1,000 YouTube subscriber mark, one of my commenters was like, How come a thoughtful guy like you only has a thousand subscribers and all these

**SPEAKER_00** *02:10:18*

channels that are talking BS about how AI is great have like a million subscribers. And I was like, you're right. I'm getting screwed here. So let's help rectify the situation. By the way, if you went on my sub stack doomdebates.com before this episode and you pledged a premium subscription of $10 a month, then you got to see behind the curtain of how I was preparing to talk to Keith and what topics I was putting into the outline. You got that kind of insider access and you even got to tell me your thoughts about how I should approach talking to him. So if you want that kind of access, I don't just give that to anybody. You have to go to my sub stack doomdebates.com and pledge that you're going to pay me 10 bucks.

**SPEAKER_00** *02:10:57*

Just because I think it's good to maintain a separation of like the brain trust compared to the mainstream audience. I think it works well. And of course, 99% of the value will always go out publicly for free to the mainstream audience. But it's a really cool, unique, fun, productive experience to also have this brain trust of people who are tossing their Hamiltons at me. It's fun to do both. Thanks for watching. Keep your comments coming. And I'll see you on the next episode of Doom Debates.

Source: https://lironshapira.substack.com/p/dr-keith-duggar-has-a-high-pdoom#transcript
