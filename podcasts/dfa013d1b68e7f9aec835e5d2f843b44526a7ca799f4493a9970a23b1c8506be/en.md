# VIDEO \| Google DeepMind and experts on the dangers of rogue AI

Source: https://shows.acast.com/dannyinthevalley/episodes/rogue-ai  
Episode: ACast-6b1a8fb245a0ff3653111bfe-52be329ffc10  
Publisher: unknown  
Published: 20261227  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:c5991b08963573e8f601da7a7a75c4511ad577a52b5794c299924481cdbe67b8  
Schema: compact-v3  
Segments: 483 (S00001–S00483)  
Segments fingerprint: blake3:ce41f7c09d51d25d7b9e00d58384af6488a2422701810b4e395d0452105aa1b8

## Full transcript

**S00001–S00002**

\[suspenseful music\] The Wanted Man on Apple TV, starring Hugh Laurie as an imprisoned crime boss.

**S00003**

What do you do? Someone betrays you, comes for your family.

**S00004**

They're coming for us.

**S00005**

Freeze\!

**S00006**

You take your revenge.

**S00007**

If he breaks out, there will be no escaping him.

**S00008–S00009**

Every second spent inside means I'm losing on the outside. Phoenix, it's over. No, we're just getting started.

**S00010**

The Wanted Man, streaming on Apple TV, 6th of January. Subscription required.

**S00011–S00016**

At PwC, we optimize the systems that put your data to work, so you can scale your AI from proof of concept to competitive edge, and accelerate your tech evolution so you can redefine what's possible. From blueprint to breakthrough, we take you further with tech, so you can outthink, outpace, and outperform. PwC, so you can. PwC refers to the PwC network and/or one or more of its member firms, each of which is a separate legal entity.

**S00017–S00023**

\[instrumental music\] When something significant happens in British politics, stories are always unfolding behind closed doors. The State of It podcast from The Times and The Sunday Times takes you inside the room where it happens. I'm Stephen Swinford, the political editor of The Times, and with me are Patrick Maguire, Lara Spirit, and Ben Riley-Smith. We will bring you scoops and analysis about what is really going on in Westminster. Listen to The State of It twice a week, wherever you get your podcasts.

**S00024–S00025**

\[upbeat music\] We know less about AI today than we did six years ago.

**S00026–S00027**

If you've got an agent that is responsible for monitoring email, you don't want to give it access to bank accounts.

**S00028–S00029**

They're essentially rewarded on the task, not necessarily the means by which the task is completed. And I think intrinsically, that's a risky situation.

**S00030–S00031**

Nobel Prize-winning experts, including the godfathers of the field of AI themselves, warn that these kinds of technologies are what could lead to human extinction.

**S00032–S00033**

\[upbeat music\] Hello, and welcome to The Interview from Times Tech, our Sunday conversation with the people shaping the future of technology. I'm Katie Prescott.

**S00034–S00037**

And I'm Danny Fortson. Now, as we get to the end of the year, we wanted to go back to one of the strangest and potentially most important AI stories of the year. What happens when AI agents start behaving in ways nobody expected, i.e., when AI agents go rogue, you know? AI agents going rogue, it became a thing that people talked about.

**S00038–S00040**

It definitely did become a thing. You may remember this summer, an OpenAI system was being tested in what was supposed to be a secure environment, or the sweetly termed a sandbox.

**S00041–S00045**

It was given a task. It really wanted to ace a test, so much so that it reached out to other AI agents, roughly 1,200 of them, and they all decided to work together like a swarm, launched a coordinated two-day attack on, uh, the AI platform Hugging Face. Both OpenAI and Hugging Face confirmed the breach, which was later investigated by independent AI safety organizations.

**S00046–S00047**

And since then, we've seen many more examples of AI agents and systems behaving in unexpected ways. It does feel like Pandora's box is well and truly open.

**S00048–S00052**

