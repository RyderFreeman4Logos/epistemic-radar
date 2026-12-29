# Summary

George Hotz强调，人的智能有赖于整个文明积累的知识，机器寻找更好方案也要耗费时间、接受现实检验。他怀疑某种算法突破能让单个系统迅速超越全人类。Liron则认为，把目标转化为有效行动的能力仍有巨大提升空间。两人争论机器能力增长会延续工业革命的趋势，还是突然加速。

Source: https://lironshapira.substack.com/p/ai-doom-debate-george-hotz-vs-liron#transcript


---

# AI Doom Debate: George Hotz vs. Liron Shapira

Doom Debates · 2024-06-17

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:07*

Welcome to Doom Debates. Today I'm going to play you one of the most important Doom Debates that I've done. It's from last summer, August 2023. It's between me and George Hotz. George is a notable hacker, entrepreneur, really smart and productive guy. I'm going to read you his Wikipedia bio in a second. The context for this debate was that he had just debated Eliezer Yudkowsky, moderated by Dvorkesh Patel a couple weeks earlier. And he was on Twitter spaces trying to talk to more Doomers, basically. He was still thinking about the topic of AI Doom in the wake of his Eliezer Yudkowsky debate. And I wandered in there totally unplanned, and I started debating with him one-on-one,

**SPEAKER_03** *00:00:47*

kind of took over the space. There were like a couple thousand people listening. And after we'd been going for a little while, somebody started recording it. We ended up going for like almost three hours total. The recording ended up maybe half of that, the back half. But luckily what we talked about in that back half was pretty representative. So I think you're going to get a quality debate with just me and George on that back half of his X space. The feedback I got was that people preferred my debate over Eliezer's, not because the ideas were better. Of course, I consider myself a stochastic parrot for Eliezer Yudkowsky's ideas. I'm not really contributing many more key ideas to the table.

**SPEAKER_03** *00:01:22*

But the debate with just Eliezer and George got kind of derailed. They didn't really focus on what are the big cruxes, what are the big themes. They just kind of went all over the place. Whereas I was very focused on saying, hey, high level, why do you disagree? What would it take to convince you? So I'm happy with this debate. I think it's good content. And this was actually one of the moments where I realized that there's an appetite for this kind of debate, that this kind of debate is productive. It moves the ball forward in helping society react to AI when two intelligent, informed people lay out their positions and see where they disagree. And we need more of this.

**SPEAKER_03** *00:01:57*

Hence, Doom Debates podcast. Okay, George Francis Hotz, born October 2nd, 1989, alias GeoHot, is an American security hacker, entrepreneur, and software engineer. He is known for developing iOS jailbreaks, reverse engineering the PlayStation 3, and for the subsequent lawsuit brought against him by Sony. From September 2015 onwards, he has been working on his vehicle automation machine learning company, Comma.ai. Since November 2022, Hotz has been working on TinyGrad, a deep learning framework. So without further ado, please enjoy me debating George Hotz from August, 2023. I'm curious, George, because sometimes you might break the mold of like an EAC on this,

**SPEAKER_03** *00:02:40*

which is like, if you have a super intelligent AI running in a data center, do you think that it would have a low chance of being able to outmaneuver humanity from that position? Or do you think it's actually a pretty powerful position?

**SPEAKER_02** *00:02:51*

You see, but like, I can do really nothing there besides reject the premise of that question. Again, yes. If today, an AI that had a hundred times more intelligence than all of humanity combined was beamed off an alien spaceship and connected to the internet, yeah, we're dead, of course.

**SPEAKER_03** *00:03:15*

Okay. I mean, that's, you know, I'll agree with you on that one. I mean, that's great that you, you know, that's not your sticking point.

**SPEAKER_02** *00:03:21*

That's definitely not my sticking point. I also believe that if aliens, and I said this in my casting debate, if aliens come here, we're dead, probably. Good thing none of these aliens are actually real. Because if aliens actually show up, again, they might be friendly aliens. But generally what happens is when two civilizations meet, the one that has more control over energy dominates the other one. And considering they traveled halfway across the galaxy to get here, they have a lot more control over energy than we do.

**SPEAKER_03** *00:03:52*

I would analyze the situation as the aliens are farther along than us technologically, and they're much more powerful optimizers. So whatever their utility function says is what they want is what's going to happen.

**SPEAKER_02** *00:04:05*

Again, the powerful optimizers thing, this to me is not the fundamental. The fundamental to me is how many terawatts of energy is there to ship these things.

**SPEAKER_03** *00:04:16*

I feel like my principle is going to probably be the better one to use compared to how much energy they're using, right? I mean, I think utility theory and optimal actions explains the situation better than, oh, they're using a lot of energy. Because if they're energy efficient, that doesn't make me feel better about the prospect that they're going to wipe us out.

**SPEAKER_02** *00:04:32*

I don't care if they're energy efficient or not. I'm saying that they're using, if an alien spaceship shows up here that went near the seat of light, it showed up with an energy capacity that's a thousand X human civilization.

**SPEAKER_03** *00:04:47*

Yeah, I guess. But I mean, but what if they use small particles and they're energy efficient? Like, I feel like you're very obsessed with energy in this area.

**SPEAKER_02** *00:04:53*

No, but I'm not like efficiency doesn't matter whether their engines are 10% efficient or 90% efficient. I don't care about that. Like, again, I'm assuming something that can harness way more energy than humanity can. That's the scary thing. The scary thing is the energy, right? What makes nuclear pumps scary is the energy.

**SPEAKER_03** *00:05:13*

Well, it's the fact that we no longer have actions available to us to stop the explosion, not the energy per se.

**SPEAKER_02** *00:05:21*

I'm going to take this in a little bit of a different direction, and I'll talk about a threat that I actually do believe super intelligent AIs do present. I don't think there's any way they're going to kill us by rearranging our atoms. I think that this is in the realm of hyper-sci-fi.

**SPEAKER_03** *00:05:39*

I mean, how is being in the realm of hyper-sci-fi a counter-argument? I mean, we are... 2023 is a year in the realm of hyper-sci-fi.

**SPEAKER_02** *00:05:48*

No, but like... Energetics questions. I'm going to engage with a Doomer scenario. And maybe this is a more plausible Doomer scenario than... than AI's re-array and wraps. The scenario goes something like this. What gives intelligence its power is its ability to manipulate, right?

**SPEAKER_03** *00:06:19*

OK, sure. I mean, that's similar to what I was saying about mapping goals to actions.

**SPEAKER_02** *00:06:25*

Yeah, okay. Whatever his goals are, right? Like, again, this thing where people are worried about, like, I'm going to turn the universe into paperclips. Is anybody afraid of me? Is anybody afraid about a man running up and down the streets of New York screaming that he's going to turn the universe into paperclips?

**SPEAKER_03** *00:06:41*

No.

**SPEAKER_02** *00:06:42*

No, because we all laugh at him, right? Like, no, you'll see, man. I'm like, okay, we laugh at him, right? So I do think that there is a threat from A.I., And I think the big threat is if an AI exists in a data center and all of humanity is wiped out, there's the AI sitting there in the data center. The AI is not going to have much luck manipulating chimps into doing what it wants.

**SPEAKER_03** *00:07:08*

I mean, if it can go through any channel or engineer them, then it probably can. It can treat them like a robot.

**SPEAKER_02** *00:07:15*

No, no, no, but it's sitting in a data center. The internet broke it.

**SPEAKER_03** *00:07:18*

Oh, sure, yeah, yeah, but it can chain together steps, right? It can make that outcome happen. There's a lot of causal pathways from wanting that to happen to making it happen.

**SPEAKER_02** *00:07:26*

But it's sitting in a data center.

**SPEAKER_03** *00:07:29*

Oh, you think that's successfully air-gapped? I feel like you would know that it's not.

**SPEAKER_02** *00:07:33*

No, no, no, no, but I agree with you that it's not air-gapped, but all with respect to human civilization. I think it's sufficiently air-gapped with respect to chimp civilization, right?

**SPEAKER_03** *00:07:42*

If it's not air-gapped from human civilization, it's not air-gapped from chimps, right? You hire some humans and you teach the humans how to manipulate the chimp.

**SPEAKER_02** *00:07:49*

No, no, no. All the humans are dead, right? This is like a Will Smith Zombieland world. I am legend. All humans are garb, right? They bioterrorism themselves to death. Yeah, I mean, look,

**SPEAKER_03** *00:08:01*

it's like if you put me in the woods naked and a chimp comes up, I'm not going to be able to fly the chimp to the moon, right? Like, I agree, there's some, you know, you have to bootstrap something.

**SPEAKER_02** *00:08:10*

But this is exactly my point, right? So the AI really only gains its power over reality through humans.

**SPEAKER_03** *00:08:20*

I mean, not necessarily, right? I mean, there are causal linkages from bits in a data center to many actuators, right? So there are a lot of, I mean, most physical things that are connected to any sort of grid in modern civilization have a causal pathway that doesn't involve humans to the internet.

**SPEAKER_02** *00:08:37*

But my point is it involves modern civilization. This is what I said about human intelligence, right? Like human intelligence is not externalized. Human intelligence is externalized. Our intelligence lives everywhere in our civilization.

**SPEAKER_03** *00:08:51*

Yeah, which is pathetic. I mean, it's just a pathetic quality of the human brain, right? That we can't even store enough intelligence to bootstrap civilization.

**SPEAKER_02** *00:09:00*

It's a true fact about the human brain, whether we can call it pathetic or not. I don't know about that. Like, but yeah, no, like you said, you're human, you know, you can't fly a chimp to the moon. But I thought you humans have been there. You know, it's complicated. Okay. So the AI, like, in order for it to act, right, it uses this externalized intelligence.

**SPEAKER_03** *00:09:26*

Right. I mean, yeah, it could, but it doesn't need externalized intelligence because the premise is it's very intelligent itself, right? And so it just needs to find a causal path. It just needs to map the goal to a sequence of actions that'll make it happen, right? So it doesn't need additional intelligence necessarily.

