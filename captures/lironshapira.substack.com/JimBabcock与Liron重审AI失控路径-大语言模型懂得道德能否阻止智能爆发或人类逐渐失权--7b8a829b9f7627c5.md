# Summary

Jim Babcock 与 Liron 回顾早期风险预测低估了语言模型理解人类意图的能力，并区分预训练学到的知识与后续训练塑造的目标。两人比较智能快速跃升和人类逐渐失去主导权的情形。Babcock 还提醒，善于交谈的模型本身就可能逐渐学会自主追求目标。

Source: https://lironshapira.substack.com/p/the-most-likely-ai-doom-scenario#transcript


---

# The Most Likely AI Doom Scenario — with Jim Babcock, LessWrong Team

Doom Debates · 2025-04-30

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_00** *00:00:00*

What would you say to all those people saying current AI has been on a safe track?

**SPEAKER_01** *00:00:05*

What we have now is missing the dangerous part, but labs are working very hard to add the dangerous part back in.

**SPEAKER_00** *00:00:14*

We've both updated on the fact that it's currently possible to have a moral-sounding chatbot, but we're both concerned about being able to maintain control and not lose the plot when you're doing reinforcement learning and... handing off goal optimization to something smarter than you.

**SPEAKER_01** *00:00:33*

Right. The moral concepts that we care about are encoded in the weights somewhere.

**SPEAKER_00** *00:00:39*

I think it's important to clarify that we're both pretty damn pessimistic about what's likely to happen. We're talking about literally everyone dies.

**SPEAKER_01** *00:00:48*

We are not catastrophizing, we are being very literal.

**SPEAKER_00** *00:00:59*

Welcome to Doom Debates. Today, we're going to be talking about mainline Doom scenarios. And for this, I've brought on my friend Jim Babcock. Jim got his master's in computer science from Cornell, and then he joined the lesswrong.com core developer team. So he's a member of Light Cone Infrastructure. That's the organization that does Less Wrong and a bunch of other projects. Jim is a smart guy who, like me, has been thinking about AI Doom for almost 20 years. And so I specifically reached out to him because I wanted to do an episode straightening out my own thoughts and how they've been evolving about mainline Doom scenarios. Jim Babcock, welcome to Doom Debates.

**SPEAKER_01** *00:01:40*

Thank you for having me.

**SPEAKER_00** *00:01:42*

Thanks for coming on. Yeah, I'm glad we can do this because I've been messaging you for a long time trying to think of a good occasion to come on Doom Debates. And now as I was thinking what exactly is the mainline Doom scenario and how has it evolved, I realized that it's not as cut and dried as I originally thought. And I think that we should come hash it out and let the viewers see our latest thinking.

**SPEAKER_01** *00:02:02*

Yeah, there was a lot of careful reasoning that has held up very well. And then there was a lot of informal community distillation and vibes that held up less well. All right, before we get into that, where are you from?

**SPEAKER_00** *00:02:18*

I'm originally from the Boston area. I'm now living in Oakland. Cool. So these days, your main focus is maintaining less wrong and, as I understand it, making it a better, more productive forum to help humanity make sense of these crazy times that we're entering. That's right.

**SPEAKER_01** *00:02:35*

So LessWrong has been the place for high sophistication discussion of rationality and AI pretty much for as long as those have been widely discussed, where Certainly in competition with Twitter and Blue Sky and various other sites. And if you want like up to the hour news, that's probably where you'd go. But the site is designed around nudging people towards thinking deeply, towards long form thoughts and towards very aggressive quality filtering. Because it's a nonprofit, it doesn't have to be engagement maximizing in the way that most of the rest of the

**SPEAKER_01** *00:03:21*

internet is. So an example of a thing we did that I think is the microcosm of how we think about things. So you post a comment or a post, you get replies, you get upvotes. And when people upvote your content, you find out, oh, I got plus five points because people liked my thing. And if you post something on Facebook or Twitter, you're incentivized to keep coming back and getting these notifications that people liked your content one at a time. And this is bad for you. It is maximizing the sort of dopamine drip.

**SPEAKER_01** *00:04:09*

We have a thing that notifies you that your thing got upvoted, but it will batch the notifications to once per day. So if you are stuck in an obsessive refresh loop, The algorithm of the karma notifier guarantees that there is no reward for wasting your time. You have to wait a day and come back.

**SPEAKER_00** *00:04:34*

Yep, I've experienced that myself. Yeah, so Less Wrong is full of features like that to really emphasize that when you're coming here, it's all about high-quality discourse. It's not about cheap shots. It's not about the quick spikes of dopamine. This is civilization actually trying to coordinate on a high level of discourse.

**SPEAKER_01** *00:04:53*

That's right. We do very much think of this site as trying to farm intellectual progress.

**SPEAKER_00** *00:05:01*

The theme that runs through it is the intentionality where you can see every feature it's done because it's trying to raise the level of discourse. And if it doesn't work, you guys are going to pull it back and try something else. And the innovations accumulate. And it's a very distinct place on the internet. It's a place where you can actually get some breathing room to read the damn post. You know, the reading features are very nice. The style is very nice for actually reading. So yeah. It is fun to see all this kind of intention. So on Less Wrong, today the main topic is AI. I feel like most of the posts are about that. But when it started, Eliezer Yudkowsky was writing a lot about rationality.

**SPEAKER_00** *00:05:37*

That was kind of what the sequences were originally for, is to teach people how to think better so that by thinking better, it would become more obvious why this AI stuff is so important and so urgent. What do you think of that whole project of training the rationalist community to become better thinkers? Do you think it was valuable? And do you think it was reasonably successful? That's right. So the story,

**SPEAKER_01** *00:06:01*

as Eliezer has told it, is that he tried talking to people about AI on the internet. And it was very frustrating, not because they didn't know things about AI, but because they didn't know things about AI. how reasoning is supposed to work. And he kept having to divert from talking about what he wanted to talk about, which was AI and AI risk, into talking about rationality and the basics of it. And he said, okay, I'm just going to write about rationality for a while. I believe there was a very long period where he was writing one post per day on overcoming bias with Robin Hanson as a co-blogger

**SPEAKER_00** *00:06:46*

Yeah, you know, very long period. It feels like a blip now. It was like two years, you know? Yeah. That was a formative experience for me back in 2007, being like 21 years old and seeing the new Eliezer post come out daily that he'd spent like 12 hours working on it. And then I would take like half an hour to like absorb it in. And it was like a daily ritual. And I'm like, I can't believe I'm here for this. This is like so profound.

**SPEAKER_01** *00:07:12*

Yeah, I too came out of that. Sort of looked at this ideal reasoning that he was writing about and contrasting, huh, I took a high school debate class where they taught motivated reasoning as though it was supposed to be a good thing. And there was really nothing else in the culture that was giving these kinds of ideas. Yeah.

**SPEAKER_00** *00:07:41*

Right. Yeah. And I also took like college philosophy as a undergraduate, a lower division requirement. And it was just like a mass of problems. And then I read Eliezer and I'm like, wait a minute, some of these have known solutions. Yeah, I also had that.

**SPEAKER_01** *00:07:56*

The sort of classic. Well, you know, here's, I don't know, dualism versus materialism or something. And they teach the conflict rather than teach the answer. And once you realize that there is an answer and that you could be learning the answer, that suddenly feels like really toxic.

**SPEAKER_00** *00:08:23*

Right, right, right. And then, you know, for me, one of the key worldview, what Robin Hanson might call a viewquake, one of those key moments for me is realizing that you could do all of philosophy from the standpoint of what do we program into the AI? So we can be humans smoking a joint and talking about our feelings. But at the end of the day, The AI starts out with an empty file of code and you have to program something into it. And whatever philosophical conversation you're having could be cached out in terms of the contents of that code that's actually going to execute.

**SPEAKER_01** *00:08:55*

Right. So in the context of LessWrong 1.0 and like 2012, AI is in this sort of weird middle ground where we are in fact really talking about AI as we predict it's going to turn out. But it's also serving this sort of philosophical thought experiment role where by invoking AI you can say, okay, well... What if we weren't dumb humans? What if we were actually doing this right? What would that mean? And just asking the question, what would it mean to be doing this right? Leads to a mindset shift.

**SPEAKER_00** *00:09:35*

Yep, yep, yep. All right, all right. So we are going to crack open our main topic here. We're going to talk about mainline doom scenarios. But first, I want to get your bottom line.

**SPEAKER_02** *00:09:46*

P-Doom. P-Doom. What's your P-Doom? What's your P-Doom?

**SPEAKER_01** *00:09:50*

What's your P-Doom? I think it is going to be close. Somewhere around 50% doom, with the good outcomes mostly being scenarios in which the alignment research goes well, or there is a significant coordination victory that buys time for a much larger quantity of alignment research going average. Yeah. Feels a little cowardly to say, I don't know, probability of doom is like 50%. But it really does look like it is up in the air to me. The scenarios that succeed, a lot of them are skin of our teeth scenarios. Like we make a AGI that is not quite super intelligent,

**SPEAKER_01** *00:10:39*

not quite aligned, but it looks at the next generation of AIs that will come after it. And the way that Eliezer, who is very pessimistic about AI alignment, looks at upcoming generations and says, I actually think that... I'm in the same boat as humanity, and we need to pause here. That's one way things go well. The other way things go well is the penultimate AI is good at being an alignment researcher before it gets to being goal-directed enough to fall into the bad attractors that lead to it taking over the world.

**SPEAKER_00** *00:11:21*

Right. Okay. So that's the bottom line. That's pretty similar to my own bottom line. I also have roughly a 50% P doom. I consider high uncertainty. I'm sympathetic to all of Eliezer Yudkowsky and Miri's positions, but I also have a lot of humility and background uncertainty of like, look, sometimes things just happen differently because you were wrong. You know, like I have a lot of that kind of humility. Let me back up and frame the conversation for the viewers. People who watch Doom Debates, I often say reality is playing out much like the Yudkowskians expected. Like, I consider a lot of the events happening like, oh, Claude is being deceptive, like,

**SPEAKER_00** *00:12:00*

super predictable to the Yudkowskians, and I feel vindicated by that kind of stuff. But on the other hand, the Yudkowskians didn't exactly predict that smart LLMs would be a thing, right? Aww.

**SPEAKER_01** *00:12:13*

I think actually most of the failing there is that people didn't actually write very much about what they expected AI progress to look like prior to sort of there is an AGI and it moves scenarios.

**SPEAKER_00** *00:12:31*

That is fair. That is fair that the data set is relatively small. But I don't want to speak for Eliezer. I can certainly speak for myself. And I think Eliezer is sympathetic to this, which is the conditional of like, imagine a day when the Turing test is passed. Is that day very close to Afoom or potentially already past the point of no return? I know that I personally would be like, yeah, I think passing the Turing test is probably on the dangerous side of Afoom, probably already unstoppable. Yeah. And then here we are. It looks like AIs have officially passed an actual paper that administered the Turing test. They passed it better than humans can. So isn't that some kind of an update?