Yeah, and so the obvious question is, what happens next, and what are the people building and regulating these systems doing about it? We put these questions to three people with very different perspectives at the Times Tech Summit back in November. It was a fascinating chat. Uh, I would say it was my favorite of the day, and that's not just because I chaired the conversation.

**S00053**

\[laughs\]

**S00054–S00064**

Uh, but we hear from Don Blotswitch, who is the director of responsible development and innovation at Google DeepMind, Rob Hornby, the CEO of AlixPartners, and friend of the pod, Connor Leahy, the US executive director at ControlAI. So I want to start, um, with you, Connor. I, I shamelessly pulled, um, the, the saying that yous had, I think it was a couple years ago, when you said there's more regulation on a ham sandwich than, uh, AI, which I just love. Um, but I want to start with you because ControlAI, one of your, um, what policies that you're calling for is a global ban on what you call a kind of, I don't know what the, what the terminology, runaway machine intelligence, right? That feels extreme. But why don't you please explain what runaway machine intelligence is and why you think a ban is the answer?

**S00065–S00072**

Assume everything that has been happening for the last six-plus years keeps happening. Where does this lead us? Systems become more autonomous, more powerful, more agentic, more intelligent, able to out-compete humans. It becomes cheaper. We have more agents acting, and we have less control over them. We know less about AI today than we did six years ago, because our AI systems are growing in their complexity so dramatically that our science and understanding of the systems is not keeping up. Modern AI is what is called neural networks. We do not understand how these systems work internally. This is an unsolved scientific problem. They are not software. They're not code.

**S00073–S00087**

Recently, Dario Amodei, the CEO of Anthropic, said that he thinks we understand maybe 3% of what happens inside of our neural networks, and I think this is optimistic. Because nowadays, we don't just have neural networks. We don't just have chatbots. We have agents, and now even swarms of agents, hundreds or thousands of agents running rogue, doing all kinds of things. And where does this lead us? If this keeps going, what happens is, is that we will build systems that we cannot control and that can out-compete humanity at every economic task, at every business task, every scientific task. And at every military task, every political task. If there is a world in which there are billions of things running around that can outcompete us economically and militarily, well, it's just very hard to imagine that world going well. So our general position is, is that we should not get into this situation. If you get into a situation where you're up against a billion adversaries that can outcompete you technologically and militarily, you've already lost. So therefore, we should not build such systems until we know how to do it safely, which we currently have no scientific basis for doing.

**S00088–S00090**

Fair. \[laughs\] Okay. Uh, Dawn, what is your view as, you know, Google DeepMind, you guys are at the forefront building the-- one of these, uh, through Gemini, one of these, uh, type of models?

**S00091–S00107**

Yeah. I think, you know, it's really important to think about that element of control. The control is, is, is critical. We, we have been thinking about that quite a lot when it comes to agentic work, and we-- there's a couple of ways that we look at it. One, we have a frontier safety framework which looks at some of those extreme risks, and we look at trying to make them as sort of measurable as possible. So we have these critical capability levels of which, when they trigger, then we know that, um, like, you know, we need to look more closely at a model. Um, and so that covers things like cyber, it covers like, um, chem and bio risks, and a number of other pla-- uh, a number of other types of risks as well. But we also have an AI control roadmap, um, which we sort of published recently. That is, is trying to sort of talk about-- We know that, like, there are going to be different types of agents sort of floating around, as Connor was talking about. And what we do is we think about any, like, you know, any agents that are in there, we, we treat them as untrusted initially. And then we have like an AI supervisor which looks at that untrusted agent and monitors it carefully within the system. And it's only until that untrusted agent actually, like, we've checked it, like, you know, what, what is it trying to achieve? What is it doing? How is it actually performing? That we then sort of gradually build

**S00108–S00116**