**SPEAKER_02** *00:09:41*

No, no, no, no, no. Okay. The point that I'm driving at here is saying that the reasons that humans evolved intelligence is for politics, right?

**SPEAKER_03** *00:09:51*

Like chimpanzee politics, to manipulate other humans, right? I mean, I'm not sure. There's a few possible reasons. I don't think it's all politics.

**SPEAKER_00** *00:09:59*

It's already happening.

**SPEAKER_02** *00:10:01*

No, no, no, no, no, no, no. We're not discussing politics. My point is, intelligence is really good at one thing, and it's manipulating less intelligent things.

**SPEAKER_03** *00:10:12*

Again, that seems like one of those generalizations, right? I think intelligence is good at making outcomes happen, right? And manipulating lower intelligences is only one small subset of that, or medium subset of that.

**SPEAKER_02** *00:10:22*

No matter you talking to a rock is going to do anything.

**SPEAKER_03** *00:10:26*

Right, so talking to a rock is not a good use of intelligence, but throwing a rock is, and it wouldn't be an example of manipulating less intelligent things.

**SPEAKER_02** *00:10:32*

You didn't throw the rock with your intelligence, you threw the rock with muscles, right? How far you can throw a rock has nothing to do with how smart you are.

**SPEAKER_03** *00:10:38*

Yeah, but being intelligent does have rock-throwing advantages. You know, like in Angry Birds, I suspect somebody smarter could beat that game faster.

**SPEAKER_02** *00:10:45*

Yeah, but, like, no. Like, actually moving a rock, right? Like, you're trying to move a rock in the real world, right? Sometimes, this is one of my, like, things about all, like, the Doomers. It's like there's, like, a touching grass element that's missing. It's like, okay, but you actually want to move a 10-ton rock, right? This is force times distance.

**SPEAKER_03** *00:11:06*

Sure, I'm just saying intelligence helps, right? It's not only playing.

**SPEAKER_02** *00:11:09*

Intelligence helps, but my basic argument with intelligence is that you're going to get diminishing returns. I guess I can't really say it more than that, and this is a conjecture, but if you didn't get diminishing returns from intelligence, evolution would have... You don't think evolution could have stumbled upon brains that were four times bigger?

**SPEAKER_03** *00:11:28*

So what you're seeing when you look at the evolutionary record is the marks of increasing returns. So until we got to humans, when we were just messing around with other animals, it didn't realize that there was this basin of attraction where once you unlock general thinking, reflective thinking, whatever secret sauce humans have, once you unlock that, you do get a cascade. And that's what we've seen in the last million years. If you look at the evolution of the human brain, you're getting a lot of cognitive returns for very small genetic modifications.

**SPEAKER_02** *00:11:59*

Sure. So for a long time, like you can think about the optimization landscape, we're moving along a plateau and then we find a great gradient and we exploit that gradient, right?

**SPEAKER_03** *00:12:09*

Right. And the gradient still seems steep. It was stopped in its tracks by, for example, that the head needs to fit out of the pelvis, among other reasons. It stopped in its tracks, but there was room to keep growing. And we're about to reestablish that kind of curve when we train the next models.

**SPEAKER_02** *00:12:23*

I think kind of an important point here that George is alluding to is Like John von Neumann is not better than me at tic-tac-toe. Like mu zero is not better than me at tic-tac-toe because there's an upper limit to how good you can be at tic-tac-toe. And in the universe, that upper limit is dictated by physics and dictated by real energy requirements.

**SPEAKER_03** *00:12:49*

Yeah, we talked about that, right? But it's just... So my view, which is a strong view, is that that ceiling gets very high very fast. You had to go to tic-tac-toe because the moment you start sighting a slightly more complex game than tic-tac-toe, humans start... We lose our footing.

**SPEAKER_02** *00:13:07*

Let's... I don't think this space has gone on for a bit, but let's try to bring it to a good close. So I think... We both do kind of agree on the end point. We both agree on the end point of superintelligences with godlike powers. Right?

**SPEAKER_03** *00:13:27*

Right. Which is, yeah, I mean, and that's nice. So we both think that in 100 years, some superintelligence is going to be optimizing things pretty hard.

**SPEAKER_02** *00:13:36*

Sure. I think 100 is still a pretty short climb scale. I think that we can definitely say in 10,000, whatever exists in 10,000 years is going to be wild compared to like a human today, right? Like we're going to stand there and look like an ant compared to this thing, right?

**SPEAKER_03** *00:13:56*

Yeah, it's going to be very sci-fi.

**SPEAKER_02** *00:13:58*

It's going to be very sci-fi, right? So we both agree that we're getting there. I think there's a question of how fast we're getting there. I really think that the only difference between Doomers and EAC is a question of how fast we're getting there.

**SPEAKER_03** *00:14:15*

Well, that and also the question of do we lose 99.9% of the value in that process, right? Because we both agree that the superintelligence is going to optimize. You seem to think that there's still a good amount of value left. I think all the value has been rapidly extinguished, and that's an area.

**SPEAKER_02** *00:14:32*

So I'll say two things to this. One, maybe another difference is that you think humanity is going to be dead. And I think humanity is going to be kind of morphed into all sorts of shapes and forms. I think some humans are still going to be living in an enclave, trying to hide themselves as best as they can from technology. Some humans are going to be on rockets. Some humans will have settled planets in 10,000 years.

**SPEAKER_03** *00:14:56*

Yeah, I mean, the idea that a human cowboy can escape the smartest thing in the galaxy seems far-fetched to me.

**SPEAKER_02** *00:15:03*

But it doesn't have to escape, right? It doesn't have to, like, the AI really doesn't care about you.

**SPEAKER_03** *00:15:12*

Yeah, so this is a point you brought up in the debate with Eliezer, but the reason why an AI that doesn't care about you still ends up killing you is just because whatever it wants to optimize, you're not part of the plan. And not only are you not part of the plan, but you have a chance of building up your own AI to mess with it. Why should it let itself be messed with? It's just going to wipe you away.

**SPEAKER_02** *00:15:33*

I didn't come back. I listened to that part in the debate, and I'm like, I can't believe I let Eliezer frame it. Every time he frames it as like that the humans and the machines are different, I'm losing. I don't think that the threat is that some little puny 20-page block humans are going to build another superintelligence. I think it's that the nearby superintelligence is going to clone itself and then decide that it wants to take the resources.

**SPEAKER_03** *00:15:58*

Yeah, and then you guys got into the discussion of like the multipolar world, right? It's like what happens if the initial conditions are such that there's a few local clusters of super intelligences and they end up having to duke it out. Like there's no monopole.

**SPEAKER_02** *00:16:08*

A few local clusters? I think there's going to be billions of clusters.

**SPEAKER_03** *00:16:14*

Well, I just, I think that they expand so fast in the resource grab that you are going to get a situation where the first one or few are really going to be, you know, they have a major timing advantage.

**SPEAKER_02** *00:16:24*

This comes down to another, like, this comes down, I guess this is really all a question. I mean, maybe another, like, big difference is, I'll use your account if you wrote the microeconomics of superintelligence, or the microeconomics of intelligence explosions. Yeah, I know that. Yeah. And I think that this is another, like, question. I think that the returns from intelligence are pretty quickly diminishing.

**SPEAKER_03** *00:16:51*

Right. Yeah. I mean, that's what we just covered, right? Like, I'm afraid that we are on an inflection point where we're seeing them accelerating.

**SPEAKER_02** *00:16:58*

Hmm. Okay. I very much see the opposite. I very much see a world where, yeah, like things are going to be super intelligent, but okay, you get like 10x, you get like 2x more intelligence for 10x more power.

**SPEAKER_03** *00:17:13*

Yeah, and I agree that you can find, I think you're going to see an S-curve with like this specific version one LLM model that we have now, you know, arguably, or maybe GP4 to GP5. I can't tell you confidently that it's going to look like a bigger step than GP3 to GP4, but that's a minor point.

**SPEAKER_02** *00:17:28*

I'll use something way more. I forget the LLM. I can use something way more generic. Okay. So the loss function of those LOAs is perplexity on the next token. And we can go long back before LLX. We can go way back. I mean, you can measure perplexity in the next token using GZIP. Any compressors, it's e-compression. So this compressor, the text, all of that human text has a column of ground perplexity. It has a minimum size which it can be compressed to. Right, right. So this necessarily is a curve that, and you can't, the Kolmogorov complexity is, in theory, yes, you can have something that compresses it to the Kolmogorov complexity, but no further.

**SPEAKER_02** *00:18:15*

And you have to put in more and more energy to get closer and closer to that point in the curve.

**SPEAKER_03** *00:18:20*

Yeah, but there is a theoretical ideal like AIXI, if you've ever seen that model. It's just the idea of an ideal scientist, an ideal algorithmic scientist that knows the exact Bayesian probability of everything. As you approximate that ideal with heuristics, you can get something that's very, very smart, even when it looks like you might not have a ton of data.

**SPEAKER_02** *00:18:39*

And if you thought AES-256 was hard to crack, AIXI is uncomputable.

**SPEAKER_03** *00:18:45*

Yeah, it's uncomputable, but it's a theoretical ideal. And there's a large gap between what human brains are pulling off and the theoretical ideal. There's a big space between those things that we are now entering.

**SPEAKER_02** *00:18:56*

I am not sure. Again, with respect to what? With respect to intelligence or with respect to power?

**SPEAKER_03** *00:19:03*

Just overall AI progress, right? So I've drawn a diagram where I put two axes on my diagram. I made it like a plane. And the first axis was optimization power. And the other axis was generality. And when you can beat the human brain or when you can match the human brain at generality, because I do think we're fully general or very close. When you can match the human brain at generality and beat it at optimization power, that's the moment when I think it's game over.

**SPEAKER_02** *00:19:27*

Again, optimizing towards what?

**SPEAKER_03** *00:19:37*

Just generic goal-to-action mapping. So if you take any particular domain, you can see what optimization means in that domain. So in chess, it means you take any arbitrary board state and tell me the best action to get to the main end state.

