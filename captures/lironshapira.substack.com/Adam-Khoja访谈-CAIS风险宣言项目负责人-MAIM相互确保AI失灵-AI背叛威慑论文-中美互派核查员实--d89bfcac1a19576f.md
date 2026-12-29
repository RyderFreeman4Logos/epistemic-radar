# Summary

Adam Khoja是大二时主导2023年CAIS风险宣言的项目负责人，Manifold AI预测榜第二。他在访谈中阐述MAIM（相互确保AI失灵）、CAIS新论文《AI背叛威慑》——对手会渗透、颠覆或夺取AI忠诚；并主张中美互派核查员进入对方实验室，即可实现国际AI减速，因为核武器核查已证明可行。他的末日概率约40%，Liron约50%；分歧在于理论对齐与实证路线、MIRI与实验室。

Source: https://lironshapira.substack.com/p/usa-and-china-will-each-be-betrayed#transcript


---

Adam Khoja is a top AI forecaster who led the 2023 Center for AI Safety statement that shattered the Overton window on AI extinction risk. We cover his background, Mutual Assured AI Malfunction (MAIM), his new paper on AI betrayal, and whether Yudkowsky’s theoretical alignment research was a dead end.

Then Adam makes the case that an international AI slowdown is within reach today. All it takes is US and Chinese auditors inside each other’s AI labs. It worked for nuclear weapons, so why couldn’t it work for data centers?

Adam puts his P(Doom) at 40%, right next to my 50%. The real disagreement is how we get out of this: theory or empirics, MIRI or the labs. Enjoy the ride.

# Watch on YouTube

# Timestamps

00:00:00 — Cold Open

00:00:36 — Introducing Adam Khoja

00:02:45 — Leading the Statement on AI Risk as a Sophomore

00:10:17 — The Statement Leaked on Manifold

00:15:11 — Mutual Assured AI Malfunction (MAIM)

00:24:58 — Is Frontier AI Harder to Hide Than a Nuke?

00:32:09 — The AI Deterrence Escalation Ladder

00:36:10 — What’s Your P(Doom)?™

00:38:01 — Where Adam Departs from Yudkowsky

00:42:30 — Liron Explains Intellidynamics

00:47:26 — Neats vs. Scruffies in Deep Learning

00:55:27 — AI Deterrence by Betrayal

01:01:52 — Subversion vs. Overt Co-option

01:05:34 — Could the Government Seize the Labs’ AI?

01:07:29 — The Offense-Defense Balance of AI Security

01:12:46 — An International AI Slowdown Is Ready

01:15:51 — Does Adam Support PauseAI?

01:16:37 — “We’re All Already Spying on Each Other”

01:19:28 — Airstrikes on Rogue Data Centers

01:24:23 — Safety Research During a Slowdown

01:27:54 — Governance Over Technical Research

01:31:14 — Join the Center for AI Safety

# Links

Adam Khoja (personal site) —

https://adamkhoja.com/

Adam Khoja’s Substack —

Adam’s July 2023 Manifold market — “Will OpenAI’s Superalignment project produce a significant breakthrough in alignment research before 2027?” —