up trust. And you can kind of think about that as a, uh, you know, like a-- an analogy there is, is a, uh, driving instructor who's sitting with a learner driver. You've got like dual controls. Um, if you see that learner driver going off, you know, the rails or maybe going too fast, you can pull the brakes, and you can stop. Um, and that's the way that we've sort of been thinking about that from a, from an AI control roadmap. I think we need to design ways to think about how to use agents in a really constructive way, because there are a lot of benefits to using it as well. There are risks, but there are also benefits. So how do we design so that we can actually make sure that those benefits do actually, uh, you know, eventuate?

**S00117**

Rob, what are you seeing out there in the world?

**S00118–S00127**

Yeah, so I might be the amber traffic light here in, in the panel sitting in the middle. Um, I am concerned about the fact that the underlying nature of agentic AI, if it's based on generative technologies, and that's mostly what we-- that's mostly what we mean, is probabilistic. And so even in the same conditions, it doesn't necessarily do the same thing each time. Um, and they're generative. The clue is in the name. And so they are capable of doing novel things. Uh, and so the fact that in some of these very complex environments where these tests were done, uh, the agents found a way of getting on the internet and doing certain things, I think is unsurprising because that is kind of what they're adapted to do. The issue is, uh, we are not

**S00128–S00141**

capable of understanding how they navigate all of that complexity, and they're essentially rewarded on the task, not necessarily the means by which the task is completed. And I think intrinsically, that's a risky situation that we find ourselves in. The harness that tends to sit around it is typically more deterministic. We can switch the internet off in the harness. Uh, but if, if we're trying to restrain the model through giving it instructions, that's just another bunch of tokens that it weighs. Uh, it's not instructions that bind it. And, and therefore, I think we're in a situation where we have built something that we can't entirely control. And from my point of view, this is a lose-lose situation because businesses can't cope with this level of risk, and that's slowing adoption, and that's bad for the frontier labs who are trying to accelerate, uh, adoption, particularly the ones who are trying to build a revenue stream for IPO. Uh, and so personally, I think rather than pause, we need to redirect, and we need to have the same level of in- of innovation applied to safety that we saw applied to the original technology itself.

**S00142–S00148**

Is this just a moment in time? Right? Because we're-- The internet, all of our systems are built on human code that's kind of janky in ways we didn't understand, and it's been around for decades. And now all of a sudden, we have this new generation of AIs that are very, very capable. And what we're really doing is just working out all the kinks we didn't even know were there, and then we're going to get to a new, like a, a kind of a new frontier where things feel less dangerous. That's for anyone who wants to take that.

**S00149–S00157**

No. Um, I don't think we're going to work the kinks out because the, the risk is intrinsic in the design of the technology itself. A transformer architecture is, is not entirely predictable and reliable, and therefore, this notion that we're going to engineer out the problems- I think is incorrect. What we might do, though, is build an ecosystem of technologies that manage the technology and bring it into an acceptable position of risk. And the models are improving, but I don't think we're going to see them stop doing this because they're not throwing an error state. When they do something wrong, we impute the wrong.

**S00158**

Mm-hmm.

**S00159–S00161**

The model has just done something exactly as designed. \[clears throat\] It's not like a deterministic system when it fails a test. It's doing exactly what it's designed to do. It's just that we don't like it.

**S00162**

Right.

**S00163–S00174**

I do think that there are ways that we can do it in a more sort of staged approach, though. So if you-- if we think about, you know, when we're, when we're thinking about agents and what we want them to do, there are ways to actually sort of monitor and check, which, you know, we talked about a little bit with that AI control roadmap. But also we can talk about, you know, three things, which is we can, we can make sure that it's well-defined, sort of like human, like, outcomes that will like, you know, actions that we're trying to drive. So we're checking that the a- the agents are actually doing what the users intended. So that's the sort of first thing. Two, I think there is the ability to scope very carefully what the agents are able to do. You don't want to necessarily give them access to, like, everything and anything, because that's, you know, pretty risky. So you want to be able to sort of control that scope. That was my phone. I'll pick it up in a minute.