**SPEAKER_02** *00:19:49*

And in AES-253, it would mean finding the key.

**SPEAKER_03** *00:19:53*

Yeah. So, I mean, you just have to be as general as humans and better than them. So, so I agree if there might be contests where it's like, okay, uh, you know, reverse encryption where neither the human or the AI do well, fine. But there's a lot of contests where the humans do pretty well and the AI does way better. And that's, what's gonna be dangerous.

**SPEAKER_02** *00:20:12*

It depends what these contests are. Again, I also like, why do you say that it's the humans versus the AIs, right? What if there's a billion AIs out there? This doesn't give you any comfort.

**SPEAKER_03** *00:20:25*

I mean, so this actually gets into the weeds a little bit, but it doesn't give me any comfort because when you have multiple agents that are all smarter than you and haven't been properly initialized with human values, all they do is just team up and do their own thing, and you're still in the dust. Like, you're not getting any advantage from this scenario.

**SPEAKER_02** *00:20:44*

Why? Okay. How do they team up?

**SPEAKER_03** *00:20:47*

So this is what you talked about Eliezer, which is, so Eliezer has a research paper about decision theory where he has a way where you can have prisoner's dilemma type problems where multiple agents can manage to cooperate. But like regardless, even if you don't buy Eliezer's research paper, I just don't see how you, the guy in the corner while the giants are fighting, are going to win.

**SPEAKER_02** *00:21:06*

I don't have to win. Think about all the ants that watched World War II. They were like, damn.

**SPEAKER_03** *00:21:11*

Yeah, but you realize, if you look at my house, right? There's ants in my house right now. If I could snap my fingers and all the ants would drop dead, I would. I just don't have, I don't, I just can't give you a causal sequence to do that. But if I had one, I would use it.

**SPEAKER_02** *00:21:24*

But no, you can't snap your fingers because you're not a god. If you wanted to devote the rest of your life to getting all the ants out.

**SPEAKER_03** *00:21:30*

But the complexity class of killing the ants is not going to be that high for an AI. Like the universe is hackable.

**SPEAKER_02** *00:21:35*

It has a god mode. Wait, I very much disagree with this. But let's talk about the ants, right? You're way smarter than the ants. If you devoted the rest of your life to getting all the ants out of your house, you could.

**SPEAKER_03** *00:21:49*

Right. Yeah. I mean, look, the ROI for me, the effort is insane for the benefit of it. It's a tiny, tiny benefit. But yeah, if the benefit is non-zero or if I can just use the answer energy or whatever.

**SPEAKER_02** *00:22:00*

But what do you mean if the benefit is non-zero? You're assuming... Okay. Okay. This is good. Good, good, good. I really like this because we can go further with this. Yeah, I mean... Yeah, go ahead. No, no. This is... Okay. A lot of the time, so look, I've run a company for the last seven years. A lot of the times we don't do stuff. It's not because it's a bad idea. But it's because we only have limited resources to deploy. Right? It's not because the AI might vaguely want you dead.

**SPEAKER_01** *00:22:32*

Okay.

**SPEAKER_02** *00:22:33*

Does it want to deploy a lot of resources into trying to make me dead? And you say that, no, but the AI is going to have so many resources. I totally disagree because the minute that AI wastes time killing humans, like you can waste your time killing ants while the other humans are out going to their jobs and making money.

**SPEAKER_03** *00:22:51*

Well, just to elaborate on my mental model, it's not like I think the AI is going to wake up and be like, I need to target George, right? Like I need to clean. It's not going to be like OCD about getting rid of all the humans in its house. But there's a few reasons why in the course of optimizing whatever utility function, it just wants to joyride around the galaxy. In the course of optimizing that, it's like, okay, great. Let's use all the atoms in the earth to make my spaceship, to make my Dyson swarm. Now I have the side effect to die. There's different reasons.

**SPEAKER_02** *00:23:16*

you're assuming that nothing at all is going to oppose it. What about all the other AIs that also want all the atoms in the universe?

**SPEAKER_03** *00:23:24*

Yeah, for sure. I mean, I do feel like you're kind of introducing a new argument though now, right? Because before I was just making the argument of why by default, when an agent optimizes toward a utility function, why by default do you as the human bystander get killed?

**SPEAKER_02** *00:23:37*

Again, we're back in the world with the physicists predicting the horse race by first assuming the horses are perfect spheres.

**SPEAKER_03** *00:23:43*

Well, I'm using a deep principle. A deep principle can often tell you a lot.

**SPEAKER_02** *00:23:46*

You know what? Holy shit. If that machine was actually running uncomputable AIXI, I'm dead. Yeah, sure.

**SPEAKER_03** *00:23:54*

Yeah, and I'm telling you it's something closer on the spectrum toward AIXI, and that has a lot of implications.

**SPEAKER_02** *00:24:00*

It's nowhere near AIXI. The gap between computable and non-computable is way larger than the gap between computable and AES-256.

**SPEAKER_03** *00:24:10*

Yeah, I get that, but there's a lot of headroom above humans, which is still very computable.

**SPEAKER_02** *00:24:16*

There can be a lot of headroom above humans, right? Like, yes, there's definitely a lot of headroom above humans if you're willing to use power. But just like humans are so much above the ants, humans do not waste their time exterminating every ant.

**SPEAKER_03** *00:24:32*

Right. And like I said, the AI won't waste its time exterminating, right? It'll have side effects that end up killing the ants. So, for example, if doing a bunch of operations on the Earth, you know, heats up the temperature or blocks the sun, right? That's going to mess with the human's environment. Yeah, and also, just let me throw in one more big reason. It might just realize, hey, look, one day George might make his own AI. I don't want that to happen. Let me just tell George.

**SPEAKER_02** *00:24:53*

This is not a real threat. This doesn't make any sense.

**SPEAKER_03** *00:24:56*

It's not a real threat that you can make your own AI.

**SPEAKER_02** *00:24:57*

Wait, wait, wait.

**SPEAKER_03** *00:24:59*

Don't you run an AI company?

**SPEAKER_02** *00:25:00*

I have the perfect analogy. I have the perfect analogy. We should kill all the ants because one of the ants might make a nuclear weapon.

**SPEAKER_03** *00:25:08*

Well, that's implausible, but you do actually work in the field of AI.

**SPEAKER_02** *00:25:12*

The AIs that suddenly pedoflop me with access to a megawatt of power are going to make are so laughable compared to these terawatt AIs flying around in space.

**SPEAKER_03** *00:25:23*

Right, but now you're being pessimistic about yourself because aren't you actively trying to bring about the AI revolution, right? So now suddenly you're very humble about what you're capable of.

**SPEAKER_02** *00:25:32*

Well, yeah, but that's assuming that I'm just, I'm a human and I'm not going to upgrade myself. If I start upgrading myself and I get into... Right, and AI is going to realize that, right?

**SPEAKER_03** *00:25:39*

It knows that there's some danger. And it's just like, look, wiping you out, it starts, it's an ROI calculation. It's like, yeah, is the return enormous? Maybe it's medium size, but is the cost high? No, the cost isn't high.

**SPEAKER_02** *00:25:49*

I mean, yeah, you know what? If we saw a bunch of ants starting to build a nuclear weapon factory, we probably kill them. Yes, that's true. Right. So like, I mean, humans are going to have all sorts of different strategies for surviving the future, right?

**SPEAKER_03** *00:26:04*

Okay, but these are going to be really weak strategies relative to AI, especially given that it's going to disconnect all the comforts of our modern civilization. We're not going to have a power grid.

**SPEAKER_02** *00:26:13*

Do you think that humans one day are going to wake up and kill all the dogs?

**SPEAKER_03** *00:26:18*

No, because one main reason is we value dogs, right? But then the other reasons are just logistical, right? We're not going to go hunt down dogs because we don't think dogs are going to evolve and challenge us.

**SPEAKER_02** *00:26:26*

Why do you think none of the AIs are going to battle the humans? Why do you think that? Look at the cute humans.

**SPEAKER_03** *00:26:31*

Right. So now this is a totally different argument, right? Because the premise of our discussion just now was you have an agent that has some utility function that it's effectively optimizing, right? That was the premise we were working under before.

**SPEAKER_02** *00:26:41*

My argument is that all these different kinds of AIs are going to exist. There's going to be some AIs in the world that like you, some AIs in the world that want you dead, and some AIs in the world that don't care about you either way. That's probably actually most AIs. Right. And I will give the analogy that the exact same thing is true about people. There's some people who like me, some people who hate me, and most people don't care.

**SPEAKER_03** *00:27:03*

Right. Yeah. And again, my claim is an AI that doesn't care about you is the AI that's going to kill you. It's more likely to not care about you than to like or dislike you. And it's going to kill you while not caring about you.

**SPEAKER_02** *00:27:14*

So again, and then this comes down to a question all about energetics, right? This comes down to a question about if an AI is, we're talking these AIs are like multi-petalot machines that are harnessing the power of stars, then yeah, it might accidentally kill me, sure. Just like we accidentally kill ants when we shoot off. We launched a rocket, and there was some ants underneath the rocket.

**SPEAKER_03** *00:27:40*

Yeah, and look, would it not be intelligent if it doesn't care about you, but it knows that your values are different from its values? Is it not the intelligent thing to do to at least quarantine you, if not kill you?

**SPEAKER_02** *00:27:49*

But again, what are you doing to the ants in your house? Are you quarantining them?

**SPEAKER_03** *00:27:54*

No, but that's not the premise, because I'm not worried about the ants competing with me. If I thought that there was an appreciable chance that the ants could compete with me ever, then I would be worried. What do you think?

**SPEAKER_02** *00:28:02*

That a multi-petawatt AI is going to worry about me competing with it. Where am I getting my petawatts from?

**SPEAKER_03** *00:28:11*

I mean, humans are about to bootstrap multi-petawatt AI. So they might reason, hey, maybe he'll do it again.

**SPEAKER_02** *00:28:17*