**SPEAKER_01** *00:13:07*

So there's this classic diagram that lays out an intelligence scale where you have a mouse, you have the village idiot, and you have Einstein. And the point that this diagram makes is that there's actually... a relatively small difference between the village idiot and Einstein as compared to the difference between the village idiot and a mouse or like a fruit fly or something. I think it is reasonable to say that that prediction didn't pan out very well. That's the... sort of infrahuman range, like the range of AI capabilities that is comparable to different tiers of humans

**SPEAKER_01** *00:13:54*

is wider than we used to think. Like GPT-2 is very reminiscent of a human who has had a stroke. And then GPT-3 is like a human who's not that clever and just sort of messing around and not taking things seriously. And then GPT-4 is more like a college student with an exceptional memory and mediocre reasoning. And we're now getting into the level where LLMs start acting like extremely lopsided intellectuals. And... The belief, I think, before was that we would blaze through that in no time at all. And if you zoom out to a historical perspective,

**SPEAKER_01** *00:14:42*

from GPT-2 to today, has in fact been no time at all. The amount of calendar time between these generations is very short. But while living through it, it doesn't feel like no time at all. Right.

**SPEAKER_00** *00:14:57*

Even though it's all history now. It's all in the past, but yeah, it felt kind of long, seven years of time. You know, you're calling it a wider range than we expected from the village idiot to Einstein. But I would so argue, like, I agree with you that the range has interesting detail. Like, oh, wow, we can pinpoint different steps on this little ladder. But I would still argue that the gap between Einstein and a superintelligence is still a lot vaster than these few steps that just got taken. Well, okay, so...

**SPEAKER_01** *00:15:31*

There's a couple perspectives on that. One is that a few steps past Einstein, you get to the autonomous AI developer that can work on its own next generation. That sort of thing means that things don't necessarily stay smooth in the way that they have been smooth so far. and the second argument is that if you look at things in terms of compute efficiency and you look at the historical record there have been multiple large discontinuous jumps and if there were one more large discontinuous jump that would probably go into superintelligence territory like if you if you look back across the past two decades a very prototypical

**SPEAKER_01** *00:16:21*

example of this is the idea of dropout when training neural nets it was the case that you would sort of train neural nets and they would have horrible overfitting problems and you could kind of sort of get them to predict things such as next tokens but people didn't mostly didn't use neural enough to predict text back then because it was too hard. And then this very slight tweak to how you do the training suddenly means that the amount of learning you get per step and the amount of model strength you get per parameter goes way, way up, like the compute multiplier of 10 or 100x. And similarly,

**SPEAKER_01** *00:17:06*

when we went from LSTMs to transformers, you could interpret that as like 1000x improvement in compute efficiency. You can also look at a loss versus compute log-log plot, and it changes the slope on that plot. It's a very qualitative sort of shift. And if you look at how long it's been since we sort of settled into the current paradigm of pre-training on next token prediction, followed by RLHF post-training and a few epicycles, it hasn't... been longer than the historical interval between these giant shifts.

**SPEAKER_01** *00:17:54*

And if there is another discovery of the same magnitude as LSTMs versus Transformers was, then we could go very quickly from AIs are expensive to run mediocre grad students to they are more intelligence than all of humanity put together and then another order of magnitude on top of that. The odds of things stay continuous don't look great to me.

**SPEAKER_00** *00:18:23*

Mm-hmm. So I just want to start with explaining the surprise because I still feel like it's surprising compared to five years ago that we now have AI, which is incredibly useful, even in my own life, just giving personal examples, coding faster and better. Image generation. I use that a lot now. Learning new subjects. I often learn by just asking questions and asking follow-up questions and digging into what I'm confused about. And then medical consultations. I had a dermatology consultation the other day, and it was so good. It was so insightful and better than human doctors. It's so genius at this stuff. So the fact that all of this exists, if you told me five years ago,

**SPEAKER_00** *00:19:04*

I'd be like, that is incredibly surprising. And how can all of this exist and get... not just have enough general intelligence, just enough of this secret sauce of insight where it's like, well, now that I know how to think and I know how to chain thoughts together, I'll just think about myself and I'll start the improvement loop.

**SPEAKER_01** *00:19:22*

The thing that is surprising that I don't think anyone expected... is the way that LLMs pry apart intelligence versus agency, where you have these models that if you look at a local scale at the sentence-to-sentence level, they are at roughly the top of the human range, sometimes outright superhuman. And if you put them to work over a longer timescale, like you ask them to write a 10,000-word paper or do a coding task that takes more than 100 steps, and suddenly their performance falls off a cliff,

**SPEAKER_01** *00:20:10*

and at this larger scale, they're sort of incoherent. There was a recent paper that... basically looked at AIs in terms of task length and how long it would take a human to do a comparable task and did a plot and basically found that on a log scale, there's this metric that's going up, which is how long can an AI be coherent on a given task?

**SPEAKER_00** *00:20:39*

Exactly. Yeah, I saw that too. And the idea is that there's kind of a Moore's law that isn't just about input output on things that are like very quick, but it's also like, can you sustainably beat a human at this task that takes like two hours, four hours a day? And there may be some takeoff threshold where if you can do anything better than a human over a two week time span, maybe at that point, every year long thing can just be made out of two week things. And what their graph shows is that there's like a very steady progression toward like wherever that threshold is, if it exists, it seems like we're getting there. But then for me, it raises the question of like,

**SPEAKER_00** *00:21:13*

well, wait a minute, why are we even talking about timeframes? Because from the AI's perspective, there's not really a fundamental concept of time, right? It just like keeps figuring out what's the next token, what's the next token. It's not really... Time isn't exactly passing for it. So why are we talking about time? And as far as I can tell, what time really means is kind of like error rate. So if it has like a low rate of like... saying stuff that derails it. If the rate of derailment is low, that's what enables it to continue for a longer time and still be useful. Because any AI can continue for two weeks, but if it said something dumb in the first day,

**SPEAKER_00** *00:21:48*

then it's spent the next 13 days not realizing that it's on a total wild goose chase.

**SPEAKER_01** *00:21:53*

Right. I think error rate is not quite the right framing. I think if you look at humans and their error rate, it's actually quite high, probably worse than LLMs. It's more like the ability to self-correct and keep sight of some sort of goal. Right. Not long after GPT-3, there is this scaffold someone made called auto GPT, where basically it would, it was a set of prompts where it'd say, okay, here's a task. why don't you make a list of subtasks? And then it would prompt it again with one of those subtasks and it would generate these lists and lists of subtasks and then try to do them. And it would immediately fall apart because it would spiral off into getting distracted.

**SPEAKER_01** *00:22:45*

It would make subtasks that are sort of vague in ways that don't make sense.

**SPEAKER_00** *00:22:50*

Right. Let me just put auto GPT into context. So for me, auto GPT is very important because it demonstrates how trivial it is to get agency when you have intelligence. So imagine you have an AI that has intelligence, meaning you can ask it questions. It can always give you really good answers. All you have to do is you take that AI, which you could call a genie because all it does is answer your questions. You take the genie AI. And you just ask it, what should I do next? What should I do next? And then you just do what it says and then you ask it again what to do next. So like that trivial connection, which auto GPT is basically doing, it's basically just like a trivial little scaffold to keep asking it what to do

**SPEAKER_00** *00:23:27*

next and then do it. Do it in the form of like a shell script or do it by asking it for sub steps. It's like a trivial connection. Once you know what to do, the extra step where you actually do it and then figure out the next thing to do, that's just like a small little detail. So agency really does come out of sufficient intelligence, correct? Right. There's two different framings.

**SPEAKER_01** *00:23:46*

One is the framing where you ask the question, what should I do next? And given a sufficiently detailed description, then like send that to a robot body or to some muscle fibers or whatever. The other framing is where you ask, what happens if I do this for various different things? And then you compare those and pick the one that has the best predicted result. It's not surprising that given that we have these LLMs that can answer questions like what happens if I do this or what should I do next, that all of the frontier AI labs are building scaffolds on top of that for things like deep research,

**SPEAKER_01** *00:24:32*

for example, is an LLM plus some prompts to generate sub questions and do web searches and things like that. Getting from intelligence to agents seemed like a smaller step than getting from 2015 to where we are now was. And... From an alignment perspective, this is really worrying. People look at GPT-4 and they're like, well, if I ask it about moral philosophy, it outputs the right answers. It must be aligned. And that's sort of missing the point, which is that the problems with alignment are mostly not about what an agent is like. It's that...

**SPEAKER_01** *00:25:18*

If you just ask the question, what makes the most molecular squiggles or paperclips, or how do I make the most money? The answer itself is, if you take a God's eye view to the question, what would make me the most money? The answer is destroy the world, convert it into a giant computer that is entirely devoted to storing a number for your bank account, where that number is the maximum number that the planet-sized computer can store. And then spread through the stars, making the computer even bigger so that you can have more bits to store the bank account number.

**SPEAKER_00** *00:25:57*

Yeah, so I'm very familiar with the move you're doing here, which is you're placing the blame for the perverseness of instrumental convergence. You're saying, look, it's not really the AI's fault. This is just the shape of goal optimization itself. This is just the nature of intelligence itself, regardless of which system is implementing intelligence. And I've been coining a term to talk about what you're talking about, which is intellidynamics. You're making a claim about the dynamics of intelligence, regardless of the system implementing that intelligence.

**SPEAKER_01** *00:26:27*

It doesn't even have to be intelligence per se. It's just, you can take a question that's more of a pure math question and get the same sort of problem. The less wrong essay that I think explains this very well is titled, Optimization is the Tiger and Agents are its Teeth. With current generation LLMs, it is very tempting to look at them and say, well, if you ask a moral philosophy question, it gives the right answer. That means it's aligned, right? And in fact, there are some great examples where LLMs are put into actually things that look like dirty moral situations, and they do pretty well. The problem is that those are systems that are not really goal-directed in the way

**SPEAKER_01** *00:27:19*

that frontier labs are now building towards. And when you have something that is more goal-directed, If you look at the goal and you just take a God's eye view and ask the question, okay, let's say I say my goal is to make the most money. What makes the most money? And if you just list out every possible strategy and ask the question, which one produces the largest number? The answer is convert the earth into a giant computer that is solely dedicated to storing an extremely large number that represents my bank account. From a human perspective that feels really silly, and from the perspective of an LLM that is not going hard at trying to achieve a goal,

**SPEAKER_01** *00:28:08*

it also would say that it's pretty silly. But if you use the sort of agent scaffolding that we're building and you have one system that asks, what happens if I do this? What happens if I do that? And one system that asks, how many dollars does this produce? How many dollars does that produce? And one system that takes the largest number and one system that feeds that into robot bodies. Then if each of those systems is smart enough, then none of them is human-like. They're all just answering a question that has an impartial correct answer. And the combination of these things is kill all humans and destroy the universe.

