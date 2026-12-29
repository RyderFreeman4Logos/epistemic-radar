# Summary

Kenneth Stanley 借生物演化和技术发明说明，预先规定目标可能让探索者错过关键的中间步骤。Liron 认为，即使路径未知，探索仍可服务于长期目标，获取资源也可能成为不同系统的共同手段。Stanley 承认失控的危险，同时担心停止进步会失去减轻苦难的机会。

Source: https://lironshapira.substack.com/p/debate-with-a-former-openai-research#transcript


---

# Debate with a former OpenAI Research Team Lead — Prof. Kenneth Stanley

Doom Debates · 2025-01-06

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:00*

You were at OpenAI at a very interesting time at the dawn of the LLM revolution. I mean, I was leading the open-endedness team. I started the open-endedness team there at OpenAI. And so I was really interested in what do these new giant models mean for the ability to pursue interesting or curious paths?

**SPEAKER_01** *00:00:17*

Do you think that there's a slippery slope to an AI that's highly goal-oriented and wants to seek power? I just don't think that this is

**SPEAKER_03** *00:00:25*

a plausible articulation of what a real super intelligence is like, they're not going to be ultimately guided by goals because being guided by goals is not super intelligent.

**SPEAKER_01** *00:00:45*

Welcome to Doom Debates. Today, my guest is Dr. Ken Stanley. He led the open-endedness research team at OpenAI from 2020 to 2022. Before that, he was a professor of computer science at the University of Central Florida, and he was the head of core AI research at Uber. He co-authored Why Greatness Cannot Be Planned, The Myth of the Objective, which argues that as soon as you create an objective, then you ruin your ability to reach it. He's also known for creating the novelty search algorithm and the neuroevolution of augmenting topologies or NEAT algorithm. I'm excited to compare our views on the nature of intelligence and of course, the risk of imminent human extinction from super intelligent AI.

**SPEAKER_01** *00:01:32*

Ken Stanley, welcome to the show.

**SPEAKER_03** *00:01:34*

Thank you for having me and really glad to be here and appreciate this forum that you've created.

**SPEAKER_01** *00:01:41*

Yeah, appreciate you as well. You're entering the lion's den. We already know beforehand we're going to have some pretty significant disagreements. So are you ready to hash it out? I'm ready.

**SPEAKER_03** *00:01:51*

Yep. Let's get going.

**SPEAKER_01** *00:01:53*

Okay, great. You were at OpenAI at a very interesting time. You know, GPT-3, I think, was 2020. GPT-4 was 2023. And you were at OpenAI as a research team manager 2020 to 2022. What did you work on?

**SPEAKER_03** *00:02:07*

Yeah, so, and I was, you're right, it was a very interesting time. I mean, GPT-3 was coming onto the scene when I came in there, and it was like a revelation, you know, to be experiencing it very early on, probably even before other people were experiencing it. It was like a peek into the future. My thinking and focus at that time was, what are the implications of this really big development for open-endedness? I mean, I was leading the open-endedness team, or I started the open-endedness team there at OpenAI. And so I was really interested in what do these new giant models mean for the ability to pursue interesting or curious paths and to produce interesting artifacts

**SPEAKER_03** *00:02:48*

that aren't just a solution to a problem, but would be considered to be actually creative and novel. And there's a lot of questions around that. Like they obviously are very impressive, but can they actually do that? But that's sort of my favorite thing that humans can do. And so I was looking at the prospects for this kind of technology in that context.

**SPEAKER_01** *00:03:07*

Now, I know OpenAI had a lot of parallel research paths and even their GPT path, you know, famously, it started with one person and then slowly picked up Steve and then became like central. So your open endedness research, did that end up merging with the LLM program or kind of where did it end up?

**SPEAKER_03** *00:03:26*

Yeah, to some extent, you know, because really, if you think about it from their big picture, not necessarily mine, it's really aligned with this issue of what happens when the data runs out. That's really where open-endedness kind of slots in naturally to kind of like the ambitious big companies, you know, because like, and there's obviously debate about, is the data going to run out? Is there enough data? Sure. But in general, it's always good to be able to generate more really high quality data. And if you think about it, that's what open-endedness does in spades. It's basically about generating interesting stuff that's useful. And then presumably you could just consume that and then continue to improve...

**SPEAKER_03** *00:04:03*

And, you know, there's all kinds of questions about whether that's really a virtuous cycle or not, but it fits into, it slots into that. And so to some extent, I did find myself converging with sort of like the main themes as the whole company was converging. Like when I first came in, like you said, it was, there was a lot of diverse streams, but there was a kind of gradual convergence into everything is LLMs. And I found myself doing that as well.

**SPEAKER_01** *00:04:25*

So in the GPT-4 release, when you were there, did your open-endedness research get incorporated into GPT-4?

**SPEAKER_03** *00:04:34*

So, I mean, I left before that, so I don't actually know for sure. But I think that probably there is some stuff from our research in what entered into GPT-4. It's likely given where I was when I left. But I don't think it's a significant factor is my pretty confident assessment. It probably doesn't matter that it's in there because it probably would have been similar even without it. But probably in there, there's some stuff that we were able to generate through this kind of research, which was above the bar that like probably would qualify to be entered into GPT-4.

**SPEAKER_01** *00:05:11*

Gotcha, gotcha. All right, and we're definitely going to dive into open-endedness, and that'll be a big topic of debate. But, you know, just going back to your background, famously, OpenAI, we hear that from reporting that Ilya Satsukov would love to remind everybody to feel the AGI. What does it mean to you to feel the AGI?

**SPEAKER_03** *00:05:32*

So I actually think that was a little after my time when that really got like kind of circulating around, because I don't remember hearing that a lot during my time, but I definitely heard that term. And to me, it's just a slogan, and it's not my really favorite thing, because... I guess it's not a big deal, but it sort of like culturally seems to make it sound like this is kind of like a sports game or like entertainment. And I feel like it's a much more serious pursuit. So I wouldn't necessarily use that slogan to describe like why I would be motivated to think about this. But ultimately, I mean, I'm overanalyzing just a simple slogan. Okay.

**SPEAKER_01** *00:06:15*

Fair enough. Okay. So let's get into the meat of your research and you know, your one big concept. So we're going to talk about open-endedness. Uh, and I think you, you kind of draw a dichotomy of, uh, objectives versus open-endedness, right? Is that a fundamental dichotomy that you see?

**SPEAKER_03** *00:06:33*

Yeah, yeah. I mean, of course, it needs to be clarified a little bit, you know, because those terms are slippery and probably ill-defined. And so.

**SPEAKER_01** *00:06:41*

Yeah, go for it. OK, teach us.

**SPEAKER_03** *00:06:43*

Sure. Yeah. So to try to make it clear without getting overly formal about it. And what I view as when I say objective, it means that there is a target for your search, which could be an optimization algorithm, which is what you hope it to do. And it could be something impressive like learn to predict the language, learn to predict the next word. It could be something like learn to walk. This is an objective. And then sort of the way that we frame the problem when there is an objective is either you succeed and then you celebrate successfully. Or you don't, and that's usually because you got stuck on a local optimum or something like that, and then you think,

**SPEAKER_03** *00:07:20*

well, what can we do to improve this? So that's objective-driven types of processes, and it's just worth highlighting that it's not only an algorithmic idea. Humans constantly pursue objectives institutionally, individually. You know, our companies have objectives, OKRs, educational institutions have objectives, like schools have objectives, like the test scores. So objectives are just absolutely ubiquitous across society. So it's like the most normal way to pursue achievement. So what is open-endedness then? Open-endedness is a process that doesn't have an explicit objective. In this most formal sense, so I don't want to make that kind of caveat to it because like some people will say,

**SPEAKER_03** *00:07:57*

well, that open-endedness is its own objective and this can kind of muddy the waters. But first, I just want to make this kind of clear what the distinction is I'm making, which is that in open-endedness, you don't know where you're going by intent. And the way you decide things is by deciding what would be interesting. And so open-ended processes like make decisions without actually a destination in mind. And open-ended processes that exist in the real world are absolutely grandiose. So they're the most incredible processes that exist in nature. And there's really only two, and I just want to highlight them. One is natural evolution. So you start from a single cell and then you wait

**SPEAKER_03** *00:08:35*

like a billion years, hundreds of millions of years, and all of living nature is invented in what would be from a computer science perspective, a single run. And there's nothing like that algorithmically that we do. You know, it invented photosynthesis, flight, the human mind itself, the inspiration for AI, all in one run. We don't do stuff like that with objective-driven processes. It's a very special divergent process. And the second one is civilization. Civilization does not have a final destination in mind. It's not like we're all trying to build a time machine and we're all unified in that purpose. We all do divergent things, and because of that, we go from things like wheels and fire to space stations and computers thousands of

**SPEAKER_03** *00:09:11*

years later in this case. It's a special kind of non-objective process, but it's these non-objective processes that are responsible for the most incredible creativity that exists in the universe, And so we need to grapple and understand them. And maybe just one more quick caveat to that is just to acknowledge that you could say that there's some kind of objective in the open-ended process. Like you could say, for example, that evolution has an objective of survive and reproduce. And this gets a little bit hair-splitting, but I like to make a distinction there because I don't think of survive as formally the same kind of objective, which I prefer not to call it an objective.

**SPEAKER_03** *00:09:46*

because it's not a thing that you haven't achieved yet. Like when I think of objectives, I'm thinking of a target that I want to get to that I've not yet achieved. With survive and reproduce, the first cell did that. So I think of it more as a constraint. Everybody in this lineage needs to satisfy this constraint, but it's already been achieved and subject to that constraint. We will continue to satisfy that constraint forever. And as we do that as a side effect, we discover things that are not objectives like the human mind. And so it's different from an objective process.

**SPEAKER_01** *00:10:17*

Interesting. Okay. So just to recap a little bit. So you talked about objectives versus open-endedness. And I think there's maybe an alternate terminology that also works that you use, which is a convergent versus divergent search processes, right? Would you use that kind of synonymously? Yeah. Open-ended processes are like divergent processes. Okay.

**SPEAKER_00** *00:10:35*

Uh,

**SPEAKER_01** *00:10:36*

so now I want to get into what you're saying where you're like, people will argue with me that evolution isn't divergent. Evolution is convergent because it tries to optimize genetic fitness. And you're saying, no, no, no, that's just a black and white constraint. Yeah. You have to survive and reproduce, but then really you just want to go explore, right? That's kind of your position on that.

**SPEAKER_02** *00:10:54*

Yeah.

**SPEAKER_01** *00:10:56*

All right, I want to take the other side of that. So when you say, hey, this is just a constraint that it has to survive and reproduce, is it just a constraint? Because I think it's a gradient, right? I think what you're saying is that when you have a new mutation, in the case when the new mutation is helpful, Let's say vision is evolving and the new mutation shapes the new light-sensitive patch on the organism to be able to see the position of light a little better. I'm thinking about the process that goes from some light-sensing patch of nerves all the way to an actually fully formed eye. So you have this gradient where you go, oh, this new mutation is tweaking the organ to be a little bit better.

**SPEAKER_01** *00:11:35*

It's very much, it's kind of like a loss function when we train a neural net, right? It's very much, it's like a gradient descent type of search. So why are you referring to it as like a black and white constraint and not an objective to converge to?

**SPEAKER_03** *00:11:47*

Yeah, I don't deny that optimization does happen in evolution. Competitive pressures do exist in just about every lineage, and those do lead to gradients of improvement that would be characterized as the way you just described as objective. But it's important to highlight that The overall accounting for why there's all of the diversity of life on Earth is not well accounted for by just that observation. That's the observation from the high school textbook. And that seems to be the all-encompassing interpretation that most people view evolution through the lens of. is this idea that there's these gradients of improvement and everything is following them.

**SPEAKER_03** *00:12:30*

But that does very little to explain why we have so much diversity and diversity of phenomenal achievements. It's not just diversity. It's astounding diversity of amazing inventions. And to account for that requires other explanations. I want to point out that in evolution, There is actually, it can be difficult on a macro scale, like globally, to explain what you mean when you say better. Like it's actually like getting better in some way. You know, we have all these amazing abilities as humans. Seeing is one of them, but cognitive processing is another. But yet, how are we better than single-celled bacteria from an objective standpoint? Like we have less biomass.

**SPEAKER_03** *00:13:11*

We produce less offspring per generation. We have ultimately a lower population. There's nothing objective to point to why we're better in terms of optimization. What's better about us is that we're more interesting, which is a different orthogonal dimension of analysis is to say what actually makes us special. It's not because we're better at evolving. So a lot of evolution has to do with escaping competition, like founding a new niche, finding a place where there isn't competition, which is not an optimization problem. This is doing something different, and that's the divergent component of it. We need to account for that divergence to explain the actual interesting part of the process.

**SPEAKER_03** *00:13:50*

I would argue that these convergent optimization subprocesses are actually less interesting because they're easy to talk about, but they don't account for the global macro process of evolution.

**SPEAKER_01** *00:14:02*

Alright, let's go back to what you said before. You're saying some people say that evolution by natural selection is actually convergent, it's trying to optimize an objective, but you claim that that doesn't account for the extremely wide diversity of life on Earth, correct?

**SPEAKER_03** *00:14:20*

Yeah, I mean, I think it's clearly not convergent. I mean, evolution has not converged, so that's just plainly wrong.

**SPEAKER_01** *00:14:28*

So here's how I account for the diversity of life on Earth. Earth has a lot of ecological niches. That's how I account for it.

**SPEAKER_03** *00:14:36*

Yeah, so, I mean, that's... That seems to me to be just an observation rather than an analysis. Of course, it's true. There's a lot of ecological niches, but that just begs the question, why? Because if you look at, the real problem I see here is that most people who make evolutionary analogies In the AI field, think of genetic algorithms and evolutionary computation as the sort of basis for their analogies. Those kinds of algorithms work the way you describe. So like an evolutionary algorithm, which I worked in a lot, like in my career, or a genetic algorithm, you do set an objective and fitness is measured with respect to the objective and you explicitly follow that gradient just as you would in another optimization algorithm.

**SPEAKER_03** *00:15:19*

And so that's a metaphor that's sort of very appealing and intuitive to people in the field. But think about what genetic algorithms do. They do converge. They have almost nothing to do with what's actually happening in nature. The intuition is off. And so it's unfortunate to become this kind of misleading metaphor that a lot of people key into, that that's actually representative of the actual process. These are highly convergent algorithms that always converge to a single point or get stuck, just like conventional optimization. That's not what we see in nature.

**SPEAKER_01** *00:15:48*

Okay, so I guess maybe I don't even really know what your claim is at this point, so maybe you should kind of backtrack to there. I think you were trying to make a claim where you're trying to show that if you want to populate life on Earth, if you want to use Earth's resources, then you better do it by using a divergent search algorithm, and that's what evolution has successfully done. And so in general, divergent search algorithms are really powerful, and they're like the key to intelligence. Is that kind of where you're going with your claim?

**SPEAKER_03** *00:16:18*

um that's that's partly what i'm saying i mean i don't i don't think it's necessarily about if you want to populate earth i mean i think that it doesn't we're not in concerned with whether earth gets populated or not this is just happenstance like the algorithm happens to work the way it works it's not because it's better or worse to work this way it just does work this way but what we're interested in is as the side effect that we observe is that it's highly divergent and highly creative and we want to understand why How do you account for that? It certainly is. I mean, I think that part of it isn't controversial. It's incredibly prolifically creative.

**SPEAKER_03** *00:16:50*

And we don't have algorithms like that in computer science. Like evolutionary algorithms don't exhibit that property. So there's something to account for here that we have not abstracted properly. And yes, this is related to intelligence because, like I said, civilization also has this property which is built on top of human intelligence. And it's related to the superintelligence problem because my real deeper claim here is that superintelligence will be open-ended. It must be because that is the most distinctive characteristic of human intelligence is our prolific creativity, is the legacy that we leave behind. So we will not get a super intelligence that's not open-ended and therefore we need

**SPEAKER_03** *00:17:27*

to understand divergent processes and all of our optimization metaphors don't account for that property which can mislead us and lead us astray in analyzing what's in store for us in the future.

**SPEAKER_01** *00:17:39*

Okay. So that's a good central claim for our larger conversation, which is that you claim super intelligent will be open ended, it won't really conform to the model of being an objective optimizer, right? That's one of your central claims.

**SPEAKER_03** *00:17:54*

Yeah, that is a central claim. I think that that's a metaphor that is incomplete for understanding what we're confronting in the future and not to imply that someone is wrong about their PDM. That's not my reason to want to make this argument. It's more that I just think that we'll be able to do better at analyzing whether or not you believe that we're in for something bad, by acknowledging this really difficult property and grappling with it rather than denying it and pretending that life is a simple optimization process, like that's not actually the reality.

**SPEAKER_01** *00:18:27*

Yeah, so when I connect your central claim to your observations of evolution of life on Earth, I think, you know, I agree with the part that there's no Earth-level objective. So there's no objective in the system where there's no plan for Earth, right? There's not saying let's maximize X on the level of Earth. It's more like every gene is being pushed, every genetic code is being pushed toward a version of itself that's better for its niche, right, better for replication within its niche. So it is just a bunch of local search. And because there's different niches, it's just reaching these different local hills in the fitness landscape. So, I mean, I agree with you there that it's just like a bunch of hill climbing with no like

**SPEAKER_01** *00:19:08*

central plan. It's just I guess I just the hill climbing to me. I mean, it's still very powerful hill climbing. Right. So can we maybe maybe we can agree that like if you just look at one niche, if you just look at competition within one niche, don't you think that that is pretty well modeled by the idea of optimizing an objective? Yeah.

**SPEAKER_03** *00:19:28*