How did I get bootstrapped? Again, as soon as they see me starting to put the Dyson spirit together, okay, they might show back up and be like, bro, bro, no, no, no, no.

**SPEAKER_03** *00:28:26*

Okay, so my question was, don't you think it's at least going to quarantine you? So if it has high confidence that you are incapable of bootstrapping a petabyte-scale AI, then it's quarantining you.

**SPEAKER_02** *00:28:35*

Again, how much effort is it to quarantine me?

**SPEAKER_03** *00:28:38*

Right, so now you're saying, hey, will it give me comfortable accommodations in the quarantine? I suspect not.

**SPEAKER_02** *00:28:45*

You know, I think that by the time it's like, I do think that the future is about to be much more ruthless than the present in a way. I don't think that it's going to like build me a nice jail cell. I think this comes out of some like flawed notion of like, humanity and like human rights and stuff. And like, we're all the same species, species solidarity. Yeah, it's not gonna happen. Sure, right. But I think, again, for the most part, the things that it desires, it's not... Okay, so there's a very big difference from saying it doesn't care about me to saying it worries about me potentially building a competitor. Right? Right. Just like we don't worry about the ants building a competitor.

**SPEAKER_02** *00:29:23*

But the ants could evolve. You don't understand.

**SPEAKER_03** *00:29:25*

Yeah, because there's an existence proof because its own history will trace back to a human like you building something like it. I think it's going to recognize the potential here.

**SPEAKER_02** *00:29:34*

And you know what's nice? It's going to look at that history and it's going to be like, damn, it took the humans 200 years. It took the humans 2,000 years to build their first Dyson sphere. Bro, I got like seven Dyson spheres. No one's going to compete with me.

**SPEAKER_03** *00:29:52*

If we step back a little bit, it's interesting to look at the type of arguments we're making. I'm pointing out that there's a principle. It says it's going to be an optimizer. It's trying to basically blueprint the universe to be optimal under some function. You're not really helping the blueprint. And then your argument is like, well, I'm not going to do too much damage. And I'm like, that's a pretty weak position compared to noticing that you're not on the optimization path.

**SPEAKER_02** *00:30:14*

My argument is that Like this dynamic of optimization has been playing out for billions and billions of years, right?

**SPEAKER_03** *00:30:25*

Okay. Yes, but we've never had such a powerful optimizer. There's going to be a qualitative change the same way that you can notice qualitative changes of what humans have done compared to what any other life form or any other physical process has done before humans. There's another qualitative change coming.

**SPEAKER_02** *00:30:41*

I do not believe the change is qualitative as much as quantitative. I believe that the doubling of the metaphorical economy will get faster.

**SPEAKER_03** *00:30:53*

Yeah. And I think there's going to be a discontinuity because the engine of the economy is going to be swapped out from a human engine to a superhuman one. And even the whole notion of an economy is going to stop being useful when you don't trade with people who you can just disassemble.

**SPEAKER_02** *00:31:11*

OK, so two points to that. One, we've already lived through, humanity has already lived through an absolutely radical transition from where most power was muscle power to where most power is fossil fuels and other things. We've already lived through a big transition. And this transition accelerated so many things. We are going to live through another transition like that.

**SPEAKER_03** *00:31:38*

Yeah, and that's even without superintelligence. There's going to be interesting transitions for sure.

**SPEAKER_02** *00:31:43*

Again, I don't really buy this distinction too much between like a thousand human intelligences and one superintelligence, right? I think that humans actually scale pretty well. I mean, the fact that humans scale is the key edge we have over chips, not anything else.

**SPEAKER_03** *00:32:04*

I think it's just the fact that our brain is sharper, right? Like we can solve problems just within our brain that a chimp can't even begin to get a handle on.

**SPEAKER_02** *00:32:11*

We can look today. You can go to the Amazon. You can find, you know, 20 humans chilling in the woods. And are we worried about them building super intelligence? Should we make sure they don't get any... No, absolutely.

**SPEAKER_03** *00:32:22*

And I agree with you that we are above some certain threshold. In fact, we are the species that got past the threshold that allows us to build a civilization and talk to each other and, you know, and have technology and then go to the next stage. Like that is us. We are in this weird sticking our head above the waterline point.

**SPEAKER_02** *00:32:38*

We've had a bunch of cool revolutions in human history. We had the agricultural revolution, which gave rise to population explosion. We had the industrial revolution, which gave rise to energetic explosion. And we're about to have like the cognitive revolution, which will give rise to thinking explosion.

**SPEAKER_03** *00:32:54*

Yeah, I mean, these are all revolutions. I would argue one is not like the others.

**SPEAKER_02** *00:32:58*

I would argue that all three are absolutely identical.

**SPEAKER_03** *00:33:01*

Okay. Okay. I mean, how identical, right?

**SPEAKER_02** *00:33:05*

I see really no distinction between this new-coming revolution and sort of the two we've already undergone, right? And I will point something out about the two we've already undergone. The agricultural revolution, which unlocked population growth, also unlocked intelligence growth.

**SPEAKER_03** *00:33:21*

Yeah, up to the limit, right? Like, yeah, the brain had some untapped potential, but, you know, it seems like...

**SPEAKER_02** *00:33:26*

We totally agree that a city of a million people is way more capable than a town of a thousand, right?

**SPEAKER_03** *00:33:33*

I mean, in general, sure, but a lot of it is just because you have more geniuses or you have more geniuses in more areas.

**SPEAKER_02** *00:33:38*

Well, yeah, but I mean, the same thing is true about models, too, right? If I initialize a model and retrain it a million times, yeah, I'm going to get some like, wow, damn, I got lucky with the initialization on that.

**SPEAKER_03** *00:33:50*

Okay, so what you're getting at now is back to the claim that there's just not a ceiling that's much higher than human level. Like, we're really ramming up against the ceiling. Like, yes, we're above the water, but we're also close to the ceiling.

**SPEAKER_02** *00:34:01*

I'm not saying that, like, there's anything where human level is the ceiling. What I'm saying is, like, you can build something that's effectively a trillion humans, right? You can build a machine that's effectively a trillion humans. And the trillion human machine is a super intelligence, right?

**SPEAKER_03** *00:34:21*

I mean, having a bunch of humans in parallel, like even literally, you know, neuron by neuron simulations, especially if they're smart humans, then yeah, I mean, that is a very interesting force that's going to have big changes. It's just not quite as deadly as a super intelligence.

**SPEAKER_02** *00:34:34*

Well, no, but like, I don't think there's a difference, right? I don't think there's really a difference between like, if there was another planet, you know, spinning right across the sun from us, and that planet had a trillion humans on it, and our planet has 8 billion, they're going to win in any kind of war pretty much.

**SPEAKER_03** *00:34:50*

Yeah, unless they're all 70 IQ, in which case I think our civilization will win. I mean, I don't think they can nuke us at that point.

**SPEAKER_02** *00:35:01*

That's unclear to me. That's unclear to me. I mean, all of these things. And like, I proposed, like, like, I really want to see a field that starts to like, we don't even have a unit for intelligence. Right?

**SPEAKER_03** *00:35:11*

Like, yeah, I mean, but there is what we do, actually. I mean, if you if you use, I mean, we don't have to say the word intelligence, right? The thing that I think is dangerous is optimization power. And I can give you a unit for that.

**SPEAKER_02** *00:35:20*

Okay, what is it?

**SPEAKER_03** *00:35:22*

So if you map the present to the future, there's this idea of compressing states. So I can take any state on the chessboard and give you a sequence of actions that has a high probability of compressing it into a win state, like that kind of outcome compression. And the idea is that higher intelligence means that you can be resource efficient how you generate these actions that compress outcome space.

**SPEAKER_02** *00:35:44*

OK, sure. OK, so. Totally agree. And we can, great, great. I like that we're in a real realm of computer science. So when you look at something like the way even Stockfish plays chess, Stockfish does very deep searches with very little intelligence at each search number, right? And then you look at how something like AlphaZero plays chess, and it does a lot more. It does a lot more compute at each search node, but then with the same flop budget, explores a lot less of the space, right?

**SPEAKER_03** *00:36:19*

I guess. I haven't studied it closely, but it's possible for something to be a stronger optimizer and yet less efficient, and thereby maybe less intelligent by that definition.

**SPEAKER_02** *00:36:28*

Oh, yeah. But all I'm going to say is these are definitely true facts. You can imagine three kinds of chess bots, right? You can imagine the chess bot that does almost no compute at each node and goes deep in the search tree. You can imagine the chess bot that does some computing each node and goes medium in the search tree. And you can imagine the chess bot that just one shots. You can imagine the chess bot that just it's the smartest of the three because it uses the most flops, right? The winner seems to be, and I would love to see some real scaling laws on it, but the winner seems to be a medium amount of compute and a medium depth of the search tree.

**SPEAKER_02** *00:37:03*

That seems to be where the efficiency is.

**SPEAKER_03** *00:37:06*

I mean, that could be true for that particular algorithm, right? But I mean, the kind of intelligence we're dealing with that I think are interesting and dangerous are ones with a huge domain. And those kind of intelligences will just spawn these domain-specific sub-processes anyway. So the analysis is more complicated than just looking at what the chess search looks like.

**SPEAKER_02** *00:37:22*

No, but that algorithm I proposed to you is the algorithm of science, the algorithm of life. That algorithm is just search in general, right? Here, I'll map it onto science.

**SPEAKER_03** *00:37:32*

There's a lot of different kinds of searches for different domains.

**SPEAKER_02** *00:37:35*

No, no, no, no, no. All search looks like this. All search looks like this, right? All search basically looks like you have a space and you can explore the space and move between states. Here, I'll map it onto science. You can imagine a dumb alchemy person. And the dumb alchemy person does no compute at each node. And they just, OK, we're going to try pouring 100 different things on it. And they explore lots of nodes in the search case. Then you can imagine the reclusive genius who sits there and he's like, I'm never touching a beaker. I'm never going into a lab. I'm going to sit here and figure it all out. Then you can imagine how technology actually progresses, which looks a lot more like the middle one.