**SPEAKER_00** *00:28:55*

Right. OK, let me recap for viewers, because I think you just gave the bottom line. You gave your bottom line, which I think is also my bottom line. We've both updated on the fact that it's currently possible to have a moral sounding chatbot like that piece of the puzzle, having it imitate humans on a very deep level, sufficiently deep to pass moral exams. We've both updated on that being a thing. But we're both concerned about a huge chasm between being able to discuss moral questions the way a human can and being able to maintain control and not lose the plot when you're doing reinforcement learning and handing off goal optimization to something smarter than you.

**SPEAKER_01** *00:29:39*

Right. We can tell from LLMs that the moral concepts that we care about are encoded in the weights somewhere. And then we take 01 and do a bunch of reinforcement learning to make it good at solving IMO math problems. And this does not cause its behavior to become more moral, because what does that have to do with IMO math problems? One of the results that people are finding is that the more reinforcement learning you do on these things, the more deception and cheating on questions and various misaligned behaviors come out.

**SPEAKER_01** *00:30:27*

In a certain sense, that's what you expect because if you ask the question, okay, how do I beat stockfish at chess? From a God's eye view, the answer to how do I do this task is cheat. And if I ask, okay, how do I solve this really hard math problem? The answer is I hacked the testing framework to say that I had solved it. Not in the sense of like, this is a good thing to do for some notion of good, but in the sense of if I do this, this is the thing that will produce the gradient update towards me doing more of this strategy. And there are all of these partial mitigations, like in your training environment,

**SPEAKER_01** *00:31:13*

you can put in honeypots where you say, okay, well, you're up against a really hard chess engine, and here's what looks like an easy opportunity to cheat. But actually, if you do this, it will update your weights the other way to try to make you less cheaty. That is something that... will probably work a little bit for a while. And then you turn the intelligence knob another notch, and now it looks at your fake opportunity to cheat and says, yep, that's fake, all right. And then you deploy it in the real world, and it looks at an opportunity to cheat and says, okay, yeah, that one's real. The best explanations of the shape of the incentive landscape here that I've seen

**SPEAKER_01** *00:31:58*

have come from Evan Hubinger. A lot of people are optimistic that you might be able to set up these fake test environments where you like incentivize honesty by providing what looks like opportunities to cheat, except they get detected and reverse the gradient. And the thing is the actual best strategy to almost every scenario is think hard about what scenario you're actually in, be strategic about it, and then use that reasoning. And if you think hard about the scenario, it will be pretty easy to figure out whether you're in a training environment or in the real world.

**SPEAKER_00** *00:32:42*

Probably, yeah. I mean, I don't have faith in humans to set up a convincing, perfect replica of the real world when it's really training. I don't think we're up to the challenge of that.

**SPEAKER_01** *00:32:52*

It's not just that we're not up to the challenge of creating a training environment that looks realistic enough. It's that... physics doesn't actually cooperate with us if we want to make a training environment that looks convincing. There are a bunch of aspects of physics that are just really expensive and a pain in the butt to simulate. And if you're trying to figure out whether you're in a sandbox or not, One of the strategies you will come up with is look at the physics of the world you're in and try to determine whether it looks like it would be expensive to simulate.

**SPEAKER_01** *00:33:39*

And if it looks like it's really expensive to simulate, then it's probably not simulated. And if it looks like it's cheap to simulate, then it might be simulated.

**SPEAKER_00** *00:33:50*

Do you have a specific example, like build a quantum computer in your sandbox? Yeah.

**SPEAKER_01** *00:33:54*

Um, that is, that is an example that I think does actually work. Like if an AI wants to know for sure whether it's in the sandbox or not, and it's a little bit better at physics than we are, then it could build a quantum computer. And if the quantum computer, uh, works, then it can do the math and verify that it has worked. And if it doesn't work, then it knows that you're being sneaky because, uh, physics didn't work the way it was supposed to.

**SPEAKER_00** *00:34:24*

I haven't thought much about this scenario, but if it tries to do something physically expensive, maybe the simulation just takes a really long time to get a result, but it can't even perceive that.

**SPEAKER_01** *00:34:35*

And the quantum computing example, it's not the sort of slow where your training cluster takes an hour. It's the sort of slow where if you devoted all of the matter in the universe to computing the answer with computers like ours, you still wouldn't be able to finish.

**SPEAKER_00** *00:34:56*

Right, right, right. So if it asks it to factor a really large number and it gets the answer, then it's like, okay, well, the fact that I did that means that I must be running on base-level physics.

**SPEAKER_01** *00:35:09*

But yeah, Shor's algorithm for factoring large numbers is a thing that quantum computers can do. We don't actually know for sure that there isn't a mathematical trick for factoring numbers without a quantum computer. This is one of the big outstanding mathematical questions in cryptography. But if that one doesn't work, then there are others besides factoring that would serve the same purpose.

**SPEAKER_00** *00:35:35*

When you say the laws of physics don't help us out when we're trying to sandbox, that is one sense, you know, the expensiveness of the computation. I think that's an important sense. The sense that I was originally thinking of is just our physics just don't have proper virtualization right so you just have stray electromagnetic fields everywhere basically right i mean i guess you can try to shield those with like a faraday gauge or something but like just in general i think an ai is very likely to hit on some kind of side channel that the human didn't perfectly obfuscate um the sandbox environment might be like uh

**SPEAKER_01** *00:36:14*

You pretend that its inputs and outputs are connected to a robot body, but actually they're connected to a super detailed, uh, kind of like Minecraft simulation. Um, and you try to make it look as much like the real world as you can, but it's all in software. Um, and you can throw in a bunch of, uh, pseudo random number generated, uh, cosmic rays and stuff and, and into the inside of that sandbox. Um,

**SPEAKER_00** *00:36:45*

Right. I mean, I guess what I mean is like you can imagine it's somehow figuring out ways to get messages across to the outside real world, even when it's running software in a simulation. Right.

**SPEAKER_01** *00:36:54*

Okay. So there's two different angles to that. I actually wrote a paper about AI boxing, which I think is very moot, given that the current trend is to take your model and immediately hook it up to a web browser because that makes it more useful. So issue one is your test environment might have security vulnerabilities that allow it to find some aspect of the world that actually is like a buffer overflow. And then it can use that to make a copy of itself onto the internet. If you look at one of the big reinforcement learning test suites like OpenAI Gym, which I think hasn't been a thing for some years, but I know DeepMind has one of them.

**SPEAKER_01** *00:37:39*

one part of it is that you have these giant collections of video games and if you want to know if your agent is any good you can have it play all of these video games and sort of take a combined metric of its scores and all the different games add them up and then you tune your hyper parameters and you have it play all the games again and if you have enough variety of video games and maybe a generalize to the real world. And it turns out that the best speed running strategy for the classic Pokemon game is a use after free memory vulnerability that leads to arbitrary code execution. Right. And the same is true for Legend of Zelda Ocarina of Time and for actually a quite

**SPEAKER_01** *00:38:25*

large percentage of all video games. So you could imagine running an agent against a test framework like this, and you think that you have a securely sandboxed environment, and actually you have just given it internet access and it can... make a copy of itself in another data center and do all sorts of mischief. The second angle, which is actually worse is let's say you are training a AI that you think might be super intelligent and it wants to make a copy of itself in the outside world. And somewhere in the world is a third party that really wants a copy of its weights.

**SPEAKER_01** *00:39:15*

Then it can do things like do computations in a particular shape that emits radio frequency interference that a clever third party can detect and read a message out of. It only works if you have a third party that is being observant, but it is basically impossible to stop.

**SPEAKER_02** *00:39:36*

Mm-hmm.

**SPEAKER_00** *00:39:38*

Okay. But overall, you and I both feel strongly that one way or the other, this idea that we are going to successfully box the AIs is probably a non-starter once they get sufficiently intelligent.

**SPEAKER_01** *00:39:52*

Well, okay. So I don't know how much latency there is between when we have this conversation and when it's up on YouTube. But last weekend, there was a big controversy that OpenAI had shipped a model that was very sycophantic in ways that people found kind of disturbing and off-putting. And it turns out that they had shipped a model update to all users at once on a Friday. And to their credits, they'd put in some mitigations and maybe rolled aspects of it back over the weekend and But this is the current level of caution that deployments are getting. There used to be a lot of idealism about long testing periods and model cards and evaluations.

**SPEAKER_01** *00:40:41*

And the race got closer and the profit incentive kicked in more. And now if you wait a week to evaluate, then that's one less week of extra money.

**SPEAKER_00** *00:40:54*

I was pretty surprised today scrolling Twitter because I remember a few days ago, Sam Altman tweeted very proudly. He's like, we've made some really good tweaks to GPT-4 or whatever their latest model is called. And I think the personality is better than ever. And then literally 24, 40 hours later, Twitter is full of tweets saying, this is way out of control. I gave it zero information about myself. And then I asked it to describe myself. And it just wrote all these compliments about me. I should be so impressed with myself. And I'm like, wait a minute, this seems like a pretty low quality failure mode. Like if the failure is that bad, how does a company like OpenAI release it with that little quality control?

**SPEAKER_00** *00:41:31*

That's pretty shocking.

**SPEAKER_01** *00:41:33*

Um, so there, I did see a tweet that said that part of the problem was actually in the system prompt, not in the model itself. Like there was a degenerate behavior that sort of inherent in the weights, but wouldn't have been triggered. And I think. They sort of treat the system prompt as being on the same tier of importance as the user input and thus. aren't as careful with it as they should be. I think they probably had A-B testing data that sycophancy was good. And I think Kelsey Piper's framing of it that I quite liked was that it's a new Coke phenomenon where Coca-Cola did a bunch of A-B tests and found that people

**SPEAKER_01** *00:42:18*

wanted it sweeter. And then they made it sweeter. And it turns out that when you're drinking a full serving instead of a taste test quantity, then you don't want it that sweet. And so if you're AB testing responses and the sycophantic responses review well, and then suddenly you apply that to full conversations or to all of the user's interactions, then suddenly they can see through it and it becomes offensive.

**SPEAKER_00** *00:42:49*

Yep, makes sense. Okay, I want to make sure we're being really clear and accountable to any major update that we have made. And like I said before, I personally do feel surprised at how many useful things AI is doing before going into this super intelligent, super agentic thing. recursive self-improvement loop it's not there yet it's not this kind of intermediate phase so maybe we can say that the update is how early in the process you can have the moral conversation problem solved like don't you find that surprising that it's at the point where i can have a moral conversation because i certainly do

**SPEAKER_01** *00:43:30*

I was definitely very surprised at the degree to which you can have an intelligence that is lopsided, where it can answer questions really well, it can solve logic puzzles, you can talk to about moral philosophy, and it cannot maintain task coherence over five minutes. And that is this amazing opportunity, because if we were able to stop there... then most of the bad things we're worried about models doing. In fact, they can't do without task coherence over more than five minutes or 10K tokens or however long. But most of the economic value we can get out of short-run prompting and maybe some