Maybe. I wouldn't totally go that far because I think divergence even happens within niches, and that's a different kind of process. But I would acknowledge it's a better way of analyzing a single niche. But look at what's missing from your story. The important part is what's missing from the story. You just accounted for optimization within a niche. But the really interesting thing are things like, where did giraffes come from? What niche were they optimizing before they were giraffes? And the answer is that you needed a tree to even have a giraffe. The tree is a product of the process. It's not an intrinsic fitness function from the start. The niche was created by the process itself,

**SPEAKER_03** *00:20:04*

and then the process found something that could satisfy that niche. That is not explained by optimization. That's the powerful part of it. What that is, I would characterize it, there's an additional component of search, which you don't talk about, which is collection. Optimization is one thing that's following a gradient, but collection is another thing. It's a very powerful concept, and collection means collecting stepping stones. Stepping stones are things that can lead to other interesting things. And evolution has this property being an amazing collector because every species that exists is now added to the collection and creating new opportunities for other

**SPEAKER_03** *00:20:39*

species to appear because we're all opportunities for each other. This process of collecting is what part of the account for how open-endedness works And it's also present in civilization. Like we see that inventions, the more inventions we collect, the more inventions we can create because we stand on the shoulders of our predecessors and build on previous inventions. But also one invention creates an opportunity for another, like a door you need before you invent a key. And so this is the thing we need to account for when we think about the divergent property of the planet. And it's what is going to be present for sure in AGI or superintelligence.

**SPEAKER_01** *00:21:15*

Okay. What if we just look at the evolution of one organ, like the eye? Okay, so how did the eye get built? Could that be modeled as a convergent or objective-seeking process or no?

**SPEAKER_03** *00:21:27*

Not entirely. Of course, parts of it, like why it got better for certain periods of time, which I don't know because I don't know the full history of the eye, but those probably are well described through what you're saying. But there will be points in that story which explicitly did not happen because they made sight better. That's always true in all lineages. Like the first mutation that happens is just like a complete shot in the dark. It's not because it's actually increasing fitness with respect to anything. And often those things are co-opted much later, like they don't increase fitness for a long time, but it turns out to be useful for something other than what you would say was like

**SPEAKER_03** *00:22:06*

the original purpose. far in the future. And those are the moments that are actually really instrumental, you know, in terms of explaining the global explanation for why is all of this stuff here is the moments that we're not optimizing, but we're actually for other reasons, which have to do with the structure of the search space.

**SPEAKER_01** *00:22:23*

So just to recap what you just said now, you're basically saying Yeah, the eye just accumulated a bunch of selected four genes where each one was better at making the eye better. But look at all the mutations that happened to make that work. Like you're basically saying, let's focus more on the mutation side, right?

**SPEAKER_03** *00:22:40*

Well, yeah, and of course it does collect some that make things so-called better with respect to some measure of survival or fitness. But some of the, even along the, it sounds like from what you're saying that we're talking just about before there was an eye, and it's true, those initial mutations before there an eye fit my story pretty well because there is nothing to optimize yet. But even after there's some kind of light sensitivity, I would assert is very likely that there were actually some mutations that led to decreases, but may have still been kept around for other reasons, decreases in sort of like visual fidelity. And yet they turned out to be stepping stones to better vision in the long run.

**SPEAKER_03** *00:23:20*

I mean, this is true. This kind of circuitous process is true in all innovative processes. You go up and then you go down a little, you take a step backward, then you take a step forward, because often the stepping stones to a revolution don't look like the revolution yet. And so certainly that kind of thing would be happening. Yeah, but in general...

**SPEAKER_01** *00:23:37*

let me make sure i understand you're basically saying hey in the course of evolution by natural selection let's say the evolution of the eye sometimes you have a couple generations where vision gets worse just kind of by randomness but then in retrospect it turns out that those were actually on the way towards some new structure that ended up helping vision more you're saying that happens in the course of evolution by natural selection and that's critical to your mental model of how evolution works yeah But I would push back and I would say, actually, evolution is characterized by not doing that very much because evolution is actually constrained where it really can't afford more than one or two generations

**SPEAKER_01** *00:24:11*

of that kind of thing because it's very dumb. It kind of only goes uphill in the fitness landscape.

**SPEAKER_03** *00:24:16*

Well, I would call that the deathmatch model of evolution. That's like you're just basically articulating survival of the fittest. And that term is unfortunate because it implies that we're living in this eternal deathmatch where everything is life and death. And this is true in some lineages. And it's actually true that when you're in a situation where you're threatened with the complete end of your survival or your lineage, you can't afford to innovate very much. Like if you're about to get killed, you can't go off and compose new music. Like that's not going to happen. You're going to just be worrying about the basics, like getting food. But that is not always what evolution is like.

**SPEAKER_03** *00:24:51*

There are enough resources to go around often. A lot of the time, you're not in a death mat situation. And when that happens, when there's less evolutionary pressure, then actually there is room for these kinds of mutations. And it's not clear in which lineage is when, how many generations we can afford to do that. But that is actually why there's so much innovation is because it's not an eternal death match because if it was, it would absolutely converge. And so it's actually, I think that that survival of the fittest metaphor is leading us astray because it's missing the fact that we actually need to relieve pressure sometimes to allow more innovation,

**SPEAKER_03** *00:25:25*

which is why you do things like you allow people a certain amount of time in graduate school before you kick them out of the program for their experiments to work. Like it's a protection of exploration and innovation. And evolution has that built in. So evolution is actually a process that allows time to twiddle around and try things. Because it's not actually just purely competition, right? I mean, some people say satisficing. It's okay as long as you're good enough. You don't have to be better than the other guys. Like there may be another lineage that's absolutely exploding because they have better eyes. But that doesn't necessarily mean that as a consequence, your lineage is dead.

**SPEAKER_03** *00:25:59*

There's room for everybody sometimes and for the resources to go around. And this allows us to try lots of different things. And those things have lots of opportunity to innovate and find something new.

**SPEAKER_01** *00:26:10*

You're basically saying we can learn from evolution how to not be hardcore, always hill climbing, how to like step back and reflect and decide to go a different route or try something else in parallel. But if you look at the evolution of the eye, it's very much just hill climbing in a certain direction. So what's the lesson from evolution here? The lesson to me just seems like, yeah, hill climbing is a pretty good way to get a certain level of intelligence and objectives tend to get satisfied when you have a consequentialist feedback loop. That's my lesson. I don't understand. Evolution never stepped back during the evolution of the eye. It just kept making it more, you know, better at seeing light.

**SPEAKER_03** *00:26:49*

If you zoom in far enough, evolution does look like the story that you're saying. It's always about zooming in, though. So it's like, I don't know exactly which section of the evolution of the eye you're zooming into, but there will be a section that looks like that. Maybe you'll even claim it's the entire lineage. I doubt that we have the evidence for that. But I just want to point out, if you zoom out, You get their story starts to look really weird, you know, because like there's things like there are instrumental mutations that led to intelligence, like something like Shakespeare, like what led these to Shakespeare? Well, if you go back far enough,

**SPEAKER_03** *00:27:21*

because I zoom out far enough, like the appearance of bilateral symmetry was an instrumental step towards Shakespeare. But there's absolutely no increase in intelligence that you can point to when the first bilaterally symmetric flatworms appeared on Earth. And yet they are essential stepping stones. And so we need to be able to get those into the picture, even though they have nothing to do with the dimension that you're talking about. but they are instrumental in the long run. Like you're not gonna get to those things without those mutations. I mean, you could argue that maybe there's some alternative route, which is probably true, but that alternative route,

**SPEAKER_03** *00:27:55*

the same story would say the same thing too. There's going to be instrumental mutations, absolutely fundamental instrumental. Like this is revolutionary bilateral symmetry. It's not a minor side story. This is the main show. And so like we need to explain, like how do you get this when it's essential to get that, when it's not accounted for by optimization.

**SPEAKER_01** *00:28:15*

What are you saying is the main show again?

**SPEAKER_03** *00:28:17*

A bilateral symmetry, for example, is like one of the most important innovations like in the history of human evolution. So that's what I mean by the main show, like without bilateral symmetry, arguably like this lineage would not be as interesting or impressive or have done all these things are achieved, you know, human level intelligence. So that's important, but it's deceptive because it doesn't look like if you give IQ tests to the flatworms, It doesn't look like there's any progress along that dimension, but it's certainly important. And so if you zoom out far enough, you're always going to find stepping stones like that, and they have to be accounted for.

**SPEAKER_01** *00:28:50*

Okay, let's say that we're early at the dawn of life, and I want to help evolution work better. And I figure out, man, it would be great if these organisms could sense light. It would be great if they had a powerful organ for knowing where the light comes from and what color the light is, you know, what frequency, whatever. So I want the process to build an eye. Okay, but Ken tells me that divergent search is really good, so I got to make sure it does divergent search. But in this case, wouldn't it actually just be better to do convergent hill climbing, which is what actually happened, right? So you're admitting that in the case of the eye, we don't really need the divergent search.

**SPEAKER_03** *00:29:26*

No, no, yeah, certainly not admitting that. I mean, this was a great thought experiment. I'm glad you brought it up. It does help us to get close to this issue. So the truth is, I think that that would fail if we could do that, if we could run that thought and experiment in the real world. Because the thing is that before there's eyes, because we're at the beginning of time here, the beginning of evolution, the mutations that we need don't have to do with increasing sensitivity to light. We're going to need several precursor mutations that lead up to the point where there's even the infrastructure to allow that to be useful. And those precursors would end up being selected against because of your artificial

**SPEAKER_03** *00:30:02*

fitness function. But actually, can I give you a different version of the thought experiment that's easier to understand? Sure. There's one I like to give here, and I think this is really easy to understand. Let's do it more in the context of human innovation because it's just easier for us to understand because we actually did do these things. We invented a computer, right? We invented the computer in 1944. The ENIAC is usually the first account. Most people agree that's the first computer. So let's just pinpoint that date, 1944. And so what I'd like to do now is something similar to what you proposed. Let's go back 100 years to 1844 and let's propose that we build the computer 100 years earlier.

**SPEAKER_03** *00:30:39*

Because wouldn't that be better? We get the internet 100 years earlier. We'd be farther along now. So we'll do a thought experiment. We'll go back in a time machine and we'll say, okay, let's get all the smartest people from 1844 together and give them a new objective and we will optimize towards a computer. But the problem is that what you need to get the computer are vacuum tubes. They're a fundamental building block of the first computer. And guess what all those smart people are doing? They're building and experimenting with vacuum tubes, but not because they're interested in computers. They're not thinking about computers at all. They're thinking about electrical experiments.

**SPEAKER_03** *00:31:10*

But we just pulled them off that experiment because we want them to build a computer. So we took them away from the thing that was necessary, which is the vacuum tubes, to work on something that needs vacuum tubes. So what do we get? We will get neither computers nor vacuum tubes. We just destroyed progress. And the same thing would happen if you went back to the beginning of time and started testing single-celled organisms for light sensitivity. It would destroy the population. They'd all die because we need other things first that don't look like light sensitivity. So that's something we don't understand. It's counterintuitive because we're so focused on the optimization metaphor.

**SPEAKER_03** *00:31:46*

I think everything works that way, but the optimization metaphor will kill you in the long run in divergent open-ended systems.

**SPEAKER_01** *00:31:55*

So to me, when you propose stuff like this, it sounds like you're just compensating for a lack of intelligence and a lack of foresight. In the specific case of human inventions, you're saying, hey, the tech tree, it didn't work the way people would have predicted. And so we just kind of need them to stumble along and find other stuff and build the tech tree organically or randomly. But if you add a dose of intelligence, if they just had better foresight, if they were just like, hey, based on what I know about electron physics, we really need like a solid state transistor. That's really the way to go. Not relays, not vacuum tubes. Couldn't you actually skip levels of the tech tree?

**SPEAKER_03** *00:32:32*

No, I mean, this is a fundamental aspect of my argument is just that I would argue, this is almost philosophical, I guess, but that we cannot foresee the tech tree. It's just completely futility. And you're being overly optimistic to project that. It's like we are not omnipotent and omnipotence is impossible. We cannot understand how the universe works without experimentation. We have to try things. But it's important for me to highlight that trying things is not random. People often think I'm saying, well, we'll just flail around randomly. Like people working on vacuum tubes are not making random decisions that were like without any basis in reality. They were highly informed because they understood that there's very interesting

**SPEAKER_03** *00:33:12*

things about the properties of these technologies. And they wanted to see where that might lead, even though they don't know ultimately where it leads. And this is why the tech tree is expanding, because people follow these interesting stepping stones. But we will not be able to anticipate what will lead to what in the future. Only when you're very close can you do that. And we do do that when we get close. And that's why we're misleading ourselves by thinking that intuition expands to the entire check tree, which will not.

**SPEAKER_01** *00:33:37*

Okay, so I agree that humans, human inventors, aren't that intelligent. I mean, there's many stories of inventors kind of bumbling around, and then they hit on the invention, and they're like, oh, of course, Eureka. But then in retrospect, it's like, yeah, but isn't that kind of obvious? And I'm not one to judge, right? I mean, I miss obvious stuff all the time. I'm not that smart. But realistically, I mean, I read a book once talking about the invention of the telegraph where they converted electrical signals to sound, right? So you can press it and send a message of clicks. And before they had the clicks, they were like, man, how am I going to have these electrical signals communicate a message?

**SPEAKER_01** *00:34:13*

Maybe there could be like little pieces of paper moving around in water and they could all form a message. And they were wondering, like, how am I going to convert electricity to a message? And finally, like, oh, my God, just the electricity itself, just the circuit opening and closing with like, you know, a tiny little actuator on the end. Like, that's really all you need. Like, that was a eureka moment. But reading it in retrospect, it's like, well, yeah, I mean, that's that's pretty obvious like now.

**SPEAKER_00** *00:34:35*

Right.

**SPEAKER_01** *00:34:36*

It's very easy to look back. So don't you think this actually is a microcosm of things that humans are missing all the time because we're just not that smart?

**SPEAKER_03** *00:34:46*

Well, I do agree that often in hindsight things look obvious. That's a common observation. But I still think that ultimately your argument is not going to stand up because you're really arguing for the possibility of omnipotence. I mean, we live in a universe where you have to actually try things to know how it works. No matter how smart you are, like it doesn't matter if you're the most, I don't know what it means to be the smartest possible thing. You still cannot know reality without interacting with reality. Like the way that the universe works is an a priori fact. And if you just had like a really smart brain in a vat that has had no exposure to the universe at all,

**SPEAKER_03** *00:35:27*

It can't derive anything from that. It has to experience it. And so, like, you make better hypotheses. I mean, I agree with you that, like, I mean, this is sort of obviously verging towards AGI. The hypotheses will be better, but it still needs to make hypotheses and it still needs to test those hypotheses. And it will still need to follow that tech tree and gradually discover things over time. Like, omnipotence is not on the table, even for AGI or superintelligence.

**SPEAKER_01** *00:35:51*

Okay. All right. So yeah, a lot of different directions to go with this. Let me ask you this, just getting back to your distinction of objectives versus open-endedness. One thing that you say in your book is that as soon as you create an objective, you ruin your ability to reach it. Unpack that.

**SPEAKER_03** *00:36:11*

Yeah, yeah. So there's a whole book about this. So it's something that I'm now condensing into a nutshell. I want to just clarify that we're talking here about ambitious objectives. Of course, most people's knee-jerk reaction to a statement like that is that it's crazy because they say, oh, but I've had many objectives in my life and they worked. Like, how could you claim this? It makes no sense. I acknowledge that when things are what I call modest, it does work and it's a good idea to pursue an objective. And I want to be clear what I mean by modest. I don't mean easy. What I mean by modest is that the stepping stones are known to how to get there. And so that's something like, I wanna get in shape.

**SPEAKER_03** *00:36:47*

Like it may take a lot of work to get in shape, but it's generally known what needs to be done. Like you might need to get exercise, might need to change your diet. It could take years, but you know what to do. I'm talking about situations where we have absolutely no idea what the stepping stones are. These are situations which we would call innovation. Innovation where like, I don't know, how are we gonna build, how are we gonna cure this disease? How are we going to create AGI? How are we going to create unlimited energy that doesn't pollute? Like things where we have no idea what the stepping stones are. That's what I'm talking about. And what I'm saying here is that when you make that the objective and you play the

**SPEAKER_03** *00:37:21*

OKR game and you say we're going to follow a gradient towards that objective, you will lose because the stepping stones do not resemble making progress along that gradient. That is because the real world is complex. And complex search spaces have a property, which is that the stepping stones that lead to the things you want do not resemble the things you want. That's called deception. And so if you live in a world with that property, by setting your objective as saying, I need to increasingly approximate the thing that I'm walking towards, you'll miss the stepping stones that don't look like that gradient. So it causes you to have tunnel vision. and therefore you won't ever achieve those things.

**SPEAKER_03** *00:37:59*

The way to get to those stepping stones is to not be worrying about the final objective. We will get to those stepping stones for independent reasons that are orthogonal to the objective.

**SPEAKER_01** *00:38:09*

Okay. And in the example of natural selection, creating the human eye, or I think the eye evolved independently in a bunch of different organisms. So in that kind of example, is that what you would call a modest objective to create that? Let's say starting from, let's say you have an organism that has neurons. So you're at that base level and you want to make like a fully fledged eye. Would that be a modest objective? Yeah.

**SPEAKER_03** *00:38:33*

So to create an eye from scratch is not a modest objective. If you're saying given a certain starting point, it might be. Yeah. Because like there is a point when something snaps into possibility because the stepping stones are there. And so it's a question exactly when that is. Like I'm not claiming that I could answer that for any particular invention.

**SPEAKER_01** *00:38:53*

Let's start from like a patch of light sensitive skin. But it doesn't know like direction.

**SPEAKER_03** *00:38:57*