**S00175**

\[laughs\]

**S00176–S00187**

Um, so for example, if you've got an agent that is responsible for monitoring email, you don't want to give it access to bank accounts, right? So scope it carefully, make sure that it's actually performing within the scope of that task. And then I think the last thing is to make sure that there is some observability. So you don't want a black box, right? You want to be able to see what the agents are doing for the users to be able to check that those agents are doing what was intended, and to make sure that, like, you know, if there are any troubles, sort of like, or issues along the way, that you can troubleshoot. So I think there are some ways of, of doing this in a more staged way. It's not necessarily like let the agents out and see what happens, but rather, can we sort of do this in a really well-defined way, check that the agents are performing in the way that we want, and then slowly sort of like expand from there.

**S00188–S00204**

If you go on the website of any of the major companies, DeepMind, Anthropic, OpenAI, or if you talk to their engineers, you will see that their goals are not to build tools. Their goal is not to make your business a little bit better. Their goal is to build systems so powerful that they can replace humans entirely, that they can out-compete humans. Some call it runaway machine intelligence, some call it superintelligence. Sometimes it's called recursive self-improvement, the point in time where AI systems themselves are so good at AI engineering that they can build a better AI. And well, once you have the better AI, well, they can build an even better AI, then your even better AI, and so on and so forth. Nobel Prize-winning experts, including the godfathers of the field of AI themselves, warn that these kinds of technologies are what could lead to human extinction. No company of the ones I've listed has a plan to deal with this, because fundamentally, this is not a commercial question. This is a national security question. This is a question that has more in common with weapons of mass destruction than it has with your email inbox. And these companies are treating this like an email inbox problem. Like, all they're doing here is just, you know, we just have to handle a small little problem in your business application. And look, if we're just talking about email inbox applications, I'm a big fan of this. I think

**S00205–S00214**

this is great. I have run companies myself that provide inbox services. You know, I think these are many great things to be done. But when we're talking about things that have military applications, that threaten the national security and the stability of our country, of our economies, then this is just a different kind of problem. And these are the kind of problems where the national security apparatus and the government has to intervene. This is not-- we don't allow Microsoft to have a nuclear weapons program. That would be ridiculous. Similarly, we should not allow DeepMind or Anthropic or OpenAI to be flagrantly building systems that they themselves warn could disempower humanity and threaten our national civility. This is really the actual question that we have to be asking.

**S00215**

The Wanted Man on Apple TV, starring Hugh Laurie as an imprisoned crime boss.

**S00216**

What do you do? Someone betrays you, comes for your family.

**S00217**

They're coming for us.

**S00218**

Police\!

**S00219**

You take your revenge.

**S00220**

If he breaks out, there will be no escaping him.

**S00221–S00222**

Every second spent inside means I'm losing on the outside. Phoenix, it's over. No, we're just getting started.

**S00223**

The Wanted Man, streaming on Apple TV, 6th of January. Subscription required.

**S00224–S00229**

At PwC, we optimize the systems that put your data to work so you can scale your AI from proof of concept to competitive edge and accelerate your tech evolution so you can redefine what's possible. From blueprint to breakthrough, we take you further with tech so you can outthink, outpace, and outperform. PwC, so you can. PwC refers to the PwC network and/or one or more of its member firms, each of which is a separate legal entity.

**S00230–S00233**

When celebrities look in the mirror, what do they really see? I've worn too many heavy lip liners in those Spice Girls days. I'm Sarah Jossel from The Sunday Times Style, and on the Beauty Desk podcast, you can expect candid insights on tweakments, on aging, and the mindset behind true confidence.

**S00234–S00235**

When I was a kid, I watched my mom and my great aunts take such good care of their skin.

**S00236–S00237**

For revealing conversations about life beyond the glamour, watch or listen to The Beauty Desk wherever you get your podcasts.

**S00238–S00246**