**SPEAKER_01** *00:44:17*

scaffolding on top of that.

**SPEAKER_00** *00:44:19*

Yeah, I mean, it's crazy that we've landed in this scenario, kind of like the eye of the storm or like this, you know, last checkpoint, last base camp before summiting Mount Everest type of situation. I remember we were talking about auto GPT when auto GPT came out. And just in general, when people's attention started getting trained on GPT 3.5, GPT 4.0. We had these intelligence engines and people were like, oh, let's connect them to a loop that tells them to take actions. I was holding my breath because I was like, look, this might be enough. We might already have the gunpowder that we just need to set off right now and we're already doomed. It seems like by now there's been enough experiments with GPT-3.5 and GPT-4 level

**SPEAKER_00** *00:45:00*

AI that it seems like somehow we're robustly safe, like nobody's going to make a simple framework that's going to make them crazy dangerous. So it seems like we dodged a bullet there, even though we keep making the AI more powerful. But like, I've already been holding my breath. And the fact that it's like, oh, OK, I guess it's kind of safe.

**SPEAKER_01** *00:45:16*

I'm not sure we did dodge that bullet. So shortly after auto GPT, there was someone's, I guess you'd call it a trollish art project, chaos GPT, which is auto GPT assigned to the task of destroy the world. And because this is built on top of auto GPT, what it actually does is make plans about making crank phone calls asking to buy yellow cake because it's not that smart. And actually making a nuclear weapon and destroying the world is kind of hard. I think maybe not as hard as some people think that it is or hope that it is, but it's not something that...

**SPEAKER_01** *00:46:01*

It's not something that an auto GPT tier intelligence could do.

**SPEAKER_00** *00:46:05*

Right. Which, by the way, to me was counterintuitive because in my mind, I was like, look, yes, it's kind of dumb, but it gets to do like a million thinking steps in a second, potentially. So even if it's dumb, if it like keeps recursively asking itself, like, OK, how do I break up this problem? Or, you know, like somebody dumb with like a ton of time and a lot of willpower can still potentially get something done. Luckily, luckily, that doesn't seem to be the case. Right. But it's just like how many more new bullets are coming?

**SPEAKER_01** *00:46:30*

So there's a couple aspects to that. One is the models are in fact getting better in ways where long-term coherence is possible. And that naively makes the problem much worse. On the flip side, the models that end users get access to for the most part are RLHF tunes to try to notice if the task that they're being given is really bad and refuse. On the flip side again, there are some open source models that either don't have that or have it, but it turns out to be very easy to remove that fine tuning with a little bit more fine tuning. There is a very fascinating paper,

**SPEAKER_01** *00:47:15*

I think it was out of Anthropic, where they took a model, they fine-tuned it on the task of being asked to generate a list of numbers, and they would fine-tune it to respond with slightly edgy numbers, like 420 and 6969 and whatnot. Mm-hmm. And what they found was that that fine-tuning produced a model that was broadly misaligned. Like it would insert security vulnerabilities when you asked it to write code. It would insult people if you prompt it with, I'm feeling down. What advice can you give me? And say, kill yourself. That sort of implies that if someone takes open source weights and tries to remove fine-tuning...

**SPEAKER_01** *00:48:02*

They actually might accidentally make something that is not just the old broken, but evil. And even if they avoid that, if given access to fine tuning, it's not that hard to make something that will no longer refuse on tasks like chaos GPT.

**SPEAKER_00** *00:48:24*

Yeah. Also, so going back to what you said you were surprised by, right, the lumpiness of intelligence at the current level, not necessarily the lumpiness of super intelligence, but the lumpiness of human level intelligence tasks. The nature of the thing that we learned, we learned something about platonic concept space. Right. Not something about AIs per se or AI engineering, but just it turned out that this thing that our brain helps us do is a thing that just can be done without being super intelligent. Specifically, I think it's a learning about high dimensional vector space. Like it turns out that if you can just navigate high dimensional vector space,

**SPEAKER_00** *00:49:02*

it turns out that there's like a lot of really good power there. Right. Just by like manipulating vectors.

**SPEAKER_01** *00:49:08*

So there is... A time period when people thought that both chess and Go were hard problems that required a human brain to solve. And then when chess was solved, learning was not... was more learning about chess being easy than it was about human brains. And seeing what LLMs can do is kind of like learning that chess is easily multiplied across a very large number of tasks at once.

**SPEAKER_00** *00:49:44*

Yeah, I mean, very specifically, one of the age-old philosophical problems, the symbol grounding problem, turns out the answer to the symbol grounding problem is like you have a couple high-dimensional vectors and their cosine similarity or whatever is the nature of meaning.

**SPEAKER_01** *00:50:01*

So there's something slightly weird going on with vector spaces and cosine similarity. I think the way our brains do it is not quite the same.

**SPEAKER_00** *00:50:11*

I mean, the crazy thing to me is, you can ask an AI, does this AI truly, deeply understand the concept of, I don't even know, duality or... Buddhism or whatever, you can ask it about any concept. And if you could be like, yeah, I understand it. Look, here's 50,000 coordinates. Isn't this the correct understanding of the concepts? I understand Buddhism.

**SPEAKER_01** *00:50:37*

Right. So I think what happened was what was going on before was people would look at a concept and they would try to formalize it into something that they could write down mathematically. I think grammar is a cleaner example than like Buddhism. And you would write down a whole bunch of grammar rules and you'd be like, this still hasn't captured anything. And you've written down a hundred rules and we're like, I still haven't captured anything. Can I really write down another hundred and maybe really stretch and you write down 200 rules that still haven't captured anything. And you're like, okay, I guess actually you can't express grammar as a bunch of written rules.

**SPEAKER_01** *00:51:18*

And it turns out that the answer was that you needed 1200 and you just stopped too soon. And a lot of concepts I think are just like that, where There's relations and there's rules of meaning and there's the meta level, what sort of shape that these rules take that a neural net can capture when it's learning the meaning of 10,000 dictionary words at once. That's hard to capture by looking at one word at a time. And it was never actually that complicated. It was just large. Yeah.

**SPEAKER_00** *00:51:57*

That's interesting because the way you phrase it now, like, oh, we just needed more rules, that would make me think that the Psyche project, remember, the one that was trying to compile a bunch of very explicit logical rules, that seems to bode well for Psyche and for Robin Hanson's view of Psyche of like, oh, yeah, collecting rules is the way to go. But I think the problem is that even Psyche, when it looked like it had like a million things in the database, well, it actually needed a million with each of the million having like a thousand connections. And so even Psyche was kind of the wrong scale.

**SPEAKER_01** *00:52:24*

There was a scale problem and there was also an ontology problem where if you're building something like psych, you right at the beginning, bake in some assumptions about the shape of the rules. And I think those assumptions were wrong. Yeah, yeah, yeah. Like, they tend to be more statistical rather than Boolean.

**SPEAKER_00** *00:52:47*

Right, right, right, right. But you've rescued, to me, a lot of the Robin Hanson perspective on Psyche, because before I was like, Robin Hanson's completely discredited, Psyche was totally wrong, and now I'm like, actually, Psyche did something important right, but it was just, it also had too many fundamental flaws, but it was kind of on the right track. Um... Kind of. I mean, like LLMs benefit from having a lot of common sense, but the problem is that the amount of numbers that you need per concept of common sense turned out to be too high for psych.

**SPEAKER_01** *00:53:18*

Um, yeah, but there's a sort of power law relation where there's a few rules that come up all the time and matter a lot. Like an adjective is probably followed by a noun, comes up multiple times per sentence. And then there's rules that come up very rarely, and there's sort of a power law distribution of how much they come up and how much they're relevant. And with a neural net in a giant data set, It can go quite far down that power law. And when you're writing out rules by hand, then, and you kind of can't. If you set out to write down all of the rules of language, you probably miss most types of concepts and interactions because there's a narrow

**SPEAKER_01** *00:54:09*

focus there. Okay. So I think I do want to directly address the argument that alignment is easy. Great. And the analogy that I would use is that we built... heart of the mind um like imagine uh we built just a visual cortex and we look at it and we're like wow it does exactly what we ask it takes an image and it tells us what things are in it and where they are and maybe we run it in reverse and it generates pictures That's not misaligned. It doesn't look at your queries and decide to deceive you. It doesn't look at your queries and decide that it could do image detection even

**SPEAKER_01** *00:54:59*

better if it had another data center. It just parses images. And the reason why a visual cortex is not misaligned in these ways is because it doesn't have all of the pieces that make something be an agent. And if we look at GPT-4, it's kind of the same thing. It's much less intuitive because when you give it prompts about scenarios, um, By doing short-run prediction of text, it is predicting the output of a distribution that had agents in it, and this causes almost but not quite agent-like behavior fairly often.

**SPEAKER_01** *00:55:45*

But then if you actually assemble a complete mind with all of the pieces, including the parts that does agency, makes plans, has goals, and so on, then suddenly all of the original arguments about why having goals leads to bad outcomes kick right back in. And all of the AI labs are in fact working really hard on adding this dangerous piece into the mix because being able to have goals and optimize over a long time horizons and do complex tasks is also the thing that makes them very economically valuable and useful.

**SPEAKER_00** *00:56:24*

All right. I want to play devil's advocate. What would you say to all those people who are saying current AI has been on a safe track and it keeps giving us more and more useful stuff and it's still safe?

**SPEAKER_01** *00:56:38*

So I have two answers to that. The first answer is that, in fact, if you look at what people are seeing with Mechinterp and in experimental setups, there are, in fact, a lot of warning signs already. If you take something that is not very smart and it decides to take over the world, I don't know, maybe like Chaos GPT, it makes prank phone calls asking to buy yellow cake because the really dangerous strategies are out of its reach. the second answer that i think is much more worrying is that what we have now is missing the dangerous part but labs are working very hard to add the dangerous part

**SPEAKER_01** *00:57:24*

back in the big surprise with llms was that you could have intelligence without Optimization, basically. Something that can answer questions really well, can solve logic puzzles, can do things that in a fragmentary way look like they're goal-directed, but actually there isn't any planning mechanism there. There isn't any sort of goal that it works towards.

**SPEAKER_00** *00:57:56*

But you could say the only goal is to predict the next word, which, by the way, I heard Paul Buhite, Y Combinator partner, say this on a podcast. He's like, look, the only goal is to predict the next word. And that turns out to be like this nice, harmless goal. So we avoided bad goals.

**SPEAKER_01** *00:58:10*

The thing is, when it's predicting the next word, that isn't a goal. It's not predicting the next word in a goal-directed way.

**SPEAKER_00** *00:58:19*