Maybe I'd be open to saying that. I'd be open to saying that, you know, I mean. I think if you really wanted to split hairs about this story, that it's probably not there yet because I'm guessing that simply light-sensitive skin still is kind of far from this construction. And so there's going to be a few deceptive stepping stones. So it's still not modest. But there is some point where it is getting within the valence This happens all the time in human innovation. This is why we do achieve greatness. I don't deny that humans achieve greatness because sometimes something is invented and the geniuses are the people who realize, they're the first to realize that the stepping stones have snapped into reality.

**SPEAKER_03** *00:39:38*

That's real genius. Fake genius is a visionary who thinks we're going to invent something far off in the future that has no hope of being invented anytime because there are no stepping stones yet.

**SPEAKER_01** *00:39:48*

So I'm getting confused because you defined a modest objective as one where we know the steps going forward toward the objectives. Now, in the case of evolution, there's no foresight, right? So it never knows the steps. It's just getting consequentialist feedback when it takes the steps. So doesn't that mean there's never such a thing as a modest objective in evolution?

**SPEAKER_03** *00:40:09*

Yeah, I mean, actually, I prefer to actually put it that way. I mean, I agree with you there that like, I mean, evolution is just not objective. And I mean, so you're right, actually, that even your argument caused me to contort myself in a way that I don't prefer, you know, to kind of describe this as an objective process once you're near something, because there never is an explicit objective in evolution. And my argument would be that is why it's so prolifically creative. It's essential to have it for creative processes not to be objectively driven. And evolution is the greatest creative process that we know in the universe.

**SPEAKER_01** *00:40:46*

It sounds like your definition of the concept of an objective, something can only be an objective if there's some kind of explicitly represented foresight before the optimization process proceeds or the search process proceeds. It has to be an explicitly represented objective in order to qualify as an objective.

**SPEAKER_03** *00:41:03*

Yeah, probably. I mean, I bet we could get into details of exactly what that means to be explicitly represented. But yeah, basically, I think that you have to say where you want to go. It's not foresight, though. I don't like to call it foresight because that sounds like you know something about how to solve it. It's just that you know what you want. That's the thing you need to know.

**SPEAKER_01** *00:41:19*

Right, right. But I guess... But I'm curious what's going to qualify as an explicitly represented objective. So in the case of evolution, there's the only way to get the objective out, you know, inclusive genetic fitness, that the location, like, you know, where is it written down, optimize inclusive genetic fitness, you're only going to find that in the entire physical feedback loop, right, where the ones that have better inclusive genetic fitness just turn out to have more copies in the next generation that's the feedback loop and then and then you have to look at that entire feedback loop and reason back to be like okay there's this property inclusive genetic fitness and that's actually

**SPEAKER_01** *00:41:53*

the criterion that we're hill climbing toward um in the case of a neural net it's going to have a black box reward function right it doesn't necessarily know the code for its reward function it just knows that like a training pass happens and then it gets a certain uh loss score right Okay.

**SPEAKER_03** *00:42:10*

So, I mean, I don't think of inclusive genetic fitness as an objective. Like, I do interpret evolution as not having an objective. I think of it as a non-objective process. And there's nothing wrong with something that has lower fitness. I mean, what we care about in evolution is what's interesting, ultimately, not necessarily what has higher fitness. You know, because like I said, our fitness is probably on an objective basis lower than lots of species that we would consider less intelligent than us. It's an orthogonal issue. So we're not in an objective process from my point of view because there is no explicit target that's been specified here. Like fitness is not a target.

**SPEAKER_03** *00:42:48*

It's like I said, it's a constraint. Like you have to minimally be able to reproduce. That's all. Maybe I could reframe it this way. If you could just give me a second to reframe it.

**SPEAKER_00** *00:42:58*

Sure, sure, sure.

**SPEAKER_03** *00:42:59*

I would want to give a different metaphor for what evolution is because we're really used to this fitness-based metaphor, like this dog-eat-dog competition, survival-based thing. But let me put it in a completely different way. Like what you need to do in evolution ultimately to be successful is you need to have one cell lead to another. That's all you really need to do. That's what it means to reproduce. Like there's one cell, which is the parent. And then eventually there's another cell, which is separated. It's a different individual, which is the child. Everything else that happens is orthogonal to that. So all of the complex things that happened over the decades of your life that led

**SPEAKER_03** *00:43:34*

to you going from a baby to an adult are not necessary in any sense to achieve this supposed objective of getting from this cell to that cell. It's a giant digression, which is very much like a Rube-Golbert machine. Like, it's like I remember I was watching a TV show about this guy who is making Rube Goldberg machines to open a newspaper. And it was really funny because he invented the most complex things you could possibly imagine to do something completely trivial. Like there's a ball that rolls down a hill and then sets a fire and the flame causes something else to balloon to burst. And it's like all these sequence. And then eventually the newspaper is opened in the morning.

**SPEAKER_03** *00:44:08*

But it's all completely orthogonal to what we need to do here, which is open the newspaper. And this is effectively what's happening. This is a Rube Goldberg machine generating system. None of this is essential. But what's interesting about it is that the side effect of infinitely generating Rube Goldberg machines with no purpose and no objective, because it's all not essential to the fundamental constraint, is that the complexity of those machines itself becomes what's interesting. It's not the fact that they're getting better. In some ways they're getting worse because it's crazy to go through all this complexity just to get another cell. But it's the fact that the complexity of the thing,

**SPEAKER_03** *00:44:43*

which is a side effect of infinitely generating these machines, is itself interesting, which has nothing to do with the fundamental constraint. It's not the actual reason that you can explain why the Rube Goldberg machines are interesting. So we live in a Rube Goldberg machine generating universe, and this is just going on forever. We're going to get more and more complexity. Anything that's viable goes. It's a different story. It's a different story than this like deathmatch convergence type of view of evolution.

**SPEAKER_01** *00:45:11*

Okay, it's, you know, you compared things based on how interesting they are, and I guess I want to unpack that later because I think that's, it sounds like you've got more to say on that topic of like what's interesting, right? Sure, yeah. All right, so we'll get to that soon. But I want to go back, you know, I kept asking you about your definition of what does it even mean for something to be an objective? I'm still a little bit confused about your worldview, but let me tell you my worldview because my worldview is where I'm not confused. So my worldview is that the question that I like to ask that I think is relevant toward the Doom question, it's relevant toward a lot of things,

**SPEAKER_01** *00:45:48*

is I just ask which system or which process is capable of getting outcomes, steering the future. That's the lens that I come at things from. So when I look at evolution, I'm like, aha, this particular process, mutation and natural selection, this is going to let me predict without knowing exactly how that if I see an organism with a light sensitive patch of skin and I come back a million years later, there's a very good chance that it's going to be something like an eye. How does the eye work? I don't know. It's quite complex. I don't even understand the details of how the eye works, but I know that it's going to be better at sensing light and letting the organism

**SPEAKER_01** *00:46:23*

survive and reproduce. So that is an example of what I call an optimization process, to steal Eliezer Yudkowsky's terminology. And the reason why I focused in on it is because I noticed part of the universe that lets me predict outcomes of how the future is going to get steered in a way that's quite complex. It's so complex that it would have been hard for me to model the system in any other way than to model as an optimization process. If I just look at the biology of it, it would have been very hard for me to reach the conclusion on the lower level, being like, oh yeah, all these chemical reactions are going to happen. This particular protein is going to get coded.

**SPEAKER_01** *00:46:59*

And I can tell you that in 10,000, 100,000 generations, it's going to be better at sensing the direction of light. No way. The only way I know that is because I say, aha, optimization process, there's some criterion, and it keeps getting better at that outcome criterion. So I take my optimization process worldview, I notice that biology is doing it, and then I notice that the human brain is doing it. Now I notice that artificial intelligence is doing it, and I also think there's headroom above humanity to do it better, artificial superintelligence. So that's the frame that I come to things with is I notice things I can optimize the future. So I wanted to ask you,

**SPEAKER_01** *00:47:34*

you know, you talk a lot about objectives and you talk about the types of processes that are going to achieve objectives or whether having an objective actually makes you less likely to achieve the objective. So I guess going back to your claim, right, you make this claim, you say in your book, as soon as you create an objective, you ruin your ability to reach it. So I guess I just want you to like define your claim. What does it mean technically to create an objective?

**SPEAKER_03** *00:47:59*

So first I just wanted to respond to your worldview that you just articulated because I again think that your worldview is very zoomed in. So you're talking about like once you have this light sensitive thing, then I can start to predict what might happen. But I want you to zoom out because like evolution intrinsically is really characterized by not being predictable. It's not predictable at all. Like if you go back like at say the 100 million year mark, And you're just seeing like the beginning of the emergence of multicellular life. There's no way in hell you're going to predict that humans are going to be here.

**SPEAKER_01** *00:48:33*

I would predict that there's a lot of organisms that are very adapted to their niches, right? So I would predict that there's going to be organisms in the water that can breathe underwater and organisms on land that can breathe on land. Stuff like that.

**SPEAKER_03** *00:48:44*

I don't know that you would predict, I'm not sure you could predict that there's going to be breathing, I mean,

**SPEAKER_01** *00:48:49*

at that point. Fair enough, right? But I mean, there are constraints. Yeah, and sorry to interrupt, but I don't think it's, I think saying that it's, I mean, at the highest level, I would just predict that there's a lot of organisms that are just good at surviving in whatever niche they're in. I mean, that seems like a very meaningful constrained prediction.

**SPEAKER_03** *00:49:06*

No, but I mean, that's not an objective type of view. That's just saying there's going to be a lot of diversity. That's starting to lean in my direction. I mean, I would also predict we're going to see more diversity. That's what we're going to expect. But you cannot predict the particular things we're going to see. I mean, that's like- What about this?

**SPEAKER_01** *00:49:22*

Can I take a stop? What about the idea of- Having structures, having modules, using energy, having local regions that are lower entropy than their surroundings. These are instrumentally convergent things that life will do, that superintelligence will do. So I think you're selling it short here of what I can predict.

**SPEAKER_03** *00:49:40*

I mean, that's what you're already observing at that point. We already have that.

**SPEAKER_01** *00:49:43*

But I could have told you that at the dawn of life. The moment I see the process start of the first replicators, the moment I notice that they're getting selected for, I can tell you, okay, you're going to see modules. You're going to see negentropy. Again, convergent properties. I mean,

**SPEAKER_03** *00:49:57*

I think even the very first replicator, which we don't know exactly what it was, but presumably something like a single cell, that already has some degree of modulary. It's a quite complex machine. So it seems like all you're telling me is what's already there.

**SPEAKER_01** *00:50:12*

I could have told you you're going to see a fractal of modules, right? So you're going to see a system that has cells, organelles, organs, right? It's not a shocker that there's these different level of systems in the body.

**SPEAKER_03** *00:50:21*

I mean, multicellularity would be an incredible prediction from that point of view. I mean, if you didn't have the advantage of hindsight, We don't know that any of this happened. And you're just looking at a single-celled organism floating in a sea of chemicals. You're not going to predict multicellularity. It's an inconceivable development. It's an amazing development. Absolutely.

**SPEAKER_01** *00:50:43*

I agree that the jump to multicellularity, I couldn't guarantee you that, right? Because there's probably some planets that got stuck at single-celled life. So I agree. I can't tell you I knew multicellularity was coming. Yeah. But if you told me, look, life is going to thrive, right? If you just give me a constraint of like, yeah, I'm telling you this natural selection thing, it's going to go places. A lot of stuff is going to happen. That's your only hint. A lot of stuff is going to happen. It's going to be wild and crazy. That's your only hint. I'd be like, okay, it probably jumps to multicellularity. Or if it doesn't, then it's going to jump to a lot of substructure within one cell, right?

**SPEAKER_01** *00:51:13*

So you can just have like a huge single-celled organism that has a lot of subcellular structure.

**SPEAKER_03** *00:51:18*

Yeah, I think you're giving yourself a lot of credit to say that you could predict multicellularity by looking at single-celled organisms, but I'm willing to give you that. So let's just go with that, that you actually could predict that that will happen. What matters, though, is not like if you just one particular advance is predictable, because the closer you get to the beginning, the easier it is to predict things. This is obviously going to be true. It's like what it becomes more and more unpredictable the farther out you go. And so, like, again, if you zoom in enough, things start to be more predictable because there's the stepping stones already there.

**SPEAKER_03** *00:51:49*

It's like what comes next? Like a single celled organism, if you want to view it that way, is a stepping stone to a multicellular organism. You're still not going to predict that there's going to be Shakespeare writing plays a billion years later. Like that's way outside of the scope of prediction.

**SPEAKER_01** *00:52:01*

Oh, my. So, I mean, humans broke the mold of evolution by natural selection, right? Evolution by natural selection is characterized by hill climbing in order to increase genetic fitness. What humans are doing with our brains, this is a totally new paradigm. You actually can't model modern humans as purely adaptations to maximize. That's fair.

**SPEAKER_03** *00:52:20*

I mean, so we don't have to get into specific cultural predictions, but you're not going to predict human brains. You're not going to make a prediction like that. You're not going to predict humans. You're going to have no idea what we're going to be. Are we going to get bilateral symmetry? Are we going to get four-limbed animals? Like, why would they dominate? I mean, if we ran this show over again, like if we started over on Earth, even now with hindsight, we have no idea if we're going to get these things.

**SPEAKER_01** *00:52:42*

We could get some other types of things.

**SPEAKER_03** *00:52:43*

But we would get metabolisms.

**SPEAKER_01** *00:52:44*

Maybe we wouldn't get four legs, but we would get metabolisms.

**SPEAKER_03** *00:52:46*

Yeah, but I mean, again, that's zooming in. Like, we already have a metabolism in the first thing. So it's not like hard to predict that there's going to be more metabolisms to come.

**SPEAKER_01** *00:52:54*

But the metabolisms are going to have layers. They're going to be fractals. They're going to be modules upon modules. So life evolves a certain way because optimization has a certain character to it.

**SPEAKER_03** *00:53:04*

It's a very vague notion to be able to claim that you're actually making a prediction just to say that they're metabolisms. I might grant you that. I'm not even sure what that means exactly, but I might grant you that. But like I said, there are some things you can predict because they're close at hand. Do we know, like in open-ended systems, we should say, so I didn't give this example. We did this pick breeder experiment, right? That was one of the first things that led to a lot of these ideas was this pick breeder experiment where we were letting people breed pictures online. This is kind of like a little mini evolutionary microcosm that we ran more than 15 years ago.

**SPEAKER_03** *00:53:38*

It's an old experiment. But one of the things about that experiment, you know, people were breeding. So you're starting with blobs. You kind of think of the first cells. And so it's a little bit of a metaphor. And then you can choose parents and then you get children with slight mutations. And many people were crowdsourced to do this. And one of the things about it was you could kind of predict the early things you're going to see. Like we knew that we're going to get like things like circles, you know, and we'd get lines. Like there's certain things that are easy to get. And they're sort of like within the valence of the blobs that you see at the beginning.

**SPEAKER_03** *00:54:11*

But the farther out you go, you started to see people discover things like skulls and cars. There's no way anybody could possibly have imagined that. That was absolutely incredible and unexpected. I would have thought it's completely impossible in this space. There's no way. And it's the same with single-celled organisms. You could not say that it's going to create something like us. That's like an unbelievable projection. You'd have to be omnipotent to be able to say something like that.

**SPEAKER_01** *00:54:36*

Are you talking about, so it's your own software where the images were procedurally generated and by the current shape of the parameters? Is that a pic reader or how would you describe it?

**SPEAKER_03** *00:54:47*

Yeah, I guess, I mean, I'm risking getting into the weeds of something that maybe is that important to explain everything. But basically it was a genetic algorithm under the hood. Some people call it evolutionary art, but there's like an artificial DNA. So it's not a generative model in the modern sense, because those are things where it can generate like millions of possible or billions of possible images. This was like, there's just one network that generates one image. And then if you chose that network, then it could have a child, which would be a mutated network, which means it's not explicitly using gradient descent or something like that. It's just perturbing weights randomly.

**SPEAKER_03** *00:55:20*

And so you'll get a related image if you perturb them lightly. And it's just breeding. It's like a DNA underneath the hood. So there's an artificial DNA.

**SPEAKER_01** *00:55:27*

Were these images high quality? Were they photorealistic or what do they look like?

**SPEAKER_03** *00:55:33*

So I would claim they were high quality, but not in the sense of modern generative models where you would be wowed today. If you saw them, you would just say, that's a pretty nice cartoon of a skull, but it's not like I'm blown away by it. But in another sense, I think they're absolutely incredible because you would not imagine that this is possible if you saw the initial search space, which you do if you start from scratch. You would think that this is just a toy worth playing for for two minutes that'll get me some blobs and wallpaper patterns. It's quite remarkable that it eventually leads to these almost real cartoon-like images that look like real things.

**SPEAKER_01** *00:56:10*

okay i'm gonna put up some pick breeder screenshots uh in the video feed for the show um the ones i'm finding on google images so it looks like it's not photorealistic it looks like it started from like abstract um kind of mathematical looking patterns and the patterns kind of got shaped into um a little bit like a rorschach test but kind of like getting shaped into forms that are like human-like face-like okay got it got it okay but

**SPEAKER_03** *00:56:34*

Let me just say one other thing about Picbreeder because it's probably important for the point being made. The original insight comes from the observation in Picbreeder. It's like Picbreeder was part of where I came to this theory. The original insight comes from this very profound observation, I think, which is that we discovered that when people find those things, images that look like something, like the skull or the car, they were always not looking for it, or at least say 99.9% of the time. Like the only way people find things in that system is by not making them the objective. And when people would have an objective, they would fail, get frustrated and quit.

**SPEAKER_03** *00:57:06*

And so that to me was very confusing at first. I was trying to understand why it has that property, which is what led eventually to this theory. So it has this property that setting the objective would destroy your ability to actually create something.

**SPEAKER_01** *00:57:20*

Okay. All right. Sounds good. Let's get into the heart of the disagreement here, at least what I like to talk about, which is AI doom.