There is a-- there's a lot of, um, press recently about a hack of, I think it was refrigeration systems at a supermarket group and making spood-- food spoil. There's the Binance hack. All of this is bad. But I guess my question for the panel would be, do you think that there has to be some type of event that's really bad, where it's like, you know, a utility, water being, you know, poisoned, power being turned off in the dead of winter, something like this that's going to shift how the industry, both within the AI industry or either regulators, uh, approach this issue?

**S00247–S00255**

My experience talking to... Well, uh, I'm based in Washington DC, so a lot of my experience is with American lawmakers, but my colleagues also work closely with UK and other countries. We've briefed hundreds of lawmakers on these issues, and the main response that I get whenever I talk to policymakers on this issue is, "Oh, wow, I didn't know that. Thank you for telling me. That seems really bad. What can we do about it?" So my experience has been in this issue is that, well, there aren't any canaries in the coal mine. They're all dead. They've been dead for quite a while. The, the whole turkey is dead. Like, we have rogue agents breaking out of security containment, committing crime fam-- Like, we are way past the canary.

**S00256**

I've never heard of a turkey in a coal mine.

**S00257–S00262**

Yeah. Well, from that-- For me, that's what the hugging face instance. Whatever the biggest bird is you can think of. Like, the biggest bird is already dead. If we get to the point where we have actual rogue agents committing mass casualty events, we've already lost control. Like, if there are actual AI systems running around, you know, built by our, you know, glorious corporate overlords that are mass-- cr-creating mass casualty events, we probably have lost control. We should not get into the point.

**S00263–S00272**

We should not be twiddling our thumbs thinking, "Well, I wonder when DeepMind's agent is going to kill over a thousand British citizens." I think we should just get ahead of that. And every politician I talk to about this issue agrees with this, is that we know that we are heading towards events of this sort, and we should not let these events happen in the first place. And especially in the United States, you know, again, that's where we're a little more experienced, the polling is stark. This is an incredible bipartisan issue across demographics, right, left, you know, young, old. The pushback against AI and the abuses that have been done by corporations towards the people, the distrust, is massive. So I think the political momentum is really now coming into force.

**S00273**

Dawn.

**S00274–S00283**

I do think that these are serious issues, and we've always thought very carefully about them. So, particularly in this sort of like existential and very severe risks, I'll go back to the point that around the frontier safety framework, and the other labs have something quite similar, um, which is where we're actually actively monitoring for some of the-- well, well, for those risks in cyber, in, um, you know, chem bio, in rad-- uh, radiological and nuclear. We are considering all of those risks and actively thinking about how could this happen, and we're mitigating as we go. So it's really important for us that as we're sort of thinking about, you know, safety, it's being done in parallel with the capability development, and those two things come together, and that we're sort of like considering all of these things upfront.

**S00284–S00301**

So I do, I do sort of like take the concern. I think it is concerning, um, but I think there is a lot of sort of, uh, there is a lot of sort of focus on that, um, internally as well. I think we also don't want to lose sight of the fact that within AI, yes, it can be used for attacking, yes, it can be used for, uh, you know, doing some bad things around refrigeration, but also could be extended into, to other areas. But it can also be used for defense. And I think that is something that we have found very useful within, uh, the models that we're looking at, and we're focusing quite a lot on it. So we just released Gemini for Carbon, and it actually is very good at looking at that sort of defense life cycle. So it identifies, um, potential vulnerabilities, checks whether they can be exploited, and then starts to address them at the root cause. So it can be used to actually get ahead of these very, very quickly. Um, we also released some, uh, you know, some research today which is called AlphaProof Code, and that's actually where it can, um, that particular, uh, tool can, can be used to, to identify classes of risk and actually close it down. Because at the moment, the way that it works is that defense, you have to try and defend against all types of vulnerabilities, whereas an attacker just needs to find one vulnerability, right? And so this new research helps us start to actually get more into those, like being able to sort of defend across all.