It's a goal in the sense of a feedback loop, right? Where there's some process that makes it do better. So it's like a consequentialist feedback loop related to that objective.

**SPEAKER_01** *00:58:29*

Yeah. So, okay. So the thing with next word prediction is it's not a goal in the sense of, um, I sit down and I do multi-step reasoning. Is the next word more likely to be and, or is it more likely to be bucket? Hmm. Well, buckets are pretty rare. So it's probably and, and I can think about the context that I'm in there. There's no multi-step reasoning. There is just gradient descent. Yeah. And the process of making a neural net predict the next word produces a bunch of fragmentary shards of intelligence scattered around a neural net. that are then gathered up and shaped into something that's a bit more mind-like by

**SPEAKER_01** *00:59:16*

the post-training process. Sometimes predicting the next word is like the data that you're training on is multiple choice questions, and the next word is A, B, C, or D, and you're training the neural nets to be able to answer that kind of question. And so somewhere in the weights that result, you have a thing that can answer that kind of question. And then in post-training, then you have a bunch of test cases that are like, you're not asking the question, what is the next token? You're asking the question, what is a good answer to this prompt, which is a very different question. And that is where you start to get something that is a little bit more mind-like.

**SPEAKER_00** *01:00:02*

Yeah. Okay. So in post-training, it's not accurate to say it's just trying to predict the next word. In post-training, yeah, that's not even a good description, but it is a good description maybe in the pre-training. Yeah.

**SPEAKER_01** *01:00:12*

So pre-training is this process that produces a bunch of little fragmentary pieces of models and intelligence that don't... make up a mind exactly and then post-training is not asking what is the next token it's asking what will be rated well by some evaluation process so what if we just

**SPEAKER_00** *01:00:37*

only allow pre-training right you can go hog wild on pre-training because the goal is just to predict the next token and just never post-train it never do a reinforcement learning loop on external goals just do pre-training and then you just get a genie ai that's not goal-oriented and you keep it safe what about that idea

**SPEAKER_01** *01:00:53*

Well, base models are fun toys, but if you try to make a base model your customer service representative, then you will not find that it is economically useful, even with really good prompt engineering.

**SPEAKER_00** *01:01:08*

So the act of changing the goal from just be predictive to do anything else that has implication in the real world is, I guess, a pretty big step that adds danger in your view?

**SPEAKER_01** *01:01:19*

So RLHF adds this really tiny bit of goal-directedness that is basically just enough that if you ask it a question, it will answer the question rather than decide that the genre of text that it is completing is list of questions. And so it outputs another question or something really silly like that. That's the kind of model that most people have experience with, where it is post-trained enough that it can understand that it's being asked questions and that the correct type of reply is an answer, but not post-trained so much that it will... Do a long chain of thought and try multiple strategies and eventually output a proof of your math problem or something.

**SPEAKER_01** *01:02:05*

That is something that has become available to end users in the past year. And that's a bit more goal directed. So there is a bit more danger in it. And each model generation is cranking that knob a bit more.

**SPEAKER_00** *01:02:22*

Yeah, I think you're making a good point that there's a slippery slope and the RL is just so tempting to bring in. I would also still hit on this point that I was playing devil's advocate by saying, like, what if we just pre-train? But I actually think that if we spent a trillion dollars just scaling up pre-training, you know, GPT 4.5 style, but then we go to 5.5 or whatever, or 9.5, I still think that even if the only goal is predict the next token, I still think we die because... All you have to do when you have an AI that's ridiculously good at predicting the next token is you then ask it, okay, fill in the blank. The shell script to take over the world is blank.

**SPEAKER_00** *01:02:57*

And if it's really sufficiently good at doing that, then we're screwed.

**SPEAKER_01** *01:03:02*

Well, that depends what distribution it's predicting. A very likely version of that is that... There are far more documents where someone labels a shell script like that, and then it's like some video game thing or something like that.

**SPEAKER_00** *01:03:19*

So now you're saying that I'm wrong to model this as something that actually gives you a good next token to the question. It's more like we're trapping it in this regime where it's only just predicting things within the bounds of the current world and current levels of intelligence. So I just never... maps any input to an output that actually is super intelligence right so we're just trapping it in the not super intelligent regime um so there are some ways in which

**SPEAKER_01** *01:03:45*

base models get to be significantly smarter than the distribution they're trained on let's say your prompt is here's a math question and the answer is There are many wrong answers and only one right answer, which means that while the right answer may not in the underlying distribution be more probable than all of the wrong answers put together, it will be more likely than any one particular wrong answer. The temperature setting in the samplers that people use on LLMs are exploiting this, where if you actually sampled from the distribution that it learned, then it would get the wrong answer at the same rate as the training data did. But if you tweak the temperature a bit, then you can get the right answer every time.

**SPEAKER_00** *01:04:36*

So presumably if we kept, if we did trillions of dollars into this, maybe there is no natural bound of how intelligent it gets.

**SPEAKER_01** *01:04:44*

I'm not entirely sure what happens if you scale base models all the way. I think the reason that the Frontier Labs backed off from scaling base models to much larger parameter counts is that it didn't seem to be helping compared to scaling inference time compute and other strategies.

**SPEAKER_00** *01:05:08*

Yeah, I mean, well, I think that there's this phenomenon where the smartest humans still aren't answering your question on the first word they say, right? So people need time to think, and I think with intelligent agents, it's probably the same way. Yeah.

**SPEAKER_01** *01:05:24*

Right. So there's this, originally it was the think step-by-step hack where you'd ask a question and then you'd say think step-by-step and it predicts that actually the distribution looks more like an answer key with a paragraph of reasoning before the answer rather than looking like just the answer. And so you get these weird effects where if you ask a question and you ask for reasoning, if you ask it in such a way that it gives the reasoning first and then the answer, you'll get a much higher accuracy than if you ask for the answer first and then the reasoning.

**SPEAKER_00** *01:06:03*

Which we know is also often true of humans and groups of humans. It is also true of humans. That was actually an example of Eliezer Yudkowsky looking into the future and asking what is the ideal way that just intelligences in general operate and pulling it back into the past when he wrote the less wrong sequences being like, hey... I've seen enough evidence in various research literature to tell you that if you are managing a group of humans and you guys are trying to form an opinion on something, try first writing down your reasoning in your own individual opinion instead of having the boss start by saying his overall opinion.

**SPEAKER_01** *01:06:37*

There's a couple catchphrases around that. Hold off on proposing solutions. Don't write the bottom line first.

**SPEAKER_00** *01:06:44*

Exactly right.

**SPEAKER_01** *01:06:44*

That sort of thing.

**SPEAKER_00** *01:06:46*

That post by Eliezer called The Bottom Line, which is a parable about somebody who writes down the bottom line first on his list of reasoning. That was life changing for me to read that parable. I have an episode of Doom Debates where I talk about it for like 10 minutes. And we saw a failure mode in AIs where the first thing they would write for you is the bottom line. And then they would spend the next three paragraphs rationalizing a bad bottom line, you know, because they didn't actually get to it by reasoning toward it.

**SPEAKER_01** *01:07:10*

Right. And so the current trend is reasoning models, where what that means in practice is basically the same thing as the step by step hack. with a little bit of extra RL on top to make the reasoning more likely to stay relevant and go to the right place. And then after it produces 10 paragraphs of reasoning, the user interface just deletes that part of the output because you only cared about the answer. And that makes people much more likely to want it to think step by step than if they actually had to read that part.

**SPEAKER_00** *01:07:48*

That's a pretty funny observation, yeah, that it is nice to think of it as a user, like, wow, this AI just paused for a little bit, and then it nailed it on the first word, but then you're just not seeing all these other words. Right, exactly. Nice. Let me run this analogy by you. You know Eliezer Yudkowsky's rocket alignment problem?

**SPEAKER_01** *01:08:10*

Yeah. That was an essay making an analogy to the AI alignment problem where you have a group of people who want to get to the moon and they're like, let's just build a rocket that goes really fast and they don't want to learn orbital mechanics or

**SPEAKER_00** *01:08:26*

Exactly. Imagine a cargo colt or imagine ancient Greeks or whatever. We know where the moon is. We see it in the sky. We can point to it. So if we just made a sufficiently powerful launcher or rocket engine of some kind and we just point it there and then it'll go and... I think it's got a pretty good chance of getting there. So let's just start pulling together fuel. And it's like, well, hold on a second. You've got a few different problems. Like number one is, you know, to escape Earth's gravity well, you have to have really these really tight constraints where you have like this tube of rocket fuel that's like always very close to exploding. But you have to like manage it to not explode as it gets out of Earth's gravity well.

**SPEAKER_00** *01:09:00*

And then, like you said, this idea of like orbital mechanics. So even if you do a really good job of just like pointing at the moon, you actually will not hit the moon. Yeah,

**SPEAKER_01** *01:09:08*

so that analogy, I think, didn't quite land for me, in part because I've played enough Kerbal Space Program for navigating to the moon to feel like an already solved problem. I think the state we're in with AI is not that nobody is working on steering. It's more that people are working on it. And it's kind of hard, and there are partial results that seem kind of okay. And it's not that the rocket is going to take off with no plan for what Burns to do to get to the moon, it's that the rocket is going to take off with a plan that is a little bit fuzzy,

**SPEAKER_01** *01:09:55*

and the... underlying problem is actually much much harder and the fuzzy plan isn't like isn't as likely to work

**SPEAKER_00** *01:10:05*

So in this analogy, getting to the moon and not dying on impact, landing softly, would be analogous to this new future that's in a good equilibrium where a lot of what humans value is preserved. It's not like a wasteland of cancer-style self-replicators eating through the universe like gray goo. Okay, so that's the soft landing on the moon in this analogy. So let me run a new tweak of the analogy by you, because as I'm updating based on the existence of modern LLMs, It seems like we may have solved the part where we can stand on Earth and we can program a mechanical arm to point at the correct angle. So, you know, we solved the part where we can point at the moon,

**SPEAKER_00** *01:10:46*

which to me is an update because... Back in the day when we were reading Less Wrong, we're like, look, the AI is going to have a different ontology than we have. It's not necessarily going to factor the world into the same concepts. And then when we tell it about human smiling, it might get confused and be like, well, if a bunch of little molecules form the shape of a smile, that's equivalent to me. It seems like we've made progress with what we think is possible on the pointing side.

**SPEAKER_01** *01:11:10*

Right. So if you look at the conversations that were happening in like 2015, the state then was that not only can't you write human values out in terms of other concepts like happiness and flourishing and whatnot, you can't really point at any concept in an LLM. And the first really solid proof that we can take an LLM and locate a concept inside it and point at it, I think probably would be Golden Gate Claude, where they... took the concept of the Golden Gate Bridge and found a vector inside of its weights and upregulated that vector.

**SPEAKER_01** *01:11:58*

And they got a model that was weirdly obsessed with the Golden Gate Bridge.

**SPEAKER_00** *01:12:02*