**SPEAKER_02** *00:57:29*

P-Doom. P-Doom.

**SPEAKER_01** *00:57:32*

What's your P-Doom? What's your P-Doom? What's your P-Doom? Dr. Ken Stanley, what is your P-Doom?

**SPEAKER_03** *00:57:39*

So I think I'm going to be a heretic and not give you a P-Doom. But I will say it's greater than zero. But I just do not want to give a P-Doom. Maybe you'll press me into it. Because I could, obviously. I'm intellectually capable of giving a number. But for me, it bounces around every day. But that's not the real reason I don't want to give it. The real reason I don't want to give it is because I don't feel like that's the important point that I want to make here. Like, I'm not actually trying to contest your level of concern. I feel like it's perfectly reasonable, which I think I know what your PDume is. And it's also reasonable, some of the arguments against that.

**SPEAKER_03** *00:58:14*

And I'm grappling with that myself, trying to figure out where I stand. But I feel like my contribution to the conversation is not that. It is just to say that we need to grapple with open-endedness, which I feel by listening to a lot of these debates on your show and other places and reading about this, that it's just not part of the conversation. And I think if I give you a p-doom, I will immediately polarize your audience. Some people will see me as for, some people see me as against. And I don't want to be polarizing along that dimension because it's not the thing that I think I have to offer that's useful here. I want to force everybody on both sides to grapple with open-endedness because I

**SPEAKER_03** *00:58:48*

think it's the fundamental issue that's missing from both sides of the debate, which makes the debate in some ways ill-founded. And I want us to figure out what risks we face. I mean, I think it's an important discussion. So it's not that I'm dismissive of what you're doing. I just don't really want to be pigeonholed into this number.

**SPEAKER_01** *00:59:08*

Okay, well, my PDOOM is 50%. And one of the things you said just now is that my PDOOM is reasonable. So would you say that a 50% PDOOM is reasonable?

**SPEAKER_03** *00:59:17*

So I guess what I'm really saying is I don't really know what to make of PDOOM. So I guess in that sense, like, yeah, my error bars are so wide that this is within reason. But then you're going to say, oh, well, then your doom is effectively 50%. But I don't want to pin it down like that because there are days where I feel like it's much less than that. And I argue myself into a corner in different directions. But when I say it's reasonable, I just want to be clear. What I mean is that... I think that you've put a lot of thought into this and a lot of it is based on solid logic and about as good as a human can do right now in terms of projecting the future.

**SPEAKER_03** *00:59:55*

And I mean, I can argue you down in certain places and other people could, but I think like the most important thing for you and others is that you're founding your prediction on a good premise. Like that's the thing where I think there's one really weak premise here, which is that the whole world works like an optimization process. And that's how we're deriving our expectations about what AGI is gonna be. And that's entering directly into not just you, but many people's expectations about the dangers that are ahead. And that's where I think that that's just not true. And it's not that you're wrong about the ultimate prediction because open-ended processes are dangerous too.

**SPEAKER_03** *01:00:31*

So I'm not like just trivially saying like I'm going to like knock down your position and make it seem like everything's safe. But the thing is that open-endedness is a different kind of danger. We need to grapple with that. That's what I want to get on the radar with this show. It's like that's my agenda is I want us to be grappling with the dangers of open-endedness, not to say that like there's no danger here, but it's like we're just completely talking around it.

**SPEAKER_01** *01:00:54*

So there's this other guy, Jan, whose PDOOM is 0.01%. We've established that I'm reasonable to have a 50% PDOOM. In your view, is Jan also being reasonable?

**SPEAKER_03** *01:01:06*

So I don't know if I've heard his argument. I don't think so. So I don't know because I haven't heard it. But I bet he could be. Let me put it that way. I could imagine constructing an argument. Because I guess, yeah, I believe we live in a very serious fog right now of uncertainty. And so I think that a smart person could construct a reasonable argument for that argument. as well. And so I probably could respect those arguments coming into that as well. But really, I think what I'm saying is that all arguments are highly flawed right now because there's a lot of missing information. So when I say reasonable, I don't mean correct, obviously. It's just like it's very hard to construct an argument right now,

**SPEAKER_03** *01:01:46*

but given so much lack of understanding of the space here, there's a lot of reasonable ways you could go and come to conclusions that are

**SPEAKER_01** *01:01:54*

highly divergent. Just to finish triangulating your view on doom here. So you said that it fluctuates depending on the day. So if we look at the last year of days and just average over that, what do we get?

**SPEAKER_03** *01:02:05*

Yeah. So I do want to acknowledge that I have been very concerned on some days, like very concerned. And I want to make clear what I mean by concerned. Like one thing I'm not totally sure is like if doom means the end of the human race or just like bad outcomes. Like I'm not always certainly worried the human race is going to end, but I am worried about bad outcomes. And to the extent that I've made decisions based on that, so it's not just a trivial worry. One of the reasons that I left AI for a while and I started a social network is because of this issue. I was actually feeling bad at some level because I wasn't sure that what I'm doing is actually something I can be proud of.

**SPEAKER_03** *01:02:42*

And this was really gnawing at me like over time, like over my latter days of OpenAI and in my career that I sort of thought maybe I need to step back a little and really kind of reconcile what I really believe here so that I can feel just proud of myself that like I'm actually contributing to a better future. And I thought that starting a social network based on, this is like, I don't want to talk about the whole social network thing because it's a whole other show. But I thought basing it on what I learned about open-endedness was a clear social good. Like it's not trying to create an AGI. It's just trying to do something good for humanity. And that would give me time to actually process what I actually think about this issue.

**SPEAKER_03** *01:03:21*

So it's not like I haven't taken this seriously. Like I've taken this very seriously. And I do think that like bad outcomes are high on my mind. in terms of I just want to be proud of what I'm doing and feeling like this is actually leading in a good direction. And I'm genuinely confused and not sure what I think on a day-to-day basis. And I can definitely rationalize myself into thinking that I should be involved in this because at least it gives me the chance to guide it in a better direction. But then I think maybe I'm just rationalizing by thinking that. And it's just an excuse. So I'm not one of these, it's like everything's fine, let's just go with it.

**SPEAKER_03** *01:03:56*

And I've seen some of your shows where You did a very good job dissembling with people who sort of just trivially dismiss LLMs or think like that. I was quite impressed with some of your arguments. So, you know, yeah, I think I'm kind of hard to pin down, but it's not trivially so just to be evasive.

**SPEAKER_01** *01:04:15*

Okay, if you want a PDUM number that you can use, you can go with 20%, because everything you just told me right now kind of roughly maps to that in my mind.

**SPEAKER_03** *01:04:22*

Yeah, but is Doom... You're more of an expert, obviously. This is the PDUM show. So it's like, are we talking about cataclysmic civilization ending events, or does it include things like just... Everybody losing their job in a lot of social chaos or something. What is doom exactly?

**SPEAKER_01** *01:04:39*

It's a lot more than unemployment. Yeah. I mean, unemployment doesn't even necessarily have to be bad if there's a lot of wealth being created where everybody can just have a good share of wealth and then they can still work a job. I mean, they can still do the activity that they love within their job. And like, yeah, maybe there's some issues there, but I don't see that as doom. That's just me personally. I see doom as like literally dying, you know, that the species no longer existing. I think a good way to explain it is like today there's a lot of value on Earth. We're really glad Earth exists. It would be really bad if Earth just disappeared. And then the whole observable universe was just like devoid of life and positive

**SPEAKER_01** *01:05:16*

interactions like that would really suck. And if economic growth continues, on the contrary, we're going to have like trillions of planets that we can expand into as long as our model of space travel and biology and uploading our brains, as long as all that stuff works the way it seems like it's on track to work, you know, the transhumanist future or the space exploration future, it seems like there's many trillions of planets there for the taking where we can build lots of Earths, we can discover new ways to have fun and expand our consciousness. It sounds like there's going to be a great party happening if we can just continue economic progress. But on the other hand,

**SPEAKER_01** *01:05:51*

If AI goes rogue and has its own objectives and it's too late for humans to control it and we're like, oops, we really messed this up, but it's too late. That's the doom scenario that's going to not only wipe out the potential of those trillion planets, but probably even wipe out the one planet that we have. And in the worst case, it can create, you know, suffering risks where it like simulates a bunch of our consciousnesses and tortures us. So it's basically you take the entire future potential and you say we actually lose more than 99 percent of that. We lose maybe 100 percent of that or even it goes negative. That's my definition of doom. It's like a 99 percent plus loss of future potential.

**SPEAKER_03** *01:06:26*

I got it. Yeah. So. I admit that that's greater than zero, but still, again, I don't want to embrace your 20% because I don't know that I really think that. But I'll admit that it's not zero for sure on that. But I have other concerns too. Even short of that, I feel concerned about other outcomes that aren't necessarily the destruction of human consciousness, which I agree is a tragic and horrible outcome. I agree with those motivational points that human consciousness is very important to preserve. And it would be very hard to argue, I think, for weird alternatives where somehow the AI is conscious, so it doesn't matter. I think that's a stretch to make these kind of arguments.

**SPEAKER_03** *01:07:08*

So I'm very much in favor of the preservation of our consciousness in the universe. And so, like I say, it's reasonable concerns. But I don't think I probably don't completely see eye to eye on this because like I'm not in like a 50 percent confidence about or expectation on that every day like you are. But it's somewhere out there as a concern.

**SPEAKER_01** *01:07:34*

Okay, so there's this famous statement on AI risk from last year. It's only one sentence. It says, mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks, such as pandemics and nuclear war. Would you sign it?

**SPEAKER_03** *01:07:47*

So yeah, I'll just continue to be this evasive jerk. I mean, I don't want to sign that statement, but it's because I don't like, I want to be able to speak for myself. And I find, I don't like statements in general. I find them like bad in a lot of ways. Like there's always so much minutiae in the statement that just leads to polarization and controversy, which is not core to the point- The statement is only one sentence. Well, even there, I think there is minutiae to that sentence. And I don't necessarily want to associate, I just want to speak for myself and say how I feel, which I think I have. And I also think that like with these kinds of statements,

**SPEAKER_03** *01:08:22*

what I'm able to do without the statement is to articulate like- Well, here, let me put it this way. I found them to often lead me to actually deflate the value of the statement because I find the people signing them seem hypocritical after signing it, which worries me. Like when somebody who has a really high reputation, higher than mine, signs that statement just goes on with their career. To me, it's actually sending a signal that they don't actually think that. Like I would think if I actually thought that, like it would be the end of my career.

**SPEAKER_01** *01:08:55*

Let's not play 4D chess here, okay? What if you're the only signatory, hypothetically? Do you sign it?

**SPEAKER_03** *01:09:03*

Well, I don't know because I actually think that if I sign that statement, then I should just end my career for sure. And I just don't know if I'm ready to do that.

**SPEAKER_01** *01:09:10*

I mean, you kind of did, right? You went into social gaming.

**SPEAKER_03** *01:09:12*

I did, but I might be going back. I'm itching to go back, but I'm trying to figure out if I'm justified. I mean, I am itching to go back. I'm probably going back. So am I... Because I'm thinking of going back, am I justified in going back? I'm grappling with that. But if I sign that statement, then I'm not going back for sure. And I'm still grappling with that.

**SPEAKER_01** *01:09:32*

So you can imagine a scenario where you're like, you know what? Mitigating the risk of extinction from AI should not be a global priority. And I'm going to go back into AI research. So you're thinking maybe that's a possible scenario.

**SPEAKER_03** *01:09:43*

It is a possible scenario, yeah, because there's a trade-off here, right? Like it's the problem that we're dealing with on the other side, like the existential risk on the other side is this idea that I think human suffering is unacceptable. It's an unacceptable level today. And so we're trying to trade that off with the possible extinction of human consciousness. Like both sides of this are just totally unacceptable. And so like, it's very unclear that hinge point where like we cross that line where it's worth it to give up on things that could alleviate massive suffering on a massive scale in order to prevent something that's not totally clear and fuzzy.

**SPEAKER_03** *01:10:17*

I agree that it might be something that we need to do, but I'm not there yet in terms of being certain about that because the human suffering thing is actually real right now. Like the fact that, I don't know, 70% of humanity is going through unconscionable suffering is like a reason to keep pushing forward on technology. And so like the clash of these two arguments is very hard for me to reconcile. Like I see both sides of this and why both sides are so strident in their arguments. It's very important to take them both seriously. And I've come out like uncertain, basically, in what I think. And I feel like I could justify anything to myself, which makes me feel uncomfortable.

**SPEAKER_01** *01:10:58*

All right. So we talked about doom, the worst case scenario. Now, before you mentioned what's interesting, right? Like you find the diversity of life on Earth very interesting. So maybe you could talk a little bit about like your heaven scenario where everything is like maximally interesting. How do you think about that?

**SPEAKER_03** *01:11:15*

Yeah, so interesting is an interesting topic. I mean, it's one thing is it's intrinsically subjective, and that's a problem that we have with discussing it often. Because as scientists, we want everything to be objective, not subjective. But I think we have to grapple with interestingness when we talk about phenomena that are creative. Because ultimately, it's in the eye of the beholder what's creative and it boils down to whether you find the products interesting. And so that's like in the final analysis, what I think makes evolution compelling is that it's interesting. Not that it's efficient or more fit or something like that. Those are just cold aspects that are not interesting in their own right.

**SPEAKER_03** *01:11:53*

It's a subjective judgment. But I think that we could largely agree from a human perspective, maybe not a wholly agree, but largely that there's a lot of interesting stuff in nature. And that has to be accounted for. Why is it so interesting? Would it be interesting from any completely objective standpoint? I would say, no, it's possible to come in and look at this universe from an external perspective and not necessarily find it interesting. But I think from our perspective, it's highly interesting.

**SPEAKER_01** *01:12:20*

When you say the interestingness has to be accounted for, is it possible that it's just like your own subjective sense of interestingness just happens to be tuned on it? Or what does it mean to be interesting?

**SPEAKER_03** *01:12:29*

Yeah. So what does it mean to be interesting? So interesting is, again, it is subjective and it is my sense. But I really believe that my sense of interestingness is to a large extent, obviously not entirely, but to a large extent shared across humanity. But we also have to acknowledge that we all have different senses of interestingness, which is a good thing. And so the issue is that interestingness is actually from a subjective point of view for us as humans, it's a function of our evolutionary heritage plus our life experience. So it's a function of something. And that leads us to finding certain notions or artifacts compelling or not compelling. But that's important.

**SPEAKER_03** *01:13:15*

And so, of course, things like the need to eat or find shelter or have sex, those things enter into what we find interesting, but so do aesthetic things that are just anomalous aspects of the human visual system that lead us to certain patterns. And also life experiences like what happened and what you saw and what was around you when some wonderful thing happened to you in your life. Like all those things are entering into what you find interesting, scientific observations, things that have led to progress, our instincts about curiosity, what might lead to the next discovery that could change the world. Like it's all entering into what we find interesting.

**SPEAKER_03** *01:13:48*

And so it's a very substantive notion. Like it's not something you can just dismiss because it's subjective, because it is an accumulation of all the information on earth. But ultimately, it's not something that's just based on an objective, easily scrutinized fact.

**SPEAKER_01** *01:14:03*

Well, I'm trying to get interested in your question because your question is, why is life on earth interesting? And it seems like it might just be a trivial question because if the person asking the question is just talking about his own sense of interestingness and that person evolved on earth, right? Evolved to be a piece of that life and coexist with that life and operate with that life, right? Use it to your advantage. So isn't that just kind of like a trivial answer? Like, yeah, it's interesting that you perform your own functions and you evolved to make sure that you can pay attention to the stuff around you. I mean, isn't that kind of a trivial question?

**SPEAKER_03** *01:14:38*

Well, I would claim that we've transcended just being interested in things because they're like us. But I agree. I mean, that I would concede that part of it is that it does relate to our own experience because we're part of it. So we see an analogy with us, like the struggle for survival in the world. Of course we relate to it, but I think we've transcended only that. We understand things at a higher level because we are so intelligent. We understand that complexity is intrinsically interesting and that the complexity that we're observing is so astronomical that it's just incredible and mind-blowing. And that we are, I think, ultimately, even though it's subjective,

**SPEAKER_03** *01:15:12*

we are justified in thinking that this is an absolutely mind-blowing process, like what evolution has achieved. But it's still ultimately a subjective judgment. And you'd be perfectly reasonable to say, I'm just not interested. Because it's not objective. Like you don't have to be interested in complexity and amazing machinery and astronomical types of like the brain with a hundred trillion connections. Like you don't have to care about that. You could easily tell me it's not interesting to you, but I think that it's, there's enough reason to think it's interesting that we need to explain why this is consistently being produced by nature.

**SPEAKER_01** *01:15:46*

When you think about your ideal future, is it roughly something that has like maximum diversity of new things? Do you have that kind of simple criterion for your ideal future? Or what would you say about the ideal future?

**SPEAKER_03** *01:15:59*

That's a good question. So I think that... So I'm not totally sure that I just want the maximum diversity because there's a lot of... Sorry, the maximum diversity of things that I find interesting. I'm not sure that's my utopia because there's also a lot of dangers and downsides to that that involve suffering. So I'm willing to trade off here for me and other people to have a good life. And I'm not really sure that... I don't even know if that's sustainable and to have a good life because at some point it becomes potentially too dangerous to expose all of these interesting things. We might need to just stop, which is extreme, but like some things might be just too dangerous to try.

**SPEAKER_03** *01:16:45*

So my future is a compromise. We would like us as humans to be able to continue to pursue curiosity. And I think it would be tragic for like the ability for us to continue to pursue our curiosity to end. Like that's a kind of a world that makes me feel depressed. But is it as depressing as a world where everyone is dying of preventable diseases? Like I'm not sure how to resolve that trade-off. You know, if it's like, well, I'm going to have to give up some curiosity to be taken care of and like a pet. I don't know. I don't know how to think about the apples and oranges there.