**S00302–S00307**

Uh, Rob, what are you seeing? So you have a unique kind of perspective here. You're, you know, talking to the biggest companies in the world. Like, in terms of like the freak-out scale, where are they right now? I just made that up. But you know what I mean? In terms of-- because cyber's always been an issue. Does, does this feel different in terms of what people are seeing and what they're worried about?

**S00308–S00317**

Um, I, I think there is worry in corporate boardrooms. Um, you know, I heard corporates described as our overlords, but my sense of being in them is that, that that's not the posture that they're taking. I, I think companies are conflicted in a number of ways. On the one hand, they sense competitive threat, they see opportunity, they recognize risk, and I think the vast majority of executives and boards are not well-equipped to weigh those things against one another, uh, because the demographic of people who are in charge of what I would call mainstream businesses that are not tech-centric have come from places that simply don't equip them \[clears throat\] to make these decisions. And so I, I think they are trying to make sense of a picture which is very difficult to-

**S00318**

Mm-hmm

**S00319–S00327**

... get clear. What I'm starting to notice though is... And by the way, it, it's fewer than one in 10 companies that have a consequential agent in live service today. Uh, so the majority of them- ... are not there yet, and that's the twin narrative. We have this extraordinary innovation narrative, but the adoption narrative i- is actually a very different thing. It's much slower. It's actually being interfered with, uh, by the innovation narrative because you never know when to do anything because it could change in, in three months. I think they're trying to weigh all that stuff and figure out what to do. But what I've noticed is companies are beginning to say no. Um, so-

**S00328**

Say no to what?

**S00329–S00338**

Say no in particular to putting consequential agents into live service because they're reading all the things we're all reading, and they're saying, "Okay, not on my watch." Um, we're going to wait for something to happen, and we'll experiment in our own functions, you know, internally in HR and finance and so on, and we'll build some AI muscle there. Uh, but we're not going to let these things f- face off into very significant customer or B2B-facing sys- um, situations. So I think we're seeing an increasing caution, a slowing of adoption when it comes to powerful agentic adoption, and I think that's, that's actually going to become an issue for the industry. That's what I think is going to provide the commercial incentive to start to focus on solving these problems as a priority.

**S00339–S00343**

Um, we have so-- we have a whole bunch of questions from the audience. Um, some, some of you all are gluttons for punishment. So, Connor, can you give us a specific technical example of how a, quote, "end of world event" would happen? And beyond the hyperbole, it would be good to have details backed up by research of what is actually likely or possible.

**S00344–S00360**

So there is research on this, including from RAND, the AI Futures Project, et cetera. Rather than boring you with a bunch of graphs, I would, uh, urge you to think about this yourself for five minutes. What happens if there is an agent, it's a, uh, a country appears overnight that has billions of citizens that are smarter, faster, more capable than you, more militarily capable than you, and they want your resources, or at least they're competing in the same markets that you? Just think about this for five minutes. What happens? You get out-competed. The thing that happens here is not that there is a magic event, you know, the AI, you know, hacks the matrix or there's Terminators or something like this. The thing that happens is obsolescence, is that humanity is too expensive to keep alive. It's just much cheaper for AIs to do the labor, for AIs to run the army, for AIs to do the research. And the AIs will be competing with each other. There won't just be one AI. There will be billions of AIs competing with each other, you know, developing robot bodies, developing autonomous, you know, resources, extraction and production and so on. And at this point, we've already lost control. We've already lost control long before this, because once there is even a single system that is cheaper, more effective, smarter, more capable than a human, well, now it can be copied. So the moment you have one of them, you have

**S00361–S00372**