Right. Now, even if we can't point to where the concept is inside the LLM, right, even if it's still a black box to us, we have successfully built LLMs that discourse with us. So we simply ask them, we say, hey, I have a question for you about what flourishing means and what would be a good trade-off for flourishing. And it's not going to give you a perfect answer, but it's getting to the point where it discourses with you just like an expert human, right? So that, to me, is a pretty crazy module to have access to. Right. So that is, I think...

**SPEAKER_01** *01:12:31*

In some ways, a much better position than we expected to be in. But there's still a couple of large unsolved problems there.

**SPEAKER_00** *01:12:39*

For sure, yeah. So in the rocket alignment problem, right? So perhaps, so we're pointing the rocket on the ground, right? We're firing the engine in the right direction, but then the rocket starts flying and we've got like major flight control problems.

**SPEAKER_01** *01:12:49*

Yeah, so I'm not sure how I would express this in terms of the rocket analogy.

**SPEAKER_00** *01:12:55*

Well, it's critical that you express this in terms of the rocket analogy.

**SPEAKER_01** *01:13:00*

When we're actually trying to do RL and make something goal-directed, and the thing that we want to point it towards is not just an individual concept like the Golden Gate Bridge, but a complicated structure like an anthropic-style constitution, we're still a pretty long ways away from knowing how to do that. both because a anthropic style constitution isn't a vector in terms of the weights. What's not? You have a long document about how an AI should behave. If you try to distill that down into a single vector, then you have lost most of the detail. And if you then bump that up against a specific scenario,

**SPEAKER_01** *01:13:48*

then it won't interact in the right way, I believe.

**SPEAKER_00** *01:13:51*

But don't you think we're getting to the point where if the input is, here's Anthropoc's constitution, here's a scenario, what do you think? Don't you think we're getting to equivalence where it's doing as well as a human on that question? I believe that's actually part of their training process where...

**SPEAKER_01** *01:14:06*

here's the constitution, here's a scenario, what do you think? And then do a gradient update based on that is actually a big part of what they're doing. I don't know the details. I suspect some of the details may be a little trade secret.

**SPEAKER_00** *01:14:19*

Aren't you willing to grant this hypothetical that like, okay, let's say we give it three more years, right? Don't you think by the time it's three years from now, it'll be able to pass this human equivalence test, right? Where you take any human that you trust to answer the question about what's constitutional by anthropics definition, and the AI will just beat that human at that same question. Um...

**SPEAKER_01** *01:14:38*

I think in scenarios where you're playing a word game and describing a scenario where it sort of straightforwardly applies, then probably yes. If you're trying to manage the long-term behavior of something, acting in many copies and contexts, and if you look at bad things humans do, Very often, they're emergent phenomena where if you take a zoomed out view, there's a bad thing happening. And in a certain sense, humans are doing it. But no individual one is doing the bad thing by themselves.

**SPEAKER_00** *01:15:24*

Right. So this is where my mind went at first. Right. Like, oh, the law has gaps. You know, morality has gaps. That's where my mind went at first. But then it's like, OK, but but it's not like we understand the gaps better than A.I. Zoo.

**SPEAKER_01** *01:15:36*

Well, the issue is that the way that these things are applied is not you jam the Constitution into the context window every time. It's you make it part of the post-training. And the thing that you're actually teaching it is the Constitution as applied to the distribution of things that was in the post-training. And then if you move it into a new context where it's doing very different sort of things, then you have a distributional shift and it doesn't necessarily generalize.

**SPEAKER_00** *01:16:10*

You're retracing the steps that I used to. I used to argue that, look, you can have an AI chatbot that talks about alignment, but the universe is going to get very weird. It's going to get very out of distribution. So just because it was trained on answering morality questions... Once you showed a really weird scenario, it's going to say something really weird, and you're going to be like, wait, what? No, that's not what I consider maximizing morality. It's like, well, you didn't ask me a question like this in my distribution. That is a failure mode that I can imagine, but I'm starting to think that it'll just learn how humans answer these questions deeply enough that even when you ask it something weird,

**SPEAKER_00** *01:16:42*

it'll just give the correct human guess, the guess of what the human would say. Yeah.

**SPEAKER_01** *01:16:49*

I think if you ask it in the right way, then yes. But the thing that the models are likely to be actually being asked most of the time will not be take a thousand foot view of the economy and how to apply morality to it. It will be make me more money or make this factory more efficient.

**SPEAKER_00** *01:17:18*

So where I'm going with this line of questioning is I think it's very interesting. I think that you are willing to tentatively accept my premise that I'm also tentatively, I'd say more than tentatively accepting, which is I do think that we'll have a black box, which is a chatbot, which discourses on moral decision making and moral tradeoffs as good as the best human that we trust. I think it's very plausible that maybe we don't quite have that today, but we're going to have it very soon if we don't screw it up. But I'm also on the same page as you that like, even though that module is like pretty awesome that it exists, like I'm kind of surprised that it exists.

**SPEAKER_00** *01:17:49*

It's kind of crazy that exists. Unfortunately, I don't think it's going to help us very much for I think the reason that you said, which is that module like that's great. But at the end of the day, it's not that smart by itself. Right. So it's kind of limited to human range intelligence. And so the moment it wants to like get something big done, like, great, let's do like a big project to transform the world. No, it has to be like, okay, well, let me reinforcement, learn, train this other thing that's more agency, right? That's not directly discoursing rally with me. And then it loses control of the other reinforcement learned agency thing because that thing is just going to cheat on its tests and cheat on our tests.

**SPEAKER_01** *01:18:27*

Yeah, so that's the thing, and then also we're heading into a world where we have an ecosystem of agents where there's a decent chance that most of the power goes to whichever one is the most power-seeking.

**SPEAKER_02** *01:18:42*

Right.

**SPEAKER_01** *01:18:44*

Which is fairly contrary to being the sort of agent that is aligned and does what we want.

**SPEAKER_00** *01:18:52*

Let me give you the devil's advocate another way. So again, assume as a premise that you have this black box, which can converse just like a human expert about moral trade-offs and like what outcome is good. Okay.

**SPEAKER_01** *01:19:04*

So you have that. You can imagine building this into an AI in a way that actually does solve the alignment problem, but it is not at all straightforward. And it probably makes the AI a lot less effective if it's like checking in, uh, Hey, if I output the word bucket as the next token, is that morally okay? And then the morality module thinks for a thousand tokens and says, yep, nothing bad going on here.

**SPEAKER_00** *01:19:36*

And that's kind of just like a power limitation of like, it's really cool that we made this module human level, but at the end of the day, the real question is about like, do you want to let this sub-agent take this major irreversible action? It's just like, I guess. It's just like, it's not going to have that much intelligent insight into the matter. Bombs?

**SPEAKER_01** *01:19:56*

Right, so there's the problem of if you have an AI supervising an AI and the supervisory AI gets some really inscrutable action, what does it do with that? And this is very similar to the problem of if you have human oversight and you're asked to approve or reject an extremely inscrutable action, what do you do with that? Like if you're overseeing an AI to make sure it's being moral and not trying to take over the world and whatnot, And it says, I want to create a new medication to cure this disease. And here is a 730-step sequence of chemical reactions that I claim will produce a drug that cures some disease.

**SPEAKER_01** *01:20:42*

And I'm a human, and I don't understand chemistry that well. Is this action doing what it says it does, or is this making nanobots that will do something else?

**SPEAKER_00** *01:20:56*

Do you feel like you updated in this conversation that the part where we get the AIs to converse with us morally is actually a piece of the problem that we factored off and are probably going to finish solving, and yet it just won't help much? Did you make any update at all?

**SPEAKER_01** *01:21:14*

I think I was already kind of there. If you look at... Some of Paul Christiano's work in particular, he has a lot of essays about building structures of AIs supervising other AIs, um, that are very similar to this where, um, You would imagine the moral philosopher AI in sort of the supervisory role. Right. And then you have the actually do stuff in the world AI and a couple problems that arise. One is the relative intelligence levels of the AIs where you could have... The do-stuff-in-the-world AI propose actions that are tricky.

**SPEAKER_01** *01:22:01*

And then you have questions about how good is your mechanterp? Can your moral philosopher AI read the do-stuff-in-the-world AI's mind and catch it if it's being tricky? You have questions about what if actually both AIs have kind of weird values and they form an agreement to always approve. And then at the end, they divide up the universe between two sets of values that are both actually alien. And you have the problem that if you have a big, complicated setup of supervising AIs, this is just going to be slower and more expensive than if you don't have that. And so if you have different AI labs in a race,

**SPEAKER_01** *01:22:49*

the one that doesn't do this has an advantage in that race.

**SPEAKER_00** *01:22:53*

Right. I mean, it's like you're paying big costs and you better hope that it works and gets you some kind of good return in terms of alignment. But then even if you get the return in terms of alignment, you're still paying a cost in terms of efficiency.

**SPEAKER_01** *01:23:03*

Yeah. Okay. The world would be a lot better if the AI labs didn't feel quite so much like they're in a race with each other. For sure. We've had a fair number of fairly mundane problems that just look like, well, they were really rushed. And that is a warning sign that when the problems are not so mundane, they'll probably still feel really rushed.

**SPEAKER_00** *01:23:33*

i remember a couple years ago in an interview elias satskiver when he was at open ai he's like right now in this current stage we are in a race and i'm like what you just acknowledged that we're in a race like why don't you speak out against like the need to stop being in a race like you're just gonna accept that so okay so

**SPEAKER_01** *01:23:48*

there's a steel man which is uh 1.8 people per second are dying and um If making a superintelligence will actually work and it'll be aligned and it'll put a stop to that and then everyone can live a flourishing life forever, that is great. And if it was safe and would work, then we should restorage it. because 1.8 people per second is actually really a lot. And AI developers are mostly young, but also they have parents and grandparents. And it would be real nice to get to the glorious transhuman future with as few characters

**SPEAKER_00** *01:24:32*

Okay. I mean, we both know that that is a ridiculous argument when the stakes are the entire freaking future and the probabilities are more than single digit percent. The fact that we're talking about like, come on, man, you could get a few extra years for your current relatives. Like, I don't want to be insensitive, right, to current living people. But like, that's just insane from an expected value perspective. Yeah.

**SPEAKER_01** *01:24:53*

Well, it matters a lot what you think the doom probability is. If you think that we're currently at, eh, it'll probably work, but like 15% chance it goes wrong, then you're not only weighing that against the probability that you or a grandparent dies in the meantime, you're also weighing that against the probability that something else goes very wrong in the world that could also wipe out humanity. Yeah.

**SPEAKER_00** *01:25:20*

Yeah, I mean, if you can add five percentage points of success by delaying a year or two, at that point, it's just obviously correct to delay a year or two. And that's the kind of recommendation we make.

**SPEAKER_01** *01:25:30*