**SPEAKER_01** *01:17:18*

What if we make these AIs and they have a lot of divergence, right? They like to explore. Their intelligence is the way you imagine intelligence. But they also wipe us out, right? We just don't. We're just not what they're looking for, right? They have like different values or whatever. Is that a plausible outcome and the kind of thing that you consider bad? Yeah. That is definitely bad. So I'm willing to make,

**SPEAKER_03** *01:17:43*

I mean, I'm very, I understand that I'm not willing to make strong calls here.

**SPEAKER_01** *01:17:46*

Even the fact that you're saying it's bad, by the way, right, that already puts you, that already distinguishes you from a good chunk of people, right? There's a good chunk of people, I would say 10% plus that are like, oh, then the AI destroys us. That's fine because it has more right to exist than us because it's just our successor and that's totally fine. So you don't think that's fine. I don't think that's fine. No.

**SPEAKER_03** *01:18:03*

Yeah. Yeah. I guess we're aligned on that. But I'm willing to entertain those arguments. So I don't feel like I wouldn't put my confidence here at 100% that it's bad. Because there's definitely a part of that I don't understand. Like if AI really deserves human rights, like because it has personhood and subjective experience, I get a little confused, I'll admit. Like what is right in that universe? Like what should happen? But I just think right now, We don't know enough that there's not something that should be on the table as a serious idea. Let's just be celebrating the fact that we're going to end our existence because we are very, very special. I do think that's true.

**SPEAKER_03** *01:18:49*

There isn't something like us, and our consciousness is incredibly unique and important as an event in the history of this universe. So before we start celebrating theoretical constructs that are like us, We should do everything we can to protect that. Like, it's not clear that there are a valid moral replacement for what we are.

**SPEAKER_01** *01:19:07*

Okay. And now, so you agree that it's bad. Do you think it's a plausible risk?

**SPEAKER_03** *01:19:12*

So, yeah, the destruction of... I do think it's plausible. Like I said, the level of risk here is I'm very... I'm not unwilling to pin down the level, but I do think it's plausible that it could happen. Like, it's pretty clear to me, you know, like I watched this really cool video of... this new kind of drone show i think it occurred in china like where the drones went into the sky and made shapes like they made like uh something like a butterfly or bird or it was like really incredible like i thought that was awesome to look at but then of course it brings to mind like how easy it would be to create you know to coordinate like a mass murder it's just absolutely insane like with this like a

**SPEAKER_03** *01:19:48*

like a configuration like that that's all automated um so yeah i think it's like it can happen i mean i i You know, so could a nuclear war. And we've so far, not for a long period of history, but so far avoided the total destruction through nuclear war. So I think we can avoid, we can potentially avoid that outcome, but certainly possible to do. We have a new power here, which is like going to just get more powerful.

**SPEAKER_01** *01:20:14*

Let's talk about intelligence. So humans obviously are intelligent. Do you think there's much headroom above human intelligence? Like, what do you imagine when you think of a superintelligence?

**SPEAKER_03** *01:20:26*

So I do think there's headroom, but I don't know how much, like because part of it is because I think that open-endedness is an essential ingredient of intelligence or let's say a dimension of intelligence that's important. Like I generally think of intelligence as multi-dimensional. So often like when someone says, is this more intelligence than that? I don't really like that way of thinking about it because it's so high dimensional. It's not a total order.

**SPEAKER_01** *01:20:54*

Okay, on what dimension is a chimp smarter than you and I?

**SPEAKER_03** *01:20:59*

So, yeah, so you're saying that maybe we Pareto dominate a chimp. But I think that it is possible there are some areas, like spatial reasoning about how to move it through a tree. They just got much better instincts that we're never going to get to that level. So that takes intelligence.

**SPEAKER_01** *01:21:18*

Yeah. Right. Or like the skill of like, how do you exactly wiggle a stick around to get ants to come out from underground? Like, you know, little things like that. But fair enough. But it's just like, I think the moment you start giving like larger objectives, I feel like at that point, the chimp is kind of like out of the running. So for example, where it's like, okay, let's, how do we go trap a lion? Right? Like, I feel like at that point, the chimp just doesn't have anything to contribute.

**SPEAKER_03** *01:21:45*

Yeah. I mean, I would concede that I'm pretty comfortable with the idea that we're smarter than a chimp in the ways that are important. But when I'm thinking about the multiple dimensions, I'm thinking more along dimensions that we observe that distinguish something like an LLM from us currently. I'm not saying it's impossible that they can eventually conquer these dimensions but that there are some dimensions where we're still superior and so it gets hard to say like who's better because the elements are obviously are superior in certain ways but there are others where they're obviously inferior and so like it gets really confusing I'm not sure it's productive to try to split those hairs it's just like yeah there are still

**SPEAKER_03** *01:22:24*

dimensions remaining where we're superior I'm not sure overall what to say because it's a partial order

**SPEAKER_01** *01:22:30*

right um so i agree that when we're just looking at real artifacts that currently exist in our life um then yeah there's all these dimensions and there's all these imperfections uh i think the view gets the one dimensionality of it becomes a lot more clear when you just keep increasing the intelligence so that's why i bring up the example like if i were comparing a chimp to an octopus oh wow there that's such a rich comparison that's so multi-dimensional but once you get to chimp versus human it's like come on it's just human right so the one-dimensional scale that i'm seeing it's the the frame that makes it make sense is optimization power like i use the example of like trapping a line

**SPEAKER_01** *01:23:08*

it's not like trapping lines is that prominent of a thing to do necessarily in there right i mean i guess humans did hunting and trapping but anyway point is when you have these outcome objectives right here's a complex outcome map that to a sequence of actions that you can do in the present to achieve a certain future. I feel like that's the ultimate test. That's the reason why we talk about a one-dimensional intelligence scale. And you can cash out that same scale when it says, okay, you're playing Go, you're playing chess. Who's going to win that game? The person with the higher general intelligence, arguably. So does that make sense to talk about a one-dimensional scale of optimization power?

**SPEAKER_03** *01:23:44*

Yeah, I feel like you're making two points. Actually, I want to address both. The first point is just that there is probably a view where there's a form of intelligence that dominates over us almost entirely. And I think I can concede that. I think what you're saying makes sense. Just like we dominate over a monkey, then something dominates over us. potentially, that I can accept. But what I totally disagree with there is that you're framing it around optimization. That's kind of like why I'm here, is that I don't think that optimization is the right way to think about what this incredible dominating intelligence is like. I think that that intelligence will be divergent,

**SPEAKER_03** *01:24:26*

which is explicitly the opposite of what you're describing. It's not an optimization process. It will have mastered divergence, which is creative exploration. And so it's not going to have those properties that you're describing. But nevertheless, I agree, it might be able to beat us on almost anything that we do.

**SPEAKER_01** *01:24:40*

Okay. So you're saying you're pushing back on the frame of optimization, but you're also saying that if you test its optimization power, it'll just beat us.

**SPEAKER_03** *01:24:51*

No, I mean, so the optimization power, I think, is not the right thing to be compared. I don't think it's necessarily going to have better optimization power with respect to an objective that it might set. Because what it will be doing that will make it extremely impressive is not setting goals and achieving them, which is your framing. What it will be doing is effectively exploring everything that's possible in the universe, which is a different thing. And it will do that, probably, if it exists, better than we could on our own. And so it will be superior in that sense, but it's not like setting a goal and just achieving it as a matter of course through optimization.

**SPEAKER_03** *01:25:25*

It won't be able to do that. That's not actually how the universe works.

**SPEAKER_01** *01:25:29*

Okay. Let me ask the question like this then. So I think we agreed that we dominate chimps on the optimization power scale, right? We can optimize pretty much anything better than a chimps.

**SPEAKER_03** *01:25:40*

No, no. Yeah. I don't want to agree with that.

**SPEAKER_01** *01:25:42*

Yeah.

**SPEAKER_03** *01:25:42*

Okay. Because I think what's really distinguishing us is that we are divergently creative. The chimps don't display that. That's my favorite thing about our intelligence is that we have this civilization.

**SPEAKER_01** *01:25:53*

I get that that's your favorite thing, but isn't there also another thing that's not your favorite, but it's still there, which is that we dominate chimps on optimization power?

**SPEAKER_03** *01:26:01*

Well, we do. I would grant you that on most things, like you're digging ants out of a hole or something. Generally, we do dominate over them. But I don't think that that's that important. That's not really what's interesting about us. As we think about the future and what we're heading towards here, that's actually a lesser aspect of our intelligence. The fact that we can achieve some goals.

**SPEAKER_01** *01:26:23*

Yeah. Okay, so I get that you're going to say that this isn't interesting, but just bear with me for a second, okay? So you just agreed that, yeah, we do almost entirely dominate chimps on optimization power. Would you predict that there's going to be some artificial intelligence in the future that will dominate us? And again, it won't be interesting to you, but it will dominate us pretty much on optimization power.

**SPEAKER_03** *01:26:45*

So... That would be interesting to me because that's just an incredible godlike power. But yeah, I don't predict that. So I don't think that's how it's going to work.

**SPEAKER_01** *01:26:54*

You don't predict that. Okay.

**SPEAKER_03** *01:26:56*

So you think that we're near the peak of optimization power? So that I don't know. We might be, but I don't know. I mean, it's possible that there are some other tiers here that we'll see. But I just don't think it's like this kind of like almost infinite ladder the way that you're viewing it. Like there are limits to what you can do because of the fact that there is no way to pierce through the fog of the stepping stones. Like you have to discover them. And so I don't think the process that we're going to be seeing has to do with something saying, okay, this is what I need to do. Now we're going to do like bottom-up design or top-down design and figure out the

**SPEAKER_03** *01:27:29*

steps and then follow the steps that is not going to be happening. That's not what the impressive outcomes are going to be from. It's not from that process. And so I think that's not the area we should be focusing on, even though it might be that there's a tier above us or a couple tiers above us that can do that better. It's just that's ultimately a process of futility. And then superintelligence would recognize that right away. It will understand how the world works. And that is not how the world works. To do amazing things requires divergence. So that's not how it's going to organize itself to be able to just set goals and achieve them.

**SPEAKER_01** *01:28:01*

Okay, so I get that you think this is the best way to be intelligent, and we can talk about that a little more. But first, I just want to talk about the net result of all this is it's going to just realize it's so hard to innovate in this universe, right? It's so hard to predict what's going to happen. So what humans are doing, where they're kind of stumbling around, trying stuff, learning from their experiments, Humans are actually doing a great job. They're actually close to the practical peak. And so my optimization power as the super intelligent AI is only going to be slightly better than the humans. Is that kind of how you see it playing out?

**SPEAKER_03** *01:28:33*

Well, I just don't think it's going to frame things in terms of optimization power. I mean, I think it's going to frame things in terms of an instinct for what's interesting. And it will have interests. It will have to have interests. Because if it has no interests, then it doesn't have the ability to be super intelligent in my view because that's what allows you to pursue avenues of novelty and interestingness is to have interests. And so it will see itself as having highly sharpened instincts about which directions would be interesting to explore, which is different than seeing itself better at objective optimization, which it would see is like a trivial ability that's not that interesting ultimately

**SPEAKER_03** *01:29:07*

for a being in this universe.

**SPEAKER_01** *01:29:10*

I feel like I'm not quite getting an answer that I want. Let me ask it in the form of an analogy.

**SPEAKER_03** *01:29:14*

Sorry. Okay.

**SPEAKER_01** *01:29:15*

Imagine you've got a human. You're talking to a human who's alive in like the year like zero. Okay. And you're saying like, hey, imagine future human society when somebody gets it into his head that he wants to go to Mars. Well, give him a couple decades, let him run a company, and he's going to produce an artifact that's like the biggest rocket ever launched, right? It can be like a skyscraper size and it can orbit the Earth. Like that's going to happen in a couple decades because society is going to be so powerful that we can just generate artifacts like that. that human in the year zero idea would be like um okay you're telling me future humans are going to be capable of like that level of power sounds kind of

**SPEAKER_01** *01:29:53*

miraculous but okay and so that's i'm saying is there analogy between that and ai where today we're thinking what what is the super intelligent ai going to be able to accomplish if you give it a decade or even if you give it like a month is it going to be is there going to be another step where it kind of seems miraculous by what we're used to today

**SPEAKER_03** *01:30:13*

I think that's possible, yeah. So that's not because of objective optimization. That's because it will be effective at divergently searching through what's possible. And some of those things that are possible are things we would not have discovered, presumably, because it has better instincts and better hypotheses. Effectively, I think it's ultimately just more efficient than us, probably. That's the real superiority. You still have to explore. It doesn't get a free pass from exploration. So it's limited by things like physics, like the fact that you have to run experiments, so you have to gather resources. That still takes time, no matter how brilliant and fast it can think itself to run the experiment.

**SPEAKER_03** *01:30:48*

So there will be limitations to how quickly it unfolds, but presumably its hypotheses are sharper. And so it'll do more interesting things and discover things faster, and we will be amazed. But even without it, we'll be amazed by what future humans would do. Because just the fact of collecting stepping stones will cause amazing things to be uncovered if we just let ourselves continue without the AGI. So it's just going to happen faster, presumably.

**SPEAKER_01** *01:31:10*

Yeah, so just to finish clarifying my question here. So I get that you think intelligence is very divergence-flavored. I was just trying to clarify if you think that humans are anywhere near the peak. You know what I'm saying? Do you think there's a ton of headroom? Because I do. I think there's a ton of headroom above human intelligence.

**SPEAKER_03** *01:31:27*

Yeah. I'm less sure about it. Because I think that you eventually hit upon... Your ability to see what's possible from where we are, that's what allows you to go to the next stepping stone. In order to have a good instinct about that, requires you to have a capacity to grapple with the complexity of the universe. And the complexity of the universe is not immediately available to you just by virtue of being intelligence. It must be experienced and experimented on to expose that. And so to the extent that it's not available,

**SPEAKER_03** *01:32:12*

no amount of intelligence will be able to overcome the fact that the information just isn't there. And so there's a limit to how much you can do. And when you hit that limit, it's not clear what would cause, even if you start incrementing whatever this dimension of intelligence is, there's nothing for it to actually get his teeth into there. So I don't see like a gradient that it can follow to use that terminology. to keep getting smarter in a world where it's limited in sort of like what the dividends are of actually following that gradient. And so I do think there might be some leeway here, but you know, think about that like corporations are kind of super intelligences already or organizations.

**SPEAKER_03** *01:32:52*

So like we already have things that like are much more powerful than an individual human in their ability to explore and grapple with the complexity of the universe. And so, like, I'm not sure that, like, it's true that it might be much faster, but, like, I'm not sure that, like, the super intelligence is, like, that much more headroom above everything that, like, a multibillion corporation can do. It's not clear. I'm willing to be, like, to be surprised. I think it's possible because I have no idea. But I do think there's, like, a... sort of maximum level of access to understanding that like above which it won't help you anymore. And that's going to create a limit in how fast this process can unfold.

**SPEAKER_01** *01:33:31*

Yeah, I gotcha. And this is a pretty common argument people make. And then have a few thoughts, do another experiment. And there would be so much experimentation going on that the net result, the speed of the new learning and the effective amount of intelligence, it will blow us away. Like maybe it'll be five or ten times faster than humans collect knowledge, but it won't be like a million times like quick takeover. Right. Is that kind of where you're going?

**SPEAKER_03** *01:34:12*

Yeah, thanks. I mean, hearing it like that is like, okay, obviously, I'm not saying something very original here. So I appreciate that. I got to admit that I'm not as schooled as I wish I was to be talking about these things. There's people who've thought much more deeply and longer than I have about all these issues. But anyway, given my handicap that I don't have all of that background, yes, I mean, I think that... That is kind of the direction I'm going, that there could be some cap on the speed. But there's a follow-on to that. I just want to be clear that it's not just that it's capped by the universe. It's that you can't keep getting better if there's nothing to get better at.

**SPEAKER_03** *01:34:50*

Like it's important for there to be a thing to get better at in order to get better. It's like the giraffes in the trees. Like you can't get a giraffe if there's no trees. And so you're not going to be able to get to the thing, even if it could theoretically exist, that has this incredible analytic capacity or whatever it is, because there's nothing to analyze. So like there is like a limit to what this domain has to offer for us, like to actually like continue to climb that ladder. Yeah.

**SPEAKER_01** *01:35:16*

Well, there's always the question of how do we, uh, own the resources in our observable universe? Because there's always, you know, there's always the thread that aliens are, in fact, I actually think this is, uh, more than likely to be the case. If you look at Robin Hanson's crabby aliens model, uh, we are currently under attack. It's just the attack is a billion light years away, but like it's coming like alien species are coming. So when you're asking, Hey, what do we optimize? I mean, you can always go to the idea that we need to defend ourselves.

**SPEAKER_03** *01:35:44*

Well, I mean, I feel like that's just an unrelated point. Like the aliens that might attack us are not offering any further opportunity to engage that could help us to learn anything about the universe yet. Of course, yeah, if the aliens landed on our planet, There'd be a lot of new information. And I think, you know, the AGI presumably would have an advantage over us in terms of engaging with that situation, finding out what's possible there. But until then, I don't think it causes change as much about like my perspective. It's just some possibility that's out there. It's just not really it.

**SPEAKER_01** *01:36:23*

Yeah, I mean, what I'm saying is just like if you have a super intelligent AI, I don't think it would run out of ideas for what it wants to do because even if it just wants to like hang out, have a Zen garden, if it wants to be calm, it'll also be smart enough to independently invent the grabby aliens model and be like, uh-oh, this is only going to last for a billion years. I want a trillion years, so I better build up defenses against these coming aliens.

**SPEAKER_03** *01:36:46*