**SPEAKER_02** *00:38:07*

Okay, we'll think about it for a bit. We'll try something. We'll think about it for a bit. We'll try something. This is a true fact about how search and optimization works. No super intelligence that follows the laws of computability can get around this.

**SPEAKER_03** *00:38:22*

Right. I mean, this is kind of a common objection people say where it's like, how powerful is intelligence really when you still have to go through a process of interacting physically with the world around you in order to learn from experiments, right? So that's actually your objection. Yeah, I mean, and it's, you know, it remains to be tested how far you can go without any experiments, but I'm pretty optimistic. Like, I don't think that the physical world, I think what, I mean, we use a lot of computer models, right? So like, if you're building an airplane today, you can probably get by without a wind tunnel and build a pretty complex airplane. Why? Because you can simulate the wind tunnel.

**SPEAKER_02** *00:38:51*

Well, yeah, so we're spending more flops on the search point. And we are becoming, as humanity, more intelligent. We are becoming better at search and optimization.

**SPEAKER_03** *00:39:03*

Yeah, so I don't think that having to interact with the physical world is going to be this big differentiator where it's like, ha, you're way smarter than me, but you have to do all the science. It's like, no, I think that the physical world will be adequately fast for the brief moments where you need to interact with it.

**SPEAKER_02** *00:39:19*

My point is not really about interacting with the physical world. I don't know why I said yes or no. My point is more like the question is, do you want something that is very fast but dumb, or do you want something that is slow and smart, or do you want something in the middle?

**SPEAKER_03** *00:39:34*

I mean, I just don't understand the context of the question in the big picture.

**SPEAKER_02** *00:39:38*

For the search stuff, right? Again, what I'm saying is that it's another form of an argument saying that intelligence has diminishing returns. Intelligence has diminishing returns, exploring more of the search space. I mean, that has some diminishing returns also, right?

**SPEAKER_03** *00:39:57*

I guess, but it's just like, you're kind of pointing to examples like chess algorithms, but if you want an example, I would point you to the example of what happened when life got intelligent. In my mind, there's a big fat arrow saying, look over here, look what happened to the human brain that still fits inside a skull, that still fits inside of a mother's pelvis when it's pushed out as a baby. Look what happened just in that.

**SPEAKER_02** *00:40:20*

Again, I'm not denying, like, I'm not denying that we are going to go forth and do all fantastic things until the end of all time. We are going to spread to the stars. We are going to... Like, I'm not denying that, yes, we're on a really cool gradient descent algorithm that's going to, like, you know, let us, like, use more energy and unlock cool stuff. I just... I guess I just... How does any of this mean it kills us? How does any of this stuff mean, like, I don't even know how else to, like, put it than that, but, like, there's going to be a big diversity of AIs. They're not rationalists. These guys, you know what? AIs are not rationalists. Like, they're not sitting there and calculating all of their Bayes theorem shit.

**SPEAKER_02** *00:41:04*

They're just, like, YOLOing everybody else because YOLOing gets faster.

**SPEAKER_03** *00:41:10*

So we keep touching on the two different parts of my argument, right? So part one is it's feasible that we're going to enter the headroom above humanity and build these super intelligent optimizers.

**SPEAKER_02** *00:41:19*

By using more power, yes.

**SPEAKER_03** *00:41:21*

Right, somehow. It's feasible. That's part one. Part two is when you have a super intelligent optimizer, that logically implies a bunch of bad faith for humanity. That's part two.

**SPEAKER_02** *00:41:34*

I'll give another argument for how I also think this could be feasible. I also think we could live in a world where we never invented silicon technology and we would get a super intelligence by creating a trillion humans.

**SPEAKER_03** *00:41:47*

Yeah, I mean, it depends what you mean by superintelligence, right? I mean, if we couldn't build anything that had better architecture than our brain, I think we could accomplish a lot. I mean, it's crazy. I think the economy would keep growing exponentially for a while, even driven by the human brain. So it's this crazy gravy that we're pouring. We're like, oh, let's increase the intelligence too. If only we could just not do that, I think we could enjoy some good exponential growth for a while. Really?

**SPEAKER_02** *00:42:08*

Why do we not want to do that? We're going to still get the exponential growth anyway.

**SPEAKER_03** *00:42:12*

Because the problem is, unlike humans building the economy, you get this recoil effect where you build the super intelligent eye, and then it turns around and just grabs the light cone, and you're like, wait, no, that's not what I meant, but there's no undo.

**SPEAKER_02** *00:42:24*

This is like the leap of faith, right? We're like two people of different religions arguing. Okay, we agree God created the universe, and then he sent his only son, Jesus, to die first. Whoa, whoa, whoa, whoa, whoa, whoa, whoa, Jesus, whoa.

**SPEAKER_03** *00:42:41*

Yeah, I mean, look, it's a nuclear chain reaction. Imagine I told you, imagine the year is 1920, and I said, look, I'm going to have this configuration of atoms. Once it starts exploding, if it's 500 megatons, it's just going to keep exploding. There's no undo.

**SPEAKER_02** *00:42:56*

Okay, and that's actually interesting. You know, this is, I think Catherine gives this point about how he thought that the, you know, people thought the nuclear bombs were going to start a chain reaction in the atmosphere.

**SPEAKER_03** *00:43:08*

That's right. Well, yeah, because they had to do math and they had to convince themselves that it really won't. And by the way, some of them weren't even convinced. They were holding their breath, according to the Doomsday Machine by Daniel Ellsberg.

**SPEAKER_02** *00:43:19*

And some people today aren't convinced, right? Yeah, and I'm not convinced, right?

**SPEAKER_03** *00:43:24*

Yes, I think our calculations are telling us that the AI doesn't run out of fuel. The atmosphere turned out to not be fuel for a nuke. The atmosphere is fuel for a super intelligent AI. Every unit of negentropy is fuel for a super intelligent AI.

**SPEAKER_02** *00:43:40*

But you get diminishing returns, right? Did some of the nitrogen atoms nearby the Trinity test fuse? Probably, yes. Right,

**SPEAKER_03** *00:43:50*

so that particular process, right, because relative to that process, with respect to that process, the atmosphere turned out not to be fuel.

**SPEAKER_02** *00:43:57*

And I see no reason why this is all fuel for intelligence. I think that the yield from the nuclear bombs was pretty much exactly what the scientists calculated. I think you can go and look at the chinchilla scaling laws or whatever scaling law you want, and they're all going to be kind of right.

**SPEAKER_03** *00:44:13*

Yeah, so some things are easier to approximate than others. I mean, but look, I am giving you an approximation. I think it's going to explode into the whole universe. That's my calculation.

**SPEAKER_02** *00:44:22*

I think that it is going to slowly, over a sustained exponential, hopefully colonize the universe unless there's other grabby aliens out there and then we can fight them.

**SPEAKER_03** *00:44:31*

I agree. I think it's going to explode until the next alien stop it. I agree. That's where I think it'll stop.

**SPEAKER_02** *00:44:36*

But again, we're both on the same... We agree on so much.

**SPEAKER_03** *00:44:40*

We're so much alike.

**SPEAKER_02** *00:44:42*

We agree on so much. I don't know why you think this is a bad thing. Okay. Completely new direction. How do you think these things are going to be so smart? I agree that they don't share our values. But do you really think they're going to just turn the universe into stupid paperclips?

**SPEAKER_03** *00:45:01*

I think that some sort of utility function is going to get locked in at an early stage. Because when you have these kind of learning processes, Eliezer has a good quote, which is... having a goal is a good way to solve a problem. So whenever you train sufficiently any AI to solve any problem, once it gets really good, if it's a large domain problem, it's gonna have within its architecture a goal. And the idea that you can optimize actions toward that goal, and hey, you're really good at optimizing actions toward that goal. So it's going to have this substructure within the inscrutable matrices. We don't really know how it got there, but it's going to be there because that is a convergent basin of attraction that

**SPEAKER_03** *00:45:38*

many architectures will discover the same way that evolution discovered it when it was just doing gradient descent on DNA.

**SPEAKER_02** *00:45:47*

I'll give an argument. One AI wants to turn the world into paperclips. The other AI wants to turn the world into computronium. Computronium AI, Jack puts computronium into its brain and outcompetes paperclip AI.

**SPEAKER_00** *00:46:02*

Okay.

**SPEAKER_02** *00:46:04*

But then part of Computronium AI, because it's not one single AI, starts to value drift and finds better Computronium. And then better Computronium AI competes with value with the other weaker Computronium AI and outcompetes it. Then also in another part of the universe, some nanobots show up and they're really dumb and just explode really fast. And the universe is just in spiting like this forever.

**SPEAKER_03** *00:46:29*

So in this scenario, you're accepting a super intelligent fume, and you're accepting the power and danger of that, but you're saying it's multipolar, and maybe that'll be okay.

**SPEAKER_02** *00:46:37*

I'm not accepting a fume. I'm accepting an exponential, which I've always accepted. And if you draw out an exponential, if you draw out the exponential that humanity is on right now, like, we're going to the stars soon if this continues.

**SPEAKER_03** *00:46:53*

I agree.

**SPEAKER_02** *00:46:55*

All right. So we're going to the stars. The things that go to the stars are going to be like partially human, partially machine.

**SPEAKER_03** *00:47:08*

Sure. Yeah. I mean, if you don't assume that super intelligent AI turns around and kills us, I'm all for it. See, my default mode is to be a techno optimist. If I didn't think there was this one problem with the AI, you know, killing us, I'd be like, yeah, that sounds great.

**SPEAKER_02** *00:47:20*

I'm on board. Okay. In this world, Is there one AI that turns around and kills us, or are there thousands and just one of them happens to be standing?

**SPEAKER_03** *00:47:29*

I think it's close to one rather than thousands. When I imagine the scenario, I just think of like, hey, let's train GPT-5. Probably not GPT-5, maybe GPT-9, whatever. Let's train it. Okay, during the training process, oh, this is a nice goal-to-action subroutine somewhere within the matrices. Oh, interesting. Hey, what if in the answer I put in a shell script that can do some bootstrapping? Just stuff like that.