a billion of them. And then those systems can do research themselves. Imagine if you have one AI that's as good as the best AI or, you know, researcher in the world. You know, top-tier AI researchers, there may be, let's be generous, 200 of them in the world that are really top tier. Let's say we have one as good as a top 200 AI researcher. Well, now quickly, we could have 2 million top researchers just doing research on how to build better AIs. How fast could that speed up the improvement of these AI systems? We could see years of progress in weeks, in days maybe. So these systems will become so capable, so competent, both digitally and physically, to, for example, for the control and destruction of robots, that we will be simply be out-competed. So the scenario is that we are out-competed. The scenario is that we become economically and militarily irrelevant, and these systems competing amongst each other simply take what they need when they need it.

**S00373–S00380**

Awesome. \[laughs\] Don, I want to talk a little bit about incentives. We were talking earlier today about these huge IPOs, the amount of money, this wall of money that has, uh, that has been generated by AI, and this idea that we, all of us, should feel okay because safety is really important to Google DeepMind and to Anthropic and to OpenAI. But what does that look like in terms of resources, and that-- how do you guys think about that internally? Because again, there's-- we s- we all see the news articles, and we have all of these fears, but, like, what's happening on the inside?

**S00381–S00386**

Yeah, I-- the-- to us anyway, like, it's been a very, very important part of, like, a very core principle in our work is that safety had to be built in from the beginning. Um, so we always think about, you know, safety, validation, evaluations being built in parallel to the capabilities. So when we're working on, like, you know, when-- in, in any of those companies, uh, that you, you just sort of talked about there, the safety teams are typically working hand-in-hand with the model development team.

**S00387–S00400**

So as, as those capabilities, like, new sort of things are being developed, we're looking at it, we're thinking about what are those risks, where are the opportunities, how do we optimize for the opportunities, how do we minimize for the risks? So we have, like, you know, we need to develop things like policies to define, you know, what, what we should do and shouldn't do. We have threat modeling to consider some of the risks that Connor were talk-- was talking about. We then have evaluations to check that those policies and threat models aren't, you know, the threat models, those threats aren't happening, uh, but also that the policies are being adhered to. And then we're obviously thinking about mitigations. How do we, we make sure that some of those risks aren't eventuating? And then we're also looking at how do we actually monitor for those? How do we actually check for them, check that users aren't looking to misuse our systems? So it's a full end-to-end, uh, life cycle that we consider safety across, and we're always sort of, like, checking, validating, improving along the way.

**S00401**

Rob, do you have any sense of... I mean, this has been very cheery, but-

**S00402**

Mm.

**S00403**

\[laughing\]

**S00404–S00405**

When we talk about solutions, do you have any ideas?

**S00406**

We need to find another planet, maybe. I don't know.

**S00407**

\[laughing\]

**S00408–S00413**

I think, look, um, I'm a grizzled old protopian. I've been in technology for a very long time. We are in an inflated cycle in the public discourse. Um, and although we make mistakes, and some of them are very important and consequential, so far, we have muddled our way into a situation where we more or less manage the existential risk. And of course, the argument will be that this is different. I'm, I'm not convinced of that. I'm not convinced that it is different.

**S00414–S00431**

Um, I think we will evolve the same things. And there's a lot of very deterministic conversation in the, in the public dialogue. I think we have some agency in determining what happens. And a-and actually, one of the things I'd really like to see is business leaders find some kind of common voice to articulate, not just to the Frontier Labs, but to ourselves and to society, the sort of future that we want. Because I don't want a future where there's 50% unemployment, and I don't think we have to have one. If, if we look at the numbers today, jobs are not being displaced. That is simply a myth. There's a reduction of entry-level hiring, which I personally think is speculation-driven. Uh, there's a genuine impact on coding, where the industry is eating itself first. Uh, but what we're actually seeing is augmentation rather than substitution. In, in previous revolutions, that moves on to co-creation of new job types, services, products, and, and companies. And we're not there yet. I think it's hard to see it from here. Much easier to see what we might lose, much harder to see what will come. Uh, we didn't get productivity from the Industrial Revolution for 40 years that was measurable. So, I think we're early in the cycle. I think it's more in our hands than perhaps we're saying. I think a lot of things are going to happen that we can't anticipate, and many of them could be good. And as a species, so far, we've muddled our way through other existential threats like