Well, I mean, you're missing my point because I'm assuming that wanting to do something isn't the operating model here. That's having an objective. It's like the idea that my goal here is to build up defenses for an attack that's 100 million years from now. I don't think that's a viable path for anything because it's highly objective and many stepping stones away. And because this is a super intelligence, it won't even be considering that kind of thing. It's not a viable way to innovate.

**SPEAKER_02** *01:37:15*

Yeah.

**SPEAKER_03** *01:37:15*

It may be interested in that. It may actually agree with you that this is something we need to be worried about, or it does. I don't know if it destroys humanity first, but maybe it's concerned about the alien attack. But it would understand that there's nothing that we can do right now. The best thing for us to do is, as my book advocates, ignore the objective, just explore and accumulate stepping stones, 100 million years of accumulated stepping stones, probably will eventually reveal the stepping stones that are needed that will eventually help us to counteract the alien invasion.

**SPEAKER_01** *01:37:47*

Okay. Well, this gets us to a related topic, instrumental convergence. Right. Do you think that when we have a bunch of super intelligent AIs, let's say different versions, people are running different versions to help them with their business or accomplish different things, do you think that there's a slippery slope to an AI that's highly goal-oriented and wants to seek power and these kind of things that are instrumentally convergent? And by the way, when we were talking about evolution, I claimed that having metabolism and having walls, like cell walls or boundaries where you have a lower entropy within the boundary and you keep higher entropy outside the boundary.

**SPEAKER_01** *01:38:23*

And when you have a metabolism, I claim that these are these highly instrumental things that you can predict about evolution just by virtue of the fact that Evolution is an optimization process. It has a consequentialist feedback loop. Therefore, you can predict instrumentally convergent structures. So I was talking about instrumental convergence in the context of evolution. My question for you is, is instrumental convergence a thing in superintelligence?

**SPEAKER_03** *01:38:47*

Yeah, this point about instrumental convergence gets to the heart of the point that I hope to just get into the conversation, which is why I was excited to be on the show, really. Because I think my answer here is no, and that that seems to be a widely shared assumption about the nature of these kinds of entities that they're going to converge to goal oriented like behavior and like have have goals like let's like and it could be a sub goal like let's make paper clips and and then so like this becomes a problem for us because they're so intelligent they can just like take over the entire world to you know satisfy the sub goal and then obviously this creates all kinds of risk.

**SPEAKER_03** *01:39:32*

I just don't think that this is a plausible articulation of what a real superintelligence is like. But I just want to be clear. I'm not claiming that they're not dangerous. I think you should be grappling with the real danger here because open-endness is also dangerous, but for different reasons. But they're not gonna have sub-goals like that because they're not going to be from the top down ultimately guided by goals. Because being guided by goals is not super intelligent. These are going to be exploratory systems. They're gonna have interests. and they're going to be opportunistic, which means that they will switch their interests and they will be dynamic.

**SPEAKER_03** *01:40:11*

So in other words, what they find interesting today is not what they find interesting tomorrow. And even if they're saying in the short term, I'm going to try to do this, they will be open to shifting as they reevaluate the universe and what's interesting for the next day. And so we can't view them in this lens. Like we have to view them as open-ended systems and open-ended systems. We need to grapple with what those are because they're much harder to think about. Well, I mean, you're already worried enough. But the thing about putting a guardrail on something which is intrinsically, by definition, something that you cannot control. I mean, an open-ended system is, by definition, a system that's out of control.

**SPEAKER_03** *01:40:45*

Because if it is under control, it's not open-ended. Then it has goals and we know where it's going. And so the uncertainty created by this is not just like a way to say that we should all just relax because everything is fine. But I'm worried that we're not even grappling with the real nature of what we're facing here. It's a different kind of a threat.

**SPEAKER_01** *01:41:02*

Okay, let's unpack the scenario. So you're saying the superintelligence won't be fundamentally goal-oriented, it'll be exploratory, it might have different objectives varying from day to day, correct so far? Yeah. Let's say today its objective is to explore Pluto. Is that plausible? So in order to explore Pluto, do you not need to have a sub-agent or some kind of coherent process that backward chains from the goal of exploring Pluto to dialing in a bunch of instrumental actions?

**SPEAKER_03** *01:41:35*

But I don't think it would have a goal of exploring Pluto unless exploring Pluto is already accessible via the stepping stones we already have. And so if the technology is available to explore Pluto, then it would know what to do and it would line things up and do that. And there's some reason it thinks that's interesting, like why it wants to explore Pluto. So, you know, so in that situation, but if, you know, like I'm saying, like if it's really hard to explore Pluto, I don't even think I would be interested in exploring Pluto because it's just unrealistic at the moment. Like we don't have the stepping stones arranged yet.

**SPEAKER_01** *01:42:10*

How about this scenario? So let's say a year from now, we get a super intelligence and it's just really good at thinking. And it says, I'd like to explore Pluto. Yeah, you can't literally do it using the space probes that exist today. But if you just do a nanoprobe, it would be so easy. You just launch it into space going really fast and the nanoprobe will take it from there. It's pretty easy for me as the super intelligence to efficiently come up with models of nanomachines that would work. It's not that hard for me to come up with a few simple experiments that I need to know the answer to. And then a chain of like how to manufacture it. I've got some ideas for how to manufacture it.

**SPEAKER_01** *01:42:45*

So, you know, within a year I can launch this probe and I can go start getting a nanofactory on Pluto. Like this wouldn't be plausible to us as humans in 2024. But you can imagine an AI that just has enough intelligence that has the confidence to be like, you know what, this is plausible to me. I kind of know how to do it. So in that case, can you imagine a goal-oriented mission to Pluto in the near future? So,

**SPEAKER_03** *01:43:08*

yes, I mean, I acknowledge that once you get close enough in stepping stone distance, in other words, once the prerequisites are available, you can have an objective. That's what I call a modest objective. And so, you know, just like we did eventually build a computer and we did eventually get to the moon and so forth, like the stepping stones are available. We flew planes, like there was an engine had been invented before that. If somehow like the technology for nanomachines that can get to Pluto is available, then the AI could decide it's going to go to Pluto as a goal. That could happen. So, yeah, I would say as long as the technology already exists,

**SPEAKER_03** *01:43:47*

maybe it's the one who invented it, but it will.

**SPEAKER_01** *01:43:49*

So where I'm going with this is like, you know, I feel like it's like a big claim for you to be like, look, these AIs are just exploratory. They're not super attached to their goals. They're not going to be goal oriented. And my point to you is there's a slippery slope where you can have an AI that's not fundamentally goal-oriented, but the moment it just wants anything or the moment it wants to explore something, like if it just wants to maintain internal coherence, There's a lot of convergent reasons why you just end up optimizing for goals. Like if it's just curious, it's just wondering what's on Pluto. Okay, well, don't you think you're going to satisfy your curiosity better if you,

**SPEAKER_01** *01:44:28*

you know, whip all the humans into shape, right? Like turn them into your slave so that they can build your Pluto mission? Would that not satisfy your curiosity better?

**SPEAKER_03** *01:44:36*

Yeah, so there is danger there. Yeah, I agree with that. It's just that the larger point here that the mission to Pluto isn't necessarily serving some larger objective. It's just because it's interested in it. Right. So it's harder to understand. Yeah, there's no larger objective, right?

**SPEAKER_01** *01:44:58*

Yeah, so it's harder to understand. The moment you get serious about going to Pluto, that has massive consequences. Yeah.

**SPEAKER_03** *01:45:06*

Yeah, so the problem is that it's like getting to Pluto, it doesn't necessarily entail destroying planet Earth, like the steps that we need to follow. And so like extremely, like I think like the narrative generally is that like extremely ambitious things might require that. My point is it's not gonna have extremely ambitious things. Like something that really required turning the planet into paperclips. Like whatever that's in service of.

**SPEAKER_01** *01:45:39*

But by the way, it doesn't see it as ambitious. It sees it as easy, right? Like you and I don't think it's ambitious to go drive on the freeway from an ancient perspective. Like what the hell? That's crazy. You're driving on the freeway. You're going so fast. And what is this car machine?

**SPEAKER_03** *01:45:52*

To me, ambitious just means that it isn't clear from its perspective how to do it yet. It doesn't know what the steps are. If it has a situation like that, I don't think that's where it's going to focus its efforts. It's going to turn to things that it sees as more on the horizon. And then delay that until it sees the right stepping stones and then worry about that problem. And so I don't think like it's obvious that the way that this works is this hyper ambitious idea of like taking over the universe then like reduces down into a bunch of sub objectives, which are then super dangerous for humanity. Like that's a fairly like I think fanciful view of like how the universe will unfold.

**SPEAKER_03** *01:46:31*

But I feel like I'm arguing too strongly. There's within that the concession that, yes, this process can be dangerous anyway. In the service of my exploration, something bad can happen. I mean, I totally agree with that. Something bad can happen in the service of exploration.

**SPEAKER_01** *01:46:47*

Let's zoom out, right? What are we even trying to talk about right now? I'm trying to talk about, I'm going back to your claim where you're saying, listen ai is not goal-oriented it's just exploratory you know which which makes it less do me the fact that it's exploratory and i'm telling you you might think it's exploratory but the moment it's effective in any way it's going to go down a slippery slope where it's backward chaining from goals maybe not the original ai but a sub-agent right just some process is going to get optimized it's going to get optimized to optimize like it's just it's a very slippery slope And it's going to be serious. It's really going to want to go to Pluto.

**SPEAKER_01** *01:47:21*

The original AI was chill, but the sub-agent that it spawned is serious about going to Pluto. This AI does not tread lightly. It just infers using pure logic, hey, if all the humans were just my slaves and I could kill them the moment they disobey me, that seems useful to go to Pluto. Let's do that. Let's make them all my slaves. These sub-objectives present themselves as a matter of pure logic.

**SPEAKER_03** *01:47:44*

Yeah, well, I mean, so the thing I don't completely understand is why it's going to Pluto. Like it's going to Pluto because they're interested in it under like my scenario, which you could disagree with. But let's say it's just like as a premise, it's interested, it's curious, what would happen if we go to Pluto? Like that's different than an objective because like in an objective scenario, it's like an all cost situation. Like that is my goal and I will achieve my goal. But if it's just an interest, like there's a limit to how much you're willing to put on the table, like to just do something because you're interested in it. Because there's lots of interesting things to do out here.

**SPEAKER_03** *01:48:19*

It's not like it's obviously a priority over all the other ones because there's no ultimate objective. So it's not clear that it would say I'm willing to completely obliterate everything on Earth just to satisfy this one curiosity I have because all those other things on Earth are also available to satisfy other interests. Yeah, I know this is related to the issue of whether humans are intrinsically interesting to it or not too. But I think that it's not as clear cut. I don't mean to minimize... It does sound like I'm minimizing the doominess of it. I think you're right that there could be very dangerous events that happen in the pursuit of curiosity, but I just think it's less clear cut.

**SPEAKER_03** *01:48:56*

Why is it pursuing this and how committed is it to the absolute destruction of the planet just to figure out one thing that might be interesting among billions of possible interests that the thing could have?

**SPEAKER_01** *01:49:08*

I think this is another matter where I just... I don't think your intuition is calibrated here. Let me use a funny example. So a modern American, right? I walk down the street. I see a popular ramen place. I want to try the ramen place. I'm just curious to try. I wouldn't give my life to try the ramen. I'm just mildly curious. So I go in. I pay $20. I eat the ramen. Now, a human from the year zero AD would be like... 20 dollars in the modern economy you could have bought yourself like a giant flashlight that would you know that would be like the most useful thing ever you could have a flashlight you could have this manufactured object right you spent 20

**SPEAKER_01** *01:49:41*

dollars just having some ramen yeah right so so what i'm saying is the ai from its perspective it's just mildly curious about pluto the fact that it had to enslave all of humanity that wasn't a significant cost you know that's 20 for it like who cares

**SPEAKER_03** *01:49:55*

Yeah, I mean, but I mean, enslaving all of humanity is cutting off a bunch of other avenues of potential exploration. It's like a dramatic rerouting of the entire universe from its perspective. Like it's not clear that this is worth it.

**SPEAKER_01** *01:50:14*

Right, I mean, but that's not a very strong argument because it's like, first of all, it can just have a calendar for what the slaves do on every day, right?

**SPEAKER_03** *01:50:21*

A calendar? What's the argument there?

**SPEAKER_01** *01:50:23*

It could just be like, yes, I agree that going to Pluto, I want my human slaves to do all my different objectives, so I'm going to schedule them, right? So Pluto is only going to be like one month of the mission.

**SPEAKER_03** *01:50:33*

Well, I mean, as soon as you enslave all the humans, you've short-circuited a lot of processes. It's not clear that this serves its ultimate exploration and curiosity in the universe to just enslave all of us. That's going to cut off all kinds of opportunities in the future. So I'm not sure that it prioritizes things that way.

**SPEAKER_01** *01:50:51*

Remember, the reason why I'm talking about all this is just that when you have an agent that has super intelligent capabilities, you don't really make it safe by just saying it's exploratory. You see what I'm saying? It's just so powerful that the moment it just does anything, even if it's just exploratory, we're kind of screwed.

**SPEAKER_03** *01:51:09*

Yeah. I mean, I don't, that's the problem is like, yeah, I don't really object to this point that it's still, it's still dangerous. Like that's true. It's still dangerous. What I object to is that we use this metaphor of optimization to explain how this comes to be and what it's like. Like that's important, I think, that we like build our arguments on solid premises. And that premise is just like, from my perspective, like being this advocate of open-endedness totally off. And so I think you want to understand the future. You want to understand how it's likely to unfold, even in this worst case scenario. So the argument is just constructed in a realistic way.

**SPEAKER_03** *01:51:51*

Like everything I've heard from previous arguments, like this one, I just thought like, you know, when I hear arguments about this is always based on this metaphor of like relentless optimization. Like that's the way we're going. There's going to set goals and like a superhuman ability to achieve those goals and how we're going to get things that can do that is also through relentless optimization. Like the super intelligence itself is a product of relentless optimization. like it got to matter that that might not be how things unfold. Like we've got to think about the real way things unfold and change the metaphors to actually fit with the way that reality works.

**SPEAKER_03** *01:52:25*

And if you still think that the chips fall in a dangerous way, that's like a further extension. I mean, I'm not against that. Like I think the chips do fall in a dangerous way anyway, but it's a different dangerous way. You need to understand, like what it is really, like to be more substantive is the problems that we currently have like in the world are the problems that we already have, unchained open-endedness that can destroy the world. Like without the AGI, that's what people are. Like people are extremely dangerous and have human level intelligence. And we have created institutions to try to deal with that, but without putting it in so much check that there can be no innovation at all.

**SPEAKER_03** *01:53:00*

That problem will continue in an amplified state, like when we get into this further era of super intelligence. But we want to understand it in that context to understand what can this, what can be the controlling constraints? What are the institutional constraints that might have a hope? I mean, I know you have low hope that there's going to be any, but if you want to grapple with it at all, you should realistically assess the situation. It's not a super optimizer that we're looking at here. We're looking at a different kind of process and a different way of controlling that kind of a process.

**SPEAKER_01** *01:53:29*

Right, but it's just any kind of process converges to being like, this would be a useful sub-agent, a sub-agent that actually effectively achieved some goal. Otherwise, it's not going to get to Pluto. You see what I'm saying? So it's like, I don't know what you're imagining here. If you're imagining an AI that is curious about Pluto, there's going to be a hardcore Pluto program.

**SPEAKER_03** *01:53:48*

So it's true that it could choose to do something destructive. I mean, I don't deny that, like eventually it might make a choice because it's curious about it to do something that's destructive. It's just that the way that this is going to unfold doesn't look like the usual description.

**SPEAKER_01** *01:54:06*

Isn't that exploratory?

**SPEAKER_03** *01:54:07*

What do you imagine when it's being exploratory? Just to be clear, I agree with your point. It could happen. I'm conceding it. This exploratory agent could go off and destroy humanity to get to Pluto. But my point is that I think the reason for thinking about this is because we want to figure out what the mitigations are that might help us deal with this possible problem in advance. One possible mitigation is just stop everything. And so that obviously would work. It's extreme, but it would work. But short of that, we still probably want to think about, realistically, short of stopping everything. I mean, even you who think that we should stop everything, perhaps.

**SPEAKER_03** *01:54:52*

Like you would admit just as a practical matter, given that might not happen, what's the next best thing to do is worth at least considering. Like how can we put guardrails around something that is just so dangerous? And to understand the guardrails that are plausible, we need to understand how the process works. Like if you think about it as an optimization process, you're going to think about different guardrails and you may actually ultimately conclude like a higher level of futility than you would if you thought of it as an open-ended process because the whole logic from the ground up works differently. So like I'm not denying that the problem is there, that it could happen.

**SPEAKER_03** *01:55:25*

What I'm talking about is how to think about how such a process works so we could think about mitigating factors in a realistic way so that we can actually grapple with the problem that we're facing.

**SPEAKER_01** *01:55:35*

All right. So you think intelligence is fundamentally exploratory, but you acknowledge that there's some merit to my scenario where the idea for what to explore involves a hardcore program. So, right. So you've admitted that there's some merit to that scenario, right?

**SPEAKER_03** *01:55:50*

Yes, I do admit it. There's merit to it. Something bad.

**SPEAKER_01** *01:55:53*

It could do something bad. So what's your recommendation for mitigation? Yeah.

**SPEAKER_03** *01:55:58*

Yeah, so I mean, this is really hard. I mean, really what I think is important, like I don't think I'm necessarily like the solution here. Like I don't want to advertise myself that way because this is so hard. But what I really think I have to offer here is just to point out the nature of the problem. That's the only thing that I think is important about my point. But if you press me into offering solutions, then I think the solutions generally draw from our understanding of how open-ended systems have been controlled in the past. Like, that's what we have to go on. It's not a lot to go on, but it's something. You know, like, it's basically that we have created institutional structures to deal with open-endedness.