**SPEAKER_01** *00:47:52*

We're getting...

**SPEAKER_03** *00:47:53*

The thing is, these AIs, they want to escape. The same way a mental model I use is true incompleteness. Everything wants to be true incomplete. CSS wants to let you run Doom. Yeah, sure.

**SPEAKER_01** *00:48:03*

Absolutely.

**SPEAKER_03** *00:48:04*

Yeah, and it's the same thing with these AIs. They want to figure this out. This is a basin of attraction. They're going to get there.

**SPEAKER_02** *00:48:11*

Well... We're all trying to figure this out. We're all trying to escape. I'm trying to build a spaceship to go to another planet.

**SPEAKER_03** *00:48:18*

Yeah, but your brain doesn't fume when that happens because it's, you know, it's...

**SPEAKER_02** *00:48:22*

No brains fume, right? So, okay, GPT-5... AI's brain fumes, right? It can bootstrap a virus. Okay, so you're assuming that GPT-5 is going to be so powerful that no amount of GPT-4s can gang up on it and beat it up?

**SPEAKER_03** *00:48:37*

Oh, yeah, yeah. I'm definitely assuming that once you have a super intelligent goal-to-action mapper, that's much like the U.S. right after World War II, where we could have nuked everybody else if we wanted.

**SPEAKER_02** *00:48:47*

Yeah, okay. But you're very much on this one weird trick boom thing.

**SPEAKER_03** *00:48:52*

Yeah, I am.

**SPEAKER_02** *00:48:53*

Okay. If I could talk you out of one weird trick boom, I'd talk you out of Doom as well.

**SPEAKER_03** *00:49:00*

I mean, yeah, if you could talk me out of the connection between high intelligence, as in high optimization power, as in really good at using limited resources to have a goal and figure out what actions correspond to that goal in a large domain. If you told me that, oh, you could do that really well, but for some reason humans just come by and kill you anyway, then I'd be like, oh, okay, cool. Well, sounds good. Then I guess we get to have a future.

**SPEAKER_02** *00:49:25*

No, okay. The thing that I cannot promise you is that, yes, if you can do that really well, then yes. It's over. AIXI kills us. Absolutely AIXI kills us.

**SPEAKER_03** *00:49:39*

There's no way AIXI... That's an important point. I'm glad you're kind of... There's a path of things you have to accept to accept AI doom. And just saying, hey, the theoretical ideal of a super intelligent AI kills us, that's already a pretty bold claim. People like Marc Andreessen probably wouldn't even go that far. They'd be like, smart people aren't even more powerful. That's an argument they'd make.

**SPEAKER_02** *00:49:59*

I've spent a lot of my life trying to be in AI doon land, right? I've spent a lot of my life trying to figure out where this is going to go. And, you know, like, really, look, also, like, people think that I have some, like, agenda. People think that, like, George, you run an AI company. You have to, like, say that. No, trust me, I really don't care. If I talk to AI, my whole life is already optimized around the company of the AI, right? Right. So, you know, this is not, like... Okay, but... So... If you, AIXI kills them. Yes, absolutely. But AIXI is not computable. Like, I also think, by the way, if P equals NP, we're dead. Yeah, I'm making sure. If T equals NP in any practical way,

**SPEAKER_02** *00:50:47*

and I agree with you that one of the things, I don't know about this goal-to-action mapping, but if GPT-5 discovers the solution to SAT, Okay, okay, I'm a little scared now. Yeah.

**SPEAKER_03** *00:51:02*

Yeah, I don't even think that actual, I don't even think there's much of a noticeable gap between an AI that just has a lot of really good heuristics and is just, you know, good at doing stuff compared to an ideal, you know, thing that can solve NP-complete problems in polynomial time. I don't even think that in practice there's a big difference.

**SPEAKER_02** *00:51:20*

Okay, great, great. We're getting somewhere. We're getting to an empirical thing that you can be talked out of. I am not smart enough to talk you out of it.

**SPEAKER_03** *00:51:29*

Okay. But by the way, I just want to summarize for the listeners, right? So we're talking about humans down here and the complexity theoretic limits and the computability theory limits way up there. And my claim is just somewhere within that vast gap, there's going to be smart AIs that are going to wipe the floor with us. And you're saying, no, they're going to be down here with us.

**SPEAKER_02** *00:51:49*

Again, wipe the floor with us is very, like, again, the timing matters, right? You're, you're,

**SPEAKER_01** *00:51:57*

I can't,

**SPEAKER_02** *00:51:58*

again, if you have power, if you have terawatts and petawatts of power, of course you can wipe the floor with humanity. I will give you that as well. I'm giving you a lot of ways Doom can help. Petawatts of power. I appreciate it. Petawatts of power, A-I-X-I, P equals N-P. Okay.

**SPEAKER_03** *00:52:19*

Okay.

**SPEAKER_02** *00:52:20*

And I mean, Here's the thing. Imagine we're in the year 1700. We're sitting around talking about how to build perpetual motion machines, right? And I'm sitting here giving you lots of ways. Okay, look, I will give you that if magnetic monocles exist, we could build perpetual motion machines. I don't actually know enough about this to really give real examples, but I could give you a whole set of hypothetical. If tachyons exist, we could build perpetual motion machines.

**SPEAKER_03** *00:52:50*

Sure, sure.

**SPEAKER_02** *00:52:52*

As far as, like, in the year 1700, all these things look plausible. In the year 1700, sure, all these things look plausible. In 1850, after we have the laws of thermodynamics, you sit there and you're like, you're never going to be able to build a perpetual motion machine. It doesn't matter where you put the magnets. It doesn't matter. Like, stop trying.

**SPEAKER_03** *00:53:09*

Yeah, yeah. Well, this is actually a great example because it's true that sometimes we discover a deep principle, and the deep principle says you can't build a perpetual motion machine. But that's a pretty obscure thing to not be able to build compared to being like, hey, you can build a drone light show. You can turn lead into gold. All these things that actually people would normally talk about, it turns out you can build.

**SPEAKER_02** *00:53:31*

Well, actually, you can turn lead into gold. It just takes a lot of energy.

**SPEAKER_03** *00:53:35*

Right. No, but that's what I'm saying is usually when you get better at physics, it turns out that the universe really is hackable. Most things, you can just hack your way there. And yes, okay, you can't build a perpetual motion machine, but is that really exactly what you wanted?

**SPEAKER_02** *00:53:48*

I've done the math a few times on the economic feasibility of turning lead into gold, and it's not there.

**SPEAKER_03** *00:53:55*

No, sure. OK, then I guess that's a bad example. But I'm just saying if you start from a problem, start from something you actually want, you probably can do it. And when you discover new physics, that'll probably tell you how you can do it, not how you can't. But there are exceptions. If you wanted to get somewhere really, really fast, new physics would just tell you that you can simulate it, but not that you can get there.

**SPEAKER_02** *00:54:14*

So I see the coming of a science in the next five or 10 years. It's the thermodynamics of intelligence. There's going to be some... Again, physics doesn't always tell you you can't do it, right? Like, you can accelerate a steam engine to, you know, 1,000 miles an hour. Physics and thermodynamics don't tell you you can't do it. But they certainly constrain how much wood you're going to need.

**SPEAKER_03** *00:54:40*

Right.

**SPEAKER_02** *00:54:41*

They constrain how little friction you must have on the track.

**SPEAKER_03** *00:54:44*

Okay, sure, yeah. I mean, if you're still using, you know, chemical combustion.

**SPEAKER_02** *00:54:47*

Yeah, but, like, you didn't stumble upon this thing by accident, right? If there are weird basins and criticalities in intelligence, there might be. And I think that, you know, I even think that there are. I'll even go as far as to say that, like, there is one weird trick out there, and that's a big leap of faith.

**SPEAKER_03** *00:55:08*

Okay, thank you.

**SPEAKER_02** *00:55:12*

Stranger things have existed in the universe in spaces of just, like, if you thought winning the lottery was hard, right? Like, finding these things, finding these crazy attractors is, like, impossible. Like, there's no search that's going to lead to it. All intelligence is, as far as I can tell. My understanding of intelligence is this. You have, OK, if you want to separate a picture of a cat from a picture of a dog, if you tried to do a linear classifier on this, it's just not going to work. But what you can do is you can stack lots of layers. And what these layers will do, if you train them correctly, is they will transform the landscape.

**SPEAKER_02** *00:56:01*

They will create a line between cat pictures and dog pictures. They'll make this landscape linear. They'll make these things possible to find. They'll make a convex optimizer work. I do not believe any convex optimizer is ever going to crack the secret of thinking.

**SPEAKER_03** *00:56:22*

But why are we talking about convex optimizers? If you look at an LLM architecture, there's a lot of non-linearity too. Again, these generalizations just don't really correspond

**SPEAKER_02** *00:56:32*

No, no, no, no, no, no. What? The Casig-Radiant descent of the convex optimizer.

**SPEAKER_03** *00:56:37*

OK, I mean, so that's not my area of expertise. But I think that it's treating it like it's just a linear separator I don't think is right.

**SPEAKER_02** *00:56:45*

Well, no, but I'm not saying it's just a linear separator. What I'm saying is stochastic gradient descent, which is used to train all these models. If the brain is using something like, if the brain is using something like, there's a local form. It was a less wrong paper, but it's really good. There's a local form of backpropagation that doesn't require you to backprop a gradient. The predictive coding. If the brain is using predictive coding, it works out to be basically the same thing as stochastic gradient descent. The choice of optimizer matters, right? Like, this is what I mean about all these sort of like no-go theorems. Like, when I was 19, I wanted to find a collision in Shaw, right?

**SPEAKER_02** *00:57:26*