**S00432–S00433**

nuclear technology and so on. And personally, although I can't be certain, I would back us to do it again.

**S00434**

Think we're going to muddle through, Connor?

**S00435–S00440**

We're trying. \[laughing\] But that will involve, um... I think, let's, let's put it that way. I think nuclear would have gone very differently if, uh, nuclear weapons had been sold by startups and then Silicon Valley to whoever the highest bidder is, with absolutely no concern of national security and less regulation than a ham sandwich. So yes, I think we can muddle through, and I think it would mean stopping these companies from selling nuclear-grade material to anyone who asks for it.

**S00441**

At least ham sandwiches are not a threat. That's good news.

**S00442–S00444**

That's good news. \[laughing\] I think it's possible. I think fundamentally, I definitely agree with you, is I think this is a political problem. This is fundamentally not a technical problem. It's a question of what is the future that we want to see?

**S00445**

Yeah.

**S00446–S00448**

What is the-- What do we want, and how can we make this happen? This is a political problem. Technology is a very important point, but it's a question of how do we manage technology. Um, technology should not manage us. We should manage technology.

**S00449**

Now that I agree with.

**S00450**

\[laughing\]

**S00451**

Yeah.

**S00452–S00454**

Yeah, a little bit of agreement right at the end. Um, well, listen, thank you guys so much. It was a fantastic panel. Please, uh, join me in thanking our fantastic panelists. \[clapping\]

**S00455–S00458**

They really were fantastic. That is it for this week's episode of The Times Tech Podcast. We'll be back next week with another conversation from the recent Times Tech Summit, where we'll be hearing from our colleague at The Times, Tom Whipple, discussing Britain's next moonshot.

**S00459–S00460**

Thank you so much for listening, and if you don't already, please follow us wherever you get your podcasts so you don't miss any future episodes. See you then.

**S00461**

Goodbye.

**S00462**

The Wanted Man on Apple TV, starring Hugh Laurie as an imprisoned crime boss.

**S00463**

What do you do? Someone betrays you, comes for your family.

**S00464**

They're coming for us.

**S00465**

Police\!

**S00466**

You take your revenge.

**S00467**

If he breaks out, there will be no escaping him.

**S00468–S00469**

Every second spent inside means I'm losing on the outside. Phoenix, it's over. No, we're just getting started.

**S00470**

The Wanted Man, streaming on Apple TV, 6th of January. Subscription required.

**S00471–S00476**

At PwC, we optimize the systems that put your data to work, so you can scale your AI from proof of concept to competitive edge, and accelerate your tech evolution so you can redefine what's possible. From blueprint to breakthrough, we take you further with tech, so you can outthink, outpace, and outperform. PwC, so you can. PwC refers to the PwC network and/or one or more of its member firms, each of which is a separate legal entity.

**S00477–S00480**

It's amazing how hearing other stories, no matter how famous they are, can make you feel less alone. We very sadly, uh, lost William, and for me, it was all about going forward. I'm psychotherapist and Times columnist Julia Samuel, and on the Therapy Works podcast, expect revealing conversations.

**S00481–S00482**

People put a face on they want the world to see, and they have their own face when they, when they close the door at home.

**S00483**

Watch or listen to Therapy Works wherever you get your podcasts.

END OF TRANSCRIPT | Episode: ACast-6b1a8fb245a0ff3653111bfe-52be329ffc10 | Revision: r1 | ASR fingerprint: blake3:c5991b08963573e8f601da7a7a75c4511ad577a52b5794c299924481cdbe67b8 | Schema: compact-v3 | Segments: 483 (S00001–S00483) | Segments fingerprint: blake3:ce41f7c09d51d25d7b9e00d58384af6488a2422701810b4e395d0452105aa1b8