Center for AI Safety — careers / job board — [https://safe.ai/careers](https://safe.ai/careers)

Statement on AI Risk (Center for AI Safety, May 2023) — the one-sentence statement Adam project-led, with full signatory list — [https://safe.ai/work/statement-on-ai-extinction-risk](https://safe.ai/work/statement-on-ai-extinction-risk)

“Superintelligence Strategy” — Dan Hendrycks, Eric Schmidt & Alexandr Wang (Mutual Assured AI Malfunction / MAIM) —

https://www.nationalsecurity.ai/

“AI Deterrence by Betrayal” — Adam Khoja, Aiden Kim et al. (CAIS, 2026) —

https://www.aibetrayal.com/

“An International AI Slowdown Is Ready Whenever Politicians Are” — Adam Khoja, AI Frontiers —

Pause Giant AI Experiments: An Open Letter (Future of Life Institute, March 2023) — the “Pause letter” that preceded the CAIS Statement — [https://futureoflife.org/open-letter/pause-giant-ai-experiments/](https://futureoflife.org/open-letter/pause-giant-ai-experiments/)

Introducing Superalignment (OpenAI, July 2023) — Ilya Sutskever & Jan Leike’s four-year goal — [https://openai.com/index/introducing-superalignment/](https://openai.com/index/introducing-superalignment/)

Pacing the Frontier — the 2026 letter signed by 1,100+ frontier-lab employees —

https://www.pacingthefrontier.com/

Why Iran targeted Amazon data centers (The Conversation) — the precedent Adam cites for strikes on compute — [https://theconversation.com/why-iran-targeted-amazon-data-centers-and-what-that-does-and-doesnt-change-about-warfare-278642](https://theconversation.com/why-iran-targeted-amazon-data-centers-and-what-that-does-and-doesnt-change-about-warfare-278642)

Anthropic says Trump admin has lifted export controls on Claude Fable 5 and Mythos 5 (CNBC) — [https://www.cnbc.com/2026/06/30/anthropic-says-trump-admin-has-lifted-export-controls-on-claude-fable-5-and-mythos-5.html](https://www.cnbc.com/2026/06/30/anthropic-says-trump-admin-has-lifted-export-controls-on-claude-fable-5-and-mythos-5.html)

Mark Zuckerberg — “Personal Superintelligence” — [https://www.meta.com/superintelligence/](https://www.meta.com/superintelligence/)

Resolution — the theory-plus-empirics alignment org Adam is excited about —

https://resolution.org/

Rationality: From AI to Zombies — Eliezer Yudkowsky’s Sequences —

https://www.readthesequences.com/

Robin Hanson — Futarchy: Vote Values, But Bet Beliefs (prediction markets as decision processes) — [https://mason.gmu.edu/~rhanson/futarchy.html](https://mason.gmu.edu/~rhanson/futarchy.html)

The OpenAI–Hugging Face Incident — original Black Hat USA 2026 talk —

OpenAI’s Model Just ATTACKED Them — the Hugging Face hack breakdown —

Robin Hanson vs. Liron Shapira: Is Near-Term Extinction From AGI Plausible? —

# Transcript

## Cold Open

**Liron Shapira** *00:00:00*

Mitigating the risk of extinction from AI should be a global priority alongside other societal-scale risks such as pandemics and nuclear war.

You’ve probably heard that statement before. It’s signed by Geoffrey Hinton, Yoshua Bengio, Sam Altman, Ilya Sutskever. Well, today, we’re going to be talking to the project lead whose job was to get all these important people to sign it and shepherd the project through. Adam, I hail you.

## Introducing Adam Khoja

**Liron** *00:00:36*

Welcome to Doom Debates. Mitigating the risk of extinction from AI should be a global priority alongside other societal-scale risks such as pandemics and nuclear war. You’ve probably heard that statement before. It’s the famous 2023 Center for AI Safety statement on AI risk signed by Geoffrey Hinton, Yoshua Bengio, Demis Hassabis, Sam Altman, Bill Gates, Ilya Sutskever, Igor Babuschkin, Shane Legg.

I could go on and on. This is a who’s who of people who have the faintest inkling about AI x-risk, and they all signed the statement back in 2023, all thanks to the initiative of the Center for AI Safety. I ask almost every guest about it here on Doom Debates. Well, today there’s not much to ask because we’re going to be talking to the project lead at the Center for AI Safety, whose job was to get this letter out there, get all these important people to sign it, and shepherd the project through.

I’m very excited to be talking to Adam Khoja, a technical researcher who has worked with the Center for AI Safety for three years. He completed his degree from UC Berkeley just last year in 2025 with a double major in math and computer science. Hey, same thing as me. Good stuff. By the time he graduated, he’d already made a significant impact in AI safety.

We’re gonna be diving more into the letter that he was the project lead of. He was also closely involved in the creation of “Superintelligence Strategy,” a paper that introduced the world to mutually assured AI malfunction. We’re gonna talk about that soon. And he also scaled up SPAR, which is one of the country’s biggest AI safety research programs for active college students.

A few more facts about Adam. He’s a top forecaster who ranks number two all time by profit in prediction markets on AI on Manifold. And notably, just like all of you, he’s a frequent listener to this show, Doom Debates. We’re gonna learn all about Adam’s AI and geopolitics research, his new paper on AI betrayal, and his case for why slowing down AI capabilities is actually a national security win-win.

Man, this is gonna be a very dense, substantive episode. Adam Khoja, welcome to Doom Debates.

**Adam Khoja** *00:02:44*

It’s great to be here.

## Leading the Statement on AI Risk as a Sophomore

**Liron** *00:02:45*

Adam, I hail you because I consider the CAIS letter, the letter from 2023, to be one of the single biggest accomplishments in the field of AI x-risk mitigation, specifically raising mutual awareness. Building common knowledge that AI x-risk is high. I feel like you guys really threw a brick through the Overton window back in 2023. Is that how you see it?

**Adam** *00:03:11*

Yeah, I definitely think that there was some arbitrage that needed to happen between views that were pretty commonly held in the Bay Area and among people who were working on AI and the broader public, and just getting this scale of risk on the map. That made a lot of things that happened afterwards easier.

**Liron** *00:03:31*

And you were the project lead for the letter, and you did it while you were an undergraduate at UC Berkeley, correct?

**Adam** *00:03:36*

Yeah. So I just finished my sophomore year of college and was going to be sticking around in the Bay Area for a few extra weeks. And I was already kind of working with CAIS on a textbook that they were writing and some other projects, and they just reached out and were like, “We are very capacity constrained on this. We think it’ll be pretty promising. Could you take a look and maybe see if you can work on it?”

And then I worked with them for a few days, and they were like, “Actually, can you lead the rest of this?” And so it was a few weeks sprint from there until we released the letter.

**Liron** *00:04:13*

The point of this CAIS letter, as I remember it, is that before 2023, it wasn’t even acceptable for people like Bill Gates to be like, “Yeah, you guys know AI might literally kill everybody. This is not a drill. The way that it’s rising in its intelligence, we may be powerless soon. All hands on deck here. This is actually an emergency for our species. Our species kind of is diagnosed with a terminal illness.”

But these kind of conversations, they just had no place in the public sphere. This is what we mean by being outside the Overton window. And the brilliance of CAIS’s strategy was you guys didn’t put out a big letter saying, “Here’s all these points.” You were literally like, “Look, let’s just break through with one sentence.” The most basic one sentence — “Hey, this is an existential risk.” What’s the minimum we can do? Is that how you thought about it?

**Adam** *00:05:00*

I mean, I feel like the process was anything but basic in terms of actually selecting the very specific wording that would both be something that people would agree with and then also get across the right idea. So giving people a sense of the scale that we’re talking about — pandemics, nuclear war. We also put some effort into thinking about public reception, so polling with variants of the statement and then seeing what would perform best.

And then by the time that we were sprinting on actually getting signatories, we had locked in the wording of the statement, and it was mostly a matter of thinking strategically about not just, is this something that people will agree with in the abstract if we’re asking them to sign, but also building this snowball effect where some people may only sign if other people have already signed, and just thinking about the dynamics there. It ended up being quite an interesting optimization problem, all this.

**Liron** *00:06:04*

You don’t have to comment on this, but in retrospect, the few people who come to mind — Yann LeCun, certain prominent investors like Andreessen Horowitz — who wouldn’t be caught dead signing this thing. In retrospect, I feel like it’s already like, really, guys?

I feel like we’re getting close to the point where even the last holdouts, the Yann LeCuns and the Andreessen Horowitzes — I can imagine them signing it. It would be interesting to go to a Robin Hanson who said that his P(Doom) is way less than one percent, and be like, “At what point in the singularity will Robin Hanson finally admit, ‘Okay, yes, it was a significant risk that we had to spend a lot of effort mitigating at the very least.’” Do you think it’s aging well?

**Adam** *00:06:39*

Yeah, I think so. I mean, at some point, it’s less about — I think it’s quite likely that we’ll look back on this period and think that this was a huge priority that we should have been working on, whether or not we did so successfully.

But it matters more what the effect is at the time when it’s released. It’s hard to remember actually, even though it’s only been three years ago — as you were saying, there was quite a significant social stigma around talking about extinction risk from AI. It was something that only a smaller community was doing. It was something that they were taking flak for. It was definitely in the larger tech sphere something that you wouldn’t hear about on its own, basically under any circumstances.

There were academics like Stuart Russell, who spoke about how they were basically harboring this very significant worry for years and years before they were able to comfortably speak about it, or at least broach the topic. And I think that most of the legacy around the statement won’t be around whether it was true or not, but whether it catalyzed a shift in people’s thinking and what was acceptable to talk about.

**Liron** *00:07:55*

Exactly. It’s hard to remember this now, but the line that a lot of people would go with in 2023 when I was on social media is they’d say stuff like, “Foom is fake. #foomisfake.” Foom and recursive self-improvement. And the accelerationists and the tech investors would say stuff like, “I talk to the real experts, okay? The real experts never care about existential risk. That’s just this fake thing. But everybody who knows what they’re doing just knows that it’s a stochastic parrot, and you have to separate the real engineers at the coalface close to the ground compared to the speculators who are just the prophet of doom.”

There was so much character assassination, whereas today everybody’s like, “Yep, we’re working on recursive self-improvement. It’s coming up ahead, and the AIs are truly intelligent.” We’ve moved so far, it’s hard to remember how much you guys helped shift the Overton window.

**Adam** *00:08:46*

Yeah, and then in the same vein, I’m more optimistic than I was that further shifts can happen in terms of people’s attitude towards what’s happening, and maybe we’ll get into this when we’re talking about the geopolitics of AI.

**Liron** *00:09:00*

CAIS strikes me as a very competent organization. They find people like you, clearly very good on the technical side, studying computer science and math, but then also you could manage a project. You could make stuff happen in the real world. You could drive outcomes. Is that kinda who you are?

**Adam** *00:09:16*

Yeah, I think so. Just getting a clear sense of where we were at already, and then jumping in and... I mean, I’d never done anything like it before. Definitely it’s a far cry from what I’d done before that, but there was a lot to learn, and I feel like we did a good job.

**Liron** *00:09:32*

In terms of impact, I feel like that letter was such a huge win. And you’re like, “Yeah, I’m just in college. I got some free time. Let me just drive this letter,” which in my mind is changing the world. It’s so good. Well done. You banked a great influential win at age 20.

So from there, where do you go? We’re gonna talk about your other research. That’s how you see your progression — you’re just doing research now?

**Adam** *00:09:54*

Definitely research was a big part of, and is a big part of the work I do. I think that actually research in some respects is less important than it used to be on a bunch of worldviews that we might talk about. But ultimately, I think that my focus now is more directed towards the political, geopolitical side, and then also I think public engagement is really important.

## The Statement Leaked on Manifold

**Liron** *00:10:17*

Just going back to your background, you’re number two all time on Manifold’s AI Profit leaderboard. How did you first get into prediction markets?

**Adam** *00:10:25*

It’s a pretty funny story, actually. One of the things we were doing when we were working on the open letter was trying to prevent leaks as best as we could. We mostly succeeded. I think the main way that we failed was the open letter actually leaked through Manifold markets. Someone made a market saying something like, “Will there be another significant open letter?” Because there had already been the Pause letter a few months earlier before June or something like that.

And we were planning to release the letter in late May, and we did ultimately release it. And so people were inside trading on that market who knew that the letter was happening, and we considered this to be a leak and were pretty upset about it.

**Liron** *00:11:16*

What was the name of the market? What was it saying? Somebody will release some kind of letter?

**Adam** *00:11:20*

I forget the exact wording, but basically something that was an oddly good description of the project we were working on, that someone would only make that market if they knew what we were working on, and it basically got leaked.

**Liron** *00:11:33*

That’s so dick.

**Adam** *00:11:35*

Yeah. I mean, we asked the Manifold people if they would take down the market, and they were like, “No, but we could obfuscate it.” In any case, I don’t think it ended up making a big difference in the grand scheme of things, and we mostly succeeded in preventing leaks.

But in the back of my mind as this was happening, I was focusing on the letter, and once it was over I was like, “Actually, wait, I do wanna check out this Manifold thing. This seems interesting,” and kind of got into prediction markets from there. And then also read about some of the thinking or work that underlied it, so some of Robin Hanson’s work on the longer-term potential of prediction markets as decision processes that can guide larger institutions. So yeah, definitely became interested in it from there, and then mainly focused on AI timelines and forecasting.

**Liron** *00:12:22*

I’ve heard that one of your passions is operationalizing prediction markets. Do you have a particular example where you’re kind of pushing the frontier of operationalizing prediction markets?

**Adam** *00:12:32*

One that I’m kind of proud of was as soon as the superalignment team was announced, I sat down and asked myself, what would it actually mean for the superalignment team to be doing a good job or succeeding?

**Liron** *00:12:47*

This is 2023, right, when Ilya Sutskever and Jan Leike from OpenAI were like, “Hey, we’re not just doing alignment where we’re trying to get the AI model not to lie to you. We’re also doing superalignment, where we’re laying the groundwork for once you have a recursively self-improving superintelligence, how do you get that thing not to go rogue and kill everybody?”

So they made a distinction, which was very important. I’m like, what the heck? OpenAI is being honest about this distinction. What is going on? And then it turned out what was going on was a rift where Ilya ended up leaving, and there were all kinds of problems. So I correctly noticed that something was very weird that OpenAI would even admit that superalignment is a problem, and I guess you noticed that superalignment was doomed to fail.

**Adam** *00:13:25*

I at least wanted to give them a chance by operationalizing what I thought it would mean for them to make progress on the problem. And so I was thinking of what would be some examples of breakthroughs that would be to alignment as the transformer was to capabilities, and proposed some examples in an operationalization.

And I think to my knowledge, none of my examples have been met yet, even from the broader alignment community and then obviously not from the superalignment community because it was disbanded. But I think that in some senses speaks to us continuing to struggle with actually getting a handle on this problem.

**Liron** *00:14:05*

The funny thing is that I remember back in 2023, OpenAI never announced how to operationalize their success, but they did announce kind of half informally, “Yeah, we’re setting ourselves a deadline of doing this in four years,” even though they’re not super clear on what “this” is. And then it’s like, okay, well, we’re already three years in, and everybody’s just admitting that it’s hopeless, and we can’t help rushing forward. That seems to be the new consensus.

**Adam** *00:14:32*

I think it’s interesting that a lot of people in the labs have kind of — maybe as of before a month ago at this point, there was the Hugging Face incident. Yeah, as of a month ago, people may have expressed more confidence that we were getting closer on the alignment problem, expressing confidence that actually, yeah, maybe we can do recursive self-improvement safely.

And I think that now there are new doubts as to whether we had actually been making progress on the problem versus papering things over.

**Liron** *00:15:01*

I think you and I are on the same page that the companies are laundering this concept of AI alignment. They’re laundering their capabilities work by talking about alignment.

## Mutual Assured AI Malfunction (MAIM)

**Liron** *00:15:11*

Let’s talk about the superintelligence strategy paper that CAIS put out a little while ago. You’re acknowledged as a contributor in that. The central concept there is called MAIM, M-A-I-M, which stands for Mutual Assured AI Malfunction, and it’s kind of an analogy to mutually assured destruction. That seems like a key concept, and that’s part of CAIS’s strategic thinking about how the geopolitics of AI are gonna play out — it’s gonna be all about mutual assured AI malfunction. Explain what that means.

**Adam** *00:15:43*

I guess maybe I would even point to an even broader circle of ideas, which is AI deterrence. Under what circumstances are states or other actors interested in intervening on the development or deployment of other actors’ AI systems?

I think it’s really easy to establish that that incentive might be really strong. If we think about future AI systems as being central to geopolitical power, then states are going to have an interest in making sure that the capabilities gap between them and other actors is as small as possible. And then also they may be interested in subverting the AIs of other actors so that those AIs act in their interests.

So there are a bunch of ways that if you’re the developer of an AI system, you might be worried that you’re going to face intervention from other actors.

**Liron** *00:16:40*

So if I understand correctly, you’re starting with a scenario that there’s an AI arms race. Let’s take the US and China, the two that are in the lead. So we’re both building AI as fast as we can. That’s kind of the case today, maybe not with full government support, so maybe there’s another notch that we can turn on the dial, but we’re certainly getting there.

And then your observation is that you think we’re both vulnerable to having the other party slow us down, potentially set us back a lot. And because of that, there’s this dynamic where it behooves us to start cooperating because we know that we could both really mess up the other guy. Is that basically what MAIM means?

**Adam** *00:17:16*

I would kind of distinguish between unilateral and multilateral deterrence. In the unilateral case, you can ask, setting aside the possibility for cooperation or if that’s off the table for whatever reason, do states nonetheless have an interest in slowing down their rivals’ capabilities development or preventing them altogether if they can? The answer there is definitely yes if states end up seeing this development as existential to the existence of their state or even just as a top national security priority, which they likely already do.

And then if you’re moving from there to the possibility for international cooperation, that really stabilizes the dynamic. You might still say, “Hey, it’s in our interest not to have vastly weaker AI capabilities than our strategic rival, and they also don’t like the destabilization that comes from other actors being desperate to slow them down. So what if we made an agreement to keep at least a controllable gap between capabilities?”

So MAIM is compatible with international cooperation, but it’s also not necessary.

**Liron** *00:18:27*

Help me understand the game theory here, because to me it seems intuitive that if you just care about winning for your own side and you don’t realize how big of an existential threat AI is even to your own side — the bomb is going to explode under your own bunker or whatever, that’s the analogy I would use. If you don’t realize that and you think you’re in a race to win, let’s say US against China, isn’t the intuitive strategy just to build as fast as possible because the faster you build, the faster you can use it for defensive purposes? So how does MAIM undermine that game theory?

**Adam** *00:19:00*

If you are interested in building superintelligence and you’re pretty sure that no one is going to want to try and stop you, then maybe you are in the clear, especially if you don’t think that misalignment is a big issue.

I think once you start thinking about deterrence dynamics, that really complicates the picture. I would broadly define deterrence as the process of changing another actor’s actions by shaping their incentives. If other state actors realize their incentives — that, hey, we might actually have our geopolitical power severely undermined or maybe even toppled altogether if another actor is way ahead of us in AI capabilities and, for instance, is able to do autonomous R&D to develop a huge military advantage, or to undermine nuclear deterrence — then that becomes really serious for us. We need to act such that they cannot develop that large of an advantage.

And so if you are the actor who is developing powerful AI systems and you expect other actors to be reacting in a severe way or seeing it as a threat to their sovereignty, then you should be worried that your attempts are going to be countered.

**Liron** *00:20:15*

Just playing devil’s advocate here, ‘cause I’m also not sure where I stand — isn’t the optimal strategy to kind of put up a smoke screen and sow confusion and be like, “Yeah, we don’t know what we’re doing. Don’t worry about us.” But then meanwhile you’re like, “Go, go, go,” race.

And again, this is if you don’t care about existential risk for all of humanity. If you’re just racing, it’s still not intuitive to me to be like, “Okay, this makes me wanna cooperate with China because we know that they’re gonna care to undermine us.” I’d be more focused on: no, just confuse China, distract China, hide our AI labs, or pretend we’re cooperating when we’re not. So how does this flip and become productive?

**Adam** *00:20:53*

For what it’s worth, whether deterrence actually becomes an important dynamic in the world depends a ton on the beliefs and intentions of different actors. So you could definitely imagine a scenario where the Chinese are not waking up to their incentives or just aren’t making the same empirical predictions about the types of things that AI will and won’t be able to do. And then as a result, deterrence doesn’t become a thing.

On the other hand, you literally have people going on podcasts saying, “We want to defeat China. We want to get a decisive strategic advantage as quickly as possible. We want to establish hegemony.” And in that circumstance, good luck putting up a smokescreen. You’ve already made your intentions clear. So if states are waking up to that dynamic, they’re not going to be happy being undermined by having a large AI capabilities disadvantage.

**Liron** *00:21:55*

Is your mainline scenario that China and the US will very quickly get on the same page of, “Yep, this is a real arms race. This is existential. Whoever gets significantly farther ahead than the other guy is going to be militarily superior forever, and therefore it has to be a crab bucket” — we have to both pull each other down from ever reaching that threshold — and in your mind, that’s a convergent equilibrium, and it’s so obvious we’re going to get there, so we better anticipate it and flip to being cooperative. Is that how you see the world?

**Adam** *00:22:25*

No, I think it’s definitely more nuanced than that. We have to be thinking about distributions of scenarios. For instance, I’ve become a lot more optimistic that states will see incentives to cooperate, even barring the potential for deterrent action. And so that could be a big source of hope on this story.

But I think the point of the MAIM picture is to say that even if states are not interested in cooperating, this dynamic where states are trying to undermine each other’s development or subvert each other’s development might still be taking place.

**Liron** *00:23:01*

If you make an analogy to nukes — recently I was following the Iran situation, and from my perspective, it sure seemed like Iran really wanted to sprint toward a nuke. And it seemed like their strategy of buying time and not being that excited to get into a deal, “Okay, yeah, no deal. That’s fine. We’ll refine the uranium.” It just seemed like Iran had a pretty good strategy to sprint all the way to a nuke.

And it certainly didn’t quite work for Iran, ‘cause it feels like late in the game the US dropped a huge bomb into this huge mountain. Whereas North Korea’s got a nuke, and we certainly tread carefully around them. So isn’t that kind of the default expectation for AI — “I just wanna pull a North Korea. I just wanna get to the finish while the smokescreen is up.”

I’m just not intuitively seeing the ordering of things. You’re positing that there’s an ordering where people will realize that they’re not going to be able to sprint, whereas in my mind, I feel like they’re gonna try to sprint.

**Adam** *00:24:03*

States may well try to sprint towards superintelligence, but the question is whether they’re willing to accept both domestic and international destabilization. They might even — you can imagine that there might be all sorts of domestic issues with pushing for superintelligence. But then internationally, if other states are recognizing their incentive or seeing this as an existential threat to their sovereignty, then that is just going to be something that imposes costs on the decision whether or not to race.

You have countries like the United States, which are risk-averse in many respects, and might not be willing to undertake a larger escalation or a back and forth for the sake of racing to hegemony.

I would also say that the connection to nuclear weapons and nuclear deterrence — it’s kind of important to draw distinctions there where it’s relevant. For one thing, I would say that it’s probably a lot harder to get to very powerful AI systems than it is to build a nuclear weapon, which I think is actually an important point to make. The supply chains behind the compute for powerful AI systems are much more fragile than they are for nuclear enrichment. Similarly, it looks like it’s taking capital on the scale of trillions of dollars to be advancing AI capabilities at this point.

## Is Frontier AI Harder to Hide Than a Nuke?

**Liron** *00:25:36*

Are you sure AI is more fragile than nukes? ‘Cause with nukes, enriching uranium — getting and enriching uranium seems like a bottleneck in the supply chain.

**Adam** *00:25:37*

So you can get uranium. Enriching it is pretty hard, and you generally need large facilities that states sometimes try to put underground, but they might still be vulnerable. But in order to train frontier AI systems, you need far larger facilities. Usually, training needs to be co-located. And you need to be spending a lot more resources in order to just be advancing capabilities.

It’s also the case that only a few actors in the world are capable of training frontier models, and we kind of know where everyone is and what they’re doing. It’s also the case that technical intelligence has gotten a lot better since the 1940s. And so it’s generally pretty doable to keep track of frontier AI development. And there are also a lot of things that states could do to intervene on AI development if they wanted.

**Liron** *00:26:35*

I think that makes sense today, that it is harder to get away with building a frontier AI without monitoring compared to a nuclear weapon. I think I agree with you today, but unfortunately, I think we’d probably both agree that it very well just may get easier and easier as we get closer to the threshold where it’s like, “Oh yeah, you just make a few tweaks to this open source library, and you got a superintelligence.”

**Adam** *00:26:56*

Yeah, definitely. I think it’s kind of important to distinguish between the strategic stability that nuclear deterrence was able to provide for nearly a century at this point versus what the actual goals of AI deterrence are or would be. I don’t think anyone is saying that seventy years from now it would make sense to say that states could successfully prevent each other from building powerful AI systems.

I think that even if we’re talking about the pace of capabilities development even in the recent past, to say nothing of what might happen when we’re looking at autonomous AI R&D, even delays or interventions that can operate on the order of months or years could have a huge effect on the strategic calculus of whether to race or how to race.

**Liron** *00:27:49*

So where I stand overall after hearing your pitch here for MAIM is that I think it is plausible as something to keep in mind if you think there’s going to be an arms race because everybody’s just going to care about having their own aligned AI. In that scenario, sure, you should think about MAIM. You should think that similar dynamics to nuclear mutually assured destruction might emerge.

But one difference I see even in that scenario is that with nukes, there’s no hope of winning a nuclear war. There’s never gonna be, “Oh yeah, I’m gonna take my nukes, and I’m gonna use my nukes productively.” There’s no hope of that. It’s mutually assured destruction, ‘cause if any of us pulls the trigger, we’re all screwed.

Whereas with AI, it’s, “Yeah, I’m gonna have my huge AI, and I’m gonna use the AI to actually win the AI war. I’m just gonna be the king. My AI is gonna make me rich. It’s gonna make you my slave.” This idea of pulling the trigger on the AI — this end condition is much more appealing than the end condition of people who pull the trigger on a nuke.

**Adam** *00:28:47*

The first thing I’d say is that it makes a lot more sense to think about AI deterrence as analogous to nuclear preemption rather than nuclear retaliation. And I think when you do the math there, the story becomes a lot more interesting.

There was a period of time when the United States was the only actor who had nuclear weapons, and they were considering whether to pull the trigger in the way that you described as analogous to AI. They chose not to, and I think part of the calculus there was this imposes a lot of costs, this could be really destabilizing, we’re not sure how this plays out.

Similarly, I think that states who are willing to accept high risk tolerance for the sake of pulling ahead might be really worried about, for instance, misalignment or loss of control, and so that’s one factor. Another factor is that in the process of gunning for superintelligence, states might be really worried that other states will panic and take destabilizing actions. And so if states are risk-averse and rational, then they might not be interested in undertaking that level of destabilization, even if they think that they have some huge security boon at the end of it.

**Liron** *00:29:56*

All right. Wearing that out — okay, I’ll give you a maybe. I don’t want to have a confident opinion. I’m humble enough. I think you may be onto something with MAIM.

But ultimately, I feel like it’s not productive for me to get that much in the weeds with MAIM because at the end of the day, the whole scenario seems to pre-assume that anybody would even be interested in this kind of arms race when in my mind, the bigger factor here is that we’re so close to just having the AI be uncontrollable for all of humanity. Which kind of makes your scenario irrelevant.

**Adam** *00:30:26*

Yeah, I guess part of the thinking around talking about AI deterrence in the first place was trying to draw out the story for why states might really care about superintelligence and its implications on national power, even if they weren’t interested and/or didn’t buy, for whatever reason, the misalignment story — where it’s just, hey, regardless of whether loss of control is a thing, if you have a large AI capabilities disadvantage relative to another state, you’re in big trouble.

However, if states do put a lot of weight on misalignment, then states might choose not to push capabilities even in that case. And so I’d say the story for deterrence does speak more to what happens if states don’t put much credence on misalignment.

**Liron** *00:31:14*

If I understand you correctly, maybe you’re saying, “Hey, you guys could treat this AI as an advantage for yourself, but it’s not even as appealing as you think, ‘cause you’re gonna get pulled down anyway by your enemies, so you shouldn’t even hope to build that much of a lead. So why don’t you just come over here and talk to the people who are telling you that AI is a risk for the whole species?”

**Adam** *00:31:32*

I think the way I would put it is, even if you have the most hawkish attitude towards AI and thinking that it’s an extremely powerful enabler of your national power and there’s no chance of loss of control, we’re pointing out an additional cost that you would be facing if you were gunning for a decisive strategic advantage with advanced AI.

**Liron** *00:31:52*

Well, I certainly hope instrumentally that people find your argument convincing, because I certainly see the value of having this argument on the table. Maybe if I thought about it more, I’d be more convinced.

All right, so that’s MAIM. What do you think about the acronym spelling MAIM, M-A-I-M? Are you happy with that? ‘Cause maiming means you’re injuring somebody permanently. That’s what it means to maim.

## The AI Deterrence Escalation Ladder

**Adam** *00:32:15*

I think you could get into the nominative question of what this implies. I think the way we thought about it is maim but not kill. We wanted to draw a big distinction between escalation of non-AI assets and escalation against AI assets.

So thinking in terms of how big of an escalation should states treat it if other states are interested in sabotaging their AI development. I think that if you’re putting this into the strategic logic of “this state is interested in maintaining its sovereignty,” you could almost think of this as a type of self-defense, and then it should be seen as less escalatory than escalating against non-AI assets.

We have a bunch of recommendations around, for instance, not putting data centers near population centers, and then having communication between states around what should the escalation ladder of AI assets look like. Trying to set some of the same expectations around the possibility of escalation against AI assets that allowed for us to have more stability in the general context of military escalation historically.

**Liron** *00:33:26*

I definitely see where you’re going here, and I think there’s some value there. To make the analogy with nuclear — we’ve been fortunate enough to not have a nuclear war since the end of World War II, even though all these nuclear arsenals have been built up. One of the ways we avoid it is we just fight with conventional weapons. Putin, to his credit, hasn’t fired the nuke yet, even though he’s going pretty hard on Ukraine, but he’s kept it conventional for now.

So we’re purposely setting ourselves up with these levels, and that’s what you’re thinking about when you think about maim not kill. Let’s have all these proxy fights so we don’t have to get out the big guns. You’re trying to bring that analogously to the world of AI. “Whatever you do, don’t actually build the superintelligence. Just have all these other intermediate fights instead.”

**Adam** *00:34:06*

Yeah. I guess the way we would put it is that states obviously can and should compete for national advantage, and it would be crazy not to expect this. But we already have one instance that we can point to where states compete, but just not at the level of, “Can we compete on how many cities that we can nuke?”

Similarly, maybe states can compete on the economic force that they’re able to bring to bear with their deployment of AI systems. Maybe they compete with respect to their conventional build-outs of, for instance, drones and robots, but they’re not competing on building superintelligence because they see it as a destabilizing prospect.

**Liron** *00:34:51*

Yeah, fair enough. I think it’s great. I do still maintain that you kinda have to condition on AI not rapidly self-improving and rendering this whole thing moot. That’s the reason why I don’t expect to personally be putting that much thought into these types of research directions. But I can see a scenario — if it turns out, hey, the takeoff is gonna take two whole decades from now, timelines are slower than I expect — then we bust out the MAIM paper. Maybe it can prove useful. You’re at least preparing for that scenario.

**Adam** *00:35:22*

I just disagree. I think that even if we’re talking about autonomous AI R&D that’s taken on the scale of months to years, that might still be more than enough time for states to recognize their incentives and act.

Especially — there are a lot of contingencies around both AI timelines and also when we might expect states to wake up to their incentives. But you could definitely imagine states seeing autonomous AI R&D as a red line that they don’t want other states to cross, which would be a clear point of intervention for them.

**Liron** *00:35:54*

I see what you’re saying. So MAIM could even represent a skirmish, the dynamics of a skirmish that happens before we reach the threshold of RSI, even though in my mind — ugh, the threshold’s so freaking close, we don’t even have time for skirmishes. I guess that would be maybe where we don’t fully see eye to eye.

That said, let’s zoom out a little bit. You ready for the big question?

## What’s Your P(Doom)?™

**Adam** *00:36:14*

Go ahead.

**Liron** *00:36:22*

What’s your P(Doom)? Adam Khoja, what’s your P(Doom)?

**Adam** *00:36:24*

I think it’s useful to condition, and then I’ll give my unconditioned answer as part of this breakdown. I think that it would be really good for us to have international cooperation on AI development. If we’re conditioning on some sort of robust agreement between the United States and China on AI development within the next, say, five years, then I could expect doomy outcomes being as low as fifteen percent.

And then if we’re conditioning on that not happening, then I think it could be as high as fifty percent. And then in practice, I maybe expect something like a thirty percent chance that we actually do see this level of cooperation within the next five years. So I guess if you do the math on that, then it comes out to an unconditioned P(Doom) of around forty percent.

**Liron** *00:37:19*

Wow. Yeah, well, great minds think alike. I go around saying mine is roughly fifty percent, but I’m not a top forecaster like yourself, so I deal with — I use numbers in a way that’s kind of order of magnitude. That’s how I live my life. So when I say fifty, I really just mean it’s obviously more than five, it’s obviously less than ninety-five. It’s roughly fifty in terms of an order of magnitude. I think that’s a very productive way to use numbers that people often overlook.

**Adam** *00:37:45*

Yeah, definitely. Numbers jiggle around a ton for me as well. And I probably would have given a slightly different answer on any given day of the week. But I just decided to sit down and write out my numbers as they were this morning.

## Where Adam Departs from Yudkowsky

**Liron** *00:38:01*

What do you think of Yudkowsky’s sequences? Have you read them?

**Adam** *00:38:09*

Yeah, I actually did. The sequences got turned into a book, Rationality from A to Z or something. I just read it all the way through in late 2021.

**Liron** *00:38:17*

Yeah, OpenAI to Zombies.

**Adam** *00:38:19*

Hell yeah. I read it all the way through in late 2021.

**Liron** *00:38:23*

So you’re basically convinced about Yudkowsky. Is there any significant point of departure where you think Yudkowsky’s getting something wrong?

**Adam** *00:38:30*

I think something that drew me to the research agenda that CAIS was working on was the sense that — I guess it often gets called the distinction between prosaic alignment and theoretical approaches to agent foundations and things like that. I became pretty pessimistic about a bunch of these more theoretical approaches kind of early on and thought that it made more sense to focus on very deep learning-based — both seeing that as the path to powerful AI systems and the first superintelligence, and then also as the main thing that we should intervene on for the sake of safety.

I don’t think that was as much Yudkowsky’s view, and I think it’s basically been borne out in at least the past few years, where that area has not produced many significant advancements. I’m willing to grant that there might be larger paradigm shifts that happen around the time that we have superhuman mathematicians who are helping us with theory work, though I still wouldn’t put that much hope on it being how we make systems significantly safer in time for systems that are powerful enough to disempower humans.

So I would maybe point to that as a point of departure.

**Liron** *00:39:52*

I think I gotta disagree, because if I understand correctly, you’re basically saying MIRI was the one hub where people would do theoretical first-principles mathematical research on agent foundations and how to do super alignment, as it were. You’re saying MIRI did that, but they didn’t make that much progress, and maybe there’s more alignment progress when you get to work with an LLM. Is that basically what you’re saying?

**Adam** *00:40:16*

Yeah. I mean, you could always try to crunch the numbers on how many 2020 genius math years would you need to make a breakthrough — which by the way, we don’t know what we would be going towards. This is really only the type of analysis you could be doing in retrospect.

But I think you might get to the point where even with orders of magnitude more effort, you still might not expect to see the types of advancements theoretically that would make you any safer. And it’s maybe only — I don’t think that this is likely at the end of the day that we get some big theory-based paradigm shift that improves the safety of systems.

But even if that does happen, I think when we crunch the numbers, we’ll say something like it would take on the order of more than a hundred thousand top human math genius person years in 2020 to have gotten to the point where we would have been able to make this breakthrough. And probably you would have just made capabilities breakthroughs through that process anyways.

**Liron** *00:41:17*

I think you’re taking the same position here as Sam Altman, because I remember in a 2023 interview, that was basically his criticism. He was like, “Yeah, they tried to do this on a whiteboard removed from the AI, and they didn’t make progress, and we’re here. We’re actually doing the best safety research because we’re building the AI. We’re taking the best route to doing it.” So are you basically saying Sam Altman is right and Yudkowsky’s wrong?

**Adam** *00:41:38*

I think it’s definitely the case that we didn’t put nearly as much resources into theoretical work as we could have. You could definitely argue that on the order of maybe at most a few dozen full-time people working on theoretical approaches to alignment earlier on is just not nearly enough to count as a serious shot at the problem.

I think that in a more sane world, we would be allocating way more resources than we did towards a whole portfolio of approaches. Maybe that will shift at some point, especially if we see more promising theoretical work. I’m pretty excited to see what Resolution does, for example. But it’s kind of hard to litigate what would have been the right allocation of talent at the time. I think it still comes out to more work on prosaic alignment earlier on made the most sense.

## Liron Explains Intellidynamics

**Liron** *00:42:30*

I think I disagree with your accounting here because first of all, there were ridiculously few researchers working on the Agent Foundations agenda. And even defining what that agenda is — I feel like there’s so few people who can even state the agenda.

And the agenda is, to use a term that I’m trying to popularize on this show, intellidynamics. You ever heard me use that term?

**Adam** *00:42:53*

I don’t think so. Could you explain it?

**Liron** *00:42:56*

Yeah, so it’s an analogy to thermodynamics. Intellidynamics is not the study of “does this particular AI output friendly tokens? Does it output honest tokens?” That is actually too in the weeds of a question for intellidynamics.

Intellidynamics is: let’s pre-assume that you have a superhuman intelligence, just a very powerful intelligence on the dimension of outcome steering. So you can input some outcome and a human basically isn’t going to be able to get in its way. That’s the minimum level of outcome steering. We’re assuming that outcome steering is a coherent concept because I’m quite confident that it is.

That is the axiom of intellidynamics — you have a system which is a superhuman outcome steering system, and maybe it’s in the world with other superhuman outcome steering systems, and maybe there’s degrees of outcome steering prowess as a function of resources. So it’s resource efficiency of outcome steering. You could even define intelligence as how well does it steer outcomes given a certain pile of resources. Can it conquer other AI?

So this is the basic principle. These are the axioms of intellidynamics. And then from there, you derive things like instrumental convergence is actually a theorem within the field of intellidynamics.

**Adam** *00:44:07*

I guess I can give my larger reaction to this type of research agenda. On the one hand, I think that at a high level, I share a lot of these intuitions around fundamentally what is intelligence — it’s the thing that steers outcomes using resources. More intelligent things in some sense should be better at doing this.

But at the meta level, and maybe this would point to my broader critique of the Agent Foundations line of work, it’s really hard to know ahead of time whether this approach or any other approach will bear fruit. I’ve maybe heard dozens of high-level research agendas or stories for what useful agent foundations work would look like. I don’t think that having these very contingent theoretical bets and not having nearly enough top research labor yet — at least until we have powerful AI systems who can help us with it — is really going to pan out much.

**Adam** *00:45:12*

And I think that we should just allocate less research talent towards these areas.

**Liron** *00:45:16*

I think you’re making a leap here. You’re losing what I see as the thread. Intellidynamics, to me, seems like a clear win on the order of thermodynamics. It’s like once you realize how general entropy is — oh my God, entropy is deeply connected to information, it’s deeply connected to heat — you know you got a winner.

Thermodynamics is, in some way, shape, or form, the right foundation, the right field to do a lot of productive work. There’s an analogy between that and intellidynamics. Once you notice, “Ah yes, outcome steering, that is the work being done.”

That is why when you have a chess engine, there’s a good chance that you’re not that far away from a Go engine, because they’re both outcome steering. That is why when I personally saw ChatGPT-3 and I was like, “Oh my God, this is making progress on the dimension of breadth of outcomes that it can steer.”

It was the most general thing we’d ever seen, and it’s going surprisingly deep in a lot of these different outcomes. You can make a two-by-two matrix. You’re like, “Wow, this is pushing forward the frontier, the convex hull. This is making progress on this outcome-steering dimension that other people weren’t seeing.”

When other people were calling it a stochastic parrot, I’m like, “No, you don’t see this. This is what it looks like in the intellidynamics view.” The intellidynamics view is also what tells you that there’s a hard problem that needs to be solved. There’s a lot of people who are working at AI companies who are like, “Yeah, recursive self-improvement, I don’t know if that’s gonna work,” or “I don’t know if superalignment really is a separate problem for alignment.”

Obviously Ilya saw something — Ilya and Jan Leike — because they came out and said superalignment is different from the kind of alignment that we’re doing. Intellidynamics is the frame. It’s the general low-entropy mental model. It earns its keep by the usual standards of science to analyze the problem, being, “Hey, there is a big problem. These new agents are going to come on the scene. They’re going to steer outcomes better than us. What are we doing to prepare for that?”

And when you’re saying, “Oh, well, all this productive stuff has come from other fields,” okay, but nobody’s attacking the actual hard problem. Most of the people working on AI safety in the AI companies, to use Eliezer Yudkowsky’s phrase, they do not know why the problem is hard.

## Neats vs. Scruffies in Deep Learning

**Adam** *00:47:26*

I guess I could give two reactions to that.

The first is, I definitely agree that sitting underneath the project of AI are probably a really elegant set of fundamental abstractions that, in the same way that entropy or temperature ended up being really important abstractions that helped us think about the broader system rather than the micro-scale system of particles bouncing around as a gas.

Similarly, I expect that probably there is some core set of abstractions that will eventually help us put in context the alignment problem and intelligence in general, and understand it as a tight mathematical theory. The question of whether we’re going to be able to build out that theory in time or that this is even the right approach in general — it’s just not clear that we currently have the resources to push on that sufficiently.

So that’s maybe one point I would make. The second thing I would say is, if we’re talking in practice about what is going to get the attention of the safety teams at labs or the CEOs of labs, I think it’s way more likely to be something like the Hugging Face incident, which as best as I can tell actually spurred the Pacing the Frontier letter, and much less a really tight mathematical theory of intellidynamics, even if it all checks out.

**Liron** *00:48:54*

But who were the people who had the best idea five years ago that the hacking was gonna happen as a result of researching better token predictors?

**Adam** *00:49:04*

I would certainly credit the AI safety community for their foresight.

**Liron** *00:49:09*

Because outcome steering just tells you that that happens. When you steer an outcome powerfully and there’s some internet firewall in your way, then you hack the firewall. That’s a simple theorem of intellidynamics.

**Adam** *00:49:22*

I feel like in practice, a much more informal understanding of intelligence was what allowed people to make that prediction rather than a mathematical theory.

**Liron** *00:49:35*

But the thing is that all the best science looks like these nice high-level simple mental models. It’s like, okay, do I know physics? I’m not that great at the math, but when you just know the simple math, it feels like manipulating some big Lego bricks around.

**Adam** *00:49:51*

This is reminding me of a broader thing that has been confusing about deep learning in general. I guess there’s a famous paper, which I’ll forget the exact title — it’s something like “The Unusual Mathematical Intelligibility of the Universe” or something like that — which was just discussing, isn’t it interesting or even strange that our entire physical world is so well explained by math that we’ve been doing in the abstract?

Maybe this is an organizing theory of how we should do science. And I think something that’s been pretty crazy about deep learning is its unusual mathematical unintelligibility. The people who were able to realize early that a really deep mathematics background is actually not that helpful in doing really good deep learning science, and being willing to be less of a neat and more of a scruffy, has actually panned out well.

Maybe there is some underlying mathematical intelligibility at the end of the day. But I think that in practice, working with the systems that are going to reach superintelligence probably rather soon is probably going to require a different mindset.

**Liron** *00:51:00*

I think I see what you’re saying. You’re saying, “Hey Liron, at the end of the day, even everything you’re saying about intellidynamics, you can file that into the neat category — things we can understand, frameworks we can understand. But look at this, there’s this meta update you can do. This way of thinking where you just abandon neatness and embrace scruffiness and just churn the numbers and run experiments that churn the numbers and make capabilities in a way that churns the numbers — that seems to be really powerful. Maybe we should lean into that.”

So I agree that there’s a distinction at this high level of how you think about the world. Fair enough, but that’s not the only way to think about things. That’s one way to file things into two categories. If I actually ask myself more precisely, what am I learning from the success of deep learning?

The update that I made was, man, high-dimensional space, high-dimensional linear space is a really powerful place, and I have zero intuition for it naturally. I only have an intuition for three-dimensional space. But I have learned that in high-dimensional space, you can kind of always route your way to any endpoint because there are plenty of local pathways.

Hill climbing works really, really well in high-dimensional space. So there’s always these crazy shortcuts, and that’s why I can tell the AI this problem that seems really hard and then magically out of nowhere, it just makes a bunch of leaps to get there. That’s the experience I expect to have because those leaps are a nice pathway in high-dimensional space. That’s my takeaway there, and it’s great. All credit to high-dimensional space. Still doesn’t change intellidynamics being a valid mental model.

**Adam** *00:52:29*

So I think that people who were thinking in the terms that you described were able to make really impressive predictions about future AI systems and some of the alignment failures that we’ve been seeing.

And I think that that is a high-level story that points to why alignment might be a really hard problem. When it comes to actually convincing decision makers about the potential hardness of this problem, luckily, we might not need to give them five years of foresight that are more theoretical in nature. We might be able to just point at alignment failures that have actually been happening. And I think that in practice, that’s how important action will be taken.

**Liron** *00:53:05*

Just as another example of things that are predictably relevant — the next domino that’s going to fall, this one’s probably going to fall after we’re dead or very close — but one of the things that MIRI research, Eliezer Yudkowsky back in the day, worked on is decision theory. Superintelligent decision theory.

And then he went and found a flaw in causal decision theory and evidential decision theory. These were pillars of philosophy, pillars of economics — very foundational things. And Eliezer hacked a flaw. He tunneled under these foundational theories because he came at it from the perspective of intellidynamics. He’s like, “Look, this just won’t do for a superintelligence. If you have access to your source code, if you’re confident that some other agent is going to know your source code or have a prediction about your source code or just predict your behavior well, this decision theory won’t do.”

“We need to rethink philosophy from the perspective of intellidynamics.” So I’m just telling you, this way of looking at the world is ridiculously powerful and constantly yielding fruit and has research programs. And then people at the AI companies are like, “Hey, look what I can do in high-dimensional space. Let’s just keep doing this.” And the intellidynamics people are over here being like, “Yes, you’re going to build a superintelligence, and you’re going to lose control over it. High-dimensional space doesn’t tell you how to control the superintelligence.”

**Adam** *00:54:13*

I think the synthesis, if I could draw one between our perspectives, is that it would be really useful to have more time to work on alignment and to take bets across a larger portfolio.

That could include theoretical work. That could include looking more into intellidynamics. It could also look like looking more into the more general prosaic methods that alignment teams don’t have enough time to iterate on. I’d just like for us to have more time in general to push on safety.

And yeah, I would be excited to see theoretical work happening as part of a portfolio of interventions to try and solve the problem.

**Liron** *00:54:56*

Fair enough. I’m glad we found a difference in our viewpoints because it seems like in general — I mean, we both have similar P(doom). We both really appreciate how crazy the power that’s about to be unleashed is and how fragile the world is to this kind of power. I feel like we’re coming at it with the same objectives and the same high-level perspective, but then we did actually have a pretty meaty debate on this one subject.

**Adam** *00:55:19*

Yeah, I’m glad we did. I think there’s a lot to take from it, and it’s pretty central to disagreements that have been happening more broadly.

## AI Deterrence by Betrayal

**Liron** *00:55:27*

You are the lead author on this 2026 paper together with Aidan Kim. It’s called “AI Deterrence by Betrayal,” put out by CAIS. Give me the thesis in your own words.

**Adam** *00:55:38*

We often think about AI systems in the future, or maybe even now, having goals and loyalties — for instance, specified by a constitution.

And as AI systems become extremely central to economic and maybe even military activity, the loyalties of AI systems are going to become a key strategic asset that some actors will have strong incentives to try to subvert, seize, or otherwise undermine. And I think that this ultimately is going to have some influence in how AI developers and operators are thinking about developing and deploying AI systems.

So if actors think that there’s a significant likelihood that their systems are going to be subverted, they might be way more cautious in how they choose to deploy those systems or the types of affordances to give them, and that this ultimately plays into a deterrence effect that may have some effect on how developers behave.

**Liron** *00:56:43*

Let’s see if I understand. There’s a couple parts to this. You’re saying as AIs become more powerful, more capable, more widespread, the more that that happens, the more it’ll be a type of resource to be aligned or for your values to match the AI’s values. Is that kind of what you mean by loyalty?

**Adam** *00:57:06*

Yeah. Or to be concrete, we might think about, for instance, backdoors that some actors might try to put into AI systems. If you have a backdoored model and you can trigger the backdoor, then it might be acting capably in service of your aims.

And as systems become more powerful and they’re given more affordances and privileges within organizations and access to resources, it becomes more and more valuable for actors to actually subvert those models and shift their loyalties if they can.

**Liron** *00:57:41*

So you’re pre-assuming that AIs will have these loyalties baked in, and they won’t just be kind of task doers the way Claude Code is?

**Adam** *00:57:52*

I think you could add nuance to the argument by saying, hey, even if you’re assuming that alignment is very easy, which a lot of people do assume, then there’s still this big problem, which is that other actors might intentionally cause misalignment with your model to cause it to betray you.

If you don’t think that alignment is easy, then it also may be hard to subvert a model, but that’s also something you have to be worried about as the operator of that model anyways.

**Liron** *00:58:20*

So if I understand correctly, high level, you’re basically saying, look, these AIs are a conduit for more and more power. So if you can influence them or if they’re aligned to you in any way, that’s more power for you. So you should expect all these actors to be kind of hacking or otherwise trying to find ways to influence a bunch of powerful AIs.

**Adam** *00:58:45*

Yeah, definitely. Even if national security decision makers aren’t buying the accidental misalignment story — the story that even if the developers of an AI system are trying really hard to make it follow their intentions — you should still worry about this broader phenomenon of AI betrayal, where your system might act against you in part because other actors have subverted that system and tried to put it towards their aims.

**Liron** *00:59:14*

I see what you’re saying, and there is a connection between what I always warn about, which is, look, you’re gonna make the AI too powerful and it’s gonna go rogue. In your case, you’re saying, “No, no, no, don’t worry about the AI recursively improving itself and disempowering humanity. Just worry about the fact that you have this powerful system, and somebody might get into it. Somebody might influence it somehow.”

So even if it’s not the AI itself going rogue, you built this huge powerful system. How sure are you that it’s still exactly what you wanted and nobody else has gotten to it in any way? Is that basically what you’re saying?

**Adam** *00:59:44*

Yeah. This is something that increases the scope of the risk. You might be worried about rogue AI, and I think that it is reasonable to be worried about it. But you might additionally be worried about the functionally same thing — your AI betraying you — even if you aren’t just worried about the accidental misalignment pathway. So it just strengthens the consideration of why you should maybe be worried about deploying powerful AI systems in service of your goals, because they might not be acting towards your goals.

**Liron** *01:00:12*

Yeah, I see what you’re saying. If I’m trying to apply this particular consideration, I’m not sure how I would think about it, because if I can’t trust myself to train an AI that does what I want, I feel like I’m already screwed. So adding in the assumption that some other actor is going to try to corrupt it, okay, sure.

But I’ve already assumed that I have made it not naturally misaligned. I’ve kind of solved alignment in order for me to feel confident in the first place. So I feel like I’m already pre-assuming that it’s not going to betray me either because of some other force. You see what I’m saying? I’m not sure if I’m updating my mental model here. Alignment is a certain difficulty, and that’s it.

**Adam** *01:00:51*

Well, not everyone shares your mental model, even if I share a lot of the assumptions behind it. And I feel like when speaking to a national security audience in particular, the consideration should be around weakening assumptions and strengthening conclusions.

Even if you don’t buy this particular pathway to your AIs betraying you, namely that we suck at aligning them, you might buy this more concrete story of we have powerful adversaries who will try to make our AIs betray us anyways. And so having more people bought in on the general threat model of your AI betrays you seems pretty useful.

I would definitely put a lot of credence on accidental misalignment as a pathway to our AIs potentially betraying us. But just for the sake of this work, we decided to focus on intentional AI betrayal — cases where another actor is making it so that your AIs betray you or so that they seize power over the loyalties of your AI systems.

The breakdown that we pointed to was subversion of AI systems, where you’re covertly making them have different aims or loyalties than the one that the developer intended. And then the second is overt co-option — cases where an actor is using legal or military means to gain access to or control over AI systems and the hardware that’s running them, and then basically modify those systems to act towards their objectives.

## Subversion vs. Overt Co-option

**Liron** *01:02:27*

Got it. So accidental misalignment is the type that I and the Yudkowskians often treat as the default case — yep, you can’t even align superintelligence. But you’re saying there could be subversion attacks, like somebody else might hack into your AI basically, or overt co-option. So you might just get an order from a court saying, “Hey, you gotta hand over this AI that you just built that you thought was gonna help you. It’s actually gonna be used against you now.” That’s the third case.

**Adam** *01:02:52*

Yeah. That’s a good breakdown.

**Liron** *01:02:56*

And then that could make people more scared, even if they haven’t bought the full Yudkowskian argument. They’re like, “Look, do you really want to build this system that some court is gonna rule that you have to give away?”

That might be the kind of reasoning that makes people go all libertarian, being like, “Well, there should just be open source AIs everywhere, and everybody can just have one at any time.” I feel like that’s a natural reaction to that scenario.

**Adam** *01:03:14*

Well, I think there are risks and benefits to open source systems. It’s not as much a focus of this paper. I don’t know that it solves the problem necessarily.

For instance, as an open weights model is being developed or a model that the developer is intending to release the weights of, there are still subversion attacks that can happen. An example that you can point to as being a current worry within the national security community is Chinese open weights models having backdoors placed in them and then potentially being used in sensitive applications in the United States and that being a potential risk.

**Liron** *01:03:55*

Got it. And then your conclusion states, “Even if national security decision-makers assume that accidental misalignment will not occur, AI betrayal is much more straightforward.” So it’s a betrayal that involves human systems or human hackers. It’s like, better be wary of that.

But realistically, don’t you think everybody’s just cocky anyway and be like, “Yeah, I might be betrayed, but I’m more likely to not be”?

**Adam** *01:04:24*

If you’re assuming that developers can respond to their incentives and are rational, then it makes sense to point out an additional way that they could be harmed. So just saying, “Hey, you have powerful adversaries. Here’s a way that they could screw you over, and this is maybe a reason why you should give your systems fewer affordances and maybe why you might not have as much to gain from developing powerful systems as you thought you did in the first place.” I think it’s useful to point to those incentives.

**Liron** *01:04:54*

That makes a lot of sense. It reminds me of how people are like, “I’m gonna do so well in a pandemic because I’ve got all these supplies and guns.” And it’s like, okay, but what if somebody comes into your house while you’re asleep and takes your gun, and now it’s his gun, and so what’s the point of you building the gun? That’s a scenario you gotta be prepared for.

## Could the Government Seize the Labs’ AI?

**Adam** *01:05:11*

Yeah, I guess if you’re considering purchasing a powerful dual-use technology, you should know both the benefits and the risks, and the fact that your technology might be subverted or seized and used against you is maybe an important reason not to bring that dual-use technology into existence or to push on it as aggressively.

So between states, you might have sophisticated actors within other countries, such as China, actively working to develop attacks that can subvert the loyalties of AI systems — for instance, backdooring or even potentially inserting a secret loyalty into American systems as they’re being developed. There are a bunch of attacks that we can talk about that would enable this.

Similarly, within states, you can imagine dynamics between, for instance, the government and frontier AI labs. I think other guests of yours have pointed out that there definitely is a risk that the government might simply co-opt powerful AI systems once they’re developed by frontier labs. And this is maybe a reason why the executives of frontier labs shouldn’t be as excited about pushing capabilities if they don’t expect to benefit economically or otherwise.

And then within corporations, you can also talk about dynamics around, for instance, AI systems themselves subverting AI development, and then also the rather large number of people who are involved in AI development who might have different ways of subverting that development as well. I sort of see betrayal as a pretty cohesive frame when thinking about the many layers at which you might end up with systems that aren’t acting in your interests.

**Liron** *01:06:59*

It makes a lot of sense, and I do respect you being a resource for a rational decision-maker. You are clearly a rational decision-maker yourself. You do the super forecasting. You think about the proper way to incorporate these different bits of evidence. That’s really great.

I tend to have a slightly cruder way of looking at things where I’m like, “Ah, the mainline scenario is it goes out of control. I’m good. I don’t need more information. I’m good.” But I respect what you’re doing here.

**Adam** *01:07:27*

Yeah, thanks. Sounds good.

## The Offense-Defense Balance of AI Security

**Liron** *01:07:29*

All right, so finishing up with the betrayal paper, let’s talk about the offense-defense balance.

**Adam** *01:07:35*

I just wanted to point out that whether betrayal ends up being a really dominant consideration for AI developers is partly going to depend on how easy it is to secure against subversion attacks.

We don’t really come to a very strong conclusion about this in the paper, but I’ll lay out some considerations. The first is that throughout the broader history of AI security, going as far back as adversarial attacks against image classifiers — and connecting to the point you made earlier about high-dimensional spaces — we found that it’s long been the case that it’s very easy to make AI systems do impressive things by directly optimizing them, and then it’s also very easy for attackers to adversarially optimize against your systems and produce failure modes.

If we’re just looking at that high-level heuristic, I think it makes sense to be somewhat pessimistic about the near-term trajectory of AI security, even if in the longer term we might be able to make it really hard to backdoor systems or to trigger those backdoors in harmful ways.

Going a little bit further, even if we’re uncertain about whether AI security is offense dominant, this is probably still something that actors should care really deeply about. When you’re talking about potentially state actors who are investing a lot of resources into undermining the alignment or placing backdoors or secret loyalties into systems, this is just a threat model that labs should take really seriously, and it doesn’t seem like they are.

Once we get to the point where these systems are doing autonomous AI R&D or are becoming a large fraction of the cognitive labor at labs or even in the broader economy, or within the national security apparatus, it becomes extremely important to either have more confidence that these types of attacks aren’t possible or can be defended against robustly, or just not to give those AI systems those affordances in the first place.

**Liron** *01:09:42*

Fair enough. I agree that AI systems pose a big attack surface. I am hearing a lot of speculation — including, I feel like people at Anthropic are saying this, not as an official position, but it seems like a popular thing to say — where they’re like, “Look, the end game of cybersecurity is that the AI is actually going to patch up the defenses better than other AIs can attack.” That’s where they think cybersecurity is gonna land. Any thoughts on that?

**Adam** *01:10:08*

For one thing, you can draw a distinction between cybersecurity and AI security, where, for instance, the types of attacks associated with data poisoning — it’s not a cyberattack at all. You’re just putting data on the internet that is being indiscriminately scraped by AI companies and included in frontier training runs, and only a really small amount of poisoned data is needed to have detectable backdoors.

You’re going to have sophisticated actors working on more sophisticated attacks, including ones that are really hard to filter for or otherwise catch, and they’re going to be messing with your supply chain and defenses in all sorts of ways — for instance, by compromising post-training data vendors or by compromising your own monitoring system. There’s just a lot that can be done there, which is kind of distinct from cybersecurity.

Second, I think even people who are working within the purely conventional cyber lens will already admit that at least for the next few years, we might have a really crazy offense-dominant period, even if the longer-term trajectory is defense dominant.

**Liron** *01:11:23*

Right. Okay, yeah, I agree. Good balance analysis. Anything else on the AI betrayal side, or should we move on to international AI slowdown is ready?

**Adam** *01:11:32*

The last connection I would make in general is to this broader picture of AI deterrence. In the paper, we draw some parallels between the more conventional picture of potentially sabotaging AI development being within the incentive of states, and then betrayal also fitting in as a component.

We separate these as deterrence by denial and deterrence by betrayal. If you are an actor who is developing powerful AI systems, you should probably keep in mind that powerful adversaries might be interested in, A, sabotaging your development so that the capabilities gap is smaller between your systems and theirs. And second, they might be interested in subverting your systems for the sake of having your systems act in their interest.

It’s the case through both of these pathways that if you expect these types of actions to happen, you might be more hesitant to develop and deploy powerful AI systems.

**Liron** *01:12:31*

So maybe I’d summarize it as, you’re developing AI ‘cause you think it’s gonna give you all this power, but you’re asking for trouble.

**Adam** *01:12:39*

Yeah. That sounds like a good summary.

## An International AI Slowdown Is Ready

**Liron** *01:12:44*

Let’s talk about your recent post from this month. It’s in AI Frontiers, which is a newsletter from Center for AI Safety, and it’s called “An International AI Slowdown Is Ready Whenever Politicians Are.” Subhead: “Skeptics of an AI slowdown deal with China say we’d need futuristic tech to make it cheat-proof. Instead, the US and China could just give auditors comprehensive access to major AI companies.” Unpack that a little bit.

**Adam** *01:13:16*

When you’re hearing people talk about AI verification in general, there are two components that often are discussed. The first is it would be really important for any verification setup to be privacy preserving, meaning that it’s not possible for the auditor or the overseer who is trying to enforce the verification regime to basically learn about private details about the development or use of AI systems.

The second thing that we would really want from a verification regime is robustness. It shouldn’t be the case that an actor can secretly cheat during a slowdown and ultimately continue developing and deploying powerful AI systems regardless.

The point that we’re making in this article is generally that this privacy-preserving component would be really nice to have, and it’s something that we should work towards having the ability to include in a verification regime. But technically, if the circumstances are dire enough, we don’t really need to have privacy-preserving verification. And if you are fine giving up privacy-preserving verification, then we have the ability to have comprehensive human auditing, which would probably be very robust.

**Liron** *01:14:35*

Yeah, interesting, ‘cause my first objection is, wait a minute, so these people who are embedded in the other country’s AI project, aren’t they obviously gonna be spying? And you’re saying, “Yep, we’re just going to allow mutual spying in the service of enforcing these slowdowns.”

**Adam** *01:14:50*

Yeah. It’s probably useful to give context, which is that in this essay, we’re considering the hypothetical of very intense political will in both the United States and China to have a slowdown.

You could imagine a variety of scenarios under which this political will might arise. For instance, if there’s really severe domestic instability as a result of powerful AI systems propagating in the economy, or if there’s just a lot more consensus within the national security communities of both countries that alignment is very difficult.

You could point to all sorts of ways that this political will could appear eventually. But for the sake of the article, we’re just assuming that that has appeared one way or the other. And so a lot of more drastic actions that you otherwise wouldn’t consider become possible or on the table if you find yourself in that scenario.

## Does Adam Support PauseAI?

**Liron** *01:15:51*

Would you personally want to see us pull the trigger on some kind of slowdown agreement very soon? Or another way to ask it is, do you support PauseAI?

**Adam** *01:16:02*

I think that in general, we’re probably at the point of capabilities where it would be in our interest to be slowing the rate of capabilities progress. I don’t know if fully pausing right now would be the best approach, though I think it’s obviously a really complicated topic, and it’s gonna be contingent on a bunch of fiddly empirical upstream variables where our assessment is changing every day.

But I do definitely think that we may quickly reach the point where a slowdown becomes clearly necessary.

## “We’re All Already Spying on Each Other”

**Liron** *01:16:37*

Mutual spying sounds great to me. I feel like that even would be something we could have backported to the nuclear arms race, because from what I’ve read, the US really overestimated, or at least they conveniently rhetorically overestimated what Russia was doing. The US was responding to an even larger threat than the actual threat from Russia in the buildup. So I feel like spying is a great technology in a mutually assured destruction scenario.

**Adam** *01:17:04*

I have news for you, which is that we’re all already spying on each other. The point that we make in the article is this may not actually be that much different in terms of IP leakage than the status quo.

You could talk about, for instance, China having a lot of implicit access to the activities within Western AI labs, in part because they are already sophisticated cyber actors, as is the US. Also, in part because there are a lot of people who are Chinese nationals who work within AI labs who, in situations where the Chinese government might want to coerce them to reveal information, they would have the ability to do so.

And then finally, people are kind of loose-lipped in Silicon Valley anyways, and you have a lot of churn that happens between labs. To the extent that there is really important IP that undergirds some labs, I think they’re not doing that good of a job of securing it anyways. So I don’t necessarily think that this whole-lab inspection proposal would be all that different from the status quo.

**Liron** *01:18:10*

I think this is a great article, and I think it helps move the Overton window. So many people that I talk to, their first reaction is, “You’re being so unrealistic. China’s never gonna cooperate.” And it’s like, really? We just have to agree to spy on each other and call each other out, and nothing wrong with also putting a provision in the treaty of, “Listen, if either of us violate the treaty that we both signed, the other one is allowed to enforce it.” Am I right?

**Adam** *01:18:36*

There are two ways that you could be enforcing a slowdown agreement in general. The first is through this implicit understanding that if one side decides to continue their capabilities development and basically renege on the slowdown, then the other side will as well.

If we’ve gotten to the point where a slowdown has happened in the first place because states are really concerned about the impacts, or the domestic instability that might result from further development, then maybe states don’t have an incentive to renege on the slowdown if they expect that we’ll just be back into this racing regime.

And then the second thing is, yes, maybe your slowdown is backed up by the implicit or explicit threat of sabotaging AI development if it continues.

## Airstrikes on Rogue Data Centers

**Liron** *01:19:28*

What do you make of people who say that people with a high P(doom) — the AI doomers, which I’d say you count as ‘cause you got the forty percent P(doom) — people with a high P(doom), they’re calling for a scenario where you’re airstriking data centers to enforce these treaties. Isn’t that promoting violence?

**Adam** *01:19:46*

I think a pretty persistent misunderstanding in the context of talking about enforcement actions or an escalation ladder is that people just automatically assume that you hit the end of the escalation ladder right away, which makes no sense if you’re looking at the broader history of deterrence.

For instance, in the nuclear context, we all understand that the result of nuclear action is nuclear retaliation. But that doesn’t happen in practice because states are able to communicate and escalate more continuously. Escalation is a form of communication. And similarly, I don’t think that we would ever reach the circumstance within AI deterrence where attacks actually are happening, because before an attack would even be considered necessary, you have states communicating through escalating interventions that they’re really uncomfortable with the situation.

We talk about in the paper what these types of escalation ladders might look like. It might start with covert cyber sabotage, and then going up to overt cyber sabotage, which might damage hardware, and then you might move to gray zone attacks — for instance, drone attacks against certain infrastructure that’s important. But the point is you don’t need to climb further up the escalation ladder once you’ve communicated that you’re willing to climb, basically.

**Liron** *01:21:10*

In the particular case of a rogue data center where the treaty already exists but some party under some nation — who knows, they don’t like the treaty, they want to violate it — in the case of airstriking it, the disanalogy between that and nukes is, okay, yeah, you do a nuclear escalation, you get a nuclear escalation back.

If somebody does a rogue data center, I’d be like, “Yep, we airstrike it,” and then we look around and we’re like, “Look, they were a rogue data center. We airstriked it.” It’s not like now we need to get airstriked back. That’s the end of the escalation ladder. There’s a natural end.

**Adam** *01:21:41*

I think the thing I would emphasize is that it should never be necessary to physically escalate if you have rational actors acting within their incentives. So if I understand the response to reneging on this agreement is that my hardware would be destroyed, then I’m not going to renege on the agreement.

**Liron** *01:21:57*

The only place I disagree with you is, I think it’s great that you’re pointing out escalation ladders don’t have to be climbed. But I do actually think that it is a realistic scenario that we have the treaty, the US doesn’t violate it, China doesn’t violate it, but some faction within Russia...

Remember Prigozhin? Apparently he was kind of this faction that wasn’t fully aligned with Putin. Countries have factions. So some faction, I can imagine, doesn’t think they’re gonna get caught, thinks they’re gonna get to superintelligence before they get caught. I actually see the escalation ladder going all the way up to airstrikes as a pretty realistic scenario, so I wouldn’t write that off.

**Adam** *01:22:31*

I think it’s worth thinking about that possibility and studying it carefully. So I definitely support research that might be happening behind classification bubbles around how one would pragmatically actually sabotage AI compute. I think that’s important work.

The other thing I would say is that as the stakes around powerful AI systems and the power that they might be capable of wielding becomes more widely known, some of the international norms around how much of an escalation trying to develop superintelligence is — it might be the case that it becomes considered a serious escalation in itself or even an act of war.

In that case, it’s not outside the question for states to escalate against each other’s compute hardware. It’s something that we already saw Iran try to do against Amazon data centers in the Middle East. So I don’t think that this is outside of the question of imagining. It’s just important to keep in mind that it would be happening within a geopolitical context where this is already seen as very dire.

**Liron** *01:23:37*

Yeah. Overall, I agree. I think this is a great article, and I think it helps move the Overton window. You started a few years ago, you moved the Overton window to even have a bunch of people build common knowledge that AI is an existential threat. It’s even in the same category as nuclear threat, if not number one in that category, which I think you and I both agree it is.

And now you’re moving the Overton window saying, “Hey guys, we’re ready. We can easily start monitoring each other’s data centers, slowing down AI. It’s not that hard. It doesn’t have to be taboo. It doesn’t have to be this unspoken thing that you just assume the US and China won’t do. We can just go ahead and do it.”

And to that end, this is actually why I was happy when the Trump administration — even though I feel like they did it in a clowny way, they’re just like, “Yep, you can’t launch Fable. You can’t do it.” Even though it was clowny, I’m like, “See? The power’s right there. You just have to press the button.”

## Safety Research During a Slowdown

**Adam** *01:24:23*

I think it’s important to set precedents about the options that national security decision-makers have — for instance, to block internal or external deployment if that becomes very risky, and then potentially around making a slowdown happen in a robust way.

At a high level, we would propose that during a slowdown, especially if you have something as flexible as human auditing, where you can really have a fine-grained set of rules around what labs can and can’t do — they don’t have to all shut down their compute, they don’t have to shut down inference, because auditors are able to verify that inference is not posing a problem or training is not happening.

They might also be able to verify the nature of further research that’s happening. So it might be useful to have a provision allowing continued safety research, as long as it’s differential and doesn’t have much of a capabilities externality.

So this diagram tries to get at how we think about this. We might have a bunch of benchmarks of capabilities that we’ve mutually agreed that we don’t want to push on, and similarly, a bunch of safety properties that we are willing to hill climb. Labs might be allowed to continue research that climbs on safety properties without climbing on capabilities.

**Liron** *01:25:40*

This is great. I can’t argue with this — it’s great to make progress on safety and limit how much progress you make on capabilities. This is very sober. This is what grown-ups do. I would love if the adults in charge could use graphs like this.

From my perspective, the problem in the specific case of AI is that the nature of the work that we’re asking the AIs to do — bringing it back to intellidynamics again — we’re asking them to steer outcomes. The moment they steer outcomes better, there’s a million excuses and reasons why people are going to want them to steer outcomes better.

Without pausing, I just get very scared that anybody thinks that they have any graph that looks remotely like this, being like, “It’s okay, guys, we’re progressing along this arrow, not that arrow,” and I’m just standing here being like, “Oh, I see you optimizing capabilities better. We’re screwed.”

**Adam** *01:26:25*

I agree that there can be some entanglement between these properties, and it is sometimes hard to know what really is advancing capabilities and what that even means. I would claim that this methodology gets pretty close to what you’d want, where if you just have a robust enough battery of capabilities benchmarks, especially in areas that you’re concerned about, like maybe cyber capabilities.

We definitely have seen empirically that it’s possible to develop techniques that improve some properties but not others. So yeah, maybe this whole enterprise is very risky. I would definitely acknowledge that.

**Liron** *01:27:03*

It’s the ultimate dilemma because the thing we’re trying to stop is being better at getting what we ask it or what we want. It’s like, “No, don’t make it too good at getting what we want, because eventually it’ll get stuff that we don’t want, ‘cause it’ll just be good at getting stuff.” It’s horrible. It’s a real slippery slope because I’ve personally enjoyed every additional increase that I’ve gotten in getting what I want. I’m loving it. But at some point somebody has to stop.

**Adam** *01:27:29*

Obviously, around the time when there are stronger political pressures to stop, we would be able to evaluate just how much risk we’re willing to take in different dimensions. We might agree that actually it makes more sense not to continue broader types of research, though I think that this is a good middle ground.

## Governance Over Technical Research

**Liron** *01:27:54*

Heading toward the wrap-up. We’ve covered so many big concepts that you’ve been publishing research about. We covered the statement on AI extinction risk. We covered superintelligence strategy and MAIM, which stands for Mutually Assured AI Malfunction. We covered AI betrayal, and these are all woven together in a tapestry. We covered international AI slowdown is ready whenever politicians are, and we’re gonna be covering more CAIS research from you and your colleagues very soon. Anything else you wanna add to that?

**Adam** *01:28:24*

I would just say in general that my thinking has definitely shifted over the past few years on the relative importance of technical research versus governance work, and I think that that is a shift that many people have had within the AI safety community.

I feel like we’re mostly good on the margin in terms of technical safety research. Obviously we can have more, but now it seems like the most important activity is, A, getting the word out there to the general public that AI poses big risks, and then second, helping to sway decision makers to maybe prevent us from catapulting ourselves through this collective action problem into powerful AI systems that we can’t manage.

**Liron** *01:29:10*

I agree. I certainly see it as my own personal best point of leverage to help move the Overton window. I also see it as my point of leverage to raise the quality of debate and bring back debate as a social institution when we need it most. This is a time when we could really use high-quality debate. Am I right?

**Adam** *01:29:27*

Yeah, definitely. I appreciated our discussion and what we managed to discuss as we were having our disagreements. I hope a lot more like this happens.

**Liron** *01:29:38*

Do you wish that prominent people, when they come out and make statements — I mean, think about Mark Zuckerberg — “Everybody gets a superintelligence, it’s fine. Why would people build this if they thought that it would be dangerous to humanity? Why would they do that? I don’t know, so I’m gonna build it.”

When people make prominent statements like that, don’t you think our society would work better if they went into a debate forum like Doom Debates?

**Adam** *01:30:01*

I certainly think that would make it harder to have a purely rhetorical or strategic approach to your public communications, which is maybe something I attribute to Mark a little bit. I’m not sure what he thinks at the end of the day, but I’m not sure that he necessarily sees superintelligence as just something that you have in your pocket.

In any case, I think it would be useful for more debates to be happening.

**Liron** *01:30:26*

The same logic that has built this nice expectation that presidential candidates have to debate each other, gubernatorial candidates have to debate each other — after all, you’re gonna be in a position of power, we want your views to get challenged so we know who’s right.

That generalizes. I feel like society’s forgotten. The ancient Greeks knew it — weren’t they known for debating? Why can’t we do that? What have we lost? So that’s another lever, a point of leverage that I think Doom Debates can help with.

**Adam** *01:30:50*

If you have organizations like the AI labs that are gunning to become extremely influential, then potentially they should speak more candidly about how they see the calculus of what they’re doing, and they should potentially be forced to justify that in a setting like a debate. That maybe makes sense to me.

## Join the Center for AI Safety

**Liron** *01:31:14*

Very true. So what’s next for you? Are you gonna still be at Center for AI Safety, putting out more of these kind of research papers?

**Adam** *01:31:23*

Yeah. For the foreseeable future, I’ve enjoyed my time at CAIS, and I can see that continuing further into the singularity.

**Liron** *01:31:31*

Great, and I think your call to action for viewers is, hey, consider if you can join an organization like CAIS. Would you want people to email you? What kind of skill set should make them wanna email CAIS?

**Adam** *01:31:42*

We’re pretty interested in hiring researchers, writers. I would just recommend looking at our job board in general. There’s definitely a lot to do, and we can use real talent.

**Liron** *01:31:52*

Great. We’ll put up a link to that in the show notes. Adam Khoja, Center for AI Safety. Thanks for coming on Doom Debates.

**Adam** *01:31:59*

Pleasure was mine.

Doom Debates’ Mission is to raise mainstream awareness of imminent extinction from AGI and build the social infrastructure for high-quality debate.

Support the mission by subscribing to my Substack at [DoomDebates.com](https://doomdebates.com) and to [youtube.com/@DoomDebates](https://youtube.com/@DoomDebates), or to really take things to the next level: [Donate](https://doomdebates.com/donate) 🙏

Source: https://lironshapira.substack.com/p/usa-and-china-will-each-be-betrayed#transcript