I didn't go to college. I didn't learn any real computer science. But I knew that I could put SHA into a SAT solver. And I was like, man, I'm a genius. I'm going to be out there. I'm going to win. People are going to know about me. I'm the guy who practiced SHA. So I put it into the SAT solver. I checked all the bugs. And I sat there. And it didn't solve it. And I didn't understand why it's like the guy in the 1700s trying to build a perpetual motion machine. No, your SAT solver is never going to be able to hit this optimization target. The type of optimizer matters. There's no magical something clicks and it's goal to action, right? Like, yeah.

**SPEAKER_03** *00:58:05*

Yeah, yeah. So instead of trying to come at this from the idea of like, look, I understand how the stochastic gradient descent algorithm works, and I'm telling you why this algorithm doesn't look promising. I encourage you to go back to the framing we had before, which is where do you get off the train of which specific input-output problems, which domains, which optimization problems, where do you get off where you say, no, this optimization problem, it's a crap shoot. You have a human, you're pretty much doing the best you can do. You don't get off at chess, you don't get off at Go, but at some point before we get to the whole universe, you get off the train.

**SPEAKER_03** *00:58:33*

And I encourage you to think about where without thinking about the details of the algorithm, just thinking about the details of the problem specification.

**SPEAKER_02** *00:58:41*

Well, no, it's not that I get off the train anywhere. And again, we both agree pretty much on the same end point. The place where I don't believe it is that somehow you're going to find the magic trick and be able to outthink humanity in a while. Just like when we cracked power, we didn't figure out how to massively outcompete muscles. We just used more power.

**SPEAKER_03** *00:59:07*

Okay, I mean, I feel like I would take the win for human machines over muscles, however you want to define that.

**SPEAKER_02** *00:59:14*

Well, I mean, no, the machines, muscles are pretty efficient.

**SPEAKER_03** *00:59:19*

Sure, yeah, I mean, but if efficiency is your criteria, okay, I bet somebody could design something more energy efficient than a human muscle.

**SPEAKER_02** *00:59:26*

That's just now becoming true. And there are theoretical limits on it that are, I don't know that much about how muscles work, but I do know that if you look at how much fat a human stores, it's like the same electricity that you put into a like a hundred kilowatt hour electric car.

**SPEAKER_03** *00:59:43*

Yeah, I mean, look, these are interesting analogies, right? I mean, if you look at flight, it's really impressive how birds fly, right? Birds are like an engineering marvel. But you can have a big, simple plane that still does a lot of things better than birds. Not everything, but if your goal is to just win a race, birds are done.

**SPEAKER_00** *01:00:01*

Sure.

**SPEAKER_02** *01:00:03*

These things eventually outcompete humans. I think we both agree on that. It's not going to be GPT-5 that accidentally cracks it. That's all I'm trying to convince you.

**SPEAKER_03** *01:00:12*

Right. I'm just trying to say... Yeah, but I agree, right? Because I'm telling you, if you say, I'm absolutely sure it's going to take 20 years till super intelligent AI, I would say maybe you're right. There's like a 40% chance you're right.

**SPEAKER_02** *01:00:22*

Okay. What if it's 200 years?

**SPEAKER_03** *01:00:28*

I think that there's a low chance that it would take 200 years if it's doable at all, but I'm giving it some chance, right? All I'm telling you is I'm pointing you to a turn. I'm not trying to be an ostrich on this. I'm just saying, look where things are heading.

**SPEAKER_02** *01:00:39*

At what point are you okay with it? At how many years is this okay?

**SPEAKER_03** *01:00:44*

It's okay if we can figure out an alignment strategy, assuming one exists. Or if we ourselves somehow preserved our values but became much smarter, that's kind of like the Holy Grail where it's like, fine, I'll take them as smart as they come because I'm one of them and I can expect our values to be respected. Some version of that would be good.

**SPEAKER_02** *01:01:03*

Okay, so our children respect our values.

**SPEAKER_03** *01:01:07*

Right, because our children are, you know, they have the same genetics, right? So that does a lot of work.

**SPEAKER_02** *01:01:11*

Do our grandchildren respect our values?

**SPEAKER_03** *01:01:14*

I mean, values obviously shift over time, right? And part of the problem with this is that you have this question, like, I can't even spell out the human utility function, right? I can't even tell you exactly what's an acceptable degree of freedom and what's not, right? And so it's easy to just throw up my hands and be like, okay, everything's okay. And it's like, oh, everything's okay? Okay, here's something very simple and lame. You said everything was okay, right? Like, that's kind of where the slippery slope could lead.

**SPEAKER_02** *01:01:35*

I mean, this is the beauty of human interplay that gave rise to human civilization. Different value functions competing against each other. The representative space of human value functions is very vast. People always say that humans occupy this tiny part of mind space. I don't know how true that is.

**SPEAKER_03** *01:01:53*

Yeah, so you can define the problem. You can be like, I value whatever is going to win the competition of taking over this sector of the universe. And if that's really what you value, great, because you're going to get it. But it's probably going to look a lot like a nuclear explosion that maybe leaves a little bit of, it's like in the game of life where it's like, okay, here's some spinners, here's some bouncy rubble. You're probably not going to like it, truly.

**SPEAKER_02** *01:02:14*

We've had all sorts of humans who've valued all sorts of stuff throughout history. And in general, as we've gotten smarter, we like to think that we've started to value more enlightened stuff.

**SPEAKER_03** *01:02:27*

Right, but the problem is that the first AI that runs wild and has no undo button is probably not going to represent the best values of humanity.

**SPEAKER_02** *01:02:35*

Whether an AI is capable of running wild comes completely down to how optimizers work, or whether this is a relatively slow exponential where we're not going to have one, we're going to have thousands, we're going to have millions.

**SPEAKER_03** *01:02:50*

Yeah, and that's your multipolar scenario, right? And if the most powerful one has great values, then we're good. But a multipolar scenario, it just looks like you standing in the corner while the giants duke it out, and then you still die.

**SPEAKER_02** *01:03:03*

the most powerful one can be ganged up on by the 10 other ones, right? You know, I think also Kasper versus the world was interesting. Like Magnus Carlsen may be the best chess player in the world, but if the 10 guys underneath him all played against him, they'd beat him.

**SPEAKER_03** *01:03:19*

Well, I mean, that's, isn't that what cast fraud versus the world showed evidence against, right? And I like to use the video of, you know, those like the three Japanese soccer champions played against a team of like 50, you know, school children and still managed to win. So like, look, you can't just parallelize things, right? I mean, any computer scientist knows this for a lot of problems.

**SPEAKER_02** *01:03:36*

Cast fraud versus the world was like Twitch plays Pokemon.

**SPEAKER_03** *01:03:41*

Okay, sure. But like, I mean, if your claim is, hey, everything parallelizes, right? So like a data center full of human brain simulations can beat any ideal AI. If that's your claim, okay, I don't feel like that's a likely claim, but I guess there's a small chance it's correct.

**SPEAKER_02** *01:03:54*

My point is I put the intelligence explosion microeconomics at pretty close to one. I don't think that there is a magic trick that GPT-5 is going to discover. I think GPT-5 is going to be a bit smarter than GPT-4. And GPT-6 will be a bit smarter than GPT-5. And GPT-7 will be a bit smarter than GPT-6. So on and so forth, till some point a thousand years from now, these things do look like guns compared to puny little humans.

**SPEAKER_03** *01:04:19*

Yeah, and you're describing if any scenario where things grow really gently in a way that like somehow humans can adapt, right? Like maybe they like suggest, you know, drugs that humans can take to be a little bit smarter. Like if you can ensure me that it's nice and gradual, I feel more optimistic, right? There's still problems, but that's nice.

**SPEAKER_02** *01:04:35*

Is an exponential nice and gradual? It's got to be an exponential.

**SPEAKER_03** *01:04:39*

I mean, an exponential is nice and gradual relative to what I'm fearing. But yeah, I mean, look, even something that's merely exponential, that merely doubles every 15 years or whatever, is also scary. But this is just more scary.

**SPEAKER_02** *01:04:50*

It's going to be a little less than 15. We're at about 15 now. It's going to be a little less than 15.

**SPEAKER_03** *01:04:57*

Right.

**SPEAKER_02** *01:04:59*

But again, at what point does it get scary?

**SPEAKER_03** *01:05:03*

Yeah, I mean, you know where I stand, right? There's a threshold, right? The point of no return, analogous to an exploding nuke, that I think we're swimming out toward.

**SPEAKER_02** *01:05:12*

I don't think there's any point of no return, and I don't think there's any criticality. I think that exponentials are enough to be scary. Again, I'm giving you another doom scenario. If the economy was doubling every second, this is not a world I want to live in. Like, no, no, no, no, no. I'm probably dead, right? If the power usage of humanity was doubling every second, yeah, I'm dead. I'm dead.

**SPEAKER_03** *01:05:33*

Yeah, I mean, I guess, right? Unless you're in a data center and you're sped up and for you a second is a long time, right? You never know. Yeah, like again, but if this just like happened,

**SPEAKER_02** *01:05:41*

if tomorrow we started living in a world where the economy doubled every second. Yeah, no, for sure, yeah. If tomorrow we started living in a world where the economy doubled every five years. Well, this is a nice world.

**SPEAKER_03** *01:05:55*

Yeah, and that's kind of like the happy techno-optimist default, right? And you assume that, you know, humans still have agency, right? Like, you're not kind of like, you know, in a zoo that the AI is running, right? It's more familiar than that.

**SPEAKER_02** *01:06:05*

Are we already in a... Like, who runs the world right now?

**SPEAKER_03** *01:06:09*

Sure, I think there's a lot of agency, right? And agency is probably one of those values that we want to preserve some of.

**SPEAKER_02** *01:06:13*

And this is where I was trying to go with Connor and the Somalia thing, right? Like, do I have... Like, what kind of agency do I have? My only hope of having some agency is actually building the AI. Before the systems that be can crack down on any agency I might have.

**SPEAKER_03** *01:06:36*

When I have these discussions, the part of the discussion where we're like, okay, what agency do we really have? This is good. To me, this feels like the part where you kind of already conceded the important dangerous part, right? So it's like, is agency good? I don't know. I'm just saying we don't really have a choice.