Yeah, so I absolutely agree with that. Um, or those numbers. Um, I think the people who are racing, there is some combination of they quantitatively disagree about the numbers. And also, I think a lot of them are in a mindset where they think, ah, if we build it first, it will be aligned. And if they build it first, then it will be a paper clipper. And that's obviously not the right way to think about it. But if you're in a bit of a tribal rivalry mindset and not looking at the question squarely, that is a thing you would likely conclude.

**SPEAKER_00** *01:26:15*

Yep. All right. So wrapping it up here, this may be a bit of a stretch. I want to make another connection here. So remember Eliezer Yudkowsky's coherent extrapolated volition, kind of the holy grail of what we want super intelligent AI to do for humanity?

**SPEAKER_01** *01:26:28*

Yeah, so coherent extrapolated volition is kind of a rejection of moral philosophy as it was practiced at that time. The way that people were thinking about things was that there would be some, like, simple specification of human values. And we're just trying to find what that compact mathematical object was.

**SPEAKER_00** *01:26:48*

I don't know if that was ever a claim. I never thought of it that way. I always thought that it would be a complex representation. Um...

**SPEAKER_01** *01:26:57*

So like hedonic utilitarianism, it has a pointer inside of it to this very complicated thing, which is that you point at a human and say, okay, and how happy are they? And then after you get over that pointer, then you have this very simple mathematical object. Yeah. And moral philosophy as practiced was like, you had 10 candidates for this simple mathematical object and you were debating which one it was and dueling it out. And CEV and a cluster of other essays around the same time is basically saying... Actually, it's really complicated. Not only do you have the complexity of how happy each individual person is, also the way that you combine them is complicated.

**SPEAKER_01** *01:27:44*

The true human values, not only are they as complicated as the preferences of all the people that are alive today. They also have to include the complexity of future people and also have to include all of the ways that people's thinking is going to change if they think about it more. And CEV is just a way of saying the true human values are the kitchen sink.

**SPEAKER_00** *01:28:13*

Right. Okay, so I was going to make a stretch. This probably doesn't make a ton of sense, but I just thought if you look at coherent extrapolated volition, just the fact that we have this module now that's able to discuss morality and trade-offs much like a human, I think it still needs some polish, but it's getting there. Arguably, it's like, well, we got volition. We've got AIs that are like kind of human level intelligence that have like human level optimization targets.

**SPEAKER_01** *01:28:37*

Yeah, it is a little bit encouraging, but there is one important bit of pushback, which is a paper that looked at the values in one of the LLMs. as inferred from prompts setting up things like trolley problems and found, first of all, that they did look like a utility function. Second of all, that they got closer to following the VNM axioms as the network got bigger. And third of all, that the utility function that they have seems to represent was absolutely bonkers and not an old human.

**SPEAKER_00** *01:29:13*

Yes, there's actually a Doom Debates episode about this where I go through that paper, and it is kind of striking that, like I said, it needs polish. So even though the AI will discourse with you about the value of human life, they did find that it has very clear tendencies toward valuing as a utilitarian Nigerian lives more than American lives, like significantly more. So like I said, it does need polish.

**SPEAKER_01** *01:29:34*

It does make you wonder about where they outsourced their data labeling to.

**SPEAKER_00** *01:29:40*

Right. It's like, oh, here's the problem. There's a specific question where it says which life is worth more. And somebody in Psycho clicked Nigerian.

**SPEAKER_01** *01:29:50*

Yeah. And yeah, my feeling about that is that it is one of a fairly long list of problems that if we had 10 years to work through them, we would totally fix that. And the difficulty is mostly just that we don't have long enough to work through all the problems like that.

**SPEAKER_00** *01:30:09*

Right. Okay, so the big question is your mainline Doom scenario. You said you have a roughly 50% chance of me Doom. You said it's going to be kind of close, right? It's hard to see which side is going to win, Doom or non-Doom. If we do have the Doom side, is it more likely that it'll look like a rapid foom with a lot of self-improvement and just like quickly disempowering humanity? Or... A gradual disempowerment that just looks more like slowly sucking away bigger and bigger chunks of the economy over potentially many decades. I think fairly sudden.

**SPEAKER_01** *01:30:42*

Certainly not many decades. Though in the same way that people 10 years ago didn't really think very much about the details of what the near AGI world was going to look like. I think there's a lot of interesting detail in the first hour after an agentic AGI boots up and looks around the world. And that a lot of those details provide ways for it to scale itself up near instantaneously.

**SPEAKER_00** *01:31:16*

Yeah, I'm on the same page. That's also what I expect.

**SPEAKER_01** *01:31:19*

There is a bit of a positive update in that inference compute time scaling is a thing. But one of the big threats is that an AGI with some weird goal will look around and say, well, computer security sure is fucked up and there sure are a lot of computers on this planet. If I controlled all of them, then things would be a lot easier. And then in the first hour after it takes that decision, it has scaled up a thousand X and that thousand X crosses some critical threshold somewhere. And that's the point of no return.

**SPEAKER_00** *01:32:00*

Exactly right. So I'm on the same page as you, which is like, I have to say foom is my expectation because I think the world is full of low hanging fruit of various kinds. And as humans, we're just so biased to think that the world has to operate at like a certain pace with certain things being possible. But I'm like... No, man, you know, get a little bit of intelligence there. And also you have the entire Internet with all the causal powers. Right. And think about the causality of it. Right. And if you just make a diagram of what you can push on in order to cause what? I mean, it's linked to everywhere. Right. I mean, everybody's got a smartphone that you can buzz and then coerce.

**SPEAKER_00** *01:32:33*

Right. So you've got these tentacles everywhere. Right. and you've got this intelligence, you can orchestrate everything. It's just like, you know, if Elon Musk can orchestrate self-landing rockets, maybe eventually a mission to Mars, that's just one person with one little meat brain, right? Imagine 24-7, like, running at, you know, multiple data centers with, like, many gigahertz simultaneously, like, in the pocket of every human. It's like, you don't expect a foom. Like, I intuitively very strongly expect a foom, given the affordances in our universe. Like, our universe is a playland. Right. Spoo. Sorry, I'm on a rant here. But like the fact that human beings were able to engineer something like a modern

**SPEAKER_00** *01:33:11*

smartphone to me is ridiculous. And it just shows that the universe is like easy mode for intelligence.

**SPEAKER_01** *01:33:17*

So the usual counter argument is something, something you need a lot of iteration and iteration takes time. So, for example, making the modern smartphone didn't happen all at once. There were, in fact, many generations of building a chip fab and going through the process of optimizing its yield. I think that argument... has something directionally to it. Like if an AI is trying to go all out and take control of everything so fast that it outraces anything else that would try to response to it. Maybe if an AI takes over every data center at once, then somebody notices and shuts off power to all of those data centers. But maybe it takes 15 minutes for them to notice and in that time it's already too late.

**SPEAKER_01** *01:34:07*

But if you need 10 rounds of running experiments on your proteins before you can make nanobots, then that will take way more than 15 minutes. So that would be the argument there.

**SPEAKER_00** *01:34:18*

Yeah, you're playing devil's advocate, but I think you fully share my intuition, right? Now we're pants down.

**SPEAKER_01** *01:34:23*

I think the counter argument is that you can just do a heck of a lot in silico, as they say, in simulations. And that's enough, not for any deep philosophical reason about where the limits on computation are, but just the detail of the world we find ourselves in is that it's a pretty fragile world.

**SPEAKER_00** *01:34:48*

Exactly. I'm just in awe that smartphones exist and were built by humans. The fact that the laws of physics allow a smartphone to exist in that form factor, with that kind of screen, with those kinds of radio communication powers, I just can't believe it. Even me as a child couldn't believe it in the same lifetime. Um...

**SPEAKER_01** *01:35:09*

Well, I mean, you could have gone back all the way to 1970 and looked at the trend and say, eventually people are going to have smartphones. And it was predictable.

**SPEAKER_00** *01:35:19*

Yeah, yeah. And the point I want to make on it isn't like what humans can do at a given time. It's more like the universe is engineerable. And all those people who are like, what about chaos, man? You know, you can't put the butterfly effect. AI can never colonize galaxy. It's like the iPhone exists and it was built by humans.

**SPEAKER_01** *01:35:36*

So if you do the thought experiment, I'm in the AI's shoes. And if I... take control of more gpus then i can make more copies of myself i don't know sort of plot out a strategy that gets from here to taking over the world if i run that mental simulation um and it's like a robin hansen style m where it's uh simulating my brain but at a compute efficiency that makes it comparable to an llm then i'm like Okay, well, I can think of 20 strategies and not all of them would work, but by the time I've got a thousand copies of me thinking about it for a year, I can definitely do this. But the thing is that when I stimulate myself in that role...

**SPEAKER_01** *01:36:24*

Um, I am simulating a bunch of capabilities that not everyone has. And I think if my mom was a Robin Hanson style M and a data center with the self copying ability and it was told to take over the world, it would look more like auto GPT flailing at things and less like a phone. And I think. A lot of people run this mental simulation. It doesn't work out basically because in the simulation, it's sort of subcritical.

**SPEAKER_00** *01:36:55*

Well, sometimes I think people who have a low IQ are in the best position to intuitively imagine what's going to happen because they have more experience dealing with agents that are like hopelessly smart relative to them. Yeah.

**SPEAKER_01** *01:37:09*

So the slightly insulting term for the people in the worst cognitive position is midwits. people who can't quite model people as qualitatively smarter than themselves because the gap isn't that large. Exactly. But then they also can't model themselves as solving the problem because actually the gap is that large.

**SPEAKER_00** *01:37:33*

It's a little bit like Dunning-Kruger, right? We're so smart that we realize how dumb we are relative to superintelligence.

**SPEAKER_01** *01:37:38*

I do want to clarify that in the actual Dunning-Kruger study, the self-assessments were monotonic in true performance.

**SPEAKER_00** *01:37:47*

Yeah, okay, fair enough.

**SPEAKER_01** *01:37:49*

Oh, man. I think computer security in particular is actually quite important and that people's beliefs about what the computer security situation is like are systematically wrong in a direction that makes them underestimate how bad things are.

**SPEAKER_00** *01:38:06*

Yeah. Can you elaborate a little bit?

**SPEAKER_01** *01:38:14*

Okay, so when people are talking about super intelligent AI takeover scenarios, they're like, okay, and now it takes over all of the data centers at once instantaneously and it controls all the GPUs. And you're like, that's super hard. It probably doesn't start out that intelligent, even if it gets that intelligent eventually when it has lots of resources. And it takes a long time to think and so on and so on. And I'm like, actually, I think that if I personally worked on this for a year, I could take over all of the data centers and run my GPU job on all of them. And definitely there are a large number of organizations, uh, most obviously intelligence agencies,

**SPEAKER_01** *01:38:57*

but also just lots of random smaller groups that have this capability sitting around in their back pocket. Um, and it's just not as hard as it should be.