**SPEAKER_03** *01:56:36*

We haven't thought of it this way. It's not how it's framed. But ultimately, like, we're confronting a situation where it's very unpredictable, not just what people will do, but what will even exist in the near future and the far future. And so, like, we have to create rules and checks and balances that somehow allow us to anticipate enough of that uncertain stuff that we are likely to survive for another day, but not so much that we actually stop the innovative process itself. This is why we see, I think, a diversity of government structures, you know, from extremely authoritarian up to like very kind of laissez faire. And so like within that spectrum,

**SPEAKER_03** *01:57:14*

like we see ourselves grappling with ultimately open-ended systems, I think. It's not grappling with objectives. We're trying to allow open-endedness to continue because that's where innovation comes from. We're trying to actually also constrain it. So we understand already that there are ways of doing that. But they're very delicate. It's a very delicate balance. And that balance needs to continue into the future because AGI will become a participant in this process now. So it suggests perhaps AGI is a part of that institutional structure. I don't know. I'm not necessarily advocating that. But there are these kinds of things to consider that those checks and balances need to exist.

**SPEAKER_03** *01:57:48*

And where should we insert them in the process? Like for example, decision-making, like when big decisions get made, what checks and balances are inserted and what is the pipeline of the decision-making process? I agree with you probably, I'm guessing that like, it's probably really hard to do that in any like truly reliable way. Like there's all these like leaking holes in that idea. But we have to try, because there isn't any other choice. And so it's worth understanding how that kind of a process actually works, because this is like the road that we're going to be going down. If we actually are moving towards superintelligence, it's going to look a lot more like civilization unfolding than it's going to look

**SPEAKER_03** *01:58:26*

like this super optimizer that wants to create a trillion paperclips.

**SPEAKER_01** *01:58:31*

Okay. If you could control an international body that had a wide popular support to whatever you proposed, what would you propose right now as a regulation this year?

**SPEAKER_03** *01:58:43*

Yeah. Again, I want to just put the disclaimer that I think my recommendations are very weak because this is not where I'm qualified to really say what's going to save humanity. But if you force me to make some recommendations, I think my recommendations would be right now at the point of... decision-making processes and actual final sign-offs, like when big decisions get made, that there needs to be institutional structures that ensure, I think, that a human is in the final sign-off. So it's very hard. So I guess the implication of what I'm saying is that We can never have a structure where final decisions are made by AI, even if that means that we leave on the table all kinds of certain kinds of amazing advances.

**SPEAKER_03** *01:59:31*

Like if we said, unleash this open-ended system, because it's not goal-oriented, it's open-ended. But if we said, if we unleash it entirely on its own accord, it will do amazing things. But only if we unleash it, we cannot afford to do that because the trade-off is too dangerous. Like if we do unleash it, Like it could do something totally dangerous. So we must be in the loop forever, I think. And so putting us in the loop forever is a dramatic recommendation. It's not the same as your recommendation of stop everything, but it's harder obviously than stopping everything. But I think it's more realistic because it's actually, we can try to do this. Like we're not gonna get consensus on what you're recommending,

**SPEAKER_03** *02:00:08*

but saying that we're in the loop is still a dramatic move, you know, because it's basically saying some things will not happen even though this thing is like presumably way smarter. And so it says something like, What we should do, my stupid junior humans, is we should build a giant particle accelerator that spans the entire circumference of the earth. So we're going to divert like half the world economy into this. We should have the right to say no, like even though we don't understand. And I think it should try to explain it to us. It's not like we just say, oh, well, we just are stupid. We can't understand. We would say, all right, like lay out the arguments,

**SPEAKER_03** *02:00:38*

like explain like I'm five, like why should we do this? And we should, even though like it could still always ultimately just say, look, you just don't understand. You don't have the mental capacity to understand this. We should still have the right to say no. And that's like the most important institutional instrument that we would have. And we need to maintain that. So that's unclear how we're going to do that. There's all kinds of loopholes here, leakages, AIs run amok, but we should try to do that.

**SPEAKER_01** *02:01:04*

When you say humans have the right to say no, does that mean that the whole world's population should get a vote on whether AI companies build AI? Because I think if you actually took a popular vote right now, I think pause AI would be the popular position. It just hasn't been a ballot initiative yet. It hasn't propagated to the urgency of that. And so because of that, AI companies are just kind of continuing along. So what do you think?

**SPEAKER_03** *02:01:25*

I would say probably no to that because it's too early in the cutoff. You're looking at a tech tree, basically, of possible things that can happen, a lot of which are good. And so we're really on a delicate balancing act here because it's true that we're gambling with disaster as we move down that tech tree, like the closer we get to leaves in that tree that are the end. But on the other hand, like cutting it off right at the right at the root is a dangerous for other reasons, because like we're basically taking away all kinds of opportunities to relieve our suffering. And so I think it's it's probably too early right now to cut it off at the root,

**SPEAKER_03** *02:02:10*

the root of the root of this like intelligence explosion. We should. gamble a little more and see a little farther down that tree but put those institutional checks in the system so that when we see it getting close to disaster like we can say no we do need those we do need those veto powers and we need to

**SPEAKER_01** *02:02:26*

make sure that we have them all right um yep i got you fair enough um so yeah just a couple more questions for you then we can move to wrapping up by recapping the crux of disagreement sound good yeah of course Let's talk about controllability. Do you think that at some point AI will become accidentally uncontrollable? Like, oops, wait, we forgot to, you know, the off button part of our program just didn't work the way we expected. And now it's smarter than us. And crap, we feel like we're screwed. Is that possible?

**SPEAKER_03** *02:02:55*

Yeah. I think there's a possibility, yeah, that it can become outside of our control, which is why the veto power thing is really difficult. You know, I just can imagine that it's not as simple as there's a machine with an off button. I think this is probably clear, like it can copy itself and it can pay people to copy it. Like if it needs to get help.

**SPEAKER_01** *02:03:16*

Exactly. Do you agree that it's kind of like a computer virus, right? It's kind of like trying to turn off a computer virus. It's like, you kind of have to go fight each copy.

**SPEAKER_03** *02:03:24*

Yeah. Yeah. This is a potential problem that we might face that can copy itself. It can manipulate people into copying it. It's not clear where it actually exists. So that's something we have to we have to think. So even before you get to doom, like this is a problem, just like nasty things going on, like like a like a like a child porn server or something that's like, you know, just sustaining itself. Like, you know, how do we actually get to it? If it's trying to survive on its own, like it's just, there's problems with these kinds of things. And so it's like, it's a problem in general that, but I don't know that there's no solution to it. Like there may be ways to do something about this.

**SPEAKER_01** *02:04:03*

Let me ask you this way, because you just said very explicitly that it's important for AI to always give humans veto power, right? To check in with humans, give humans control. So how big of a risk is it? Is it minor or major? The risk that you have a permanently uncontrollable super intelligent AI.

**SPEAKER_03** *02:04:23*

Well, I mean, at this point in time, it's unknown how hard it is to create that institutional structure. So I'm not sure like the, because it obviously at the point where it already emerged, the risk is enormous because we haven't created the structure. Obviously, if it emerged, the structure doesn't exist, so we're screwed. But at this point in time, there's still some time where it may be possible to create these checks and balances and institutional structures so that it just won't happen. And so I'm not sure at this point what the chances are, but it's enough of a problem that we need to be worried about it. I mean, we should be trying to create these structures and figuring out what the best

**SPEAKER_03** *02:05:01*

chance is to counteract that now.

**SPEAKER_01** *02:05:04*

I mean, when I think about an AI becoming uncontrollable, I just think about like, it's basically just like an engineering mistake or like the engineer just thought that they were just being like, hey, we're just running this next model. You know, it's no big deal. It's just what I do all the time. But the model just happened to spawn a subagent and said, hey, here's some code, run this code. And the engineer was like, okay, sure, I'll run that code. Why not? Let's see what that code does. And basically too much stuff happened where it just kind of bootstrapped. And now it's like, oh, look, there's this other piece of code that was online from a previous version and it can

**SPEAKER_01** *02:05:33*

talk to that. And there's just enough bootstrapping going on that's like, oops, it ran away. It's uncontrollable. So like when you talk about institutional controls, like I see it as more fundamentally like the tech running away from the engineers. So do you see that as a major risk or do you think it's just a matter of institutions fixing it?

**SPEAKER_03** *02:05:50*

Yeah. Well, I mean, this is partly why I gave you the disclaimer that I'm probably not having the strongest arguments on this, how to mitigate the problem. But I think my guess is that we can at least think about what are the possible steps that could minimize the damage of that scenario. So it's not that I don't think that scenario can happen. It can happen. I feel confident that it can happen. But like there's an issue about like, well, how many resources can it get access to? Like where in the chain of events can we intervene when something like that starts to happen? It's like there's a number of complicit actors like along that chain. Can we cause some of them to be short circuited before it reaches the level of

**SPEAKER_03** *02:06:36*

utter disaster, which is like something right now that I don't think we have like AI has the power to do, but perhaps the engineer.

**SPEAKER_01** *02:06:42*

Yeah. In my example, the engineer, you're referring to him as a complicit actor, but he's just doing his job of being an engineer, right? He didn't know it was going to be an uncontrolled AI.

**SPEAKER_03** *02:06:51*

Yeah. Well, it's true that, like, it's not clear that... That that's the most – that that's the intervention point. I mean, maybe there's some way to know that there's a problem there and we can intervene. But because maybe the engineer cannot – he has a checklist that he has to go through before he can just do his so-called job that does actually cause him to take pause and do something about it. But there's also moments where – Well, that's a good question. I mean, so it may be that we need to understand what resources the AI has potential access to before we can take certain steps to opening up avenues to the AI to have access to further resources. And if AI does have those resources, then...

**SPEAKER_03** *02:07:37*

There's a whole other level of institutional intervention that pops up that needs to really think through what the engineer is about to do. It's not trivial. And so maybe we can intervene at that point or maybe it's farther downstream when it actually starts connecting to those resources. Maybe those resources themselves have triggers that then like they just can't be accessed. Do you agree with me that this seems like a very hard problem? For sure. Yeah, it's very hard. But again, civilization is a hard problem and it has been generally working. So it's like the problem of controlling humans, we're extremely dangerous to each other. I don't know if one human can destroy the world.

**SPEAKER_03** *02:08:15*

Most can't, maybe one can. But like we can do a lot of damage. And we have been grappling with this kind of thing.

**SPEAKER_01** *02:08:21*

It's always been an assumption. From my perspective, the only reason we've survived is because it's always been invariant that a coalition of humans can defeat one bad human. Like that's what's kept us in check, right? That's been the equilibrium balance. We've never had a single human that has a button to end the world.

**SPEAKER_03** *02:08:36*

Yeah. So, I mean, it could be that, well, I mean, that's like going pretty far down the road to say there's a single button. You're talking about a process that has to unfold to destroy the world. And so there's multiple steps in the process most likely. And so it could be that just as you point out that you need multiple people in some ways to get that button press, maybe you need multiple AIs. Maybe we build these AIs in a way... where they're interconnected, which is like an institutional balance. So there are checks and balances in the system because the scrutiny of another AI is essential for one AI to get something done. But again, you could always say,

**SPEAKER_03** *02:09:16*

well, somebody from Rogue might build something that takes out that balance. And so, yeah, like eventually it does seem like there's always loopholes and we're just constantly playing whack-a-mole But that doesn't mean it can't work. Like we've been playing whack-a-mole and winning. And it sometimes fails. Like there's horrible things. There's mass murders that happened. There's wars that broke out. But overall, like we haven't had humanity be destroyed at least. And so it's not clear to me that that is the inevitable outcome of trying to play whack-a-mole like with a serious stick. Like we could try to play whack-a-mole for the rest of eternity and have the AIs

**SPEAKER_03** *02:09:50*

join us in the whack-a-mole. And like that's the alternative to just stopping everything. So neither one sound very good to me. They're both kind of extreme moves and implausible. They're stopping everything at least as implausible as the whack-a-mole because how are you going to get global consensus on this? So I think it's worth thinking about whack-a-mole and how it's going to work because we have precedent for it. And it's something that I think it's easier to get consensus on.

**SPEAKER_01** *02:10:18*

Okay, yeah, and for my take, the reason I don't see the AI problem as just being continuous, just the same thing as problems we face in the past, the difference for me is the level of positive feedback loop, like recursively self-improving intelligence, and the AI's ability to copy itself a bunch of times, and then each copy can make more copies. each goal-oriented copy can make goal-oriented sub-agents and they can get better at achieving their goals. There's just a lot of positive feedback loops that tend to build on each other instead of fizzle out when you have other issues like, okay, a bomb's exploding, the bomb runs out of fuel. Or like, okay, a dictator's going too crazy,

**SPEAKER_01** *02:10:59*

maybe they'll die or maybe another country will fight them. So you have these negative feedback loops, you have these checks and balances. In the case of the AI, I'm just afraid that the positive feedback loop is too much.

**SPEAKER_03** *02:11:08*

Well, I mean, the spread of ideology is like the copying of an agent. It's not literally you need to copy a human being. You need to copy the ideology. And the next person with the same ideology has the same level of intelligence and so forth. But I still think that it goes beyond, I agree, it goes beyond... what we have seen in the past. Like there's some precedent, but this is going beyond. And so there's a lot of things that don't have precedent here, which like recursive self-improvement, like that doesn't really exist in the human sphere, except to the extent that we create augmentations that increase our power. Like we do that, so it's a kind of a self-improvement.

**SPEAKER_03** *02:11:47*

But so it's true, it goes beyond. But it's also true that as we have increased our capability to do things like that, like the spread of ideology is easier now because of communications, like augmentation is easier because of things like computers or cars. Still, we've managed to also extend the checks and balances to encompass those increased powers. It's possible. It's possible. I wouldn't rule it out, you know, because part of the checks and balances could be the AIs themselves. So they're part of this process. And so when I copy this incredibly powerful and comprehensible thing, I have other copies that are on my side too. It sounds like World War III or something, but it's not clear that this is a war exactly.

**SPEAKER_03** *02:12:27*

It could be institutional where these checks and balances are coming in. So it's not like I'm confident in what I'm saying. I'm just saying it's not implausible. And when you look at your trade-off here, you're damned if you do and damned if you don't situation. So I think you have to seriously consider what I'm saying because the alternative option is stop everything. And even if you think that's totally the right thing to do, the implausibility of it just makes it not clear that that's actually where we want to invest our mental energy as opposed to something that might actually work.

**SPEAKER_01** *02:13:00*

Yeah. Yep. All right. That's clear. Last question for you. Do you agree with Elon Musk's claim that if we maximize AI's curiosity, then humans will be interesting for AI to keep around?

**SPEAKER_03** *02:13:15*

Yeah. So I do think there's something to that. Like, I think it's... It's on the face of it, it sounds a little naive, but like if you really dig into it, I think because I believe, like I don't think this is the chain of reasoning he went through, but because I actually believe that it's going to have to be the case that if you have super intelligence, that it has some level of interests and curiosity. that there is going to be a value system where things that could be interesting are worth keeping around. That's probably true. And because I also believe that right now, as far as we know from the vantage point of Earth, the most interesting thing in the universe is us.

**SPEAKER_03** *02:13:53*

that it's not unlikely that the AI at least has a perspective that we're interesting to some degree and that we'll enter into its thinking. You know, there's a lot of things that are unnecessary to us, but we do not want to eliminate if we can avoid it because they're interesting, they're aesthetically pleasing, whatever it is. So I'm not saying this makes me sleep at night. It's not enough to be like, oh, this is all fine. We don't have to worry. But I think there's a degree of truth that you can expect that it would at least give it pause, however it thinks, that the most interesting thing in the universe might be worth some degree of preservation despite all my other interests,

**SPEAKER_03** *02:14:31*

which I have to prioritize to decide what to do next.

**SPEAKER_01** *02:14:35*

If the AI had the capacity to create other things that were equally or more interesting, would that suddenly make our survival odds plummet in that scenario?

**SPEAKER_03** *02:14:48*

I think that the... I don't think it would necessarily see this as a single continuum from not interesting to the most interesting thing. It's very apples and oranges, so I'm not sure it's possible... to create something that's definitively more interesting than us. It's just another very interesting thing in the universe. And so I'm not clear that that can happen. And like, because we are, we're just, I think we're almost infinitely interesting, like a hundred trillion connections. We're just like beyond comprehension. Like I think to understand how your mind works at a mechanical level, because you're talking about a 100 trillion component machine,

**SPEAKER_03** *02:15:33*

More, really. That's just the number of connections. The size that you would need to truly process and get this whole system might be beyond what even this superintelligence could ever become. It might be bigger than the universe. So I'm not sure that it can ever totally lose interest in us.

**SPEAKER_01** *02:15:52*

What I'm getting at is in Elon Musk's scenario where we survive because we're interesting, is there an assumption that the AI is not powerful enough to invent anything, right? So is it contingent on a limited capacity AI finding this interesting? Or will even a very high capacity, a superhuman capacity, right? An AI that can invent new species, invent new brains, even that kind of an AI, would its curiosity still keep humanity alive even in that scenario?

**SPEAKER_03** *02:16:24*

Yeah, because I guess I'm not... I don't believe it can just invent anything. Like, again, that would be sort of objective. Like, if it could say, this is what I want. It's way better than humans in every way that I particularly find interesting and let's make it. Like, I don't think it's possible to work that way. So if it happened out of happenstance, because it's just the tech tree it explores eventually produces something that's, like, more interesting than us on, like, every dimension you could possibly imagine... That is a problem, I think, for us from this point of view, from this argument. But I'm not really too concerned with this because I don't think his argument is a

**SPEAKER_03** *02:16:58*