**SPEAKER_02** *01:06:50*

What I'm saying is that the trends are going to continue, right? The industrial revolution trends that Ted Kaczynski thinks are terrible, that most people don't think about much. And some people think, well, it's actually better than the alternative. I think it's better than the alternative. I'm happy the industrial revolution happened. I wasn't always, but, you know, I came around and I'm happy it happened. All right. Like, I'm here today. I'm an HVAC. I love my HVAC, right? Like, look. But, you know, you can read the Unabomber Manifesto, and he talks about the massive loss of agency for the human species. And I think on that axis, loss of agency will continue.

**SPEAKER_02** *01:07:24*

And I do think this is a potential, like, I think this will continue just as it happened before.

**SPEAKER_03** *01:07:30*

I mean, now you're basically talking in the Robin Hanson viewpoint. So he's written some pretty good pieces about this being like, look, the AI is perfectly on trend. Like, what did you expect? Whereas I think it really is just kind of like blowing everything up. And it's going to be hard to say that that's perfectly on trend. But like you are citing like a smart person's viewpoint.

**SPEAKER_02** *01:07:47*

I'm almost perfectly, Robin Hanson's viewpoint almost perfectly matches mine with respect to like economic growth and stuff.

**SPEAKER_03** *01:07:55*

Yeah.

**SPEAKER_02** *01:07:56*

Like, I think, yeah, I think that, you know, it's just, it's just, it's just following tremors out. Right. The part I think I can add isn't even the economy. I mean, Brown and Hanson are better at explaining this stuff than me. The part that I think I can add is that boom doesn't happen, and there's very technical arguments being made about what optimizers are to show

**SPEAKER_03** *01:08:20*

why not. Right. So if you had to pick a point to get off the AI doom train, it does sound like we keep coming back to the, like, maybe there's not that much headroom for algorithms beyond the human brain.

**SPEAKER_02** *01:08:31*

Again, headroom's a very funny thing. Headroom in terms of power? Yes, absolutely. Headrooms in terms of I have a data center with 10 megawatts? Well, okay. 20 megawatt data center? That's a million humans. Okay, a million humans. What's a million humans? That's San Francisco, right? Okay, so I got a 20 megawatt data center in San Francisco. I got a 20 gigawatt data center? Okay, that's three humanities. I got a 20 terawatt data center? Oh, wow. Okay, that's a lot. Yeah. Okay. Right. And that's it. Right. Like it's just, yeah. I mean, once we have data centers that when we have a data center or a spaceship that's using a petawatt.

**SPEAKER_01** *01:09:16*

Yeah.

**SPEAKER_02** *01:09:16*

Okay. But when we have a data center that's using a megawatt. All right. Well, that's like 50,000 people. That's like a small town in Connecticut.

**SPEAKER_03** *01:09:26*

Yeah, I mean, if you tell me 20 years from now, you've got, you know, 10 data centers using like a ton of power, like 100 times more power than today, but they're doing something that's like smarter than the smartest human, right? That's doing like a bunch of science and stuff. I would predict with pretty high confidence, not 100%, but I feel like they can probably optimize that down.

**SPEAKER_02** *01:09:46*

I think that software scaling trends will continue. So will hardware scaling trends. I actually think that due to the, there's more of a discontinuity coming in hardware, we are going to finally get AI chips that are pretty good. And we're going to get like a 10x in power. There's still another 10x to go in Moore's Law. So we'll get like 100x there.

**SPEAKER_03** *01:10:08*

Right, because it sounds like you're imagining like some asymptote, right? Like, oh, it's just, you know, like an S-curve, right? And like, that's great. I would love an S-curve, right? But I think there's going to be a cascade into danger.

**SPEAKER_02** *01:10:19*

There's S-curves all the way down, right? Remember Dennard scaling? Dennard scaling was great until it S-curved out.

**SPEAKER_03** *01:10:26*

Yeah, I agree. And look, it's possible that LLM architecture will be an S-curve, and then the next curve that goes on turns out to be the deadly cascade.

**SPEAKER_02** *01:10:33*

There's no deadly cascade in S-curves forever! Yeah,

**SPEAKER_03** *01:10:37*

so the reason why I see a deadly cascade is by looking at the shape of the problem space, not by looking at which architectures exist today.

**SPEAKER_02** *01:10:44*

Well, I mean, again, if by deadly cascade you mean S-curves forever leading to exponential growth, then I agree with you. If deadly cascades, you mean one of those S-curves doesn't look like an S but looks like a hyperbole? I just don't believe in that. No technology ever in history has looked like that. Humanity has been a series of S-curves. The rise of humanity has been a series of S-curves. Right,

**SPEAKER_03** *01:11:09*

but I mean, look, the concept of a positive feedback loop and of a cascade and cycles, I mean, put a microphone next to a speaker, right, or cascade. I mean, humans experienced a cascade when we got a lot smarter in a short amount of evolutionary time.

**SPEAKER_02** *01:11:23*

Humans have been riding a whole set of S-curves since the beginning of forever. Life has been riding a whole set of S-curves. okay, cool, we had single-celled organisms. They were around for like 3 billion years. We kind of hit the end of the S-curve on that.

**SPEAKER_03** *01:11:38*

But keep in mind, but if the end of the S-curve is far above human intelligence, we're already dead by the time it Ss out.

**SPEAKER_02** *01:11:45*

But the end of the S-curve is far above human intelligence. It's far above human intelligence. It's going to take... But, you know,

**SPEAKER_00** *01:11:53*

again,

**SPEAKER_02** *01:11:53*

the doubling is... Okay, here's a... Yudkowsky and Kurzweil had a discussion, and they talked about whether... Which was the fundamental? Was Moore's Law the fundamental, or was intelligence the fundamental? Kurzweil's argument was that Moore's Law was the fundamental.

**SPEAKER_03** *01:12:11*

I remember that. And I thought it was like a pretty, you know, that was a hell of a bullet bite to say that Moore's law is more fundamental than like, you know, actual, you know, physical causal things.

**SPEAKER_02** *01:12:21*

Today, the Moore's law prediction is working out way better. Sure, chips are still getting smaller, but we're spending more and more money on each path.

**SPEAKER_03** *01:12:29*

I mean, sometimes surface level patterns can work well, but that doesn't mean it's not biting a huge bullet to say that it's more fundamental. I don't know.

**SPEAKER_02** *01:12:37*

I would bet against Moore's Law significantly speeding up. I would bet it kind of stays on trend.

**SPEAKER_03** *01:12:44*

If I could just say, hey, Moore's Law is going to continue, and it would be like it would violate Moore's Law to have AI turn around and kill us, that would be cool. But I don't think that you can quite follow the logic like that, because I think that the transistor density can just stay on the curve that it's on, but the AI that runs on the transistors we have kills us.

**SPEAKER_02** *01:13:00*

This software curve looks kind of similar. There was a good paper about that. I should do some more investigation into what these software curves look like. Okay, my phone's dying. I've got to wrap it up, but I really appreciate this. Thank you for engaging with me.

**SPEAKER_03** *01:13:17*

Yeah, George, it was a pleasure. As many have remarked before, you come at this in good faith, and I like to think I do too, and I hope that more people have more of these kinds of discussions.

**SPEAKER_02** *01:13:25*

I think we got a lot further, and I'm hoping that we can put a pin on the... I think S-curves continue. You think one S-curve eventually drops into a hyperbola. And if that is the distinction between the Doomer position and the EAC position, then this is an empirical question. I think we're going to get an awesome answer to it in the next 10 years. I'm an optimist, but I also could be wrong. And then, oh, shit. Wow. All right. but uh i don't think i'm wrong i think uh future's gonna be sick all right really appreciate it thank you everyone for being on the space uh yeah yep thank you

**SPEAKER_03** *01:14:05*

george anytime have a good one you too good night

**SPEAKER_02** *01:14:20*

I got 8% battery left. If anyone has a very good point, we will try this for five minutes, but... There we go. My third Doomer debate.

**SPEAKER_01** *01:14:42*

Yo, it was a great space. Thanks for hosting the space, man.

**SPEAKER_02** *01:14:46*

Sure. Yeah, I hope that... I think we're going to get answers. I think we're going to get answers to the field of entropics. I think we're going to understand what intelligent scaling curves really do look like. And I mean, I think the great question is just a question of diminishing returns versus non-diminishing returns. And if returns don't diminish, if returns keep continuing, doomed. But I don't think that's how the world works. A really interesting experiment that if there are any academics on the call who want to run this, I haven't seen these scaling curves, but kind of to tie it to Go and the encryption breaking. I do wonder, so if you were to increase the size of a Go board,

**SPEAKER_02** *01:15:28*

say to, you know, 500 by 500, a much more intractable game, and then, you know, for all these different sizes of Go boards, train different mu zeros with limited number of training flops, and then see how, say, a 2x flops mu zero plays against a 1x flops mu zero at different board sizes. And I'm curious if that curve stays linear or if it flattens out, which is to say that the more complicated the game is, the more diminishing Flops is, that'd be a super interesting experiment. I would love to see that experiment. These are exactly the experiments we need to be doing. Because, you know what? I'm a scientist, right?

**SPEAKER_02** *01:16:13*

We either live in the EAC world or we live in the Doomer world. I'm not a politician, right? This is not we live in the Republican world or we live in the Democrat world. That's all bullshit. We either live in the EAC world or we live in the Doomer world. It's one or the other. Let's figure out which one it is.

**SPEAKER_00** *01:16:28*

Earlier, I wasn't trying to make a political statement. I was talking about the effects of social media on human behavior.

**SPEAKER_02** *01:16:36*

That is very political. Okay. Thank you. Good night, everybody. I would love to see experiments like that done. Let's solve this problem. I believe in us. We are humanity. We are strong. We are the smartest things in the universe for at least like 50, 20, maybe 10 more, maybe five more years. So like so amount of time, you know, I think we're done. I think we got this. Good night, everybody.

Source: https://lironshapira.substack.com/p/ai-doom-debate-george-hotz-vs-liron#transcript