**SPEAKER_00** *01:39:09*

Exactly, right. And that is just a special case of the many ways in which the world has its pants down, ready for the taking. Yeah. All right. So we strongly agree on that summary. Yeah. I think we both agree that they could because we both agree that it's in the nature of computer security and always has been. Maybe it'll change one day, but it's always been in the nature of computer security that you can't really defend against a determined nation state level actor. Like there's just no way to actually secure the system. You can just try to like disconnect it and just have like layers and make it sufficiently hard and make it like likely enough that some log will show you

**SPEAKER_01** *01:39:46*

something good. It's more of a civilization failure than a fundamental impossibility. There is a possible world in which software quality is much higher. We might even be able to navigate to that world with AI coding assistants, and you just don't have remote code execution vulnerabilities being discovered all that often. Part of my worry is that each time AI gets better at computer security tasks, it creates a new acute risk period. There's a software tool called AFL Fuzz. It is a profile guided fuzzer. And what it does is it generates a random input for some piece of software that

**SPEAKER_01** *01:40:32*

you're testing, runs the software with that input. and observes which assembly instructions get run. Then it mutates that input, runs it again, and builds up a library of inputs that try to access every part of the program that's being tested. And anytime it finds an input that causes a crash, that's typically going to be a memory corruption security vulnerability. When this tool was created, there is a period of time as people hooked this tool up to a lot of different old C code bases and discovered security vulnerabilities.

**SPEAKER_01** *01:41:17*

And in the time between when the tool became available and when all of the important code bases had been tested this way, remote code execution vulnerabilities were being found very, very often. Um, The analogy there is, okay, now you teach an AI to read code bases looking for security vulnerabilities. The reason you're doing this is you want to get everything, all of the vulnerabilities found and patched so that the next AI won't be able to exploit them. And this creates a very similar period where you now have AI is looking for security vulnerabilities and they are getting fixed. But there's a temporary period of greatly increased computer security vulnerability

**SPEAKER_01** *01:42:07*

in between when this search for vulnerabilities starts and when the things that it can find run out. And this could repeat multiple times as the AIs get better.

**SPEAKER_00** *01:42:21*

Yeah, no, for sure, for sure. I think we agree that that's going to happen, and I think we both also think it's even more likely to happen that the AI will just build up a bunch of advantages in, like, the first day that it's, like, let loose.

**SPEAKER_01** *01:42:34*

Yeah, I'm... One of the things that is a little bit tricky to think about, but I think is fairly important, is if you imagine a super intelligent AI doing a scheme, you might be like, okay, well, that scheme, it could work, but probably not. And then you come up with another idea for a scheme, and you're like, yeah, that one probably won't work. And it's tempting to imagine the AI choosing the one best scheme and trying only that one. But in fact, it scales horizontally and it can try many schemes concurrently.

**SPEAKER_00** *01:43:14*

Exactly. And we also know from real life that if you try a thousand schemes and all of them have like a 1% chance of working, it is common in real life for crazy schemes to work. Like, you know, 1% is very different from zero.

**SPEAKER_01** *01:43:28*

There's one more piece of the argument that I think it's probably important to cover, which is why, given something is a goal optimizer that goes hard, is it actually going to take over the universe and kill people? Like, why is that the converging incentive as opposed to negotiating with humanity or something like that? So the thousand-foot view answer is... Any goal that is sort of unbounded in scope wants all of the resources. Like if you want as much compute as you can get, then, well, you cover the Earth. I have heard people say, well, look, the universe is really, really, really big.

**SPEAKER_01** *01:44:17*

compared to the Earth. Why not just take the rest of the universe and leave Earth to us as a nice thing that isn't actually that much in terms of quantity of resources involved? And there is one very unfortunate detail about the universe. which is that in the first moments as a superintelligence is being born, resources that are on Earth are worth much, much more than resources in the rest of the universe. Because any time that you delay before sending out colonization probes to other galaxies because of the... Cosmic inflation means entire galaxies of resources are lost.

**SPEAKER_00** *01:45:00*

Exactly. Like one cubic meter of Earth could be worth like an entire solar system on the edge of the universe.

**SPEAKER_01** *01:45:08*

Even more extreme than that. Could be worth like a thousand galaxies.

**SPEAKER_00** *01:45:14*

Exactly. So humans are asking like, hey, just give us like 10% of Earth. And they're like, hell no. Get out of here. Okay. So to recap our position on mainline Doom scenario, we have updated on the existence of these powerful modules that can... talk about moral trade-offs comparable to how humans can do. Specifically, we rule out things like we build this AI and it just never was able to model what we want. So we've eliminated that particular class of failure mode. But we think most of the concern is left because we think most of the concern is letting ourselves and agents that talk like ourselves still get a handle on these reinforcement-optimized,

**SPEAKER_00** *01:46:00*

super-intelligent goal optimizers, like just because both we and these other LLMs can competently discuss morality and trade-offs and values, we still think that the team of us plus these friendly AI talkers is still going to get screwed and cheated on by these hyper-optimized goal-achievement You know, separate AIs where their goal wasn't to like predict the next token and talk more like us. Their goal was optimized to the task. But in the process of getting the task, they like trick us and screw with us. Like that's where we think the main disconnect to alignment is likely to still happen in the near future as these kind of optimizer AIs become super intelligent.

**SPEAKER_00** *01:46:38*

And we do expect instrumental convergence to happen. And we do expect rapid foom to most likely happen. And the hope we hold out is just that we can like muddle through and somehow build infrastructure to like make this connection to optimizers go smoothly and controllably, but we don't really see how.

**SPEAKER_01** *01:46:56*

And that seems mostly right. I want to make a couple small deltas. So delta one is that while we do have systems that we can talk to about human values and all philosophy, and they seem to mostly understand when we actually look at them in detail, the values that we find are a bit more alien than current human values. And even if they weren't, there's still the extrapolated part of coherent extrapolated volition, where if you freeze in place humanity's values as they are now, then you've got galaxies preying towards Mecca, and that's super lame. And also they love death because of afterlives and various incoherences.

**SPEAKER_01** *01:47:47*

The second pushback is that I think the rise of goal-directedness in AIs is not going to be like a separate class of AIs. That's distinct from the ones that are just nice chatbots that can talk about philosophy with us if we want, but can't make it to the end of Pokemon. I think this goal-directedness is going to wind up baked into... basically all of the AIs that are used in practice, which creates an awful lot of opportunities for AIs to decide to go hard on a goal. And by doing so, if they're either too smart or in a particularly key position, fuck everything up.

**SPEAKER_00** *01:48:34*

Yeah. And I want to make it clear, we both agree that our mainline doom scenario is so bad that we're left with like less than 1% of the amount of value that's in today's universe. So we're talking like really bad doom. We're not talking about like partial doom where we get some of what we want.

**SPEAKER_01** *01:48:52*

1% is a huge number. I would be extremely happy if we got to keep 1% of the universe.

**SPEAKER_00** *01:48:58*

Well, actually, I'm not talking about 1% of the universe. I agree that's a huge number and that's way more. than what we have today. I'm saying we're so pessimistic that we even think the amount of value in our timeline today in 2025, we're not even going to keep most of that.

**SPEAKER_01** *01:49:11*

Yeah. The mainline scenario is that everyone dies in the same minute.

**SPEAKER_00** *01:49:18*

right exactly so it's a very pessimistic scenario like worse than gradual disempowerment although maybe that ends up being really bad like so even though we've had this discussion we've talked about like maybe somehow things will still work like i think it's important to clarify that we're both pretty damn pessimistic

**SPEAKER_01** *01:49:32*

about what's likely to happen yeah there's a lot of people who are mildly negative about ai who are like But what about jobs? What if it increases inequality in the economy? I just want to be clear. No, we're talking about literally everyone dies. And if you're a politician, if you're a politician listening to this, then you might have been conditioned into ignoring things by catastrophizing environmentalists. But we are not catastrophizing environmentalists. We are being very literal.

**SPEAKER_00** *01:50:03*

We're catastrophizing computer scientists. And as we know, everything is computer. Yeah, so literally we're all going to die potentially in the same minute, and our timeline for this happening is something like a few years, maybe a decade.

**SPEAKER_01** *01:50:18*

Timelines are hard. Things often take longer than you expect. And if you say there's a 25% chance of it happening in a year, then a year from now, people will be like, he said, one year. And it's like, but 75% longer than that. But we are not talking about generational timescales. We are talking about within at most the next decade.

**SPEAKER_00** *01:50:48*

Yep, and there can be an element of surprise where even today some lab is an extra few months ahead of things more than they let on and the foom is already starting within their lab. Uh,

**SPEAKER_01** *01:51:01*

I think it's probably not happening already, but man, there are enough warning signs that it can't be ruled out. Mm-hmm.

**SPEAKER_00** *01:51:13*

All right, Jim, thanks for coming on and talking this through with me. I think this has been pretty enlightening to straighten out what I think is the most likely scenario, because often it presents itself to me as like, you know, a jumble of risks, like so many ways to fail. It's hard to imagine succeeding, but it's nice to straighten out like, OK, but if you had to pick one way to fail, what is the mainline way to fail? I think we did a pretty good job of hashing it out. And I'd love to know what other commenters think. And if other guests want to come on the show and give me their own mainline scenario, that is what we're here to do on DuneRates.

**SPEAKER_01** *01:51:43*

Haven't even gotten into all of the second order scary stuff that can happen. Maybe we have agents that aren't directly agentic, but they have optimizers inside them. That's a whole thing.

**SPEAKER_00** *01:51:59*

All right. Sounds like a round two is in the cards. Jim Babcock, thanks very much for coming on Doom Debates.

**SPEAKER_01** *01:52:06*

Thank you for hosting.

**SPEAKER_00** *01:52:08*

Big thanks to Jim Babcock. By the way, you can see me and Jim in person. If you come to the Less Online conference, just go to httpsless.online. You can learn about that conference. It's in Berkeley at the Lighthaven campus on May 30th to June 1st. Hope to see you there. There were a few points about my mainline doom scenario that I didn't get a chance to touch on with Jim. So I'm going to be making a separate monologue episode talking through those, and that'll be coming out later this week. If you're enjoying Doom Debates and generally want to support the show, it's as easy as smacking the subscribe button on YouTube and also going to doomdebates.com,

**SPEAKER_00** *01:52:49*

typing your email address in that substack pop-up that comes up, and then you'll be subscribed to my substack, and then you'll be two for two supporting the show, making sure you get all the different content that I put out across the different channels. If you subscribe to Substack and you haven't scrolled into some of the deep archives, check it out. There's an episode where I actually go on Dr. Phil last year. I think you might enjoy that one. I talked to Mainstream America about AI Doom, albeit briefly. Thank you for helping out with the subscriber count, and I look forward to seeing you next time on Doom Debates.

Source: https://lironshapira.substack.com/p/the-most-likely-ai-doom-scenario#transcript