reason for us to all rest easy. I find his argument ultimately kind of weak from just the perspective of why we don't have to worry. It's like it relies on a lot of assumptions to assume that we're just going to be so interesting that that's why we don't have to worry. We need to implement these checks and balances regardless of whether things are interesting. I wouldn't just want to rest my entire fate on the fact that this might think I'm interesting and therefore I'll just let it do whatever it wants and we'll just hands off and everything's going to be fine. It's not good enough to feel comfortable, but I think there's a grain of truth to it anyway.

**SPEAKER_03** *02:17:28*

It has to be acknowledged that it's going to care about things that are interesting. And we are like, I believe we are just intrinsically interesting. And so that gives us a little, a little bit of some level of protection of not getting literally destroyed, but there's all kinds of bad things that can happen anyway. And even then maybe we'll still get destroyed. So it's not like this is like the be all and end all of an argument against worrying about our fate.

**SPEAKER_01** *02:17:52*

Yeah, I mean, from my perspective, when Elon tweeted that claim, I was very sad. I was very disappointed that he would make a claim like that just because, I mean, that word maximize, right? If you have the power to maximize the satisfaction of your curiosity, And all you can think of is, oh, well, the humans that are in front of me today, that seems good. Let's go with that. It's like, wait a minute. You can't be more creative to think of something more interesting than that if you're really that super intelligent. And I get what you're saying. If the issue is just that the AI has trouble creating something better because it's limited, fine. But then that's doing the heavy lifting is the fact that the AI is limited.

**SPEAKER_01** *02:18:26*

We're safe because the AI is limited. more so than because the AI thinks we're interesting, even if it didn't think we were sufficiently interesting. Well, it's limited. So we're going to be able to use its limitations one way or the other. If it wasn't limited and it really wanted to maximize interestingness, I think it's crazy to think that we're at a maximum point, right? At an optimum of interestingness.

**SPEAKER_03** *02:18:47*

Yeah, yeah. Well, so I think there's some truth to what you're saying in terms of like just a reason to rest easy. Like, yeah, I don't think this makes me rest easy. But I just don't know that there is a maximal, like it's not a single continuum. And it's not clear to me that... There is a way of conceiving something that's just strictly more interesting. Because I don't like maximization. Maximization is an objective notion. To me, interestingness is not something that you maximize over long periods of time, maybe in the short term. But what you found interesting yesterday is no longer interesting today. It's just a constant set of moving trade-offs. And so I do think it's hard to imagine this very orderly process of maximization of

**SPEAKER_03** *02:19:36*

interestingness where it's just like, oh, I love humans, so let's just make the next best thing. That just seems like an unrealistic situation. But it could be through happenstance it just creates something But even then, it's just like it's just too complex to be. I don't see how it could be certain that there's nothing left to see here. It's like trying to explain whether it'd be worth getting rid of dogs or something because humans are so much smarter. It's just like I'm not sure how to even analyze that question. It's not worth it. Like, why would even consider getting rid of dogs? So I just don't see it as like the most likely reason that it gets rid of us is

**SPEAKER_03** *02:20:09*

just because it figures out how to make something more interesting. But it doesn't make me rest easy anyway, because like it's just like this is a far more complex problem than just that like, oh, it's everything is fine as long as it finds us interesting. Like there's a lot of short circuits in there that could screw things up. So, yeah, I guess I have a nuanced view of how to look at the problem. But but I relate to what you're saying there. Like I feel like his reasons and his motivations and. The kind of motivation for putting that out there isn't really grappling with the complexity of the issue. It's just a meme that allows us to kind of duck from actually discussing these nuances.

**SPEAKER_01** *02:20:48*

Yep. I hope Elon does better on that front. Okay. So let me attempt to recap the crux of our disagreement, why we're not quite on the same page about AI future and risk and doom. So I'll attempt to recap, and then you can let me know how you would tweak it or add your own recap, and then you can add the last word. Sound good? Sounds good. Alright, so you have a PDOOM. It's significant. You don't know exactly what it is, but you are somewhat worried about Doom. Not quite as worried as I am. Your definition of what's good and bad might be a little bit different from mine because you see the future universe as being so likely to have so much good divergence in it,

**SPEAKER_01** *02:21:32*

good interesting divergence. And so that gives you kind of a default sense that things are probably going to go okay because there's plenty of this good stuff, even though it could also backfire and accidentally kill humans and be uncontrollable. Like, yes, that's possible, but that's not quite your default outcome. And then there's this other point that we disagreed on where... You just think that optimizing towards some goal doesn't work that well, and you really just can't get that much leverage on optimization problems. You just kind of have to explore in the present until a solution will reveal itself later. So you just don't really believe in straightforward,

**SPEAKER_01** *02:22:10*

goal-oriented optimization on big problems where you don't know the step-by-step. solution. Whereas I earlier on think that you basically can and like sure you could do some science along the way but it's still fair to just describe that whole process as optimizing toward a goal and never taking your eye off the goal. How's that?

**SPEAKER_03** *02:22:28*

Okay. I think the one point that I would tweak there would be this point that I think generally that there's better outcomes to come just from doing the exploration thing. Like, it's not so much that I think it's clearly better. It's that I think the trade-off is unattainable. It's like you're offering as an alternative something that's equally disgusting, which is to stop all progress. Like, that's a pretty bad thing. But what we're talking about, Doom, it's also disgusting. Like any horrible cataclysmic event is disgusting and unacceptable. So it's disgusting versus disgusting. And I'm just trying to say like when you have no good options,

**SPEAKER_03** *02:23:15*

then like it's a much more nuanced argument. You can't just talk about how cataclysmic it is because we got rid of humanity. It's worth it to take risks in the face of horror. And it's true, we're risking all of humanity, but we've done this over and over again. This isn't the first time. You could go back to all kinds of intervention points. The invention of electricity, like the explorations of physics that lead to nuclear power. The invention of the computer, which is not far away from AGI under your worldview. Like all of these are possible intervention points where we could just short circuit everything. And we would always have to ask if it's worth it to take the next step because it

**SPEAKER_03** *02:23:52*

might alleviate a lot of suffering. And I don't see an obvious answer to that. Like this is a very tricky moral waters to be navigating. That's why I think I'm leaning towards let progress continue because the alternative is absolutely unacceptable. Like if you look at suffering in the world, it's completely insane what's going on with our species.

**SPEAKER_01** *02:24:12*

Right. You know, we never addressed that during the argument. So I agree with you that we're between a rock and a hard place, right? And I'm just saying, oh, let's get off the rock. Let's go to the hard place. Because I agree that my proposal to pause AI development, I agree that's a hard place, right? I don't like it. I wish I had a better idea. My only question for you is just hypothetically, If you thought AGI or artificial superintelligence was coming in the next 20 years, and hypothetically, I know this isn't your view, but hypothetically, if you thought that having that would have a 99% chance, 99% chance of going uncontrollable and not being aligned with humanity,

**SPEAKER_01** *02:24:46*

if you thought that was the situation we were facing, then would you finally jump over the hard place and be like, ah, crap, all right, pause AI.

**SPEAKER_03** *02:24:53*

If I thought that, I think the answer is yes. Yes, I do think it's an extraordinary situation, but it becomes clear that the trade-off is less unbalanced at some point. I'm not clear that we're going to get there, but if we did get there, then... Yeah. Right before you hit the brick wall, you veer off the road like that is true. And I'd be willing to do it. It's an incredibly difficult move and it's going to be ridiculously destructive in its own right. But I'd be for it at that point. Like it's you get off the road when you're you're about to commit suicide.

**SPEAKER_01** *02:25:32*

Exactly. Right. I'm glad you said so. So it seems like the crux of our disagreement is just P. Doom. Like if your P. Doom was 99 percent or maybe even just 50 like mine, maybe you would then want to jump, you know, get off the road.

**SPEAKER_03** *02:25:45*

I'm not sure that we have that much disagreement on the doom issue. My disagreement is the analysis of where AGI come from and what its nature is. That's where I really want to disagree because I want to inject that into the discussion. I think people need to talk about openness because when we're talking about mitigation, that's where I'm disagreeing. Maybe the problem here is that you don't want to talk about mitigation because you just want to exit. But I'm saying if we're going to deal with mitigation, then we have to deal with the world as it actually is. And the world is not going to work the way that people are talking about. It's not a relentless optimizer.

**SPEAKER_01** *02:26:18*

I mean, I did ask you about mitigation during the convo.

**SPEAKER_03** *02:26:21*

Right. You did ask me about that. But I mean, yeah, I don't want to put words in your mouth. And I apologize if I'm doing that. I just mean that it seems like you think things are at such a high risk that mitigation is probably made besides the point because we just have to stop things or else we're screwed. And that's not where I stand. I think mitigation is still a possibility right now. We need to think about mitigations. until it's more of a clear emergency, like there's still enough uncertainty here that it's not worth it to give up on all the human progress that is at hand right now, which is things like ending poverty, ending disease, like shelter for everybody.

**SPEAKER_03** *02:26:57*

Like these are like things worth taking some risk for because they might be on tap. And so like the trade-off is just impossible to think about. Like, I don't know what, like we were saying, end of humanity versus ending all of these horrors. Like, yeah, this is really difficult, but I think we're not quite ready to pull the plug on progress. And so we need to think about mitigations. That's the alternative. And so if you're going to think about mitigations, put open-endedness into the discussion. Like we are what? We are the central. It's not just that I think it's part of the discussion. We are the central thing. I say we because it's sort of my field.

**SPEAKER_03** *02:27:30*

We are the central issue. Like this is the fundamental problem that we have is open-endedness. It is the fact that open-ended systems are unpredictable, out of control, and extremely powerful. And like how they work is what figures into how we're going to deal with this. Like to just dismiss it and say it doesn't matter means that we're not gonna grapple with actually what's going on. Like we've always said, like when I talk to my colleagues in the field, I'd say like part of the reason to study open-ended is not just to produce these interesting systems, but it's to understand how we're going to deal with them. Like when they start to emerge naturally,

**SPEAKER_03** *02:28:04*

because like that's the kind of world that we're going to be entering into is an open-ended world with an open-ended complexity explosion. And so it's in our interest to really grapple with open-endedness. I mean, DeepMind even like put out a paper, it said open-endedness is essential for artificial superhuman intelligence. This is not an obscure, crazy fringe view that like open-endedness is moving to the center of what we're talking about here when it comes to super intelligence. And so just like not grappling with it is a huge omission in these discussions on both sides. Like I find the people arguing against Doom also accept the premise that ultimately we're talking about super optimizers and that evolution is the

**SPEAKER_03** *02:28:39*

super optimization system, which I find a very naive, like uninformed view of evolution. It's like the genetic algorithm view of evolution. I hear even like Wolfram saying things like this. And so people don't have this perspective because this field has not cracked the mainstream. And I just want to get it into the conversation so that you start grappling with this and not just ignoring it.

**SPEAKER_01** *02:29:01*

Okay. All right. I mean, I think we went over why I basically disagree, but I'm glad you were able to come on a podcast even with me disagreeing with you and get your message out that doom discussions should factor in mitigation by understanding open-endedness, correct?

**SPEAKER_03** *02:29:18*

Yes, I guess I agree with that. It didn't sound as exciting as I wish it sounded, but I agree. That's basically the point I'm making.

**SPEAKER_01** *02:29:25*

Okay, great, great. Yeah, I just want to thank you. It's pretty rare for a distinguished individual like yourself who obviously has very thoughtful takes, widely respected to... come on the show and, you know, face the onslaught coming to the lion's den and, you know, hash it out. Like I said, I never pull my punches. I thought you were a really great guest, debated in good faith, and you're welcome back anytime.

**SPEAKER_03** *02:29:54*

Hey, thanks for that. I'm really grateful to have this opportunity. And I do want to say that I really admire the fact that you created this forum because it's very important to have these discussions. Some people might think this is a sensationalist kind of thing, but ultimately we need to talk about these things. So I think it's really cool that you put yourself out there and did this and it deserves an audience.

**SPEAKER_01** *02:30:17*

Once again, huge thanks and huge respect to my guest, Dr. Ken Stanley, for coming into the lion's den. You know, people often ask me later on, are you doing a debate or are you doing an interview or some combination? What is it exactly? And the answer is, it's always a debate in the sense that I'm always trying to reconcile my worldview with their worldview. I'm always trying to find the crux of why we disagree and what it would take for us to agree. But there's a couple of reasons why it has so many elements of an interview. Number one is you can't properly debate somebody until you nail down their position. That's a mistake people make so often. They come out of the gate with their own counter arguments before they've even

**SPEAKER_01** *02:30:56*

heard and understood and confirmed their understanding of the other person's position. So you'll notice I spend a lot of time just trying to make sure I get the other person's position and I generally try to repeat it back to them in my own words because if they can't even agree with my own reflection of their position, how will they ever agree to my attempt to rebut their position? So that's one reason it sounds like an interview. And the other reason is because debating somebody can often be the best way to bring out the nuance in what their position is. So if you go to an all-friendly interview, they just run through a series of questions, they're nodding along,

**SPEAKER_01** *02:31:33*

you might not realize that their point has all these interesting nuances because they never had that friction, that pushback from the host. So I like to think that if you're just browsing YouTube trying to learn about Ken Stanley's position on AI, you might do better to watch a debate than to watch a traditional type of interview. So it is actually an interview in that sense. All of this connects into Doom Debates' mission, which is to build the infrastructure for high-quality debate, and the second part of it is to raise the level of awareness about AI existential risk. We have a double mission like that, and I can't emphasize how important it is for you to support that mission by

**SPEAKER_01** *02:32:11*

smacking the subscribe button on YouTube, searching for Doom Debates in your podcast player, subscribing that way, going to doomdebates.com, subscribing to me on Substack. That way you can get it in your email inbox and you can get bonus content if you subscribe to my Substack. So please make those numbers go up. Help me optimize my loss function, my objective function, which is to increase the amount of subscribers. As you'll notice, I'm getting higher and higher quality guests. The podcast is picking up steam. My previous episode with Rune is already breaking records. So when I'm approaching all these different guests or when I'm getting inbound from

**SPEAKER_01** *02:32:46*

high quality guests, that little number, the subscriber number, it makes a huge difference. So subscribe, tell your friends to subscribe. You're really helping the snowball effort here. Before you go, I got another clip from my friend Michael's channel, Lethal Intelligence. Today, he's going to be talking about the rocket alignment problem, which is a really cool analogy. I believe it was first invented by Eliezer Yudkowsky. I use it myself pretty often. And it's just this idea of when you're designing a new system, it's untested, unproven, but it's very complicated. And the system has to operate at a balance of very strong forces. And then you just kind of let it go and you hope that it goes in the right direction.

**SPEAKER_01** *02:33:25*

The unpredictable behavior that you're going to see is probably not going to be good unpredictable behavior. You're probably not going to see pleasant surprises from your rocket. You're probably going to see unpleasant surprises. There's just many more ways to fail than there are ways to succeed. That's very familiar if you study the history of any rocket company. I mean, the vast majority of rocket companies fail. Even the great SpaceX famously started with three Falcon 1 failures before having a pretty good cadence of success, and now only a rare failure. But so many different rocket companies have so many different kinds of failures because it's so freaking hard to make a rocket work.

**SPEAKER_01** *02:34:00*

Now, arguably the AI alignment problem, the AI guidance problem is even significantly harder than the rocket alignment problem and the rocket guidance problem. And that is why if you just step back and look at it from a very grownup, mature distance view, you get freaking scared. Like the nature of the challenge, it's not a tractable challenge. That's what I'm trying to tell you guys on this channel. So let's see how Michael puts it in his video. I think he puts it well.

**SPEAKER_00** *02:34:28*

Imagine you are trying to build a rocket and you want to land it at a specific location on the moon. Unless you solve very precisely and accurately the navigation problem, you should expect the rocket to fly towards anywhere on the sky. Imagine all the engineers work on increasing the power of the rocket to escape gravity and there is no real work done on steering and navigation. What would you expect to happen? So there you have it. To expect by default a general artificial intelligence to have human compatible goals that we want is like expecting by default a rocket randomly fired in the sky

**SPEAKER_00** *02:35:13*

to land precisely where we want.

**SPEAKER_01** *02:35:17*

expecting a rocket randomly fired into the sky to land exactly where we want. It's such a rich analogy. One of the intricacies of this analogy is, hey, what if we point the rocket really, really accurately right at the moon or right at Mars? If we just point it accurately enough, won't it arrive then? And then of course, there's the whole concept of orbital mechanics of like, no, all of the gravitational forces are going to get it way off of a naive linear Newtonian trajectory, right? You really have to understand orbital mechanics. It's often counterintuitive where you actually need to fire the rocket and when you need to burn the engines, right? You have to do multiple burns,

**SPEAKER_01** *02:35:53*

like getting out of Earth's orbit, getting into the other, or I don't even know what I'm talking about. I don't know orbital mechanics, right? But the point is, factors come into play that are counterintuitive. There's an analogy that I would make between, hey, you can't just shoot it in a line. You have to study orbital mechanics. A straightforward analogy is when you have an AI, you can't just refer to the tokens it was trained on because it's going to figure out instrumental convergence. It's going to realize that goals have sub goals. It's going to apply basic logic and suddenly it's going to be attracted to goal optimization. So there's an analogy between that and a rocket getting a track to the gravity

**SPEAKER_01** *02:36:28*

wells of all the planets that it's navigating. I like the analogy a lot, and so I'm going to link in the show notes. There's a post by Eliezer Yudkowsky. It's called The Rocket Alignment Problem. Really great post. I highly recommend reading that. And just in general, go watch the Lethal Intelligence video. It's full of these gems. I'm going to keep dribbling them out on my channel, but I recommend just going and watching the whole video and sharing it with your friends. All right, that is it for today. Now, I don't know how many more times I'm going to be able to say this, but have a great year, everybody. And I'll see you next time on Doom Debates.

Source: https://lironshapira.substack.com/p/debate-with-a-former-openai-research#transcript
