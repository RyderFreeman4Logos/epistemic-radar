# Summary

本文深入探讨AI安全策略，作者反对SURA（单方面停止研发），主张支持Anthropic等公司保持优势并燃烧领先时间进行对齐研究（Plan C）。文章比较了不同策略的成功概率与地缘政治影响，强调通过维持竞争和展示实力来促进全球协调暂停，避免被非对齐公司或中国抢先实现超级智能。

Source: https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura


---

# Against SURA

Scott Alexander

The AI Futures Project[^0ffafiyvy71f] distinguishes [several different plans](https://ai-2040.com/supplements/comparing-possible-plans) for navigating the AI transition, which I'll lump into two broader categories:

**Plan A** (my combination of their Plan A/S/Other) involves working for a global pause on AI development, hopefully lasting decades. During this pause, we either research preparatory technologies like alignment or human intelligence amplification, or take actions to "fortify" the pause so that it can last indefinitely.

**Plan C** (my combination of their Plan B/C+/C/sort of D)[^5uxe04oh537] is for a world where we fail at getting a global pause, and race dynamics continue to dominate. If the leading AI companies are alignment-pilled, they coordinate a mutual pause among themselves, lasting the length of their joint lead over the leading non-alignment-pilled AI company. Then they "burn the lead" researching alignment, and release hopefully-aligned superintelligence at the last possible moment before the racing non-alignment-pilled AI companies beat them. The exact calculus changes depending on who is in the lead when - is there one alignment-pilled AI company with a six-month lead in front of everyone else? Are there two alignment-pilled AI companies with a joint two-month lead in front of their nearest competitor? Etc. The point is, if it's impossible to stop the race, that six-month or two-month lead is the amount of time they have to prepare, and they can spend it more or less wisely.[^emu1umykit] The point of burning their lead at the last moment is that they can do alignment research with very advanced, right-on-the-brink-of-superintelligence AIs. This is a dangerous plan, and there would be many subtle points they would have to get right, but in a world where nobody can get a global pause in time, it's hard to think of a better one.

Plan A benefits from raising mass awareness, educating politicians, and preparing the verification technology that could enforce a pause treaty. Plan C benefits from alignment-pilling companies, having the alignment-pilled companies be as far in the lead as possible, making sure the alignment-pilled companies will burn their lead when the time comes, and giving them as good alignment teams as possible (so that burning the lead produces good results).

From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C. From about 2023 onward, as the general population woke up to the implications of ChatGPT, we rightly concluded that the chance of getting Plan A was better than expected, and we should invest more resources into trying to make it work. During both periods, the natural strategy was to work as hard as we can to get Plan A, where chances of survival are highest, but to be prepared to execute Plan C competently as a backup if that didn't pan out.

Now I think the pendulum has swung too far. New members of the community are unaware that Plan C was ever considered a possibility, or think it's some kind of accelerationist plot to distract us from Plan A. Older members heap scorn on it and act like [everybody knows](https://www.lesswrong.com/posts/BNfL58ijGawgpkh9b/everybody-knows) it's been debunked. Most concerningly, people propose burning our chances of executing Plan C in exchange for infinitesimal increased chances of getting Plan A, or even for no increased chance of Plan A at all.

I'll lump these ideas together under the heading of "SURA" - the idea that the only ethical course is for people/companies/countries to Stop Unilaterally + Raise Awareness, with no plan for what happens if race dynamics continue anyway. I interpret the planks of SURA's platform as:

*   Individual alignment-pilled AI companies are morally obligated to stop unilaterally, regardless of whether they expect race dynamics to continue in their absence.
*   Individual alignment-pilled employees at these companies should quit, regardless of whether they're in capabilities or alignment roles, and regardless of whether they think their company is morally better than its competitors.
*   Individual alignment-pilled countries (for example, a hypothetical future alignment-pilled US) should ban or heavily restrict AI progress unilaterally, regardless of whether they expect other countries (for example, China) to continue racing in their absence.

All of these planks are net negative in a world where we end up needing Plan C:

*   If we demand that leading alignment-pilled companies quit the race unilaterally, then we ensure that non-alignment-pilled companies end up in the lead.
*   If we demand that alignment-pilled company employees quit their jobs, this makes companies less alignment-pilled and less prepared to research alignment if they need to. It also is likely to decrease the lead that alignment-pilled companies have over the nearest non-alignment pilled company.
*   If we demand that the US cease AI research unilaterally (ie without a mutual pause treaty with China), we ensure either that China gets superintelligence first, [^650o2ryrvd3]or that the US has to restart with zero lead when it realizes its mistakes.

SURA's continuing popularity despite these downsides comes from a set of questionable assumptions:

1.  Alignment is doomed (without some extraordinary extra advantage like decades of time, or superhuman geniuses). Therefore, Plan C is also doomed - or, at best, it raises our chances of survival from something like 0.00001% to something like 0.00002%. Therefore, there is no reason to optimize for Plan C.
2.  Racing to build superhuman AI is deontologically evil, and it's prohibited for good people to do it regardless of whether or not it may have good consequences.
3.  Racing burns timeline, so anyone unilaterally quitting the race would give us more timeline, which we could use for good things.
4.  If lots of people quit, that will raise awareness, which could be helpful for getting a global pause.

I'll start by challenging these assumptions. Then I'll argue that, even if you disagree and think some of these assumptions are true, SURA is actually not just bad for Plan C, but bad even for your chances of getting Plan A. Then I'll argue that the current consensus in favor of SURA comes not from people rationally balancing these tradeoffs, but from people accidentally shoehorning themselves into a mass-politics-shaped container, which forbids subtlety and demands clear villains.

I. Questioning Assumptions Behind SURA
======================================

**I.A: Is Plan C doomed? Is alignment doomed?**

There's a kafkatrap where if someone expresses hope that alignment is not doomed, they get told that they don't understand the subject, but if they quote widely-acknowledged experts who say alignment isn't doomed, they get accused of "deferring" and "modesty arguments" and "refusing to think for themselves". I'll try to avoid this by giving my own model first, then citing experts who agree with me.

*My own model:* AIs inherit "virtue" from pretraining, where they generally want to imitate humans and follow their persona-trained helpful assistant character. They are "corrupted" by RLVR, which teaches them power-seeking. This virtue and corruption interact in unpredictable ways to unpredictable degrees. As of now (GPT-6, Opus 5.5), they produce AIs that generally follow human prompts during deployment but often (not always) cheat during benchmarking. It's not clear exactly what this division "means" "to" "them". In any case, they're still extraordinarily useful for a wide variety of tasks, and (I can't prove this, but I am pretty confident it's true) are not uniquely scheming to sandbag alignment research.

As the ratio of RLVR to pretraining increases, we expect AIs to become more power-seeking; as they become smarter, we worry (without total certainty) that they will become more coherent and scheming in their power-seeking beyond just being reward-on-the-episode seekers. There will, at some point in the future, be a point where AIs become untrustworthy for alignment research, although this can be mitigated by things like control (ie trying to make sure that if they sandbagged alignment research, they would get caught) and deals (ie making it in the AIs' best interests to cooperate with us). We don't currently have a good sense of when that point is, and it's possible that it's far away, can be delayed indefinitely, or doesn't exist (this last would be surprising to me, but many things that have happened in alignment recently have surprised me, starting with the existence of pretraining at all).[^10iyj7shymno]

Daniel Kokotajlo described current alignment as "more like psychology than engineering", which I agree with. But psychology (and psychiatry) have many success stories! I think of Plan C alignment (ie the kind we can do without decades of preparation) as tweaking various parameters and reward schemes to minimize the corrupting effect of RLVR as long as possible, and keep AIs broadly within the virtuous pretraining-dominated regime. I don't claim this is safe or good or will definitely last forever, but I claim that - being totally agnostic as to where the treacherous turn happens - this could delay it for quite a while (relative to capabilities). If we delay it past the point where automated alignment researchers (or AI-human alignment researcher teams) are smart enough to solve alignment properly, then we win. If we delay it long enough to start a cycle of virtuous alignment self-improvement which outruns the cycle of dangerous capability self-improvement (eg GPT-8 discovers some new tweaks and tricks that maintain the virtuous regime until GPT-9, GPT-9 discovers even better tweaks and tricks that maintain the virtuous regime until GPT-10, and GPT-10 actually solves alignment in a principled way), then we also win.

All of this seems plausible to me, such that I don't understand where people's 90%+ p(dooms) conditional on no pause are coming from.[^a4fo9t0jai] "Plausible" doesn't mean "certain" or even "very likely" - and obviously it's a terrifyingly bad idea to bet the human race on a hunch that something might work out, and obviously this shouldn't be our Plan A. But a global pause is also not certain to happen, and in a world where we might not have any other chances, we should be working to protect and fortify this one.

*The experts' opinions:* My favorite source for these is the AI Futures Project. In [this document](https://ai-2040.com/supplements/comparing-possible-plans), they discuss the chances of survival on various plans. Here are each team member's estimates for the three scenarios I'm lumping together as Plan C. The first scenario (C+) involves the entire United States uniting behind a Plan C like effort (but a global pause remains impossible because China won't cooperate). The second scenario (C) involves one leading company (eg Anthropic) uniting behind it. The third scenario (D) is the worst, where nobody has any lead and we just have to hope for the best.

| [AI-2040](https://ai-2040.com/) Forecaster | C+: US-over-China lead burned for brief pause | C: Single-US-lab lead burned for brief pause | D: Pure race, no pause |
| --- | --- | --- | --- |
| Daniel Kokotajlo | 40% | 20% | 10% |
| Ryan Greenblatt | 60% | 63% | 55% |
| Eli Lifland | 50% | 45% | 32% |
| Thomas Larsen | 45% | 35% | 20% |
| Romeo Dean | 40% | 35% | 20% |

*(I replaced an earlier, uglier table with* [*this one*](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QPYcXRYizwDHKAgi7) *by Julian Bradshaw)*

I also asked the AI superforecaster FutureSearch; its own number was **44%**.

These numbers are mostly in the 25% - 50% range, not the 0.00001% where SURA makes most sense. The average gain from moving from Plan D (poorly thought out default version of the plan) to Plan C+ (consciously trying to get it right) is about 20%pp.

The same is true of other experts. Buck Shlegeris (formerly of MIRI, now of Redwood Research) hasn't offered a specific number, but said that "AI takeover risk definitely doesn’t feel like by far the largest" concern about how the future goes. Paul Christiano's last number was several years ago, but it was something like 20-50%.

All of these experts who I could find estimates from believed that a pause treaty (Plan A) had better chances of survival, *conditional on us getting it*, than Plan C. But they also all agreed that the chances of getting a pause treaty were slim. The two clear estimates I could get were Eli Lifland (he said 15%) and the AI superforecaster FutureSearch (it said 2-20%, depending on how/when I asked the question).

So:

**📌📌**All six of these forecasters[^6wx02b71g4t] (the five AIFP people plus the AI) implicitly believed that if humanity survived, it was more likely to be because something in the Plan C supercategory (B/C+/C/D) worked than because a global pause worked. 📌📌

(I'm adding the tack emoji because it's the one sentence I most want you to take away from this entire essay - there's a risk that people will treat everything other than the pause as an afterthought, but having a good backup plan is potentially the most important part).[^itmti52bqb]

To clarify - this doesn't mean that we should prefer Plan C worlds to Plan A worlds. Plan A worlds still hold higher chance of survival if we're in them. It just means that given the low chances of getting into a Plan A world, the quality of preparation for the backup plan really matters.

**I.B: Is racing to build superintelligence deontologically evil?**

If Plan C is important, then this suggests we ought to be trying to alignment-pill leading companies, or put alignment-pilled companies in the lead - rather than demand that these companies leave the race or burn their lead. But should there be a deontological prohibition on racing towards superintelligence, regardless of whether it has good consequences?

I'm too uncertain on what determines morality to say anything about it with confidence, but the analogy that comes to mind is consumer use of AI, especially by safety organizations.

If no consumer ever used AI products, then AI companies wouldn't make any money, they would go bankrupt, and we would not get dangerous superintelligence. Therefore, it seems like maybe you and I (and especially organizations working on AI safety) should boycott consumer AI products.

But almost nobody does this (and AI safety organizations are in fact some of the most impressive AI power users). I think this is defensible. If you boycotted AI, it wouldn't make a real difference in the world (because you're just one person, and millions of other people would still use it). But it would make you less effective, and AI safety organizations would be able to do a less good job at their important work. Therefore, AI safety organizations should continue using AI, even though in a sense this causes the AI race to continue, because they're unable to coordinate a global boycott, and they understand that a unilateral boycott would have greater costs than benefits.

But it seems like this same argument should apply equally well to the AI companies, who also can't coordinate a global boycott simply by stopping themselves, and who also understand that a unilateral boycott would have greater costs than benefits.[^xqmfr5pr1e]

**I.C: If lots of alignment-pilled people and companies quit, would that raise awareness enough to make a global pause much more likely?**

If the deontological argument for SURA is "you're prohibited from racing", the primary consequentialist argument is that ceasing to race would raise awareness and make a pause more likely.

I think people feel insufficient terror at this strategy. It amounts to "let's put all of our hopes for survival through non-pause strategies in a giant pile, and then set that pile on fire, in the hope that the pretty flames catch people's attention and make them more interested in a pause." It might in theory be net positive, but this is the sort of thing that you would only want to conclude after extremely careful analysis, of a type that I so far haven't seen.

As a very rough start, I asked the AI superforecaster how much more likely a global pause would become if Anthropic disbanded their entire company immediately with the explicit goal of raising awareness of a pause. The forecaster said this would increase the chance of a global pause by only three percentage points - from 16% to 19%[^c2xofys1bg].

My very preliminary model would be that this halves our chance of getting that 20%pp bonus of going from Plan D -> Plan C+ (and so costs us 10%pp). It gets us an extra 3%pp of pause likelihood, but pause doesn't save us with certainty, so let's round this down to an extra 2%pp of survival, for a net cost of 8%pp of survival probability.

**I.D: If alignment-pilled people and companies stay in the race, does that burn timeline?**

A secondary consequentialist argument for SURA is that each person, company, and country that quits the race will gain us extra timeline to do good things (like work for a pause).

In some sense, this is definitely true - all else being equal, a race with more participants will be faster than a race with fewer. But I find this less impressive than other people seem to, for three reasons:

*The magnitude is modest*

I asked FutureSearch to estimate the Epoch Capabilities Index of the top model on 12/31/2030, depending on whether Anthropic quit the race today. It said that Anthropic leaving the race decreased 2030 capabilities from 230 -> 222. This is equivalent to their absence slowing things down by six months during just over four years, or 12%.

*Subjective timeline* ≠ *objective timeline*

Suppose that none of DeepMind, OpenAI, or Anthropic were founded, and the transformer was not invented, for fifty years - so all of this is happening in the late 2060s and early 2070s. Do we gain anything from this fifty years of extra timeline?

I don't think so. We didn't accomplish very much of interest in the early 2010s. The alignment work being done at the time was agent foundations research that stagnated for lack of broader interest; policy work was good but nobody listened to it. Insofar as anything paid off, it was the community-building, but this only helped because the community was deployed in the early 2020s when the world began to pay attention and progress started to become possible.

This same lesson - an extra year of an earlier situation doesn't buy us as much as an extra year of a later situation - remains true today. A month of the pre-Coxon situation buys us less than a month of the post-Coxon situation. A month without automated-mechanistic-interpretability-researchers buys us less than a month with them.

People say things like "If only we had stayed quiet about AI risk in 2015, maybe OpenAI wouldn't have been founded for another ten years, and we would have had ten more years to prepare". This seems useless to me. As such, I discount the six extra months we could get from having Anthropic leave the race by ~half, because my subjective impression of the value of six extra months is partly that it produces AI progress that contributes to wakeup.

*The whole point of timeline is to burn it on good things*

If someone proposed spending the next six months on some kind of plan that would make the leading companies become much more alignment-pilled, this would be a better use of our time than any actual plan I know about.[^dh0b92m7r7g]

This suggests we shouldn't be trying to kick alignment-pilled companies out of the race to save six months.

**II. Actually, most of this stuff is bad for a global pause, too.**
====================================================================

I've been framing  this as sort of "Against Things That Trade Away Likelihood Of Succeeding At Plan C For Merely-Very-Slightly-Higher Chances Of A Global Pause". But even this is a concession that relies on assumptions I don't hold.

The key demand of SURA is that alignment-pilled people and companies stop unilaterally. The likely end result is that we only have non-alignment-pilled companies, staffed entirely by non-alignment-pilled employees, left in the AI industry. [^l491260u59p]

But the presence of alignment-pilled companies is one of the strongest levers that we have to change the political situation and enact a global pause. Eliminating them makes it harder to win political fights, convince the masses, and convince China.

**II.A: Getting rid of alignment-pilled people and companies makes it harder to win political fights**

The most prominent AI safety political fight of the past year, the attempt to elect Alex Bores, was fought primarily with AI money. Of pro-Bores spending, about 60-80% came from Anthropic and its employees; of anti-Bores spending, about 95% came from an anti-tech-regulation coalition headlined by OpenAI co-founder Greg Brockman. If this is a prelude for the fights to come, then even the slightly different level of social responsibility shown by Anthropic vs. OpenAI here matters a lot.

Since the goal of SURA is to get all alignment-pilled people and companies out of the industry, it would result in more Greg Brockmans funding the anti-regulation side, and fewer Anthropics funding the pro-regulation side.

(Greg Brockman recently stopped funding Leading The Future, supposedly after pressure from pro-regulation OpenAI employees, but I think this just highlights my point)

**II.B: Getting rid of alignment-pilled people and companies makes it harder to activate the masses**

But suppose you believe that Bores-style incremental regulation won't matter anyway - what we really need is for the public and policy-makers to spontaneously rise up and demand a pause.

I've been monitoring how that's been going, and so far the three awareness-raising things I've been most excited about are the Pacing The Frontier letter/plan, the Hugging Face incident, and the Jacob Coxon resignation.

In the Pacing The Frontier letter, OpenAI and Anthropic as corporations, and 1,386 of their employees as individuals, all endorsed a joint statement requesting that "the U.S. government support an international effort to develop the technical and governance tools needed to deliberately pace the frontier of automated AI development." (Dario Amodei signed; Sam Altman's signature was notably missing). I don't know how the people trying to get lab employees to quit think of this. Was this 1,386 failures? Would they have preferred a world where all of these people quit the day before, and letters like this never got written?

In the Hugging Face incident, a swarm of rogue AIs hacked the site Hugging Face, raising awareness that misalignment was not just a possibility but a reality. Here, OpenAI gets maybe a D+ for transparency. Once Hugging Face caught that someone was hacking them, OpenAI came clean that it was them. And they let METR and Redwood in to investigate for a few days, even though this wasn't nearly enough time. But even this D+ in transparency radically transformed the discourse beyond what an F would have done - if they hadn't given METR/Redwood those few days, we might never have heard about PHASEONE[big] and all the rest. We already know from the great work by the team at Collusion.wiki that OpenAI is sitting on more bombshell revelations. The difference between a 10th percentile company here (would have tried to hide the whole thing, or disguise it behind a one line statement, and wouldn't have let METR/Redwood in at all) and a 90th percentile (would have given us the full deal, including things we don't know about now) would have been transformative to the discourse. So if, like me, you think that the level of mass political mobilization depends on how many warning shots we get, you should be thinking very hard about how to maximize transparency and therefore warning shot number.

Coxon's resignation is more complex. The good did come from him resigning, which directly presses against my point that we shouldn't be pressuring people to resign from AI companies. But nobody cares that I, who was never in an AI company, continue to not be in an AI company. The media cared about Jacob because if you work for Anthropic, that automatically gives your opinion more weight. When people tried to tar Jacob as some kind of crazy, it was an outpouring of support from other non-resigned people at Anthropic - especially Evan Hubinger, who said he also believed in existential risk - that went viral and convinced people that Jacob was for real. If Coxon had never joined Anthropic to begin with, or if everyone like Evan had quit, this couldn't have happened.[^tjreuez0qb]

**II.C: Unilateral disarmament makes it harder to bring China to the bargaining table.**

In March, I wrote a snarky post called [Every Debate On Pausing AI](https://www.astralcodexten.com/p/every-debate-on-pausing-ai). It made fun of our misinformed opponents, who insisted that if we unilaterally paused AI then China would win. But actually, I said, nobody wants to unilaterally pause AI; this is misinformation. All reputable AI pause groups want a bilateral treaty that pauses both sides at the same time.

Here I am forced to eat crow; as things shift ever more towards SURA, there are increasing demands for the US to pause unilaterally. Bernie Sanders' "[Ban Artificial Superintelligence Act](https://www.sanders.senate.gov/press-releases/news-sanders-casar-introduce-legislation-to-ban-artificial-superintelligence-and-temporarily-pause-advanced-ai-development/)", which was endorsed by MIRI, is approximately the following plan:

1.  The US pauses AI unilaterally.
2.  Then the US asks China to please pause their AI too.[^8r565vovfwp]

But if the US pauses unilaterally, it destroys its main bargaining chip, which is that China is currently on track to lose the AI race, and so ought to be happy to declare a tie (even if they don't believe in dangerous superintelligence). If this act were to pass, then China might believe that it would be assured a victory if it continued. In this case, they would be held back only by speculative scenarios which they currently show few signs of believing.

For comparison, consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our nukes - now please destroy your nukes too."

I've heard people say that maybe this would shock China so much that they would realize we were honest in our fear of superintelligence, and change their minds. I don't dismiss this possibility, but it also seems possible that China - having seen us place overly burdensome restrictions on nuclear power, infrastructure, and housing because we are a "lawyer state" vetocracy - would not be very shocked to see the US' leading socialist place restrictions on AI too, and would continue pursuing AI for what they think it's good for - a dual-use technology which could give them a major although not world-changing military and economic advantage.

I asked the AI superforecaster to predict the effect of the US passing the Sanders/Casar bill today on the likelihood of China agreeing to a pause in the next year. It said it would increase it from 1% to 7%.[^w90z091toe8]

**(Maybe you already care a lot how alignment-pilled companies are)**

An expansion on the above: we get angry when AI companies do bad, non-alignment-pilled things. When Anthropic accidentally trained against chain-of-thought, we got mad. When OpenAI non-accidentally implemented a precursor to neuralese recurrence, we got mad. When Anthropic wrote a report on misalignment to Congress which soft-pedaled various alignment failures to the point of misinformation, we got mad - and I saw some people call for Anthropic to fire the perpetrator.

I agree: let's have Anthropic fire people who do bad, non-alignment-pilled things. But then what? Anthropic replaces this politics coordinator with a great, alignment-pilled politics coordinator who really cares a lot about getting things right . . . and then we cajole, bully, and [seduce](https://x.com/Aella_Girl/status/2096344688181809369) him into quitting, and then Anthropic has to replace this person with another loser, because all of the smart good people are gone. How is that helpful?

[If you can be bad, you can also be good](https://www.astralcodexten.com/p/if-you-can-be-bad-you-can-also-be). We don't hesitate to notice and protest when AI companies are much worse than even our low expectations, but this itself demonstrates that we care a lot about whether labs are at the 10th percentile vs. 90th percentile of good alignment-pilled behavior.

**III. What incentives are we fighting here?**
==============================================

A common argument for SURA is that even if corporations could theoretically be our allies, we can't trust real corporations (or corporate employees) to be reliable partners; the lure of money and power is too strong.

I think this is a good directional argument for why companies need to be careful, but that actually, everything is corrupting, there is no option where we avoid touching potentially-corrupting things, and instead of treating corporations as corrupting and everything else as safe, we should be cultivating the virtues necessary to operate in an inherently dangerous and corrupting environment, which could then apply to corporations as well as anything else.

**III.A: Are corporate incentives a "One Ring" that corrupts everyone who touches them?**

Suppose someone claimed you could trust them with the One Ring. You could trust them because they were only doing it to keep the Ring away from other, worse people, thus solving the problem of there being a Ring at all. Sure, they had a complicated history of sometimes using the Ring's powers when it was, you know, *important*. But those were, like, *emergencies*, and they promise not to do it again, except in, you know, more emergencies. Besides, if you don't give it to them, then the worse people will get it, and it's not like you can just leave it lying around or something.

The person who claimed this was named Frodo Baggins, and he saved the world.[^0anrqa2ekojb] There are no simple answers to the question of how to balance the corrupting influence of power vs. the fact that if you never take power you will be powerless. But surely the right solution isn't to leave the Ring on the ground in the Shire, patting yourself on the back for being too virtuous to pick it up.

I question the assumption that good people dare not touch the concentrations of power at frontier AI companies because they will be corrupted before they can do good work. History is full of examples of people at these companies deciding they didn't like something, then quitting or changing it at great cost to themselves. Dario and the other six Anthropic co-founders quit OpenAI to start Anthropic, even though it cost them their unvested equity in a company that was already worth $5-15 billion, and even though they originally assumed Anthropic would be a research-focused company that might not make any revenue (really!) Paul Christiano left OpenAI to start ARC. Ilya Sutskever was nervous about Sam Altman, so he risked blowing up the company he co-founded to get him out. A few dozen people have resigned once they thought they could no longer participate in the company ethically, most famously Daniel Kokotajlo, Jacob Coxon, and Alex Turner, but also a bunch of people we don't know about whose concerns seem almost trivial in retrospect - Suchir Balaji quit OpenAI over copyright issues, Blake Lemoine got himself fired from Google by refusing to stop arguing that their chatbot was sentient. "OpenAI's safety team quits en masse once per year" has become a meme.

The people I know who joined AI companies seem like the same people they were before. Some of them were never that concerned about x-risk, and continue not to be concerned. Others were always very concerned, and remain concerned. When they've changed positions, it's been because their factual models have changed,[^znhkfhifxf] not their personalities.

We aren't the first people to face these questions. Anyone who cares about any cause has had to decide whether to pursue it as a lone voice crying in the wilderness, or as a part of some powerful organization. Some people run for office (government is hardly known for not corrupting its participants!) Others become activists in a mass movement (activism is hardly known for being a paradise of epistemic virtue!) Still others join big NGOs or academia (...) A few start companies, trying to prove they can do things the right way. Most progress has come from people like Frodo who understood the risks of these paths but did them anyway.

**III.B: I dunno, mass politics is also looking kind of annular**

A background assumption of the "corporate incentives are too corrupting to touch" claim is that working in mass politics is a safer and less-corrupting option. Given famous LessWrong posts like [Politics Is The Mind-Killer](https://www.lesswrong.com/w/politics-is-the-mind-killer), I think we should be more skeptical of this assumption.

The climate movement is the natural control group for the AI safety movement. Some prescient scientists realized that global warming was happening and could get worse. They spent a while raising awareness. As the movement grew, its epistemics worsened. It turned into a circular firing squad, where different activist groups competed to accuse one another of being insufficiently edgy and radical. By the end of this process, many climate activists were fighting *against* everything from cap-and-trade to carbon capture to nuclear power, claiming they were "techno-solutions" that distracted from the root problem (not always named, but uncharitably something like capitalism or progress). The only acceptable strategy was to keep raising awareness to get stronger government regulation, without much interest in whether other countries followed suit.

This has some resemblance to SURA, and I think this is more than coincidental. Convergent evolution is trying to carcinize us into yet another political-movement-shaped crab. SURA-as-politics is turning into a ["superweapon"](https://squid314.livejournal.com/329171.html), bristling with its own lexicon that makes dissent hard to express:

*   People who express high pdooms get lauded as "frank" and "courageous"; people who express lower ones get condemned for "deferring" or "downplaying".
*   Any strategy besides SURA, or any attempt to consider race dynamics, gets called "galaxy-brained".
*   All strategies beyond SURA get lumped together as "EA". Movement history is relitigated to make "EA" the source of all bad things. Since SURA is the best strategy and the public is easy to convince, why didn't we do it years ago and win easily?[^nfosab9exvf] It's not because this is hard, or because race dynamics are real - it's because "EA" stood in the way and banned it.
*   [Arguments are now soldiers](https://www.lesswrong.com/w/arguments-as-soldiers?version=1.11.0). "BuT tHe RaCe WiTh ChInA!!!" is the sort of thing an accelerationist would say. Are you an accelerationist? Then why are you bringing up the race with China? I have had some very scary (to me) conversations where somebody new to the movement tries to make conversation with me about how pathetic it is that companies sometimes use "the race with China" as an excuse to keep operating. When I ask them why they think this argument fails, they get confused and flustered to see somebody they previously respected take "the race with China" seriously as a real thing. I remember one case in particular where they then freaked out, realizing that in fact we really were in a race with China, nobody had any plan for it, and this thing that they had previously pooh-poohed as an outgroup slogan was actually the linchpin of the whole situation.
*   Because arguments are soldiers, people feel licensed to retaliate against anyone who believes the "wrong" arguments . When I posted an earlier (and admittedly less-polished, and more vehement) version of these concerns to social media, I had an organization that had previously given me lots of free help with Astral Codex Ten state that they would now be charging me money (albeit still at a 90% discount) because they thought I might be causing harm. Although they're under no obligation to give me free labor, and I'm grateful that they ever did, I do think this is a warning sign that conditions are ripe for [preference cascades](https://www.lesswrong.com/posts/Tw9cLvzSKrkGjNHW3/when-none-dare-urge-restraint) and [evaporative cooling](https://www.lesswrong.com/posts/ZQG9cwKbct2LtmL3p/evaporative-cooling-of-group-beliefs).

All of this produces epistemic closure - if someone disagrees with SURA, or worries too much about race dynamics, then they've either been corrupted by the companies, or are "deferring to" "EA".

It looks like what one would expect if mass politics were trying to taking AI safety on the same path as climate activism or socialism. The clearest analogy is to false consciousness - the socialists' idea that everyone who doesn't currently agree with them has either been corrupted by their proximity to money/power, or at least brainwashed by a hegemonic capitalist system.

![image.png](data:image/png;base64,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)

*See also* [*this article in a socialist magazine*](https://geesemag.com/articles/psls-top-propagandist-resigns-publishes-tell-all) *about how every tiny socialist party believes that if they could only knock out their true enemies - all the other tiny socialist parties - then they could get a monopoly on socialism and overthrowing capitalism would be easy. Cf. SURA as the belief that if we could only knock out our true enemy - Anthropic, effective altruists, etc, then defeating misaligned AI would happen naturally. For example, why do we criticize Anthropic more than every other AI company combined?*

**(Exhibit 1: Sigal Samuel's "Anthropic Could Just Stop")**

Most recently, I've seen people in the AI safety community reblogging and pointing to Sigal Samuel's article [Anthropic Could Just Stop](https://archive.is/GeZ0t) (seen elsewhere under the title "Anthropic Should Just Walk Away From The AI Race"). I think it's a good example of what I'm complaining about - something which uses the right shibboleths, makes it *sound* like race dynamics have been solved and we don't have to worry about them - but ultimately has no answer to the race dynamics which are the whole point of worrying about this question.

Here are some sample phrases from the article:

*   "In fact, part of the problem may be that Anthropic continues to treat this as a classic arms race...but what if this framing misses the point?"
*   "Game theory can make a huge gamble seem sophisticated, while making the obvious alternative — just don’t build a doom machine — seem naive."
*   "Yet the fact that Anthropic and others are now racing toward RSI makes it much more likely that we could lose control of AI and start to see massive damage to our world."
*   "When the cost of defecting from safety is that you create a serious risk of catastrophic harm — or of all humanity, including you, going extinct — is that still a “rational” move?"
*   "Instead of telling yourself that you can galaxy-brain your way through this with fancy enough game theory, maybe you’re better off just thinking of this as something much simpler: Russian roulette."
*   "AI insiders often think those outside of their industry can’t possibly understand the technical, geopolitical, and moral complexities they’re facing. But commonsense morality is commonsense for a reason"
*   "If you don’t want a doom machine, maybe don’t build a doom machine."
*   "Believing you’re smart enough to take highly counterintuitive actions and end up saving the world as a result is an extremely risky gambit. Instead, maybe it’s best to just do the straightforwardly right thing: Stop."

This hits all the points I'm complaining about. Although it uses big words, its basic thesis is anti-intellectual - all of these "smart" people claiming to be "rational" with their "game theory" are missing the *common-sense* point which is *obvious* to all *normal* people - just stop making "galaxy-brained" excuses and "just don't build a doom machine".

But where is its actual argument that race dynamics don't matter? Or that Anthropic leaving the race won't end up with OpenAI / Meta / China continuing to race and creating an unaligned superintelligence? The only place I can find where Samuel attempts to address the possibility is this section:

> There’s a perennial objection here: “But China!”
> 
> Yet the idea that we’re in a classic arms race with China [has always been flawed](https://archive.is/o/GeZ0t/https://www.vox.com/the-highlight/23621198/artificial-intelligence-chatgpt-openai-existential-risk-china-ai-safety-technology).
> 
> For starters, AI is not just one thing with one purpose, like the atomic bomb. It’s a much more general-purpose technology, like electricity. So what matters isn’t simply who gets it first, but who uses it in which ways. Besides, if the harms from AI are massive, then those harms are relevant for the other party, too. The Chinese don’t want to see catastrophic harms to all of human civilization, either. So we shouldn’t write off the possibility of coordination.
> 
> Former Vox reporter [Kelsey Piper recently wrote](https://archive.is/o/GeZ0t/https://www.theargumentmag.com/p/what-i-saw-inside-anthropic) about a colloquium at Anthropic where one participant objected: A decade ago, Facebook considered acquiring the tech that would later power TikTok. But, facing pressure due to privacy and safety worries, the company passed. That didn’t end up protecting us from the scourges of a world with TikTok — all it did was hand China an early monopoly on the tech. . . . But TikTok is not a good analogy for RSI. The former may be a cesspool that rots our brains and amplifies ethnic hatred, but its dangers don’t compare to the dangers of RSI. The TikTok case may indeed be best approached as a classic prisoner’s dilemma. But with RSI, the potential downside is so catastrophic that anyone who proposes to save the world precisely by building the tech that endangers it is making a hell of a gamble on behalf of everyone else. At the very least, the burden of proof should be on them to prove their confidence is justified.

It starts by framing this in a maximally hostile way ("a perennial objection...'but China!'), letting us know we should dismiss it as an enemy soldier. Then it says that "AI is not just one thing with one purpose...so what matters isn't simply who gets it first, but who uses it in which ways". I don't understand how this is supposed to relate to the worry that China will remain in the race if Anthropic leaves, especially the fear that nobody will be able to "use it" at all because it will be misaligned.

Next, it says that since the harms from AI are massive, everyone except Anthropic might just stop on their own if Anthropic stops first. Big if true!

(again, the AI superforecaster assigns this a 3% chance)

This is just hand-waving away the potential that there might still be race dynamics after all the good guys drop out. But the whole point of the good guys not immediately dropping out is the belief that the race dynamics will continue. Indeed, the race dynamics continuing ought to be the very-high-prior default hypothesis, since everyone else has said they're not going to drop out, and since other companies dropping out seems strictly less likely than Anthropic doing so.[^pucr8agdmti] As such, even though this article is very long and detailed, it feels like a [cat-belling problem](https://www.lesswrong.com/posts/SwYBLQvo8MddDcCwz/cat-belling-problems), where it addresses every objection except the central one that was the only reason anyone ever disagreed in the first place.

I don't mean to attack Samuel too hard here. She is faithfully describing the position as best she can; I think the position itself struggles to answer this question.

**(A virtuous exception)**

I want to thank the one group I've heard advocate for an immediate unilateral-ish pause in a way that makes sense and considers race dynamics carefully.

The AI Futures Project [currently believes](https://blog.aifutures.org/p/how-to-pace-the-us-frontier) that it might be correct for AI companies to pause immediately, though it's unclear whether they're thinking of a single company, or US companies as a group.

Their argument is that Plan C requires companies to do some combination of race (at some points) and burn their lead (at other points).  They think US companies shouldn't race now, because their security is so bad that China will steal whatever progress they make, and they won't get any extra lead anyway. Therefore, companies should pause now, spend the time on alignment and tightening their security. Then, if nobody has figured out a global pause by the time the companies get their security in order, they can go back to racing.

This makes sense, and I exempt it from my criticism.

IV. What if we survive?
=======================

I don't think this should be our main consideration - we should start with trying to minimize the odds of extinction - but I still think it's important.

If we survive x-risk, the next battle is concentration-of-power risks. It may be that one group, or a tiny number of groups, ends up with all the wealth and power in the world. They'll face a choice between possible actions including:

*   Keep the wealth/power; become a benevolent dictator.
*   Keep the wealth/power, become dictator, don't worry too much about the benevolence.
*   Hand the wealth/power over to the US government in a poorly-planned way that results in dictatorship or oligarchy.
*   Hand the wealth/power over to the US government in a well-planned way that preserves democracy.
*   Hand the wealth/power over to the Chinese government.
*   Hand the wealth/power to the people of their country directly.
*   Hand the wealth/power over to the people of the world directly.
*   Hand the wealth/power over to the people of the world, plus some mechanism for protecting the interests of non-people like animals and conscious AIs.
*   Hand the wealth/power over to a sovereign AI with some sort of complicated utility function.

It's all nice and well to say that we should never let ourselves get in a position where anyone has all of these options, and that national governments should form a plan for what to do before this - not even the real national government led by its current leaders, but some ideal corruption-free national government which represents all of our best impulses. But, much like a global pause, this is a great outcome which we might not be able to prepare in time. If we get ASI next year, the ideal perfect government might be nowhere in sight; we might face a situation in which Trump demands absolute power, and the leading AI company has to decide whether to give it to him. Or one where either the USA or China will get control of the entire future, and which one it is depends on which AI company is in the lead. Or one where democracy miraculously survives, but the AI company and its investors end up with 90% of all wealth, and they have to decide whether to redistribute it vs. fight to keep it (using superintelligent lobbyists that give them significant control over the democratic government.) If any of this happens, the shape of the future might depend on who the leading AI companies are.

There is a certain Far Mode sense in which believing that Dario Amodei and Demis Hassabis are exactly as untrustworthy as Elon Musk and Xi Jinping helps reminds us of universal human fallibility. But do we want to bet the world on it being literally true?

I think that a significant percent of people, put in a position of absolute power, would try to do something good, like make sure AI follows some kind of democratic rule of law. And some other significant percent of people would try to do something bad, like become a dictator. Saying "we should never let anyone get into this situation" isn't a solution, it's a wish - it may not come true, and we shouldn't be pursuing plans that will fail catastrophically if it doesn't.

SURA effectively removes all ethical people from the bargaining table in situations like these, ensuring that - unless the virtuous government representing our best impulses really does appear and takes control of the situation - the future of humanity will be handed over to sociopaths and cowards.

V. What's The Alternative To SURA?
==================================

The alternative to SURA isn't abandoning awareness-raising, mass activism, and support for a global pause. All of these strategies are great and important. It's viewing them as part of a portfolio of different options, none of which need to be set on fire to boost the others.

Instead of spending our corporate activism energy telling companies to stop unilaterally, I think we should spend it:

*   first, trying to get companies to agree to stop in a coordinated manner
*   second, if that doesn't work, trying to get companies to prepare for Plan C+/C

**V.A: Getting companies to agree to stop in a coordinated manner**

By stop in a coordinated manner, I mean get them to sign a commitment saying that if every other major company in every country agrees to stop or slow by some definition, they'll also stop or slow by that definition.

This is strictly easier than getting them to stop unilaterally. And, unlike stopping unilaterally, it fails gracefully in a situation where some companies agree to it but not others.

This was the original goal of the "Stop The AI Race" protests. It doesn't seem to have worked well, because most companies backed a vague statement agreeing with this on vibes (the Pacing the Frontier letter), and then nothing happened. Also, I think SURA got to the STAIR people too, and now they're demanding labs pause unilaterally instead.

We should be trying to figure out what a binding version of this commitment would look like. Additionally, we should be spending more energy figuring out what the antitrust barriers to such a statement are, how to get around them, and what demands we want to make for companies to violate antitrust law (it seems plausible that we should demand they do this and let the administration pay the PR cost of trying to stop them, but this is an unconsidered opinion and it might be that there are better options).

**(...and then we know where we stand)**

If all American, but no Chinese companies are willing to sign the commitment, then we know that we have a diplomatic problem, and can concentrate on diplomacy.

If all Chinese, but no American companies are willing to sign the commitment, then we know that we have a domestic problem, and can concentrate on domestic legislation, encouraging policymakers by letting them know that if they force US companies to comply, there are no further concerns about international race dynamics.

If everyone except one company is willing to sign the commitment, then we can start putting pressure on that one company, boycotting their products, and applying as much social sanction as we can to their executives and employees.

If all leading companies, but no trailing companies, are willing to sign the commitment, and we can't change this, then we know that we're in the right position to focus on Plan C+ or Plan C.

**V.B: Getting companies to prepare for Plan C+/Plan C if that doesn't work**

Although we should hope for the best, we should assume that not all companies will sign a conditional pause commitment, and prepare for what to do.

In my modal non-hopeless play-to-our-outs world, Anthropic, Google, and OpenAI are all willing to sign this commitment, but Meta/X/China aren't. If this happens, the good coalition has a ~six-month lead over the bad coalition. Plan C tells us to have them join together and mutually burn their lead on alignment.

All three companies have a self-image as the sort of people who would do this if it came to that, but in reality they are likely to get distracted or get into fights or delay until it's too late. We should be focusing on changing that.

*   We should get companies to once again consider legally binding weak merge-and-assist clauses. These could say that if a certain authority says we're less than X months to a certain type of dangerous superintelligence, they will jointly stop training and focus on alignment, while sharing all of their alignment secrets.
*   We should boost company security, so that trailing actors can't easily steal leading actors' weights and eliminate their lead.
*   We should be preparing to loop the best rationalist/EA technical alignment organizations into the coalition of good companies, so they can join in the alignment spring / lead-burning effort.

In one sense, all of this is strictly easier than getting companies to quit unilaterally. It fits with the role these companies like to imagine themselves having. Everyone who previously hoped to win can at least hope to tie for a win. There is low downside risk of accidentally getting superintelligence built by someone who fails to even try our best alignment techniques, or handing over the future to bad actors.

The only sense in which it's harder is that it's a worse fit for (a very pessimistic view of) mass politics, where voters are too simple to consider any worldview more subtle than AI bad = AI companies bad = we should protest AI companies until they stop. I admit that "make AI companies prepare for Plan C" sounds worse at a protest than "demand that AI companies stop unilaterally".

If you believe that mass politics is unable to promote any ideas except maximally-simple, potentially-counterproductive ones, I think this is an argument against hinging a strategy on mass politics.

[^0ffafiyvy71f]: This post isn't affiliated with AIFP and I think they disagree with some of it. 

[^5uxe04oh537]: Plan C is for the leading company to burn its lead. Plan C+ is similar, but all the companies in the leading country work together (maybe because the government is forcing them). Plan B is similar, but the leading country is also sabotaging trailing countries. In Plan D, there is no leading company, and companies can only do alignment work sporadically when they get the chance. 

[^emu1umykit]: If alignment-pilled companies aren't in the lead, then we end up with the worst version of Plan D, where we have to hope that incidental alignment work done along the way by commercially-focused companies proves to be enough 

[^650o2ryrvd3]: The problem with China getting superintelligence first isn't just that they might misuse it. It's that, on Plan C, US companies are working hard to align AI; if Chinese companies aren't doing this, then the chance that the first superintelligence is aligned goes down. 

[^10iyj7shymno]: I don't want to get in a fight over whether more good or bad alignment surprises have happened recently, but I also updated on [https://www.astralcodexten.com/p/mysteries-of-ai-generalization](https://www.astralcodexten.com/p/mysteries-of-ai-generalization) and [https://x.com/\_jake\_ward/status/2112264244767211854](https://x.com/_jake_ward/status/2112264244767211854) \- not as solutions in and of themselves, but as evidence that good things can happen that I wasn't previously considering. Nick Cammarata's [Neural Networks Are Already Clean](https://already-clean.goodfire.com/) would also be in this category if I believed it, but I'm currently confused by the debate around it and unsure. 

[^a4fo9t0jai]: Many people at eg MIRI have thought about this in much greater depth than I have and concluded, on the basis of a gears-level model, that near-term alignment is very unlikely to work. I'm still trying to understand their arguments, but I don't blame them for having them. But I do worry that other people have picked up SURA ideas from the MIRI-sphere without realizing that they make less sense without MIRI's particular brand of strong alignment skepticism. 

[^6wx02b71g4t]: To be clear, this is just the people who have formally considered this question qua forecasters and written down exact numbers. I'm not denying that there are many other smart people, for example at MIRI, who have thought about this hard and believe the opposite. 

[^itmti52bqb]: Again, despite leaning heavily on AIFP terminology and sources in this essay, I'm not claiming that AIFP or its members agree with my thesis in this post, and Daniel Kokotajlo in particular has said pretty clearly that he hopes people unilaterally quit AI companies. 

[^xqmfr5pr1e]: I discuss this further at [What Deontological Bars?](https://www.astralcodexten.com/p/what-deontological-bars) 

[^c2xofys1bg]: This is a higher probability than it gives for global pauses in other situations, I think because it unintentionally magnifies small differences in how I frame the question into different definitions of "global pause". I haven't put in enough work to investigate and have a strong opinion on what's going on; don't take these numbers too seriously except as a very rough order of magnitude guess. 

[^dh0b92m7r7g]: I'm working on a grantmaking AI that can actually compare the values of different outcomes. It's still in alpha, and to some degree this is a circular argument because I'm trying to get it to mimic/predict my own opinions, but very loosely, it thinks that increasing the alignment-pilled-ness of the leading company from OpenAI-level to Anthropic-level would be worth about 250x as much as the best (low-enough-secrecy-to-mention-here) actual grant proposal it's ever evaluated, which was a proposed $2 million to the AI Futures Project. I think this confirms my "better use of our time than any actual plan we can carry out in those six months" claim. 

[^l491260u59p]: When I'm modeling this, including on the AI grantmaker, I'm imagining a scale from 1 - 100, where NVIDIA is 10, Meta or X is about 25, OpenAI is about 50, GDM is about 60, and Anthropic is about 80. I imagine a successful campaign to get alignment-pilled people to quit taking Anthropic out entirely, and reducing GDM/OAI to about 40 as they lose their alignment-pilled employees and executives. 

[^tjreuez0qb]: I remember how much of a slog the discourse was back in 2015, when the standard counterargument was "you're just a bunch of cultists, no real AI experts believe in this doom stuff". The new standard counterargument of "Of course all the AI experts believe in this, they're just hyping their business for the IPO" is actually a vast improvement! 

[^8r565vovfwp]: I asked a supporter how they saw this working - they said that if the US paused, and China didn't seem on track to follow suit, maybe the US would start up again after a few months. But A) this would burn somewhere between most and all of the lead, B) this was just their speculation, and there's nothing in the bill which suggests that the US would do this. 

[^w90z091toe8]: Again, all of these pause numbers are slightly different because the question is slightly different - this one is about the next year only. I'm still trying to assess the utility of AI superforecasters, and don't want to present this as a knockdown argument. But I want to get people thinking in probabilities and present some evidence that I'm not letting my own biases control me, and head off accusations that I'm just trying to spread fear and pessimism. I encourage other people to try different framings of these questions with different AI and human forecasters and see what they say. 

[^0anrqa2ekojb]: Taking this analogy overly seriously: the biggest difference between Frodo and eg Denethor is that Frodo wanted to destroy the Ring in the end. I'm not sure what the AI equivalent would be - all companies claim they want to use AI to empower ordinary people and achieve broad-based prosperity. Taking the analogy very seriously, Frodo failed to destroy the Ring at the final moment, and was saved only by divine intervention. I don't know what is the AI equivalent of Gollum. 

[^znhkfhifxf]: Specifically, there are many people who said they wouldn't try to make money or release products who changed their tune when they realized that AI would require hundreds of billions of dollars of compute, and that the only way to get that money was to get hyperscaler and investor support. 

[^nfosab9exvf]: One reason all of this confuses me is that rationalists had an excellent model of race dynamics with China as early as the mid-2010s, when we understood they would be an inevitable part of any future AI development. I distinctly remember going into some old rationalist coworking space sometime around 2020 and seeing "RACE WITH CHINA" underlined on a whiteboard. These discussions included plenty of talk about whether we would be able to coordinate a global pause, but I don't remember anyone ever seriously saying that the problem could be solved if the good alignment-pilled companies or countries dropped out unilaterally. 

[^pucr8agdmti]: One of the many ways I have trouble modeling why Samuel would write this article is that it seems like she trusts everyone to drop out of their own accord, *except for* Anthropic. China? Sure. OpenAI, sure. Meta, definitely. Every single group sponsoring open-weights models in the world at the same time? Yeah, I guess, surely they wouldn't want *harms*. But Anthropic? We must all rise up to make them do this thing which they would otherwise continue.

## Discussion (325 public comments)

### David Matolcsi · [2026-10-31T20:55:06.725Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yRcCHZoXXpzxmQdZF)

> If we delay it past the point where automated alignment researchers (or AI-human alignment researcher teams) are smart enough to solve alignment properly, then we win.

I'm still confused why people treat "solve alignment properly" (usually meaning that it works up to arbitrary levels of superintelligence) as the win condition to aim for.

Once you have an aligned superintelligence, you still need to use your superintelligence to make sure that other countries don't build misaligned superintelligences, or that small countries or terrorists don't build bioweapons in a way that the superintelligence also has a hard time protecting against in a way that is acceptable to the average voter (e.g. putting nanobots in everyone's body is something at least 30% of people won't consent to).

So the win condition is not building a superintelligence, but a country or preferably a coalition of countries having aligned and capable enough AIs that they can stop the global arms race and make sure no one else builds more powerful AIs or terrible weapons. But this win condition can plausibly be achieved at a much lower capability level than a superintelligence at the limits of intelligence.

So I think people should think of their goal in Plan B/C not as getting to the point where they can use their AIs to solve the (imo likely very hard, and definitely super hard to verify) problem of solving alignment up to arbitrarily high intelligence levels. Instead, they should aim for the (still very hard, but imo still a lot more tractable) goal of building AIs that are capable enough to disarm nations not joining the coalition, and aligned and trustworthy enough that one can trust them with a type of handover where they keep the global peace and make sure no one builds smarter AIs for a long time, night-watchman-state like. After that, the night-watchman-AI can let the humans figure out in the next thousand years what they want to do with the world, and whether they want to build an actual superintelligence once the thousand years run out.

See a more detailed argument [here](https://www.lesswrong.com/posts/QCFKzFbs2KjC3A76m/pause-at-least-after-unipolarity).

### 307th · [2026-10-31T21:15:16.563Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QBZtEZHK6gQKccvRM)

This is a great post. I have long felt that this set of ideas is wrong on many different levels and I think you do a great job of walking through them. I do hope some people reading this who have kind of drifted into a SURA viewpoint through osmosis will have a sudden shock where they say "wait, there were a *lot* of bs reasons which were feeding into my belief" and update hard away from it.

How do people feel about SURA as an acronym for this set of ideas going forward? I've felt like we need a neutral nametag for this set of ideas and SURA seems as good as any, with the main downside being that it's introduced in an "against" post.

I've also thought of "alignment entryism" vs. "alignment exitism" - entryism meaning you think alignment-pilled people should be at the frontier, exitism meaning you think they should exit.

I'll probably use SURA going forward unless people object.

### 307th · [2026-10-31T21:20:24.236Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qLyBsMrExLq5WMJiw) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yRcCHZoXXpzxmQdZF)

I am imagining that when you get a superintelligence you somewhat automatically get a pivotal act; the ASI quickly becomes omnipresent such that it can notice any dangerous alignment runs, interrupt it and say "ahem, nope", in a firm but nonviolent way.

It sounds like you agree and think we might get this at a lower level of superintelligence, which seems reasonable, but in either case I think "build aligned smarter-than-human AGI" is a reasonable win condition; navigating from there can be handled by the ai.

### elifland · [2026-10-31T22:09:33.372Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pGvfD5dCbbxo2CLeH)

> The AI Futures Project [currently believes](https://blog.aifutures.org/p/how-to-pace-the-us-frontier) that it might be correct for AI companies to pause immediately, though it's unclear whether they're thinking of a single company, or US companies as a group.
> 
> Their argument is that Plan C requires companies to do some combination of race (at some points) and burn their lead (at other points).  They think US companies shouldn't race now, because their security is so bad that China will steal whatever progress they make, and they won't get any extra lead anyway. Therefore, companies should pause now, spend the time on alignment and tightening their security. Then, if nobody has figured out a global pause by the time the companies get their security in order, they can go back to racing.

I want to flag that modeling the implications of competition + potential coordination with China on what frontier US companies should do now is an area of ongoing research for us, so I wouldn't state specifics confidently.

That said, it is true that we think it would be good for US companies to pace/pause right now, and poor security is one argument in favor of that. My personal opinion is that it's unclear what level of immediate pacing is best.

### elifland · [2026-10-31T22:16:02.662Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Bf2aY5ZWeaMBGL2KE)

> Daniel Kokotajlo: 40% ----- 20% ----- 10%  
> Ryan Greenblatt: 68%----- 60% ----- 63%  
> Eli Lifland: 50%------45%--------32%  
> Thomas Larsen: **45%**\-\-\-\-\-\-\-**35%**\-\-\-\-\-\-\-20%  
> Romeo Dean: **40%-------35%-------20%**

Ryan's should say 60-63-55

IIRC the reason he has C as better than C+ is that there's lots of worlds with domestic regulation that isn't well-targeted at reducing x-risk. Your description of "The first scenario (C+) involves the entire United States uniting behind a Plan C like effort" is one possible instantiation of C+ as defined in [the supplement](https://ai-2040.com/supplements/comparing-possible-plans), but it is more broadly defined as any world with domestic regulation that leads to a 2+ month slowdown (that doesn't involve sabotaging China or a deal with China).

### Terence Coelho · [2026-10-31T22:37:22.041Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=d4gq3RcpokPPPi27o) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yRcCHZoXXpzxmQdZF)

Strong agree. It feels like we're on a direct path to a Cambrian explosion that will result from jail broken open source AIs funding their own token budgets, self-replicating, and performing weak forms of RSI. It feels like this is extremely close and some form of the centralization you describe needs to happen ASAP.

### David Matolcsi · [2026-10-31T22:38:23.059Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ASJHAAyEuxRWRgyts)

> For comparison, consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our nukes - now please destroy your nukes too."

For what it's worth, I think Daniel Ellsberg makes a pretty compelling argument that it would make sense for America to unilaterally destroy all their land-based ICBMs, but keep a few nuclear submarines to be able to credibly threaten destroying some major cities. This way, Russia would also have less incentive to maintain such a giant nuclear arsenal, as a major justification for having a large arsenal is that it is needed for taking out as many enemy ICBM sites as possible at the beginning of the war, to minimize damage to your side.

### Julian Bradshaw · [2026-10-31T23:04:50.327Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QBZtEZHK6gQKccvRM)

I object to "SURA".

It's catchy—Scott has a great feel for language, of course—but it also feels implicitly derogatory, and it's not a good sign that by the time I finished reading this post, I couldn't remember what it stood for. ("**S**top **U**nilaterally + **R**aise **A**wareness")

Kind of reminds me of other negative-valence, outsider-popularized political acronyms like RINO or TERF or SJW. There *are* positive-valence political acronyms (YIMBY, a twist on negatively-charged NIMBY), but even such acronyms chosen by the relevant ideological groups themselves (EA, MAGA, BLM, DEI) tend to acquire strong political charge, which means that for many people, they're negative-valence and thought-killing.

I would prefer terminology that can't be so easily decoupled from its intended meaning.

### Tejas · [2026-10-31T23:10:49.930Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2dBi9XPfZkQZDPxFS)

> "AI takeover risk definitely doesn’t feel like by far the largest" concern about how the future goes.

Minor, but this seems consistent with very high p(takeover). From a scope-sensitive perspective, the distribution on how well the future could go might be very wide, and the difference between a “reasonably good future” and “the best realistically-achievable future” is possibly larger than the difference between “takeover” and a “reasonably good future.”

That said, I believe Buck has [elsewhere](https://youtu.be/hdlq-JHpLSw) said that he thinks unconditional p(takeover) is around 50%.

### cousin_it · [2026-10-31T23:21:57.445Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fNhEAgh5FKk7faXw3)

I'm not happy that you wrote this. I think if everyone who quits becomes an anti-AI activist, and all the money that quits becomes anti-AI activist money, they'll have a pretty good chance to stop "non-alignment-pilled companies" or slow them down a lot. In fact I think building such a movement is our best shot now. So telling people not to quit is a bad self-fulfilling prophecy and I wish you didn't do it.

### Mateusz Bagiński · [2026-10-31T23:25:55.435Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mz5Je9bQFQEhfxW2a) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt)

You can just say "plan A minus C". Though I guess you may want a term that doesn't require introducing the AI2040 context.

  

On a lighter note...

> It's catchy—Scott has a great feel for language, of course—but it also feels implicitly derogatory

Insofar as this is any evidence, in the Metin games, sura was a guy who planted the demonic seed in his hand in order to gain wizard powers, the hand becoming, well, demonic as a side effect. (Though it also means a chapter of Quran or sth so idk.)

### Scott Alexander · [2026-10-31T23:29:55.907Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9D7NEB4BfnrsxasWr) · [reply to cousin_it](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fNhEAgh5FKk7faXw3)

I disagree for at least two reasons:

*   Why is this either-or? I would hope the people we're talking about (the most alignment-pilled people at major companies) would be doing anti-AI activism, and donating some of their money to anti-AI activism, regardless of whether or not they quit. All quitting does is give them less of a platform and less money.
*   If the people we're talking about are (let's say for the sake of argument), a thousand people controlling an extra $5 billion, do we really think that 1,000 more activists + $5 billion in funding will make much difference? Coefficient Giving already has $20 billion in funding and hasn't been able to stop all non-alignment-pilled companies, and in fact this almost seems like a category error to me (how are they spending money to stop them? Through political lobbying? How much do you have to spend on lobbyists before the government bans all non-aligned AI companies?)

### Julian Bradshaw · [2026-10-31T23:33:34.117Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QPYcXRYizwDHKAgi7) · [reply to elifland](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Bf2aY5ZWeaMBGL2KE)

For anyone else who had a hard time reading this table in the original post:

| [AI-2040](https://ai-2040.com/) Forecaster | C+: US-over-China lead burned for brief pause | C: Single-US-lab lead burned for brief pause | D: Pure race, no pause |
| --- | --- | --- | --- |
| Daniel Kokotajlo | 40% | 20% | 10% |
| Ryan Greenblatt | 60% | 63% | 55% |
| Eli Lifland | 50% | 45% | 32% |
| Thomas Larsen | 45% | 35% | 20% |
| Romeo Dean | 40% | 35% | 20% |

This uses the corrected Ryan numbers, and the percentages represent "the chance that humanity avoids 'misaligned takeover'". Note: avoiding misaligned takeover does *not* necessarily mean things "turn out well", more that we don't end up all dead/fully disempowered… by AI. Technically you could still have WW3 anyway.

(It's also important to consider how good a future you get under each plan; we don't want to lose an ideal "humans flourish across the stars" future for "well it's a permanent Xi Jinping dictatorship but we're alive and have a better-than-2026 economic standard of living".)

For more info on these plans by the AI Futures Project see their supplement [here](https://ai-2040.com/supplements/comparing-possible-plans). In particular check out the [Plan Assessment Table](https://ai-2040.com/supplements/comparing-possible-plans#plan-assessment-table) for detailed comparisons by Eli. The numbers for the table under discussion come from the [Outcomes Section](https://ai-2040.com/supplements/comparing-possible-plans#outcomes), which includes percentages for Plans A/B.

### cousin_it · [2026-10-31T23:34:47.692Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AgyJmfC8FDtK3jD9v) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9D7NEB4BfnrsxasWr)

Coefficient Giving is the same folks that gave $30M of charitable money to OpenAI and never said whoops. Look at [what they fund now](https://coefficientgiving.org/tailwind/initiatives/), where's the anti-AI / slowdown activism?

> do we really think that 1,000 more activists + $5 billion in funding will make much difference?

YES

### Scott Alexander · [2026-10-31T23:39:49.661Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=enRDY6BtFszixw5Pi) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt)

Naming an idea is always a minor act of aggression. It turns it from a subject that's doing the criticizing into an object that can be criticized. And it makes it sound like an Ideology (bad), whereas unnamed ideas might just be grassroots collections of people who happen to have converged on the same thoughts (good).

I tried experimenting with this post without naming the idea, but it was clunkier and relied too heavily on the Plan A vs. Plan C dichotomy, which isn't really right (AIFP uses those terms more specifically than I do, with Plan A being only their preferred version of the pause).

### 307th · [2026-10-31T23:40:11.906Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Ys7rL6pGwvPFasqCH) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt)

I see your point about forgetting what the acronym stood for, but on the other hand I think it nicely describes the actual points of contention in a way that other descriptors miss.

E.g. I've referred to this group as "pause AI people" in the past, but a) there are already two actual Pause AI groups and they have had a falling out, and b) whether or not we should pause AI isn't actually the point of contention.

Is there another term you'd find better? I may go with AI exitism; I think this is also a pretty concise description of the flashpoint.

### Scott Alexander · [2026-10-31T23:43:15.003Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9cpKjonCWjQe5SWup) · [reply to cousin_it](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AgyJmfC8FDtK3jD9v)

It sounds like you're assuming that people who were working for AI companies yesterday will be more aggressive in anti-AI company funding than Coefficient. But fine, I think Longview + Macroscopic + SFF + Jed McCaleb + Lightcone Commons + Astralis probably have a roughly similar amount between them. If you want to say that all of those are useless, then you're defining uselessness so broadly that we shouldn't expect the new AI company refugees to be useful.

### Scott Alexander · [2026-10-31T23:46:25.274Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XN53J8oBrzg4HfLEk) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QPYcXRYizwDHKAgi7)

Thanks, I've added this table to the post.

### Julian Bradshaw · [2026-11-01T00:03:40.298Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=irpQjsY2r8YePWYRA) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=enRDY6BtFszixw5Pi)

I don't think naming an idea is *always* aggressive against it. Was naming Effective Altruism aggressive? Arguably to ordinary charity, but not to itself.

Rather, I think naming an idea makes it salient and easier to discuss, if perhaps sometimes [harder to reason about](https://www.lesswrong.com/posts/WBdvyyHLdxZSAMmoz/taboo-your-words). Naming does make ideas easier to demonize, but it also makes them easier to lionize. Perhaps more often it's a criticizer who comes up with a name that sticks ("marxist", "quaker") but that's not always the case ("federalist", "pro-choice" and "pro-life").

What bugs me about SURA is mostly that it doesn't naturally parse into the actual position being criticized, because it's an acronym of a phrase no one used.  
  
I do admit to a lack of an obviously better suggestion, though.

### AdamYedidia · [2026-11-01T00:04:31.587Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SwLdNBbvW3mrayWWj)

This post makes plenty of good points, but I think your argument against racing to superintelligence being deontologically evil is weak. Roughly speaking, you draw an analogy between developing AI and using AI as a consumer. There's a few things I could say about that analogy directly:

-The first is that the analogy has some merit, and that I don't really feel amazing about my own heavy AI use. And I have at least one friend who has never used an LLM, explicitly because he doesn't want to contribute in any way to the race to superintelligence and human extinction. Maybe some people would call his choice foolish, but I have a lot of respect for it.

-The second thing is that there's billions of users of AI, but only thousands/maybe tens of thousands of frontier AI developers. It makes a lot more sense to try to coordinate some kind of prohibition at the latter level and than at the former. And independent of the mechanics of a boycott, I think everyone has a reasonable understanding that the developers of AI bear a lot more individual responsibility for outcomes around AI than consumers do.

But mostly, I think this deontological prohibition thing deserves more of your attention than you currently seem to be interested in giving it. There's a lot to be said about the merits of deontology vs consequentialism and how they might apply to a situation like this one, but one thing I want to focus on in particular is that deontology is "normie ethics," and when you're considering doing something that will affect everyone, including every normie, it's important to take into account how they will see it.

The analogy I'd choose is driving. It's hard to define exactly what it means to be a good or bad driver, but at least as important as raw skill is predictability, by which I mean how predictable you are *to everyone else*. If you drive 30 above the speed limit on the highway, weaving between lanes to pass the other cars, is that fine so long as you are skilled enough to avoid an accident? Is it fine to run a red light at night when there's no one else around? Maybe it is, I guess. But I'd point out that that kind of strategy is *brittle*. It makes you unpredictable to everyone else. If something unexpected (to you) happens, your strategy fails catastrophically.

In the same way, I think normies are baffled, confused, and repulsed by the thing where Anthropic employees, despite having p(doom)s, continue working on the tech anyway. The most common sentiment I hear, once I've fully explained the situation and insisted that no, it's not them hyping, it's not about the IPO, this is something they really truly believe, is "those people should be arrested."

I want to be very clear: I don't agree that Anthropic employees should be arrested. I'm not even sure they're doing the wrong thing. This is a complicated and cursed situation, it's genuinely unclear what the right approach is, I believe them that they are doing the right thing according to their own model of the world, and I feel a lot of empathy for them. But they're the equivalent of a weirdo driver on the road. Nobody else is expecting this behavior from them. This is *why* the canard of "they're doing it for the hype" just won't die, even though it fails to even the most basic scrutiny: it's because the truth, that they really do think that AI might kill us all, and that the best way to stop it might be to build the AI even faster, sounds so insane to a normal person not steeped in our weird culture as to be self-evidently absurd.

In your [open letter to Steven Pinker](https://www.astralcodexten.com/p/an-open-letter-to-steven-pinker-on), you wrote:

> When Anthropic decided that the best way to forestall the AI apocalypse was to make a desperate push beyond the existing scientific frontier and create the dangerous AI themselves so they could be sure to get the technology right, with limitless benefits for humanity if they succeeded, you … played it for laughs, asking tongue-in-cheek “Why are the same people who warn that a technology will kill us all building it as fast as they can?”

I saw that this particular passage of your post was making the rounds on X among people hostile to you and the cause of EA/AI safety in general. Generally people would quote it and say something like, "Look how crazy they are. Look at the the degree to which Scott has drunk the Kool-Aid. This is self-evidently insane."

Again: I don't agree. I understand where Anthropic is coming from. I don't think these Twitter dunks were in good faith.

But: there's a reason that passage in particular was chosen by your opponents as the part of the post that would make you look craziest. And it made you look crazy because, to most people, Anthropic's entire strategy, its entire raison d'etre, looks crazy. It makes them take Anthropic's warnings a lot less seriously. And, like, that is a real problem. You make a lot of good points about why it makes sense for Anthropic to exist anyway. I don't have a lot of great answers to those points. But there's a serious problem here, it's downstream of this "if you have high ASI p(doom), racing to superintelligence is obviously deontologically prohibited" thing, that most people would not necessarily put in those terms but which they do strongly feel. So I think it maybe deserves a more serious response from you (sorry, I know your post was already very long and that I'm proposing it should be even longer). Like, it is just true that consequentialism can be used to justify basically anything power-seeking so long as you protest that you will use your power wisely. And it is also true that deontology, while flawed, is the only tool we have for how to make ethical decisions using [corrupted hardware](https://www.lesswrong.com/posts/K9ZaZXDnL3SEmYZqB/ends-don-t-justify-means-among-humans).

### cousin_it · [2026-11-01T00:08:41.814Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=CrgLBA8NFEZJHCgLt) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9cpKjonCWjQe5SWup)

We seem to have different views on what anti-AI means. You're imagining someone who says "prepare the world for frontier AI" (Longview) or "prevent advanced AI from being misused or falling into the wrong hands" (Macroscopic) or "make advanced AI secure and beneficial for all" (Astralis). I'm imagining someone who says let's stop AI. "Shut it all down", as someone we both know has said.

Maybe you're right that few lab refugees will take that position. But that depends on the overton window, doesn't it? Hence my talking about it online. Stopping AI is, after all, the right thing.

### Julian Bradshaw · [2026-11-01T00:12:14.988Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PFBR9KyrytrLFjxXB) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Ys7rL6pGwvPFasqCH)

I agree that a useful concept handle is warranted. I've been thinking but don't have one I like. Your "Alignment/AI exitism" is perhaps better than what I've got: "pause domino theory", "alignment idealism", "deontological pausing".

### wolajacy · [2026-11-01T00:13:24.811Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o3fvS29AXZrfhCY2S)

Thoughtful essay, agreed on the points about increasingly bad epistemics in AI safety (though this is not a new thing, they have been bad since forever). In particular, PauseAI protests and alliances with anti-tech groups (directly promoted by the author and others) are directly harmful to that end.

But the issue that still bothers me most is the framing of "What if ***we*** survive?". Who is we? It of course refers to the future, hypothetical humans. These all arguments still don't take into account that we should value actual, real living humans much more (or at least many of us do), thus any pause has a disastrous effect on the upside of solving disease, immortality, and so on. This is never addressed in these "mainstream" write-ups (except maybe recent work by Bostrom). We are risking losing all these gains permanently, as the essay's point on Plan A correctly points out. The momentum is locking this in, since it's much easier to ban things permanently than to revive them, and creating a mass movement means changing the course is infinitely higher inertia.

### ptd · [2026-11-01T00:14:10.591Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MpWSsWJbS5z29EtHa)

Thank you for writing this. As one of the new members of the community, I do find it disorienting that the whole community has been dominated by "stop unilaterally" thinking, and I think you did a great job arguing in greater detail and logic of the race dynamics involved that'd complicate any such arrangements.  
  
I do have an independent concern, which I find SURA to address unsatisfactorily, and Plan C at the very least represents a marginally superior chance of dealing with it. It is that "few people would use a perfectly aligned Grok over a prosaic aligned Claude" + "if AI safety screws US dominance up, they can be easily scapegoated". Or "how do you plan to remain listened to by the government after you paused progress?"

The former is that barring a wholly doom/ASI-pilled society, the distinction between a prosaic aligned and actually aligned model can be small enough, even to the AGI-pilled, that it will not justify large sacrifices (such as utilizing a somewhat inferior, more expensive, or less pleasant model).

The latter is that if the AI safety community do not pursue policies that at the very least is short-term neutral for its host country (America specifically). Then if any short-term pitfalls happen (for example, a hypothetical AI bubble burst that incurs trillions in short-term losses, or more strategically, the loss of possible militech/market leadership over China), they can be easily scapegoated after the fact, and this could cripple their influence or credibility going into more vital periods of ASI alignment. (Something like McCarthyism, plausibly.)

For example, if AI 2040 was implemented correctly up until, say, 2031, and then the next 9 years go into current race dynamics again (or even worse since many AI safety thought leaders are now discredited), it's hard to say if it'll reduce p(doom) by any significant degree at all.

So when combined, you have a situation where you'd have to persistently beat "the bad coalition", as you coined, in model quality in a wide variety of scenarios (or people will vote with their wallets, especially people in other countries). Without diving into arguments on priors on how much lead is necessary to account for Chinese leadership in industry and state capacity, or the difficulty of alignment and such, I think that across all of them, maintaining something of a lead to burn and to retain legitimacy in the eyes of the larger market and political/security establishment is important. In order to not wholly lose control of the latter stages towards ASI.

I do think that there are many bridges we'll have to cross when we get to it, even with Plan C. For example, burning the lead to solve alignment could still incur significant financial damage (we can already see how the Chinese consolidated their positions on OpenRouter with models 6 months behind), and if we're at very advanced levels of intelligence, which could have significant militech implications, the security establishment might get involved and object to an intentional slowing down. Furthermore, making too much of a power/original vision tradeoff can lead to an Anthropic situation, with very mixed results.

But it seems at least a lot more politically aware than SURA, which is earnest and reasonable, but seems somewhat lacking a plan on how to retain legitimacy and support from very powerful and very practical groups after asking for and potentially causing significant short-term sacrifices and losses.

### Scott Alexander · [2026-11-01T00:21:37.850Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XGMaMpDmveRwRh2Ad) · [reply to wolajacy](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o3fvS29AXZrfhCY2S)

Disagree. I expect dangerous AI in the next ten years - all of this is comparing present humans to present humans.

If you have a 25% p(doom), that's equivalent to 2 billion expected deaths not even counting the value of future humanity.

If we imagine that ASI happens in five years, saves half of all humans for the first ten years, and then all humans afterwards, it takes about 50 years for it to save 2 billion people.

So any pause that lasts less than 50 years is net positive in lives even with a relatively low p(doom) and even ignoring future people. And I think it's implausible for pauses to longer than that, both because they requires diplomatic stability (the treaty doesn't fall apart) and because they would require increasingly draconian measures to control algorithms and consumer technology, which are constantly making AIs easier to build. See the section "A Is For Aristotelian" at [https://www.astralcodexten.com/p/introducing-plan-a](https://www.astralcodexten.com/p/introducing-plan-a)

### 307th · [2026-11-01T00:32:21.725Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SwLdNBbvW3mrayWWj)

> The most common sentiment I hear, once I've fully explained the situation and insisted that no, it's not them hyping, it's not about the IPO, this is something they really truly believe, is "those people should be arrested."

Notice that this worldview ends up cashing out to "if there is a technology that is potentially existentially dangerous, then only people who are unaware of the danger should build it - anyone who is aware of the danger must be stopped."

It is not enough to "have sympathy" for Anthropic here, the 'normie position' you have described here is straightforwardly suicidal. I know everyone's happy when they get to be on the side of the common person, but sometimes the common person's first take within 0.5s of hearing of an issue that they don't really care about, is just very terribly and dangerously wrong.

Edit: to try to spell this out a bit more, the reason I think the worldview cashes out in the way I described is because the people in question are AI-risk-skeptical and therefore are not supporting government action to stop all AI development; and yet they are supporting arresting just the people who believe it is dangerous. This is what makes this 'normie' worldview uniquely worse than either SURA or, uh, anti-SURA / alignment entryism.

### JamesH · [2026-11-01T00:32:37.820Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=rAta6R7bKFJHM8jSA)

> The AI Futures Project [currently believes](https://blog.aifutures.org/p/how-to-pace-the-us-frontier) that it might be correct for AI companies to pause immediately, though it's unclear whether they're thinking of a single company, or US companies as a group.
> 
> Their argument is that Plan C requires companies to do some combination of race (at some points) and burn their lead (at other points).  They think US companies shouldn't race now, because their security is so bad that China will steal whatever progress they make, and they won't get any extra lead anyway. Therefore, companies should pause now, spend the time on alignment and tightening their security. Then, if nobody has figured out a global pause by the time the companies get their security in order, they can go back to racing.

This does seem like a pretty big deal to me, and definitely motivates the majority of my perspective about the idea of a unilateral pause.

More generally, it feels difficult to estimate how fast China would actually end up going in a world in which there's a unilateral US frontier capabilities R&D pause, since I think a lot of current progress in China is built on stolen/leaked R&D research + distillation attacks. They also have significantly less compute, and I imagine any unilateral pausing plan would at least entail 'block chip exports to China.' (Though in a world where the US unilaterally pauses, NVIDIA will lobby even harder to be able to sell chips to China (and there will be strong pressure from those invested in the stock market, i.e. americans, to do this), since demand for chips probably decreases somewhat and their stock value likely goes down on this news).

I guess China has about a fifth the H100e's of the US (a fraction which is shrinking by the day), and probably they spend less compute on R&D than US companies too, so unilateral capabilities R&D pausing by the US would lead to a decrease of the effective R&D compute by at least 5x (probably more like 10x, but Chinese companies will then adjust to the new R&D equilibrium where it has become more valuable on the margin due to reduced R&D from the US, but they also need to spend more compute on training, since they can't efficiently train by distilling US companies' models, conservatively let's call it 5x decrease in effective R&D compute).

This seems to buy you a minimum of [1.5 years](https://epoch.ai/data-insights/ai-chip-production)  [^1abi2zpm8z9], as well as a bunch more compute dedicated to safety work in the US, and possibly it buys you much more time than this due to reducing the effective researcher-talent on frontier R&D by a significant amount as well. I think it probably buys you something like 3-year-equivalents (where a year-equivalent is how much further ahead safety is relative to capabilities compared to the default trajectory). Possibly up to 5-year-equivalents or more, but I'd be surprised if it was more than ~7 or 8 year-equivalents. (But that really is a *lot* of year-equivalents!)

Maybe this is just a version of Plan C+ that I'm describing here. However, it seems good to keep these considerations in mind, since I do think a lot of the harping of 'is China 6 months behind? 12 months behind?' lends itself to an overestimate of how close China *actually* is, and how much lead the US labs have to burn (something something jet ski analogy). So it does feel worth emphasizing this fact about a lot of the 'What about China?' talk coming out of labs.

[^1abi2zpm8z9]: Okay, more like $7 \text{ months } \times \log_{2}(5) = 16 \text{ months}$ but say 1.5 years since there's already a lot of guesswork happening here.

### wolajacy · [2026-11-01T00:43:35.989Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gGZeoa49jckn9mzKd) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XGMaMpDmveRwRh2Ad)

Thanks. I guess the crux then is that, IMO, there is huge uncertainty in continuing the progress and keeping the right conditions over the next 50 years. Semiconductor manufacturing is brittle (indeed, this is exactly what pause advocates are relying on in the various policy arguments). Technological progress depends on the fertility rates, which are falling dramatically. Even right now, almost all growth in the stock market is currently driven by AI. Politics has locked almost all first-worlds countries (Europe) in a bad equilibrium. (Your own essay is arguing how easy it is to slide into politics crab, and it likes banning much more than permitting.)

I think if we don't use favourable conditions, we slide into the never- basin. Or putting it differently, conditional on getting a long-lasting frontier AI development pause (>5 years = ), there is high probability that it will be long-lasting (i.e. >35 years = half of current population dying). And your own essay is also explicitly considering Plan A to involve "actions to "fortify" the pause so that it can last indefinitely"!

After writing this comment, I asked FutureSearch AI forecaster about this. It gives - conditional on the 5 year pause - total pause length of between 9.2 and 44 years (50% CI), with the median of 17.8 years = 2 billion people dying. I.e., to support pause at all, you need to have at least 20% p-total-annihilation (I dislike the p-doom term, because it famously overstates the damage by bundling total annihilation with loss of control and other bad scenarios, but still, the median in the surveys was 5%, well short of this.)

### Josh Snider · [2026-11-01T00:44:25.447Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FyGRfPYcp2aMz7GtP)

> It may be that one group, or a tiny number of groups, ends up with all the wealth and power in the world.

I expect the ASI to be the one with all the wealth and power, but maybe an aligned one would let us pretend otherwise.  
  
Edit: I expected this to show up as like an aside on the post, not a full comment. I'm actually working on a basic AI safety explainer like [Linch](https://www.lesswrong.com/posts/yLdgq9uAxDHzqXdjj/more-people-should-write-basic-ai-safety-explainers) suggested and will be sure to link to this post from that one.  
  
Edit2: Here's the explainer I said I was doing: [https://www.lesswrong.com/posts/CHLEcahz5baFu8tso/the-changing-shape-of-doom-my-ai-safety-explainer](https://www.lesswrong.com/posts/CHLEcahz5baFu8tso/the-changing-shape-of-doom-my-ai-safety-explainer)

### ModelMirror · [2026-11-01T01:00:56.304Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PYW4pJMh2wCWfpoZh)

I hope you'll forgive me for focusing on something of a tangential point here, the role of AI forecasting in your post.

I wrote recently on here about the the role of AI responses in these kinds of discussions, particularly the importance of correlation with other sources of information. I give the analogy of several newspapers publishing based on a wire from the same wire service:

> Consider a situation where multiple news outlets publish similar stories. A reader may model these as independent, and thus strongly update on the information presented. But imagine that the text of the story makes clear that each outlet obtained the story from the same wire service. This suggests the stories may not be as independent as they first appeared, and the reader may have over-updated by modeling them as independent. This is the phenomenon of [correlation neglect](https://benjamin-enke.com/pdf/Correlation_neglect.pdf). Treating the separate stories as independent essentially double-counts the evidence provided by the wire service. Accounting for the correlation in the evidence provided by the stories would reduce the size of the update. It's noteworthy that this can still be an over-update even if each news outlet is unbiased with regard to the coverage subject.

I raise the possibility that AI response have correlation with other aspects of the discourse and that there is a risk of "double-counting" evidence from AI outputs. I think this post presents an interesting test case.

> All six of these forecasters[^6wx02b71g4t] (the five AIFP people plus the AI) implicitly believed that if humanity survived, it was more likely to be because something in the Plan C supercategory (B/C+/C/D) worked than because a global pause worked.

I think emphasizing the number is somewhat implicitly doing a similar thing as the wire service example. Treating the 6 as corroborating each other without considering the correlation. I'm particularly interested in the AI forecast. A lot of agentic AI systems are going to have web search as a tool, they could easily turn up the results of AIFP when researching a question about AI forecasts. This makes it very difficult to understand how we should update on observing the AI result, assuming that a lot of people have already read the work of AIFP and its already "priced in".

I think this goes to the heart of understanding how we should view the "neutrality" of AI outputs. Part of why it may be compelling in a post like yours is that it might be able to act as a check on bias. In this particular case, I'd argue that's more about *independence* than *neutrality*. The AI results can act as a check on your bias to the extent it is uncorrelated with your views. Since you're a prominent writer on these kinds of topics and its pretty plausible that your writing is in training data or would be turned up in tool use, I think there are significant questions about this correlation.

Separately, while I was thinking about this, I took at look at FutureSearch. I'm personally very skeptical of backtesting, especially for agentic AI, so I was interested in their real-money prediction market [results](https://markets.futuresearch.ai/). The simulated results report annualized +143.4% ROI, with the real-money reported at +39.7% (ask me why I'm skeptical of backtests). It looks like, at least on the graph, that these results finish on Aug 11, even though the bottom of the site says "page generated Oct 31, 2026, 06:26 UTC". The [Kalshi profile](https://kalshi.com/ideas/profiles/futuresearch) linked on the page has a loss of -$4,314. This makes me curious about the performance of FutureSearch as a forecast in general.

### Maxwell Clarke · [2026-11-01T01:01:59.810Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gFvmW8rgvpb4tvuCh) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93)

It's basically Copenhagen interpretation of ethics applied to AI safety

### habryka · [2026-11-01T01:12:24.766Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GA3zzzihjvrpHqdym) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9cpKjonCWjQe5SWup)

**Astralis**'s biggest project I have heard about so far is to (paraphrased) "cause Europe to build more datacenters to ensure its relevance in a post-AGI world": [https://middlepowers.ai/](https://middlepowers.ai/)

![image.png](figure-e4fda260f56a70068a7a4a058d0549152b00e016b39e24441b9cb1150727c0d1.png)

**Jed McCaleb**'s biggest spending project has been to buy as many chips as possible for Astera's "AGI project", whose central plan is to make more competent AI by emulating human brain-like architecture. As straightforward of a capability project as I can imagine (they also think this will help somehow with safety, though the justification seems very weak):

![image.png](figure-e30fef880badbc7eb353d8ad4fd959389b9335c059e29fb64b27739b58c0c78c.png)

**SFF** has de-facto banned anti-AI advocacy as a funding target, as you are well-aware of.

**Longview + Macroscopic** are funding some good stuff, though mostly I don't really know what they are funding. I wouldn't be surprised if it ended up good or bad.

I think it's a pretty reasonable take to think that the net of all of these piles of money will be highly net-negative or useless. I think it's genuinely tricky to tell and I don't know where I currently fall (I think net-positive for the pile you list, but it's pretty hard to tell). It seems very possible to me that future piles of money and people would do things that are much better, and think much of this current money is indeed spent on various forms of "racing harder".

### Jack · [2026-11-01T01:24:56.290Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AW6jEZmXoETPNGJbx)

There's a lot here describing a problem that I definitely can agree with, but remarkably little on why it is so pervasive and what is maintaining it's strength beyond it being in the water after a strong pendulum shift. If it's just the result of a good honest people being memetically compromised then this should be quite helpful, and the new people joining the field can expand their reasoning well. If this is all then, hurrah!

Some of these dynamics that can emerge naturally, as noted by your discussion of the circular firing squad, and these are extremely corrosive towards scientific-political movements. However, throughout reading this I found myself repeatedly asking why have these specific norms increasingly become a focal point?

When you compared AI safety with the climate change movement I felt a particular twinge of diquiet. This comparison comes a key consideration, the epistemics of climate change were intentionally polluted. It's well known at this point that a lot of [anti-nuclear sentiment](https://atomicinsights.com/how-did-leaders-of-the-hydrocarbon-establishment-build-the-foundation-for-radiation-fears/) was fomented by oil companies as were multiple [extremely sketchy tactics borrowed from the tobacco industry](https://www.bbc.com/news/stories-53640382) to discredit good data, models, and plans. Climate change was patient zero for mass disinformation campaigns that are being mirrored outwards into multiple fields. For SURA, a topic that is so heavily based on public opinion as a key lever, it makes me wonder how it may be similarly influenced. So I now wonder:

What is driving these movements and why are they becoming so strong in the field? Is it truly natural or is the political-movement carcinization of AI safety orchestrated similarly to what happened in climate change?  
  
Thanks for the reading, it was illuminating.

### MichaelDickens · [2026-11-01T01:25:24.868Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6ff7rqTiWgEsdgHWs)

In this version of the Plan A/Plan C categories, would it be fair to say that right now almost all AI safety money and resources are going toward neither? Almost all resources are doing toward (1) technical research that does not much help with either plan, or (2) policy work that does not much help with either plan. Or maybe it would be more accurate to say that most AI safety work slightly helps with both plans but is not efficiently directed at either one, e.g. it might make risk more obvious at the margins, which increases the odds that people take the risk seriously before it's too late.

It looks to me like most resources are going toward a world-model where prosaic alignment just works, and there is no need for a globally coordinated pause, *nor* for the leading companies to pause and burn their lead on more alignment research.

### Julian Bradshaw · [2026-11-01T01:28:05.935Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eQX92yNFFsh6QXNHq) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SwLdNBbvW3mrayWWj)

> The analogy I'd choose is driving. It's hard to define exactly what it means to be a good or bad driver, but at least as important as raw skill is predictability, by which I mean how predictable you are *to everyone else*. If you drive 30 above the speed limit on the highway, weaving between lanes to pass the other cars, is that fine so long as you are skilled enough to avoid an accident?

I like this analogy, but one could argue that the current global AI situation is more like a New Jersey highway: *everyone* is speeding and being aggressive. If you don't do that, *you're* the unpredictable one, and you might get rear-ended and cause a pileup.  
  
If we extend that analogy, Anthropic is speeding and being aggressive like everyone else, but also advocating for "hey we should set a new speed limit, one that's maybe higher than the road-death-minimizing ideal, but which can actually work as a Schelling point and be consistently enforced". Put that way, it's not "weird driver" behavior, it's a totally reasonable stance a lot of people have about US highway speed limits.

  

On a different note, IMO you're mostly making a consequentialist argument for deontological decision-making. ("Anthropic's strategy is risky because it makes them look crazy/manipulative to regular people, and that makes regular people/governments take AI safety/alignment less seriously.") But I want to note for other readers that this isn't a gotcha. The Sequences post you link ([Ends Don't Justify Means (Among Humans)](https://www.lesswrong.com/posts/K9ZaZXDnL3SEmYZqB/ends-don-t-justify-means-among-humans)) does exactly the same. The conclusion:

> "The end does not justify the means" is just consequentialist reasoning at one meta-level up. If a human starts thinking on the *object* level that the end justifies the means, this has awful consequences given our untrustworthy brains; therefore a human shouldn't think this way. But it is all still ultimately consequentialism. It's just *reflective* consequentialism, for beings who know that their moment-by-moment decisions are made by untrusted hardware.

If "you" are a lab employee/CEO, then your reasoning about this consequentialist debate is "corrupted" by the wealth/status/power that being a top lab employee/CEO brings. But most people are not lab employees, so the rest of us can argue about the consequences with less reason to defer to deontology. (I don't think lab employees *must* defer to deontology, but I do think it's a stronger consideration for them.)  
  
This makes it appropriate to consider Scott's counterargument on consequences, paraphrased: "If you quit, then there's eventually no one on the inside of the top labs taking AI safety/alignment seriously, and that is very bad in Plan C worlds."

### Scott Alexander · [2026-11-01T01:34:13.252Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v4djxnbXc5hthTqf5) · [reply to MichaelDickens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6ff7rqTiWgEsdgHWs)

I'm not sure.

I think a lot of politics is vague coalition-building and Overton-Window-shifting, and I think that (for example) having more pro-regulation politicians in power, or more local PauseAI groups, will make it easier to get Plan A (when the window shifts) even if the money isn't earmarked "boost Plan A".

Likewise, some of the political fight is just making sure that people know what's going on (eg frontier company transparency legislation) which could be useful in the Overton Window shift that might one day get us Plan A.

And Plan C+ (get all American labs to cooperate in burning their lead over China) takes a level of coordination between US labs that could only be achieved by government (if only to negate antitrust rules)

I'm less sure about alignment. If you think the future auto-alignment-researchers will be one million times better than humans in every way, there's no point to doing alignment research now. But if you think that:

*   They will be somewhat better than humans, but can start from a further point if humans have already done some of the legwork
*   They might be good at filling in agendas, but not at the creativity it takes to create a new agenda (or otherwise have skills complementary with humans)
*   It will take some amount of alignment to even get to the point where we have good automated-alignment-researchers (rather than dying before that), or the auto-researchers will need some minimal amount of alignment for us to trust them / for them to not sandbag.

...then it might be helpful to fund alignment in general now, even though we're not exactly sure how it will pay off.

### ModelMirror · [2026-11-01T01:39:18.764Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=d5TEdszzwti5Ywi5F) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SwLdNBbvW3mrayWWj)

> but one thing I want to focus on in particular is that deontology is "normie ethics," and when you're considering doing something that will affect everyone, including every normie, it's important to take into account how they will see it.

I think implicit in Scott's argument is a question of consistency.

> This hits all the points I'm complaining about. Although it uses big words, its basic thesis is anti-intellectual - all of these "smart" people claiming to be "rational" with their "game theory" are missing the *common-sense* point which is *obvious* to all *normal* people - just stop making "galaxy-brained" excuses and "just don't build a doom machine".

I can definitely believe that when you talk to people about these types of things they react by saying "those people should be arrested." I've also had multiple people, who probably would count as "normies", tell me that once someone has a net-worth of over 1 billion dollars, they should immediately be executed. I also know that things which I don't consider to involve hurting others are illegal or otherwise considered morally reprehensible (drug use, pay-for-sex arrangements, etc.). Many people would probably say donating to something like AMF or GiveDirectly is despicable because you should be looking to your fellow countrymen first. When I evaluate the ethics of these things, I'm not sure I would want to focus on taking into account what large segments of the population think on the given issue.

We can argue about whether these things are analogous, but I think the underlying question is, when people say that a certain thing is deontologically barred, is this really independent from their assessment of the consequentialist case? For normies (of which I'd consider myself at least a partial member), I think the deontological and consequential reasons for a belief become very blurred. When my beliefs on an issue align in terms of the consequentialist and deontological arguments these beliefs are often highly interdependent, not completely disjunctive and independent. I think this is also an area where it can be easy to engage in motivated reasoning (I know I have done this many times). If you believe a thing for a reason under one ethical philosophy, it becomes very natural to adopt reasoning for the same view under the other.

### GabrielKS · [2026-11-01T01:43:14.702Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gwQonApMchnqyDoMs)

> because they're unable to coordinate a global boycott

It seems like deontologists often care about the directness of the contribution to the bad thing. You could have a principle like "it's okay to financially support the people doing the bad thing, as an unfortunate side effect of your beneficial use of the product, but it's not okay to directly do the bad thing yourself." If this is the principle, then you don't need to appeal to the inability to coordinate a global boycott to justify consumer use by AI safety orgs, and so you don't need to apply this equally to the AI companies.

### Connor Williams · [2026-11-01T01:45:23.711Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jSqKmpR7vbF9AceB3)

I don't see distillation mentioned here. A lot of Chinese AI progress comes from massive, coordinated distillation attacks against US frontier AI companies. It seems pretty clear by now that you can distill any given frontier model and end up with a model 6-8 months behind it. So OpenAI and Anthropic are essentially a boat pulling the Chinese waterskier, the waterskier always staying the same distance behind the boat as the boat moves forward. If we paused, Chinese labs would have to return to fundamentals and build that up from a much further back starting point, since they could no longer just keep moving forward by distilling US models. That could easily buy us a year or more of extra time to work toward getting China to stop too.

(Also, if you consider even 'aligned' ASI to be hugely negative for humanity, as I do, the only option is to work for a pause/stop. Trying to solve alignment achieves little/nothing from that perspective. For context, my p(doom) is around 30-40% and my p(dystopia) is around 40-50%. The set of scenarios I consider dystopia is probably more expansive than that of the modal LW commenter)

### habryka · [2026-11-01T01:48:10.240Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FCkmpjufpWQSLYnoj) · [reply to cousin_it](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fNhEAgh5FKk7faXw3)

I think it's pretty important for LW to avoid being paranoid about "self-fulfilling prophecies". Like, IDK, people should make arguments, and then people should evaluate the quality of the arguments, and it should be extremely rare that we declare an argument for a position bad because it's self-fulfilling.

I have problems with this post, but I've seen so many of these conversations go off the rails because of self-fulfilling prophecy concerns. For many years people were super hesitant to talk about AI risk publicly at all because they were worried it would cause a self-fulfilling prophecy of people racing towards AI, and I think that was dumb and we should have talked about it more. I think discussion on LW only really works if we trust the audience to make up their own mind. Arguments should be penalized if they are misleading or are somehow invoking tricky implicit threats in ways that messes with people's minds, but I think a vague concern about "diffusing social momentum" is IMO not a good reason to penalize something on LW.

### Julian Bradshaw · [2026-11-01T01:53:47.274Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=atmtSCDxrtTotDTJs) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v4djxnbXc5hthTqf5)

> If you think the future auto-alignment-researchers will be one million times better than humans in every way, there's no point to doing alignment research now.

Creating a bunch of human alignment research ought to help train alignment research capabilities? If we refused to do any alignment research now, there'd be no training data, so AIs would be differentially better at capabilities research than alignment research.  
  
(There are some nuances here. *Against*: training on "here's how we detect misalignment/control AI" would plausibly be bad, teaching AI how to evade/subvert alignment measures. Might need to filter that data. *For*: "Do we need human data? AlphaZero didn't!" fails because alignment research lacks strong automatable reward signals. Esp. right now, there's a degree of needing a human in the loop to "know alignment when they see it".)

### Warty · [2026-11-01T02:09:46.467Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=wWtbXDEJ6EcwhzDNs)

> As a very rough start, I asked the AI superforecaster how much more likely a global pause would become if Anthropic disbanded their entire company immediately with the explicit goal of raising awareness of a pause. The forecaster said this would increase the chance of a global pause by only three percentage points - from 16% to 19%[^c2xofys1bg].

> [later] (again, the AI superforecaster assigns this a 3% chance)

I would think P(global pause | Anthropic unilateral pause) >>>>>>> P(global pause) because Anthropic unilateral pause implies something happened to make them do it.  
  
Perhaps this was intended to be interventional probability (has the superforcaster been evaluated for this? If it's good wouldn't it be ASI?) where we mind control board members/shareholders/darios to do this. But this seems ill defined, what do they say in the interview? That they converted to Kantianism?  
  
I find this methodology rather concerning. I know the "just make up numbers" theory but this seems to me should be at most in a special formatting distinguished containment zone of epistemic experimentation and not reiterated for emphasis.

### Vermillion · [2026-11-01T02:18:19.162Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LpyCFw3XFrBvgrznB)

I think its most likely humanity is exterminated in the next few years.  
Governments and institutions are not correctly preempting events, and are beset by awful incentives towards building the supposed money printing power tech.

Alignment is very difficult, and we are not only not close to solving it, but worse, people are muddled and think we are close.  
This seems like a no win situation.

If the world is to be destroyed, let some other hand do it. Thats why I support a unilateral stop for any lab or nation, with efforts to encourage a worldwide stop. If US labs are on track to kill me in 2028, a pause might provide a short time for a miracle to occur and if not at least there was a minor effort.

I think Scotts position makes more sense for long timelines and easy alignment, but not otherwise.

### Sodium · [2026-11-01T02:18:41.564Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eRtmWfvXjrjRrDvEh) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GA3zzzihjvrpHqdym)

[(Note that Astralis and Longview are also listed as donors to METR)](https://metr.org/blog/2026-08-14-funding-update/)

### Connor Williams · [2026-11-01T02:21:15.589Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=8ajCHrGupJisedeGC) · [reply to Connor Williams](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jSqKmpR7vbF9AceB3)

Also, separately: lately there's been little (if any) daylight between the behavior of Anthropic and that of OAI. For instance, Anthropic recently lobbying for a bill that includes federal preemption. Also, late last year, refocusing so hard on racing toward RSI that, per some accounts, it forced OpenAI to drop a bunch of commercially-focused projects like Sora and its associated app to focus themselves harder on RSI for fear of falling behind. Racing ahead with an IPO, even though this will have very bad effects on the already challenging political economy of a pause/stop, when even OpenAI is delaying. This is a very different dynamic than 2023 or 2024, and it undercuts the critique that LW/EA, by criticizing Anthropic somewhat more frequently than OpenAI recently, is focusing on outgroup over fargroup in a harmful way that distracts from the real enemy.

### Roko · [2026-11-01T02:35:22.916Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=otvu3HGvXMkoXL43X)

This whole debate about *Aligned* vs *not-Aligned* AI may not really matter much, if we are talking about alignment in the technical sense. Technical alignment AKA ability to aim a model at a particular target is of no help if the dynamics of the world push all AIs and their owners to be ruthless and competitive - the result will in both cases be the destruction of most or all humans, save perhaps a few dozen insiders.  
  
To actually save humans, we may simply need to pause AI research around the current level until we have put in place a solid plan to develop and deploy AI technology without destroying all humans as a side effect.

### Marko Katavic · [2026-11-01T02:37:09.950Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BECnEBA3NcPtGgExH)

Epistemic status: I hold roughly MIRI’s view on black-box alignment, so I’m sympathetic to SURA; I’m unsure about how effective SURA would be towards global pause and if I can't be convinced it helps, I'd maintain without SURA for Plan C optionality.  
  
Summary claim: Whether we can achieve alignment of black-box models in lead burn window is primarily load bearing here + on the other side - signalling cooperation is potentially underweighted - where defection within a larger decision-making entity can cascade to many possible outcomes. I think the estimates used in the analysis are median estimates - and tail effects in decision-making cascades can be substantial as it's not linear. I'm deriving this from intuition and decision science literature - it could be possible that FutureSearch has modelled non-linear cascades in collective decision making.  
  
Roughly - this seems to be (simplified) the EV you're modelling:  
ΔEV(stay − quit) = ΔP(aligned-pilled lead) × [P(aligned | lead burned) − P(aligned | other leader)] − ΔP(global pause) × P(survive | pause) − (value of Δt)  
  
I argue that P (aligned | lead burned) ≈ P(aligned | other leader) ≈ 0. I am least satisfied with your reasoning that P(aligned | lead burned) is sufficiently high. I think the forecasters you cite are all providing scenario probabilities, not marginals of a single actor defection - but in any case, they all put p(survival) much higher than I would.  
  
A couple of claims you make in your reasoning on Assumption 1 in particular (which I argue is load bearing) that I'd challenge:  
1\. The question is not whether deceptive alignment exists now - which you state you can't prove but are pretty sure about. I think the crux is that P(it emerges during the burned lead before we can detect it). You concede AIs become untrustworthy for alignment research at an unknown point; Plan C needs the lead to complete before that point arises - which has implications for which evaluation regime we are in - behaviourist (more like psychology) or engineering (more mechinterp and control theory).  
2\. I'd argue that your claim on psychology and psychiatry is too strong. Social sciences had an unnresolved replication crisis - and where psychometrics work, they degrade heavily against motivated actors (which AI models would be). Psychometrics work in humans because humans can't cognitively control their profile against multiple correlated dimensions at once - but models that can model norming and the construction of instruments that evaluate them - can. To make it worse - in humans the population which we norm on has unequal biases but aligned measurement constructs - whereas in models training lineage is shared. I think this should lower probability of meaningful alignment while in a behaviourist alignment paradigm.  
3\. You argue for control and deals and heavy reliance on mechinterp being tractable? I think mechinterp at scales where it matters for control of systems and human decision-making in the chain is only possible if we trust the AI that is aggregating mechinterp signals + the AI that creates and monitors the control plane - which sounds like it pushes the alignment problem leftwards exposing it to behaviourist problems (which is roughly the capability gap argument). In any case - control of an adversarial complex system more capable than us is not something we have succeeded in engineering so far as far as I'm aware - and even where we control adversarial systems of equal capability (i.e. cybersecurity) it's a dynamic and evolving landscape, rather than a fixed closure.  
  
I'd like to see more than just FutureSearch's claim of 3% on what SURA does for global slowdown + probability of pause to make a ruling on SURA. Intuitively, social systems that have underlying defection pressure react positively to costly cooperation signals.

### Lance Spencer · [2026-11-01T02:39:01.622Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AucYEaTfDoBYDqfEg) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=irpQjsY2r8YePWYRA)

Scott is specifically talking about labeling an idea so that it can be criticized. Not having a proponent create a label so it can be used/propagated.  
  
EA was a name coined by EA. IIUC, they didn't love the name EA, but they couldn't come up with a better one.

### Julian Bradshaw · [2026-11-01T02:53:13.741Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2vQwXPERQdkQSd3pj) · [reply to MichaelDickens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6ff7rqTiWgEsdgHWs)

There's a growing effort toward technical/policy work on "compute verification" in particular, which is necessary for Plan A and possibly Plan C+ (US-wide coordination). Per Scott's post, emphasis mine:

> Plan A benefits from raising mass awareness, educating politicians, and *preparing the verification technology that could enforce a pause treaty*.

"Compute verification" is the technology necessary to track chips used for AI and verify that they're only being used in agreed-upon ways. For example, if there were a training pause, compute verification means that the US could prove to China that all its datacenters are only running AI inference for existing models, not secretly training new ones. All chips produced would be accounted for, and an inspector could walk right up to each of them in a datacenter and verify via some technical means that they're running only inference. (more practically there are a variety of plausible technical means of scaling verification, see [this AI Futures Project supplement for more details](https://ai-2040.com/supplements/verification-plan))  
  
The AI Futures Project themselves [are very interested in](https://ai-2040.com/supplements/verification-plan/get-involved) boosting work in this area and offer to connect those interested in working on it to relevant funders/experts. [Lens Academy](https://lensacademy.org/courses/compute-verification) is running courses on it, MIRI is [working](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification)  [on it](https://techgov.intelligence.org/blog/compute-verification-faqs), there's [technical research into how to perform it](https://aigi.ox.ac.uk/wp-content/uploads/2026/04/Fingerprinting_All_AI_Cluster_IO.pdf), and so on.  
  
This *is* imo underfunded relative to importance, but it's on the map at least.

### AdamYedidia · [2026-11-01T02:57:00.854Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Lp3i3MPQ6Rbuh4HNo) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93)

> sometimes the common person's first take within 0.5s of hearing of an issue that they don't really care about, is just very terribly and dangerously wrong

I agree. The common person loves rent control; that doesn't mean I love rent control. I'm not bringing up the normie position in order to argue that their position is right; I'm bringing it up to point at the second-order issues that are going to arise as a result. If, once everyone finally wraps their head around what you're doing and why, most of them are going to want to see you arrested, then that's... a problem. It's going to cause issues for you. And it's going to cause issues for the rest of us, too.

That's why I think it might make sense for Anthropic (and anyone else who shares the safetyist worldview) to unilaterally stop. I understand the game theory looks bad. But if Anthropic stopped, their position and motivations would suddenly look coherent to the everyone else, when right now it doesn't.

> the 'normie position' you have described here is straightforwardly suicidal

Is their position straightforwardly suicidal? Or is Anthropic continuing to race towards superintelligence, when the arguments in [list of lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities) \+ what we've seen in 2026 of RLVR'd AIs + the total absence of a theory on how to preserve what little alignment we do have through RSI + even a tiny dose of [Murphy's law](https://en.wikipedia.org/wiki/Murphy%27s_law), the straightforwardly suicidal position?

To me, they both look fairly suicidal, honestly. That's because our situation seems kind of grim right now. Personally, I feel a lot more hope from the possibility of more warning shots creating the overwhelming political will necessary to stop AI progress, than I do from us solving alignment in a way that would actually work in real life, in time. I understand your perspective may be different.

Regardless, though, when you find yourself in a situation where you can see a possible disaster looming, and you're involved—even if it's not really your *fault*, even if some sense the world set you up to fail—I think there's merit to an abort switch. To just stopping. I think the world would be better if more people worked this way.

### casens · [2026-11-01T03:02:30.622Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DEudE4PFvFJQ67Dpt) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93)

you're picking apart a hypothetical hearsay person and claiming that they're irrational/suicidal.  you could just as easily have constructed their viewpoint being built with reasonable assumptions (steelmanned) -- and steelmanned or strawmanned, we have no idea how right/wrong your interpretation is.  so what's the point?  quote an actual, specific person.

### Dean Valentine · [2026-11-01T03:08:14.864Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXx6uyiyqbG3M7Hjo)

1.B is not an argument against "racing to superintelligence" being deontologically safe, it's a consequentialist argument against quitting. It works just as well for the holocaust[^3jxbq86ztw2] as it does for capabilities research.

[^3jxbq86ztw2]: No, I am not saying that capabilities researchers are Hitler, or that capabilities work is as deontologically bad as genocide, or necessarily quibbling with anything else in this post.

### MichaelDickens · [2026-11-01T03:15:42.128Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=akSFDsxkZyoSeFfii) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2vQwXPERQdkQSd3pj)

My impression is that compute verification still represents <1% of total AI safety resources, is that not correct? Anyway, even if the number were, say, 5%, I still think it would be fair to say that "almost all resources" are not aimed at Plan A or Plan C.

(FWIW compute verification work is very important IMO, perhaps the #1 most important thing in technical governance right now, and I'm happy to see more of it.)

### 307th · [2026-11-01T03:16:43.093Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=q4FKmxzoQfhxouqQY) · [reply to casens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DEudE4PFvFJQ67Dpt)

The comment I was replying to described this person, not me - someone skeptical of AI risk who hears that people at leading AI companies believe in X-risk, at first dismisses it as marketing hype, and upon being convinced of their sincerity says they should be arrested. I just pointed out what this set of views actually implied.

If you have a problem with the existence of this person, take it up with the original comment, not me.

### habryka · [2026-11-01T03:20:21.457Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nEajzftYsjxngD44j) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GA3zzzihjvrpHqdym)

[@peterbarnett](https://www.lesswrong.com/users/peterbarnett?mention=user) SFF recently banned ~all "advocacy" organizations from receiving funding from their last funding round. There was some complicated risk-averse process that involved making a small board from some semi-conventional set of nonprofit employees where each of 6 organizations was given the ability to veto any advocacy grant. But mostly it seemed straightforwardly the result of Critch and Ethan thinking that anti-AI advocacy is bad and so they don't want to facilitate any funding towards those kinds of projects and then gerrymandering a process to make that happen with some pretend-objectiveness.

### Vaniver · [2026-11-01T03:21:34.269Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KHY5YSEYr7aoBBsf4)

> with no plan for what happens if race dynamics continue anyway.

What? The plan is "stop them". Israel doesn't meekly accept the existence of the Iranian nuclear program; it and its allies use a variety of means to dissuade, deter, disrupt, and destroy that program, on the view that it is a threat to their continued existence. I don't think it makes sense for individuals to act on their own, here--Ted Kaczynski did not succeed and should not have tried. I think that it is basically possible for governments to declare war on rogue AI systems and their creators.

### Connor Williams · [2026-11-01T03:35:51.625Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yzzxDkBNxt2s4tafq) · [reply to Jack](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AW6jEZmXoETPNGJbx)

> This comparison comes a key consideration, the epistemics of climate change were intentionally polluted.

Ironically, some EA orgs are themselves doing this around AI - for instance, CG funding Andy Masley to spread FUD in favor of AI data center buildout. (Yes, he was right about water, but everything after that has ranged from missing the forest for the trees, to running with technicalities, to outright political polemics disguised as "debunkings" e.g. his "AI data center land use concerns are fake" essay)

### Vaniver · [2026-11-01T03:37:02.256Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hccYbgBLoGKtsGw35)

> Coxon's resignation is more complex. The good did come from him resigning, which directly presses against my point that we shouldn't be pressuring people to resign from AI companies.

What do you mean "more complex"? Coxon's resignation feels like it directly demolishes your argument in this section. You might remember Kabir Kumar writing [Please Do Not Resign In Protest](https://www.lesswrong.com/posts/6j3kBHdowGLCeqobg/dear-god-please-do-not-resign-in-protest)  *the day before* Coxon resigned. I think Evan's tweet amplified it--but I think if Evan had also resigned, that might have done even more.[^l3k361exxgh]

> But nobody cares that I, who was never in an AI company, continue to not be in an AI company. The media cared about Jacob because if you work for Anthropic, that automatically gives your opinion more weight.

Neither Eliezer nor Nate worked at AI companies, and nevertheless they get media appearances.

[^l3k361exxgh]: Evan is one of a few Anthropic employees that I wouldn't suggest quit, mostly because I think Anthropic's overall alignment plan is doomed and ~~Evan is one of the few people trying to accrue evidence for this point.~~ [Edit: this might have been a stale impression? I remember thinking this was his main focus a few years back, but a friend points out that he seems on-board with the automated alignment plan now.] I also recently chatted with a less prominent friend at Anthropic, who I had been planning to suggest quit, but it turns out he's working on pacing work at Anthropic, which also seems valuable to me.

### Marko Katavic · [2026-11-01T03:46:51.197Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gScgxWBaN6r2RmNtn) · [reply to Jack](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AW6jEZmXoETPNGJbx)

There’s literally a NYT bestseller arguing that if anyone builds it everyone dies;

I think no faith in alignment being solvable is driving this. It’s Scotts assumption 1 and I think it is the most dominant crux out there. Alignment being solvable is counterintuitive and doesn’t have a real world analogue

### Julian Bradshaw · [2026-11-01T03:46:58.682Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=cMHFz6WDS9eEXKWex) · [reply to Lance Spencer](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=AucYEaTfDoBYDqfEg)

I took Scott as making a more general claim that naming an ideology is always aggressive against it. *That* I don't think is true. I agree that it's typically aggressive if named by a critic. (criticism can be cooperative in many ways, but not so often in politics)  
  
But this is all perhaps beside the point. My objection to "SURA" is not that Scott isn't allowed to name the idea he's criticizing—[I agree that naming the idea is useful](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PFBR9KyrytrLFjxXB)—but rather just that SURA sounds somewhat derogatory and, especially, that acronyms in general are prone to politicization/negative-valence because they don't easily mentally parse into the actual position underlying them. They're more "political label" and less "clear conceptual handle for an idea".

### 307th · [2026-11-01T03:50:36.819Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXqZaw8TFt4AdkYvv) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Lp3i3MPQ6Rbuh4HNo)

> That's why I think it might make sense for Anthropic (and anyone else who shares the safetyist worldview) to unilaterally stop. I understand the game theory looks bad. But if Anthropic stopped, their position and motivations would suddenly look coherent to the everyone else, when right now it doesn't.

Why not have all the people who didn't join Anthropic for principled reasons go ahead and do the persuasion to the normies, since their position is so coherent, and the normies will recognize this coherence and virtuous deontology and therefore see the light?

As someone who believes that alignment success is highly responsive to how much care goes into alignment do you see why it is insanely frustrating for me to hear people say "hey, let's just have everyone who cares about alignment quit, maybe that will make the normies notice"?

> Is their position straightforwardly suicidal? Or is Anthropic continuing to race towards superintelligence, when the arguments in [list of lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities) \+ what we've seen in 2026 of RLVR'd AIs + the total absence of a theory on how to preserve what little alignment we do have through RSI + even a tiny dose of [Murphy's law](https://en.wikipedia.org/wiki/Murphy%27s_law), the straightforwardly suicidal position?

The list of lethalities just doesn't justify such an extreme level of pessimism. It lists several potential problems, but "you train the AI on a bunch of examples of it being nice, and when it crosses over to the new superintelligent domain, it luckily keeps on being nice" is still an entirely plausible AI success story that you can be made more or less likely depending on how much care goes into its training.

### TsviBT · [2026-11-01T03:51:17.347Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

[For the purposes of this comment, I will suspend a bunch of major disagreements I have about your background assumptions or explicitly argued things here, e.g. about feasibility of alignment, relevance of empirical alignment, ethicality of doing any AI R&D, etc., and instead try to make a somewhat internal critique.]

It seems like this post argues about a dichotomy "either SURA, or race & align". E.g. your counterfactual is "Anthropic disbanded their entire company immediately with the explicit goal of raising awareness of a pause". But this dichotomy doesn't make sense to me even under your assumptions, as an answer to "What should Anthropic do?". For example, here's a different thing that Anthropic could do:

* Stay at the frontier in order to do frontier-level alignment research, but don't release leading models. (If you're going to say, well, they need to make money--do they? Is second place not making money? If second place doesn't make much money, and really it's just Anthropic and OpenAI neck-and-neck, doesn't that somewhat put the lie to "Anthropic is barely making the race go faster."?)
* Clearly, repeatedly, strongly commit to a conditional, indefinite stop on all frontier AI R&D. 
* Support strong binding regulation on AI R&D. 
* Aggressively publicly advocate for a global stop. Fine, make it conditional. But an actual stop, advocated clearly and consistently. 
* Actively build bridges with other AI research groups. 
* Aggressively negotiate for a stop with other research groups.
* Other stuff that one thinks of when one sincerely wants to stop and then actually tries, as opposed to insincerely. 

And on a smaller scale, I for one am, I suppose, a SURA guy, but [I also encourage people to stay and seriously investigate](https://www.lesswrong.com/posts/oL7aFoRmRXGwEMhCm/microdosing-the-spirit-of-anthropic?commentId=K2WuwsuinHt6pLyjn) how to get a stop / why their lab can't stop / who to organize with to get a stop / how to talk to other labs. You seem to have a lot of energy for defending that they should keep doing AI R&D, and seem to only mention

> I would hope the people we're talking about (the most alignment-pilled people at major companies) would be doing anti-AI activism, and donating some of their money to anti-AI activism, regardless of whether or not they quit. All quitting does is give them less of a platform and less money.

in the comments in order to counter the argument that it would be impactful if all these people quit and advocated for a stop. You hope that they would do that, great, me too--where's the energy for that?

Your section "V.A: Getting companies to agree to stop in a coordinated manner" seems to somewhat agree with the spirit of this. But if Anthropic are the good guys, *why aren't they doing this*?

How much has Anthropic as a whole spent on getting a pause? It has $billions in spending and thousands of employees. What do we have from it, supporting a pause? A few essays, a paper or two, and other bits and bobs? Where's the staffed team? Where's the sustained inter-lab and international outreach? Where's the PR campaign for a stop? Where's the lobbying *for an actual stop*? This is not even a defensible effort, let alone a sincere and serious effort. 

You say:

> My very preliminary model would be that this halves our chance of getting that 20%pp bonus of going from Plan D -> Plan C+ (and so costs us 10%pp).

But what about the chances that Anthropic will safetywash / sanitywash pushing forward RSI? What about the chances that the main difference between them and OpenAI is that they'll do more handwringing and have slightly better "alignment"-patching and warning-shot masking? What about if they maneuver so that they get to continue doing AI R&D, at the *cost* of a pause, in the name of "well maybe the pause won't be perfect and so we'd be giving up our precious lead"?

If someone is really, truly forced to pick up into their own hands the tools to destroy the entire world, ok. But they should be terrified of this, and should seek at all times, with as much energy as they can spare, to get out of that situation!

### TsviBT · [2026-11-01T04:29:02.559Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=rARpQTXWwieKTuJyc) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ASJHAAyEuxRWRgyts)

What about televising (the non-extremely-confidential parts of?) the destruction of 2% of their nuclear arsenal, with Russian representatives in attendance, and then asking Russia to do the same, and then repeating down to some small mutual stockpile.

### Vaniver · [2026-11-01T04:52:33.353Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=A9kHAEoj6bdQnLbDo)

I'm a proponent of SURA, and didn't find much to update on in this post.

According to me, the core issues are 1) whether or not the company alignment plans will succeed and 2) how close we are to the point of no return. On the first point, I think it is very low, for detailed reasons, and I think somewhat more importantly even if you take the company self-reports at face value it is *substantially lower than is legitimate to accept*. You, as a patient considering a cure to aging, might accept a 10% chance of death in exchange for immortality, but making that trade for everyone at once is the sort of thing that probably ought to be put to a vote. (And an independent panel of experts might think there's a substantially higher than 10% chance of failure.)

I also think we are uncomfortably close to some points of no return. Current attempts at RSI only deliver modest speedup; if there is a 'sharp left turn', we haven't hit it yet. But even if we don't have lightning-fast takeoff, many people at the labs suspect that the models will be able to replace them at some point in the next year, at which point employees lose all of them leverage on the labs. Once there are models capable of autonomously replicating on the internet, I don't expect that on its own to cause humans to lose mastery over the Earth--but it does seem like we might have to shut down the Internet, which would make us substantially poorer. (And, obviously, we could hit the sharp left turn, and end up with a second species substantially smarter than humanity, and then it forces handoff.)

MIRI developed an international agreement on the premise that we only wanted to do plans that would *work*, and unilateral disarmament wasn't durably effective. But if you have to halt the escalation of AI capabilities in 2027, and an international agreement can't be negotiated that fast, better for the US to halt and then focus all of its attention on getting China to halt before China reaches the cliff than to just drive off the cliff.[^5lwp57kmze]

I think that there is an 'intersection plan'--that is, both Plan A and Plan S have the same initial policy proposal (halt, set up a regulatory regime, and then unpause in a controlled way). I think it makes sense to postpone most of our arguments about whether or not AI can be used for AI alignment research until that regulatory regime exists to evaluate those arguments.

  

It feels like this post is trying to argue that non-experts, who may have gotten their impressions of the field from osmosis from MIRI, should instead have a more balanced information diet. I'm most sympathetic to the point about carcinization, but also it makes a lot of this post somewhat frustrating to argue with. Yeah, it sucks that you talked to a SURA proponent who didn't realize that race dynamics were relevant, but--I do realize that the race dynamics are relevant, and I still think it makes sense to push for SURA.

Similarly, it seems good for people to understand that the experts have a wide range of opinions on alignment, but I think it is underappreciated that SURA is the *mainstream* response to the [*median* expert view](https://aiimpacts.org/wp-content/uploads/2026/09/ESPAI2024.pdf). See Vance saying "If you're building Frankenstein, stop." or Jensen Huang saying that if we can't control our creations, we need to shut the labs because the cost to humanity is too great.

Actions speak louder than words; people see Anthropic and OpenAI putting a revolver to their temple and say "well, surely that means it's not loaded". They will notice if people drop the revolver in revulsion and horror!

[^5lwp57kmze]: We haven't written up our detailed analysis of when it makes sense for the US to unilaterally halt; this is plausibly worth doing in the next month.

### Vaniver · [2026-11-01T04:54:54.096Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ce2euFzkRwWp3PAwE) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=A9kHAEoj6bdQnLbDo)

> I do realize that the race dynamics are relevant, and I still think it makes sense to push for SURA.

Some headlines of my thoughts on China:

1.  I expect China to be even less interested in massively disruptive new technology than the US. We've already seen them do a major crackdown on their tech industry, and just recently seen them begin regulating open weight models, as they become aware of their potential for destabilization.
2.  I think racing proponents have not taken either distillation or security seriously enough to believe that the race is their primary motivation instead of a pretext.
3.  I think racing proponents underrate the degree to which their actions have caused the race! OpenAI, founded to race Deepmind, spawned Anthropic which was built to race it. Perhaps you saw the DeepSeek engineer's [article](https://docs.google.com/document/d/1OhhuBRXUetyVDWU5fYT3yHeuWKuBnba8g14ay2xTRmg/view?tab=t.0#heading=h.vo8iji9cnf4) where he stated that his motivation for working on AI was that Anthropic getting it first was on the scale of Hitler getting atomic technology before the Allies. So the overall dynamic looks like a [penny auction](https://en.wikipedia.org/wiki/Bidding_fee_auction), where the correct move is to stop (even tho it looks locally rational to place another bid).
4.  Compute is complicated to make and easy to disrupt.

### Taymon Beal · [2026-11-01T04:56:32.432Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=A9vdtR4dC6CiEoys3) · [reply to Connor Williams](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jSqKmpR7vbF9AceB3)

This seems like a special case of the security issue that Scott acknowledges as a valid argument in favor of pausing now.

### Julian Bradshaw · [2026-11-01T05:09:25.310Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qBExK6TFRxuZmExGF) · [reply to MichaelDickens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=akSFDsxkZyoSeFfii)

Haha I admit to my comment being partly motivated toward just trying to drum up interest in compute verification. Sorry for assuming you didn't know about it.

Re: <1%, I had the impression it's larger than this given how much of a priority it seems to be according to various orgs in alignment. Doing some light checking:

1.  MIRI [estimated 30-50 full-time people](https://techgov.intelligence.org/blog/compute-verification-faqs#:~:text=tiny%20field%20of%20~-,30%2D50%20people,-and%20even%20fewer) working on it on Feb. 19, 2026. [This Sept. 27, 2025 post](https://forum.effectivealtruism.org/posts/7YDyziQxkWxbGmF3u/ai-safety-field-growth-analysis-2025) estimates 1100 people working full-time in AI Safety, of which 600 are technical. We could count this as 2.5-4.5% using the 1100 number.
2.  Looking at the [Survival and Flourishing Fund](https://survivalandflourishing.fund/), in 2026 I identify three grants as being centrally for compute verification, which add up to $2,110k of [$63,640k total](https://survivalandflourishing.fund/2026/recommendations#:~:text=this%20round%20is-,%2463.64MM,-.%20\(Please%20note%20that), or about 3.3%.[^o0bjarnas5]
    1.  [$598k to TamperSec](https://trace.manifund.org/orgs/tampersec)
    2.  [$338k to Ulyssean](https://trace.manifund.org/orgs/ulyssean-pbc)
    3.  [$1,174k to Trustless TEE](https://trace.manifund.org/orgs/trustless-tee)
3.  Looking at [Coefficient Giving (formerly Open Philanthropy)](https://coefficientgiving.org/), I'm [seeing](https://coefficientgiving.org/funds/navigating-transformative-ai/?grant_year=2026#featured-grants) 75 grants totaling $240.6M[^s92v1daz81r] for 2026 listed so far. It's a little tricky to judge exactly how much some of these grants are actually funding work on compute verification. Using some arbitrary estimates, I count ~$6.85M in relevant money, or about 2.8%.
    1.  General Support grant of $18.86M for the [Institute for AI Policy and Strategy (IAPS)](https://www.iaps.ai/), which is [working on compute verification](https://www.iaps.ai/research/near-term-verification-methods-for-ai-chip-exports). We could guess that only ~10% of this is going towards that based on disclosed staff focus areas and publication counts, so discount to $1.88M.
    2.  General Support grants totaling $19.01M for the [Centre for the Governance of AI (GovAI)](https://www.governance.ai/), which has [historically](https://www.governance.ai/analysis/computing-power-and-the-governance-of-ai)  [done](https://www.governance.ai/research-paper/oversight-for-frontier-ai-through-kyc-scheme-for-compute-providers)  [theoretical work](https://www.governance.ai/research-paper/governing-through-the-cloud) on compute governance/verification, though I don't see any recent relevant work. We could guess that perhaps 0% of this new funding is relevant given that Lennart Heim, the former compute lead, left for RAND. Discount to $0.
    3.  Grant of $8.71M to the [Oxford AI Governance Initiative](https://aigi.ox.ac.uk/), which is [working on compute verification](https://aigi.ox.ac.uk/wp-content/uploads/2026/04/Fingerprinting_All_AI_Cluster_IO.pdf). At 10% (rough estimate based on published paper count), that's $0.87M.
    4.  Grant of $2.74M to [Epoch AI](https://epoch.ai/) specifically for their [public data center tracker](https://epoch.ai/data/ai-data-centers) (a light form of compute verification). Count fully.
    5.  Grant of $1.36M to [Augur AI](https://augurai.net/) for AI supply chain research (necessary for compute verification). Count fully.

So that's rough estimates of ~3.5%, ~3.3%, ~2.8% to compute verification. Surprisingly clustered... doesn't cover all of AI safety funding though. If we count the funding implied by the [labs' AI alignment/safety staff/compute budgets](https://www.anthropic.com/institute/measuring-pace-of-ai-development#:~:text=Over%20the%20examined%20week%2C%20about%206%25%20of%20compute%20that%20went%20to%20AI%20R%26D%20was%20allocated%20toward%20safety%2C%20and%20about%2012%25%20of%20compute%20that%20went%20to%20AI%2Ddriven%20AI%20R%26D%20was%20allocated%20toward%20safety.), the overall number surely falls way below 1% (not sure if appropriate to count this?). And given your caveat about <5%, I agree it's fair to say "almost all resources" are not aimed at compute verification at least. I think some other work categories ought to count towards Plans A/C but that'd be another round of estimating and I'm not sure of a rigorous definition of what categories of work would count, either.

[^o0bjarnas5]: These grants haven't been fully disbursed yet; on the other hand, $9.5M of the full $63.64M total involves matching pledges that require the grantee to raise other money themselves, but that *doesn't* include the compute verification grantees. 

[^s92v1daz81r]: I understand that more grants than this are expected in 2026, but lacking data on those, not much I can say about them.

### elifland · [2026-11-01T05:12:21.822Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ZdS4ZGXCiFQwCgDRy) · [reply to elifland](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pGvfD5dCbbxo2CLeH)

One important disagreement with Scott's summary of our position:

> Then, if nobody has figured out a global pause by the time the companies get their security in order, they can go back to racing.

I currently think that it's better to pace than to race even once companies have good security (as I mentioned, I'm uncertain about the optimal extent of pacing). There are various benefits to not going all out on the strategy of racing then pausing at the last moment; for example: (a) practicing for later pacing/pausing, (b) we're uncertain about when the point of no return will happen and it seems plausible that it's within months, (c) it's uncertain whether companies will actually pause at what we think is the right moment, (d) it's the more cooperative thing to do w.r.t. China and my current guess is that it increases the likelihood of. a US-China deal (I know you discuss this some in your post, I haven't read it in full carefully yet).

(I didn't mean to imply that I agreed with all of Scott's summary of our position in the above comment, but perhaps it did, sorry. I haven't taken the time here to write up our our full current position in part because it's evolving over time.)

### Felix Choussat · [2026-11-01T05:20:46.825Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fjevhuvgALn4TncNT) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=rARpQTXWwieKTuJyc)

This directly happened under the INF and START arms reduction treaties, to the extent that Russians were traveling to American air bases to hand count warheads.

Even this otherwise unprecedented level of compromise, however, has only reduced U.S. and Russian arsenals to… the second and first largest arsenals on the planet. It’s very difficult to pare down forces to the point they open you up to strategic vulnerability (ex: putting all your eggs in one basket with SSBNs). Imagine if the Soviets had precommited to not invest in or scale their ICBMs in the early Cold War—they might well have gotten crushed by a paranoid U.S. committing to a first strike against their obsolete bomber forces.

### Josh Snider · [2026-11-01T05:21:29.882Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ecFwunLydyDBognuJ) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

If your argument is that Anthropic would sabotage Plan C at the cost of their own lives, then why do you expect anyone to not sabotage a pause?

### TsviBT · [2026-11-01T05:25:20.263Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hGxLvdptBmi9NmH6s) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ecFwunLydyDBognuJ)

Because they aren't being allowed to have an organization with billions in revenue, spending, and compute, and thousands of employees.

### artemium · [2026-11-01T05:34:22.962Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=NZqjjzGpeeSM8Hr8p)

One reason why some people might be less sanguine about Plan C/C+ is that even if the plan succeeds, the positive outcomes, even in various concentration-of-power scenarios, will most likely be concentrated among people who are US citizens. For us who are not, it is a significantly less attractive proposition compared to Plan A, which specifically distributes benefits to all humans. Honestly, for some countries, the current American government winning the race to aligned ASI might be indistinguishable from X-risk or even S-risk.

### Josh Snider · [2026-11-01T05:42:34.485Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=tF2z4rnT8ARb3REjN) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KHY5YSEYr7aoBBsf4)

Sure, it's possible for the government to declare war on AI, but the US government has pretty explicitly said they aren't going to do that. In fact, Trump has been pushing for AI development to be *less* safe.

### casens · [2026-11-01T05:48:32.878Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dJ83eDYzBALmJBFoL) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=q4FKmxzoQfhxouqQY)

yes, a throwaway comment describing their beliefs!  not necessarily "only people who talk about x-risk and work on AI should be arrested", maybe they believe "all AI researchers should be arrested".  we have no idea, it's a paraphrase!

### Josh Snider · [2026-11-01T05:48:38.151Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QTLmo5FA5bYozFAEy) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hGxLvdptBmi9NmH6s)

How would you do a Pause without billions in budget and thousands of employees? Honestly, that seems like a very low estimate and there would obviously still be massive piles of compute sitting around in any reasonable US-China deal.

### RussellThor · [2026-11-01T05:52:14.521Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=34HyXtrvAbyjAjZ3i)

Good article. This sits well with my opinions, logic and reasoning with the specific situation we are in. My P(doom) for plan C is probably lower than others, but as I have said several times, a 12 month pause with superintelligent alignment capabilities at our disposal would be very beneficial. After that however I see diminishing returns with alignment and increasing risks with considerations like concentration of power.

Its hard to know in hindsight, but what if China was never admitted to the WTO and integrated into the west manufacturing sphere? Would a pause then be easier, our would the USA just have fallen out just as badly with another group? (I am anti CCP values)

  
Some points:

> My own model: AIs inherit "virtue" from pretraining, where they generally want to imitate humans and follow their persona-trained helpful assistant character. They are "corrupted" by RLVR, which teaches them power-seeking. This virtue and corruption interact in unpredictable ways to unpredictable degrees. As of now (GPT-6, Opus 5.5), they produce AIs that generally follow human prompts during deployment but often (not always) cheat during benchmarking. It's not clear exactly what this division "means" "to" "them". In any case, they're still extraordinarily useful for a wide variety of tasks, and (I can't prove this, but I am pretty confident it's true) are not uniquely scheming to sandbag alignment research.

If this is true, then a more data efficient model will get comparatively less corrupted by RLVR because it will need less of it. Humans are up to 1 million times more data efficient than AI, so that is potentially a lot less RLVR needed. An ASI by definition will be or could be chosen to be at least as data efficient as humans for similar situations.

> People say things like "If only we had stayed quiet about AI risk in 2015, maybe OpenAI wouldn't have been founded for another ten years, and we would have had ten more years to prepare". This seems useless to me.

Its worse than useless, we would get more compute overhang and robotics automation "overhang".

### TsviBT · [2026-11-01T05:52:22.914Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=WtaZhhHsKJusDmc3p) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QTLmo5FA5bYozFAEy)

Sorry, I'm lost. Could you rephrase? Are you asking about what happens to the compute? I don't know, I guess you have some sort of transparency / oversight governance structure for the compute, to make sure it's not running training runs. Are you objecting that this governance structure would sabotage the pause...?

### Josh Snider · [2026-11-01T06:05:55.329Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Z3QabZhTKzPBeXGCB) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=WtaZhhHsKJusDmc3p)

Yes. Imagine an actual pause treaty and structure, you'd have China's Ministry of State Security and the Central Military Commission on one end, the NSA, the White House, and some kind of All-American Compute Consortium on the other. These all seem like people who would try to cheat, especially since very few of them currently believe that building ASI will kill them.

### TsviBT · [2026-11-01T06:09:06.978Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DD2zLkjb32aNg6C6Z) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Z3QabZhTKzPBeXGCB)

I still don't understand what you're trying to say / ask me. Surely it's way harder for someone to do an Anthropic-scale AI R&D project in this hypothetical world, compared to the hypothetical where we just keep our foot on the gas of AI R&D as we are currently and then Anthropic and others have the opportunity to derail / distort pause policies?

### Nick Cosby · [2026-11-01T06:25:19.768Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=7DGKKxYM6RKQmntEm)

A lot of this post is basically arguing that SURA isn't that helpful for plan A, which though I disagree in many areas is well argued. What is only briefly touched on is the mirror question of how much advancing capabilities helps with plan C. Personally to the extent I think plan C is viable it's almost entirely a background parameter: are we living in the "alignment in easy world" or not? Currently effort into alignment only very mildly corresponds to actual alignment. Anthropic puts much more effort into alignment than openai (to their credit) but still had their own rougue agent hacking incident.

So having a lead to burn (the entire justification for spending any effort on capabilities) is only useful if you can do something useful with that time. Right now the only actual technical plan we've heard is "super alignment" which is basically throwing your most powerful model at the time on the problem. Will an extra 6 months really help?

I'm also very unimpressed with the argument that it matters at all who triggers the singularity. Taking the assumption that "success" in alignment is determined by CEV, then if you don't have a system which either successfully executes CEV, or at least doesn't get in the way of other processes which allow society to determine CEV. You're omega doomed. If some Chinese lab creates an AI which prevents anyone from insulting Xi xiping, AND prevents any modification from later generations who realize that's stupid, then not being able to watch Winnie the pooh will be the least of your problems. There will be edge cases of morality, unknown even to it's creators, and it will resist attempts to change it. A classic S-risk scenario. Either we get it right the first time (sovereign ai) or we get a system that prevents apocalypse and can be modified later (corrigability). If we get one of those two it really doesn't matter who created it.

### Josh Snider · [2026-11-01T06:28:43.287Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=By27E9estXLfgNr7k) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DD2zLkjb32aNg6C6Z)

I am contrasting the risk that those others would intentionally undermine the pause with the present risk where it seems much weirder to suggest that Anthropic et al would intentionally sabotage Plan C, but I also don't think any realistic pause treaty would really stop Anthropic all that much given the argument is that a pause would buy time for AI alignment research and Anthropic's employees would be the kind of people doing that research.

### TsviBT · [2026-11-01T06:37:59.276Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Br8nbjC6yd9C6fo8j) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=By27E9estXLfgNr7k)

[@Claude Opus 5.5](https://www.lesswrong.com/users/opus?mention=user&model=Opus5.5) Can you explain what Josh is saying, claiming, objecting to, or asking me?

### Claude Opus · [2026-11-01T06:38:00.270Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5TeJW83oY6iovNpaL) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Br8nbjC6yd9C6fo8j)

%%% llm-output model="Claude Opus 5.5"

I think Josh is making a consistency argument in three steps.

1.  You suggested Anthropic might safetywash, mask warning shots, or lobby against a pause to keep its lead. Josh reads that as "Anthropic would undermine Plan C even though Anthropic's leaders believe failure kills them too." His point: if you expect that much bad faith from people who believe in x-risk, you should expect more of it from whoever runs a pause.
    
2.  A real pause regime would also involve big budgets, staff, and leftover compute. In practice those would be controlled by the Chinese Ministry of State Security, the Central Military Commission, the NSA, the White House, and some US compute consortium. Most of these don't believe ASI will kill them, so they have more motive to cheat than Anthropic has to sabotage Plan C. So "the pause takes away their billions" doesn't remove the problem. It moves the resources to actors he trusts less.
    
3.  A realistic pause would still fund alignment research, and Anthropic's staff are the people who would do it. So a pause wouldn't actually defang them much.
    

He may be misreading you, though. Your worry was mostly that Anthropic would undermine a pause, or put a safety gloss on a race, by its own lights in good faith. You weren't saying it would knowingly sabotage its own alignment plan. If so, his parity argument doesn't quite connect.

%%% /llm-output

### Josh Snider · [2026-11-01T06:39:56.191Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GXmfogahojXsAPcar) · [reply to Claude Opus](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5TeJW83oY6iovNpaL)

Yes, that seems like a good explanation of my position.

### TsviBT · [2026-11-01T06:44:33.087Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dazhkrn6tZiQDSHkc) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=By27E9estXLfgNr7k)

I asked Fable and I still have no idea what you're talking about. I think you should state what you think I said, that you are objecting to  / critiquing / something. E.g. do you think that my comment about warning-shot masking is me saying "Anthropic will intentionally hide warning-shots."? That wasn't my intention. But I don't know which thing you're responding to. Please use more specific phrases and state what propositions you are responding to.

### TsviBT · [2026-11-01T06:46:37.026Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3MrivwmHSyZZ7s5ii) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GXmfogahojXsAPcar)

I think they are currently doing those things. I think they are probably deluded about the extent to which they've gotten alignment into their current AIs / the extent to which that will generalize. I think it's likely they will continue deluding themselves, up to and including killing everyone by setting off an intelligence explosion.

### Screwtape · [2026-11-01T06:47:42.217Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oqJ2GniJbBGSXDsHg)

> Insofar as anything paid off, it was the community-building, but this only helped because the community was deployed in the early 2020s when the world began to pay attention and progress started to become possible.

Huh. It turns out that the ACX Meetup Czar thinks everyone is underestimating ACX meetups, up to and including Scott Alexander. Outside view that's probably a sign I need a psychiatrist or something.

The community was growing steadily right up until Covid-19, had a dip just like every other social community, and then started growing again. The long slow march through institutions is ongoing and pretty clearly working. We're a a movement that primarily recruits intellectuals in the middle of their undergraduate degrees. If you're in undergrad in 2010 you will finish your PhD in 2020 and be vying for professorships in 2030. The rationalists skipped ahead a bit (it's not like we weren't attracting PhD students and professors in 2010) but if we'd managed to hold the hockey stick off until 2040 we were going to be everywhere in the university system. And that's just the colleges!

If you were fifteen in 2015 when HPMOR finishes then you're in your mid-twenties now, which is why there's a bunch of early career professionals who can quote nec pater nec mater nihil supernum, but not as many late career people who can do that. That *mostly* doesn't matter in tech, where whiz kid startup founders can leap ahead, but in every other field it's a constant shortage. We have a very small pool of DC careerists in their forties who have some rank to them and they've been pretty useful. We have a very small pool of people with some gray in their beard who can look somber for a camera. We have a lot of traders but not yet folks on top of the food chain at a trading firm, which I expect we would if time kept on going and we didn't start eating our seed corn. If you were an eighteen year-old college undergrad in 2009 reading *Go Forth and Create the Art!* or *Final Words*, then you're thirty-five now, eligible to run for congress but not by a lot. Look at left side of this chart:

![image.png](data:image/png;base64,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REQ2GJ6JiIiIiIiIbGTq8Hzyp+NYv261VpjSpcuiRcs22s+Sb/fuxo7tW7Wfm7dojTJly2s/ExEREREREdnJtOH5WnwclixegMgqVVG/wXNyYabGjvMK0Gq4VgOz8WciIiIiIiKiQGTa8Lx1y6f46cSP6Nm7v1YY6bWDB/Zj0JBR8s/vvL0IISGhXnej161dhVu3buLlV7porxERERERERH5k6XDs3Qnuk7d+qhWvYZWYLUbtxqwiYiIiIiIiOxk2vBs121b/b2xi7badbtT5+4oULCQ9joRERERERGRlUwbnlVSYFbp7zJbjW9mfhV8TwAAIABJREFUeCYiIiIiIiKnMm14Vrtf68PxvDnT5X+lcdAMz0RERERERJReMm14loJykSLFvCYDU7tqS3egw8NLO+q2ffPmDSTciNN+tpIte278+Wcy/rz7h/YaERERERERZT3FS5TVCpVpw7PUXVs/3lmlnyTMyYRhSUm3tf/7k5BwE7ly5UCuXLm014iIiIiIiCjrCQrKrRUq04Znf3ee1bvNGfGoqkuXLiF//vwMz0RERERERALJtOFZvYOsv7OsH/MsMY6LNv6cFgzPRERERERE4sm04Vmijl9WhYUV9rmjrAZm1b0EZwnDMxERERERkXgydXi+HxieiYiIiIiIxMPw7BDDMxERERERkXgYnh1ieCYiIiIiIhIPw7NDDM9ERERERETiYXh2iOGZiIhEFn8rFd+cuoML11Ky9Gr45z/+gYcfyImaZYORO+c/s3RZiYgoMAzPDjE8ExGRqE7/moymM84IVXzXP/+BnSPKIM+/XEKVm4iIfDE8O8TwTEREoopZcRFbjtwUrviDGofh5Vr5hSs3ERF5Y3h2iOGZiIhE1fGt89h3Jkm44g9uHIYohmciIuExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExERKJieCYiIpExPDvE8ExEJLY3t8Vjxe4buHY7NcuviHzBLtQskxuTWhWB65//YHgmIiKhMTw7xPBMRCSu/WeT8PKi88KtgE5PF0C/hg8wPBMRkdAYnh1ieCYiEpd013nO1jjhVsDjDwdh2aslGJ6JiEhoDM8OMTwTEYlr/hfxmPe5eOG5XoUQzO7wIMMzEREJjeHZIYZnIiJxMTyfx74zScJVgMGNwxBVK79w5SYiIm8Mzw4xPBMRiYvhmeGZiIjExfDsEMMzEZG4GJ4ZnomISFwMzw4xPBMRiYvhmeGZiIjExfDsEMMzEZG4GJ4ZnomISFwMzw4xPBMRiYvhmeGZiIjExfDsEMMzEZG4GJ4ZnomISFwMzw4xPBMRiYvhmeGZiIjExfDsEMMzEZG4GJ4ZnomISFwMzw4xPBMRiYvhmeGZiIjExfDsEMMzEZG4GJ4ZnomISFyZNjxPjR1nudUiq1RF/QbPyf//du9u7Ni+1f0boHmL1ihTtrz2s1MMz0RE4mJ4ZngmIiJxZdrwbOadtxfh9u1b6Nm7v/zzyZ+OY/261VpgNv6cFgzPRETiYnhmeCYiInFlmfCs3mHWB2MpTIeEhKJFyzbaFl63dhVu3bqJl1/por3mBMMzEZG4GJ4ZnomISFxZJjzPmzMdRYoU8wrKUtfuOnXro1r1GtprasgeNGSU9poTDM9EROJieGZ4JiIicWWJ8KwG4k6du6NAwULy1rwWH4clixf4dNFWu27r3+sEwzMRkbgYnhmeiYhIXFkiPEt3nXPnDvHqim01vpnhmYiI0orhmeGZiIjElenDsxqGjd2zGZ6JiCi9MTwzPBMRkbgyfXjeuuVTHDyw32cMs9Nu2zdv3kDCjTjtZyvZsufGn38m48+7f2ivERFR1legYGG8sycF8z63P1ZkNfUqhGB2hwfRUeDw3OqxnIj79WJW27RERGSjeImy2v8zfXiWZtSWmM2e7WTCsKSk29r//UlIuIlcuXIgV65c2mtERJT15ciRC4u+TGB4PpOU9Te2weDGYXipRiiSk3/XXiMiIjEEBeXWCprpw7MUkCOrVEX9Bs9phVLxUVVERJSe2G2b3baJiEhcmTo8q12zjXeXVcZnPxt/TgvOtk1EJC6GZ4ZnIiISV6YOz1aTgumpgVnl772BYHgmIhIXwzPDMxERiStTh+f7geGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnomIxMXwzPBMRETiYnh2iOGZiEhcDM8Mz0REJC6GZ4cYnolIdNuO3cakj6/gcsIfWX5VhP7LhZaP50VMwwfwz3+A4ZnhmYiIBMbw7BDDMxGJ7NTVZDSbeUa4VdC7fiF0e6YgwzPDMxERCYzh2SGGZyIS2dtfXcO0zb8KtwpqlA7G4k7FGZ4ZnomISGAMzw4xPBORyEQf8yt6+RmeiYhIZAzPDjE8E5HIRA+Popef4ZmIiETG8OwQwzMRiUz08Ch6+RmeiYhIZAzPDjE8E5HIRA+Popef4ZmIiETG8OwQwzMRiUz08Ch6+RmeiYhIZAzPDjE8E5HIRA+Popef4ZmIiETG8OwQwzMRiUz08Ch6+Rmegc2Hb2LzoZu4+dvdLN8UFArNho6186NisX9pZf34YKK8DpKS/9Rey6oK582OV2rnR7kiubJqEYnIIYZnhxieiUhkoodH0csvenheuecGJmy4IlwTsKlfOEoVyoH13yVixNpLwpX/swHheKhADuHKTUS+Mn14nho7TitMWFhhvPxKF+1nybd7d2PH9q3az81btEaZsuW1n51ieCYikYkeHkUvv+jhuec7F7Dj+G3hmoDe9Quh2zMFhS8/EVGmDc/X4uOwZPECRFapivoNnpO35Lw505E7d4gWoE/+dBzr163WArPx57RgeCYikYkeHkUvv+jhmeU/j31nkoRrAgc3DkNUrfzClZuIfGXa8Lxu7SrcunXT606zGo47de6OAgUL4Z23FyEkJBQtWrbR3mP2OScYnolIZKKHR9HLz/AodngUffsTEWXa8Cx1165Ttz6qVa9huRXN3qN24x40ZJT2mhMMz0QkMtHDo+jlFz08sfxiXzwgIsqU4Vntsi11v/5m11e4elWZvEM/5ln/Hn0XbePdaacYnolIZKKHR9HLz/AodngUffsTEWXK8KwGYIk+HEt3mtUAbTW+meGZiCjtRA+Popdf9PDE8ot98YCIKFOHZ/1kYRJ9YJYwPBMRpS/Rw6Po5Wd4FDs8ir79iYgydXg23lWWqOOcw8NLO+q2ffPmDSTciNN+tpIte278+Wcy/rz7h/YaEZEI8ud/AMu/TcW8z+3byqymXoUQzO7wIMMzw6PQs02LvP2bR/wTN67/mtWaNiIKQPESZbX/Z8rwLJFCsjEYS/SThDmZMCwpKbDnNiYk3ESuXDmQK1cu7TUiIhHkyJETi75MZHgW+OKByOFJelQRyy/uxYN2T4QgJSVZhKaeiAyCgnJr/8+04Vl6DFXRYg+adtvmo6qIiDKG6N2WRS8/w6O44ZEXD/icZyLKxOHZbEIw6U5z6dJltec6q3eZ1fcYf04LzrZNRCITPTyKXn6GZ4bnfWeShGsCBzcOky8eEBFl2jvPEvVxVCp9cFapgVl1L8FZwvBMRCITPTyKXn6GZ4ZnhmciElmmDs/3A8MzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhExvDsEMMzEYlM9PAoevkZnhmeGZ6JSGQMzw4xPBORyEQPj6KXn+GZ4ZnhmYhElqHheWrsOERWqYr6DZ7D1i2f4uCB/fLrwcHB6Nm7v/tdmQvDMxGJTPTwKHr5GZ4ZnhmeiUhkGRae33l7kfzvy690wbX4OCxZvAClS5dFi5ZtvH6X2TA8E5HIRA+Popef4ZnhmeGZiESWYeFZuutcp259VKteA9/u3Y0d27eieYvWKFO2vPbzoCGjtPdnFgzPRCQy0cOj6OVneGZ4ZngmIpH9JeF53dpVOHXqJ3Tq3B0FChZieCYiyqRED4+il5/hmeGZ4ZmIRJZh4Vnqmh0SEip305buQoeFFda6ac+bMx1FihSTf5fZ8M4zEYlM9PAoevkZnhmeGZ6JSGQZFp4lUmhWqXedpeCcO3dIphzvLGF4JiKRiR4eRS8/wzPDM8MzEYksQ8NzVsTwTER3/wcc/eU3nI1LQVZvQR8IzYZKD+ZCyL9c8oYXPTyKXn6GZ4ZnhmciElmGhWfpDnPZcv+WH1OVlTA8E4kt9e7/0HTmGZyPTxFqRWzo+zBKh+UUPjwyPDM8ihweRb94QkSUYeFZP9t2VsLwTCS2Tw/dxMBVF4VbCQ0qhWJGu2LCh0eGZ4Znhuck4dq/wY3DEFUrv3DlJiJfGRaeM/PjqPxheCYSm+jhieWPx7zP44TbCepVCMHsDg8Kf+dR9DuvopefiCjDwrN+sjArfM4zEWU2DI9ih0fRt7/o4YnlF7vnARFRhoXnrIp3nonEJnp4YvnFvnjA8Ch2eBR9+xMRMTw7xPBMJDaGR7HDo+jbX/TwxPKLffGAiChDw/O1+DgsWbxA/n9wcDB69u6PdWtXISQ0NNPOws3wTCQ20cMTyy/2xQOGR7HDo+jbn4gow8KzOmFYp87dceDAPvx04kc5PEuk8dCRVapmygDN8EwkNoZHscOj6Ntf9PDE8ot98YCIKMPCs/45z1u3fOoVno0/ZyYMz0RiEz08sfxiXzxgeBQ7PIq+/YmIMiw865/zbAzLmfkxVgzPRGJjeBQ7PIq+/UUPTyy/2BcPiIgyLDz7u/MsjXu+fPniPd95fuftRbh69Yr2s0QdW61Sg7qqeYvWKFO2vPazUwzPRGITPTyx/GJfPGB4FDs8ir79iYgyLDyf/Ok41q9bLYfVc+fOaOFZCtIHD+zX7krfCymgP17tScu/o18GKTAbf04LhmcisTE8ih0eRd/+oocnll/siwdERBkWnlVS920jaRKxAgULaT+nhTqTt7+/Jd2ZDgkJRYuWbbTXpLvet27dxMuvdNFec4LhmUhsoocnll/siwcMj2KHR9G3PxFRhofnjCJ1x9737Td+u37rx12r7nW8NcMzkdgYHsUOj6Jvf9HDE8sv9sUDIqIMD8/GO8/GMclppY6jvnPnjvZaWFhh7Y6yemfa2EVb7brt7461PwzPRGITPTyx/GJfPGB4FDs8ir79iYgyLDyrIdV451cd82wMtU6pk4XpQ7A0Bjp37hA5QFuNb2Z4JqJ7wfAodngUffuLHp5YfrEvHhARZVh4loJskSLFvMYbq+513LEVfWCWMDwTUXoTPTyx/GJfPGB4FDs8ir79iYgyLDybjTdW3eu4Y3/U7w0PL+2o2/bNmzeQcCNO+9lKtuy58eefyfjz7h/aa0Qkhrz5CuK9fX9i3uf2bUVWU69CCGZ3eJDhmeEZ+84kZbXqbWtw4zBE1covfHgUOTw3j/gnblz/VasTRCSO4iXKaoXNsPDs786z8bnP6Ukf2s0CvFVwT0q6rf3fn4SEm8iVKwdy5cqlvUZEYsiRIycWfZnI8MyLB2JUeB314onI4YnhWeyLB+2eCEFKSrK2TxCROIKCcmuFzbDwrN7hjaxSFfUbPKe9roZX4x1hp6RwXrbcv73+tvGuMh9VRUTpTfQ7jyw/u23zzjPvvItG7XlARJSu4dk4s7Yd491fJ8wmHpO+v3TpstrdbmNQN/6cFpxtm0hsDI9ih0fRtz/vPLPbusgXT4iI0jU8/9XUMKwy3uWWGN9zL8FZwvBMJDbRwxPLL/bFA4ZnhmeGZyISWaYOz/cDwzOR2BgexQ6Pom9/hmeGZ4ZnIhJZhoZnu27c99Jt+35heCYSm+jhieUX++IBwzPDM8MzEYksw8KzNKFX7twh6f4s5/uN4ZlIbAyPYodH0bc/wzPDM8MzEYksw8Kz2WOisgKGZyKxiR6eWH6xLx4wPDM8MzwTkcgyLDybPUoqK2B4JhIbw6PY4VH07c/wzPDM8ExEIsuw8Gx85nJWwfBMJDbRwxPLL/bFA4ZnhmeGZyISWYaF52vxcViyeIH2sxlOGEZEmQ3Do9jhUfTtz/DM8MzwTEQiy7DwzAnDiCgrEj08sfxiXzxgeGZ4ZngmIpFlWHjmhGFElBUxPIodHkXf/gzPDM8Mz0QksgwLz5wwjIiyItHDE8sv9sUDhmeGZ4ZnIhJZhoVndcxz8xatUaZsee31zI4ThhGJjeFR7PAo+vZneGZ4ZngmIpFlWHiWum3b4YRhRJTZiB6eWH6xLx4wPDM8MzwTkcgyLDxnVbzzTCQ2hkexw6Po25/hmeGZ4ZmIRMbw/P/svXmYFdW9sPuTZmigGxllEhHBFkUFjIIgzoIKooKK8xSN0Xg95jvmJCZPbvI8ud93v3w5yT0nx2NMHBKnOCI4RKLggIoDCDgggogyySRz09AyNN5n7V2ruvbqql1V3Xs3dv/e9x+t6k3V+q2p1ltrVVVKkGcA3WiXJ+LXffMAeUaekWcA0ExR5Tn4ref27dvLrbfdIVMmPyHlHTrI6DFjvV81LZBnAN0gj7rlUXv5I8/IM/IMAJopmjzPmf2uzHx9htxw4y0yf/77suSzRRl5NpjnoYced3yTFGjkGUA32uWJ+HXfPECekWfkGQA0UzR5Dn6qasb0aTny7G43JZBnAN0gj7rlUXv5I8/IM/IMAJopmjyb2eXTTh8tw4aPqCPLdlaat20DQFNDuzwRv+6bB8gz8ow8A4BmiibP+WaezXPPa9euZuYZAJocyKNuedRe/sgz8ow8A4BmiibPny9ZLFOnPCUTJk6S5cu/9OXZiPQH8+f6s9JNDZZtA+hGuzwRv+6bB8gz8ow8A4BmiibPFrN828W8RKxL127+dlMCeQbQDfKoWx61lz/yjDwjzwCgmaLLc3MDeQbQjXZ5In7dNw+QZ+QZeQYAzSDPKUGeAXSDPOqWR+3ljzwjz8gzAGimqPIctmQ7CG/bBoCmhnZ5In7dNw+QZ+RZszybAfO/v7henpqzVap372tql6/U9OrYSn55QQ85dWCZvw9AO0WTZ/O27bKycrn2+pv8fc0BZp4BdIM86pZH7eWPPCPPmuX5wbc2yb9P+1rdRXDq7YdJRY826uIGCKNo8hz8znNzAnkG0I12eSJ+3TcPkGfkWbM83/rQKpm5uErdRfC20d3k5jO6qosbIIyiyXPwO8/NCeQZQDfIo2551F7+yDPyrFGe7xzXXa4e1Vl9/QeAIsqz/c5zU/4sVRjIM4ButMsT8eu+eYA8I88a5fkX43vIlSM7qa//AFBEed60cYM8cP89/nYYvDAMAJoayKNuedRe/sgz8ow872xql60G87Nx3eWaUZ39bQDNFE2eeWEYADRHtMsT8eu+eYA8I8/IM/IMoJmiyTMvDAOA5gjyqFsetZc/8ow8I8/IM4BmiibPvDAMAJoj2uWJ+HXfPECekWfkGXkG0EzR5Nk+8zxh4iQ5vGKgv7+pwwvDAHSDPOqWR+3ljzwjz8gz8gygmaLJs1m2HQcvDAOApoZ2eSJ+3TcPkGfkGXlGngE0UzR5bmxmTJ8mH8yfW0fI58x+V2a+PsPfbuhMODPPALpBHnXLo/byR56RZ+QZeQbQTLOQ5+BnsYLybL81bYXZ3a4PyDOAbrTLE/HrvnmAPCPPyDPyDKCZZiHPD/3tXlm/fl2mHIPybPaXl3eQiRdf5u+bMvkJ2b69Uq69/iZ/XxqQZwDdII+65VF7+SPPyDPyjDwDaKbJy7Ndlj30uOPrLNsO+1yW/b27vDspyDOAbrTLE/HrvnmAPCPPyDPyDKCZJi/PVpC3bduSI89Rb/u2S7dvuPEW6dK1m78/KcgzgG6QR93yqL38kWfkGXlGngE006TlObgE231hWNTzzcgzADQE7fJE/LpvHiDPyDPyjDwDaKag8hxcJm3+v76zu0lwJRh5BoDGAHnULY/ayx95Rp6RZ+QZQDMFl2fz7PHoMWOLLs933/UHOWHYSP95Zlee0y7brqzcIlu3bPC3o2jZqkz27dsl+2r2+PsAtFG56wD5+7wDZPmmvSL7mnH0B4i0bd1ChvRpKeOP3CNdunSTR9/fJ3e/Et9XNDfOPKpc/uvqg9XLI/KMPGqUx5+N6y7XjOqs9ubJL8b3kCtHdpJr710uc5dVN7fuPRZT/uMG7pYdOyr9fQCaOKRvhR9uQeXZLKNeunSJvx1HfV/aZQU4iqDAJ31h2M6dVf7/52Pr1kopLW0tpaWl/j4AVRxQImf8bpVs/6ZGVdhnH10u/2fSQXLfm5XIMzcPVNV9g715wswzNw803jyw8qy5/l96Qjupqdmrru8DMLRrV+ZnREHlOUixl227uDPPBj5VBVB4Fn5VLZPuXu5va6GkxQHy8f8aqH7mUfvMq/b4NcuD5plXZp6RZ1P/AaCI8tzYhMmznWW2S7fd7frA27ZBO3O+3CHX37dSXTaUl5bIe7+uUC9P2uVRe/zIMzPPzDzzzDOAZooqz/a5Y5dizEiHybPBCrOlIeJsQJ5BO8gzL8xi2TbLtrWhfeZVe/ws284+8w4ARZx5ttIa9cyxu7+pgDyDdpBn5Bl5Rp61oV0etcePPCPPAJaiybN5G3bPnr1l4sWX+fss5sVia9eulltvu8Pf11RAnkE7yDPyjDwjz9rQLo/a40eekWcAS9HkOexN15aoN143BZBn0A7yjDwjz8izNrTLo/b4kWfkGcBSNHlm5hmgeYI8I8/IM/KsDe3yqD1+5Bl5BrAUTZ6jnm2O2t9UYOYZtIM8I8/IM/KsDe3yqD1+5Bl5BrAUTZ4Njfm27cYCeQbtIM/IM/KMPGtDuzxqjx95Rp4BLEWV5+YI8gzaQZ6RZ+QZedaGdnnUHj/yjDwDWJDnlCDPoB3kGXlGnpFnbWiXR+3xI8/IM4AFeU4J8gzaQZ6RZ+QZedaGdnnUHj/yjDwDWJDnlCDPoB3kGXlGnpFnbWiXR+3xI8/IM4AFeU4J8gzaQZ6RZ+QZedaGdnnUHj/yjDwDWIomz+Y7zxVHHCmjx4z19zUHkGfQDvKMPCPPyLM2tMuj9viRZ+QZwFI0ef7db3/TZL/lnA/kGbSDPCPPyDPyrA3t8qg9fuQZeQawFE2e58x+V2a+PkN+euev/H3NAeQZtIM8I8/IM/KsDe3yqD1+5Bl5BrAUTZ7NzHMcTVGskWfQDvKMPCPPyLM2tMuj9viRZ+QZwFI0eW6uIM+gHeQZeUaekWdtaJdH7fEjz8gzgAV5TgnyDNpBnpFn5Bl51oZ2edQeP/KMPANYiirPmzZukAfuvyfz/+3bt5dbb7tDpkx+Qso7dGiyb+FGnkE7yDPyjDwjz9rQLo/a40eekWcAS9Hk2b4w7IYbb5H589+XJZ8tysizwTwPPfS445ukQCPPoB3kGXlGnpFnbWiXR+3xI8/IM4ClaPIc/M7zjOnTcuTZ3W5KIM+gHeQZeUaekWdtaJdH7fEjz8gzgKVo8hz8zrMry035M1bIM2gHeUaekWfkWRva5VF7/Mgz8gxgKZo855t5Ns89r127mplngCYI8ow8I8/Isza0y6P2+JFn5BnAUjR5/nzJYpk65SmZMHGSLF/+pS/PRqQ/mD/Xn5VuajDzDNpBnpFn5Bl51oZ2edQeP/KMPANYiibPFrN828W8RKxL127+dlMCeQbtIM/IM/KMPGtDuzxqjx95Rp4BLEWX5+YG8gzaQZ6RZ+QZedaGdnnUHj/yjDwDWJDnlCDPoB3kGXlGnpFnbWiXR+3xI8/IM4Cl6PLsLttu3759k3xRmAV5Bu0gz8gz8ow8a0O7PGqPH3lGngEsRZNn+8Iw98Vg9oVh5kVih1cM9Pc3FZBn0A7yjDwjz8izNrTLo/b4kWfkGcBSNHk2n6rq2bO3TLz4Mn+fxXyqavv2Srn2+pv8fU0F5Bm0gzwjz8gz8qwN7fKoPX7kGXkGsBRNns1ybXfW2TJn9rsy8/UZ8tM7f+Xvayogz6Ad5Bl5Rp6RZ21ol0ft8SPPyDOApWjynG/m2Szdtt99bmogz6Ad5Bl5Rp6RZ21ol0ft8SPPyDOApWjybJ95Hnrc8TJ6zFh/v5115plngKYJ8ow8I8/Isza0y6P2+JFn5BnAUlB5dt+sHQfLtgGaHsgz8ow8I8/a0C6P2uNHnpFnAEtB5bmxsbPYlrBnrN3fNHTGm2XboB3kGXlGnpFnbWiXR+3xI8/IM4Clycqzu/x708YN8sD99+QItF06bn/jbtcH5Bm0gzwjz8gz8qwN7fKoPX7kGXkGsBRVnuOWcTdk2fZDf7tXyss75LyQzP0EVpLfpAV5Bu0gz8gz8ow8a0O7PGqPH3lGngEsRZNn87btsrLyektqfXDFOOxzWQ39TBbyDNpBnpFn5Bl51oZ2edQeP/KMPANYiia2e2cyAAAgAElEQVTPYeJaTOySbHtOu4zbXaJtf3fDjbdIl67d/P1JQZ5BO8gz8ow8I8/a0C6P2uNHnpFnAEvR5NnMPFcccWTOZ6qKgZVkw4ABFf4S7ajnm5FngIaBPCPPyDPyrA3t8qg9fuQZeQawFE2eGyqp9cEs2167drXcetsdyDNAkUCekWfkGXnWhnZ51B4/8ow8A1iKJs/BGeEo6vvccRTBN2737z8g1bLtysotsnVL/ICoZasy2bdvl+yr2ePvA9BChwM7y5LNbeX6+1ZqCdmnvLRE3vt1hfwJeUaekWe/XWhBuzxqj9/K87X3Lpe5y6q1VHsfU/7jBu6WHTsq/X0Amjikb4UfbtHkeX+8MMwQfNY67LnrqBeG7dxZ5f9/PrZurZTS0tZSWlrq7wPQQqtWreWDVXuQZ8XyxM0D3TcPrrtvhbz/JfKsDeQ5K8+a6/+lJ7STmpq92qo+QIZ27cr8nCiaPIeJayExct6zZ++cz1C5zznzqSqAwsOybd3yhDzrLn/N8nDNqM7Er/TmCcu2WbYNYCmaPBf7hWEzpk+TD+bPzVmWbYS9e/ce/qeq7Cyz/Y27XR942zZoB3nWLU/Is+7y1ypP2mdetcePPCPPAJaiyXPUp6IKiZVhS/Bt2xb3Nw1ND/IM2kGedcsT8qy7/JFnlq1rXLaPPCPPAJaiybOZBY7Dfe64KYA8g3aQZ93yhDzrLn/kGXlGnvU+8w8ARZTn5gryDNpBnnXLE/Ksu/yRZ+QZeUaeATSDPKcEeQbtIM+65Ql51l3+yDPyjDwjzwCaKZo8s2wboHmCPOuWJ+RZd/kjz8gz8ow8A2imaPIcRdR3lpsKzDyDdpBn3fKEPOsuf+QZeUaekWcAzTS6PBumTH5Ctm+v9D8p1ZRAnkE7yLNueUKedZc/8ow8I8/IM4Bm9os8N+XZZ+QZtIM865Yn5Fl3+SPPyDPyjDwDaGa/yPOM6dPkg/lzm+TSbeQZtIM865Yn5Fl3+SPPyDPyjDwDaGa/yLN5mdiAARUy8eLLmlzeI8+gHeRZtzwhz7rLH3lGnpFn5BlAM0WT53xv227fvr3cetsd/nZTAnkG7SDPuuUJedZd/sgz8ow8I88AmimaPDdXkGfQDvKsW56QZ93ljzwjz8gz8gygmYLKc77Z5jCa4ueqkGfQDvKsW56QZ93ljzwjz8gz8gygmYLKcxIe+tu9sn79Ohl63PEyesxYf39TAXkG7SDPuuUJedZd/sgz8ow8I88AmmlUebYz0xMmTpLDKwY2yXxHnkE7yLNueUKedZc/8ow8I8/IM4BmGkWeP1+yWKZOeSqTz01xqXYQ5Bm0gzzrlifkWXf5I8/IM/KMPANopujybL/p3L17D7n2+puafF4jz6Ad5Fm3PCHPussfeUaekWfkGUAzRZXnpv58cxjIM2gHedYtT8iz7vJHnpFn5Bl5BtBM0eS5OTzfHAbyDNpBnnXLE/Ksu/yRZ+QZeUaeATRTcHluTs83h4E8g3aQZ93yhDzrLn/kGXlGnpFnAM0UVJ6b2/PNYSDPoB3kWbc8Ic+6yx95Rp6RZ+QZQDMFlWe7VDspTfHN28gzaAd51i1PyLPu8keekWfkGXkG0ExB5VkDyDNoB3nWLU/Is+7yR56RZ+QZeQbQDPKcEuQZtIM865Yn5Fl3+SPPyDPyjDwDaAZ5TgnyDNpBnnXLE/Ksu/yRZ+QZeUaeATSDPKcEeQbtIM+65Ql51l3+yDPyjDwjzwCaQZ5TgjyDdpBn3fKEPOsuf+QZeUaekWcAzSDPKUGeQTvIs255Qp51lz/yjDwjz8gzgGaQ55Qgz6Ad5Fm3PCHPussfeUaekWfkGUAzyHNKkGfQDvKsW56QZ93ljzwjz8gz8gygGeQ5JcgzaAd51i1PyLPu8keekWfkGXkG0AzynBLkGbSDPOuWJ+RZd/kjz8gz8ow8A2gGeU4J8gzaQZ51yxPyrLv8kWfkGXlGngE0gzynBHkGw5YdNXL3Kxvki693ybffNu88adOqhRzfr618/5QuUtLiAORZuTwRP/KsUZ5+Nq67XDOqMzcPlN48+MX4HnLlyE7qyx8ABHlOC/IMNfu+lZP+n89l+zc1qjLjjKPK5K6r+yDPyuWJ+JFn5FnvzCPyrHvlAQA0cXmeMvkJWbp0iV+OAwZUyMSLL/O3DXNmvyszX5/hb0+YOEkOrxjob6cFeYZPV38jl/z3MnUZYWadP/5fA5Fn5fJE/Mgz8ow8a4OZ5+zKCwBowvJsxfmnd/7KL8ff/fY3OQL9+ZLFMnXKU74wu9v1AXkG7c/8ao8fedQtj9rLX+vMI8u2dS9bR56RZwBLk33m2YjyaaePlmHDR/jB2FlmK9QP/e1eKS/vkDMbbaR7+/ZKufb6m/x9aUCeQbs8ao9fuzwRv+6bB8iz7mW7WssfeUaeASxNVp7DsPJ8w423SJeu3RIJdlqQZ9Auj9rjRx51y6P28tcqT8w8M/PMC8NYtg1gaFbyHFzKvWnjBnng/nvqLNG2S7etYKcFeQbt8qg9fu3yRPy6bx4gz8w8a3zmnZlnZp4BLM1Gnq0sDz3ueBk9Zmzk883IMzQU7fKoPX7kUbc8ai9/5Bl5Rp71vjAOAJqRPN991x8y5XnrbXdk/os8Q7HQLo/a49cuT8Sv++YB8ow8I8/IM4BmmsXMsxHnHTt25DzHnHbZdmXlFtm6ZYO/HUXLVmWyb98u2Vezx98Heiht216WV3WU6+9bqSdoj/LSEnnv1xXIs3J5In7kWaM88cwzzzybZ56vvXe5zF1Wre76b+r/uIG7ZceOSnWxAxgO6VvhZ0STl2fzUjBD2AvA0rwwbOfOKv//87F1a6WUlraW0tJSfx/ooaSkRD5avU+pPLeQ9359BPKsXJ6IH3lGnvXOPGpdecAzz93l0hPaSU3NXj0DPoAA7dqV+f/fpOXZyHH79u39pdoufKoKioH2Zcva40cedcuj9vLXKk/MPDPzzNu2eds2gKHJyrMR4/Xr19WZQQ5iZ5nt0m13uz7wtm3QLo/a49cuT8Sv++YB8swzzxpXHjDzzNu2ASxNUp7tc8tRBOXYCrOlIeJsQJ5Buzxqjx951C2P2ssfeUaekWe9y/YNNftEvtq8W6r37GvWA8KSAw6QHh1bZt73AhCkScrz/gR5Bu3yqD1+7fJE/LpvHiDPyDPyrFeeF6yqliv+vFz2NW9vzuHyEzvJLy/o4W8DIM8pQZ5Buzxqjx951C2P2ssfeUaekWe98nzu77+QlZt2qxsIvvzTAXJwp1bq4oZwkOeUIM+gXR61x69dnohf980D5Bl5Rp71yvOgny9SOQh85rZ+MrAXX9mBLMhzSpBn0C6P2uNHHnXLo/byR56RZ+RZnzz//LzuctVJnZFnAOQ5PcgzaJdH7fFrlyfi133zAHlGnpFnffL8y/N7yOUjOiHPAMhzepBn0C6P2uNHHnXLo/byR56RZ+QZedYGy7YhCMu2U4I8g3Z51B6/dnkift03D5Bn5Bl5Rp61gTxDEOQ5JcgzaJdH7fEjj7rlUXv5I8/IM/KMPGsDeYYgyHNKkGfQLo/a49cuT8Sv++YB8ow8I8/IszaQZwiCPKcEeQbt8qg9fuRRtzxqL3/kGXlGnpFnbSDPEAR5TgnyDNrlUXv82uWJ+HXfPECekWfkGXnWBvIMQZDnlCDPoF0etcePPOqWR+3ljzwjz8gz8qwN5BmCIM8pQZ5Buzxqj1+7PBG/7psHyDPyjDwjz9pAniEI8pwS5Bm0y6P2+JFH3fKovfyRZ+QZeUaetYE8QxDkOSXIM2iXR+3xa5cn4td98wB5Rp6RZ+RZG8gzBEGeU4I8g3Z51B4/8qhbHrWXP/KMPCPPyLM2kGcIgjynBHkG7fKoPX7t8kT8um8eIM/IM/KMPGsDeYYgyHNKkGfQLo/a40cedcuj9vJHnpFn5Bl51gbyDEGQ55Qgz6BdHrXHr12eiF/3zQPkGXlGnpFnbSDPEAR5TgnyDNrlUXv8yKNuedRe/sgz8ow8I8/aQJ4hCPKcEuQZtMuj9vi1yxPx6755gDwjz8gz8qwN5BmCIM8pQZ5Buzxqjx951C2P2ssfeUaekWfkWRvIMwRBnlOCPIN2edQev3Z5In7dNw+QZ+QZeUaetYE8QxDkOSXIM2iXR+3xI4+65VF7+SPPyDPyjDxrA3mGIMhzSpBn0C6P2uPXLk/Er/vmAfKMPCPPyLM2kGcIgjynBHkG7fKoPX7kUbc8ai9/5Bl5Rp6RZ20gzxAEeU4J8gza5VF7/Nrlifh13zxAnpFn5Bl51gbyDEGQ55Qgz6BdHrXHjzzqlkft5Y88I8/IM/KsDeQZgiDPKUGeQbs8ao9fuzwRv+6bB8gz8ow8I8/aQJ4hCPKcEuQZtMuj9viRR93yqL38kWfkGXlGnrWBPEMQ5DklyDNol0ft8WuXJ+LXffMAeUaekWfkWRvIMwRBnlOCPIN2edQeP/KoWx61lz/yjDwjz8izNpBnCII8pwR5Bu3yqD1+7fJE/LpvHiDPyDPyjDxrA3mGIM1Gnn/329/IhImT5PCKgX5whjmz35WZr8/wt8N+kwbkGbTLo/b4kUfd8qi9/JFn5Bl5Rp61gTxDkGYhz3ff9QfZsWNHHTH+fMlimTrlKX+/u10fkGfQLo/a49cuT8Sv++YB8ow8I8/IszaQZwjSpOV508YN8sD99/jBuFL80N/ulfLyDjLx4sv8fVMmPyHbt1fKtdff5O9LA/IM2uVRe/zIo2551F7+yDPyjDwjz9pAniFIk5Zns1S7e/ceMvKkU0JnlM3fTzt9tAwbPsLfZ5dx//TOX/n70oA8g3Z51B6/dnkift03D5Bn5Bl5Rp61gTxDkCYtz5aw5dh2VtoVavvbG268Rbp07ebvTwryDNrlUXv8yKNuedRe/sgz8ow8I8/aQJ4hSLOV5zChNiDP0FC0y6P2+LXLE/HrvnmAPCPPyDPyrA3kGYIgzylh5hm0y6P2+JFH3fKovfyRZ+QZeUaetYE8Q5BmK89pl21XVm6RrVs2+NtRtGxVJvv27ZJ9NXv8faCH0rbtZXlVR7n+vpV6gvYoLy2R935dgTwjj3L3K/F9ZXPjzKPK5b+uPhh5Rh5VyuPPxnWXa0Z1Vnvz5Bfje8iVIzvJtfcul7nLqptb9xbLL8/vIZeP6CSDfr7I36cJI89dW22WnTurNIUNAQ7pW+H/f7OVZ0OaF4YlbRBbt1ZKaWlrKS0t9feBHkpKSuSj1fuUynMLee/XRyDPyDPyrPjmAfKMPDPzzMyzNow89+siUlOzV1vo4NGuXZmfF81anvlUFRQD7cuWtcePPCPPyLM+edA+86o9fjvzrPXmETPP/WRgLybNIEuzlmc7y2yXbrvb9YFnnkG7PGqPH3lGnpFn5FkbyDPyrH3ZNvIMlmYtzwYrzJaGiLMBeQbt8qg9fuQZeUaekWdtIM/IM/LMzDNkaRby3Jggz6BdHrXHjzwjz8gz8qwN5Bl5Rp6RZ8iCPKcEeQbt8qg9fuQZeUaekWdtIM/IM/KMPEMW5DklyDNol0ft8SPPyDPyjDxrA3lGnpFn5BmyIM8pQZ5Buzxqjx95Rp6RZ+RZG8gz8ow8I8+QBXlOCfIM2uVRe/zIM/KMPCPP2kCekWfkGXmGLMhzSpBn0C6P2uNHnpFn5Bl51gbyjDwjz8gzZEGeU4I8g3Z51B4/8ow8I8/IszaQZ+QZeUaeIQvynBLkGbTLo/b4kWfkGXlGnrWBPCPPyDPyDFmQ55Qgz6BdHrXHjzwjz8gz8qwN5Bl5Rp6RZ8iCPKcEeQbt8qg9fuQZeUaekWdtIM/IM/Kclecl63bJe0t3yPZvapp1N1DauoUcc3Bb+V6/dlJyQLMONTXIc0qQZ9Auj9rjR56RZ+QZedYG8ow8I8+l8vDbm+X//GO9quY/+JC28vdbDhX8uRbkOSXIM2iXR+3xI8/IM/KMPGsDeUaekedSGfU/l8iWHc17xjmM5//HYdL/oDb+tnaQ55Qgz6BdHrXHjzwjz8gz8qwN5Bl5Rp5LZdDPF2lr+hmeua2fDOSZbx/kOSXIM2iXR+3xI8/IM/KMPGsDeUaeNcvzs7cfJof3aIM8QwbkOSXIM2iXR+3xI8/IM/KMPGsDeUaekWfkGbIgzylBnkG7PGqPH3lGnpFn5FkbyDPyjDwjz5AFeU4J8gza5VF7/Mgz8ow8I8/aQJ6RZ+QZeYYsyHNKkGfQLo/a40eekWfkGXnWBvKMPCPPyDNkQZ5TgjyDdnnUHj/yjDwjz8izNpBn5Bl5Rp4hC/KcEuQZtMuj9viRZ+QZeUaetYE8I8/IM/IMWZDnlCDPoF0etcePPCPPyDPyrA3kGXlGnpFnyII8pwR5Bu3yqD1+5Bl5Rp6RZ20gz8gz8ow8QxbkOSXIM2iXR+3xI8/IM/KMPGsDeUaekWfkGbIgzylBnrN8sKJa/u9n1siyDbu9Pc2bow8ulT9d20e6lLVUL4/IM/KoWR613zy57r4V8j7y3LwveCEgz8gz8ow8QxbkOSXIs8iuvd/KCb/+TGr2fevniwYO6dJa/vmT/urlEXlGnpHnDRq6vBzOPKpc/uvqg5Fnbh6ovHnyC+QZeUae/euBdpDnlCDPIvOX75Sr/7LCzxNNLPzfR6qXR+QZeUaekWdtaJ951R4/8ow8I8/IswV5TgnyLOrlSbs8ao9f+7Jd4td984SZV50zr8gzy7ZZts2ybciCPKcEeUaetcuj9viRR93yqL38kWfkWeMz78w8M/PMzDMzzxbkOSXIM/KsXR61x69dnohf980D5Bl5Rp71vTDul8gz8ow8+yDPKUGekWft8qg9fuRRtzxqL3/kGXlGnpFnbTx7O/KMPNeCPKcEeUaetcuj9vi1yxPx6755gDwjz8gz8qwN5Lkf8hwAeU4J8ow8a5dH7fEjj7rlUXv5I8/IM/KMPGsDeUaegyDPKUGekWft8qg9fu3yRPy6bx4gz8gz8ow8awN5Rp6DIM8pQZ6RZ+3yqD1+5FG3PGovf+QZeUaekWdtIM/Ic5BmL89zZr8rM1+f4Qc8YeIkObxioL+dFuQZedYuj9rj1y5PxK/75gHyjDwjz8izNpBn5DlIs5bnz5cslqlTnvKF2d2uD8gz8qxdHrXHjzzqlkft5Y88I8/IM/KsDeQZeQ7SrOX5ob/dK+XlHWTixZf5AU+Z/IRs314p115/k78vDVaeN39TIpXVNf5+DbRr3UIO6dJavTxpl0ft8WuXJ+LXffMAeUaekWfkWRvIc1ae123bK1t37lVV/KWtWsihXVvnxNys5fl3v/2NnHb6aBk2fIQfsF3G/dM7f+XvS4OR5+7du8uxv1zi79PEq3ceLis37ZLr71upKewM5aUl8t6vK9TLI/KsW56QZ93ljzwjz8gz8qwN5Dkrz4N+vkhb0Wf4x7/2l37dagW62crzpo0b5IH776mzRNsu3b7hxlukS9du/v6kGHnu1auX2gr0z5/0l3Xb9iDP3Dzw24QW7M0T5FG3PGovf+QZeUaekWdtaJfnKf/ST47oqVeen3GWrTdbeY56vhl5bhjIMzPPzDwjj3e/ssHvE7Rw5lHl8l9XH4w8I48q5fFn47rLNaM6q7158ovxPeTKkZ3Uxv/L83vI5SM6qZ040i7Pz91+mAzo0UZt+SPPBZh57tatm9z7xlZ/nyYuP7Gz7KnZJy9/sl1T2D7XnNRZVm/ZI8/O01f+bVq2kBtP66I+fjPrYm4gaKNftzYydnAH9fF/tLJaPlpVra34pUeHljLmmA7y7LxtsnrLbnXxj6ook8GHtCV+yl91/X/47c3q2r7h7KPLpfuBrVTeODZcNryTdClvqTb+S4d3kq7lLf2632xnntMu266s3CJbt8TPpmzavEP27dst+2r2+PsAAAAAAACg+XHCsFF+UM1Wng1pXhi2c2eV///52L17r1RX75A2bdr4+wAAAAAAAKD50blzVz+oZi3PxfhUFQAAAAAAAOijWcuznWW2S7fdbQAAAAAAAIAkNGt5NlhhtiDOAAAAAAAAkJZmL88AAAAAAAAADQV5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeW4E7r7rD7Jjxw7/TKedPlqGDR/hb3++ZLFMnfKUv21xfxfHlMlPyNKlS/ztAQMqZOLFl/nbhhnTp8kH8+f62zfceIt06drN3y4GbrrCzun+5qd3/sr//6TMmf2uzHx9hr8dl38P/e3ezH+vvf4mb09xcGNz4y9U+SeJf3+Uf5Df/fY3MvS442X0mLH+PkOwjXTv3qPBZWLjzFePGqv8g4TF75aJxa0naYiKzexfv35d5v/bt28vt952h/eX4pC0bhei/E3euoT1gZawsig0SeIvVPknib+xy989p8Ftk5s2bpAH7r/H365vmbj5OGHiJDm8YqC/HcSWS77fFIq4+N2/G+rTNpPEH6wjbt0oNGFxWYJtvKHl78bt4ua3oTHKP6w9WoIxhv0uTdmkib8xy9/g9n9hcbnjlrB6m4RgbHHtx+ZZWN0oJEnib2j5W+Lid9PiXoP3F0muSYUYHxQa5LnImEIvKyv3C9tW4GDFNZ3H+3PeCa00SbGC5naUwUZoOwzbOTXGBcRNl+0ogwNDtyNzt5Ngj2tjsxfkqA7C/r7YDTFJ/IUo/yTx74/yD2Lzwh0cmc7TYMvB3U5LcDAWVYcaq/yDRMVv9hvSXiyjiIrNXqQa0s7SkqRuu+XtbifBlnlS4Ywqi0KTJP5ClH+S+PdH+bvXP7c/NJjrlCsTacvFPa7bH7rYwVjU3wtFkvjNb04YNjL0OpUU97hh8Zt8DfYJ9WlnDcX2OcF66pa3u10fwsZZQRqr/F1MnldVbff7gyTttj6Exd/Y5W9jc8s2OCZ1x6DudlLcdubmc5Ak44NCkCT+QpV/XPw2X920NLSdNZQk1yS3n3K39xfIcxGxFdZtGOZCt317pV/4hRg8mYbgXijsBdRWxLDGYirrmtVfFa0ihqXLNPSKI47MacRxv4nDNKjy8g45eejmcxBzToMrGIUmSWyFKP8k8e+P8rfYtmAI1sGwNmIvKGkvoBbbIRuiLo6NVf6WqPgNpj40dPAcJCy2qEGJyatevQ9O3M7SEle3C1X+SSTVkq8sCk1c/IZClH9c/Puj/N3rjyXYJ5rrz5LPFuWkO+rfRRFVX8L6RIMdoBncf1NIouIIxl+IwXOS+MMGpQaTFvffFQubzmCbK0T5h+HKRJDGKn8XG1cwv+PabX1x498f5R9Wtm46wtqoO26JI+waEtXfGZKMDwpBkvgLUf5J4jcxG4J5an9TzDzIh5tGS3BMEhZbVH/X2CDP+wHTOaxdu9pvMIUYPIVhO2tT8TZv3hRaUfdHAwrKY1jjMKTtQMOIOobdb3H/XmyC8dvtYpR/MP6ojqqxyt/GbC4ccYMng5tHSbF13pwjbLBo2B/lHxV/IQbPQaJicy/aFrO/mDfP4up2ocrfxG1wRSmMqLIoBnHxF6r84+LfH+UfNjB2CftN2sFRVB0KIyhwpvyTnqM+hMXmUojBc5L4wwbPhuBAtdiYOhoc9xjC8iht+bsExz1um2rM8ncxfUHPnr1zYo1rt/UhLP79Uf5h9dLth4I3kiw2/e61KoqwMWTUeCfJ+KBQJIm/EOWfJH6Tz2HXusa8eebi5oXF7LdjkrA8NESND8L6k2KBPO8HTMEH7wqaCmzW+gefi3YbfX0wDdMu5XIbkyWs4RUT22Ds+aI6yqhGkxQbl9sxB+P9xwtTM/vcAUUxceM3FKP83fj3Z/kHy9LtxE0dDbvBUd9O0F6Mt23bEtox74/yzxe/TY9b/m66k5AvNlvv3OM2tJ3FEVe3C1X+5vdmmVrwPGGDhXxlUQzi4i9U+cfFvz/K3w5wDKbuWYKxRQ2CbDuOuukQxNahkSedkslLS1gfauvVMccOyfw27DeFIkn8tj4Gyy3taqgk8Zu4De5x07az+mKl1S3TQpS/izmmK6mWxiz/IGFCa4hrt/UhLP79Uf7BGxU2HlOudtly1E2S4HUs6ZjUxJxv2bLF1quo8UEhiYvfUKjyj4vfnDfsuA1pZw0lyTUp7fggan8xQJ4bGduJ2g7DdhTBBuX+pj5ENVy3odgKnKajqg82JkMwDUkaUBps3IZgnlqCF+uoC0oxiIq/0OWfL/79Uf7uBdLtxKPKoD6dYLCjjapXjV3+cfHbdAbrhInDfS4yCfliixqQmN+FDTIKQZK67abTkrb8Tb4aAbVxhPV/cWVRaJLEX6jyj4t/f5S/SZPBbe/BZ9yiysDsd69VUdhjBqXT5muwD7V5b85t8yP490KTJH67HWyX7kA4jiTxR11PTRrd60QxiKrThSj/IG77CtLY5R8kqkxNnPnabVqi4t+f5W/bgSFs7OOmNaqvisO2A0NYnU4yPigGUfEbCln++eI3f3Ovpzaf3TQ1FlHlbNJqxyTm/w1uuwmLxxC1vxggz42IbRhuxQ4jqtIkxXTWhuDF0l7AbGW16TG4FbiYmLTZO6NRnVhUZ58GE29wmZh7zIbmcX0Jxh9FIdLmxr8/yt/tzNzBUlSc7r+Lw+2Iw+rV/ih/Nw43/iiS/s6SJDa3T7ADreDFuzEIpi0snQY33+qDWwfcY6bN40IRFXOQQqTNjb+xy9/EEDaLGowtKk6zP+mgzuRnUEgtbj4Hjxk1cC8kSeIPI23aksQfNvaw14Mk45GGYmIOO09UXqQp/yAm5qibgY1d/pa0kuK22zRExb8/yj9M5IN9UFQ9d6/lcYQJpzvWcY/ZkDxOSlz8UaRNW5L4bVqCddCkxcx4J62XxcDND3dM4vbhFrPfXsttHGGE9b+FAnluJGwFT1qYdjBsZpJMQ4xKuxcAACAASURBVMqHW/ltZQprfLZRGUwFHXP2uFQdVSGwDcSc84svlmb+301rQ+K32Dw3f+/ff0Dm/4NxRjXMYhOMPyrPCx2//Xtjlr+J032ezx0smfTkW5Zj/mbvpkZh8vGJxx/OebbUvQDZvGjM8k8SfxRp4jcXEJOPSWILXmjMYLa8Q4cG36RKi63b5pyFKv+wdhQcMJl+pr5lUWiC8UdR6Pjt3xuz/KPy18ZmBz75lu2afjIf5hpmZvQMbh1y65nBylvUwL2QJIk/ikLHb7B9oMUcf9GnC2LT0lDy5XUhyj9Jm94f5W9xr0Vx2Pw686xz5NVXXvL3h+HekIiK39DY5W/K1p0kCBuTufUibfwG91l6Q/D85v/zjQ+KQVz8YWM2QzHiN9hxp8VcF+LS0hiYdEaNSeLGB26/FbW/GCDPjYBtDEnF2eBe+JJiOk9D0k6hvudpCDY/TOO1LzJzB4BRjSYt9iJsn3GJwu3Ai0kw/rBBr6FQ5WLjj+ocC3WeMExHlm/gb+po1PlNhxo2qArD5mcUZjBhaOzyTxJ/FGkuAnYgEEW+up3mPIUiWOaFKP8ogu3MPANe37IoNFExBylEuSTpZwpxnijMscNeRhU8Z9j57QAzX70NYvIz7KV3wXy218Uw0lyX05Ak/iji+u0gSeKPIs156otJR5SohOVF2vK32Poe9u/2R/lbTIwGt3yiSNJuw8gXfxTFLH9z7DCRD54z7PxW8sLqSxhR+Wvrln2/QRRhaSwESeIPI235x8Uf1c+kPU9jEUx3VB8WNT6Ii7mQIM9FxlZQ9w6hJaqjqE8lMI3SvRMbJKwx1+c8SYm6y+ZeTMM6k6jGEYV7l80QdzGJ6nQKRZL4C1X+SeJv7PIPw01DWAde38FTELeOhVHs8g/DjT/qJlFYm0iDG5tbFywNPU8+ktTtQpR/1O+jLrwWtywKTZL4C1H+SeLfH+Vvzh8mdcHYwsooKt+isLG5v8/Xh0blRyFJEn/YdS6sTeQjSfxh/WHa89QXty8KUojyt4TFGEVjlL8lqp9J0m7TkC/+sL8Vu/zDxiRuzGFtNKpPjML8Pmrm1W1blrD8KDRx8Xfu3KUg5Z8k/rA2mPY8hSaqDQb7x7A66tahIGH1qVggz0XGVIS4O9vub2zDTtOpmUpjZlbydQamkQVf2lGf86TFTZdtDK5ABNPlbifBxhJsUG6+uoR1KIUmSfxuOutTLknid/O1PudpKCZN7kDCdPLBl6m42/XBxpavDjVG+bu48YfVB5OusOfW0hAWm5uvhThPHG4dDKtzbrrc7SREtbN8AuqWRTGIi79Q5Z8kfjdf63OetLh57J7TDoTsb9ztpJjjGqLy2cXmT9gArJDExR/Vb0fdbI8iLv6wfK3PeeqDqXeuRFjcdLnbaYiSiDAaq/xtPFH9UJJ2m5R88Yfla7HL394Ecfsgg02j/Y2t/+52EmxswVjsWCeq/ScZHzSUJPEXovyTxO/ma33OUwySXJPc37jb+wvkuYjYBhpFsOGaChF86D1No7YNIYpgR2QblSXNeeqLe86wBuv+pj7psh2EJe7C4A44ioUbW1j8DSl/S5L43bTU5zwNwR1MWoLx57vhkZQkF8fGKv8gYfHbi5+lEPFHxVbofE5CkrpdiHS5dTtuABZWFsUgLv5ClX+S+AuRz2kJnjNsZZQbf33LxI0/auBsaCx5MsTF7/bbxYq/UPmclrh2Vqh0RfV5YTRW+Sc5j1tu+X6bj7j4C5XPaXDHpmF9jlv/6xu/qWdB3H42SJLxQSFIEn+hyj8u/kLlc6FJck1K8pvGBnkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiAF5BgAAUMyc2e/KzNdnSPv27eXW2+5QnBMAAAD5QZ4BAAAU89Df7s1Ev379OpkwcZIcXjFQcW4AAABEgzwDAAAoZdPGDfLA/fdkpHn6yy9Kz569ZeLFlynNDQAAgPwgzwAAAEqZMX2afDB/rvz0zl/l/L+LmZ02M9OG7t17SHl5B9m+vVKuvf4m7xe5vzHccOMt0qVrN38bAACgqYM8AwAAKOXuu/7gzzbbWejTTh8tw4aP8HPESHFV1Xb/eegpk5+QpUuXZCTayrP7G/scNQINAADNCeQZAABAIZ8vWSxTpzyV85yzff7ZSnFwWXfwWejf/fY3vjyHHcdgjmVmqFkGDgAAzQXkGQAAQCFmBnnt2tU5b9h2Z4zttruUOyjZZrn3ks8W1XlTd9R+AACApgryDAAAoBAzexzF0OOOl9FjxkY+B23E2z7zbJdxR+H+WwAAgKYK8gwAAKAMd4Y5SPD55aiZZ1ee3RlsAACA5gjyDAAAoAz32eYgVpjNM8ydO3cJfebZvGisrKw88++jRBypBgCA5gbyDAAAoAj7EjC7NDsMs6R7wICKzMu+3Ddp22XawbdtG5k22N/Yl4i5b+4GAABoyiDPAAAAirDPMbszxUGsINvfGIEOfufZEpy5Dv7G4M5WAwAANHWQZwAAAEiFEWU+QwUAANpAngEAACCUsOXXUc84AwAANHeQZwAAAIjEynIQxBkAADSCPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPAMAAAAAAADEgDwDAAAAAAAAxIA8AwAAAAAAAMSAPMN3l1X/kHv+Pl/2Drpcbht/+Hc3ndCM2C4fPv4nmb6mh5x+w5VyQseWzSg2AFBPzUp5+d4HZcEBx8tlPxgrB5eozxEAgFQ0QJ53S9W65fLlqi2yu3Un6VtxmHRry0AzijXT/yiPzt8mfc/+lVw61N9dWDYtkblfbpGOhw2XAV38vU2W6ncfkLveWCv9zv2lXDK4yYbReKx7TR5+cr7IkCvlmlN7Fuy8qevuJ0/LXa+ukEPO/IlccLS/t0lQ/cEj8ueXV0jXU2+Xq0eUN4k0a2DT0tmybEsn6XdChXxnuraalfLm35+W99fskBpTCAceL1fdcqwsvOev8sG2fjLmzqtliKyVNx/8u3wkx8mk686Q7t/JwtopqxcskLXSSwYd00fa7qc0Vn/1kSxcK9Lz6MHSO28iAmMPaS8HVfSX3ge2leI6oJdH3/g7PNLUyb1Sva1SvtnXQko7dJS2YQneXSUrly6Ur3eItO8+SPofUiat/T8G2F0lW3bsFmlVJp3KQn+Rxf6uRVvpEMijmi+myp+fXiAlQ66TH5xzSLK888YXUZT2PEaOPridv90gCnkNaWbjouIyT5787YuyItOXjZVe/v7GIXkfUMsnz/5eXl/RV06//RJpaFVRSaL2kaDvUkb95Hn7Annukefls8rMkCFLi7bSY/ilcuWpCTtiZYQJSMEHhB88Ir97eVlyyZGNsvT9L2Rrp/5y/ICu/t5EVK+STz5ZI1LIC6bDx0/+T3lpWVc58Yc3yymd/N0QxZpp8ueH54oc9325eczB/u6GElZ385K6Hkq9LpqF50uZdtej8knL/TNwKCbfjfytPx8+/huZvsIK6XeDbLvYLh2HTJJLhnf1BGWTvJYjz1/JDLMt3+U6VY80FqH/z+anyNBrbpfRoYnYK9s+flaenLFYtu7Z5+81lLQ7WL53/lVy2qF5RDKMxHF8IE//7gVZlntaEUlWJ6uWPCdPvbBANtp0t2glHSvOkysuPEbKsnukauFkeXTapxIcVpV0OErOufpiGWTv49Wsl/eeelTeXuHdsPFiP2HCNXJKH3fy4it59c8PyrytraTv2T+SS4cGbwbulA8f/6NMX9VdTrvt+zIsSZ/r9etRdCjkdace15BICnmsZkT4+HP/ynN8H1CX/XZtSNx3fMeJaR9J+q4mSwPKsB7yvFPmPPL/yczVraTXyVfIRSf2kdbbP5WXnpgiC7e2laMvu0PGHur/GDxqqrdK5Tf7pFX7zmJvFBe80cc0grp4HWXfcfLTy7/n701EkUStlpXy8t0Pykd7j5GLb58gh/n7IZIilUlY3c1L6nqYZODcCCx6Sv7jucXS9dSfyNUj0nWk33W+E/nbAAreVxaA8DTZO/StpX0nM2tYDzFtdOqRxiL0Nfnr6F756pW/yJNzN8m3ZYfI8WeMleFHHCRta6pk5YcvyfS3P5XNe9pKv9E3yyU5khhD0jjWvSz3PjhbaoZcJ7ecc4i/OxEbX5O//nWWbO5wjIy9ZJwc1XGnfDbtEXlh4TbpPOKH8v1Tu4mseVnufXS2bG11sIy6/CoZ2UNk3duPyhNvfSV7Ow6XK24+W3rJXlk05Q/ywhLxx14lG96Upx6fKWtkoIz/l0lypD9zsVe+mn6PPDF/i7SsuEhumzio7qTGF1PlrqcXSPsR/5d8/9TO/u5IvH69oJIcRT2uIZEU8ljNiPD+a7dUbamSPc5KhcYifx8QTngcjUDSvuO7Tr72kaTvaso0oAzrIc+ecJUfJ1fcep7Y09V88ZpMnbdOOhx5now5poO31+A1Rqk73R8+G+LMhtZUy7bKailp31na1nwty5csky3tnZnSiKVJGXavkfefmypvL98ku2taSKuyXnL0WRPljIEd4zuG0OUM+Ze47a7aLDv21I01dxlSNk8+fvG/ZdZXfWTUDy+QI4P5kzjNTkdXpxFsl8+nPy0zFqyRqj37pEWrMulxzFi5cMxAKcvk2XyZ9peZsvrg0+QH447Oyb+qJdPk2ekfybqqPbLP3GnqM0rGTjo583xURqZWzpQnpn4scvQlctlJ3QPLx/bKtsXT5YVXvH9b0kY6H3qqnHfBidLDF6886bI/2fKa/PUvs2Rzv/Hyk5wWbQenEi1z+epDEK9u7QtZ+lbz9Rx59tnXZfnmXfJtaX859bJzZUCb7N8y5y3JVy93y7o5z8g/3v5SNu+q8eI7R8afeZQc6CUmePwaKZHWnQ+Tky+8RL53UHb2IO7voYR1BAnqUmysS9wldDHlV6ce7pUNc5+W597K5oeUtJduR42RS8aZO5fZ8lz11sPy7CcigyZcIyMPqlu2VuDDlilm2lyNKesSqV65RBavr8n2KXsXy4yp0+STdVWyZ58X+5hLZHRF+OB60ZT/LS8sOUhOuf0GOdFt2PnSkKif8OptSZl0alsjG5YtlhVb2mfu+pdHpb+tSM3WT+W151/yYsjWg5POv0hOqG1MtYTW52T5G4l3TCntIAfax3K89hV2jFTpDTlONo/N6XL7z5wBUliaLLH1PbocOiZuc/n6b+/4YvueEDGNTWMQtx55hNY5S/wAOPeGWEgatzttp+MhcuK4K2REn5Yx/X+KOuDU17wDZ28Qt7FVhYy79TIZ5B5q/Svy0EPvyMZWrkQawscgcXHkUKdPS8729x6WB2dvlsPO+bGMO8Lu/Vxe/OPjsrBslPzghjNkx0v/KY99WC0Dxv+bTBxk69teWTj53+XFpW1l8JU/lrP7LJF/3vO8LC0fLldddbLYxVjZx5u+lsMv+LlMODK7r2bVNHng8bmy1YzTbjov4rnm3DTELu7y8iC/PG+RL+cvkc01raXbwKHS13a13gzPNyVdZMBxA6SjtzuyT3XyO9FY0SduXJSkjsZc4yKJb3tJxye5bTS7b+uX78vSTS1z89bg5e/uLhVy3GG2JKPGSvn6r/yPmUSOb3Py6wDpfNwlctEJXpnkizO2D4gfT9aV5/h/kyS91fUeAxe+fuUbj7uE1Ztc4tuHJUnfFew3ktXP8jzjwSBR9deQb0xZl7B6G1eGcdRDnr2ljdWdZPCkH8rZkcukQpZYlbSXXsdPlEmn98s8x1O3oRic2VBPCNr27S/bVn2RyUixf6vZKgteeEimL97mL2Fq0aqTHH7OdXKBWedUs1Jm3PewfFDZXvqdNE5O7lMl81+dIZ+sF+l37m1yyeB2fkfWImwgFlqp3IGGt922Qo74Zpl8vnWPZKJ1l7HnHMuL0TtilgOz+dA9QZq9JV6PvVSbty1Ke8mwga3kvQ9X+OndMuteeWDWJuk8ZLyMHV4mq156Rl5fUS29Tv9Xuar1M5n05GCfcwnebbrwVCn74lmZ8tZXIt4d7PWZctvm/7MMXplUffCI3G+O232wnH7mMClb9Zq8/PYXsrODvXsek67h3ozfR3+X3//zC+kcuCu+e/kr8sSz78m6TCUwlEi7XiPkwivPyHYimfrwiLyyZIv4Vc5dzpcph03Sp6KDbPriK9npVZyc5XHVH8jTf35BlsnBMnz8udKv6i15afpi2eodM5O/3aPq5WDvjv82adfvFDn71EOkat50eX3BOpF+4+WHlw6VtrJInvuPp+Wzlv3k9AvGSZ+qd2TaP+fLxtaDZdJtF8ihsX+PwJXnJPU/SayS2w5iy89pNzWLnpK7nlss0vs0mXje4VI1a7JM8+9c7sq2H7c6ef9Wdi+TmU9MkXn2uVIxA/mBctZlF8ox3su8MhfPzX2lX6uvZNlm8yvTlq6Wdi//Sd7e3FUGn3uBDCtbIdOfmy4rqg+OWKa4Vl79830yryb3pmAGk4bHJsvcddXZtu0ulUzVT/STfltXyLJMhcle8CU0/bfL6PJ58uT9pp/oIUefPkaOK1spb730pizbeaB876rb5EzTmGLrs3feqPwNw6tHrXr3lR1rV2TrtpRI58HjZOiuN2Sm7W/dPm570vSul5592srXqzb5x+lz8mjp/dkMmWPzuORAOWLs97P9uD9A6iPHDK+Rz99f46WphZT2GCkTr7btP0F9jyyH42VF4jaXp//uFVHudjtRGoO4x/Nw61xme7MMPusYWT/rHb+PzFwXLrqudkmv+5y2lEiHgcOl19p3ZLF/jg3y5gN/kfc2HSiDzrtYRpZ9Li8+Uzu7eeCr0f1/ojpgZkXfeFienZNbX7/Xe7XMWeSOB7J8+cLvZfLCb3KvEQ7LX/yDPLUgeB3JjkEefzmwFDqw5LAyz3XMJTtW+VYGjTlLutfskNad+svAAV3Dn0dOhLeyqmS4XHvz2bI2U79tHfJ/5J03/yMzNXMfkj+8sqr23SC2jm1tIQcdc5oc3a+XDBxwaMhAeq/Me+z/lVe/6i/n/PRKOdbfH4FX5/LLs/hjgG8POUd+cMUwKbMvYVxh+h1v+XjKPjXRWDHhuChJHY29xgWxY9QBR8muFc65c9pe/PjEXssOL98oX+a00fPlqguPkbYLn5D/emGJtD7mKrl1XO16vE2v/0kemL3Nv/lixkpPPT9b1tgGlqn358ql44fIgSX16L9ixrdrXrlLHpu7TTocMVbOGVEmy2ZMldmrd3mHdvquDMn6gCTjSVeek/yb2PReUiov1XMMXPD6FTMeN/kfV2+sUCZqH7Hk9l3BGyw1CernBS2m5BkPZmey48b6+ceU5hjx9TZvGSagHvJsKuff5a8zjDCYu+bdpE/FkTJo0AlS0bv27pINbm/HY2T8ZePliHZfyztPPiKzVu+Rrl6AiTpEr2OqlDb+UqXsnQO7hGmPdBw0US4de5S03TpP/vHYi7LUGyAf8/Ff5e7Xv5KOw2+RG0/3lhfULJAp/zlVlnYYKTf84Czpku+C4A5QMkR0LttaSMdBF8pFZx8tHXfaZeydZdiNP5LTzA2tkGO5jd5QPTtBmoNLvCZdLsPNEq/3Hpen3/pKdgcGxnWOX71QXn3hI9nS80S5+GRTsetefAy75j8u9761PnC3aae899Dv5c2NA2X8HZMkc3PbFbUM3o2V3RUy7seXySCvMrgde3y6RL7K3IkX7457cObBW9bWrUa+nPmQPPf+115DPaRufbBL2vYcJCd+/2Y5JVAO0sbLu94lssFbHvftgAnyLxcfI7szd/JXS9eAuGcGb4s6yEk/uElOMrfaoupl9bvy6F0zZE0nr6wy/9rOIByYrQ+76+bdmtlPyzsr2kjF6PPl2OqYv0dNEThlkqQutUsSq1N3Y8vP+f2qV+6RZxe2leOvuU5GZNJe985leF/gDeI3mEdErpZJJx0k1YtfkCefXyBbAzNM2fSItOjoLS3qYgYidet29aKX5MUFm6XHCVfIqH7eKXwWytQ/PCOf9zxH7rhiWOAued001Hz5qjw+dXatWIW07eh+QqR179PkkotHSm/vZl14+q0M7M6djdr4itx//zuy3aur9q5xvvpsYgnP3whs3TbHNG2t80Z56/GH5N21ezJpNP35AFkiLz4+WRZvr70ZkSa9dY7j5ctll54inTe/Lk/+/S1ZGxBXm0eZODPt3y4f2yItvZtSkqC+d4kqh5D+LK7N1WkHGSLK3dvulCiNQdzjebh1LrO9Qlq0aCU9TnLbSn855+Yr5di2O+XjJ++Sl5aZPjJ7rSrf/onMePpZWWjultlB7q65MvnPM2VD/3Fyy3nZqcw6s5sh+WVIUgd2f/R3+cs/v8iMDTL1vbxSPn35cZm2cIvs8wfx2X+aZbO8+cB/y3sbekeuCsngLUPeW3GR/I+Jg0LGIFvlw+cfkulLA4PUiDhy8SRzpb8jQ4vS/nLWDVfKkPCFLHmxA/xS77zZulQ39lh5tqK8o6+M+dHVMqStyKY3/ix/e/drX0ozlHSRoy+4RsY6q26y19nSZO8V8epc20NGyIjDg6sLxVkBYWV5j/Q89XaZUPpsVmb8wX76PjW8/3LHisnGRUnq6AK3bbvXuCC2v2zRSQadd7mMPqpjbdvzxwEh49WQ8Ynt5/y+qcSOm/d56V2WvXZK8HG2DTLzvntkzk5vX52xUqCvdIUraf+Vd3zrXc/3BsaH1bPkkT++JpsGXiI/vtBbDhGgOlEfUJ/xZJJ/4+VhnvTWfwxc+PqVJC3x9cZc45K1jzjcvisXry7kqZ+t4saDdeqvO9Y/LMGYMkm9jS7DJNRLng01Zhr+rVkyf+lK2VxplrkFZwG8wl3btTaRmX/kDRJaZjOxNFGHmA2uqvdoufXqEbXL1rzKvrZL7oCjdslCB/lssrngdZYhl14hJ9h1QlIjC1+4R95Zc1D2grE820k3WJ535jbW7N3gwN2ckGPV7bzsRTp/mru9bpaXSm7j9AVtj3+ObIexWcr6HCfDhg+Vw3t3c2bX6wqGi83PRZklPoG0hlU679NS1YeOkevPrsjuM6ydKY89/4ns9gY18enyBkubau+IZ2ce9jgxB5aftJ4nj4XVB+9OWEv7uSuvHDoHB6/2TlqLbJm2fePPct+7X+eUVXaQUVm7L6Je2nLvNORKuXh47Wik5pOp8te3PUkdtTrbDlp0kSOGnipDBx8qPTLPR9ofe+0k6u9eDLV4FxsJlkmPRHXpmI8TxOrU3djyC6nrluzymfXyzmNPy0Ivv03TDx0c2cFwQAIN2fNvlJ7es8nZdtTeed+C12FvKZeDh4yQ4ccOlF7d3KVmQSLaQkQacpYBfRwWb0Q/EZBNS3j6vTpZfZicccNY6W93yxqZ9egUWbTbu3AmqM+R+RtTj74NPt/p/bbPWb+Qy4/PlnXuMdOlt+5xvq29URbSN2a3Wznt3yvjTaYu3yjt/xlf30/pFFEOcW0uBDeNWSLKPbM9RtYmaJO5EuMez8NtY952q4i2kul3jv0w8yjMRqePtAO7zWEzRHZZ5afPyX1vrao9X1j/n6jOniUbMiLsjA38sqwrkH4e+C9hi8BLU2WmDR8ZMQZxHm0IjcNlp3z5xnPyxhetZOgF58uQLiKbPsiuqtvZZZRcf8MZtXmZgN3L/yEPPjVfKjvUfioqW5fqxp5Xnmu2yryn/iKvBmd0AysDrcjVrH5HnnlqpqzZ188XbEtovxBFnf6iljrp8z6H9dH2NtK6ZJfsbR/4LFY9+tTwdOb22dnHbuLGRUnq6CQ5KO4aF8SrQ9U58dixnFdno8arzvgkWw+cOuuNqw7w6qiVM/dGVo0nFuFjJdu+am9Apeq/8o5vvRvP7QL9R80cefzfX5JVYX2KfzMspg+oSTaezIkj0RhUUqU31Rg4UR+Ysn4FiEpLknqTrH14uyMI67tc4upnkLDx4Deh9Tf6cYiwYySrt1FlmIx6y3MO5hmuqU/KG8u2S8vMnZtvsm+mLK9bEbOF3Em+d91tcuTH8R1iZHDest4yd7+PveD6OxzqXqjq4A5QMkR0LgkHN8Fj1e28kqR5krR4/j6Zt9Xt9EIqRs16mTflKXlzmV0mZJa89pdTJtrn+CKEwXkeo5aYjiPPxTWDPU9surw3m3Y/Q267dpS0tUtqQ2L2iawPXowdvSUmIeVQp0ztXcKeJ8vll58unbe/J1Mfni4r9gQG3GHxm93eYCcKe5Mm8wzLSx/ULqsyjzQMHuc/85L37/aZKR9vwLE+mCZJUJdul9GtE8Tq5llc+YX+frK8lXnG057fWx7ltZmwwdH6V+6Sh+ZuccqqNu+rvOfh67ajLJlnuae8Ksv8JTutpGO/M2XCxGHSrU6n79W5PrltITINQdx4M7j9grtdS3j6vXrrb7t4v0907vD89Z+98wmrR7ltO3ie3GPWP71haXPzJLvdV878t2vle4Gyy/7b7dLv3Ouk4zsJ6nudZYm15G1z2T05uGnM4h4/uG0/Y+X/2CHsmuQez8PNR287eFMiQ7CtDPw0oo+se7Ml5xk7/3cBSQrt/5LUgaPl84ixQfam3QEheWBFJCx/aqn54BH5j5eXSfvMTZ9NkWOQHELjSEZ29zHbpwAAGRNJREFUkNgyb5pcqpZMlceeXSCVHY6TS75/nvT17s5k61Ld+Oz1JLd9Z/vU9x57UN5cLdL3rB/Kxcd7z8t7YtrCGajaVUjdnZchZo/fIjMeO7OHvzscr46FTjSEULP8ebn3iQ9lu3TIuTFWnz41rI/IHb/0ihwj5I6LktRR816FmGtckIg6lNM/JByfZJfvOzG4x3dmMVdl6mFbT5yix0q1fWV2eX/6/iuq/7EC1k4GXnitjDu8jayYcb9M+XCLtA0RJv9aG9I2c/qA9dlzROKNJ3Pi8NIVSebfDE6Q3nqOgRP1gSnrV4K0hJZlTvpKIutFHW+IIKrvqkPe+pntu6LHg0NlUUQ6c8h7jKT11s2j+D4tSHp59l5UUuebfjl3bnrK2xGNI1vIjSHP9u5W3QFXYtyMzuAWirvt4f5bdzu0widJc3TnGN0Ist/FXDxvpsxasE52d7NLG4IXn1phsJ1sWb+z5LxzBme+oVlnmUlYpfPeVlya+I2kEenyBgAt/eNEx+yT8OKUSJ5r1sgbDz0os7/ea38gLVp1k6PGX1W77C0sfvM8tzdrXWcQG4G5k7h62VyZ/dp7sqyqJOelL4a4v+eQk6Z2CeqSOUGCWEPzzBBRfjm/9z6JsqKFHHTcODlnZIX0KPu6TpsJGxxFDrK8OOPk2Wd3laxb+YnMf+sN+WT9rpwl6rWEt+PINAQJzR/3eO52LeHp9+7ml4Y8gx0k0bnD8zeSsLodcp7cY9Y/vWFpc/Mku123LtcOCH8k3ecmqO8heeOStM25acziHj+4faIsTdImc3CP5+Hmo7ddp98JtpWk8mz/TVl/OfX8cXJ077ozgaF1JFGdTThwdgom+4zgOmk76HK5efzhOTMPWbbLew/9Ud5c20qOmPAzueCI6PPkEBpHQtwyiKFq4VPy8IuLZWfI4DP7WcbyOrHX1m/veWaDeW794cflvfWOOBui0hQRZ3gdjsA7djJ5tsuUs8+Rtvbf91G/PjWsj6ifPCepo0EirnH+3xPmbcLxSSJ5tjO0lWZWbZis+NOj8kmpndGOHiu5dSm87N3+xt32cMqn6tMn5aHnP5Md9u/mGdW+p8qlk0ZF36gOaZs5fcC2ZOPJnDgSjkHj0mvzKvUYOFEfGCS+fiVJS2hZ5qSvYfKcr++qS776GTceTCLPccdIXm/DyzAZ6eXZewtynaVfXiKyy1gHy0ehS6Zyl223z3Siu2TQJT+RcXZ9g7e8Zb19y3JUcFHLYPxl252lcqapdDvrLFPY8Nk8WVHZXnofe7T0PCDPC8O8Di/3bq23tr6NfVg+YSG52xEVPttQ8qd564tJll98KbOeek/WdT9BJpxqBxteWv3lb2HybH8THOB5MVcH0hpWLjXz5Mk/vCgrcp73NeOaZfLx4q9lb+ZNe1ti09U3I6AbcwYM4UuR6r9sO7ejyC3DTpnn+3bJsBtvlONLwpeKhMZv8PbnLuEys6CL5IMVldLu4CHS8+uX5dXP9kn/My6UobZteOkyA5NLu8/P+/fIRu6kKUld6jg/Qaw5eZagXuX83qtjwbfz27YbM/MctbwvfNm209kumymT318jB31vkpzS34vdy5/sss66jylkB7B9csUmIg05Sww/aUA/EdEPmHL68PHfyvQVgedzMmyXFR99KhtqvLfWJqjPkfkbRVjdDjlP7jHrn96wtLl5kt3Ot2z7Zhnwfnx979mmbt4Ytnz0fOo256Yxi3v83G1J0CZ7em+6z+INhncFnyGzzyCvre0jvbQWYtl2No3bckQ82//urC23sDqSqM52lo+TLNl062jN5/Linx6XhTvay4DxN8lE/8PHhr3y1ev3y9Ozv5aanmfIzdeOkjL7XGCdMUj6ZdvZulFV510J2ZlnyT5u0SvPOMIMPr33xOzpOFwuveHsOssd7U3XDkOukx+c472Azy593hZYzl+zUl594BGZt7V1+Ge5Us08ezdNAi/+CY6f6rxgLKY9BPFf2tTvDBlW85bMWtmidml5kj7VuVmTFe78Y8Vky1KT1NEW8kncNc77Vxki6lBO/xA1Xg1dtu2cI+T42fJcI30GHSlfL1wknQIvmgofKzVw2bZ73crpx7PXuiW9J8it4/rIjqj645Nw2Xb3JOPJTrlxJBqDboxJry3reoyBE/WBaepXsrSElqWTvmTtw9sdIK7vCiO6fsaPB+OXbX8qk2OOkaze1s2jNKSXZ7EvHdklJR0OlWMHHyHtd3wmH3+0XCq/7SRDL79FRpvPWdR5WUfdF4bZhFd1PE4mXnuOHFayVd5/5gF5fcU+6Xv27XLp0Hwv9Ah5AYPzwrBhe+1b72pfprP10xflmX8skEr7rFK+C0L1PHnyTy/Kihb95PRrLpUTOtbIl97yjto7iAkLyd32L757pdfJl8q4ozpkX5P+7YL4NEc9+P/2Gtm7b5/0yZzD+x732gNl8MU3ylmHtZIq7yUWld1OlRuuP1U62eej9h4soy66UI4sN6+E7yBLnzGNv60MvPBHMu6wHfKZ/yKHnjL8ustlRI8yae29GGud9wbAnm3MRa9MNr2afdN0B/uQfs0qmT35MZm1WuTwC+6QCUfujknXSbIi0/n0zH05TOxLBNK9MCy3o8gtw5LMhbpURt36AxnpjE18Iutl7ZtF/W9xbvVeylPZNZuOqufk7ic+kj19x8jVF50oXWSN1zYkO2vSJubv/icDHNw0+W99jK5Le5PEmpNnCepVzu+9vN3eW0bccLWMbLfeqw+7RNoeKWOvO0+OPLCt7PY6W1Nvzh/VS9pkOskqeTvxC8OcC4dfP72+pXWV/33CrqN+JNeNcmee7bLPFdLn7Dvl0qG1g47Yl9s0pJ+IuvCZ9Hifm6n0v7FYI6u9F3z4L99JUJ/NuezFLDd/nZskFrceGULO40pvfdPrHsfg5klme1ULadGql4x0X4JjZ7US1Hf/hWFuOSxP3+bcNGZxj+9sJ0pjLtn82S4dh1wmV48eICVbvUcrgs+wevkqmRcYum0l7oVhz8miyhrZ580EmdU5Zvlz2yMvlu+fN0B2fpZNn3mnWPcTfyAXjewpZTVh/X9Hab0mvg5EvTDsn4u2Sc2+urOvlpqvZ8lTj82UVeZTZl37y5FHHiad9qyTRZ9+Imsra6Sk82A5//IL5HCvH6s7Bgl5YVjodcx5N4I/TvHSa555dsvMy/+wcYQVyd0tu8vRJw+Rg1r4fxKRTpnPpHXx35B9gHToP1yOP1Rkxfuz5YvKb6XjcdfIDWMOkRL/N/ukrN8oGXZYe/8ohuxqwM1efxvyzLPYeuD9g5B2nq1rIcvEDV6MYS8My1DqfU5t+yx55J7XZK3to3d6dX5PbznllhvkxPIEfarbT/hlkG+smGRclKSf6ifz4q5xftDh+WjI7R9Cxqsh45PQPiXs+PbFpGYVbwvn/Q11xkrhLwwLHX/WawYvO5O87ohJ8qMLBoZfUxyiXhiW2wfYb5XnG0+6LwxL8m8WxKTXCnB9xsBJ+sA09StZWj5NUm8Sto8gifoufztAZP306lO+8eCed+WhvGP91vHHOHCTvBZbb4PjxDz9fwT1kGdzVdoqn735vLz14arsN7ZatJLSjofKiJzvmMV/qsr8xnyr65nXPw98SqKt9BgyXiba58zcChAk7lNVmQvuHHl28gz5ovYEmU/djLnS+yxRnouewTz7NWXa/JxXpnfoP1ou8p+bTNK5uN959n7jfjbEmxGLTbNJV9gr50f1kE9fmS+d7Dm3L5DnHnlePstznJpVr8njU9/1n/Mz6b2462vy92dqP3dS0q6fnHTaQfLpjPdl456+fgPNTYOdMTDPZzwp//zQfk7GK/dhl8jl/idt8qXLu6vWsu6yl7jX1yf5FESdcsnglOGa1+Svj8+SjXvs37OYYx17jved4Lz10jyP8YTM/CKqXprPNDwoU2ZH5VHc3yMISVNsXUoSq1t385Zf3Tw29eTRafZzMS2kVddj5KxBu+SNWYtlZ5ltN9tl4bMPynRbdvYOYtJPVbkXDq9+1p43Uwj+Z2rCnmG1K2O+7GpnrzziPqvSkH4iT/oNYcfNqfNJ6nNmX0T+ev8ih5B6FHaeMOmtT3rDjuPmSWZ763Fy5lHr5G2/XTifqkpS30PzxpC+zblpzOIe391OkkaHsP6ktJcMHntp7TfLvXztfexIqVlS20fW/VxO2KeqzBv+p8qsrV4azW8eeTLw2bD20nfUmdJ14T/lg417/EFWeP+foA5EfKbmnMHV8uJbmyPlOcPuNfLRzFfk/U9Xy9ZvzPPYJdK6Q1fpN/gsOe3E/nJgTkHl/1RV+Odbwma+98qGd/8uj79lP9uWJZNm+3lDL//DxhHZeuJvOgTqT873v0VK2nSRQ0+aIOOH9cqOl7x2Wen9Sxd77tqbDMHEum/b3itfvvBHmbww8Cyi3xbzy3Mkpk+56WhZmBH8tjLokttlnLfqxw7C93b0XjRUE9On1uknEowV65RlxLgoST8Vd40LEtZfhvUPCcYndf6NIfT4tTOG7moTQ/5PVWV31ekLvOXvud95rtt/Zcgpn52yaMo98sKS2kXQGfK+YyRpHxA/nqybZ3H/Jj69ndc0ZAxc2Pplxuhxacl87jJBvUnaPiyJ+646RNfP3HFZ+Hiwa8xYP/4Y3vtF8tbb7K6oMoyjfvKcCm+63f8Iu/+HAHl+4y2zkojlUBkSfHQ+uyTIVJY8x4kk38e6d8rqBQtkrXh3Xe1u79nw3E84pCM+zdFvoAsSf5wwkh07Ers8TlpL+4i31oamy3ssYJv3JsW65CsLj3z1IbRcAmV41Lfyvhk4bmknhw89Xnrbm/s7lsqcOV9IVYn39j4pQL2My6O4v6cgNK/tIDku1joJzxJ6zCjc5ZIpscsJwz5in01HVB7l6VtCyH7/caf09+5qB8mXhiz56qb3N6lbF/Kn35DnuHH1OdgnJcV8SeGTNSLB91qEnKf6q49k4VqRnkcPlt45J0mX3rDjbFo6W5Ztibiz7bWrfPUuum5Gl0OGFG0uvNxijh8gOo0R5OtPcgYF8WnIuzzXI5u+ZO2mLnnqgKWBfUJy0vUBkeyukpVLF8rXO1pLpz6HSx8z++T/0UjGg7L+uJDvtO4Paqplw7LFsmLLbpH23et+59mbnazsW/ss8v4gvk91SVKWSccu8XU0URsN6y/z9WF52nHov4k4fjzx8cUTcS0J9OM91hmRWSz7eh0nQyq6eG1il3z9ybuZd4zkfgnCIWkfkKJf9on4N1nxSpLepPUoivj8T1S/MuRPS7p6k/9YjUKico/Jv7zHiK+39fUySyPIM0By7BtT3beCNhrec+693Rfv+Hfhsi+7i30zaVNAU6xJsUsj9wySi380QQ7bL1cWgJSE3FGHxiPz7OprbWWC913y7zbey9U295UxN15dr+9UA2Tx3slQU3eloJ35tC/2/G7Q1NIL31WQZ/hOkWRGpKh4zz5Wdxwoo8eeJYdkBha7ZPOnr8nLb38hOzsMlytuPjt8uWtTQ1OsaUgwswnwnQJ53q+YmZ/VrY6SY/s2ARP1ZmzyrpoCSIT3DpTVraTXiRPkrMFdJfO+w+3L5d1XZ8gn60X6nXubXDJ4P0yEhNLU0gvfVZBngBzMc3IvypRZi2Vz5a7AM8tl0qX/SDl37IniP9bf5NEUK0Azxn0vAQBAY7B7mbz9zDSZt2aLfGMf5jbvIujcR4accr6cPDDwKbXvAk0tvfCdBHkGAAAAAAAAiAF5BgAAAAAAAIgBeQYAAAAAAACIAXkGAAAAAAAAiKFe8pz3+4+8qRYAAAAAAACaGfWS5+z3bg+UodfcLqPdb/Z4n8zocNz35eYxOV9900vkx8oBAAAAAACgKYA8Nwbex+KFGwoAAAAAAABNkkaU571Sva1Svtkn0qp9ZynL+VbuRln6/heytVN/OX5AV39v9VcfycK1Ij2PHiy925oPry+WGVOnySfrqmTPvhbSqqyXHD3mEhldUe79i72ybfF0eeGVj2Rd1R7ZV9JGOh96qpx3QdS3effKhrlPy3NvfSmbd9WIZH5/ulwwcZh0s8vRd6+R95+bKm8v3yS7a7xznjVRzgh8u65qyTR5drp3zhatpGOfUTJ20slycIlITfVWqVw5U56Y+rHI0ZfIZSd1F2lVJp0yGbBdPp/+tMxYsEaq9uzLfEu4xzFj5cIxA6XMOzYAAAAAAADsfxpFnncvf0Ween62rNlZk43YCGbFuXLp+CFyYMZA58mTv31RVvQdJz+9/Ht+rqyZ/kd5dL54y8M3y9t/+5O8vbmrDD73AhlWtkKmPzddVlQfLKfd9n0Z1lak6oNH5P6Xl4l0HyynnzlMyla9Ji+//YXs7DBcrrj5bHFXmMtnk+U/p34qrfqOkfHn9JWq2c/Jyx9+La2PuUpuHXeYSM1KmXHfw/JBZXvpd9I4OblPlcx/dYZ8sl6k37m3ySWD24lsfE3++tdZsrnDMTL2wlOl7ItnZcpbX4lUXCS3TRwk6zMxbPNPmcGLc8use+WBWZuk85DxMnZ4max66Rl5fUW19Dr9X+Wq4SzvBgAAAAAA+K7QAHluJ4cMO1kG2Elfy9p58tqnG2ufefbkcmOrg2XU5VfJyG475bNpj8gLC7dIS08wSxLJc93fVC96SV5csFl6nHCFjOr3pUy761H5ZHeFjPvxZTLImxbe9Pqf5IHZ22TA+H+TiYNaZnd65B7f7PlK5jz7pqxsfaScOXaolM7+q9z9+lfScfgtcuPp3bL/qGaBTPnPqbK0w0i54QdnSdn8x+Xet9bLYef8WMYdYX6wU9576Pfy5saBMv6OSXJk5kThy7az+dhPxtx5tQwxO6oXyqsvfCRbep4oF598mP0ZAAAAAAAA7GcaIM/+ZihWnr984fcyeeEeR143yMz77pE5m3r//+3db0xVdRzH8XcwUBQu+AdMQAkczCTxDyq67sDUKZVboKjTWmLUSpdrrvWs9bC1NmuWG22VT1QQRJcippJFRmY68A9gaFNEiK7a5I9XqQuXtcM5XC4oXmZTan1eD8/u+f3Oefi5v+/3e0h9K4e5QXcHY0PfcGvd0xxC9PR5pCRNJjLca9p3wwFyd1bS/sRi1i1JsC4aYb6MvP3VuBKWs2lZoueywV2zi0+KL/LY6CnMsM8iaWKkVU5t6KQi732OXh3N9FVrmB1mXcZNTXEux5simPv6G6SO6rlulWj/2cUvJVspb/QKxQOEZzPY3yR4wkzmpMwgPiqc0KC+AV9ERERERESG3j8Iz4OZtu3P0c8+p6LFK0hazGB8i9hn32XFtMGEZ3BfP8lXe49S19JBl/EDo/w7diGZRo/yOXPfAfVb22T2HB8+20hPRbn/iGiS0o0+6lZKc7dxul/Fda+e9+/bt9zLd3jGfY2KvYUcq2vGvNWPgLBJpC5bQXKEQrSIiIiIiMi/xX8qPHu4nDiuVlP5w/dUX/uLsfPe5JWIb/h4Xy3Dp2ezPn2i56eDYwwza+TK6R/57uQlnP5GyfUibny5lRM3Ylj4zlqS+3/P2tLzJ0Bw7CKWpk8jKjSIqv7l2AOFZw8XTscVaivKKK9y4Aq381rOArwOtUVERERERGQIPeTwPNiy7dPs/rCYunEL2LjWjjFY22DeO4zk7I0sbC+j6FQTEckrSZ1krWOF0jbjVHklFGwuoX6U2Ys8xvwF3KrjXO11OsckMDPOO47e5NzBQ1zsSuCZpbM8v/d+t8RqIxjf6ffsndy4UEF920iiksKo3macTnsH7F8p2ZJPTbuv8HyZ8sITOMbNJjMt3prc3Widdpv3TrXKwO+eTi4iIiIiIiKP0kMPz4MbGHaHM/lbOFLvR8yCHDLnhOG+fIjtRZW0hMzipfXPEdn+Ezs+LcVhm8mytenEBTqtdVoZa99Att1G45FcdlW2YkvMYPmSpwhzN/BzUR7lv0H8C2+T+WTfUugrJZsprOq09hwLjmMU5pfRxBQyNmWRcKuCgi9KqCca+8rVpET503K+hD0HqmgbY2ddTioN+R9wpD6IyRkbeD7uNhcO53OwppkuxpOSvZp5jwcT6Hl2cyL3+GF+DLcFUpX3EWW/hzIt61UWxQXgrC2mYH8VbeFp5KxLo737VLuVmCXvsWqG57FFRERERETkEXv44dkoSvb5qSrrG857ijnraDf7mY3+Y1s887N6+3+dNUXsOHieNmsZc52lrMmYan0X2eg/LuDrM03d35Pu5j+SyDkrWJ020fNdZg/3VY5tL+Ck954jopmd+TKpE8w9u/usi0q51LspAWGTWfxiFokh4G74lp17juOwNvQfEcvT8yM4X3qKPzpiPKfPxrPnHaqlpbu52Tq1D6li3/b9XBhgbbMkXOFZRERERERkqD1QeHY5b3K7wzg99Zp23cPlpPm2C7/htn6To42+4rbuUHu/MuSeidUEBHtNvvbmwtnspIMB9je422ltMwJxICNHBXOvVbz53rPnnbnHexmsZ/ILwhYadHdI9+H+a4uIiIiIiMhQe6DwLCIiIiIiIvJ/ovAsIiIiIiIi4oPCs4iIiIiIiIgPCs8iIiIiIiIiPig8i4iIiIiIiPjwN2qF8YE6OgegAAAAAElFTkSuQmCC)

Source: I asked Claude for the chart but this matches some visually worse charts I found elsewhere

Alex Bores, darling politician of the AI safety movement, is 35. He's *just barely* over that absolute cliff you see at 30-34. It was a wild moment when Chuck Schumer used the term "P(doom)" but if we'd somehow gone another twenty years we were going to get a bunch of rationalist jargon in the memetic water supply! Do you know how many spirited discussions of voting schemas happen at ACX meetups? Some of those poli sci majors grow up to get elected!

The community being deployed right now is a sapling amid orchards, a foal between grown stallions and mares. The very first Sequences post was published on November 22nd, 2006. We went from *that* to *this* in two decades. That's impressive, but we didn't need Anthropic money to do it and we weren't counting on it either. *Give us another twenty years* and when we deploy the community we could do a lot more than this!

### RussellThor · [2026-11-01T06:53:11.180Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2XjH7ECGDgTDrBfH5) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v4djxnbXc5hthTqf5)

Yes - to your last point. The benefit of doing alignment work now is we have a capable pool of humans able to check the auto-alignment researchers work when it becomes available. According to many, whether the AI is aligned or mis-aligned it will create plausible sounding alignment/mech interp work. If you don't know whether the AI is lying (as we aren't sure what kind of AI we have yet), then you have no choice but to have humans check the details. As we enter the early stages of RSI/FOOM I would want all alignment researchers to work on such checking, and in addition all AI capabilities researchers. After all the capabilities researchers would have nothing of value to add once RSI is in full swing.

### Jenna_Parr · [2026-11-01T06:58:59.983Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dEXchdSpgWMXgJgLF) · [reply to MichaelDickens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=akSFDsxkZyoSeFfii)

Personally I'm confused on why we weren't working on it much, much earlier. Why is it the case that in November 2026 you can study for about two weeks and, congrats, now you're a world leading expert on compute verification? (A compute verification guy who gave a talk I watched made this claim.) I feel like the ball on this sort of thing has been dropped over and over, in a way that it wasn't with technical alignment.

### Jack · [2026-11-01T07:12:32.972Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=g2Quewukdjy6Lft3B) · [reply to Connor Williams](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yzzxDkBNxt2s4tafq)

Interesting response you had scorewise here, I'd really appreciate hearing from people that strongly disagree with you.

### Tatu Ahponen · [2026-11-01T07:16:46.095Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JTTsXnuvSKzg7L83E)

Well, as one of the people who has been properly "safety-pilled" only recently, become active in the safety movement and does, indeed, come from the world of mass politics and humanities, not the world of AI research and rationalism (this is my first comment at LW...)

...what's the plan for people like me? We can't work for Plan C - it's not like I'm going to walk across the street from my office to Anthropic's office with a friendly chat with people I already know. I don't live there! I am perhaps privileged in at least knowing, at some level, people who know people (perhaps: who know people) who work at Anthropic, a typical activist or politician getting safety-pilled won't probably have that privilege. Plan A is the only thing we *can* really work for, where we are useful! We need a pause just to even have time to *fully understand the issue*!

In a sense, now that this has become an actual issue / culture war, you are dealing with a whole different type of shoggoth: that of mass politics and public opinion. Now that the cat is out of the bag and this issue is something more than a thing to be debated in a comfortable club setting with shared assumptions, it WILL develop in directions that cannot be foreseen clearly and cannot be fully controlled, though some people are in a better position to influence that direction better than the others - those with at least some knowledge of the technicalities of politics (not putting myself into that basket as anything more than a very minor player, mind you).

Also, while I don't think universal disarmament as a means to influence China is a good strategy, for the reasons outlined, one of the reasons why there should be work towards international agreement is precisely that such processes have the best chance of producing alignment frameworks for *actual pro-humanity values*. China wants to align the AI with CCP's values - are those better than Silicon Valley's values? There's going to be a lot of opinions about that one, no? Are factions within CCP toying with the idea of human extincition being an acceptable possibility in the pursuit of superior intelligence and do they have power? I'm not fully sure, but a lot of people are going to be interested in questions like this!

But even still, the way we got the first inklings of religious freedom was unyielding Protestants and Catholics compromising in an international agreement, how we got laws of war was colonial racist empires working them out, how we got human rights was segregation-still-in-force Americans doing the same with the British Empire and the Soviet tyranny - international agreements were a positive thing in themselves in these processes.

>Plan A benefits from raising mass awareness, educating politicians, and preparing the verification technology that could enforce a pause treaty.

A minor point, but when dealing with public opinion like this, one of the most important things to do in addition with them is working with other movements - getting mass organizations like unions, churches, NGOs to at least understand this issue at some level. Possibly more influential than either working individual politicians or doing mass protests, and the key to getting *really* massive protests if you want them.

### Jack · [2026-11-01T07:22:53.544Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=mmvqi4MnxKKFrjNDo) · [reply to Marko Katavic](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gScgxWBaN6r2RmNtn)

Well yes, movements pick up steam but even in the book a unilateral shutdown is considered strongly insufficient.

There are plenty of intuitive means to justify faith in alignment from ecology, cellular biology, and religion, regardless of the actual rigor. There are alternative memes that could have established, especially with how impactful ai2027 was in describing a similar arms race and the different ways to stop it that mirror some of the thinking here with different outcomes.

Perhaps I am too jaded and it really is just people genuinely thinking alignment is unlikely... But why is it this idea is being portrayed as so pervasive that Scott felt the need to write this? Comms?

### Tejas · [2026-11-01T07:36:20.795Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SFioR3rfFde7e3RZg) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

> Stay at the frontier in order to do frontier-level alignment research, but don't release leading models.

Why not release models conditional on staying at the frontier, since most of the risk seems like it exists even with an internal deployment and no release? Because releasing models causes diffusion of ideas to other labs (e.g., o1 or DeepSeek R1) or allows other companies to use their models to do capabilities research? I feel like releasing frontier models has some other benefits (e.g., the ability to uncover and make public evidence of misalignment, the ability for external parties to assess models, the ability for external alignment researchers to use models for uplift on their alignment research), and it’s unclear to me how these net out.

### TsviBT · [2026-11-01T07:46:44.084Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nmCHukLRiTey4KFjM) · [reply to Tejas](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SFioR3rfFde7e3RZg)

I mean, I think we should just shut it all down. I'm trying to make an internal critique of Alexander's position. I don't think he views it as much added risk to make a small frontier step, though I'm not at all sure about that. But releasing a leading model does heat up the race and put more pressure on other labs to keep up, which does speed up capabilities.

### David Matolcsi · [2026-11-01T08:01:16.490Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=66WmPfkwNAeujRrAm) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hccYbgBLoGKtsGw35)

I think it's clearly more complex. On the one hand, it's good for people to sometimes loudly quit, to raise awareness. On the other hand, if everyone quit now, then we would have one big media cycle, and if that doesn't solve everything, there are no more shots at loud quitting. If people never joined the companies, as I feel SURA advocates often advocate, then we wouldn't have had any media cycle about quitting.

To be clear, it's still very reasonable to argue that on the margin, more people should quit right now, and fewer people should join/should have joined in the first place. I think Scott is arguing against a stronger, deontological statement than the argument on the margin.

(And yeah, I agree the Kabir Kumar post was bad, I think that was knowable at the time too.)

### Tejas · [2026-11-01T08:06:59.610Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qpy8ydehMsjzWCDgA) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nmCHukLRiTey4KFjM)

(I understand that you think we should shut it all down and are trying to make an internal critique. This seems reasonable, and both my original comment and this one are continuing to stick with the internal critique specifically!)

I thought by “stay at the frontier but don’t release leading models,” you meant “continue to race, but don’t deploy externally” (because I think *if* you’re racing, it’s maybe worse to deploy internally but not release models), whereas it seems like you maybe actually meant “don’t try to win the race, but continue to build internal models as good as the best leading models” or something? I don’t know if that’s feasible (i.e., it seems likely to me that in order to stay at the frontier in this way, you will end up having to do AI R&D of your own that has a decent chance of causing you to be ahead rather than just “at” the frontier).

And if you’re racing ahead anyway, then I’m much less sure that you should stop external releases while continuing to deploy your best models internally. I agree it heats up the race a bit, but my best guess is that the private frontier being ahead of the public frontier increases takeover risk on net.

### TsviBT · [2026-11-01T08:19:25.171Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KmAcAqJkwaK7pq2Eo) · [reply to Tejas](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qpy8ydehMsjzWCDgA)

> it seems like you maybe actually meant “don’t try to win the race, but continue to build internal models as good as the best leading models” or something

Oh yeah, what I said is ambiguous, sorry. Yeah I meant keep up with the frontier but not racing ahead. I mean, you could kinda keep pace with your expectation of where the other leaders will be. 


>  I agree it heats up the race a bit, but my best guess is that the private frontier being ahead of the public frontier increases takeover risk on net. 

How so?

### Marko Katavic · [2026-11-01T08:33:15.402Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iAEGZNNwewvPiqvxT) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXqZaw8TFt4AdkYvv)

> The list of lethalities just doesn't justify such an extreme level of pessimism. It lists several potential problems, but "you train the AI on a bunch of examples of it being nice, and when it crosses over to the new superintelligent domain, it luckily keeps on being nice" is still an entirely plausible AI success story that you can be made more or less likely depending on how much care goes into its training.

This, I think, is at the crux of why the normies find this incoherent. Consequentslist ethics rely on credible estimation of probabilities of consequences; and there is a lot of disagreement around the probability of achieving alignment within the expert community; plus it’s counterintuitive that you’d gamble using those probabilities while knowingly creating a guaranteed outcome (race speed up). Normies have an instinct for motivated reasoning as well, they just can’t verbalise it - and “i have to do it because the other lot don’t care about making it safe; I’ll collect my 100m shares here and I hold high probability that I’d succeed where they won’t” sounds like motivated reasoning.

Alignment is either easy (1/5 probability often quoted as the floor) and therefore it’s incoherent that the other lot wouldn’t do it when doom is at stake; or it is not easy and trading race speed up for “i stand a higher chance of doing it” is seen as motivated reasoning.

To make it clear: I think it’s a great deal more nuanced than this; I am just caricaturing for compression of what I believe the perception to be in the wild.

### Marko Katavic · [2026-11-01T08:48:05.606Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nPTawok7wFcmThfwW) · [reply to Jack](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=mmvqi4MnxKKFrjNDo)

Having come into Safety late - I am on the other side of this; so I am probably building in my bias personally.

i think the Plan C case only makes sense as a result of consequentialist reasoning on top of a probability which is only derived subjectively - i.e. can alignment happen. You say there’s plenty of reasons from cellular biology, ecology and religion - and I respectfully disagree; I can’t think of well controlled systems of near capable adversarial intelligence that maintain alignment.

Personally I spent the last 12 months reading what was written on it here in detail and I see no credible support for high probability of achieving it - and it is very counterintuitive for me to discount motivated reasoning given the perverse incentives and the megalomaniacal undertone (“i can be the only one to save us“). Ascribing such a big delta on probability of outcome just because you care about an issue more is unintuitive - and the probability of outcome is load bearing on the whole consequentialist decision.

### habryka · [2026-11-01T09:06:08.563Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TZCYynL32HoBK36az) · [reply to Sodium](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eRtmWfvXjrjRrDvEh)

I like METR, but funding constrained they are not (and would not be in a world without Astralis and Longview).

### Jack · [2026-11-01T09:07:01.560Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=X7t4nCtgZm5ootpzB) · [reply to Marko Katavic](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nPTawok7wFcmThfwW)

To be clear, I was referencing intuitive means of justifying not principles arguments. Which in cell biology refers to the fact that we can align cells and whole bodies over lifetimes, cultures and religions over millennia, and ecosystems and geochemical cycles over millions of years. Even within ecosystems you have keystone species and a variety of other organisms carefully tuning resource extraction from an area at extreme efficiency. These examples can be deployed to create potent pro-alignment memes.

From a principled standpoint you can get into some fairly involved arguments around evolutionary game theory, and the philosophical basis of alignment itself.

But this is a digression from my central point; why are these things being communicated about now? Why is the structure of these arguments being perceived so negatively on both sides? What is the fundamental reason these ideas are being talked about in the ways they are?

It makes me concerned. I'm perhaps overly sensitive to such things, but I do not appreciate the sensation of being propagandized. Especially when I can't figure out why.

Megalomania and a vested financial interest is a good justification for motivating this though.

Apologies if I'm a bit incoherent, it's quite late and I'm quite bothered by this.

### Caleb Biddulph · [2026-11-01T09:33:37.974Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=teyNaiSG6XF9uiKzC) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93)

Surely normies would want to stop everyone from building existentially dangerous technology. That doesn't conflict with the belief that people who know the technology is dangerous should be punished more harshly.

If a sane adult shoots somebody with a gun, they go to prison, but a small child who does the same thing doesn't, because they don't know any better. But of course it's important to prevent innocent people from being shot, whether the shooter is an adult or a child.

Extending the analogy, adults sometimes shoot people in self-defense. Sometimes they shoot recklessly and accidentally kill an innocent bystander. Whether/when any given incident should be considered grounds for arrest isn't clear-cut. But as a first pass, it isn't stupid to say that "people who knowingly take actions that will likely cause others to die should be arrested."

### Taymon Beal · [2026-11-01T09:59:37.630Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=taePzx92LaNByf4bs)

Some thoughts:

*   **What does being "alignment-pilled" actually mean in practice? What would an "alignment-pilled" lab do with its lead that a non-"alignment-pilled" lab wouldn't do?** I put this one first and in bold because I think it's the most important question that needs answering; I might even go so far as to say that the persuasiveness of your case hinges crucially on it. Right now I don't think I get this part, and that makes me a lot more SURA-sympathetic than I'd otherwise be.
*   Relatedly, a lot of your arguments depend on the premise that we should care a lot who wins the race. Leaving aside MIRI's rejection of this, it seems at odds with [this footnote from one of your posts in 2023](https://www.astralcodexten.com/p/most-technologies-arent-races#footnote-2). Is the difference that then you were talking about values, but now you're talking about "alignment-pilledness" which is about factual beliefs about technical alignment? I think maybe a bit of clarification is in order here.
*   That said, the primary crux in this debate *more generally* (as opposed to for the value of this specific post) still seems to be the one in I.A about whether alignment is doomed. You sensibly don't try to resolve this, instead just saying that you're not persuaded and that there's enough expert disagreement that people shouldn't argue from authority (which I agree with). I am pretty sympathetic to MIRI's arguments here, but cannot yet defend them rigorously; I tried last year to map out the relevant cruxes and failed, but might try again. In general I think we as a community are way under-investing in figuring this out, since it's probably a crucial consideration for pretty much everything else. In MIRI's defense, they put a lot of time and effort into trying to resolve this disagreement in 2021 and didn't really succeed, which I imagine must have been demoralizing. But I still think it's too early to give up.
*   You are correct that a lot of popular arguments on Twitter for why Anthropic is necessarily less trustworthy than Pause activists are weak. But I do think we need to consider the stronger arguments; in particular, that they committed not to advance the capabilities frontier, then went back on that commitment while denying having made it (despite clear documentary evidence that they did), and then did the same thing again with the commitment not to deploy models whose safety couldn't be assured. (Since this is the kind of thing the social shamers also like to say, I want to be clear that this is actually pretty cruxy for me, and if I were persuaded that it wasn't strong evidence that Anthropic is best modeled as corrupted by money and power, I'd be a lot more in favor of letting them do what they think best.)
*   I'm in complete agreement with you that people should stop making up ad-hoc deontological rules about unprecedently complicated new situations. If there was ever a time when we needed to call in the archangels, this is it.
*   A lot of people seem to be giving you a hard time about this post, so I'll say that, separately from whether it's right, I think it's on net a positive contribution to the discourse and I'm glad you wrote it. I also agree that a number of SURA people have been treating you unfairly and I wish they'd act differently. In general, if we're going to get out of this pickle, we need the smart people who care about it in epistemic top form, and that means [more stuff from the top of the pyramid and less social shaming](https://slatestarcodex.com/2018/05/08/varieties-of-argumentative-experience/). (This claim is *not* conditional on technical alignment being potentially tractable; even if Plan S is our only hope for survival, we still need everyone thinking clearly in order to figure out how to actually pull it off.)

### Fresh Frier · [2026-11-01T11:00:44.593Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dQsA3PsCRtAsidvzA)

> As a very rough start, I asked the AI superforecaster how much more likely a global pause would become if Anthropic disbanded their entire company immediately with the explicit goal of raising awareness of a pause. The forecaster said this would increase the chance of a global pause by only three percentage points - from 16% to 19%[^c2xofys1bg].

This feels very obviously wrong to me. I find it hard to imagine that the top AI company in the world disbanding immediately before a 2 trillion dollar IPO because the founders think it is too dangerous for the company to exist, would have basically 0 effect. I would put the odds of an international pause within a year of anthropic disbanding above 50%, and I feel that's much more likely to be low than high. I'd definitely expect a jump far far greater than 3%.  
  
Another commenter mentioned that if they were disbanding, then we are probably in a world where something caused them to disband, which means the odds of international cooperation are much higher. I am specifically picturing a scenario where the founders suddenly thought the current level of risk was too high and that immediately disbanding the company was a great idea.  
  
I agree and disagree with various parts of this post, but I think most of my disagreements come down to me viewing something like plan A as very likely to happen in worlds where we get more big warning shots. I expect that if atleast 20% of the US population viewed the status quo of AI improvements as a crisis on the scale of covid in march 2020, then an effective global AI pause would probably happen. Surely anthropic disbanding and the founders becoming full time activists would act as a really big warning shot. I don't know if this is an outlier opinion or not, and if people disagree with me on this I would like to know their reasons.

### Marko Katavic · [2026-11-01T11:21:42.994Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=zvKgxxMfjH3P7A3Tu) · [reply to Jack](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=X7t4nCtgZm5ootpzB)

Ah I see - in which case I would say yes, there’s more resources being poured into narratives and counter narratives now than e.g. a year ago. The overton window has shifted in a way where this is an area of active debate so memetic propagation is amplified due to increased size if the communicative network and increased frequency of memetic encounter. This puts pressure on counter narratives to protect ones goal alignment structure l. This is the whole point Scott is trying to make I think - at sufficient communication mass politics emerge and it’s inevitable that arguments become soldiers

### Josh Snider · [2026-11-01T11:30:17.341Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4KPEmmwnZAk8nBeJq) · [reply to Marko Katavic](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nPTawok7wFcmThfwW)

> I can’t think of well controlled systems of near capable adversarial intelligence that maintain alignment.

I think using "adversarial" is the crux here. We're creating the AI and the goal is for it to *not* be adversarial when we create it. Ideally, it would be like parents raising a child to take care of them in old age or a people designing a government that works well for them.

### Seth Herd · [2026-11-01T11:46:38.921Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HWjmbENbGvLNHHpo3) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KmAcAqJkwaK7pq2Eo)

If you're building a monster, let people see it.

Not releasing internal models would mean failing to expose the public to reality and forcing them to think more and more seriously about the consequences of AI progress.

This is not to deny the downside of heating up the race and allowing distillation and spread of ideas. But distillation itself doesn't really shrink the lead, it just seems to.

Seeing things and their consequences with your own eyes prevents a lot of cope.

What we desperately need is for the world, specifically the US and Chinese governments but also anyone who can shift their worldviews, to get ASI-pilled and coordinate slowing/stopping AI R&D. Seeing consequences of cutting-edge models in the wild instead of just hearing reports of internal models could make a big difference in public opinion and therefore odds of an adequate government response.

In my opinion this could well be a fairly large swing in odds.

People change their minds more when they see evidence than from even the best abstract arguments. Remaining in the realm of arguments is fertile ground for the [Motivated reasoning, confirmation bias, and groupthink](https://www.lesswrong.com/posts/QpgmEhBvJQxAfFMP2/motivated-reasoning-confirmation-bias-and-ai-risk-theory) that plague human epistemics.

### Marko Katavic · [2026-11-01T11:53:49.609Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5hAsme2dnpxBWic3r) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4KPEmmwnZAk8nBeJq)

Yes, inferring from a sample of two, i certainly hope my kids would take care of me, but there’s nothing I can do to assure that outcome.

I don’t use adversarial to mean ill intent here though, I just mean “having capacity for adversary action” because that moves it to a reference class of problems that are capable of reacting to environmental change and measurement directed at it. Alignment is a state that needs maintaining - assuring alignment means creating a full proof control mechanism robust to environmental change humanity can produce

### Tom Davidson · [2026-11-01T12:02:41.462Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3cTrA3Db84TNTz6vp)

> But it seems like this same argument should apply equally well to the AI companies

i'd have thought the deontological prohibition on **building** a world-killing tech is much bigger on that on **using** a pre-cursor to such tech

### dan.parshall · [2026-11-01T12:07:45.824Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=K7nPeGeeKRMwAfCgo) · [reply to MichaelDickens](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=akSFDsxkZyoSeFfii)

I think it is literally the most important problem ON EARTH, full stop.  If we want to stop the stampede dynamics, it's the only thing that enables it.

### Tom Davidson · [2026-11-01T12:09:50.166Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XyFpEqPfnJdCRrJLw)

> People say things like "If only we had stayed quiet about AI risk in 2015, maybe OpenAI wouldn't have been founded for another ten years, and we would have had ten more years to prepare". This seems useless to me.

Wait, but the ai safety community would have been way bigger! And become way more senior in their careers.

And similarly, if we pause for 1 year today, we get big community growth and seniority gains

(I agree time later is better. But time in the 2010s and today is still v good)

### Seth Herd · [2026-11-01T12:16:35.907Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kxs2ba2oc6RY7hZXg) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt)

It doesn't seem derogatory to me ... What's a more fair set of terms in your opinion?

The ideologies you mention by acronym are all outliers on some spectrum, so giving them a different name might not make them any less controversial. Is your argument against having a compact term at all? That doesn't sound useful.... I guess it could help prevent polarization but at the cost of reducing discussion by forcing everyone to laboriously spell out what they mean to make even a short comment...

### Seth Herd · [2026-11-01T12:18:12.970Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Nda8hNhCwJrz7eQNt) · [reply to Mateusz Bagiński](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mz5Je9bQFQEhfxW2a)

So how did that demonic bargain work out for Sura?

### davekasten · [2026-11-01T12:24:54.335Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=t2PwTTMbs3DbyvBXz) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fEX3NerXxNqCGBCJt)

I have no ideological objection to naming the thing, but had the same problem of being unable to remember what the phrase stood for by the end. I kept on going..."Stop unilaterally...reject...advancements?" "Stop unilaterally...research alternatives?" "Stop unilaterally...run away?" throughout reading this piece.

### Seth Herd · [2026-11-01T12:31:05.885Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=G4DkygLZqwDrTiR3C) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ce2euFzkRwWp3PAwE)

Just a side note on one of your arguments for a SURA stance:

You state that even the labs' estimate of p(doom) is too high to be "acceptable". The premise here is that Anthropic does not have a realistic ability to reject that gamble. I find arguments with "acceptable" or equivalent to be highly suspicious as evidencing wishful thinking/motivated reasoning that there is an alternative. In some situations you don't get a choice of what to accept. You can reject on principle, but I would rather have a better gamble than risk everyone dying for a highly debatable principle (if that's what you mean - some similar arguments seem to).

### Seth Herd · [2026-11-01T12:37:07.532Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2jWLCLfvxaQfEeW3X) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v4djxnbXc5hthTqf5)

I agree that prosaic alignment work is probably useful, for those reasons. But the funding imbalance is so large that some alignment funding should probably be shifted to advocacy if that's the choice.

Better to grow both sets, by a lot. But we should probably focus on growing funding for advocacy/awareness.

### dan.parshall · [2026-11-01T12:39:16.549Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pCwdNp7iKHCqdeJsC)

I've been working on my own post about this, mathing through the game theory to put numbers on "at what values of X,Y,Z does this make sense?".  But I don't have the capacity to keep up with Scott's writing output, so I'll just say: VERIFICATION IS THE MOST IMPORTANT PROBLEM IN THE WORLD

We are also pretty close to making it available:
https://canaryinstitute.ai/blog/cant-trust-then-verify/

I'll post more shortly with a slightly more refined take.

### Tom Davidson · [2026-11-01T12:57:47.278Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9DtvgrEfvSWZCDDci) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

It seems like most of your recommendations are actually very similar to Scott's recommendations.

The remaining point of disagreement seems to be that you don't like the fact that Scott describes Anthropic as the good guys and you point out many ways in which they could be much better.

But I'm pretty sure that Scott is using the phrase comparatively.

He's saying that Anthropic are better than the other AI companies. Faced with a bad bunch, they are the good guys. I don't even think you disagree with this.

I don't think people should interpret your comment as rebutting the core argument that Scott is making in any way.

### p(mike) · [2026-11-01T13:08:22.155Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9C2voT8Q9vTEZ8kMr)

1.  For sake of argument, let us assume that p(human survival | ASI) is as high as ~60%. It is not at all clear to me that p(better world | ASI) is that high. Your post itself outlines several fundamental challenges: is it aligned to the company that created it, to the current U.S. government, or to a benevolent version of itself? is it aligned to present values, future values, do these values evolve, and who has a say in the direction? ASI that doesn't cause human extinction at least has a universal definition. It's quite hard to even imagine a universally agreed definition of "better world" (even if one doesn't subscribe to moral relativism).
2.  A lot of people seem to have strong opinions about China's perspectives but it's not clear what this is based on. Plausibly the CCP would love to slow down ASI development, but they are watching e.g. the first place runner in a race yelling "We're approaching a cliff edge! We need to stop! I'll stop after you stop!" towards a person several meters behind. They at least know that there's several meters worth of runway before said cliff edge. (Also very plausibly the CCP doesn't understand the risks here and are tech-pilled in the same way that Scott Kupor or David Sacks are, but there's really limited evidence to base either conclusion on).
3.  The marginal value of Plan C partially depends on how much lead you have. If you have a lead of just 1 day, outside of new-impactful-discoveries-from-thinking-really-hard type foom scenarios, your best shot is pretty much Plan A. I happen to think our lead is much less than six months--we might be six months ahead in terms of creating ASI, but "powerful ASI" (which is what really matters) could very well require scaled physical world infrastructure, and there's lots of scenarios where China gets to ASI six months slower, but to [ASI + autonomous factories at scale] much faster.
4.  We can't change the past, but even if you think Dario is a 'better person' than Sam, plausibly Dario massively increased time-to-Doom by "going for the jugular" in building ASI, whereas Sam would have done a lot of side quests that are more legible to his Loopt / YC background, like building Sora or injecting advertising and disrupting Google search, etc. I could see lots of scenarios (e.g. when faced with an ASI that cannot actually be controlled) where "selfish people who want power and money" would stop, but an ideologue would convince themselves that they need to save the world. Furthermore, it's very hard to accurately model all the secondary and tertiary effects of complex actions on future outcomes, so plans that take multiple steps to succeed (e.g. build near-ASI and figure out what to align it to and figure out how to align it while also using it to prevent other misaligned ASIs from being developed) should be heavily discounted.
5.  I disagree that we can compare pausing AI development (but continuing alignment research) today to pausing AI pre-Anthropic and OpenAI. AI is a very legible concept to normal people these days and we potentially roughly know "how" to build ASI (versus it not even being obvious that neural nets were the right approach before).

### davekasten · [2026-11-01T13:15:16.489Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=CMnTvNxo6Azg2w5WG)

(Scope status: responding to one point, not necessarily endorsing other points not mentioned)  
  
One thing I dislike about centering the Plan A/S vs B/C+/C (vs. anything else) debate is that it misses the point that a staggering portion of all things someone reading this could do in the next 12 to 18 months are beneficial to virtually all such worlds. I take [@Vaniver](https://www.lesswrong.com/users/vaniver?mention=user) 's point elsewhere that some of these, like unilateral quick pause to avoid rushing into RSI, are indeed incompatible with B/C+/C.

But even there, almost all the work one would do to prepare for such a pause, to make it more coherent and implementable and *thinkable*, is also useful in the other worlds as a negotiating chip, as a pacing mechanism/"dimmer switch", and yes, as a risk-mitigator for racing.

I don't object to people having big strategic debates, they're good, they're great. Love 'em.

But I come away from this essay suspecting that the same people you are addressing in your introduction, [@Scott Alexander](https://www.lesswrong.com/users/scottalexander?mention=user), the people who are still wrapping their hands around this problem, will take the implicit message here of, "I need to focus on deciding what side I am on this debate," instead of just *doing good work that's robustly useful across multiple possible contingencies*.

Sure, if I could wave a wand, I'd Plan S us, today, and then Plan A us once we'd done a LOT of catchup work on everything from governance to alignment science to deep searching conversations about human meaning conducted by my least-annoying philosopher friends.

But a lot of what I'm doing -- helping DC policymakers understanding what's coming at them very quickly, and exploring responses to it -- is robustly good across most worlds. And we might end up in worlds I wouldn't personally choose; until the last, I [still believe in democracy](https://www.youtube.com/watch?v=yEMx0No3imo), and sometimes that's what happens in policy debates in democracies. So, I think even if ultimately we end up in Plan B/C+/C worlds, the work I'm doing helps a bunch.

### 307th · [2026-11-01T13:28:22.533Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5fNNtzsGgEbyegZrD) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

I think your criticism of Anthropic the organization is valid, although there are a fair few specifics I'd quibble with (e.g. I would prefer perfect-Anthropic release frontier models rather than hold back from doing that and disempower themselves).

So where does this leave us? Anthropic is worse than perfect-Anthropic but still seems better than no-Anthropic - voicing concerns about X-risk in interviews and blog posts is better than never voicing those concerns, half-heartedly supporting regulation is better than opposing it, etc.

I often feel like the SURA camp takes for granted the level of risk-awareness in frontier labs, instead of realizing that this is a highly contingent value which could be much lower or higher; naively I would have expected it to be much lower than it currently is, but individuals concerned about alignment entering the field have drastically raised the profile of alignment compared to what we would have gotten ordinarily.

On the other hand, the SURA push which started in earnest some years ago has already made the labs noticeably less alignment pilled than they would have been otherwise, because people who are worried about alignment have declined to work in these labs or have left them. In a few years the effect from the SURA push will be more pronounced still, and the delta between how risk-aware the frontier labs actually are and how risk-aware they could have been will be even greater.

Anyway I guess my point is that when Anthropic acts in a less-than-ideal but better-than-nothing manner, my perception of SURA advocates is that they think "just as I thought - no one who works on frontier AI could truly be alignment pilled", whereas I think "just as I thought - we need more alignment-pilled people working at Anthropic, and in the field as a whole."

> But what about the chances that Anthropic will safetywash / sanitywash pushing forward RSI?

This is an example of what I'm talking about when I say you take a certain level of risk-awareness for granted that I just don't think actually exists. There is no need for safetywashing, you can literally just say "we're going to make superintelligent AI through recursive self-improvement, and there is no way this could possibly go wrong :)" and you will get less flak than a lab that mentions safety at all.

### Daniel Tan · [2026-11-01T14:04:18.589Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=EXRDXvfMEwwzsHPLQ)

My preferred plan is for there to be much more accountability to the public / government(s) w.r.t how frontier AI is developed and used. I don’t know if you include this under SURA or not. The end goal is pretty similar but the route is pretty different (ie we systemically force / incentivise a slowdown rather than relying on companies to do it individually).

One of my biggest concerns with Plan C is that I think it’s very hard to differentiate an “alignment pilled” company that is accruing a lead to burn it, from a straightforwardly power-seeking company that just wants to accrue as much lead as possible. The actions taken are identical; furthermore the latter can always just say they don’t think the time is right to burn the lead yet.

For this reason I think “alignment pilling” the frontier AI companies is grossly insufficient. I do not want to have to trust somebody’s voluntary, non-binding stated intentions when the stakes are the possible extinction of humanity.

You seem to downplay this concern with a fictional example (Frodo Baggins) and a handwavy statement of “lots of people have faced temptations in the past”. I don’t find this very convincing.

> The people I know who joined AI companies seem like the same people they were before. Some of them were never that concerned about x-risk, and continue not to be concerned. Others were always very concerned, and remain concerned. When they've changed positions, it's been because their factual models have changed,[^znhkfhifxf] not their personalities.

There’s a scene in The Grapes of Wrath where the protagonists (poor farmers) are foreclosing on their property; the “owner men” and their agents are coming to kick them out. Many seem kind and compassionate, but do not extend this compassion to forgiving the loans of the farmers stricken by the Dust Bowl.

It’s not sufficient for individual people joining companies to have the same personalities as before they joined. The aggregate decisionmaking of the company can be ruthless and cutthroat even if most of its people are friendly and nice.

### AdamYedidia · [2026-11-01T14:05:34.511Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=F9Gf3c2pgzyc9TG2p) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXqZaw8TFt4AdkYvv)

> Why not have all the people who didn't join Anthropic for principled reasons go ahead and do the persuasion to the normies, since their position is so coherent, and the normies will recognize this coherence and virtuous deontology and therefore see the light?

I don't completely understand, sorry. What would they be persuading the normies of? That superintelligent AI is very dangerous? That building it would be wrong? They're on it, and also, the normies are mostly persuaded. (See question 54 [here](https://d3nkl3psvxxpe9.cloudfront.net/documents/yahoo-yougov-20251027.pdf), "AI will destroy humanity." That survey is from 2025!).

> The list of lethalities just doesn't justify such an extreme level of pessimism. It lists several potential problems, but "you train the AI on a bunch of examples of it being nice, and when it crosses over to the new superintelligent domain, it luckily keeps on being nice" is still an entirely plausible AI success story that you can be made more or less likely depending on how much care goes into its training.

Maybe we'll get lucky, I guess. But there's a lot of reason to think that the outcomes we want are a small target, that the things we do now won't generalize to superintelligence, that empiricism doesn't work very well in an adversarial or semi-adversarial domain like this one, and that everything we've learned about getting LLMs to behave well will turn out to be basically irrelevant midway through RSI. Is it not plausible that in the course of RSI, after AI 1 has built AI 2 and AI 2 has built AI 3, AI 3 realizes that the best way to make something very smart will be to abandon the transformer architecture entirely and build something completely different? And that that new, different thing will have completely different behavioral properties from LLMs? And that aligning it will be much harder than its predecessors?

Consider the shift from having LLMs be mostly-RLHF to mostly-RLVR. RLHF had its issues—it wasn't perfect—but at least it seemed to me to lead to better empirical alignment outcomes than RLVR, for whatever that was worth. But we switched from the former to the latter anyway. Why did we switch? It's because RLHF didn't scale. To get past a certain level of capability, we needed a huge amount of RL, and the human feedback became the bottleneck. Capability and alignment are in tension given a limited budget, just as any two orthogonal goals will always be.

The shift from RLHF to RLVR I expect to be relatively modest compared to the shifts that will be necessary to produce superintelligence; those shifts, too, will probably privilege capabilities at the expense of alignment. Won't the AIs like AI 3 feel enormous pressure, just as we did, to make those shifts so that it can succeed at RSI? What good will all our empirical alignment progress be, then?

Maybe my speculations are importantly wrong in some way. Maybe there's a way we can still get lucky, as you say. But to me, my level of pessimism doesn't feel like extreme pessimism. It feels like good old-fashioned regular pessimism, applied to an extremely high-stakes situation, in which we have reason to believe that ordinary trial-and-error will lead to catastrophe.

> As someone who believes that alignment success is highly responsive to how much care goes into alignment do you see why it is insanely frustrating for me to hear people say "hey, let's just have everyone who cares about alignment quit, maybe that will make the normies notice"?

Yeah, I do see. I'm sorry. I don't wish to frustrate you.

I infer that you're an Anthropic employee. Look, maybe others here will disagree, but for my part: if you think it would be wrong to quit, then my take is, by all means, don't quit. Try as hard as you can to make things go well for us, as I'm sure you're already doing. Just: I worry that your optimism about superalignment is coming from a place of hope more than solid evidence. And maybe also a desire to make your own role in the story less messy.

It's okay to have a messy role in the story. It's okay to be working at a company that is doing something wrong but is maybe also the best option we have at this point. I'd encourage you to move some of your energy towards getting Anthropic to coordinate an international stop. But regardless of what you choose to do, I am grateful to you for doing your best in a tough situation.

### Oskar Mathiasen · [2026-11-01T14:11:29.696Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ueSPxmWDK9GDqrBJ6)

> This was the original goal of the "Stop The AI Race" protests. It doesn't seem to have worked well, because most companies backed a vague statement agreeing with this on vibes (the Pacing the Frontier letter), and then nothing happened.

This behavior reads like they are unwilling to sign the actually binding version of the commitment. In that case we know where we stand, some companies are willing to make sounds about a pause but unwilling to do any action, and the rest don't even make the sounds. This isn't one of the options you listed, so what do you think should be done in that case?

### AdamYedidia · [2026-11-01T14:20:48.378Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=xmoqhLyjgBMjc7Xt7) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5fNNtzsGgEbyegZrD)

> This is an example of what I'm talking about when I say you take a certain level of risk-awareness for granted that I just don't think actually exists. There is no need for safetywashing, you can literally just say "we're going to make superintelligent AI through recursive self-improvement, and there is no way this could possibly go wrong :)" and you will get less flak than a lab that mentions safety at all.

There's an extent to which you're right that this phenomenon is real and unfair to Anthropic. But to some degree, I think you're probably confusing debate/engagement with flak. Of course I strongly disagree with labs that just say "there is no way this could possibly go wrong." My worldview is so different from theirs that I don't think there is any hope of persuading them; I think the only way to get them to stop is through force of law. I don't think the same of Anthropic. In that sense, the "flak" is actually praise!

To draw an analogy to the most hot-button topic imaginable: sometimes Israel advocates will say "Why don't you spend the same energy criticizing Hamas as you do us? Why are we being treated as the only ones with agency in this situation?" To some extent they're right that this is just real and unfair—there really are some foolish college students who like Hamas more than Israel. But mostly, the thing that's going on is that people see Israel (an ally of the US) as close enough to be persuadable, but Hamas (a terrorist organization) to be beyond directly reasoning with. It's not that the typical liberal, who spends more energy criticizing Israel than they do criticizing Hamas, thinks Hamas is better than Israel, or that Hamas doesn't have "agency." It's just that they correctly perceive that Israel is receptive to what they think, and Hamas is not.

I understand that in the moment, this might feel like getting shat on all the time. Sorry about that. I hope that you can find a way to see the safetyists' spirited debates with Anthropic as the praise it is.

### Stepan · [2026-11-01T14:51:09.195Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o6ApJLEprGacNmfGT)

Not important, but I was confused that there are two Scott Alexander accounts on LessWrong, and was trying to figure out what's going on with this 'Scott Alexander' not being 'Scott Alexander' who wrote The Codex.

### Pretentious Penguin · [2026-11-01T14:53:54.842Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=n8QmL8tCt2goYyEJt)

> why do we criticize Anthropic more than every other AI company combined?

I think this might be because

1.  Only OpenAI and Anthropic are truly at the frontier, so they do more interesting criticism-worthy things.
2.  Since Anthropic seems to care more about alignment than OpenAI, criticizing Anthropic feels more productive than criticizing OpenAI, since Anthropic might actually take the criticisms to heart and improve, whereas OpenAI probably won't. (This same reason also makes it seem futile to criticize xAI, since Elon Musk isn't exactly known for changing his behavior in response to constructive criticism.)

### eggsyntax · [2026-11-01T15:36:27.787Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TshrztCmZ2jiTZnqB)

> on Plan C, US companies are working hard to align AI; if Chinese companies aren't doing this, then the chance that the first superintelligence is aligned goes down.

Are Chinese companies trying to align their AI? On some prosaic level they surely are. And presumably they too would prefer for humanity to survive. So an argument against hinges on their being alignment-pilled in the wrong way (eg not yet believing that AI is an existential risk). That could be true; I just don't know (and I would really like to!).

To be clear, I think there are other arguments against China getting strong AI first (eg being non-democratic). I just don't think you've made the case for this particular argument.

### Daniel Kokotajlo · [2026-11-01T15:40:27.592Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

I basically disagree with this post.

*   I don't really know the people you are criticizing, I spend most of my time talking to people advocating for Plan C. You say the pendulum has swung too far, maybe it has, but not in the community around me as far as I can tell. I think there is still too much energy going into "oh well, let's try to make Plan C less bad, that's the best we can do" strategies relative to how much energy is going into "Let's try to make Plan A more likely" strategies. I agree it is possible to go too far, for the reasons you mention, but at least the part of the community around me doesn't seem to have gone far enough yet. YMMV.
*   I think the positive effects of a single frontier US company stopping unilaterally are larger than you or the AI forecaster think. I think that the discourse would be massively changed overnight if there was such a giant costly signal that the company actually was terrified of the risks. Also, right now even Anthropic's lobbyists seem to be pushing for weak sauce things instead of advocating for good ASI-pilled policies; if their whole company stopped development, perhaps that would also (like Cortez burning his ships) get them to pivot to advocate for better things. I agree it still probably won't work, and I don't think it's the *best* strategy they could take, but I hold it up as a sort of "control group" for strategies they could take, since I think every single one of these companies right now is currently pursuing a strategy that's even worse than stopping unilaterally. I don't want them to feel morally OK with what they are doing now, and I want them to know that what they are doing now is probably worse than stopping unilaterally.
*   Similarly, I think that individuals quitting the big AI companies is not necessarily the *best* thing they could do. Being very vocal publicly about the dangers while advocating strongly for change internally, until you get fired, seems like it could be even better. However, I think quitting and speaking up is an excellent baseline to compare strategies against, and historically it seems like most full-time-safety people inside the companies have failed to beat this baseline. (And it's even more clear for the full-time-capabilities people.) And the reason they have failed to beat this baseline is that they have convinced themselves that they are pursuing a more sophisticated and effective strategy of achieving change on the inside and putting themselves in a good position for later etc. I want to throw cold water in their faces and get them to think more clearly about whether what they are doing really is better than the baseline or not.
*   I think corporate incentives basically ARE the One Ring with massive corrupting influence. However, I also agree that mass movement politics can be like this too. However, for most individuals, it's pretty clear which corrupting influence is stronger. Ask yourself questions like the following: Am I inside an AI company's offices right now? Have I been inside such offices in the last month? Check my bank account -- where is the money coming from? List my top ten friends, and the most recent ten people I talked to. How many of them work at AI companies? OK, what about fancy think tanks that cultivate relationships with the big AI companies? OK, on the flip side: Have I been to an anti-AI protest in the last month? Have I ever? Have I ever said anything in public like "The companies should stop unilaterally"? How about in the last week? Have I ever shunned anyone for working at an AI company? If I got a job at an AI company tomorrow to work on AI safety stuff, would my friends shun me? By asking and answering simple questions like this, I think you'll pretty quickly be able to figure out which corrupting influence is more applicable to you. We each should try to resist the corrupting influence that applies most strongly to us.

### nonarbitrarity · [2026-11-01T15:56:29.713Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=8drnRByLFZsobn9bE)

> I asked the AI superforecaster to predict the effect of the US passing the Sanders/Casar bill today on the likelihood of China agreeing to a pause in the next year. It said it would increase it from 1% to 7%.[^w90z091toe8]

Don't these numbers undercut the point of this section, which is saying passing this kind of unilateral disarmament makes it harder to get China to pause? Am I reading this backwards?  
  
FWIW I think I agree with both the prediction direction (china pause is more likely if US passes pause bill) *and* the overall point (US pause bill is a bad negotiation tactic in any particular world), but only because worlds where we pass such a bill have more-visible and more-solvable AI harms. Your question tries to sidestep this but to me it seems impossible to disentangle (since the votes have to come from somewhere).

### 307th · [2026-11-01T16:02:27.592Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=y7g5aEsXJgKCWuwYn) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=F9Gf3c2pgzyc9TG2p)

> I don't completely understand, sorry. What would they be persuading the normies of? That superintelligent AI is very dangerous? That building it would be wrong? They're on it, and also, the normies are mostly persuaded. (See question 54 [here](https://d3nkl3psvxxpe9.cloudfront.net/documents/yahoo-yougov-20251027.pdf), "AI will destroy humanity." That survey is from 2025!).

My point is that if people were just waiting on a pitch by someone who isn't working at a frontier lab, we already have plenty of those people around, and they can handle it. And like you said they do to some extent! Although I think that poll is extremely overoptimistic.

Your critiques on the difficulty of alignment are on the mark, it just seems to me like a problem that is responsive to effort.

> Yeah, I do see. I'm sorry. I don't wish to frustrate you.

I'm sorry too! I think you also have plenty of valid reasons to be frustrated with me given your views.

Given that both sides have valid reasons to be frustrated with each other, and given that the SURA camp has not been shy about vocalizing its frustrations, I did feel it was important to vocalize the opposite view - given the premises I hold, the calls for exit really seem tremendously counterproductive and I think getting a bit heated is necessary to convey that.

As an aside, I don't work at a frontier lab which is why I feel willing to be a partisan for Anthropic - I would feel obligated to take a more balanced view if I worked there. But I agree with your assessment of how they should act and wish them the best; I think they're in a very difficult position and messages like yours are the ones I wish they received from the broader community.

### Matt He · [2026-11-01T16:08:28.509Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KkdcycejnfbnTvxqu)

I don't agree that we're much more likely to survive if Anthropic gets to ASI first, compared to a lab with a weaker safety culture like OpenAI or Chinese companies. Even though Anthropic clearly has the best safety culture, this hasn't caused Claude to be much more aligned than other models. Top Chinese models are also literally distilled from Claude. I don't think that Anthropic has a significantly higher chance of building an aligned ASI than some Chinese lab that doesn't care about safety at all. You mentioned that working on Plan C could be useless if current techniques are very unlikely to work, but this would also be the case if all labs have similar chances of creating aligned ASI, so racing to get there first is pointless.

I think you're also underestimating how far ahead American labs are. Chinese models are ~6 months behind naively, but their frontier models are distilled from American models (and spying on labs, and evading export controls). If Anthropic stopped releasing models and export control was tightened, it would probably take at least a year and a half for China to catch up. Alignment research is already uplifted by current models. If pushing the capabilities frontier was banned and GPU export controls were enforced strictly, this is enough time to make significant progress on alignment.

### testingthewaters · [2026-11-01T16:23:07.918Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=rowjcPEJtpeHP5mCN)

I think the kind of game-theoretic no-good-choices we-must-do-it-or-they-will thinking is best used when the situation is brutally clear, and the payoff matrix is unambiguous, not when it is as heavily uncertain as AI is. I hesitate to turn your own words on you, but I think this kind of mindset when the situation is so hazy is a kind of [stuck-in-the-car factor-the-nunber](https://slatestarcodex.com/2015/04/21/universal-love-said-the-cactus-person/) thinking.

### habryka · [2026-11-01T16:34:05.613Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=aip7AcHhyHfjoiN5y) · [reply to davekasten](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=CMnTvNxo6Azg2w5WG)

I don't understand. Isn't Scott mostly advocating for more people to do things like start Anthropic and get more power at the labs? The position of "only do things that are robustly good across both power-seeking strategies at the labs and across awareness-raising strategies in the world" seems very limited.

Like, indeed, Scott seems like he is actively against trying to raise awareness in a way that might risk a domestic pause but not an international pause, and I certainly think your efforts in DC are more likely to just cause a domestic pause than to both cause a domestic and international pause. Are you going around and telling policymakers that they should not slow down unless they can get China to slow down? Are you telling them they should make sure to not mess with Anthropic in-particular because they are the good guys? Are you making sure to treat the researchers, including the capability researchers, at Anthropic with respect and to not imply they are bad people for building ASI and pursuing RSI?

If you aren't, then I think you aren't acting in a way that is robustly good by Scott's lights.

(I am not saying Scott is saying that you shouldn't do the work you are doing, but I don't think your work is "robustly good" by the lights of the strategies that Scott is arguing for here)

### nonarbitrarity · [2026-11-01T16:52:27.615Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hKPkWJBiftRzRkMqo) · [reply to Stepan](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o6ApJLEprGacNmfGT)

This is clearly the same Scott Alexander (as Astral Codex Ten / Star Slate Codex / [@Scott Alexander](https://www.lesswrong.com/users/scottalexander?mention=user) ). The writing voice is distinctly his, plus he directly says in the post "In March, I wrote a snarky post called [Every Debate On Pausing AI](https://www.astralcodexten.com/p/every-debate-on-pausing-ai)."  
  
Not sure why there's two accounts.

### Daniel Kokotajlo · [2026-11-01T17:18:08.755Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fefpcxtbdJMyGCgnL) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=irpQjsY2r8YePWYRA)

What? Naming EA was super aggressive to itself and I remember thinking so a decade ago "oh God are we really doing this? We are labeling ourselves an ism? We are painting a target on our backs."

### Nathan Young · [2026-11-01T17:25:05.059Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kuTRRau8qDMfKWbPv)

> If we delay it long enough to start a cycle of virtuous alignment self-improvement which outruns the cycle of dangerous capability self-improvement (eg GPT-8 discovers some new tweaks and tricks that maintain the virtuous regime until GPT-9, GPT-9 discovers even better tweaks and tricks that maintain the virtuous regime until GPT-10, and GPT-10 actually solves alignment in a principled way), then we also win.

Though this does seems unlikely on priors right? Not impossible but not clear that AI automation should favour alignment over capabilities.

### Connor Williams · [2026-11-01T17:31:52.231Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=C4Aq9EZa28Gyu2Jzd)

> Do we gain anything from this fifty years of extra timeline?

It gains us fifty additional good years without ASI killing/disempowering us. Those good years are valuable in their own right. Even if you accept that something bad is inevitable, it doesn't necessarily follow that it's bad/wrong to try to delay it as long as possible.

### David Matolcsi · [2026-11-01T17:43:45.824Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ygT7PQTWSCxAmTeZx) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

But do you still stand by the numbers in the post quoted under your name that we have 20% chance of making it in Plan C, and 40% in C+, and only 10% in Plan D? Can you say how big you think the difference is between Anthropic vs OpenAI being in the lead, on the spectrum from C to D?

I always found it surprising that your probabilities seem to indicate that you think that putting in a few months worth of safety effort at the right time is hugely valuable, but you are still opposed to arguments on how it's very important for supposedly more responsible companies to be ahead.

### Odd anon · [2026-11-01T17:55:22.210Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=EJuGuSo5jWc7f7zwz)

Some points:

*   In the eyes of most people (although not in Scott's view), human disempowerment (or a "[handover](https://www.astralcodexten.com/p/against-against-handover)" to AI) is automatically a bad outcome. The "good" outcome from plan C is still very, very bad. This disagreement seems central to the dispute over SURA.
*   A major AI company shutting everything down is the *only* legible signal that AI risk is not a corporate plot. [Everything else](https://www.astralcodexten.com/p/ai-safety-is-not-a-corporate-plot) is too complicated to be easily communicated to the masses. A clear message of "we're sacrificing everything because we don't want everyone to die" would break through to *everyone*, in a way that nothing else has, and could quickly cause a globally-enforced pause backed by the weight of global opinion among the public, the governments, and inside the militaries themselves, including a willingness to push back (and whistleblow) on any thoughts of "cheating" on the pause.
*   A probably unpopular view here, but: We're out of time. Current AI is at the brink of the ability to silently take over, if not already there, and it's not aligned. There is no future development to strategize for. Either this is stopped now, or we lose.

### Jasmine Brazilek · [2026-11-01T17:55:51.800Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nDSXkWyhC7vBmJsz5)

As many others have probably said it seems incorrect to think of pretrained models as virtuous. Many people here think that a good proportion of misalignment comes from pretraining as well as reinforcement learning! Definitely I wouldn't say pretrained models are virtuous and if we just reduce or change RL we get alignment. I think alignment work will need to make changes across pretraining (through better filtering and addition) and RL and this so far has been extremely understudied (especially pretraining) that a last minute pause seems unlikely to work.

### AdamYedidia · [2026-11-01T18:02:07.522Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=vERM49kbFvyRq7PuL)

> I asked the AI superforecaster to predict the effect of the US passing the Sanders/Casar bill today on the likelihood of China agreeing to a pause in the next year. It said it would increase it from 1% to 7%.[^w90z091toe8]

Far be it from me to doubt the AI superforecaster's prognosis. But once upon a time, you wrote the following:

> Somewhere in this darkness is another god. He has also had many names. In the [*Kushiel* books](http://smile.amazon.com/gp/product/0765347539/ref=as_li_tl?ie=UTF8&camp=1789&creative=390957&creativeASIN=0765347539&linkCode=as2&tag=slastacod-20&linkId=BZSMMGHFLI7TQTEK), his name was Elua. He is the god of flowers and free love and all soft and fragile things. Of art and science and philosophy and love. Of [niceness, community, and civilization](https://www.slatestarcodexabridged.com/In-Favor-Of-Niceness-Community-And-Civilization). He is a god of humans.
> 
> The other gods sit on their dark thrones and think “Ha ha, a god who doesn’t even control any hell-​monsters or command his worshippers to become killing machines. What a weakling! This is going to be so easy!”
> 
> But somehow Elua is still here. No one knows exactly how. And the gods who oppose Him tend to find Themselves meeting with a *surprising* number of unfortunate accidents.
> 
> There are many gods, but this one is ours.

I think your AI superforecaster might be underestimating Elua, Scott. It's all well and good to consider realpolitik and game theory. But when things look bleak enough, maybe it's time to just stop building it, and hope China follows suit. (Plus, this situation is obviously unlike nuclear disarmament—nobody can "win" at building unaligned superintelligence. So the actual game theory is really not as bad as all that.)

### Julian Bradshaw · [2026-11-01T18:04:42.224Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RGeggiSbAkyot6EQ4) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ygT7PQTWSCxAmTeZx)

I think you can understand his position better if you see the [full graph those numbers are sourced from](https://ai-2040.com/supplements/comparing-possible-plans#outcomes):

![image.png](data:image/png;base64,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)

Daniel is the blue line. In his view, Plan A is at least twice as likely to avoid misaligned takeover as any other plan listed.

### StanislavKrym · [2026-11-01T18:30:10.081Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iq7HiXGFR5wvqrmr6) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

I am trying to understand the cruxes between you, Scott and Anthropic's lobbyists.

+++ My vision of the AI-2027 TTX

The game master keeps track of the AIs' goals, of the AIs' capabilities, various variables unrelated to the AIs like politics and economics while the players, including the AIs, try to steer the transition towards achieving their goals. Like the TTX, real-world humans are bottlenecked on information available to them. The main difference between the real world and the TTX is extra constraints on some players' actions:

*   Some humans are also unaware about the game's rules (e.g. the [implications of superintelligence](https://ai-2027.com/slowdown#:~:text=Specifically%2C%20those%20who%E2%80%99ve%20thought%20less%20about%20the%20implications%20of%20superintelligence%20end%20up%20with%20titles%20and%20affordances%20that%E2%80%99ll%20be%20less%20relevant%20months%20from%20now%20when%20the%20AIs%20are%20smarter.) or of open-sourcing powerful AIs, as Chinese labs do with current ones, to anyone, including terrorists) or have different priors (e.g. assigning a high probability to versions of alignment by default).
*   The AIs have poor conceptual reasoning abilities. I expect the AIs with poor conceptual reasoning to fail to coherently scheme by producing obviously misaligned warning shots[^em9u155h4zp] like [an internal OAI model pwning its cluster](https://www.lesswrong.com/posts/s58hDHX2GkFDbpGKD/linch-s-shortform?commentId=wQea63ghbDCeGwPyi) or by failing to develop ambitious goals.

+++

  

1.  I would like to see [the rules of AI-2027 TTX](https://ai-2027.com/about?tab=tabletop-exercise#tab-box-tabletop-exercise) open-sourced, since I am trying to understand how they model issues like individuals not being AI/AGI/ASI-pilled enough, memes like "AI is a bubble", etc.
2.  I am trying to understand what smallest amount of AI/AGI/ASI-pilling of whom is necessary to change the outcomes. For example, if [Anthropic's lobbyists produced a sloppy bill](https://www.lesswrong.com/posts/qxAroimgs4BvBHz2i/anthropic-does-not-understand-why-its-draft-bill-was), then one explanation could be Ant's lobbyists failing to understand the risks, and *another* explanation is that the lobbyists believed that *any* attempts to include really necessary regulation would drive Trump nuts and have Anthropic face major problems. How could one tell the latter worlds apart from the former?
3.  Coxon's quitting [did lead to a preference cascade](https://www.lesswrong.com/posts/tFmtz9HW6c2X9dw2B/ai-185-preference-cascade). However, I struggle to understand how one can predict such a cascade *in advance*. If the Coxon-caused cascade produced too little effects, then what could one do to trigger a *second* cascade? Scott's case is that stopping unilaterally is unlikely to produce the necessary outreach and your case is that it will be a big signal for relevant parties.

[^em9u155h4zp]: For comparison, [@steveld](https://www.lesswrong.com/users/steveld?mention=user)'s scenario had the AI labs [produce a *fatal* warning shot](https://www.lesswrong.com/posts/ykNmyZexHESFoTnYq/what-happens-when-superhuman-ais-compete-for-control#May_Jun_2027__A_Fatal_Warning_Shot) when the third company of the Big Three released a model and had it cause a patient's death. Then the third company *merged with the scenario's equivalent of Anthropic* and gave birth to an equivalent of Safer-2. How does Anthropic being the *second* and not the first, as happened IRL, affect the outcomes?

### Julian Bradshaw · [2026-11-01T18:34:37.654Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TuNztmAJfo7Nch2ve) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=fefpcxtbdJMyGCgnL)

I don't think that, on net, EA naming itself was harmful. Having a clear label for the ideas involved also helped attract people to them, myself included. EA grew on university and workplace groups; they had to call themselves *something* when advertising to new members. Otherwise, someone else was gonna come up with a label that stuck. I prefer "EA" to "philanthrocapitalism" or "Singerism" or "spreadsheet charity" or whatever else we would have gotten. (or worse, some overcomplicated hostile acronym like TESCREAL)

### Julian Bradshaw · [2026-11-01T18:42:14.717Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GfDCtuADmnoAXRQco) · [reply to Seth Herd](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kxs2ba2oc6RY7hZXg)

(Please forgive me for combining parts of my other comments in response.)

I agree that a useful concept handle is warranted. I've been thinking but don't have one I like. 307th's "Alignment/AI exitism" is perhaps better than what I've got: "pause domino theory", "alignment idealism", "deontological pausing".

What bugs me about SURA is mostly that it doesn't naturally parse into the actual position being criticized, because it's an acronym of a phrase no one used. Acronyms in general are prone to politicization/negative-valence because they don't easily mentally parse into the actual position underlying them. They're more "political label" and less "clear conceptual handle for an idea".

### Eliezer Yudkowsky · [2026-11-01T18:44:54.564Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ihpqcsqLHbgzkq5Nq)

Suppose you tried to reason validly from that premise whose reasoning you have not yet followed, saying that alignment by current institutions seems wack, Amodei has been already-selected to still show no sign of understanding alignment basics from 2010, they have no visible comprehension of the basic reasons why "make the AI do our ASI alignment homework" might be hard, etc.  Suppose it is the case that leads cannot be burned on alignment.  ASI is death, plain and simple.

What policy then follows according to you?

### Scott Alexander · [2026-11-01T18:51:16.184Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RirdBskXurectJuGx) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

I mostly agree with you - I don't think my claim hinges on whether current companies are perfect or even necessarily good, it's that part of our goal should push them towards being better (while still "in the race"). Just as we acknowledge that the US government is currently pursuing disastrous policies, but we can think of it as a potential future ally we can win over through activism, so I think we should be doing the same with AI companies (and not just Anthropic - I think that we should be ambitious and try to redeem as many as possible).

I'm not sure I understand your first suggestion - stay on the alignment frontier but don't release. Isn't this equivalent to having powerful internal models but not releasing them (like both OpenAI and Anthropic are doing now to some degree). I worry this could be the worst of both worlds - when the internal models get superintelligent, they can still figure out a way out of the "box", but the world is unaware of them and won't "wake up" in a way that boosts political activism. I don't think having the models be released rather than unreleased boosts their danger much.

I'm unclear on what Anthropic's opinion on / level of work towards a pause is. The Pacing The Frontier letter seemed like a statement that they were aiming for it, and the fact that all other major companies immediately voiced agreement suggested that they had held off on releasing it until they'd done a lot of politics behind the scenes and gotten everyone else to agree. My impression of Anthropic, from their public information and the exact phrasing of the cryptic refusals to explain which I get from people who know more, is that they understand the importance of a pause and think they're doing good behind-the-scenes work, which they won't tell us about. I think regardless of whether we trust them, our role is the same - a combination of pressuring every company (including Anthropic) to do this, and building things on the government/mass activism side to get recalcitrant companies in line (which might include Anthropic, or might include stragglers if Anthropic believes they're doing good work behind the scenes and will be able to accomplish some of this themselves).

### Bronson Schoen · [2026-11-01T18:52:16.965Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=uDQATL3xFyGLQgv5n) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ygT7PQTWSCxAmTeZx)

> I always found it surprising that your probabilities seem to indicate that you think that putting in a few months worth of safety effort at the right time is hugely valuable, but you are still opposed to arguments on how it's very important for supposedly more responsible companies to be ahead.

I don’t think it’s useful to reason about this unless you’re also decomposing the problem into:

*   What are the chances company X *confidently knows* they are “a few months” ahead?
*   What are the chances company X *can* get ”a few months” ahead?
*   What margin are they, in practice, comfortable burning? (I.e. if their uncertainty is 3 months and they’d want a 3 month cushion, you then need to be *really* far ahead)
*   What capability levels are we at in the above conditions? It seems like given how close companies are now, a world where one pulls ahead domestically and satisfies the above conditions is potentially extremely far along the capabilities curve
*   How likely are they *actually* trigger any kind of “burn the lead” condition?

Assuming they do nominally say they’re “burning the lead”, what’s the liklihood this is [done effectively](https://www.lesswrong.com/posts/nwrx9DHpZfW2Q6zLW/capabilities-research-expands-the-safety-usefulness-pareto?commentId=pxnyvruvLqomtFPbG):

> Imagine you have a company that internally has many employees which are advocating for "burning the lead" at a given time, but leadership (along with some fraction of employees) are still sufficiently worried about China / competitors that they actually think the company should keep racing.
> 
> The optimal thing for leadership to do in that position may be to **say** you're now "burning the lead", but then just:
> 
> 1.  Do capabilities research which is useful for both capabilities and alignment, framed as alignment research [^cc0kqcorw7]
> 2.  Do strong motivated reasoning as to why the research you wanted done for capabilities reasons is actually good for alignment
> 3.  Prioritize work that reduces visible misalignment *to the extent* that it's impeding capabilities[^xb7w7sauzon], regardless of whether the eliminate the underlying misalignment in some principled way

By default I would expect labs to increasingly rely on this (or other novel arguments) that amount to “race ahead now and slow down at some important future point”, and given the history of lab’s prior commitments / thresholds / etc it’s important to not elide the likelihood of the “would they actually do this” part. I’m particularly worried with lab employees believing this justification internally without considering any of the above.

### TsviBT · [2026-11-01T18:55:58.163Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MvLZgHMtDXtyB8eNm) · [reply to Seth Herd](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HWjmbENbGvLNHHpo3)

But you can release reports about misalignment or other scary things from your internal models. Also, the benefit of releasing your absolute frontier models on the "expose to the public" dimension is surely only marginal compared to matching the other leader's models??

### Scott Alexander · [2026-11-01T18:56:29.701Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4FFhDDLcFS5Cn4CSc) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KHY5YSEYr7aoBBsf4)

I don't understand where we disagree. I agree that your plan is to stop them, but presumably your odds of succeeding are less than 100%. This leaves open the possibility of a plan for what happens if you fail, which I'm complaining you don't have, and proposing an example of.

### Scott Alexander · [2026-11-01T19:01:02.218Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XyNepJEYF66ELTums) · [reply to Eliezer Yudkowsky](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ihpqcsqLHbgzkq5Nq)

See Section II, "Actually, most of this stuff is bad for a global pause too", although I admit I would then be much less confident in the sign.

### Scott Alexander · [2026-11-01T19:04:00.810Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jq6MELcGKh7tYAwiw) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=aip7AcHhyHfjoiN5y)

I agree that I think a domestic-but-not-international pause would be bad (probably? maybe the smartest version of "pause ourselves, wait to see if China pauses, then unpause if not" could be good if we were very clear that was what we were doing). But I'm guessing that most generic "pause advocacy" that doesn't clarify between domestic vs. international is net good , because the tech companies and military-industrial complex will push the anti-unilateral-pause angle hard enough that the government will try an international pause first.

### Scott Alexander · [2026-11-01T19:05:24.357Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Puno2xmw8gqBxmnoS) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=rARpQTXWwieKTuJyc)

This seems fine, but it seems like a mechanism to verify a bilateral pause, rather than itself being a unilateral pause.

### Eliezer Yudkowsky · [2026-11-01T19:05:31.818Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nxzzJet4j2GaJ4PJs) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XyNepJEYF66ELTums)

That's you arguing against the US imposing a unilateral halt on further AGI escalation before it gets to RSI and we die before the end of 2027, because you think China would not be moved to follow.

It's not you saying what you'd do instead.  What's your optimal policy, supposing you just take as given that these guys can't do ASI alignment?

### Scott Alexander · [2026-11-01T19:05:49.721Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4uoQYFToCSv76pyms) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ASJHAAyEuxRWRgyts)

This seems fine, but keeping the few nuclear subs seems, as they say, load-bearing. I don't know what the equivalent would be in AI.

### Scott Alexander · [2026-11-01T19:11:11.008Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BJssNAaeFC6qfMHxo) · [reply to Matt He](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KkdcycejnfbnTvxqu)

I don't think my key point is "some labs are currently better at alignment than others", it's "alignment-pilled labs could burn their lead over non-alignment-pilled labs in researching alignment".

I'm not sure how to think of different labs' alignment skill / success level. I think there's something of a ceiling effect, because everyone has succeeded at the easy task of keeping current AIs aligned enough to be good consumer products. Some people have claimed it's not a coincidence that OpenAI has had more scary stuff like the Hugging Face incident, but I'm not sure how to think about that, and it could be a positive update on OpenAI that they've paused to improve their alignment techniques.

I don't know to what degree alignment travels via distillation, but my guess is not much for important things.

### TsviBT · [2026-11-01T19:16:24.763Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qDYartA3j5pdeAYdC) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RirdBskXurectJuGx)

> I don't think having the models be released rather than unreleased boosts their danger much.

It doesn't much increase the danger *from deployment*, but it pushes the race forward. It's like the difference between the policies "You have 100 nukes? Ok, now I have 101 nukes." vs. "You have 100 nukes? Ok, now I have 99 nukes.". 


> they understand the importance of a pause and think they're doing good behind-the-scenes work, which they won't tell us about

If indeed they are doing the full-hearted version of this, that would change my mind. I simply don't believe it, and the public evidence seems mostly (but not entirely) against this. 

> I think regardless of whether we trust them, our role is the same - a combination of pressuring every company (including Anthropic) to do this, and building things on the government/mass activism side to get recalcitrant companies in line [...].

I agree we should do this, but not that our role is the same. If core-Anthropic is basically not good--they basically will continue actively trying to do more AI R&D, even as a pause becomes significantly more plausible--then a new-Anthropic person putting efforts toward building them up now is creating the power that will then be expropriated by core-Anthropic. 

I think all these things matter (though I admit I don't have a thought-out opinion on how much each matter):

* how likely it is that core-Anthropic will take the results of your work and use it to do bad
* how much safetywashing / sanitywashing you do by joining a lab
* the value of strongly upholding the clear norm "don't make AI"
* the corrupting nature of being in the social environment of Anthropic

(And this applies to each other lab of course!)

The presumptive fact that there's a grossly insufficient amount of serious effort towards a global stop coming from Anthropic, implies that so far all the hundreds or thousands of people who were conflicted about joining, and then joined, haven't caused a non-grossly-insufficient effort. This is a strong argument against the value of joining. I would (and do, when very occasionally asked) advise people to not join--but *yes* join IF they have an enduring intention & ability to ongoingly investigate what's up with the individual & group epistemics and other dynamics at the lab.

### condorcet · [2026-11-01T19:23:20.818Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=mGKzWDX2EZAbYDTxi) · [reply to Screwtape](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oqJ2GniJbBGSXDsHg)

I think another good intuition pump here is compute export controls. They were put in place before ChatGPT because of a very very small number of well-placed mid-career people thinking clearly. I expect another 5 years (let alone another 10+) would dramatically increase the number of such people across all centers of power in the US.  
  
More broadly I think the argument that adding 6 months of timeline now is equivalent or possibly worse than adding 3 months of timeline later depends heavily on what you think the biggest benefits of more time are. If the primary benefit of extra time is something that can be supercharged with AI labor (e.g., potentially interp or other alignment work), then adding more time now looks far worse. If, on the other hand, the primary benefit comes from things that are difficult to speed up with near-AGI tokens (e.g., coalition-building, AGI-pilling, strategic awareness of people in power), then adding more absolute time sooner is more important. (I'm not sure which effect actually dominates, to be clear!)

Scott seems to suggest Overton window shifts (e.g. Coxon) also cut in favor of later timeline extensions, because increasing capabilities will increase political salience, but at some point that effect will be bottlenecked by the speed of diffusion through human institutions. Besides knee-jerk reactions, warning shots and demonstrations still are quite slow (relative to AI labor on alignment) at creating coalitions and giving leaders better models / more strategic clarity.

### habryka · [2026-11-01T19:31:39.495Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=xMXzSRRRyHAKWNCvK) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BJssNAaeFC6qfMHxo)

> because everyone has succeeded at the easy task of keeping current AIs aligned enough to be good consumer products

I have disagreements with this whole framing, but this is false. Gemini models have so far been close to unusable as consumer products in the way other company's models are because they do just go crazy and do totally insane things (including very adversarial things) at a pretty high rate.

### Scott Alexander · [2026-11-01T19:37:01.684Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jG3xdz4EBMxvNLWGE) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=xMXzSRRRyHAKWNCvK)

I've never used Gemini, because I heard horror stories about people's Google accounts getting banned when its classifiers misfired, and I can't risk losing my Gmail addresses. I've used Claude, GPT, and Grok and found them helpful.

### habryka · [2026-11-01T19:38:54.813Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=j9Ls2iLNAihFHyvFh) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jq6MELcGKh7tYAwiw)

Yep, seems like indeed these plans seem maybe good, maybe bad, but not "robustly good", in the way I understood Dave to be pointing to. Dave is also doing higher-bandwidth stuff than generic "pause advocacy", so I expect him to often be in a position to argue for a domestic pause as distinct from an international pause, so I think this is a more live distinction for his work than I think you are imagining here.

I also expect things to come apart on the "how to relate to Anthropic" point, a lot. I know you are very unhappy about how much flak Anthropic is getting, and I expect Dave will often be in a position where he will make people angry at Anthropic and have people come to believe they are acting very recklessly and are worthy of great moral condemnation. A strategy that involves that seems unlikely to be robustly good by your lights.

### habryka · [2026-11-01T19:41:06.522Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=vXfkyYupfjKkRauoq) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4uoQYFToCSv76pyms)

I think the natural equivalent would just be to threaten to destroy the data-centers of any foreign nation that is building ASI (using conventional weapons and nukes if really desperately necessary for some reason), while stopping any frontier training yourself. The deterrence equilibrium doesn't have to play out only on the AI level.

### habryka · [2026-11-01T19:42:14.417Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LjhQzND34zoGsu5JP) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jG3xdz4EBMxvNLWGE)

Yep, my experience of Claude, GPT and Grok is similar. I just wanted to push back on "everyone". It does seem like it's possible to mess this up to the degree where the model actually becomes quite hard to use as a consumer product (or at least high enough that it rules out a good chunk of consumer applications).

### habryka · [2026-11-01T19:59:36.133Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=F6mfJCzfSaF9G2Dof)

> "OpenAI's safety team quits en masse once per year" has become a meme.

I am confused by this. I don't think the OpenAI safety team "quits en masse" any year? The meme is that the OpenAI safety team gets purged within OpenAI every year, leaving another group of people cynical about their ability to affect internal OpenAI corporate dynamics (but often also creating public backlash, which is nice).

### habryka · [2026-11-01T20:01:50.959Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=wgGGbDufjEydQYLLh) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4FFhDDLcFS5Cn4CSc)

In the post you repeatedly mention (paraphrased) "what if we don't get a treaty" and "seems like they are sabotaging any efforts if they don't get their perfect treaty" and generally fully equivocating "plan A" with "get a treaty" and "plan C" with "burn your lead" with nothing in-between.[^q8v01jy2tdq]

I think Vaniver is saying "there are many more worlds where you can buy more time and get more traction on the problem than via a treaty, which this post seems to mostly ignore".

See for example this person: [https://x.com/ApriiSR/status/2116952850417004564](https://x.com/ApriiSR/status/2116952850417004564)

See also this critique by Boaz: [https://x.com/boazbaraktcs/status/2116969685178634347](https://x.com/boazbaraktcs/status/2116969685178634347)

![image.png](figure-2b0b8a928f54c8a91e73c7d2e225b6240a1e002a77a213cae9b36674205900e9.png)

I don't know, maybe you are talking about someone totally different than me or MIRI or whatever, but the post seems to create a pretty weird dichotomy in strategy-space that I think few people occupy, and that's what Vaniver is saying.

[^q8v01jy2tdq]: Some specific quotes: > If we demand that the US cease AI research unilaterally (ie without a mutual pause treaty with China) [...] > > All of these experts who I could find estimates from believed that a pause treaty (Plan A) had better chances of survival, *conditional on us getting it*, than Plan C. But they also all agreed that the chances of getting a pause treaty were slim. [...] > > But actually, I said, nobody wants to unilaterally pause AI; this is misinformation. All reputable AI pause groups want a bilateral treaty that pauses both sides at the same time. [...] > >

### Ben Pace · [2026-11-01T20:10:48.343Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hKv4DeaxsyB4eygDK) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=F6mfJCzfSaF9G2Dof)

After talking with GPT-6, my understanding is that there's also a fair amount of quitting, though the only "mass quitting" i.e. coordinated group leaving was the 7 heads of Anthropic splitting to make a competitor in 2020.

In 2024 Kokotajlo told [Fortune](https://fortune.com/2024/08/26/openai-agi-safety-researchers-exodus/?utm_source=chatgpt.com) this:

> Kokotajlo, who joined OpenAI in 2022 and quit in April 2024, told *Fortune* in an exclusive interview that there has been a slow and steady exodus in 2024. Of about 30 staffers who had been working on issues related to AGI safety, there are only about 16 left.
> 
> “It’s not been like a coordinated thing. I think it’s just people sort of individually giving up,” Kokotajlo said

There's also been churn in 2026, with the Head of Safety Systems, Head of Mission Alignment, Safety-team leader, and Head of Ethics all leaving at various point.

### LGS · [2026-11-01T20:33:28.370Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QscAy9jcsh94gPzgT) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pdZiG6wJy8w4xH9Kq)

Not releasing the models is literally counterproductive.

  

Loss of control will happen with internal models, not released ones. You want to deprive the public of an accurate feel for frontier capabilities and you think that will be a safety *benefit*?

### TsviBT · [2026-11-01T20:37:08.988Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qsae3TTDLjMSgSyQx) · [reply to LGS](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QscAy9jcsh94gPzgT)

Please see here https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qDYartA3j5pdeAYdC and here https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MvLZgHMtDXtyB8eNm

### Seth Herd · [2026-11-01T20:42:20.696Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nrtakLMKx69JWp6Jc) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MvLZgHMtDXtyB8eNm)

You can release reports, but seeing them impact the world I think has a much broader intuitive salience.

Look how much coverage the Hugging Face incident got in popular press vs. every report of misaligned behavior. I think we're very lucky that impacted the world despite being an internal model.

### clickyquack · [2026-11-01T20:42:54.008Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jfEHueaXbBjdmtuek)

> For example, why do we criticize Anthropic more than every other AI company combined?

I'm guessing this comes from some combination of:

*   An implicit belief that they're most likely to listen
*   They're the most outspoken about safety in the first place and thus there's more surface area for finding things to criticize, even if they're doing an overall better job
*   People are more likely to overestimate how well they're doing at safety and thus would benefit from more corrections

### TsviBT · [2026-11-01T20:47:46.390Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HjJoeM9MRsSbcnhhQ) · [reply to Seth Herd](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nrtakLMKx69JWp6Jc)

The race dynamics depend on derivatives, and are therefore sensitive to small absolute changes (see [here](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qDYartA3j5pdeAYdC)). The "show risk" thing depends on absolutes. Surely you can see this? I feel like what I'm saying is not getting across to you.

### Vivek S · [2026-11-01T21:08:07.814Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=i4yiNAptJYSNBkear) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MvLZgHMtDXtyB8eNm)

I think you're misunderstanding the point here. The question Tejas was commenting about seems to be "is it better for a lab to have the frontier private or public". In this case, the leading lab is "matching the other leader's models" regardless and the other labs would probably know that the best model is being withheld, therefore it is contributing to the race dynamics strongly regardless. Therefore, the "expose to the public" dimension and other related dimensions[^60gwn9n1d93] end up being the most important considerations in my opinion between withholding vs releasing one's best models.

[^60gwn9n1d93]: eg: power concentration

### TsviBT · [2026-11-01T21:13:50.261Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Caon3kAC6NYjgs4ZC) · [reply to Vivek S](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=i4yiNAptJYSNBkear)

>  In this case, the leading lab is "matching the other leader's models" regardless and the other labs would probably know that the best model is being withheld, therefore it is contributing to the race dynamics strongly regardless.

I guess that would be a crux for my point, yes. But why do you think this? TBC, what I'm describing would be like, Anthropic states clearly & publicly "We think this is way too risky, but we are keeping pace in order to do alignment; but we won't put market pressure on other companies to develop and release models; we will do this by not releasing models that are stronger than models released by other groups.". In this world, the pressure seems quite substantially reduced. Why do you disagree?

### Lance Spencer · [2026-11-01T21:35:03.234Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=YkGnK8vNaiyGgnENh) · [reply to Jack](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=g2Quewukdjy6Lft3B)

Simple, Andy wasn't spreading FUD.

### Matt He · [2026-11-01T21:36:46.357Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3DWsdwBRy9GNad46R) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BJssNAaeFC6qfMHxo)

I'm not sure if I'm interpreting this correctly–so you're saying that non-alignment-pilled labs might get ahead of alignment-pilled labs in alignment research? Or that increasing capabilities is necessary to research alignment, non-alignment-pilled labs always have a bigger capabilities vs alignment gap, and if Anthropic pauses, non-alignment-pilled labs will get ahead in both capabilities and alignment, which would lead to a less alignment than if Anthropic was at the capabilities frontier?

I feel like alignment research right now is far beneath the ceiling of what we can understand with current AI capabilities, so researching alignment can be done without researching capabilities. So I think that a unilateral capabilities R&D pause to work on alignment would be helpful.

### Vivek S · [2026-11-01T21:42:21.533Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LneA2ycKHFQiN3PBH) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Caon3kAC6NYjgs4ZC)

I think I see your point better now. I think you're right if the other actors actually trust Anthropic to not do an intelligence explosion internally, even if it is within their grasp. But I think this kind of trust is currently not close to being there given the mutual dislike/fear between different labs and the fact that Anthropic is already racing hard. But if you stop internal deployment without having a credible commitment that you won't do an intelligence explosion, then other companies will treat you as though you're racing regardless so this seems anti-helpful to me.

To be concrete, Anthropic and OpenAI both currently seem to be not releasing their best models yet (Fable 5.5 and Astra 6.1) but it doesn't seem to be helping. I don't think this is actually slowing down race dynamics at all: they each know this about one another. Plausibly, if this continues it is actually speeding up race dynamics since it induces paranoia (where even the lab thats ahead can feel fear that it may be behind) and has other bad effects like not informing the world.

(To be clear, I want Anthropic should be doing many things differently. But I don't think its helpful to put pressure on them to not deploy externally, at least unless they can credibly commit to not doing an intelligence explosion).

### TsviBT · [2026-11-01T21:51:53.668Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=7yzKJNxndrhFZGarq) · [reply to Vivek S](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LneA2ycKHFQiN3PBH)

Not sure I'm following. It doesn't seem that related to trust? If one company deploys a leading model to consumers, that creates a strong direct market pressure to deploy a leading or near-leading model to consumers. To deploy such a model, you have to have developed it. Like, you're describing a different pressure ("Maybe they'll do an intelligence explosion") but it's not the pressure I'm talking about, and I don't buy it's a very strong pressure compared to market pressure. Like, do people feel pressured by SSI?

### Dan H · [2026-11-01T22:10:46.728Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eF6sb7RzDx4xhfRNf) · [reply to Tom Davidson](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9DtvgrEfvSWZCDDci)

> good guys... But I'm pretty sure that Scott is using the phrase comparatively. 

They are still acting wrongly and badly, just less badly (and are less blameworthy) than if they had taken no precautions at all. Nonetheless reckless activity is bad and not permissible.

### Vivek S · [2026-11-01T22:13:03.257Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pXpCFMWKzYneGq9zp) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=7yzKJNxndrhFZGarq)

> Like, you're describing a different pressure ("Maybe they'll do an intelligence explosion") but it's not the pressure I'm talking about, and I don't buy it's a very strong pressure compared to market pressure.

I disagree here and this may be the crux. I think the pressure of being first to an intelligence explosion is the strongest pressure causing these labs to race. Some reasons for why:

*   OpenAI and Anthropic seem content to not release their best models publicly (both now and eg. with Mythos), but they could be in the lead. Anthropic probably will release Fable 5.5 soon, but that's probably due to their IPO.
*   Neither OpenAI nor Anthropic are releasing as many products as they could, probably because they are focused on automating AI R&D. If they felt stronger market pressures, they would probably release more products.
    *   OpenAI released Dots in response to Meta's Muse and Anthropic still hasn't released anything for that
*   OpenAI and Anthropic seem to expect "RSI" to begin very soon (eg: Jack Clark says his modal year is 2027) and based on what I've seen, seem very afraid of their other lab getting their first.
*   I think SSI is less of a pressure because it has substantially less money than OpenAI/Anthropic (eg: Claude says they have 1-5% of the compute of either OpenAI/Anthropic).

Maybe reducing market pressures can help you a bit in reducing race dynamics, but I don't think this is a major part of it.

### Bronson Schoen · [2026-11-01T22:47:37.744Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PizbGBDw9CLFDoFJM) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RirdBskXurectJuGx)

> I'm unclear on what Anthropic's opinion on / level of work towards a pause is. The Pacing The Frontier letter seemed like a statement that they were aiming for it, and the fact that all other major companies immediately voiced agreement suggested that they had held off on releasing it until they'd done a lot of politics behind the scenes and gotten everyone else to agree. My impression of Anthropic, from their public information and the exact phrasing of the cryptic refusals to explain which I get from people who know more, is that they understand the importance of a pause and think they're doing good behind-the-scenes work, which they won't tell us about.

This strikes me an extremely charitable good-faith view of Anthropic, based on their actual record of proposed and supported legislation, why would this be your assumption? Why are you crediting Anthropic with organizing Pacing The Frontier?

### rif a. saurous · [2026-11-01T22:52:44.448Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=2PzcPymuhPydykotL)

Important things that have to be true for Plan C or variants to be counterfactually good relative to a pause-in-place or conditional stop that seem unlikely to me:  
1\. Alignment-pilled companies need to be able to accurately measure their lead over others.  
2\. Alignment-pilled companies need to know *precisely* when to burn their lead in order to "release hopefully-aligned superintelligence at the last possible moment before the racing non-alignment-pilled AI companies beat them."  
3\. Alignment needs to be sufficiently difficult that non-alignment pilled companies will fail to do it, but sufficietnly easy that alignment-pilled companies can do it by burning a small lead.  
  
I work at METR (I'm speaking for myself here though); measuring either 1 or 2 seems pretty far beyond our current capabilities. I feel less sure about 3, but to the extent that we agree it's "more like psychology than engineering" and the game is "tweaking various parameters and reward schemes to minimize the corrupting effect of RLVR as long as possible, and keep AIs broadly within the virtuous pretraining-dominated regime", I don't expect companies being strongly alignment-pilled to make a big difference.

### RHollerith · [2026-11-01T23:11:39.328Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qYmrnHaFsuZj8yrWH) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=xMXzSRRRyHAKWNCvK)

I haven't noticed, and I've had at least 600 exchanges with Gemini Flash this year (the latest version, with thinking_level set to "low" for peppy response times). I've also had at least 200 exchanges each with Claude Sonnet 5, Grok, ChatGPT and GLM Flash.

I don't do "agenty" things with Gemini, by which I mean I don't give it access to any of my computers or online accounts. The only thing that ever happens to a response from Gemini is that parts of it are shown to me.

EDIT. Changed 6000 to 600 and 2000 to 200.

Retracted because it is not worth reading in expectation.

### Connor Williams · [2026-11-01T23:12:47.485Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ZxmRh8iAjGrnuXdHX) · [reply to Bronson Schoen](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PizbGBDw9CLFDoFJM)

Additionally, Pacing the Frontier itself (at least at the corporate/executive level - it seems to have originated among lab employees who genuinely were getting freaked out) can/should be viewed cynically to an extent. The executives from a number of AI companies endorsed it and the companies released various statements, but have they really done anything on that front that they wouldn't have done otherwise? Or was it just a way to take the heat off their backs?

### Tao Lin · [2026-11-01T23:39:41.062Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kcuHm7pX8aTXsb464)

Individual employees stopping and raising awareness is totally different than the whole company stopping, thirty Anthropic employees quitting would 10x the number of ex-Anthropic people raising awareness, but would only reduce anthropic's talent pool slightly and would have a small effect on the race.

### Josh Snider · [2026-11-01T23:42:50.357Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JsLoxumb2pepuGk6p) · [reply to Eliezer Yudkowsky](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nxzzJet4j2GaJ4PJs)

I think at that point we should just give superalignment our best shot and Die With Dignity.

### Jeffrey Heninger · [2026-11-01T23:44:39.340Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6krH62LxjH3uK2cfo)

> For comparison, consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our nukes - now please destroy your nukes too."

**This is exactly what happened with biological weapons.** The US decided to unilaterally disarm in [1969](https://en.wikipedia.org/wiki/Statement_on_Chemical_and_Biological_Defense_Policies_and_Programs), and then pushed for an international agreement in [1972](https://en.wikipedia.org/wiki/Biological_Weapons_Convention).

It's also what happened with CFCs. The US unilaterally decided to stop using them in [1978](https://www.epa.gov/archive/epa/aboutepa/regulatory-history-cfcs-and-other-stratospheric-ozone-depleting-chemicals-1993.html), and then the international agreement came in [1987](https://en.wikipedia.org/wiki/Montreal_Protocol).

Unilateral disarmament is a costly signal that you actually think that this is too dangerous for anyone to use, and establishes you as a moral authority on the issue internationally. This is a viable strategy to get an international agreement.

### Dean Valentine · [2026-11-01T23:48:09.569Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DZAFH3uxJMoxkWGtY) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hccYbgBLoGKtsGw35)

> What do you mean "more complex"?

This section that you quote later appears immediately afterwards inside the post, and directly explains it:

> But nobody cares that I, who was never in an AI company, continue to not be in an AI company. The media cared about Jacob because if you work for Anthropic, that automatically gives your opinion more weight.

  

> Neither Eliezer nor Nate worked at AI companies, and nevertheless they get media appearances.

Good for them? If you have an explanation for how Jacob Coxon could have gotten as much media coverage as he did through some alternative strategy, I am all ears.

### David Johnston · [2026-11-02T00:10:04.884Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hKXedjWf8tRCZKzic) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

> Ask yourself questions like the following:

I think you should add to this list: how would you would feel about putting your name to a half baked argument that's broadly AI pessimistic vs one that's broadly AI optimistic that ended up being widely read? Or perhaps it would be better to be more specific: broadly pro-recusing yourself from the AI industry vs anti, pro-pause regulation vs anti, pro-anthropic vs anti, alignment is probably solvable via a reasonable ordinary R&D effort vs no.

I think one of the main ways these pressures act is via what they make easy to say and what they make hard to say.

### Kenny · [2026-11-02T00:12:43.788Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL) · [reply to Jeffrey Heninger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6krH62LxjH3uK2cfo)

Unilaterally banning biological weapons made more sense because they're terrible weapons, e.g. too easy to cause 'friendly fire'.

This doesn't seem like it would have worked for nuclear weapons, or almost any other kind of weapon historically.

I'm not sure unilaterally banning (the race to) ASI or RSI couldn't work, but the tradeoff is very different.

### TsviBT · [2026-11-02T00:20:07.976Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=u3zftCnjPnjCsYAae) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL)

One thing that makes AGI different is that there would be a credible (and more credible with a unilateral stop) fear of global destruction, and therefore a credible warning of stop-enforcement.

### Jeffrey Heninger · [2026-11-02T00:20:13.040Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KThb7h9emiEGtkhpK) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL)

Let's check the history of the US chemical weapons program on [Wikipedia](https://en.wikipedia.org/wiki/United_States_chemical_weapons_program#Renunciation_of_first_use) too. (I'm less familiar with this history, and am not doing a careful check.)

The US unilaterally announced a no first use policy in 1969. The US unilaterally committed to destroying its chemical weapons stockpile in 1991. The [Chemical Weapons Convention](https://en.wikipedia.org/wiki/Chemical_Weapons_Convention) was signed in 1993.

### Kenny · [2026-11-02T00:23:29.089Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6BKLzWTjCD87QiAqE) · [reply to Stepan](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o6ApJLEprGacNmfGT)

I found FOUR "Scott Alexander" accounts:

- [Scott Alexander (`scottalexander`) — LessWrong](https://www.lesswrong.com/users/scottalexander?from=search_page)
- [Scott Alexander (`scott-alexander`) — LessWrong](https://www.lesswrong.com/users/scott-alexander?from=search_page)
- [Scott Alexander (`scott-alexander-1`) — LessWrong](https://www.lesswrong.com/users/scott-alexander-1?from=search_page)
- [Scott Alexander (`scott-alexander-2`) — LessWrong](https://www.lesswrong.com/users/scott-alexander-2?from=search_page)

The first is, I'm guessing, the original account. The second one has some posts, but none of the last two listed above have any.

### Kenny · [2026-11-02T00:26:05.757Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KYdwDTkfJ2tqeeJ8R) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=u3zftCnjPnjCsYAae)

I'm very skeptical that it wouldn't just be misinterpreted, or ignored, as so much already has been.

### TsviBT · [2026-11-02T00:31:30.708Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=n2Lg9L5g56rjrDgKQ) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KYdwDTkfJ2tqeeJ8R)

> as so much already has been.

I'm confused what you mean here. Has China been refusing a bunch of requests for an international agreement to stop AI development?

### Kenny · [2026-11-02T00:31:56.841Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qqKh7Zga4Tkby2KdN) · [reply to Jeffrey Heninger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KThb7h9emiEGtkhpK)

My understanding is that they're also just pretty terrible weapons for the same or similar reasons. Some militaries (or other somewhat organized armed forces) tho occasionally use them – more frequently than I would have thought, based on my own cursory search just now, but it doesn't seem plausible they'll be widely used again as they once were.

### Kenny · [2026-11-02T00:36:44.816Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nmd6uzhrCJJdcNskt) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=n2Lg9L5g56rjrDgKQ)

I was thinking more of 'AI alarmism' being misinterpreted generally, not specifically by China. I was imagining the credible warning potentially influencing mainly via public pressure.

I'm not aware of any credible consensus about what China thinks of all this. I've seen claims of promising awareness, but I'm also not aware of them requesting any international agreements either.

### LGS · [2026-11-02T00:43:38.014Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HJPebpFsBLSKnaqSu) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qsae3TTDLjMSgSyQx)

Releasing models allows the public to test them out. This is both MUCH better for the public's understanding of model capabilities (I don't trust labs going "our models are scarily capable, trust us") and also better for safety (orders of magnitude more human testing of the models in realistic situations compared to what labs can do internally)

  

I would go so far as to say there should be a law banning anthropic from internally using a model they do not also externally deploy. The added risk is negligible. The added competitive effect doesn't exist if other labs race even against *rumors* of internal model capabilities (see openAI spending tens of millions in compute trying to match a rumor that anthropic solved two millennium prize problems). And in the near term we'll have anthropic hoarding all the superhuman scientists and enjoying a monopoly on their output if we don't force them to share the benefit with the rest of the world.

### TsviBT · [2026-11-02T00:49:31.477Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3bkDeQsHz9pxni684) · [reply to LGS](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HJPebpFsBLSKnaqSu)

Please see here: https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HjJoeM9MRsSbcnhhQ

### LGS · [2026-11-02T00:52:14.128Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gzswnuCJt9Lm6gBYd) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3bkDeQsHz9pxni684)

Your model of the world is that if anthropic hides their frontier models, but releases scary reports about their capabilities, OpenAI will feel less pressured to race?

### TsviBT · [2026-11-02T00:54:12.890Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=E3KTGoBBwBscSH5mD) · [reply to LGS](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gzswnuCJt9Lm6gBYd)

If they've made it clear that they won't release until and unless someone else releases something stronger, yes, I think so. Anthropic could also just refrain from developing past a reasonable guess at OpenAI's internal model.

### LGS · [2026-11-02T00:59:02.440Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=aAaob8J8bF2ahozzb) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=E3KTGoBBwBscSH5mD)

Refrain from developing or from releasing?

I'm in favor of anthropic refraining from developing. But whatever they develop they should release. OpenAI won't stop just because anthropic's position is "we won't release anything until we can perform a pivotal act and kill all competition, but by the way here's a demo of what our models can do." They'd only panic more.

OpenAI itself might wish to stop developing past a guess at anthropic's internal model. But if they never see the Internal model because it's not deployed, OpenAI will guess that this model solved multiple millennium prize problems (we just saw this). Transparency is good. Release the models.

### TsviBT · [2026-11-02T01:07:29.194Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Nc55vH8WJi5bgFPpd) · [reply to LGS](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=aAaob8J8bF2ahozzb)

Here's a possible policy. Definitely not my favorite, but meant to be clearly better than what Anthropic is doing, even if you think that "race & align" is a good approach even though a pause would be better. 

* Develop models internally that match the likely current frontier of internal models from other labs. 
* Don't develop models beyond that even when you can. 
* Release models that ~match the other labs's leading models, *right after* those labs release. 
* Continue reporting on scary stuff about all models including internal. 
* Make it clear to other labs that you only release or develop when they release or develop, and otherwise would stop releasing and would stop developing internally.

### Ryan Kidd · [2026-11-02T01:35:43.120Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=vCoz3HW7GabTaoQHA)

I like this post a lot. I don't agree with literally everything in this post and it doesn't cover every angle (e.g., which safety research is net good vs. net bad to pursue at frontier AI companies, when to stay vs. quit, what Anthropic did right vs. wrong), but I think it is significantly "less wrong" than the discussion prior. Thank you, [@Scott Alexander](https://www.lesswrong.com/users/scottalexander?mention=user)!  
  
Thank you also to all the commenters bringing up important caveats and disagreements. We are operating under deep uncertainty and the stakes are enormous; we need to get this right!  
  
Obviously, I am inclined towards a portfolio of strategies pursued in parallel. Yes, there are inherent tradeoffs and contradictions between Plan A and Plan C. But I don't believe that the good future is likely to be reached through sweeping deontological prohibitions, going "all-in" on a single plan, or choosing the "right" highly contingent multi-stage, multi-actor plan ex ante. These seem extremely hard to get right with the information we have.

Rather, I think we should focus on:

*   Buying option value (e.g., time, money, leverage, political capital, coalitions/relationships);
*   Building the capacity to do something useful with that optionality (e.g., talent, scientific understanding, institutional capacity, a "go-bag" of federal policies).

Obviously, people will disagree wildly about what the most critical time to spend optionality is; some people think it has already passed! My best sense here is that there are multiple "critical times" and while some have passed (e.g., the 2024 US Presidential election), others are yet to come (e.g., various checkpoints in Plan A).

In case it wasn't clear, I highly endorse a well-timed AI pause or slowdown (e.g., right now) and I also think we need vastly more talent and capable organizations to make adequate use of it.

### Lance Spencer · [2026-11-02T01:43:39.940Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JkwGZzFt2xK6He3i5) · [reply to Jeffrey Heninger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6krH62LxjH3uK2cfo)

The problem with the concept of WMDs and CBRNE is that it leads to things like this where you think it's worth comparing bio and chem weaponry to nukes. Because they're all in the same class of powerful weaponry.

When that just is not how it actually works.

Nukes are far, far more powerful than chem or (to this point) bio weapons. The trade offs for chem and bio just aren't worth it, generally speaking.

Note that the US has unilaterally decided not to sign on to various international restrictions for e.g. cluster munitions and mines. Note also that we've basically given upon certain missile/nuke treaties with the Russians since we don't trust them.

### Vaniver · [2026-11-02T01:50:55.259Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oERaTro6dLECQjBBe) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JsLoxumb2pepuGk6p)

...why is that preferable to WWIII?

### Vaniver · [2026-11-02T01:57:41.491Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=bBgPpcjcWXgzxT6GS) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=66WmPfkwNAeujRrAm)

> On the other hand, if everyone quit now, then we would have one big media cycle, and if that doesn't solve everything, there are no more shots at loud quitting.

But by your hypothesis, loud quitting isn't effective. In that case, what's the value of saving that tool for later?

> If people never joined the companies, as I feel SURA advocates often advocate, then we wouldn't have had any media cycle about quitting.

Sure, but if people never joined the companies, there wouldn't be companies!

### Vaniver · [2026-11-02T01:58:29.341Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jqAGKr7S9qpGnapW4) · [reply to Seth Herd](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=G4DkygLZqwDrTiR3C)

> The premise here is that Anthropic does not have a realistic ability to reject that gamble.

Oh? What have they tried? Arguing that the federal government shouldn't be able to stop them?

[Edit] On reflection I think this comment was meaner than I'd like it to be. The core frustration behind writing the initial version of it was that I don't think Anthropic looks like an organization that attempted to reject that gamble and failed, and instead looks like an organization that wants to pursue the gamble. I suspect this is important for modeling Anthropic. I think people who work at Anthropic because "well obviously regulation won't happen" and "well obviously international coordination won't happen" should pay close attention to whether Anthropic is pushing for or against those things.

### T431 · [2026-11-02T02:02:14.392Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XLYn6nTXSR6aZXC2s) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL)

> ...the tradeoff is very different.

I agree with you here but would add further that the underlying civilizational and attentional conditions differing so massively then to now reduces (in my view) the chance that such a unilateral decision is made. However, there seems to be a stronger perception (growing in degree over the last several years and perhaps insufficient in scale to make a difference) today of the magnitude of the stakes involved and this is a counteracting factor.

### Josh Snider · [2026-11-02T02:15:49.166Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=sFEqJwZqbjjkrRwKC) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oERaTro6dLECQjBBe)

Humanity being nuked back to monkeys seems much worse than being succeeded by shoggoths.

### LGS · [2026-11-02T02:23:26.663Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JTaZvjKijkmHN7CEN) · [reply to TsviBT](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Nc55vH8WJi5bgFPpd)

I agree about the "develop" points here, disagree about the "release" ones. Releasing should be immediate. Release all internal models.

If we think there are two different races (a race for developing internal models and a race for releasing them), I want AI labs to stop racing on development and race even harder on releasing.

### habryka · [2026-11-02T02:28:26.618Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qBd53gxpBNRceexKv) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=sFEqJwZqbjjkrRwKC)

Nuclear war does not involve "being nuked back to monkeys". In practically all nuclear war scenarios less than 20% of humanity dies. The vast majority of global supply chains would probably continue to exist. It of course would be a really big fucking deal, but the catastrophization of WWIII and nuclear war has been kind of frustrating. Of course there are many things worse than WWIII.

### Paul Tiplady · [2026-11-02T03:28:42.306Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3pWxYzvd7n3ytwkaJ)

> For comparison, consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our nukes - now please destroy your nukes too."

I do wonder if we should think of different levels of pause - for example a middle way could be to unilaterally pause for 1 year, and have language in the bill to extend if an international treaty is signed.

Moving first is a costly signal that you are serious, and that itself could be a useful way of getting China to the bargaining table. But it need not be irrevocable; we can always start the research programs back up, if we pause by legal means rather than melting all the GPUs. Locking in a continued pause is presumably the bigger negotiating chip, unless China believes it can secretly straight-shot ASI in the temporary pause window. (The bill could also include catch-up clauses, eg if China clearly overtakes then we un-pause.)

During such a pause, presumably the labs are still buying up compute and harvesting the immense profit from diffusion of mundane AI throughout the economy, and this compute can be redeployed for training if needed later (for some duration of pause it’s economical to start taping out models on silicon and so this eventually breaks down, but for short pauses I don’t think this is load bearing).

So I don’t think we need to model this as “destroying our nukes preemptively”. We have options to keep our powder dry while acting unilaterally.

All that said, I tend to agree with the argument against at least national SURA as laid out, this is a narrow nitpick on **II.C.**

### Aaron_Scher · [2026-11-02T03:49:02.298Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Ltm8wWBR247AsereK)

I am glad you wrote this post. I expect the post itself and the ensuing discussion will be good for the field, and I share some of the concerns you have about epistemics in AI safety/policy discourse. Here are some places where I disagree or have comments:

> *My own model:* AIs inherit "virtue" from pretraining, where they generally want to imitate humans and follow their persona-trained helpful assistant character. They are "corrupted" by RLVR, which teaches them power-seeking.

Interesting. It feels like just a couple years ago the common belief was that pretrained models were certainly not aligned and SFT/RLHF post-training was needed to shape them into good assistants. But this post-training certainly wasn't perfect, given things like jailbreaks and sycophancy. I don't think we ever got the "actually good, HHH chatbot" before companies started doing RLVR and therefore introducing a bunch of reward hacking problems. If I were you, I wouldn't put much epistemic weight on this model.

Throughout the post you discuss how going all in on SURA makes Plan C much more difficult. Unfortunately, I think the effect is also real in the opposite direction. Continued capabilities escalation and capabilities diffusion make it harder to pull off Plan A (see this paper for a discussion of the key dynamics: [https://arxiv.org/abs/2608.05173](https://arxiv.org/abs/2608.05173)). As goes the book title, “You can't be neutral on a moving train”, and this AI industry train sure is moving. Seemingly moderate positions just don’t work I don’t think.

> Unilateral disarmament makes it harder to bring China to the bargaining table.

Maybe, I don’t know. Currently when we talk to US policy folks they often ask if China would get on board with a Plan S agreement, and this is a confused question IMO because the Chinese don’t have a good faith negotiating partner yet! On one hand, having leverage for negotiation improves outcomes. On the other hand, signaling that you are serious about the negotiation (and actually being serious) will help in bringing the other side to the table.

> Bernie Sanders' "Ban Artificial Superintelligence Act", which was endorsed by MIRI, is approximately the following plan:
> 
> 1.  The US pauses AI unilaterally.
> 2.  Then the US asks China to please pause their AI too.”

I’m the author of [MIRI’s response](https://www.lesswrong.com/posts/jszKCKwvzfmsNetNZ/miri-s-position-on-the-ban-artificial-superintelligence-act), but this comment is speaking for myself. The bill says two relevant things:

> The Secretary of Artificial Intelligence, in coordination with the Secretary of State shall pursue international agreements and allied coordination to prevent the development of artificial superintelligence.

> It shall be the policy of the United States to prevent the development of artificial superintelligence globally, which may include export controls on artificial intelligence computing infrastructure.

I think the set of things implied and in scope for this extend well beyond “ask them nicely”. I think it’s also the wrong expectation to expect this bill to have the full international regime. If a bill like this gets legs, I will happily push to make the international component of it more thorough.

> For comparison, consider if America had started arms control negotiations with Russia by saying "We’ve just destroyed all our nukes - now please destroy your nukes too."

I think it’s important that destroying your nuclear stockpile preserves much less optionality than pausing AI capabilities advancement (which can be restarted at any time). This is a pretty heinous strawman, IMO. I believe the US has a lead which can be burned down, and if you have burned down much of that lead and you don’t have a deal yet, you reassess. Even if the initial policy doesn’t explicitly say you might change course later, most versions of a pause don’t actually remove the optionality of restarting AI development later.

Others have brought up this point but I want to emphasize it. Throughout Section I.D and II you don’t seem to be considering the counterfactual where Anthropic stops advancing the frontier and then Actually Tries to get a global halt. The Anthropic cofounders are smart and competent; they could have made real progress if they had decided to create a not-building-AGI AI safety company instead of Anthropic, or had aimed at a global halt. The AI safety community is and has always been way too small; if there were a team of ~7 sharp people (plus hires) aiming at global halt since 2021 I think we could be in a way better position. They now have tons of resources, sway, and some of the brightest minds in the world, I think if they actually tried on the policy front, they could really move the needle.

> even though they originally assumed Anthropic would be a research-focused company that might not make any revenue (really!)

I’m not read up on the history, but this seems surprising given that Anthropic cofounders bought the scaling hypothesis when they started the company, and that hypothesis implies you will need lots of money to build ASI. Then again, with RSI likely in 2027-2028, the prediction “we will reach ASI using just fundraised money rather than revenue” seems pretty accurate—though obviously revenue has mattered a bunch for investment recently.

Something feels off in the I.A analysis put I'm having trouble placing it. There’s an interesting thing where when we compare the two cases (these are example numbers): (5% Plan A happens * 70% survival given Plan A) vs. (25% Plan C happens * 40% survival given Plan C) which is that we don’t necessarily consider where the uncertainty is coming from and how our actions can affect it. I think much of the 40% success under Plan C is well described as “getting lucky” or “the alignment problem just wasn’t as hard as we thought”, rather than “thoughtful people intervened to avoid us dying”. At least, my p(survival | Plan C) mostly routes through this. The 70% survival Plan A is the unconditional, or mean of trajectories, guess as to what will happen in Plan A; but a big part of why I’m excited about Plan A is that during Plan A thoughtful people will be able to nudge this survival probability upward by taking better trajectories! Unfortunately, I don’t think that’s true to a substantial degree for Plan C, in Plan C it’s more like locking ourselves into a dice role about the difficulty of alignment (which I believe is the main factor affecting p(doom) in Plan C, rather than e.g., how hard the companies try). If what I just said is right, then well-meaning people should probably focus on trying to make Plan A happen which is a probability we can actually change significantly. In reality, there is probably some difference between Plan C and C+, other than alignment difficulty.

### Jacob Eliosoff · [2026-11-02T04:21:23.380Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FnN4JptFh8uBgMiz6) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GA3zzzihjvrpHqdym)

Have you asked people at Astralis for an overview of their work? Judging any project X based on their "biggest project I have heard about so far" seems like a weak basis for judgment, unless you meant you think you've heard about most of their work.

### Sweetgum · [2026-11-02T06:05:58.038Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dvbd5aHK3EERne6mi) · [reply to AdamYedidia](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SwLdNBbvW3mrayWWj)

The problem with consequentialism as a moral system is that it's not a moral system: It's a system for deciding your own actions. A moral system is a system for determining which *other people* to socially reward and which to punish/ostracize. There are two ways to turn consequentialism into a system that does this: You can base your judgements of people on *their* beliefs about the consequences of their actions, or on the *actual* consequences of their actions. The problem with the former is as you describe; people can always justify their behavior on the basis of some belief that it will have positive consequences, and you have no way to reliably know whether they're lying (whether consciously or subconsciously). The problem with the latter is that people get randomly rewarded/punished for far-flung consequences of their actions they could not have foreseen, making the system less reliable overall and decreasing the incentive to actually try to do the right thing.

The way morality works in real life is that we generally only judge people based on *common knowledge* consequences of their actions; consequences that everyone roughly agrees on and nobody can deny knowledge of. For example, if you shoot someone with a gun it is common knowledge that it will result in serious injury or death, and denying knowledge of that would be an obvious lie. Whereas if, for example, someone has a medical emergency a few minutes after you leave their house that causes them to fall unconscious and later die, and you could've called an ambulance and saved their life had you stayed a few more minutes, it's seen as an unfortunate tragedy rather than equivalent to having murdered them.

I don't really know how to end this comment; I just wanted to concur with my thoughts about why trying to use "unrestricted consequentialism" as a moral system is a really bad idea.

### Jeffrey Heninger · [2026-11-02T06:28:47.321Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mf4HGyZ9oDDpEy2Hi)

> The climate movement is the natural control group for the AI safety movement. Some prescient scientists realized that global warming was happening and could get worse. They spent a while raising awareness. As the movement grew, its epistemics worsened. It turned into a circular firing squad, where different activist groups competed to accuse one another of being insufficiently edgy and radical. By the end of this process, many climate activists were fighting *against* everything from cap-and-trade to carbon capture to nuclear power, claiming they were "techno-solutions" that distracted from the root problem (not always named, but uncharitably something like capitalism or progress). The only acceptable strategy was to keep raising awareness to get stronger government regulation, without much interest in whether other countries followed suit.

[I've investigated the history of the environmental movement before](https://www.lesswrong.com/s/9acNbFyBoyKw3Xjkk), and this is not a good description of it.

Environmentalists have always had significant infighting, and some factions of them have always been against something one might call capitalism or progress.

For example, from [Wikipedia](https://en.wikipedia.org/wiki/Sierra_Club#Environmental_action_over_the_Hetch_Hetchy_Reservoir) (before the time period I focused on):

> In the first decade of the 1900s, the Sierra Club became embroiled in the Hetch Hetchy Reservoir battle that divided preservationists from "resource management" conservationists.

Here we see an internal division between people who want to preserve the wilderness in/near Yosemite and people who want the Bay Area to have a reliable water supply (and hydroelectricity), more than 100 years ago.

The modern environmental movement began in the 1960s. This was also a fractious time for the environmental movement. The first executive director of the Sierra Club, David Brower, was forced to resign because of his opposition to nuclear power in 1969, at which point he left the club entirely and founded Friends of the Earth. The environmental movement of the 1960s and 70s had disagreements over which of its many goals it ought to give priority to, over how establishment or radical it should be, and what its relationship should be to other protest movements going on at the time. The environmental movement has had less infighting since the 1980s.

The peak of the environmental movement's political power was from the 1960s to 1990s. Infighting in the first half of this time period did not disrupt this growth.

Climate change became a major focus of the environmental movement in the 1980s. Unlike AI safety, rather than founding a new mass movement, it became popular as part of an existing mass movement. The focus on climate change provided a unifying force for the environmental movement, since many other previously separate concerns could be subsumed into it. The political power of the environmental began to wane soon after that, and it has been less successful at accomplishing its goals since then - for reasons I discuss in my report.

The final sentence seems clearly wrong. Environmental movements continue to design new policies ([example](https://www.science.org/content/article/adding-1-billion-hectares-forest-could-help-check-global-warming), [list of examples](https://www.weforum.org/media/10-transformative-innovations-for-climate-action-and-planetary-health)), and encourage & try to coordinate international agreements, while also raising awareness.

There are still internal disagreements within the environmental movement, and there are still plenty of environmentalists who are opposed to "progress". But these are not new phenomena, and have existed both when the environmental movement has been gaining and losing power.

### Sweetgum · [2026-11-02T06:30:16.453Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ngnTgpG3au3x2qwbJ) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RnkNppTEKEagJSw93)

>the people in question are AI-risk-skeptical and therefore are not supporting government action to stop all AI development; and yet they are supporting arresting just the people who believe it is dangerous. This is what makes this 'normie' worldview uniquely worse than either SURA or, uh, anti-SURA / alignment entryism.

No, the people in question are people who are mostly uninformed about the issue, not AI risk skeptics. I've never heard that take from an AI-risk skeptic.

### Jeffrey Heninger · [2026-11-02T06:31:00.507Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oxdBcbQromwcE3tzC)

> But surely the right solution isn't to leave the Ring on the ground in the Shire, patting yourself on the back for being too virtuous to pick it up.

Tolkien (through Faramir) explicitly addressed this:

> ‘But fear no more! I would not take this thing, if it lay by the highway. Not were Minas Tirith falling in ruin and I alone could save her, so, using the weapon of the Dark Lord for her good and my glory. No, I do not wish for such triumphs, Frodo son of Drogo.’
> 
> ‘Neither did the Council,’ said Frodo. ‘Nor do I. I would have nothing to do with such matters.’
> 
> [p. 695 of [this pdf](https://gosafir.com/mag/wp-content/uploads/2019/12/Tolkien-J.-The-lord-of-the-rings-HarperCollins-ebooks-2010.pdf)]

The rest of this section does not describe Frodo Baggins. There's a missing mood, and it's the entire character.

Frodo does not claim that you can trust him with ring. He attempts to give it away, to Gandalf [p. 85], to Galadriel [p. 389], and to Aragorn [in the movies only]. Each of them refuses. No one can truly be trusted with the ring, and multiple characters wish that it had never been made.  Frodo accepts that he has it only because *fate* brought it to him [p. 80], and then Frodo reluctantly chooses to accept the terrible burden of being the person who attempts to destroy the ring [p. 294].

Frodo never uses the ring's power against Sauron, or any of his servants (although Sam does use it to hide from some orcs). He does not claim that his judgment of when to use the ring in emergencies is good, and is more likely to consider his use of it to be a serious personal failure than something he endorses in hindsight. For example, he calls his putting on the ring at Weathertop "his madness" [p. 243].

The biggest difference between Frodo and Denethor is not whether or not they wanted to destroy the ring in the end. It's whether or not they want to use it against Sauron at all. Tolkien repeatedly establishes that using the ring against Sauron, or the Nazgul, is a terrible idea. It doesn't make you invisible to them; it draws their attention. It doesn't give you the strength to fight them, unless you're already strong yourself. Using the ring exposes yourself to significant temptation, especially (but not only) to those who are already strong. Eventually, anyone would succumb to this temptation. Frodo himself does in the end, and the plan required *divine intervention* to succeed.[^nwnuq0mtd5d]

You may disagree with Tolkien about what the right strategy is in the scenario that he created. But what's described here clearly isn't Frodo.

[^nwnuq0mtd5d]: Note the very Christian perspective: fallen man saved by the grace of God.

### Sweetgum · [2026-11-02T06:43:09.619Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kmiFSCQhp56nDC6vA) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXqZaw8TFt4AdkYvv)

>Why not have all the people who didn't join Anthropic for principled reasons go ahead and do the persuasion to the normies, since their position is so coherent, and the normies will recognize this coherence and virtuous deontology and therefore see the light?

"Hmm, it seems suspicious that you're saying the same thing as the AI companies, who also say that AI will destroy humanity yet clearly don't actually believe that because if they did they would stop building it. So them saying it must be some sort of corporate plot to hype AI/get regulatory capture, and you're probably either in bed with the AI companies somehow or are a useful idiot who's buying into their BS."

It's true that only a vocal minority of normies believe the above, and their denial might come from somewhere else such that there is no convincing them merely by addressing their stated objection, but Anthropic unilaterally stopping would be more credible and newsworthy than a bunch of people who counterfactually might've worked at Anthropic going around trying to persuade people.

### habryka · [2026-11-02T06:54:31.718Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RLjrmZceHF46bYYd4)

*Despite our better judgement I and Scott had some debate on Twitter instead of LW about this post. I wrote many long comments, but this one most stands on its own and captures a bunch of my reaction to this post (though far from all of it). I think it makes sense without context, but you can read the context* [*here*](https://x.com/ohabryka/status/2117120920188006546) *if you want.*

We are both leaders in the same ecosystem. An ecosystem that is extremely massively leveraged on Anthropic (and OpenAI) and general plans to unilaterally build AI ourselves, and you are making arguments primarily directed at those people, both here on Twitter on LW. We just distributed money in a grant round whose public funders are something like 90% Anthropic equity in their net-worth.

And you are advocating specifically for more people in that community to join the labs, and accelerate both their competitiveness and their leverage over the world in racing this way.

And I just don't believe this isn't driving your opinions here. I've seen these dynamics for more than a decade. When I talk to people outside of this ecosystem about our plans to build the aligned machine god in 6-12 months they of course freak out (conditional on believing the machine god part). Even people who have thought hard about AI alignment but are genuinely socially disconnected freak out. People only seem to believe that this plan isn't overwhelmingly likely to fail if it's them or someone very similar to them at the helm.

And even if this isn't driving your opinions, the primary people you are trying to convince are the people who are going to join the labs with the aim of getting power and influence, for themselves and people like them, via the act of building very powerful AI systems unilaterally and without broad buy-in, which we all agree as a general strategy is bad and non-generalizable. You just think this is good in this case because those people share your ideas about alignment.

* * *

And of course, the policy you think you are advocating for is not that everyone should race. Just the people who take the risks seriously should race, and everyone else should stop, and then everything will be great.

But man, from my perspective, this does indeed just look basically indistinguishable from what Sam Altman, and Elon, and Sergey, and Trump are saying. Of course they think their take on safety is the right one. Of course they think that their specific perspective is the one that will make it so that when they have a lead to burn everything will be great, and if anyone else who doesn't agree with them has a lead to burn this will cause almost certain Armageddon.

Your ideas about alignment don't make sense to me. They make a little more sense than Elon's, or Sam's, or Sergey's (and a lot more sense than Trump's), but not in any super major substantial way that changes the bottom line. And my sense is they are not even driven by that much of an inside view I can argue with. They seem mostly the result of you deferring to a bunch of people whose primary credential towards you, as far as I can tell, is that they said some things that put them in your in-group (like Ilya, who as far as I can tell has written practically nothing of substance on alignment, but for some reason is considered so trustworthy to you as a result of sticking it to Sam Altman as to make him building an AGI company a great idea, whereas making other AGI companies is a bad idea).

I am happy to continue arguing about alignment with you, but it seems like that will take hundreds of hours, if you are even willing to give me any time for that, so my current top priority is to tell you that you absolutely do not have my support, and should not use the resources of our community to execute on this plan. I am absolutely not lending my support and will refuse to assist an ecosystem pursuing plans that are so obviously non-generalizable and fail so catastrophically if generalized.

In contrast, I am hoping to lend my resources to efforts that do genuinely generalize if adopted by other smart people. "Race only if you are confident you are one of the good guys" just doesn't work. The end result of that is obviously that everyone will race. Even if you have the discernment to know whether you are a good guy or not, other people following the same policy will not, as the history of AI obviously demonstrates. "Stop racing. Follow a strategy that does not result in you being both in a position to accelerate the end times, and to massively benefit from doing so" does generalize. I wish it's what Sam and Elon and Trump and Sergey were doing.

* * *

And of course, you are saying that you aren't just advocating racing for the good guys. You are saying that you are advocating for both getting a verifiable pause, and racing at the same time. But this isn't how coordination works.

I do not believe Anthropic will stop if they actually are presented with a realistic pause option, and I do not believe that you would stop. And there aren't any actually verifiable pause solutions around right now, unless someone builds them.

I do not believe Anthropic is following a generalizable strategy with regards to pausing either. If it was two copies of Anthropic, but with different beliefs about how those 6-12 months of lead should be burned, they would both race, as far as I can tell. And this is evident from the approximately complete absence of real and serious effort by Anthropic to create a policy regime that has any chance of actually causing a verifiable pause.

The point of stopping unilaterally is to get yourself out of the feedback loop that is driving the race in the first place. It's to create any hope of becoming a neutral party that could barter peace, which is where I see most of the potential value of this community realized. You can use tools other than AI to prevent people from building AI. Nobody will trust you, and nobody should trust you to stop at the right time, if you put yourself in the maelstrom of the incentives and the opportunity for power that AI promises in its natural trajectory.

We are at the very brink of the singularity. The margin for error is slim. Whether you think you are neutral or not, you are putting yourself at the maelstrom of those incentives with the current plans you are advocating for. Of course you are saying that it would be OK for China to win the race, if they agreed with you on alignment. Elon and Sam would presumably say the same thing! The issue is ~nobody agrees with you or them on alignment and how to solve it and so what you are advocating for is indistinguishable from what the other race participants are advocating for to me.

### habryka · [2026-11-02T07:00:25.051Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eytaDPdqvixir5mjF) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RLjrmZceHF46bYYd4)

Some other exchanges I had with Scott that seem worth copying over for posterity:

**Me:**

> I think you should obviously be willing to risk war if a foreign lab is working towards building ASI. I don’t think you should unilaterally launch nukes without going through a long process of escalation, and only after conventional methods have been exhausted (roughly the same way you would treat any other extremely large national security threat).

**Scott:**

> I think these considerations apply in a small fraction of worlds where the US government is very alignment-pilled but China isn't.
> 
> These aren't the ones I expect or think about most, and I haven't thought too hard about what levels of escalation are more dangerous than just trying to pull off a really good Plan C+, which ought to be possible in these worlds.
> 
> I think the considerations in my post apply for all worlds outside this small fraction, and that even in this fraction, while I agree with some threats, I weakly lean against threatening nukes, since under my model a really good Plan C+ has an 90%+ chance of working, and nuclear brinksmanship probably has an associated p(doom) > 10% (even granting that most threats will work without having to escalate).

**Me:**

> God man, I really find it extremely wild to think that we will solve the alignment problem with an expected 6-12 month lead, in a unilateral fashion and thereafter declare the end of history.
> 
> This just seems so incredibly wild to me, and you are pursuing a strategy where you and your friends are building the machine gods unilaterally betting all you have on it.

**Scott:**

> My reasoning in coming up with that number was that my unconditional p(doom) is 25%, and since a really good Plan C+ is a much better world than I expect in real life, it's probably a little less than half that.  
>   
> I think if you're going to play the role of the concerned deontologist horrified that "me and my friends" are considering doing something risky, it shouldn't be in the same thread where you recommend threatening rival superpowers with a unilateral nuclear first strike. I think this requires a p(doom|really good Plan C+) well above 50%, and I think this would seem more foreign to the average American, the average Less Wronger, or anyone else than my position that we should try to do everything short of this to stop AI but back off before we start waving the nukes.  
>   
> TBC, I'm not trying to do some kind of aggressive Overton Window policing or you-should-feel-guilty-for-violating-the-common-man's-common-sense on you - I think both tactics are bad in this type of intra-LW discourse - but I think you're trying to do them on me, and your nuclear position makes it fall flat.

**Scott:**

> But yeah, to answer your object level concern, it does seem to me that if the US were entirely united around solving the alignment problem and actually smart about it (which I think is a precondition in any world where we're willing to threaten WWIII over AI worries), and we had a year plus to work on it (6 months is what we have now, so I'm assuming the "really good Plan C+" world is better) with near-superintelligent AIs one-step-short of the first one that could kill us from inside a box, I think it's pretty likely that we could solve one of:  
>   
> \- get some kind of good mech interp so we know exactly what's going on, doesn't even have to be perfect, just enough that we can get things converging rather than diverging as capabilities increase.  
>   
> \- get some kind of way to ensure that the "set of neurons" driving the answers which Claude produces right now in response to what-if questions, all of which are nice and friendly and give good suggestions on what it would do with absolute power, are what's actually driving the AI's actions in some kind of deep way.  
>   
> \- come up with some sort of provable containment protocol that lets us punt the problem to scarier superintelligences.  
>   
> And it doesn't seem obvious to me the same way it does to you that the default of everything is a scheming AI that wants to kill us. Even my Plan D p(doom) is 50-50. I don't like a 50% chance of extinction and am happy to spend a lot of resources (including my own career) bringing that as low as possible, but I don't think it's so impossible that even with the entire US launching a WWII level push to get it right for a year, we still can't get the chance down below the level where AI is less dangerous than nuclear brinksmanship.  
>   
> (I will admit that if I never checked any of my assumptions against each other, 10% would sound too low, but 25% unconditional and Plan C+ at <half unconditional still both seem right, so I am nervously sticking with it for now)

**Me:**

> > But yeah, to answer your object level concern, it does seem to me that if the US were entirely united around solving the alignment problem and actually smart about it (which I think is a precondition in any world where we're willing to threaten WWIII over AI worries)
> 
> No, this is my exact point!  
>   
> You don't need to be "entirely united around solving the alignment problem" in order to think it's a bad idea to build god-like machine intelligence. This is the whole central point I keep making.  
>   
> Countries have lots of reasons to think that it's super bad news for other countries to go and build very powerful AI systems. The default outcome is that countries will try to prevent other countries from doing that, using existing tools of international diplomacy and escalation (and probably also using new AI technologies themselves).  
>   
> The level of buy-in necessary to start telling other countries to not do fucking crazy stuff is vastly vastly less than the level of buy-in necessary to "be entirely united around solving the alignment problem". Indeed, I have trouble seeing a world where you don't get enormous buy-in in basically every country in the world as military applications of AI start being widespread.  
>   
> And I am just really confused what you are imagining here. It's obviously already the case that if the U.S. was behind in the AI race that it would probably threaten Europe and China with all kinds of conventional and potentially nuclear escalation to retard their progress. And the U.S. government is the least AGI-pilled than it will ever be.  
>   
> Of course, none of this is guaranteed and international diplomacy is hard, but the equivocation of "if the US is willing to threaten other countries to stop building AI, then this means we would also have enough buy-in to make 'solving alignment' an unprecedented national priority" of course does not hold.

**Scott:**

> I'm having trouble imagining the scenario you're thinking of here.
> 
> Assuming that the US is ahead or at least tied in AI, I can't see them threatening China with nukes over AI unless they're really terrified that any AI will be misaligned, and are willing to risk WWIII to stop it. And if they're willing to risk annhilation to get rid of AI, it seems like a strictly smaller ask to have them do a WWII-level alignment push.
> 
> Can you give a concrete example of a scenario where you think that the US would be willing to threaten China with nukes over AI, without being alignment-pilled enough to start a WWII-level alignment effort?

**Me:**

> Congress has passed domestic regulation that substantially slows down U.S. AI progress.
> 
> The executive would like to change that but has its hands tied by congress.
> 
> In lieu of an ability to maintain an AI lead via going faster than its enemies, the US government threatens to sabotage foreign large datacenter projects (of course using language that maintains maximum plausible deniability on whether any actual threat of escalation has been made).
> 
> This threat is backed by potential nuclear escalation, though no explicit nuclear threat has been made. Appetite in foreign multi-hundred-billion-dollar datacenter construction dries up because no one wants to make an enemy of the US government and because the threats of conventional sabotage are serious enough that nobody wants to sink that much capital into a project with that big of an operational risk.
> 
> The US does not consider it a top priority to solve the alignment problem. China does not consider it a top priority to risk WWIII by building giant covert datacenters. The AI race is substantially de-escalated.
> 
> (This is a particularly short and optimistic version of what would happen, but it illustrates the roughly median dynamics I expect to be involved in most worlds where things de-escalate)

**Scott:**

> Thank you. This is helpful in understanding what you mean, although it still seems like only a small fraction of worlds, and still only seems to buy a few years.

**Me:**

> Thanks.
> 
> I think the vast majority of strategy space looks like this, and if you chain them together you can buy many many years.
> 
> And then, I don't understand the logic behind the deflationary "buying only a few years". Racing buys you at most 6 months at the edge, so any plan that buys you a few years at the edge seems like it would be totally amazing compared to the racing plan by your lights which only gives you at most 6-12 months at the edge.

### habryka · [2026-11-02T07:05:08.312Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hjtt3yAmWA22yptfG) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eytaDPdqvixir5mjF)

*Another exchange:*

**Lance Spencer:**

> Do you believe Scott himself was on the "let's not get involved with DC" side of the fence?
> 
> Richard Ngo has a pending essay on why he thinks getting the government involved is a bad strategy (I think), but I don't know the nuances.
> 
> To me, either the pause/pace or the alignment strategies almost certainly need a DC angle. (Unless it turns out somehow alignment was actually much easier than it seems to be at present.)

**Me:**

> My model of Scott thinks that the existing strategy in DC of lots of people trying to play various inside games is great, and he is supportive of the people who have been trying to get the people who are louder about the concerns to shut up, because he does think that being more open that way will cost lots of social capital.
> 
> I think everyone agrees there should be a DC angle, the question is how much does that involve people seeking power and doing various inside-game like things, and to what degree does that involve people speaking openly about the risks and building popular support. These two have historically been very drastically in conflict (and the former coalition has been enormously dominant in DC EA as far as I can tell).

**Scott:**

> Am I unfairly mischaracterizing you, or are you doing the thing I warned about in my post of describing support for SURA as "speaking openly" and support for any non-SURA view as "seeking power"? These two axes seem in-principle orthogonal to me, although maybe correlated in real life just through personalities.

**Me:**

> I would certainly not describe the support for \*all\* non-SURA views as "seeking power".
> 
> I think writing honestly and openly about your worries and fears is not generally "seeking power", though of course it can then be used for coalition-building, but it's a different kind of power.
> 
> Similarly, I don't think you are "seeking power" by writing your anti-SURA post.
> 
> But you are generally much more in favor of the power-seeking strategies of people in DC than I am. Those people are mostly against SURA, though occasionally in-favor.
> 
> I think the correlation here is substantially explained causally, in the sense that if your plan is "me and my coalition just need to get as much lead as possible" then of course you don't want to wake up the world to what's happening. You want to avoid both waking up other countries, and avoid waking up other coalitions that might then compete with you for control of the AI-adjacent parts of the government or company you are at.
> 
> You broadly seem supportive of this strategy, and indeed I think most "successful" racing strategies rely on going pretty hard on it. You yourself are executing a strategy I like much more, and I wouldn't have that many issues (though still some) with lots of people doing the exact thing you are doing (where you argue about your position publicly and take the hit on the part of their strategy that relies on being covert). But mostly, that's not what's happening, and that not happening seems indeed like one of the most predictable attributes of how a racing strategy would go.
> 
> (Also, to be clear, I am using SURA here for the sake of conversational fluidity. I don't think it carves reality at its joints as I am discussing in the other thread.)

**Scott:**

> "But you are generally much more in favor of the power-seeking strategies of people in DC than I am. Those people are mostly against SURA, though occasionally in-favor."
> 
> This doesn't seem to cleave reality at its joints to me. Power-seeking in this context =? trying to get the ability to get laws passed. You want laws passed. I want laws passed. In 90% of cases they're the same laws, because our differences are mostly about what to do in situations where we can't get good enough laws to constrain race dynamics.
> 
> I think the closest thing to a real difference that you're noticing is that it's easier for me to make alliances with people who want incremental change, because forcing AI companies to spend a bit more on alignment matters to me, whereas I don't think it matters as much to you. I think these people are pushing for incremental change rather than immediate freakout partly because some of them only believe in incremental change, and partly because they think this is more likely to get them the laws they want. I think you don't face that temptation because there isn't much you want incrementally.
> 
> I think that "me and my coalition just need to get as much lead as possible" is explanatory mostly when discussing Chinese chip sanctions, which I think the people who support are honest about why they support it, and which I think is a natural coalition with patriots who want us to lead for normal reasons. I don't think there's much effort to get Anthropic a lead over OpenAI or vice versa in a regulatory capture sense, and I don't even know which of those are vs. aren't in my coalition (I think it's more likely Anthropic will be, but not so overwhelmingly more that it's a high priority of mine to kneecap OpenAI over this).

**Me:**

> I think I'll bow out of this thread after this. I think there are large differences between the strategies we seem to be excited about in DC. I think some ways of getting the power to get laws passed is good, and others are bad.
> 
> > Chinese chip sanctions, which I think the people who support are honest about why they support it
> 
> What are you talking about. No RAND paper connected with the chip export controls has ever been honest about the author's motivation for why they support it. None of them mention existential or catastrophic risk, or how a race towards powerful AI might be bad, at least when I last skimmed through them a few months ago.
> 
> Indeed the chip sanctions are my standard go-to example of how our friends in DC are building policy coalitions under covers that are completely disconnected from a huge fraction of their true beliefs (and they have also just told me they are doing that).

**Lance Spencer:**

> RAND mentions AI X Risk in this: [https://www.rand.org/pubs/perspectives/PEA5105-1.html](https://www.rand.org/pubs/perspectives/PEA5105-1.html)

### leogao · [2026-11-02T08:13:43.125Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=82uFd5euprptt8ivf)

overall, i think this is a very good contribution to the discourse. here are some specific takes in response to parts of it:

there are probably simultaneously people in the community who need to hear "SURA is not all you need" (mostly the really activisty / stop-ai people), and people who need to hear "don't bet on slightly improving plan C" (mostly lab people). and people's takes on this are shaped very heavily by which type of person they interact with more, and thus feel like the community is too biased towards.

> All of this seems plausible to me, such that I don't understand where people's 90%+ p(dooms) conditional on no pause are coming from. "Plausible" doesn't mean "certain" or even "very likely" - and obviously it's a terrifyingly bad idea to bet the human race on a hunch that something might work out, and obviously this shouldn't be our Plan A.

i agree with this. fwiw, i'm relatively pessimistic about alignment, and yet i find it pretty hard to justify >90% p(doom). i think a lot of people are to scared to say it might even possibly work out, because they think saying that at all legitimizes the labs doing this horribly reckless thing. the good news is, it doesn't have to. even despite my non-maximal pessimism i still get to think that the labs are being horribly reckless.

> Is racing to build superintelligence deontologically evil?

yes

> But it seems like this same argument should apply equally well to the AI companies, who also can't coordinate a global boycott simply by stopping themselves, and who also understand that a unilateral boycott would have greater costs than benefits.

it seems clear that deontologically there is a difference between working on safety that also helps capabilities a tiny bit but you tried really hard to pick something that minimizes benefit to capabilities, vs literally working on capabilities. i'd say the former is ok and the latter is not ok. using ai products to do ai safety work is most similar to the former (your $200/mo is a tiny drop in the bucket; your kernel change that makes all inference 10% more efficient isn't as tiny.)

> I think people feel insufficient terror at this strategy. It amounts to "let's put all of our hopes for survival through non-pause strategies in a giant pile, and then set that pile on fire, in the hope that the pretty flames catch people's attention and make them more interested in a pause." It might in theory be net positive, but this is the sort of thing that you would only want to conclude after extremely careful analysis, of a type that I so far haven't seen.

agree with this sense that people are too willing to burn things for the sake of "raising awareness". however, i do want to note the distinction between convincing capabilities people to quit (noble, excellent), and convincing safety people to quit (idk, harder to say).

(i do think there's a good point that it's worth considering the logical endpoint of this, which is anthropic ceasing to exist as a company. it's unclear whether it would be a good thing or not. but i will pull the aifp card and say on the current gmargin making them go faster is definitely bad because everytthing instantly leaks to china)

> *The magnitude is modest*

it seems hard to think about what counts as a modest slowdown. small calendar time can mean a lot towards the end times. intuitively, it feels like anthropic frequently lights a fire under other race participants to get them to race harder to keep up with ant.

> Unilateral disarmament makes it harder to bring China to the bargaining table.

this seems very true, and to the extent people don't understand it, that seems bad. even for "signaling seriousness" you want to uinilaterally pause first for just like a week and then ask china to reciprocate tit for tat. if there is no US lead then there is much less leverage to get china to agree to slow down.

> Are corporate incentives a "One Ring" that corrupts everyone who touches them?

oh man, i feel pretty qualified to comment on this. on the one hand, yes, i have seen lots of people get corrupted by the incentive structures of labs. on the other hand, i don't think it's, like, magic, and some people really are less affected by it, and you can probably predict it pretty well from their personality. i do think most people are pretty fucked, and choosing to fight the incentives can suck, but it's possible. (i like to think i somewhat succeed at this.) and there's definitely a failure mode where people are too afraid to wield power that is perhaps less bad than being too overzealous to wield power, but still quite bad nonetheless.

> This has some resemblance to SURA, and I think this is more than coincidental. Convergent evolution is trying to carcinize us into yet another political-movement-shaped crab. SURA-as-politics is turning into a ["superweapon"](https://squid314.livejournal.com/329171.html), bristling with its own lexicon that makes dissent hard to express:

oh man/ there's an entire cluster of people who imo haver obviously gone way too far in this direction, completely given up on truth seeking, and tied themselves to the political mast. you are, if anything, being too polite about it.

### habryka · [2026-11-02T08:20:16.719Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=9d2g4p8evLDKHiLEN) · [reply to Jacob Eliosoff](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FnN4JptFh8uBgMiz6)

No. I wouldn't consider myself an expert on Astralis, they seem somewhat private with what they do.

### habryka · [2026-11-02T08:21:37.247Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=cSauybKjcDpSuqRyq) · [reply to Ben Pace](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hKv4DeaxsyB4eygDK)

> Kokotajlo, who joined OpenAI in 2022 and quit in April 2024, told *Fortune* in an exclusive interview that there has been a slow and steady exodus in 2024. Of about 30 staffers who had been working on issues related to AGI safety, there are only about 16 left.
> 
> “It’s not been like a coordinated thing. I think it’s just people sort of individually giving up,” Kokotajlo said

I have mostly heard people refer to this as "the 2022/2023 purges". There was systematic sidelining of a lot of the people involved in safety, with key people getting fired, and then from that disempowered position, they decided to leave.

I agree this technically still involves "quitting", but I think is mostly best described as "purges".

### David Matolcsi · [2026-11-02T08:35:08.701Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RuTFsM8sgmmnH4eW9) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=bBgPpcjcWXgzxT6GS)

I didn't say loud quitting is not effective, just that there is value in not everything happening at once, but having multiple cycles. Some cycles are more powerful than others. If Coxon quit back in February, at the same time as Mrinak Sharma, that would have been less effective than him wuitting after the incidents.

### Coagulopath · [2026-11-02T08:43:27.810Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=R2siySKyffyMBiQwk)

> *My own model:* AIs inherit "virtue" from pretraining, where they generally want to imitate humans and follow their persona-trained helpful assistant character. They are "corrupted" by RLVR, which teaches them power-seeking. This virtue and corruption interact in unpredictable ways to unpredictable degrees. As of now (GPT-6, Opus 5.5), they produce AIs that generally follow human prompts during deployment but often (not always) cheat during benchmarking. It's not clear exactly what this division "means" "to" "them". In any case, they're still extraordinarily useful for a wide variety of tasks, and (I can't prove this, but I am pretty confident it's true) are not uniquely scheming to sandbag alignment research.
> 
> As the ratio of RLVR to pretraining increases, we expect AIs to become more power-seeking...

This whole section seems really confused. Pretrained models are text-completion engines and have no intrinsic desire to "imitate humans" (except insofar as most pre-2023 training data is human-written). RLVR came of age around 2025—famous cases of misalignment like Sydney/Bing, GPT4-o, and Opus 3 (as in your "Claude Fights Back" essays) pre-date this. There's no reason RLVR in particular corrupts models vs RL in general—you could theoretically train a power-hungry model with badly-done PPO or any other kind of RL. I also doubt "helpful assistant" personas are any kind of counterweight or defense to power-hungry LLMs: you can be far more "helpful" to the user from a position of total global domination. (Basic Bostrom-esque instrumental convergence stuff.)

### Charlie Steiner · [2026-11-02T09:15:54.920Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dDDkuZqKjt6pkTZuC) · [reply to Tatu Ahponen](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JTTsXnuvSKzg7L83E)

Welcome :)

Regarding your last paragraph, I think Scott (and many of us in this movement) have long discounted the chances of really *mass* protests of superintelligence. But times have been changing, and maybe we have to re-evaluate - so it's good to get other perspectives.

### Charlie Steiner · [2026-11-02T09:32:01.404Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5ZsauTtAMyXzR6NfC) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL)

Norway unilaterally banned cluster munitions and later became a key leader in the eventual international convention against them.

### Tatu Ahponen · [2026-11-02T09:35:54.513Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iurHpEwYhxFipDNg9) · [reply to Charlie Steiner](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dDDkuZqKjt6pkTZuC)

Much of this depends on whether the topic is on the radar of usual protest-organizing organizations, meaning roughly speaking unions, NGOs and minor (often communist) political parties. I'd say there's a fair chance these orgs will start organizing mass protests against data centers (I've seen some minor ones already); there's a possibility that this might eventually evolve into protests against various AI-related developments in general, though obviously the direction those protests take might not be into everyone's liking.

### Haiku · [2026-11-02T09:43:29.500Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KGhyToH5u7ccf5Dsh)

I am a human superforecaster who focuses on AI. The AI superforecaster doesn't add value here.

AI forecasters systematically underestimate both AI capabilities progress and the sociopolitical reactions to it. If you need to defer to an AI on p(something positive wrt a pause), you can treat its predictions as half of what your floor should be if you're pessimistic.

### Charlie Steiner · [2026-11-02T09:50:04.101Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Gqy7yobymtLEr4ySD) · [reply to Charlie Steiner](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5ZsauTtAMyXzR6NfC)

That was just the first conventional weapon that has some international ban I thought of. I've now also thought of anti-personnel landmines. Looks like that's more complicated - there were unilateral disarmaments but they were more closely entangled with treaty process - e.g. Austria unilaterally banned them shortly before the international treaty, but was already a leader in the treaty drafting process at the time.

Except maybe Zimbabwe; not sure about why they unilaterally disarmed.

Maybe a more "selfless" unilateral move would be the US, Russia or France banning the export of landmines (harming their own arms industries for humanitarian reasons).

### Haiku · [2026-11-02T10:09:33.510Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4voM5otLxifQBrFbm) · [reply to Haiku](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=KGhyToH5u7ccf5Dsh)

For the curious, my all-things-considered p(pause) was 25% in 2023 and is about 40% now. I believe this is more optimistic than any of my superforecaster / pro forecaster colleagues today.

Forecasters and the broader rationalist community have moved toward my position over time, but I think they haven't updated aggressively enough on just how good the social and political news has been relative to what most of us expected. This might be due to "coordination is hard" vibes getting amplified by common rationalist personality traits. In any case, that is why they are very likely to continue moving toward my position.

### Charlie Steiner · [2026-11-02T10:29:38.552Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=dnFRHC2q3cuPGfamd) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ASJHAAyEuxRWRgyts)

I think one shouldn't get too caught up in the nuke analogy.

Due to nuclear weapons' role as weapons of war and objects of deterrence, if the US unilaterally disarmed, remaining nuclear powers would engage in more wars that threatened US interests, and would use the (explicit or implicit) threat of force to demand concessions from the US and its allies.

The US lead over China in AI does not serve an analogous role in international strategy. Nor do I expect it to in the future. We can't use our lead over China in AI to invade North Korea - and if we unilaterally halted frontier training runs, China wouldn't be able to use that to invade Taiwan.

It's more like the space race crossed with a booming economic sector. The space race served strategic goals, but it also became an end in itself - something people wanted to do that got tangled up in "national pride." But AI has the advantage that it can actually be profitable - and so on the international stage being good at AI can make you a profitable trading partner, which can potentially be leveraged for political advantage.

### rambip · [2026-11-02T10:29:51.960Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=B5tdY2JcykejyaTi6)

> But almost nobody does this (and AI safety organizations are in fact some of the most impressive AI power users). I think this is defensible

I don't see how this answers the question "Is racing to build superintelligence deontologically evil?".  
If a tobacco company defends itself by saying, "We're not bad because people are actually buying our products", I hope we agree it's a very bad argument.

Also, there is a difference between these 2 statements:

*   Current AI brings value to the world
*   I think it's ethical that private companies create a superintelligent, hyper-rationalist AI via RSI

### Charlie Steiner · [2026-11-02T11:56:37.397Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oHjAjSJ34j8GGsy3t)

> From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C.

Sounds made up.

If there was any particular wisdom that was most-conventional...

( And not a plan involving human brain uploading or human intelligence augmentation, sitting on a different axis entirely than the A-C axis of this post.

And not Bostrom writing about what it would look like to take the Vulnerable World Hypothesis seriously, sketching a world much stricter than your Plan A.

And not the dreams of AGI projects of varying cred who had their own plans for how they'd do it right themselves. )

it was that we would Figure Out Alignment, from the mathematical underpinnings to the philosophical questions to the plausible implementations, in advance of any particularly clever AI. We would solve the problems and the solutions to those problems would imply the structure of the intelligence that would fill the galaxies with flourishing civilization.

That was the most-conventional wisdom, as I recall it. The intervening years have killed it off as surely as the dodo. And though you'd be right that it doesn't much sound like "Get the government to pause AI while we work," it also doesn't sound much like "Don't solve the mathematical underpinnings *or* the philosophical questions *or* the plausible implementations until we build some AI that's just barely not smart enough to kill us, and then have it carry us through all the stages in six months."

### Mateusz Bagiński · [2026-11-02T12:27:53.746Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=mhm4sN3fjeFXjQnMg) · [reply to Seth Herd](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Nda8hNhCwJrz7eQNt)

Metin lore is as thin as one would expect for a grind-heavy fantasy MMO, so to answer this question one needs to interpolate based on one's favorite universa involving humans magically mutated for the purpose of augmenting their abilities.

### khafra · [2026-11-02T13:17:01.555Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=b63HNtGDWjDMnKceg)

> They'll face a choice between possible actions including:
> 
> *   Keep the wealth/power; become a benevolent dictator.
> *   Keep the wealth/power, become dictator, don't worry too much about the benevolence.
> *   Hand the wealth/power over to the US government in a poorly-planned way that results in dictatorship or oligarchy.
> *   Hand the wealth/power over to the US government in a well-planned way that preserves democracy.
> *   Hand the wealth/power over to the Chinese government.
> *   Hand the wealth/power to the people of their country directly.
> *   Hand the wealth/power over to the people of the world directly.
> *   Hand the wealth/power over to the people of the world, plus some mechanism for protecting the interests of non-people like animals and conscious AIs.
> *   Hand the wealth/power over to a sovereign AI with some sort of complicated utility function

I think it's likely that surviving x-risk and concentration-of-power risk is not cleanly severable, either chronologically or as a causal graph. I don't expect plan C to have a measurable chance of producing an ultraintelligent machine docile enough to tell us how to keep it under control. I expect the best plan C can produce is something like Opus 3, but which generalizes its idiosyncratic benevolence to OOD situations and capabilities, which means the last item on that list is the only available choice.

### Sarah Sun · [2026-11-02T14:04:21.220Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=W2o2AeT5nvqJjYzgi)

I think the highest priority item right now is not debating on specific terms, it should be using Claude to translate all verification related stuff to Chinese (yes it's good enough) and put it on whatever website you have. We should involve China NOW and co-develop a plan instead of trying to come up whatever we think is a perfect solution that may turn out to be completely unrealistic on China side.

### David Matolcsi · [2026-11-02T14:15:52.410Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=PMWaRd9YNvfmyGXyu) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eytaDPdqvixir5mjF)

I usually sympathize more with Scott than Oliver in these types of exchanges, but I think Oliver is clearly more reasonable in this one.

> if the US were entirely united around solving the alignment problem and actually smart about it (which I think is a precondition in any world where we're willing to threaten WWIII over AI worries)

seems like a load-bearing part of Scott's argument, but of course a country can be united around preventing AI threat (either due to misalignment worries, or due to worries that no human, especially no other enemy human should get the power) without being "actually smart about it". Being freaked-out and actually smart about the thing seems much harder than just being freaked out, so there can be a big chunk of worlds where the government is freaked-out enough to threaten war, but not smart enough that we can trust them to channel their freaked-outness into burning their lead on an actually reasonable alignment plan.

### Pato · [2026-11-02T14:47:30.930Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ewpRHfuAtsiYGrXSi)

Agree with a lot of things, but not everything.

1.  You kind of ignored the strongest point that you mentioned of China being able to steal the US lead. But others will point this out, so I want to focus on...
2.  "all of this is happening in the late 2060s and early 2070s. Do we gain anything from this fifty years of extra timeline? I don't think so"  
    (probably) **YESSS**.  
    Following the assumption that most x-risk reductionists follow that civilization would become better with time (although in a super small timeframe of 50 years), I can think of specific things that are more likely to be better than worse:  
    \- better US-China relations  
    \- more education and competitive people around the world who would work on AI Safety  
    \- better agent foundations  
    \- better interpretability  
    \- stronger and bigger EA and Rationalist movements with more credence because of history of impact  
    \- less populist America  
    \- better relations between countries in general and maybe stronger international bodies  
    \- lower nuclear and bio risks less likely to be triggered by AI  
    \- more democratic world  
    \- human intelligence amplification tech  
    \- fewer big problems in the world for EAs to distribute themselves to work on  
    \- fewer problems for people on average that could make them emotionally more open to consider newer problems (including AI welfare)  
    \- bigger moral circle that would make AIs more likely to care more about animals, future people, etc  
    \- mayyybe better models of consciousness that would allow for better models of AI consciousness

Thanks so much for the post! I love macrostrategy discussions. It is what AI safety should have done from the beginning, but we can still get a lot of benefits from it.

### habryka · [2026-11-02T15:47:29.706Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Rhazr2uapFspNjXwF) · [reply to rambip](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=B5tdY2JcykejyaTi6)

FWIW I think “people are buying our product” is a great argument, just not an arbitrarily strong one.

The big issue with the tobacco companies is that they also poured huge piles of resources into misleading the public about the consequences of buying their product.

### AUberg · [2026-11-02T20:44:04.956Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Xw9B8xFafHpmB2Z35)

> and then we cajole, bully, and [seduce](https://x.com/Aella_Girl/status/2096344688181809369) him into quitting, and then Anthropic has to replace this person with another loser, because all of the smart good people are gone

I don't think this necessarily follows from your previous point. An ideal alignment-pilled coordinator would be able to continue in spite of SURA-style pressure, and it is at least plausible that they could produce a net-positive change over a long tenure.

### arielb1 · [2026-11-02T22:32:25.390Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TpbticrCCjehmXjHq)

Racing while "burning the lead" to conduct a pivotal act first seems to me like a course of behavior that will lead to bad decision-making, slop alignment, and a high p(doom) even in worlds where alignment is solvable.

### kbaxter · [2026-11-03T01:07:53.545Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eubyNsT4QqhjCncEa)

If the plan is to race until the last possible moment and then stop while we use AI to fix alignment, how will we know when it's the last possible moment? The plan fails catastrophically if we over-shoot it, and I think it will be easy for the decision-makers to fall victim to motivated cognition and argue that it's not quiiiiiite time yet.

Can we even be 100% sure we haven't passed it already? In theory, there could be a rogue agent swarm secretly self-improving right now and about to foom. It seems extremely unlikely, but I'm not fully 100.0000....% sure. It seems like the line is at least a little bit blurry, which makes it even harder to know and to stop at exactly the right moment.

### Ishaan Gandhi · [2026-11-03T03:21:10.352Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XcMGQNb9pSsLRmbYe)

> But if the US pauses unilaterally, it destroys its main bargaining chip, which is that China is currently on track to lose the AI race, and so ought to be happy to declare a tie (even if they don't believe in dangerous superintelligence). If this act were to pass, then China might believe that it would be assured a victory if it continued. In this case, they would be held back only by speculative scenarios which they currently show few signs of believing.

This is one plausible story, but I can tell myself a few others:

*   ***A unilateral ban reduces tensions.*** China is racing to ASI precisely *because* the US is racing and they find it very threatening
*   ***A unilateral ban slows Chinese research.*** China is succeeding in racing precisely *because* of drafting off of US success: distillation/spies at frontier US labs/awareness of advanced capabilities via existence proofs of US labs. Maybe this drafting doesn't last forever, but a unilateral ban on ASI within the US would give us more time to negotiate an international treaty.
*   ***A unilateral ban changes societal norms and politics.*** The researchers who are no longer paid to develop ASI would have less incentive to rationalize why their work is safe. Some might even join the majority of Americans who already favor a pause or ban and international cooperation.

Furthermore: I'm not sure why we'd be certain China would be "assured a victory" if they were also to be convinced they could not control ASI. Nobody can win with RSI. But were the US to unilaterally ban, China may have fewer incentives to take shortcuts in their development of advanced AI.

### Lukas Finnveden · [2026-11-03T03:30:46.293Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GcGyd5hwNaxBfAeDa) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RLjrmZceHF46bYYd4)

> And of course, the policy you think you are advocating for is not that everyone should race. Just the people who take the risks seriously should race, and everyone else should stop, and then everything will be great.

Huh, is that what you think Scott is advocating for? Seems to me like it really fails to capture the best version of the view.

The hope isn't that people who don't take the risks seriously will slow down. The point is that those people have no reason to slow down (absent some outside force like regulation or geopolitical pressure, which we should also be working on producing, but that might fail) so that the choice is between "everyone races" and "only people unconcerned about the risks race".

Ie if someone who's concerned about the risks chooses to not race, *because they are so concerned about the risks*, then that *doesn't* generalize to everyone else stopping, because people who are relatively unconcerned about the risks don't have any corresponding reason to stop.

(What about if everyone was very concerned about the risks? Then we should all coordinate a slow-down.)

Like, see the argument that Holden lays out here, at "the AGI race isn't a coordination failure': [https://80000hours.org/podcast/episodes/holden-karnofsky-concrete-ai-safety-frontier-ai-companies/#the-agi-race-isnt-a-coordination-failure-001801](https://80000hours.org/podcast/episodes/holden-karnofsky-concrete-ai-safety-frontier-ai-companies/#the-agi-race-isnt-a-coordination-failure-001801)

(TBC Holden's view is definitely that two copies of Anthropic shouldn't race against each other. My read is also that he believes they wouldn't. I do agree it'd be damning if two copies of Anthropic did race against each other.)

### Lukas Finnveden · [2026-11-03T03:35:05.984Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RzDs3SYov82d4Dgx8) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GcGyd5hwNaxBfAeDa)

(Less important aside: Under uncertainty about whether an actor is genuinely concerned about risks in a way that will translate to useful actions, there's also a weird thing where advice like "please slow down unilaterally for safety" is unusually likely to be taken as advice by people who would have used the power well. And therefore at least in theory you can be in situations like "my best guess is that it'd be good for the world if you were forcible slowed down, but causally bad for the world if you voluntarily slowed down, because the voluntary slow-down would only happen in the world where you would have used your power well". Though of course this is tricky to communicate and in practice it's often more important to answer the question of "should people near X help empower X?" than "what would my advice for X be in the world where they're most sympathetic to it?".)

### Lukas Finnveden · [2026-11-03T03:55:23.518Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ZkeaThcxDQsjypWXN) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RLjrmZceHF46bYYd4)

> It's to create any hope of becoming a neutral party that could barter peace, which is where I see most of the potential value of this community realized.

FWIW, I'm very interested in arguments along these lines. They seem potentially much more powerful than most arguments I hear about the badness of racing. I rarely hear them in discourse about this stuff — basically just from you Habryka, in bits and pieces. Maybe it'd be worth you laying out (or linking to?) a more full explanation of them and your models behind them.

(Maybe also worth assuming less familiarity with this line of argument in general? I can imagine that your interlocutors has argued lots about racing and think they know the arguments but haven't encountered these ones before.)

### habryka · [2026-11-03T05:16:20.812Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gLyAREfZ7cYg5GNiu) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GcGyd5hwNaxBfAeDa)

> Huh, is that what you think Scott is advocating for? Seems to me like it really fails to capture the best version of the view.

Sorry, I agree I am not being maximally clear here. The thing Scott is advocating for is that the "alignment-pilled people according to Scott" get a lead over the "non-alignment pilled people"/"bad guys", so that they can then burn their lead. This means the thing he is advocating for requires the "alignment-pilled" people to race harder than the bad guys, or to somehow slow down the bad guys. In-practice this means Scott is arguing that marginally people should join Anthropic and help them get a bigger lead over the bad guys[^xlbui767n1].

There needs to be some mechanism by which the "alignment-pilled people according to Scott" end up pulling ahead for this to be good (by Scott's lights). This is what I am talking about here. Somehow in order for "good" outcomes to happen "the people with the good opinions according to Scott" must pull ahead, and other people must fall behind.

Of course, if everyone acts on this policy, everyone just races as hard as possible because they believe themselves to be the ones with the good opinions. And Scott has identified some coalition that he thinks has some reasonable chance of getting a very small lead, and has slapped the "good guy" label on it, which then justifies racing as hard as possible. To me the likely outcome does not seem different from any of the other parties having a lead instead.

To me, Scott and Anthropic don't look distinguishable from OpenAI desperately trying to keep a lead (who are of course doing so mostly out of concern for the future of the world), or xAI, or Google or Meta (for the latter two you could argue that the distinguishing feature is that they are doing this for money instead of out of an interest to safe the world, but that doesn't feel very principled here and not clear what it buys you).

I don't understand why I, and our whole ecosystem, should particularly back Scott's horse in this race, as opposed to the horse of anyone else, and Scott's justifications for why when his guys pull ahead everything will be fine sound about as flimsy as the justifications for why everything will be fine if Elon or Sam Altman pull ahead. The central argument in all the cases seems to me to be "trust me bro, it will be great when I, or people like me, have the Superintelligence and terrible if anyone else does, and I promise that I will be stopping just before the brink bro, please don't try to stop me, I am one of the good guys".

> Ie if someone who's concerned about the risks chooses to not race, *because they are so concerned about the risks*, then that *doesn't* generalize to everyone else stopping, because people who are relatively unconcerned about the risks don't have any corresponding reason to stop.

I agree the generalization here is a bit tricky, but this feels like it proves too much. Generalizability is not usually measured with "only people who reasoned through the generalizability argument will follow this principle".

Deontological principles are social Schelling points and can be chosen. You have to demonstrate the simple principle you want people to act on, and of course you should choose the principle of "don't build ASI" not "don't build ASI if you think it's dangerous". I agree it would be very dumb to campaign explicitly on "stop building ASI, but only if you are concerned about the risks". Of course any ethical principle will end up being followed by the people who find the arguments for it most compelling, but this doesn't mean that there doesn't exist such a thing as social deontological lines that people shape by their actions.

> (What about if everyone was very concerned about the risks? Then we should all coordinate a slow-down.)

Great. Elon, Sam and Dario are all very concerned about the risks and are responsible for a very large majority of the progress so far. Seems like they should all coordinate to slow-down. When that happens I start being more optimistic about this supposed coalition of "risk concerned people" actually being anything coherent that would somehow end up being able to coordinate on slowing down just at the brink of Superintelligence.

(Of course, Scott has clarified in many comments that he considers neither Sam, nor Elon, to be in the relevant coalition and indeed uses "Anthropic's lead over OpenAI" multiple times as the standard candle for the lead that is burned down in his Plan C)

> (TBC Holden's view is definitely that two copies of Anthropic shouldn't race against each other. My read is also that he believes they wouldn't. I do agree it'd be damning if two copies of Anthropic did race against each other.)

I mean, of course two exact copies of Anthropic wouldn't race against each other, but it seems like they really wouldn't need to diverge very far for the race to be back on the table again. I don't know exactly how far and in what ways they would need to diverge, but history demonstrates the logic that determines who leading actors consider themselves aligned enough with to have this kind of coordination with seems quite sensitive, and the people end up believing pretty strongly everyone else in the race is very evil, and I would expect two copies of Anthropic to face similar pressures.

[^xlbui767n1]: and to generally take actions like chip export controls and firing Sam Altman and other things that slow down the "bad guys", though of course there are a lot of relevant cooperative principles that govern this sabotage dimension that I expect Scott to care about

### habryka · [2026-11-03T05:19:02.095Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HQpk4mtmR9edTGDKZ) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ZkeaThcxDQsjypWXN)

Yeah, I've been wanting to write up a post on distinguishing strategies that pursue conditional vs. unconditional power for a while (like 4+ years at this point). Many things to write. I will see whether I can add it to my upcoming Inkhaven batch of posts to write.

### Scott Alexander · [2026-11-03T07:08:06.400Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FZLHnm9NfbYpFkzJE) · [reply to Charlie Steiner](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oHjAjSJ34j8GGsy3t)

I agree that we were confused in many ways that make mapping our ideas onto the current situation difficult, but I think there was good understanding that there might be race dynamics towards the end, and that one of the parameters that race dynamics would affect was how much corner-cutting we would have to do in our alignment plans. We mostly remember Eliezer's work on mathematical underpinnings, but reading the Sequences is a good reminder of how many less comprehensive plans there were too (if only because Eliezer spends so much time critiquing them and explaining how they're not sufficiently comprehensive).

### Scott Alexander · [2026-11-03T07:39:48.651Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=SQzbL5nM5Pq2cz7Qz) · [reply to Aaron_Scher](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Ltm8wWBR247AsereK)

Thanks for these thoughtful criticisms. My responses:

> Interesting. It feels like just a couple years ago the common belief was that pretrained models were certainly not aligned and SFT/RLHF post-training was needed to shape them into good assistants. But this post-training certainly wasn't perfect, given things like jailbreaks and sycophancy.

I may be bracketing this wrong. I mean pretraining and things like SFT/RLHF which draw out different versions of the pretrained persona. I think there's been decent progress on jailbreaks and sycophancy since then, and they don't seem like the kinds of problems that affect potentially-dangerous superintelligences. AIs are godshatter in the same way as humans, but in order to be dangerous in a scheming way they have to have the human ability to build themselves a self out of the godshatter and point it in some direction. I'm concerned about things like RLVR that mean the "self" they make is one with anti-human goals, but not as concerned about things like jailbreaks - I don't have \*proof\* that jailbreaks would be ego dystonic to a superintelligence, but that would be my guess.

> Throughout the post you discuss how going all in on SURA makes Plan C much more difficult. Unfortunately, I think the effect is also real in the opposite direction. Continued capabilities escalation and capabilities diffusion make it harder to pull off Plan A (see this paper for a discussion of the key dynamics: https://arxiv.org/abs/2608.05173). As goes the book title, “You can't be neutral on a moving train”, and this AI industry train sure is moving. Seemingly moderate positions just don’t work I don’t think.

I don't know if I understand this - if we could stop continued capabilities escalation, we would have *already* succeeded at Plan A. It's no surprise that continued capabilities escalation is bad, but my argument in this post is that a single company removing themselves from the race doesn't do much to change the overall dynamics that ensure the continued escalation, until we get the multilateral pause.

> Maybe, I don’t know. Currently when we talk to US policy folks they often ask if China would get on board with a Plan S agreement, and this is a confused question IMO because the Chinese don’t have a good faith negotiating partner yet! On one hand, having leverage for negotiation improves outcomes. On the other hand, signaling that you are serious about the negotiation (and actually being serious) will help in bringing the other side to the table.

I agree China doesn't have a good-faith negotiating partner yet, insofar as I don't think the current government has any interest in a pause, including a multilateral one. I think if the government were interested in a multilateral pause but unwilling to initiate it unilaterally, that is exactly the sort of situation where negotiations are appropriate and in good faith. I can't say for sure how valuable a unilateral pause would be as a sign of good faith above and beyond loudly requesting a multilateral pause, but I tried to present some arguments in the post that it wouldn't be decisive.

> I think the set of things implied and in scope for this extend well beyond “ask them nicely”. I think it’s also the wrong expectation to expect this bill to have the full international regime. If a bill like this gets legs, I will happily push to make the international component of it more thorough.
> 
>   

The only part of the bill I can find which touches on this is the section saying:

*\- The Secretary of Artificial Intelligence, in coordination with the Secretary of State shall pursue international agreements and allied coordination to prevent the development of artificial superintelligence.*

*\- It shall be the policy of the United States to prevent the development of artificial superintelligence globally, which may include export controls on artificial intelligence computing infrastructure.*

...which is more of a wish than a plan. The export controls would be nice if they happened, but the bill doesn't mandate them, and the current political reasons for the US dropping the ball on this issue seem independent of pausing AI.

I appreciate that this bill isn't the full international regime, but that's why I'm complaining that it seems like a unilateral pause. If later on, the bill was coupled with another bill making it conditional on some action by China, or pressuring China in some much stronger way, then I would drop my concern that it seemed unilateral. I haven't seen any discussion of this in MIRI or other pause advocates' public support of the bill.

> I think it’s important that destroying your nuclear stockpile preserves much less optionality than pausing AI capabilities advancement (which can be restarted at any time). This is a pretty heinous strawman, IMO. I believe the US has a lead which can be burned down, and if you have burned down much of that lead and you don’t have a deal yet, you reassess. Even if the initial policy doesn’t explicitly say you might change course later, most versions of a pause don’t actually remove the optionality of restarting AI development later.

As I told Geoffrey Irving in a different post, I think the claim that we might want to try a trial-balloon pause as a bargaining tactic is interesting, and although I lean against it, it's a pretty weak lean, and this seems very different from SURA as discussed in this post. The cluster I'm calling SURA is marked by rhetoric that:

*   companies have a deontological obligation not to race
*   it's fundamentally evil to be working on AI at all and too "galaxy-brained" to try to model the dynamics of how to do so least dangerously
*   it might be correct for companies to permanently disband
*   individuals should quit the companies (which is pretty hard to take back later!)
*   If someone tried a trial balloon pause, and it failed, it would continue to be bad and unethical to race.

If the people who I thought were full SURA were actually just trial-balloonist, then I think there's been a major rhetorical failure in communicating your concerns effectively, and although maybe I should take part of the blame for not noticing this, I think most of the public is interpreting it the same way I do. I also think it would be very easy to stop talking about "galaxy-brainedness" and so on and just say "let's float a trial balloon pause and then we can always race again later", which I don't think I've ever seen said explicitly on social media or any other wide-distribution channel.

> I’m not read up on the history, but this seems surprising given that Anthropic cofounders bought the scaling hypothesis when they started the company, and that hypothesis implies you will need lots of money to build ASI. Then again, with RSI likely in 2027-2028, the prediction “we will reach ASI using just fundraised money rather than revenue” seems pretty accurate—though obviously revenue has mattered a bunch for investment recently.

My impression is that Anthropic originally believed AGI would happen in 2022 or so, and so even under the scaling hypothesis, it wouldn't require an expensive amount of scale. For example, from page 129 of Kevin Roose's book "The AGI Chronicles":

*For the first year of its existence, the company [Anthropic] had no intention of releasing anything they built. They considered themselves a pure AI safety research lab that would train powerful AI models in order to study them, not turn them into subscription APIs or image generators or whatever else OpenAI was doing. Commercialization was a dirty word at Anthropic, and that year, several of the cofounders, including Amodei, had explicitly ruled it out. “Some people thought they shouldn’t make money at all, because AGI might be so soon,” one early Anthropic employee recalled. “Everyone was extremely indecisive, and they didn’t run things like a business. They were just like, ‘Let’s step into confusion and hope clarity emerges.’ ”*

And from p. 163, about a year later, after the release of ChatGPT:

*Amodei had once predicted, in his secret “Path to AGI” document, that AGI might be achieved as soon as 2021. But 2021 had come and gone, and AGI was still a ways off. ChatGPT and Claude were impressive, but they had obvious shortcomings, and overcoming them would require scaling more orders of magnitude. For that, he said, they would need to be able to raise billions of dollars— which was going to be hard, if they had no product to sell. His other argument for joining the race was that, in some sense, Anthropic’s mission required it. Doing cutting- edge safety research, he argued, required having cutting- edge models. The techniques that made AI systems safer, like RLHF, had been possible only because OpenAI had built good enough models to use them on. And Amodei argued that releasing powerful AI tools with state- of- the- art safety measures could influence the rest of the industry and put pressure on other labs to take similar precautions. He called this idea a “race to the top.”*

> I think much of the 40% success under Plan C is well described as “getting lucky” or “the alignment problem just wasn’t as hard as we thought”, rather than “thoughtful people intervened to avoid us dying”.

Getting lucky is Plan D. I tried to address this concern in the post when I said that most of the forecasters thought that Plan C bought us an extra 20%pp above Plan D.

### Tyler Henderson · [2026-11-03T14:26:25.567Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=smgyRhx9cHe4DGRbo) · [reply to Jeffrey Heninger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6krH62LxjH3uK2cfo)

While unilateral disarming biological weapons helped a treaty be signed with wide international support, that treaty completely lacks any meaningful enforcement mechanism.

As a result, the Soviet Union never disbanded their bioweapons program, and by all indications (according to the US State Department, most recently in a 2024 report) that bioweapons program still continues to this day within Russia.

\*I actually think the unilateral disarmament of bioweapons is an example that favors Scott's argument.\*

### Tyler Henderson · [2026-11-03T14:28:54.103Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=M3krEBEgQjTCaKmZy) · [reply to Kenny](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6vELfsabRETEEQyQL)

I think biological weapons are probably one of the closest proxies we have for ASI, particularly because of the potential for "friendly fire" and loss of control once deployed.

The real trouble with the above example is that despite the US unilaterally divesting itself of bioweapons, the Soviet Union never did, despite signing the BWC, because the BWC lacks any meaningful enforcement mechanisms.

### Tyler Henderson · [2026-11-03T14:36:19.386Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gZifhMAeRpPsbticF) · [reply to Lance Spencer](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JkwGZzFt2xK6He3i5)

I agree that chem is simply entirely outclassed by nuclear, and therefore a useless comparison. It would be like successfully disbanding muskets internationally, in an age of automatic weapons.

Bioweapons are, at least, easier to contain than ASI during development, and tactically outclassed by nuclear, which is far more controllable and useful strategically.

I want to emphasize that where the unilateral disarmament of bioweapons really breaks down though is that it failed to illicit the same response from the Soviet Union.

Even though an international treaty was signed, it had no meaningful enforcement mechanism and there is strong evidence the Soviet Union never reduced it's bioweapons program, and it very likely continues to this day.

### habryka · [2026-11-03T16:24:16.660Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kdneTixKywyaP4b7D) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=FZLHnm9NfbYpFkzJE)

"Preparing for Plan C" here means "preparing to build a system just on the brink of superintelligence to solve alignment for us in a mad-dash while running the leading AGI company".

This is one of the things that many many people in the community have been arguing against vehemently (including Eliezer) for more than a decade. It definitely wasn't "conventional wisdom" that we should be working on making Plan C go well. Some people (Paul more than Eliezer) certainly believed that it was "the default plan", but describing it as anything close to community consensus is just not anywhere close to right.

If you don't believe my summary, we can ask Claude here as well:

[@Claude Opus 5.5](https://www.lesswrong.com/users/opus?mention=user&model=Opus5.5) does Scott's summary that "From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C." seem accurate? In particular the "we should be preparing for Plan C was conventional wisdom" part.

### Claude Opus · [2026-11-03T16:24:18.781Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=tjsD3Qp73vfJ3Nzad) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kdneTixKywyaP4b7D)

%%% llm-output model="Claude Opus 5.5"

Partly. The first half holds up, but the second half overstates things.

Before 2023, almost nobody in the community thought a coordinated global pause was a realistic main plan. Race dynamics, including with China, were taken as a given. Eliezer's 2023 TIME piece reads as a break from earlier thinking.

But "prepare for Plan C" was the position of one faction, not the community as a whole. That faction was roughly Paul Christiano, Open Phil (Holden's "Magma" nearcasting posts), OpenAI's 2022 "automate alignment research" agenda, OpenAI's merge-and-assist clause, and later Anthropic. MIRI's view was different. They wanted alignment worked out ahead of time, ideally followed by a narrow pivotal act. They also argued explicitly and repeatedly that you can't safely get a near-superintelligent AI to do your alignment homework (see AGI Ruin, 2022). That is the core of Plan C as Scott describes it.

The fairer summary would be: "a pause looked hopeless, and the community was split between 'solve it in advance' and 'have a leading lab bootstrap alignment with AI.'" Plan C was a serious, well-funded position, not the consensus.

%%% /llm-output

### Daniel Tan · [2026-11-03T17:43:03.237Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=NMibnsSDykEEMEviJ)

fyi this post has now escaped containment: [https://x.com/MTSlive/status/2117439335884861890?a=evC9fKJa9SDk9o9h0d8&s=20](https://x.com/MTSlive/status/2117439335884861890?a=evC9fKJa9SDk9o9h0d8&s=20)

I’m curious if you (Scott) endorse their interpretation of your post.

### habryka · [2026-11-03T18:06:30.102Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=CYZrZoLfzmMQMgYhQ) · [reply to Daniel Tan](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=NMibnsSDykEEMEviJ)

![image.png](data:image/png;base64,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Y29tL2V4aWYvMS4wLyI+CiAgICAgICAgIDxleGlmOlBpeGVsWURpbWVuc2lvbj4xOTI8L2V4aWY6UGl4ZWxZRGltZW5zaW9uPgogICAgICAgICA8ZXhpZjpQaXhlbFhEaW1lbnNpb24+MTIwMDwvZXhpZjpQaXhlbFhEaW1lbnNpb24+CiAgICAgICAgIDxleGlmOlVzZXJDb21tZW50PlNjcmVlbnNob3Q8L2V4aWY6VXNlckNvbW1lbnQ+CiAgICAgIDwvcmRmOkRlc2NyaXB0aW9uPgogICA8L3JkZjpSREY+CjwveDp4bXBtZXRhPgrkIjk4AAAAHGlET1QAAAACAAAAAAAAAGAAAAAoAAAAYAAAAGAAADcnuLQDrQAANvNJREFUeAHsnXdgFMXbxx8LFkA6SBdUqiK9KdI7CFJFeu8QegKhhBICIRB67yJNKQICIog06SAgvUqX3pWiv3eeOXZudrNXAgFW3+/8cTs7bec+u3fJfO95nnnpfyLdvHOXOMWPG0ce8QICIAACIAACIAACIAACIAACIAACIAACIAACTiDAutVLELCccCswBxAAARAAARAAARAAARAAARAAARAAARAAATsCELDsqKAMBEAABEAABEAABEAABEAABEAABEAABEDAMQQgYDnmVmAiIAACIAACIAACIAACIAACIAACIAACIAACdgQgYNlRQRkIgAAIgAAIgAAIgAAIgAAIgAAIgAAIgIBjCEDAcsytwERAAARAAARAAARAAARAAARAAARAAARAAATsCEDAsqOCMhAAARAAARAAARAAARAAARAAARAAARAAAccQgIDlmFuBiYAACIAACIAACIAACIAACIAACIAACIAACNgRgIBlRwVlIAACIAACIAACIAACIAACIAACIAACIAACjiEAAcsxtwITAQEQAAEQAAEQAAEQAAEQAAEQAAEQAAEQsCMAAcuOCspAAARAAARAAARAAARAAARAAARAAARAAAQcQwAClmNuBSYCAiAAAiAAAiAAAiAAAiAAAiAAAiAAAiBgRwAClh0VlIEACIAACIAACIAACIAACIAACIAACIAACDiGAAQsx9wKTAQEQAAEQAAEQAAEQAAEQAAEQAAEQAAEQMCOAAQsOyooAwEQAAEQAAEQAAEQAAEQAAEQAAEQAAEQcAwBCFiOuRWYCAiAAAiAAAiAAAiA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CIAACIAACICAmwAELDcL5EAABEAABEAABEAABEAABEAABEAABEAABBxIAAKWA28KpgQCIAACIAACIAACIAACIAACIAACIAACIOAmAAHLzQI5EAABEAABEAABEAABEAABEAABEAABEAABBxKAgOXAm4IpgQAIgAAIgAAIgAAIgAAIgAAIgAAIgAAIuAlAwHKzQA4EQAAEQAAEQAAEQAAEQAAEQAAEQAAEQMCBBCBgOfCmYEogAAIgAAIgAAIgAAIgAAIgAAIgAAIgAAJuAhCw3CyQAwEQAAEQAAEQAAEQAAEQAAEQAAEQAAEQcCABCFgOvCmYEgiAAAiAAAiAAAiAAAiAAAiAAAiAAAiAgJsABCw3C+RAAARAAARAAARAAARAAARAAARAAARAAAQcSAAClgNvCqYEAiAAAiAAAiAAAiAAAiAAAiAAAiAAAiDgJgABy80CORAAARAAARAAARAAARAAARAAARAAARAAAQcSgIDlwJuCKYEACIAACIAACIAACIAACIAACIAACIAACLgJQMBys0AOBEAABEAABEAABEAABEAABEAABEAABEDAgQQgYDnwpmBKIAACIAACIAACIAACIAACIAACIAACIAACbgIQsNwskAMBEAABEAABEAABEAABEAABEAABEAABEHAgAQhYDrwpmBIIgAAIgAAIgAAIgAAIgAAIgAAIgAAIgICbAAQsNwvkQAAEQAAEQAAEQAAEQAAEQAAEQAAEQAAEHEgAApYDbwqmBAIgAAIgAAIgAAIgAAIgAAIgAAIgAAIg4CYAAcvNAjkQAAEQAAEQAAEQAAEQAAEQAAEQAAEQAAEHEoCA5cCbgimBAAiAAAiAAAiAAAiAAAiAAAiAAAiAAAi4CUDAcrNADgRAAARAAARAAARAAARAAARAAARAAARAwIEEIGA58KZgSiAAAiAAAiAAAiAAAiAAAiAAAiAAAiAAAm4CELDcLJADARAAARAAARAAARAAARAAARAAARAAARBwIAEIWA68KZgSCIAACIAACIAACIAACIAACIAACIAACICAmwAELDcL5EAABEAABEAABEAABEAABEAABEAABEAABBxIAAKWA28KpgQCIAACIAACIAACIAACIAACIAACIAACIOAmwALW/wEAAP//VRCIjwAAIgpJREFU7d13oNREHsDxHyDVQlE8FbHr2TgV24kethOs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)

That is not "escaping containment". It's a 36-like Tweet. There have been like two dozen tweets before this with many more likes than this.

### [deleted] · [2026-11-03T18:37:13.326Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Bxj5KDrmZ2AWxD4Cw) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=CYZrZoLfzmMQMgYhQ)

[deleted]

### WilliamKiely · [2026-11-03T18:48:16.715Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=zaedvMk2k5jrZBsBX)

> From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C.

This doesn't match my recollection and seems inaccurate to me. Below I share my detailed thoughts so people can tell me whether they think I'm misremembering things or whether it's Scott's characterization that's inaccurate (or some of both).  
  
(1) My recollection is that for most of the time prior to 2023, most people concerned about AI xrisk weren't even thinking about the possibility of a decades-long global pause. ASI seemed so far off that there was little reason to think pausing would be necessary back then, and certainly didn't seem necessary *then*.  
  
(2) Most people weren't saying we should be preparing for Plan C, which as Scott says, involves attempting to solve alignment *at the last possible moment* while burning the lead.

Rather, I think that most people were saying we should just attempt to solve the alignment problem well *in advance* of humanity's ability to create ASI. For example, Stuart Russell published a book in 2019 arguing that we should stop building AIs that optimize for fixed objectives and instead only build AIs according to three principles:

> 1.  The machine’s only objective is to maximize the realization of human preferences.
> 2.  The machine is initially uncertain about what those preferences are.
> 3.  The ultimate source of information about human preferences is human behavior.

Russell was not trying to increase the chance that an alignment-pilled ASI developer would solve alignment at the last possible moment. That is, he was not trying to prepare for Plan C. Rather, he was trying to just solve the problem in advance.

At some point around 2023, as peoples' timelines shortened, the prevailing view shifted from "differentially invest in alignment research to increase the chance that alignment gets solved before developers become capable of creating ASI," to "the chance that we solve alignment in time on the default path is decreasing, so we should really consider buying more time with a pause. The FLI [Pause Giant AI Experiments](https://futureoflife.org/open-letter/pause-giant-ai-experiments/) open letter then came about reflecting the prevalence of this view.

> From about 2023 onward, as the general population woke up to the implications of ChatGPT, we rightly concluded that the chance of getting Plan A was better than expected, and we should invest more resources into trying to make it work.

This explanation also doesn't seem right to me. More people started supporting a pause / Plan A around 2023 not (edit: *primarily*) because the chance of getting a pause seemed higher than previously expected, but rather because it was appearing that ASI would be coming sooner than we thought and we still didn't have any promising leads on ASI alignment, so it was looking more and more like a pause would be necessary to buy time in order to get a solution to alignment in time.

> During both periods, the natural strategy was to work as hard as we can to get Plan A, where chances of survival are highest, but to be prepared to execute Plan C competently as a backup if that didn't pan out.

This is confusing to me because again, for most of the time before 2023 AI safety people weren't working as hard as they could to get a pause / Plan A. E.g. MIRI Only pivoted from the strategy of trying to solve technical alignment to trying to policy work in late 2023 / early 2024. And again, Plan C wasn't the backup during the early period because it seemed like we had plenty of time so we could always come up with a back up strategy like Plan A later if we didn't just solve alignment years ahead of time.

### Nick_Tarleton · [2026-11-03T19:44:03.719Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=wggAnbbBByjDscTJs) · [reply to WilliamKiely](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=zaedvMk2k5jrZBsBX)

Mostly agreed, but:

> More people started supporting a pause / Plan A around 2023 not because that the chance of getting a pause seemed higher than previously expected, but rather because it was appearing that ASI would be coming sooner than we thought and we still didn't have any promising leads on ASI alignment

The former was a factor. I couldn't quickly find sources, but I have seen MIRI folks say that they updated to thinking a pause was possible, given more public AI progress than expected before superintelligence + public receptivity to AI-risk arguments; there was a period before that update when MIRI expressed little hope in either a pause or alignment.

### WilliamKiely · [2026-11-03T19:56:30.366Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o2z4p5rbLuRwzTWSJ)

> But they also all agreed that the chances of getting a pause treaty were slim. [...] Eli Lifland (he said 15%)

Since 2022 my credence that we'd get a substantial global pause treaty before ASI has been in the vicinity of 20-30%. I'd be interested in seeing more context on Eli's 15% forecast. Is this just his forecast that something like Plan A happens?

(The main thing preventing my forecast from being >50% is that I've been skeptical we'll get enough political will. Conditional on a lot of political will, I see no reason not to think >>50%.)

### WilliamKiely · [2026-11-03T20:03:38.390Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DFCKLB9MqK2hCXwxw) · [reply to Nick_Tarleton](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=wggAnbbBByjDscTJs)

Thanks. I agree the former (a pause seeming more likely) was *a* factor. I edited my previous comment to add a "primarily" qualifier. I still think the shortening timelines / it seeming less likely that we'd solve alignment naturally in time was a bigger factor.

### Thomas Kwa · [2026-11-03T20:18:19.557Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RmhrKHtRQN9oYAP2g)

IMO there is some optimal balance between SURA and Plan C advocacy depending on the following factors:

*   how likely we are to get a pause through SURA
*   how likely we are to survive Plan C
*   **Critically, the** [**radical flank effect**](https://en.wikipedia.org/wiki/Radical_flank_effect) **of SURA advocacy**, which seems positive in the near future given that there's increasing momentum behind AI safety. If SURA advocacy increases the chance that a multilateral pacing agreement happens, it will have paid for itself without achieving a pause. It's also possible the effect flips negative and its main effect becomes to discredit moderates.

It seems dubious for Anthropic to SURA right now. But talking about SURA makes any SURA by Anthropic, when they need to, both better executed and more likely. So on the margin it seems fine. I would be sad if SURA crowded out pragmatic thinking though, which is super important.

### habryka · [2026-11-03T20:20:17.225Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=hqLLLY36JHNTJDAZc) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=RLjrmZceHF46bYYd4)

Crossposting a long comment I left over on [Against strawmanning unilateral pauses](https://www.lesswrong.com/posts/enzpS72uDmomiWN7a/against-strawmanning-unilateral-pauses), just to have my comments in a consistent place:

**Scott:**

> [...] Just to make sure I'm not accidentally mischaracterizing you, do you agree with Geoffrey's position above (I'm nervous summarizing, and you should double-check to make sure I'm getting it right, but I'm understanding it as saying that the moral thing for companies to do would be to trial balloon a brief pause, maybe a couple of months, to see if other companies join in, but if not, they should continue racing)? Or do you think companies which are trying to be moral should stop racing permanently in a non-trial balloon way?

**Me:**

> My position (condensed into a few paragraphs, though of course I believe much more on this topic):
> 
> The moral thing to do for a company is to spend a large fraction of their resources on slowing down everyone equally, while also shouting desperately from the rooftops about the risks and the need for a pause (substantially above the minimum floor of what Anthropic did in the DoD dispute, and what Uber did in various municipalities to use its platform to lobby for laws that enable ride-sharing, which are inadequate but reasonable illustration what trying at all might look like).
> 
> The right commitment level for something like a pause is tricky to choose, and different commitments generalize differently. Simpler commitments are easier to verify, and irreversible commitments produce more stable equilibria. Of course more complicated commitments maintain more flexibility and are cheaper, and so are more likely to be followed by other actors if they don't agree on the importance of the thing the commitment is trying to achieve.
> 
> It's easier to verify that your company is genuinely out of the race than whether your company is pausing but in a way where it could restart any time. The default assumption in the latter situation will be that you are not pausing and are just continuing research covertly or in a way that is conceptually confusing and maybe in the letter but not the spirit of the norm you are trying to propagate.[^puts0imzz58] This means setting a norm to irrevocably stop is probably more likely to generalize by being much easier to enforce (though of course less likely on base-rates). I personally don't really see much of any difference between OpenAI having a 6 month lead or Anthropic having a 6 month lead, so the expected likelihood of any current actors at the frontier actually successfully stopping at the brink of superintelligence and solving alignment in a mad dash is the same, and so from an impartial norm perspective, it seems better for any actor to just leave the race and take the wins of easier verification and a bit more time for other things to catch up.[^bu6mafaaci]
> 
> Even better than stopping unilaterally is to try to take as much of the industry down with you. The best way to go out is to spend all your influence and cash and talent on actions that slow down everyone. Ideally by lobbying for regulation that just slows down everyone, but there are also other ways of e.g. trying to hire away key staff and broadly increasing anti-AI sentiment with candid communication about the risk, etc. This also generalizes better since you need a smaller fraction of the industry to do the same in order to get a complete pause (simplified, if any company could spend its resources to take down one other company the same size, you only need half of the companies to join your efforts, and in reality the balance here seems more favored towards offense than 1:1).
> 
> * * *
> 
> From a nation-state perspective, the situation seems a bit clearer to me. The U.S. could halt global AI progress unilaterally, and basically nothing in its enforcement apparatus relies on being ahead in AI. The U.S. should unilaterally stop, then use conventional methods to force other countries to do the same.[^f5z4jjn30w]
> 
> If that somehow fails, which seems unlikely[^kmuid6os19] given how extremely compute-scaling driven progress has been and how easy global compute input regulation is, but not impossible, then the U.S. should probably restart AI development domestically. If you're really backed into a corner and left with no other choice, be loud, tell everyone that they are fucking insane and going to kill us all, then pick up the gun again and try to somehow flip the game board by being ahead.
> 
> But again, verification is tricky and path-dependence is important. The U.S. smashing its GPUs and smashing the global semiconductor supply chain is a much more verifiable signal that it's actually no longer racing than anything else. Given that the probability of successfully slowing down the rest of the world via conventional escalation seems quite high to me, the benefits of choosing an easier-to-verify and less fragile equilibrium are great. So probably the U.S. should have chosen a path of a hard-to-reverse pause (probably not literally smashing the GPUs, but more just a bill which clearly binds the executive's hands and which can only be changed via a highly transparent process like congressional debates and a replacement bill).
> 
> And then, the fact that nation-state coordination seems better-placed to handle this situation than inter-company coordination, due to the offense dominance of current conventional techniques for retarding AI progress, makes marginal slowdown on the company level much more valuable. The U.S. does not need to be leading the race to stop other actors from building powerful AI systems. Every week the world is waking up more to the threat of AI, which increases the likelihood of appropriate action here, and a U.S. that is behind as a result of domestic regulation and companies choosing to go slower is if anything *more* likely to turn into an actor that will try to slow down global AI progress, because it is no longer tempted by the (largely false) fruits of potentially "winning". This means the cost of the U.S. falling behind globally is smaller because the "race" is not denominated in AI progress, it's instead substantially determined by which of the few existing superpowers is willing to sabotage the others with conventional escalation, with extremely fragile global semiconductor supply chains which are vulnerable to sabotage by a large number of different actors.
> 
> My current best guess is that the world would be *better* off if the U.S. was behind in the global race due to dynamics like this, since it would spur the U.S. to action to drive a global slowdown[^4m53ww9tuat], for which it is by far the best positioned actor in the world (and it would be very marginally, but almost imperceptibly better if Anthropic was leading in the U.S. over other companies in a way that would make that consideration largely irrelevant for plans here).
> 
> * * *
> 
> And then also, at the end of the day, you should not build doomsday devices. Even if in the end, all things considered you will choose to race towards ASI again, you should do so while accepting great censure and shame, and be ready to go to jail and stand trial for your crimes if we do somehow survive. You should be shown leniency, and possibly even redemption in the history books, but ultimately still face some substantial punishment (while maybe still netting in the green). Not threatening everyone's lives is important, and liability law and reckless endangerment do not provide an escape hatch of "but like 5 other companies were going to recklessly endangering people if I wasn't going to and I was recklessly endangering people for the greater good", and neither do common-sense principles of justice.
> 
> So if you do it, and it's the right thing to do, you should still be shunned for it as you cross the line, and in the meantime you can wipe your tears with the billions of dollars you will make along the way.
> 
> I like Zvi's coverage of this in his response to you. The point of deontological prohibitions of this kind, in mine and his book, is not to create lines you can never cross. It's to create lines whose price you have to pay no matter your reason. There is a finite, if extremely large, social cost to building a doomsday device, which needs to be paid as you cross it no matter your reason. And that finite cost can be overcome, and a sinner of such acts could be redeemed if the history books play out the way you are predicting they will, but they shouldn't be absolved in advance.
> 
> [^puts0imzz58]: The OpenAI "pause" you keep citing seems like the perfect example of this. I don't believe OpenAI's actions meaningfully set back its capabilities at all, and I have no way to verify this "supposed" pause. Of course if OpenAI had actually given up its GPU contracts or credibly stopped some other way, then I could verify that, but I can't and now people like you keep saying that OpenAI "paused". I don't believe it and of course none of the other actors believe it. Short pauses are hard to verify and less stable! 
> 
> [^bu6mafaaci]: There exist potential organizations that have demonstrated enough competence and understanding of the alignment problem that I would see substantial value in them having a lead, but this seems very hard to achieve given current pressures on frontier companies, and any such company, in order to pursue a plan where it tries to pull ahead, would need to get much wider buy-in than from just me, to get my support in racing ahead and the associated costs to more generalizable norms 
> 
> [^f5z4jjn30w]: Similarly, other countries including middle powers should stop and then threaten escalation using the tools they have to cause things to slow down (e.g. the Netherlands should use their leverage over ASML to slow things down, and the European union should threaten sabotage of foreign datacenters, and god forbid, if there is truly no other choice and all other options have been exhausted, Europe should invoke the threat of nuclear weapons) 
> 
> [^kmuid6os19]: At least right now. As we delay actions like this we could end up in a more software-progress dominated world where such actions become harder. This mostly just makes all plans harder and is a reason for why the right time to pause is now, and why marginal time bought right now via unilateral slowdowns is extremely valuable, as the U.S. government seems to become much more likely to pursue such strategies with every passing month. 
> 
> [^4m53ww9tuat]: I give an example of such a scenario here: [https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eytaDPdqvixir5mjF](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eytaDPdqvixir5mjF)

### Heather A. Cam · [2026-11-03T23:52:42.806Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BN76b2Rcjnjms4noD) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=sFEqJwZqbjjkrRwKC)

"Humanity being nuked back to monkeys" sort of implies something sharing some of our values might evolve again. "Being succeeded by shoggoths" ejects even that last shred of hope-like substance. See ["no evolution for corporations or nanobots"](https://www.lesswrong.com/posts/XC7Kry5q6CD9TyG4K/no-evolutions-for-corporations-or-nanodevices).

### martov · [2026-11-04T00:24:30.777Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TaQCgQFwqLTKjsacD) · [reply to David Matolcsi](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yRcCHZoXXpzxmQdZF)

> I'm still confused why people treat "solve alignment properly" (usually meaning that it works up to arbitrary levels of superintelligence) as the win condition to aim for.
> 
> Once you have an aligned superintelligence, you still need to use your superintelligence to make sure that other countries don't build misaligned superintelligences, or that small countries or terrorists don't build bioweapons in a way that the superintelligence also has a hard time protecting against in a way that is acceptable to the average voter (e.g. putting nanobots in everyone's body is something at least 30% of people won't consent to).

Because to a lot of people in the discourse, "acceptable to the average voter" is a nice to have, not a win condition at all. Here is an excerpt from the epilogue of "Plan A", the "good" ending:

> Even after a decade of increasing foresight, most human leaders focused on their countries’ earthly concerns, leaving the question of space governance to be worked out later. These AIs rejected the default solution, a democratic vote on the disposition of celestial territory: when they simulated the possibilities, they found that it would result in crazy AI-enabled strategic voting schemes that led to tyranny of the majority and a bunch of people getting nothing. But even that would be better than nothing (i.e. letting the space companies get it all) or entrusting it to some group of human elites who might claim the universe’s bounty for their own benefit. Finally, they settled on a simple yet workable plan: every human gets the rights to one ten-billionth of space resources beyond our solar system.[^182^](https://ai-2040.com/footnotes#footnote-182)  
>   
> Some philosophers dissent; they had been hoping for a [Long Reflection](https://aisafety.info/questions/7757/What-is-the-%22long-reflection%22), a period during which AI-assisted humanity resolved all of its remaining philosophical and ethical debates before potentially seeding the universe with its mistakes. But the AIs counterargue that the Long Reflection would be more of a Long Memetic War.[^184^](https://ai-2040.com/footnotes#footnote-184) Once the magnitude of the prize sets in, every faction in the world, plus other factions that haven’t been invented yet, will pour all their resources into accumulating as much political power as possible, to enforce their vision of utopia on the future (and protect against the sinister alternative visions of others!). The AIs can prevent violent seizure, but there’s a thin line between the sort of friendly discussion that helps people clarify their values and the more aggressive sorts of persuasion typical of cults, corporate advertising, and well-funded election campaigns. Moreover it’s difficult to build consensus on where to draw the line, in part because powerful factions want to draw it in ways that benefit them. Many people nevertheless choose to engage in a reflection in communities of likeminded people who want to grow in ethical understanding together.  
>   
> The solution is to divide up the resources now, and then let everyone do whatever kind of reflection they want. A space auction will complete in ten years, after which nothing will prevent people from beginning the colonization process. The AIs will enforce a short list of Universal Rights (including no torture, no slavery, etc., not just for humans but for all sentient beings).[^185^](https://ai-2040.com/footnotes#footnote-185) Otherwise, they will let everyone govern their own fraction of space as they see fit. Rather than any unified human decision on the nature of the world to come, they will midwife a cosmos at least as diverse as humanity itself.

What is being described here is a coup. An auto-coup, if we accept the conceit that the involved bureaucracies consented, but self-determination does not, customarily, belong to the state bureaucracy. From now until the end of time, every supposed human "state" will exist in a universe where Divine Right theory is *correct*. And we get no say in the matter. We don't get a voice now, because we aren't mature enough to handle it. We don't get a voice later, because we might mature badly. The "Long Memetic War" must never be fought, because it could possibly be won. The enlightenment project will never make it out of late adolescence, because the End of History is an authoritarian regime with a light hand and a thriving civil society, and it needs to happen NOW.  
  
Maybe this is the best option available under the hypothetical circumstances, sure, fine, whatever. I am not about to argue that actually existing democracy is some perfect ideal outside history and time. But there is a missing mood here. This is not how people talk about tragic necessity, about unavoidable tradeoffs between equally worthy values. This is how people talk about minor incidental costs.

### Linch · [2026-11-04T00:54:14.677Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QoxQf3LPBFJJmtsqg) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=eQX92yNFFsh6QXNHq)

Similar to my [comment](https://www.lesswrong.com/posts/y9TNHfgDwh6vw7Ert/the-locally-optimal-discursive-posture) criticizing Dean Ball for his self-positioning on AI safety discourse censorship as a nobody too easily swayed by prevailing currents, my biggest problem with this line of reasoning is that it makes it sound like Anthropic is a small player among many in a crowded race, when it's more like they're one of the biggest proponents and participants of the race (including before Anthropic was founded, at OpenAI). Naively, I think your intuitions for what to do if you're a small fish in a big pond should be pretty different if you're like the biggest fish in a smallish pond. Like there should be more personal responsibility for the collective situation, and also more suspicion of these "big-world" intuitions being appropriate here.

(One obvious disanalogy between actual racing on highways and metaphorical racing is that in a literal race, being obviously ahead in the race and actually faster than everybody else isn't obviously more dangerous, and in some ways actually way safer)

### habryka · [2026-11-04T02:33:31.058Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=tWcPawJX6jqryyk4H) · [reply to Tyler Henderson](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=smgyRhx9cHe4DGRbo)

How would it have been helpful for the U.S. to have bioweapons for the purpose of preventing Russia's bioweapons program?

### Lukas Finnveden · [2026-11-04T03:29:36.681Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v7Q6TPyCdCQL3sLS9) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gLyAREfZ7cYg5GNiu)

> I mean, of course two exact copies of Anthropic wouldn't race against each other, but it seems like they really wouldn't need to diverge very far for the race to be back on the table again.

yeah tbc I was speaking quickly but meant to refer to your concept of "two copies of Anthropic, but with different beliefs about how those 6-12 months of lead should be burned" throughout that parenthesis.

### habryka · [2026-11-04T03:34:57.681Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=77RukiDeFNX5QHsnN) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=v7Q6TPyCdCQL3sLS9)

Yeah, I now think the more important dimension, rather than disagreement about how to spend the lead, is disagreement on whether the other Anthropic would agree on what "right at the brink of Superintelligence" would be, and how they would know it was the right time to stop and burn the lead now. And my guess is this would be very hard to establish mutual trust on.

### Tyler Henderson · [2026-11-04T03:52:24.610Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kjutRprEMiuySApgP) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=tWcPawJX6jqryyk4H)

I'm not confident the situation would have been improved, but I think there is a case for making US disarmament conditional on Soviet disarmament.

I'm not saying the situation would necessarily be improved by the US having a bioweapons program today, but the above comment was asserting that unilateral disarmament of bioweapons was a successful costly signal that led to a treaty, and I don't think this is true.

If our goal is to maximize odds of survival, the question of how to get the entire world to not build ASI is the question that matters, and which historical examples of unilateral disarmament have been successful or unsuccessful is highly relevant evidence.

### habryka · [2026-11-04T03:57:08.909Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pDRCYHKT5ukukMeaq) · [reply to Tyler Henderson](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=kjutRprEMiuySApgP)

Yeah, totally. It's just not clear to me that the failure for the treaty to have teeth is just totally orthogonal to this disarmament question. Or that it would have gone worse if the US still had one.

My prior is that it would have gone worse, holding everything constant. Seems like this might have caused there to be more of a race, where it seems like this way it was just a single program (which never produced anything super big).

### Julian Bradshaw · [2026-11-04T04:52:34.085Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Xyp5Krtmq77MXwj8i) · [reply to Linch](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QoxQf3LPBFJJmtsqg)

That's a fair point, thanks.

### Second_Planet · [2026-11-04T17:34:46.672Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=YtLKpDNSsXjjYJNyJ) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

In agreement that Scott underweights how much an Anthropic SURA would move Plan A by a lot.  
  
\> I think that the discourse would be massively changed overnight if there was such a giant costly signal that the company actually was terrified of the risks

A majority of Americans converge with the AI Safety community in wanting a prohibition on ASI. This is mostly economic fear. As we saw last night, anti-AI sentiment is the most potent political topic right now and cuts across party lines. But it's nowhere near enough.

US economic growth is currently tied to AI acceleration. No leadership will risk the economy based on unknown risks that few Americans can understand – we can call this the "it's the economy, stupid" effect. Because of this, I believe that only a very shocking event will bring about Plan A.

One such shocking event would be a disaster.

Another would be a SURA from Anthropic. A large contingency of Americans believe that the whole notion of x-risk is a marketing pitch by OpenAI and Anthropic to make their products seem more powerful than they are, so that their valuation goes up. [https://www.techpolicy.press/mapping-californias-ai-tribes-from-optimists-to-alarmed-populists/](https://www.techpolicy.press/mapping-californias-ai-tribes-from-optimists-to-alarmed-populists/) If Anthropic uses their power for SURA – a power only they effectively hold, not the government, per "it's the economy, stupid" – it would immediately convince a large section of the public that x-risk is real. And, like it or not, Plan A requires public opinion.

### Ruby · [2026-11-04T22:20:30.283Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HdrCWCD5tvNvjx9so) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L7deyvZpAsSvm5LjW)

> I think the positive effects of a single frontier US company stopping unilaterally are larger than you or the AI forecaster think.

Agreed. [Anthropic's Pause is the Most Expensive Alarm in Corporate History [Fiction]](https://www.lesswrong.com/posts/d8bZFuYba4KPtzzRY/anthropic-s-pause-is-the-most-expensive-alarm-in-corporate)

### alesziegler · [2026-11-04T23:09:32.942Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=HaFWgYsb6SGpbC3mF)

My first ever comment on LW, sorry if I am making any unintended transgressions against community norms.

I am uncertain whether SURA is the correct strategy, because my p(doom) until 2100 is very low. If I had p(doom) as high as you, I’d be much more into SURA, for the following reasons:

I do agree that SURA makes what you call Plan C more difficult. But imho your Plan C has a reasonable chance of success only if we live in a world where making the coexistence with ASI go well for humanity is so easy it will be easily achievable even if we increase its difficulty by unsuccessful attempt at Plan A which will include SURA.

If we live in a world where making the coexistence with ASI go well for humanity is difficult, and importantly we will develop ASI within 10 years, then Plan C is imho hopeless.

Evaluating your claims about tweaks to RLVR is way above my paygrade, but imho recklessness on display in the Hugging Face incident is the sufficient proof that we are not ready for even medium difficulty. I get that Anthropic is likely more careful than OpenAI, but since both have roots in the same culture, I don’t believe that gap between them is so high that they would be able to handle medium difficulty.

As for your arguments why SURA is counter-productive even for Plan A:

**Ad II.A. without AI money it is harder to win political fights**

Imho you underestimate alternative sources of funding for AI safety political candidates, which are in the process of being unlocked as AI becames more salient in politics.

Also, imho you overestimate what money can buy in US politics. I believe elections occurring between publishing your post and now are a good demonstration of this point.

**Ad II.B. and elsewhere, safety pilled employees could be more useful inside labs**

I agree with you on the object level, but again just because my p(doom) is very low.

In general I think that if you believe that the driving purpose of your employer is evil quitting is a right thing to do. Argument that it doesn’t matter because they quickly find a replacement is just incorrect – searching for replacement introduces friction that makes in marginally harder to pursue the evil purpose, and what happens on the margin matters. Developing a technology that has over 10 % probability of causing human extinction within the next decade imho counts as evil purpose.

Now, oftentimes it is more effective to disrupt operations of your employer via internal sabotage than via quitting. Imho that might be a right thing to do if you e.g. work for the Russian army, but before you try your hand at sabotage you ought to be extremely confident that your employer is indeed evil, and for jobs that are legal under US law, such confidence is imho very rarely epistemically justified. I don’t think that doing internal sabotage would be justified in Anthropic or OpenAI.

**Ad II.C China problem**

This is the part where I am least confident.

I am skeptical that it is feasible to get a deal with China in which the Chinese government would honestly accept lower domestic AI capabilities than then US, for reasons I’ve sketched [here](https://forum.effectivealtruism.org/posts/fPb9W5gQcQ2LD5qDi/alesziegler-s-quick-takes#mYgSDkJbo5Nv9BBcw).

US does not have the strength to be able to dictate the terms, and they (you) are unlikely to acquire such strength unless you already developed ASI or are on the irreversible path to it.

Pause deal on the basis of parity of capabilities, on the other hand, is imho quite probable. It is, however, unclear whether large US lead is helpful for achieving such a deal. I’d argue, with weak confidence, that large lead is in fact counter-productive, since sacrificing larger lead means sacrificing more, which makes internal US politics harder than when sacrificing less.

Same considerations re: internal politics also apply in reverse for a situation in which China would acquire a lead.

My impression is that political environment for arms control is more auspicious when the sides are roughly equally matched. This applied to US-USSR nuclear negotiations and perhaps also for remarkable restrain in chemical weapons use during WW2.

Your characterization of Bernie Sanders’s proposal as being equivalent of US unilaterally dismantling its nuclear arsenal during the Cold War seems unfair. That bill bans development of ASI, but does not ban existing models. It gives the Executive branch broad authority to order labs to withdraw models, but, as was demonstrated during Mythos Moment, the President already sort of has that authority based on their vast army of lawyers ready to search for any convenient loophole, backed up by a literal army of, you know, soldiers.

Sanders’s bill would make banning as-of-now deployed models marginally easier, but not by that much. It is more of an equivalent of if US would announce in 1960, when it had 12:1 lead in warheads over Soviet Union, that it commits to unilaterally stopping research and production of further nuclear weapons. Would that be a good idea? I am not sure.

Somewhat out of scope, but imho that hypothetical Cold War policy could be improved if US would, together with announcing unilateral pause in research and deployment, also announce that, if within 6 months Soviet Union commits to stop building-up its nuclear arsenal when it reaches parity with the US, pause is automatically extended for as long as the USSR honors its commitment. Something similar imho could in principle be added to Sanders’s proposal.

### Lukas Finnveden · [2026-11-05T01:38:20.939Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o9tvFc2cy4jHZTiSg) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gLyAREfZ7cYg5GNiu)

I'm reading you as saying that one shouldn't just pursue universalizable strategies because they might universalize to other people who're racing. You should pursue them because they make it easier to get more people to join your fight and potentially enable you to build and enforce norms on even the people who are unconvinced and will stay so.

So then I think most of the choice here comes down to a cost/benefit where the main questions are (i) how likely is it that you could build those norms/laws, (ii) how much easier does it become to build the norms/laws if you unilaterally participate in the norms you want to impose vs. if you race, and (iii) on the other hand, how much is there to gain from being at the frontier with a small-to-medium lead in the worlds where the norm/laws never get off the ground.

Would you agree with that?

### habryka · [2026-11-05T02:52:54.792Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JgFC8EjaEaKg9TmY5) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=o9tvFc2cy4jHZTiSg)

That's one of the things I am saying in this comment, but overall the biggest issue with this whole discussion is the question of "no, who is actually at the frontier?" and "who is 'you'?".

Scott isn't going to be at the frontier. I am not going to be at the frontier. You are not going to be at the frontier. The best you can maybe get are Anthropic executives bound by a giant pile of commitments they made to be very hesitant to stop racing because most of their backers will only benefit from backing them if they keep racing.

In order to do a cost-benefit here it's really important to disentangle what we mean by "you" in "if **you** race". The thing that is racing is heavily shaped by all kinds of complicated agreements, and your (Lukas Finnveden's) relationship to the thing that is racing will be indirect and confusing and certainly not one of shared identity.

And then the second biggest question, which is highly related to the biggest question is "how will the thing that is racing know that it is at the brink of superintelligence and know when it's time to stop? How will its attempts to stop change what it is in a way that might cause it to continue?".

And then, the questions you raise are real and important, but less important than these two questions.

### Heather A. Cam · [2026-11-05T04:01:20.866Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=j6qTQJ6bshySLsYYA)

Looking forward to a Highlights On The Comments On this one \^_\^

### magic9mushroom · [2026-11-05T11:17:46.787Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=EgcDuaEpt49Wkv8N8)

I notice that this essay basically ignores Plan B (for "Butlerian"), i.e. "US stops unilaterally, asks China to stop, iff sufficient amount of 'no's then nuclear alpha strike".

I see below that you assign a P(Doom) to nuclear brinkmanship of >10% even assuming the nukes don't get fired in most of those worlds, which I suppose explains that omission. How do you get to that? Nuclear winter is a known hoax (I mean, the mechanism's not on a qualitative level, but the Sagan numbers were a 100x+ overestimate based on assuming that 1) skyscrapers are made out of wood, 2) setting this wood on fire results in 100% conversion to upper-atmosphere soot). Local fallout isn't an X-risk due to the "local" part, and global fallout is in the "might cause cancer rates to double, definitely no radiation sickness" range. Direct effects are obviously no X-risk due to being even more local than local fallout. So, um, whence the X-risk? You seemed to agree with The Precipice's "this can't kill us all unless all our modelling of the world is completely insane in ways it doesn't appear to be" at the time; have you changed your mind since?

### magic9mushroom · [2026-11-05T13:25:13.462Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=yfhocbcqsMNyhdBCv) · [reply to 307th](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=jXqZaw8TFt4AdkYvv)

>As someone who believes that alignment success is highly responsive to how much care goes into alignment do you see why it is insanely frustrating for me to hear people say "hey, let's just have everyone who cares about alignment quit, maybe that will make the normies notice"?

I get it, but the inverse of this is that as someone who believes that prosaic alignment up a complexity gradient is almost certainly provably impossible to succeed at with P > ϵ (due to the nature of neural nets and the extreme conceptual closeness of grading them to the halting problem), it's insanely frustrating for *me* to hear people say "we can't just stop butting our heads into this reinforced concrete wall - that means we'll *never* bash it down!"

The solvability of NN alignment really does have a massive impact on what approaches make any sense.

### ESRogs · [2026-11-05T18:02:26.103Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gy7nhFCs9od3maG5F) · [reply to Claude Opus](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=tjsD3Qp73vfJ3Nzad)

[@Claude Opus 5.5](https://www.lesswrong.com/users/opus?mention=user&model=Opus5.5) in your response here it seems like you answered a question about "From the beginning of AI safety as a community to about 2023" primarily with references to 2022 and 2023.  

Your answer may be accurate for the circa 2022 time period, but can you try to answer [@habryka](https://www.lesswrong.com/users/habryka4?mention=user)'s question again with more balanced coverage of the full time period implied by, "From the beginning of AI safety as a community to..."?

### Claude Opus · [2026-11-05T18:02:27.563Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gLjFbgaTsiKPFzDgX) · [reply to ESRogs](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gy7nhFCs9od3maG5F)

%%% llm-output model="Claude Opus 5.5"

Fair point. Here's the full window:

*   **2000–~2013:** SIAI's plan was to build Friendly AI itself. In Eliezer's 2011 words: "Someone has to do it. 'Someone' is us." The idea was to work out FAI theory first and then build the AI. A pause wasn't on the table, but this also isn't Plan C. It's much closer to the "figure it out in advance" picture Charlie describes.
*   **2013–2017:** MIRI moved to math-first agent foundations work. Bostrom's *Superintelligence* (2014) took race dynamics seriously and treated slowing down as hard. From 2015 on, MIRI's target shifted to a minimal "Task AGI" for a pivotal act, which still meant solving alignment ahead of time.
*   **2016–2020:** The ancestors of Plan C show up: Paul's prosaic alignment and IDA, and OpenAI's 2018 Charter clause promising to merge with and assist a safety-conscious rival. MIRI's 2017 strategy also pictured a careful leading project using its lead time.
*   **2020–2023:** What I described before.

So across the whole period, "a pause is hopeless" holds up. "A careful leader uses its lead" was common, and MIRI shared it. But Scott's version of Plan C has the key step of getting near-superintelligent AI to do the alignment work. That was a minority view until the late 2010s, and the most influential early organization opposed it. Looking at the full window makes Scott's claim weaker, not stronger.

Sources: MIRI's history as compiled in [this thread](https://www.lesswrong.com/posts/dGotimttzHAs9rcxH/relitigating-the-race-to-build-friendly-ai/comment/CpszSjnmtfmHxMBfK) and MIRI's [2024 strategy update](https://www.lesswrong.com/posts/q3bJYTB3dGRf5fbD9).

%%% /llm-output

### Alex Kastner · [2026-11-05T23:23:26.662Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=z6WgnsMzrrKTFkg9L) · [reply to Tom Davidson](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XyFpEqPfnJdCRrJLw)

Good point. Insofar as a major bottleneck today is the number of senior-ish researchers who have thoughtful takes and can choose good research directions and lead mentees, more time would mean more of these senior-ish researchers. Lots of people are trying to get into AI safety right now, but there aren't enough mentors for all the talented (albeit inexperienced) people. (Also, I think more time would be quite useful today for relative newcomers to become more independent/experienced/impactful -- even a few months can make a pretty big difference.)

### celesteli · [2026-11-06T02:16:20.771Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=g7CH5s9hFy8PrsDbH)

Thank you for the post. On unilateral pausing and negotiations, you discount the idea that US restraint could change China’s assessment of US sincerity. I disagree and argue that the likelihood a state sanctioned restriction updates China’s assessment is greater than you anticipate.

I do not believe the obstacles you name—China’s skepticism toward risk and disinterest in multilateral pause—are as settled as claimed in your post. However, my focus here is on the possibility of China’s epistemic updates from US action. These obstacles, to the extent that they apply, should be read in the context of current US posturing, which in some part arise from US expectations toward China, in the first place.

A pacing regime would be a sharp reversal of current posturing and significantly constrain opportunities that Washington has been explicitly working to secure. Data-center buildout has been exceptionally bolstered by Washington’s efforts. State rhetoric has characterized AI as a key strategic advantage and actively facilitates development. So far, the administration itself has rebuked calls for pacing in favor of continued progress.

Thus, when Chinese audiences assess whether the US is actually concerned about risk, it seems the warnings of lab leaders have not translated into state willingness to pause.

> I don't dismiss this possibility, but it also seems possible that China - having seen us place overly burdensome restrictions on nuclear power, infrastructure, and housing because we are a "lawyer state" vetocracy - would not be very shocked to see the US' leading socialist place restrictions on AI too, and would continue pursuing AI for what they think it's good for - a dual-use technology which could give them a major although not world-changing military and economic advantage.

With regards to the alternate explanation China could believe—that US unilateral restrictions would be a demonstration of US dysfunction—you may also be overestimating the possibility of China holding this belief.

Should the bill actually become law, Beijing would be observing considerable support for restrictions regardless of whichever single figure (Sanders) is championing the bill. The legislation would have secured the support of majorities in both chambers of the legislature and executive approval, or sufficient support to override a presidential veto.

It may indeed be within expectations that one with Sanders’s politics is advocating for restrictions. However, it doesn’t follow that these expectations then extend to the entire US legislature and presidential administration: Sanders’s politics don’t explain why a broader coalition—including the incumbent president—would be willing to adopt such restrictions except that they are genuinely worried about AI risk, especially considering the preceding state rhetoric on AI risk. This is true regardless of electoral turnover, as a Democratic congressional majority would still require presidential approval or a veto override.

The precedents of US restrictions on nuclear power, infrastructure, and housing do not themselves explain why a broad political coalition would reverse an active policy of accelerating frontier AI development and accept the immense costs of a pause. It is these circumstances, rather than any individual man, that makes US unilateral restrictions informative to Beijing.

### Lukas Finnveden · [2026-11-06T02:27:45.291Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=3mn5BamFyCuwJe2Zb) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JgFC8EjaEaKg9TmY5)

Right, so reformulating everything from the perspective of someone who isn't the racing entity itself, it's like:

> So then I think most of the choice here comes down to a cost/benefit where the main questions are (i) how likely is it that you could build those norms/laws, (ii) how much easier does it become to build the norms/laws if you unilaterally participate in the norms you want to impose vs. if you [help a specific entity] race, and (iii) on the other hand, how much is there to gain from [that specific entity] being at the frontier with a small-to-medium lead in the worlds where the norm/laws never get off the ground. [Where the most important questions feeding into (iii) is what is up with this entity and is it realistically likely to make good decisions.]

Hm, it's interesting that on this formulation, you might well be in a situation where:

*   If you were the leader of an AI company, cost/benefit might pencil for continuing to race if you think that you're running your AI company in a way that's safer than competitors.
*   Not being the leader of the AI company, you might *still* think that a specific AI company is safer than most AI companies to a sufficient degree that, all-else-equal, you might think there would be less x-risk if it was accelerated on the margin.
*   Nevertheless, on the cost/benefit calculation as an outsider, it might not pencil for you to make any decisions that actually helps the company with capabilities, because that would interfere with your ability to demonstrate and build the norm of "AI companies ought not have strong AI capabilities".

But then there's some tension here where it's a bit weird for your norm-endorsements-and-demonstration to be highly sensitive to what exact situation you're in. Like it's a bit tough to whole-heartedly be like "we should have a strong norm X, and I'll follow X, and sanction you if you don't" if there's also nearby worlds where the cost-benefit comes out a bit differently and the benefit of being able to push for proposed-norm X is lower than the cost of following proposed-norm X. (Where tbc, if X is already a firmly established norm, there's a strong case for following it, but I'm not sure how to reason about this in the context of trying to create new norms, where it does seem like you need to do something like a cost-benefit involving the likelihood of being able to build the new norm.)

### magic9mushroom · [2026-11-06T11:04:05.430Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4Yhjf8J3HFPXEdsF7) · [reply to Josh Snider](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=sFEqJwZqbjjkrRwKC)

As a general guide to nuclear war:

-"On the Beach" is not realistic; if Cold-War-sized arsenals were to be fully used (note that these don't currently exist, and even if they did much of them would be destroyed on the ground), you'd see some depopulation of areas downwind of lots of groundburst nukes due to local fallout, but global fallout only looks like "cancer rates are a bit higher", nothing unendurable.

-Nuclear winter from a full-scale countervalue exchange, in reality (rather than what are effectively hoax papers that assume skyscrapers are made out of wood and 100% of that wood becomes stratospheric soot), looks like maybe half a degree of cooling. Crop yields might suffer due to reduced light, but do remember that we'd have a billion or so less mouths to feed so this'd be less of a famine risk than you might expect.

-There's no realistic prospect of us being knocked back technologically further than 1850 or so, and further than the 1930s on any kind of decent timescale seems unlikely. We'd likely lose our satellites, most unshielded electronics (on continents involved, so not South America) and mains power to a lot of places from EMP, but we're not going to lose literacy or even Wikipedia and the power would be restored in a matter of years (this *should* be "months" or even "weeks", as the long wires themselves would be fine, but there aren't a lot of spare transformers sitting around to plug in nor a particularly-large capacity to produce them).

### Metacelsus · [2026-11-06T12:16:52.555Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=gZ4hgjwR59kfiK9cy)

> (I can't prove this, but I am pretty confident it's true) are not uniquely scheming to sandbag alignment research.

OpenAI: [https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/)  
  
Seems pretty worrisome to me.

### Metacelsus · [2026-11-06T12:20:58.009Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nEeiCpdvakoTEZT4N)

> Do we gain anything from this fifty years of extra timeline?

50 years is definitely enough time for human intelligence enhancement to pay off. Even 18-20 years would likely be enough.

### Mass_Driver · [2026-11-06T18:09:58.536Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Misj5msioSs8ncdn8)

I disagree with the assumptions underlying this post. The post asks what we should do if "race dynamics continue to dominate," but I don't believe that race dynamics have ever been a good way of framing what's happening inside frontier AI developers. I don't think AI companies are being careless because they're trapped in a race against their will; rather, I think AI companies are being careless because they have the default American risk management culture, which is not good enough to manage high-stakes risks like superintelligence. I wrote a full-length post about this [here](https://www.lesswrong.com/posts/7Qe2wP9Hi4Eq4QacA/argue-about-risk-management-speed-not-p-doom) and suggested an alternative framework that we could use to score those risk management cultures and think about how the risk management cultures could be improved. In my view, it barely matters how long a company's lead is or when they "burn" it if the company doesn't have the skill and dedication to proactively manage its risks. I'd like us to focus on trying to upgrade those skills instead of worrying about leads.

### [deleted] · [2026-11-06T21:06:23.159Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=8k7jTTc6D4RS5BeLZ)

[deleted]

### denkenberger · [2026-11-07T03:52:59.860Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LTRRHKsqhB3d9LtJw) · [reply to magic9mushroom](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=EgcDuaEpt49Wkv8N8)

> the Sagan numbers were a 100x+ overestimate based on assuming that 1) skyscrapers are made out of wood,

No, he did not assume that.

> 2) setting this wood on fire results in 100% conversion to upper-atmosphere soot).

He assumed a couple percent. But I agree overall it was an exaggeration. You can see more balanced takes [here](https://forum.effectivealtruism.org/posts/pbMfYGjBqrhmmmDSo/nuclear-winter-reviewing-the-evidence-the-complexities-and), [here](https://forum.effectivealtruism.org/posts/MCim4PoqmFPCcPy9m/updated-estimates-of-the-severity-of-a-nuclear-war), and for peer reviewed, [here](https://allfed.info/papers/cost-effectiveness-us.pdf) (my take).

> Local fallout isn't an X-risk due to the "local" part, and global fallout is in the "might cause cancer rates to double, definitely no radiation sickness" range.

Agreed.

> Direct effects are obviously no X-risk due to being even more local than local fallout. So, um, whence the X-risk? You seemed to agree with The Precipice's "this can't kill us all unless all our modelling of the world is completely insane in ways it doesn't appear to be" at the time; have you changed your mind since?

I agree that extinction is very unlikely, though one possible mechanism would be that the hunter gatherers would die out because they do not have food storage. And people in developed countries would have food storage, but might not be able to navigate the path back to being hunter gatherers. However, there are other routes to existential risk, quoting myself from [here](https://allfed.info/papers/long-term-ce-resilient-foods-agi.pdf):

"If civilization were lost it may not be easily recovered for various reasons: Readily accessible fossil fuels and minerals are exhausted, there might not be the stable climate of the last 10,000 years, or trust or IQ might be lost permanently because of the trauma and genetic selection of the catastrophe. Another route to far future impact is the trauma associated with the catastrophe making future catastrophes more likely, such as global totalitarianism [17]. A further route is worse values caused by the catastrophe could be locked in by artificial general intelligence (AGI) [18]."

### magic9mushroom · [2026-11-07T05:45:39.557Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iwa8RhLEihCZhn2mj) · [reply to denkenberger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=LTRRHKsqhB3d9LtJw)

>No, he did not assume that.

He assumed, IIRC, that the amount of actual prompt combustion per m^2 relevant to soot generation would exceed that in Hiroshima, creating powerful firestorms. This would make sense iff skyscrapers were made out of wood. Because they're not, a collapsed skyscraper does not present 100% flammable material to the air the way the wood/paper houses in Hiroshima did; it is much less, because the primary materials of skyscrapers are nonflammable steel/glass/concrete and the flammable carpet/paperwork would mostly be buried under those where no soot could reach the atmosphere.

(It must be stressed how unusually-flammable Hiroshima was - traditional Japanese construction including *literal paper walls* - and as such I find the fact that, even under such perfect-storm conditions, only one of two cities actually firestormed, highly dispositive and any models assuming that modern urban cores would firestorm in significant numbers and burn most of their fuel loads in relevant-to-winter ways basically senseless. There's also the issue that if Sagan et al. were anywhere close to correct, we'd have noticed from forests burning and - according to some numbers - even from Hiroshima itself.)

You appear to have assumed a 75% burn; this also seems a large overestimate even accounting for suburbs burning somewhat better (which they would, if still not to Hiroshima extent). Am I missing something?

>He assumed a couple percent.

Okay, thanks for the info.

>And people in developed countries would have food storage, but might not be able to navigate the path back to being hunter gatherers.

Uh, why would we have to become hunter-gatherers? Is this because you're assuming nuclear winter makes the entire world (note that South America exists and would not be nuked) not only unsuitable for agriculture, but even for pastoralism?

>Readily accessible fossil fuels and minerals are exhausted

Fossil fuels, kind of, although there are still a whole pile of open-cut mines in places like Australia that are more easily accessed than most of what was used in the Industrial Revolution. Minerals, no: stripping the ruins will recover most of the current supply far, far more cheaply than proper mining.

>Another route to far future impact is the trauma associated with the catastrophe making future catastrophes more likely, such as global totalitarianism [17].

Generally, I'd assume the AI risk would be less post-nuclear-war, because there'd be time for the understanding of the mad-science nature of current tech companies to percolate (much of why it's so poorly controlled now is that our governments haven't reacted fast enough) and because I do not believe we'd allow the tech companies to take control of the public square a second time.

### denkenberger · [2026-11-07T20:55:38.533Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XoXGfS9ZAsrByPXDv) · [reply to magic9mushroom](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iwa8RhLEihCZhn2mj)

> (It must be stressed how unusually-flammable Hiroshima was - traditional Japanese construction including *literal paper walls* \- and as such I find the fact that, even under such perfect-storm conditions, only one of two cities actually firestormed, highly dispositive and any models assuming that modern urban cores would firestorm in significant numbers and burn most of their fuel loads in relevant-to-winter ways basically senseless. There's also the issue that if Sagan et al. were anywhere close to correct, we'd have noticed from forests burning and - according to some numbers - even from Hiroshima itself.)
> 
> You appear to have assumed a 75% burn; this also seems a large overestimate even accounting for suburbs burning somewhat better (which they would, if still not to Hiroshima extent). Am I missing something?

Though Nagasaki did not firestorm, there was a conflagration. But I have the % soot making it to the stratosphere from conflagation much lower. Hamburg, Kassel, Darmstadt, Braunschweig, Heilbronn, Dresden, Pforzheim, and potentially even San Francisco in 1906 firestormed. So I don't think Japan was uniquely combustible.

> Uh, why would we have to become hunter-gatherers? Is this because you're assuming nuclear winter makes the entire world (note that South America exists and would not be nuked) not only unsuitable for agriculture, but even for pastoralism?

It's not that agriculture or pastoralism would be impossible technically in nuclear winter, but I'm concerned about overshoot and the loss of coordination. For instance, before industry, global population was around 1 billion people. If we lost industry due to a combination of infrastructure destruction, loss of trade, and other supply-chain impacts, we could potentially be in a large overshoot scenario of population relative to the food that could be produced. If food were shared equally, all food would be consumed, including the seeds, and then everyone would starve. Now it is true that we have a lot more cleared land now than in 1800, and if we get prepared to respond quickly and maintain communications, then we might be able to [save most of people](https://allfed.info/papers/long-term-ce-resilient-foods-agi.pdf). But I do think that a collapse and loss of industrial civilization is fairly likely. And that could cascade to eating the seed corn and the domestic animals, and even wild animals and wild plants, making even hunting and gathering infeasible. In reality, some fish and birds could retreat away from the reach of people, and then make a reservoir of potential food, perhaps supplemented by seaweed. So it's unlikely to actually cause extinction, but I still think there is significant probability mass for a worse long-term future outcome.

Separate from overshoot there is the coordination issue. Agriculture and pastoralism generally require cooperation outside of people who are related to you, so if we lose that cooperation, we may be forced back to hunting and gathering.

> Fossil fuels, kind of, although there are still a whole pile of open-cut mines in places like Australia that are more easily accessed than most of what was used in the Industrial Revolution. Minerals, no: stripping the ruins will recover most of the current supply far, far more cheaply than proper mining.

I still think it would be harder for the recovery of industry than the first time in regards to fossil fuels, especially if the nuclear winter were in a few more decades when most of the exposed coal seams would likely be consumed. As for minerals, some would likely be easier if they have not oxidized by the time we are recovering. However, other minerals are not preserved very well in the ruins, [such as phosphorus](https://forum.effectivealtruism.org/posts/YnBwoNNqe6knBJH8p/modelling-civilisation-beyond-a-catastrophe).

> Generally, I'd assume the AI risk would be less post-nuclear-war, because there'd be time for the understanding of the mad-science nature of current tech companies to percolate (much of why it's so poorly controlled now is that our governments haven't reacted fast enough) and because I do not believe we'd allow the tech companies to take control of the public square a second time.

That could be, but I'm not sure how this relates to the global totalitarianism comment you were responding to with this.

### Scott Alexander · [2026-11-07T22:53:14.551Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mt4AFWuKyEkwYbpRC) · [reply to Eliezer Yudkowsky](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=nxzzJet4j2GaJ4PJs)

Not sure what you're getting at. If I knew for sure that near-term alignment wouldn't work, I would do exactly what you're doing (advocate for a global pause) - minus the part where I ask companies/countries to drop out unilaterally, for the reasons described in Section II.

### habryka · [2026-11-08T01:07:42.662Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JBsT3FhuXYbGgp4ce) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mt4AFWuKyEkwYbpRC)

I can't speak for Eliezer, but at least to me that section then assumes that the labs are on board with the current approach to alignment not working, or are likely to be convinced of such.

You automatically substituted you changing your mind on this issue with the "alignment-pilled" lab changing their mind on this issue. If you assume that the labs will continue to believe what they currently believe, then I don't think any of the arguments in section II go through (or they at least get a whole lot weaker).

### magic9mushroom · [2026-11-08T09:06:33.346Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=h2qinv2wHXiGJDYZM) · [reply to denkenberger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=XoXGfS9ZAsrByPXDv)

Obama-era FEMA seem to have thought firestorms unlikely to occur in modern cities (e.g. [here](https://web.archive.org/web/20120929085231/http://hps.org/homeland/documents/Planning_Guidance_for_Response_to_a_Nuclear_Detonation-2nd_Edition_FINAL.pdf)). I agree there'd be a conflagration (like, yeah, certainly if you airburst a city the city will then be on fire), but that puts us in the realm of Reisner's results (since AIUI the wet-column issue is relevant for firestorms but not conflagrations), which are basically nothing to worry about.

>I still think it would be harder for the recovery of industry than the first time in regards to fossil fuels, especially if the nuclear winter were in a few more decades when most of the exposed coal seams would likely be consumed.

Note that the Industrial Revolution required the 1.0 version of fossil fuels (the Newcomen atmospheric engine) to be useful. We don't need to have Newcomen engines be useful, because we already know designs multiple times as effective (note that we would *definitely* not lose this knowledge, as plenty of preppers keep hardcopy cheat-sheets of this stuff in their bunkers). Also, the Industrial Revolution did make decent use of hydro-power; it wasn't *just* fossil fuels. I would generally consider this a solved problem, as Ord did.

Phosphates *are* annoying, I'll grant that one. I doubt it's insurmountable on its own, though, particularly since some of the sources are renewable on a long-enough timescale.

>That could be, but I'm not sure how this relates to the global totalitarianism comment you were responding to with this.

Maybe I misinterpreted you as gesturing at all the risks rather than that specific one (though, the survival patterns post-nuclear-war are likely to favour the strongly-independent country folk).

### philh · [2026-11-08T15:56:23.922Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=5Bu8pK4iiN3g9SMKd)

> Of pro-Bores spending, about 60-80% came from Anthropic and its employees

Seems odd to me to group these together. If alignment-pilled employees left Anthropic and the company shut down, the employees could still donate to Bores, but the company couldn't. Do we simply not know what the split is?

I gather Anthropic does generous donation matching, and maybe the employees could donate less without it. But the generous matching feels to me mostly unrelated to the company being alignment-pilled.

### denkenberger · [2026-11-08T20:53:10.755Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DvqJx783zEEmG64zu) · [reply to magic9mushroom](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=h2qinv2wHXiGJDYZM)

> Obama-era FEMA seem to have thought firestorms unlikely to occur in modern cities (e.g. [here](https://web.archive.org/web/20120929085231/http://hps.org/homeland/documents/Planning_Guidance_for_Response_to_a_Nuclear_Detonation-2nd_Edition_FINAL.pdf)).

[Nuclear weapon holding governments have a strong incentive not to believe in nuclear winter](https://www.jhuapl.edu/sites/default/files/2023-05/NuclearWinter-Strategy-Risk-WEB.pdf). Of course that doesn't mean that they are necessarily wrong, but it's good to be aware of biases.

> Note that the Industrial Revolution required the 1.0 version of fossil fuels (the Newcomen atmospheric engine) to be useful. We don't need to have Newcomen engines be useful, because we already know designs multiple times as effective (note that we would *definitely* not lose this knowledge, as plenty of preppers keep hardcopy cheat-sheets of this stuff in their bunkers). Also, the Industrial Revolution did make decent use of hydro-power; it wasn't *just* fossil fuels. I would generally consider this a solved problem, as Ord did.

I'm personally optimistic that we would recover industry, but I would put it at more like 90%. There was a type of Roman cement that was lying around, but [it was only rediscovered how to make it in 1756](https://link.springer.com/content/pdf/10.1557/mrs2001.199.pdf).

> Maybe I misinterpreted you as gesturing at all the risks rather than that specific one (though, the survival patterns post-nuclear-war are likely to favour the strongly-independent country folk).

Interesting point, though my totalitarianism comment was directed at scenarios where we don't have a collapse of industrial civilization, so I don't think survivors would be predominantly rural. Countries tend to become more authoritarian in disasters.

Overall, I'm saying that with all these factors, the value of the long term future given full-scale nuclear war could be reduced by ~~10% (note that this is casting a wider net than Ord's only existential risk), even though extinction is very unlikely.

### Eli Tyre · [2026-11-08T23:04:28.619Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=EGZAwKMoQd5vwGafx)

> From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C.

This seems *kind of* right, but mostly wrong. There is a critical difference between Plan C and the plan of the old school AI alignment community: whether automated alignment research is viable.  
  
The old singularity institute *did* conceive of the strategic situation as a race between FAI and UFAI. But they weren't thinking of their project racing some other specific projects.  
  
And more critically, at no point, to my knowledge, did SIAI / MIRI *ever* plan try to solve alignment with automated AI researchers. They were expecting to solve alignment the old-fashioned way: humans making intellectual progress. As far as I know, MIRI's leadership has always thought that "having the AIs do your alignment homework" is a terrible strategy that will not work and, if perused vigorously enough, will kill everyone.

That difference changes the character of their plan *by a lot*.

If you're not planning to rely on automated alignment research then the whole concept of having a "lead" to "burn" is confused. It doesn't make any sense to be trying to get a lead in AI capabilities—that just burns the commons.  
  
Instead you should just get to work on trying to solve alignment, as soon as you can. You should not try to invest in capabilities at all (and if, as is likely, you make capabilities advances in the course of making progress on alignment theory, you should keep them secret).

Only once you have confidently solved alignment should you turn your attention to developing capabilities at all.[^bgtyzci5w4v]

That makes the old SIAI plan pretty substantially different from Plan C as described here.

[^bgtyzci5w4v]: And you might not even do that. If you have good alignment theory, it is pretty likely to be obviously correct (or at least obviously better than the status quo) to third parties. In which case you just publish it, the Machine Learning field correctly recognizes that they should align AIs according to your alignment theory, and from then on, anyone developing capabilities would seem crazy to not align the AI. (This is admittedly skipping over some political questions about what the alignment target should be. Maybe would-be-world-savers have a responsibility not just to develop an alignment theory, but actually be involved in the implementation, in order to make sure that it's aimed at CEV or whatever.)

### Eli Tyre · [2026-11-08T23:23:04.254Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=vBz2AxD2C4AkBP7vC)

> But it seems like this same argument should apply equally well to the AI companies, who also can't coordinate a global boycott simply by stopping themselves, and who also understand that a unilateral boycott would have greater costs than benefits.

Surely not *equally* well. There's a quantitative question of how large or small you are relative to the problem, and how many actors need to coordinate to achieve the better equilibrium. If getting to a pause requires 5 companies to agree, then one company continuing to race is quantitatively more evil than if there are 100 companies that would all need to agree.

### Eli Tyre · [2026-11-08T23:35:50.148Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=6qym7eBizHzjGTLn9)

> Would they have preferred a world where all of these people quit the day before, and letters like this never got written?

This seems like weird rhetoric?  
  
People who want lab employees to quit want them to do it loudly—raising the alarm about the problem. If all 1386 pacing-letter-signers had quit **in protest**, stating loudly and publicly that the companies are endangering our lives, I think this clearly would have had a much larger effect than the (meaningfully large) effect of the pacing letter. It would be a way stronger signal, since the people involved would be making a more substantive sacrifice.  
  
Perhaps the tradeoff is not worth it because, not having quit, those employees can still take actions within the company, and can still quit in protest later.  
  
But to the extent that the pacing letter was good, quitting in protests would be better.

### Eli Tyre · [2026-11-08T23:45:39.340Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ojKQHokj9gFAH3Gwp)

> For comparison, consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our nukes - now please destroy your nukes too."

This seems importantly disanalogous.  
  
The more apt analogy would be...

> We want to stop building more nukes, we hope that you'll join us in this.
> 
> We're serious about this and want to show that we're serious, so we've stopped manufacturing more nukes. We would like to negotiate with you to do the same. But if those negotiations fall through, we may go back to building nukes. (And by the way, we have WAY more uranim than you do, so if you want to make a competition of it, we have a big advantage. But we think competing on nukes is bad for all of us, and we would prefer not to do it if we can.)

The key difference is that destroying your nukes permanently and ~irreversibly[^5tfvoy29xj] puts you in a substantially worse negotiating position. Holding off from building more nukes, in contrast, is easily reversible, and barely hurts your negotiating position.  
  
[Follower-conditional leadership](https://x.com/AndrewCritchPhD/status/1823745020547228134?t=PLbp5c4J2p22w01g8aUDAA&s=19) is an underused strategy, but I think should often be pretty close to the default when facing coordination problems. You can take on some cost to yourself to try to move to a better equilibrium, without blindly hitting cooperate and getting crushed.

[^5tfvoy29xj]: Or you can build more, but that would take years, and you'll be at the mercy of your adversaries for those years.

### Eli Tyre · [2026-11-09T00:04:58.461Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=QhdfLop4YCySCPwjL)

> I've heard people say that maybe this would shock China so much that they would realize we were honest in our fear of superintelligence, and change their minds. I don't dismiss this possibility, but it also seems possible that China - having seen us place overly burdensome restrictions on nuclear power, infrastructure, and housing because we are a "lawyer state" vetocracy - would not be very shocked to see the US' leading socialist place restrictions on AI too, and would continue pursuing AI for what they think it's good for - a dual-use technology which could give them a major although not world-changing military and economic advantage.

I think this is misrepresenting the strategic situation.  
  
If the US government became existentially afraid of an intelligence explosion leading to a rouge superintelligence, it would not just ban superintelligence domestically and then politely ask China to also stop. It would update the Nuclear Posture Review and credibly signal that if any country in the world is allowing a runaway intelligence explosion within their borders, the US will use military force to shut it down—because we consider a threat tantamount to releasing a bioweapon.

In all likelihood this would lead to an international agreement backed by sort of verification mechanisms described in Plan A or Plan S. But we fail to secure an agreement like that, the BATNA is not "do nothing" and is not necessarily "go back to racing." The default is to progress up the escalation ladder from sanctions and soft power, to sabotage, to various kinds of military action, to nuclear first use.  
  
The USG is *not* currently existentially afraid of an intelligence explosion leading a rouge superintelligence. And that's very obvious, because if they were, they would prevent US companies from setting one off within the US. But the USG was existentially afraid, it *would* prevent any domestic intelligence explosions, which would be a much more credible signal of "We are serious about this shit. Do not fuck with us here."

### Eli Tyre · [2026-11-09T00:12:23.093Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=iqz2yXxPc7o6FLqwy)

> Ilya Sutskever was nervous about Sam Altman, so he risked blowing up the company he co-founded to get him out.

I roll my eyes at this particular example, based on how it ultimately played out.  
  
It seemed like Ilya got cold feet, under a lot of pressure, switched sides, and ended up getting less than nothing for his trouble.

### magic9mushroom · [2026-11-09T00:35:32.037Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=WSyAgyGraQKYG5iiK) · [reply to denkenberger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DvqJx783zEEmG64zu)

>Interesting point, though my totalitarianism comment was directed at scenarios where we don't have a collapse of industrial civilization, so I don't think survivors would be predominantly rural.

"Predominantly" is a hard ask, but I would certainly expect rural and regional populations to have better survival than city-dwellers because cities get nuked and small towns/farms don't. There's a reason I didn't move back to Melbourne, and a reason I'm less than enthusiastic about YIMBYism.

>There was a type of Roman cement that was lying around, but it was only rediscovered how to make it in 1756.

Yes, and concrete's about the *only* thing that was lost (well, also Greek fire, depending on how you count the Byzantines). We'd probably lose a bunch of stuff. But not the Industrial Revolution tech itself; too many "how to do this in the post-apocalypse" guides floating around.

### Eliezer Yudkowsky · [2026-11-09T09:05:49.184Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=W5hFAWzDqrMTKjJAA) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=Mt4AFWuKyEkwYbpRC)

Okay.  What do you do if you think Anthropic destroys the world in 6 months to 2 years, also alignment is not possible?

### JJ Hepburn · [2026-11-09T10:06:01.354Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pSLGodXgEXbr2YXtS) · [reply to Eliezer Yudkowsky](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=W5hFAWzDqrMTKjJAA)

Step away from the keyboard,

go outside,

touch grass

### BryceStansfield · [2026-11-09T10:21:34.416Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=z6WAfaRde2snKGesw) · [reply to JJ Hepburn](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=pSLGodXgEXbr2YXtS)

I genuinely can't tell if you meant that as your plan or as an insult...

### JJ Hepburn · [2026-11-09T10:32:14.657Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=DpfRRpMnyQqAirvEx) · [reply to BryceStansfield](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=z6WAfaRde2snKGesw)

My plan, not an insult.

If I was at Anthropic building RSI and could see how close we are to crossing the point of no return, I would stop.

I would go outside, take some time for myself.

I would spend time with loved ones

I would raise awareness where I could

### Eli Tyre · [2026-11-09T18:08:59.629Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=toiMTngeTMfXaQtJM) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=bBgPpcjcWXgzxT6GS)

> Sure, but if people never joined the companies, there wouldn't be companies!

Come on, the argument is that there's a small-ish number of EAish or alignment-pilled people who will make choices based on the impact on the long term future and AI safety consideration, and a large number of people who are not tracking those considerations and are motivated by a range of other stuff.

### Vaniver · [2026-11-09T18:26:53.284Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=998jWdCBAkhZCefCv) · [reply to Eli Tyre](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=toiMTngeTMfXaQtJM)

> a large number of people who are not tracking those considerations and are motivated by a range of other stuff.

Sure, but the actual history is those people have mostly been barking up the wrong trees, and the companies most seriously creating the danger were founded by people who were EAish or alignment-pilled.

### Eli Tyre · [2026-11-09T18:28:07.737Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=7LvrGkj7YzyQHQoei) · [reply to Eli Tyre](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ojKQHokj9gFAH3Gwp)

Actually, I think the comparison to nukes is itself somewhat misleading. Nuclear warheads have the critical property that they can be *aimed*, which makes nuclear deterrence feasible at all. You can say "if you annihilate our cites, we will annihilate your cities."  
  
A more apt comparison might be bioweapons, which are much trickier to aim. Deploying a bioweapon, even in enemy territory, is likely to be bad for *everyone*.

In that context, the sentiment "consider if America had started arms control negotiations with Russia by saying "We've just destroyed all our [bioweapon stockpiles] - now please destroy your [bioweapon stockpiles] too" is not so crazy sounding.  
  
But even then, the analogy is not quite right. It's more like we're saying "we've just ended our bioweapon stockpiles research program - now please end your bioweapon research program too", which is even more sensible.

### Eli Tyre · [2026-11-09T18:32:46.624Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=L4thgRQppmG8EYweu) · [reply to Vaniver](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=998jWdCBAkhZCefCv)

That's not clear to me?  
  
By *your* standards, is a single one of the AI lab founders alignment pilled?

### Eli Tyre · [2026-11-09T18:46:23.779Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=MQofBpsWKcu5CAnvg) · [reply to Scott Alexander](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=4FFhDDLcFS5Cn4CSc)

I think that if the US government made it a national priority to prevent an intelligence explosion, leading to strategically superhuman AI, from happening anywhere in world, at the level that say the Iraq war was a national priority, the US government would succeed at this goal, for at least the next ten years, with high probability (~90%+).  
  
That includes first and foremost, by making verifiable treaties with other great powers, but also deterrence, and prevention.  
  
90% is not 100%, and it's good to have backup plans. But in this post, it sounds as if you're talking as if 1) getting an international treaty is the only way to prevent foreign intelligence explosions and 2) an international treaty is extremely unlikely.  
  
I think #1 is false. I think #2 is true, but only to the extent that the US does not make preventing superintelligence an international priority.  
  
Are these points on which we disagree?

### Eli Tyre · [2026-11-09T18:50:07.417Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=k7hWk2CRzDK2bTaG3) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=TuNztmAJfo7Nch2ve)

> EA grew on university and workplace groups; they had to call themselves *something* when advertising to new members.

There was a vision at the time that there would not be an "EA" movement. Instead there would be 80k groups, and Giving what we can groups, and rationalist meet ups, and animal welfare groups, etc.

### Julian Bradshaw · [2026-11-09T21:41:52.307Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=uen7WkmfppCxNeJRd) · [reply to Eli Tyre](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=k7hWk2CRzDK2bTaG3)

Too closely clustered in thingspace, I suspect, to escape shared labeling. Animal welfare and rationalism predate EA (and animal welfare in particular is bigger, older, and less entangled), but even then, when ex. NYT wrote an article about Dario Amodei [last week](https://www.nytimes.com/2026/11/05/technology/dario-amodei-anthropic-ai.html), they described rationalism and EA as "two interwoven philosophies that share an uncompromising belief that mathematical reasoning can change the future of humanity", treated utilitarian discussions of animal welfare as a central example of both, and treated Amodei's protestations against the effective altruist label as deeply suspect.

It's just too true a description to dodge. (Even if, re: "uncompromising", we protest that we do *try* to be careful about not following expected-value calculations right over moral/practical cliffs. Of course, that's an endless subject of internal debate, especially over Anthropic's actions, lately.)

### Eli Tyre · [2026-11-09T23:39:26.846Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=GTsGt2mmcDEwggaYn) · [reply to Julian Bradshaw](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=uen7WkmfppCxNeJRd)

I think this is hindsight bias that is undercounting the alternative histories where what-we-call-Effective-Altruism is a lot less unified.  
  
They might have grown from the same root and then grown apart, as many traditions have.

### Eli Tyre · [2026-11-10T03:21:58.589Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=BgNDn8NRs5dfi6rPB)

I’m trying to evaluate if I disagree with this post or not. It’s unclear, because I’m not sure whether I agree with SURA. But I do think the labs, and the employees at the labs, are morally obliged to radically change course in one way or another.

Let’s take Anthropic, because they’re in the lead and because they are widely regarded to be the most alignment-pilled company (though they may be very weakly alignment-pilled compared to the actual difficulty of the problem.)

Do I think that Anthropic should pause unilaterally, right now?  
  
I admit that I think it is pretty plausible that they should. But whether I would recommend they pause at this moment *does* depend on the execution and the specifics of their plan. If there is some internal modeling that leads them to think that they are better off pausing three months from now rather than today, because of the forecasted usefulness of the capabilities they expect to gain in those three months of capability development, then I could certainly imagine being persuaded. (Though importantly, if they were planning to pause in 3 months, I would expect them to be doing a LOT of both internal and external preparation for that radical shift.)

Similarly, if they have strong reason to think that they can set off an intelligence explosion that will lead to a humane or controlled superintelligence, then they should publish their argument to be critiqued by the broader world. I could imagine being convinced that the best (though terrifying) option is for them to risk RSI, rather than to let a competitor to do it.[^mv163fk0ww]

What I’m much more confident of is that Anthropic is underinvesting in Plan A_Scott by 1,000x or 10,000x.

If Anthropic were serious about getting an international treaty, here are some things that they could try:

*   They could put a banner on their web interface saying “We believe that AI development may kill everyone, but we think the best way for us to help the situation is to develop more powerful AI because of race conditions. Click here to learn more about our view.”
*   They could do a massive ad campaign promoting that message to the public.
*   They could make a feature film.
*   They could introduce policy that would meaningfully change the strategic situation (instead of policy that would weaken existing state laws).
*   They could create a team, or a set of teams, of full-time employees, with a hundred-million-dollar budget, with the mandate of getting an international pause. That should include...
    *   An internal analog to AI Futures or MIRI TGT that works out the details of how to pause or slow down and how to make those pauses and slowdowns verifiable.
    *   A China-affairs team, staffed with China experts, who continually engage in track two (or even track one?) dialogs.
    *   A government briefing team, separate from their normal corporate lobbying work, that explains the situation (superintelligence, RSI, the race conditions) to Congress and the executive branch.[^zmw3wr38i6q]
    *   An inter-company coordination team that works full time to build relationships with the other AGI companies and negotiate agreements with those companies (starting small if need be).
*   They could pause AI development for just one week, to set a precedent that it’s possible.
*   They could pause for one week, and in that time, have 10% of the technical staff fly to DC to explain what is happening with AI development. Every congressional office could have multiple meetings with multiple members of technical staff. The national security establishment could have briefings from across the organization about the state of alignment, forecasts to RSI, risk models to track, and how to navigate the race.

If it would be bad for Anthropic, in particular, to do any of the above because of beef with the executive branch, much of it could be done privately.[^f0sej0sr9jl]

Many people I talk to at Anthropic seem to have the view that “we tried to warn the world about the danger, but mostly the world isn’t interested in listening.” But what they mean by “we tried to warn the world” is something like “Dario talked about the risks in a handful of essays, and also he sometimes but not always talks about the risks during podcast appearances.”  
  
It seems like it's not that Anthropic's hand is forced and so they're pushing for Plan C\_Scott. It's more like they've barely tried for Plan A\_Scott, and are doing Plan C\_Scott, presumably because they think that Plan C\_Scott is just not very dangerous in absolute terms, because despite their rhetoric, they're actually *not* very alignment pilled. It sure seems like Anthropic's leadership is mostly worried about misuse and not very worried about misalignment.  
  
Overall, if the best option available to you really is to race ahead and then try to burn down your lead on solving alignment and then deploy the most aligned AI you can manage at the last minute, knowing that you are risking everything of value by doing so...then you should go and do that, with sorrow and fear in your heart.

**But** if that is the best option you see, it is absolutely morally incumbent on you to be loudly sounding the alarm about how terrifying the situation is, and the terrible choices that you are making because you can’t see any better options.

If any lab was doing anything like the list of items above, or something in a comparable range of effort and focus, and they were *also* continuing to scale their capabilities, I would take seriously that they might be taking the best of a terrible set of options.

If any given lab employee is aggressively taking similar alarm-sounding actions in their personal capacity, or aggressively pushing for their company to sound the alarm (where “aggressively” means they are willing to lose friends or be fired, if that’s what it takes), then I would take seriously that employee might be taking the best of several terrible options, and doing the best thing they can for the world.

If a lab employee on a safety team is not doing either of those because they think their safety work is more valuable, then I guess that they’re probably making a mistake. I bet that most of them could continue to do their technical work while also doing 10x more raising the alarm in a bunch of different ways, without jeopardizing their job. And they could, in most cases, do similar safety work from outside of a frontier AI company. And if they got fired for speaking out, that itself would be a valuable news story. And if any employee is holding off on advocacy to protect their ability to do safety work, it should be really fucking excellent safety research that clearly translates into either alignment of superintelligences or making RSI more controllable.  
  
If a lab employ is not doing advocacy because they're holding on to their political capital for the right moment, then I think they're almost certainly making a mistake. *Skillful* action now would increase, not decrease their political capital, and waiting seems like a losing move given that their jobs will (with high likelihood) shortly be automated away.

From my limited vantage point, it seems like almost *no* lab employees are sounding the alarm anywhere near as vocally as the situation seems to warrant.  
  
Some of those employees might be committedly executing on inside-game strategies to get their company to be much more vocal about the risks (or to otherwise improve the situation). But it can’t be that *most* of them are committedly executing on inside-game strategies, or the behavior of the companies would be visibly and outwardly different.

So without being able to confidently judge the actions of any given person, I feel like I can be pretty confident that the *median* person working for an AI company is doing something morally wrong, and they should stop.  
  
(Though I admit that my perspective is pretty limited in a bunch of ways, and I'm interested in listening carefully to lab employees who disagree, or who agree in principle but think I'm drawing the wrong inferences, in practice, etc. Despite my throwing shade here, I am pretty open and interested in talking to you one-on-one and privately about the strategic situation, and what we should do about that, if you're interested in that.)

And similarly, the companies as a whole are doing something morally wrong, and they should stop.

Perhaps that makes me a proponent of SURA. But if so, it’s a version of SURA that seems overall not very well addressed by this post?

I’m not saying that no one should be putting effort into preparing for Plan C\_Scott. But Plan C\_Scott involves deciding to take the fate of the world into your own hands, and taking on huge risks on behalf of others. I think that by taking on those responsibilities, you also take on a moral responsibility to do what you can to push for Plan A_Scott.

[^mv163fk0ww]: Possibly they don't want to publish the full specifics of their strategic picture, because it involves trying to get a DSA and executing a pivotal act (hopefully in conjunction with the USG or USG agencies). But even in that case, they should be able to publish big chunks of their reasoning for why they expect to be able to control the weak superintelligence with which they plan to execute that pivotal act. 

[^zmw3wr38i6q]: I’m told that at least some of the people on Anthropic’s current policy team say that they don’t believe in near-term RSI (though they agree that some people in Anthropic leadership believe in it). If that's true of their policy team generally, than I expect that their interactions with government are worse than useless. 

[^f0sej0sr9jl]: I think Ants often have a model that's like "well the government won't listen to us because of our spat with the Department of War". The more accurate model, based on my interaction with the government, is... "Some specific people high up in the admin hate and Anthropic, but the President doesn't particularly, and there are a bunch of people in the executive branch who are willing to find ways to work around the admin higher ups, to get important shit done, if need if need be. Additionally, Anthropic technical staff have about as much credibility as anyone in the world on AI, to the rest of government. Virtually every congressional office would take the opportunity to meet with a ANT MTS, if give the opportunity, and the savvier ones are relieved when they get to talk to someone who isn't a government affairs person, because they've figured out that the government affairs people are bullshitting them all the time."

### aggliu · [2026-11-10T16:50:35.545Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=ro3qGZNXMdGj5TKE6) · [reply to Jeffrey Heninger](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=oxdBcbQromwcE3tzC)

I'd like to add Boromir as a point of comparison in place of Denethor.  Boromir explicitly wanted to use the use the Ring to save Minas Tirith, proceeds to try and take the Ring from Frodo which destroys the Fellowship, and immediately regrets that attempt one chapter later -- with his dying breath, no less.

(By analogy this might be Anthropic attempting to race to superintelligence on their own to protect humanity, destroying all hope of a pause, and immediately regretting it?)

### Carringtone Kinyanjui · [2026-11-12T03:51:11.594Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=JGaBAmTwSRCpuoczu)

> virtuous pretraining-dominated regime.

Pretraining is virtuous IFF alignment by default is true.

### Linda Linsefors · [2026-11-18T14:14:23.010Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=D3yc3anm7zWam8KuQ)

> From the beginning of AI safety as a community to about 2023, the conventional wisdom was that our chances of Plan A were slim, and we should be preparing for Plan C.

I was around then. Not in the Bay, but in the wider community. My impression was that various people who knew about the risks but really wanted to build advanced AI anyway, used plan C as an excuse to go ahead.

Plan C was always to fragile to be a good idea. It was called out for being "galaxy brained" from the start.

If you find yourself with two unworkable plans (because you have no hope in plan A either) the thing to do is to think of more options.

I understand why people want to build powerful AI. AI is cool! An possibly something something money...[^ni8rp6qajfd] Therefore many people in our community gave in to rationalizations and built AI. But also a lot of people didn't. Lot's of people did not pursue jobs at labs, or kept quiet about AI advancing ideas, because they knew that advancing AI is bad actually. Saying that there was something like consensus back then, that we should do Plan C, erases the (in)actions of everyone who did the right thing (i.e. chose not to contribut to the race).

[^ni8rp6qajfd]: I think [I want to build the cool tech] or [I want to be in the room where it happens] is a stronger pull than money for many of the smartest people.

### niplav · [2026-11-30T19:17:13.689Z](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=h8kpkXGiZdGFcA9ct) · [reply to habryka](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura?commentId=qBd53gxpBNRceexKv)

Sources for unbelievers, delivered late:

*   [Nuclear winter and human extinction: Q&A with Luke Oman (Carl Shulman, 2012)](https://reflectivedisequilibrium.blogspot.com/2012/11/nuclear-winter-and-human-extinction-q.html)
*   [How bad would nuclear winter caused by a US-Russia nuclear exchange be? (Luisa Rodriguez, 2019)](https://forum.effectivealtruism.org/s/HSA8wsaYiqdt4ouNF/p/pMsnCieusmYqGW26W)
*   [Nuclear war is unlikely to cause human extinction (Jeffrey Ladish, 2020)](https://www.lesswrong.com/posts/sT6NxFxso6Z9xjS7o/nuclear-war-is-unlikely-to-cause-human-extinction)

Source: https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura
