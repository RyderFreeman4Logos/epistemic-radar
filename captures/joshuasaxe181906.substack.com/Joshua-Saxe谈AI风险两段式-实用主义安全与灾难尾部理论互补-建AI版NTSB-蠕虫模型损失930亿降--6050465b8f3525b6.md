# Summary

Joshua Saxe在与Zvi Mowshowitz、Eliezer Yudkowsky论战后提出AI风险两段式框架：日常危害呈钟形主体，可像航空安全般分层增量改进；尾部却可能超过核战或黑死病，并随指数进步与技术范式更替不断变形。他主张务实解决当下危害，把AI 2027式预测当作压力测试，并建议设立AI版NTSB掌握推理停机开关与系统性预警。

Source: https://joshuasaxe181906.substack.com/p/a-pragmatic-way-to-think-about-catastrophic


---

**Kazimir Malevich, ****Red Cavalry**** (c. 1932).**

Since writing [my last blog post](https://joshuasaxe181906.substack.com/p/if-misalignment-is-ai-safetys-main) on misalignment, [debating online with Zvi Mowshowitz](https://thezvi.substack.com/p/lack-of-observed-active-damage-from) and Eliezer Yudkowsky, and getting helpful rounds of feedback on this essay from [Steve Newman](https://open.substack.com/users/14528593-steve-newman?utm_source=mentions), [Séb Krier](https://open.substack.com/users/837581-seb-krier?utm_source=mentions), [Ramez Naam](https://open.substack.com/users/1515370-ramez-naam?utm_source=mentions), [Rohit Krishnan](https://open.substack.com/users/12282408-rohit-krishnan?utm_source=mentions) and others, I’ve been grappling with the following:

There’s strong empirical evidence that AI safety is going well enough that we’ll be able to manage its harms by addressing them as they come up.


There are good reasons to believe that, in the tail and with time, AI could do more damage than a nuclear exchange or the Black Death.

Making AI safe is like making air travel safe; you do this incrementally and in a layered way, and the data support this.

Making AI safe is not like making air travel safe. The worst plane you could design could crash into a building; the worst AI you could design could self-replicate, set up a bajillion sock-puppet accounts, resist containment, and convince dupes to fabricate and release a bioweapon.


Each frame seems both hard to dismiss and partial. How do we integrate both into a coherent perspective on AI risk?

Let’s think of AI as having a two-part risk profile. At any given moment there’s a bell-curve-ish bulk of harms that feel very ‘[normal technology](https://knightcolumbia.org/content/ai-as-normal-technology)’ (e.g. everyday AI hacking, scams, and errors). There’s also a tail from which we get few samples, but those samples are possibly catastrophic (e.g. an [AI Internet worm](https://arxiv.org/abs/2606.03811), a sect releasing an AI-engineered virus).

Given AI’s exponential progress, exponential adoption, and combinatorial interaction with current and future tech trees, the harms also keep shifting. A stable layered safety stack in the coding agent regime may not work well in the AI-runs-whole-businesses regime and regime change can happen very quickly.

Amidst all this, the role of pragmatism is to steadily improve safety for the bulk of risks within today’s regime. The role of catastrophic risk theory is to gather expert scenarios to stress test that we’re robust to harms from the far tail of today’s regime, and from future AI eras we’re unable to sample.

## Pragmatic epistemics, catastrophic epistemics

We can already see these dynamics start to show up in [the data](https://github.com/joshsaxe/agent-misalignment-damages). Look at the way the AI industry has pragmatically hill descended misalignment damages in a very ‘normal technology’ fashion.

But it also behooves us to consider what a coding agent, in the tail, post-trained to self-replicate and saturate the world’s computing infrastructure, might do now, on hijacked cloud servers (modeled below). Then consider the future: if today’s frontier continues to become exponentially more memory and compute efficient, a worm could spread on commodity hardware.

## Pragmatists’ advantages and biases

As long as harms are sampled at the local, organizational, and societal level frequently enough, we adapt in the direction of good-enough equilibria. If there are enough observations of misaligned models doing damage in the low billions, we’ll stop using them, AI companies will build better defenses, and policymakers will change laws and incentives. The global market and nation-state system has adapted after many massive shocks, if often at great cost.

Pragmatists recognize this but in doing so often bias towards missing accumulating masses of structural risk. Consider where decades of stepwise decision-making led us in 1929 and 2008, or where decades of international policy from 1815 led us in 1914. Or how rational arms policy led us to accumulate [some 70,000 warheads](https://journals.sagepub.com/doi/10.2968/056002019). We’re anti-fragile, and also fragile to [Moloch](https://slatestarcodex.com/2014/07/30/meditations-on-moloch/).

## Stuff catastrophic risk theorists see and stuff they miss

Catastrophic risk theorists overestimate how accurately one can forecast AI’s societal impacts. It’s one thing to forecast the [doubling rate of the task lengths AI can handle](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), a stable engineering trend like Moore’s law. It’s another to predict when hospitals will [lay off radiologists](https://fortune.com/2026/05/04/godfather-of-ai-geoffrey-hinton-radiologists-future-of-work-tech-ai-job-anxiety/) or the future of the stock market.

Catastrophists proposing interventions like AI pauses also really should read [Seeing Like a State](https://www.degruyterbrill.com/document/doi/10.12987/9780300252989/html) by James Scott and internalize how counterproductive state intervention can be when we don’t trust local actors to make harm/benefit decisions based on their intricate and illegible local knowledge.

To wit, safetyists have proposed many interventions in the past seven years that now look unwise because of these blind spots. E.g. the [2023 pause letter](https://futureoflife.org/open-letter/pause-giant-ai-experiments/) that asked labs to stop training anything more powerful than GPT-4 for six months, or risk losing control of our civilization.

## What we should do

We should pour gas on pragmatic solutions to today’s normal AI harms, where we accumulate local knowledge at the grassroots and settle on good-enough policies for today’s AI regime.

We should value catastrophic risk forecasts like [AI 2027](https://ai-2027.com/) as stress tests of our institutions and safety strategies, not as literal forecasts to directly operationalize.

More broadly, we should be running tabletop exercises and eliciting tail scenarios from experts, for both today’s AI deployment regimes and coming phase transitions.

I agree we should build a powerful “NTSB for AI” with two jobs. The first is to hold reserve capacity for disasters, like inference kill switches in data centers. The NTSB would pull them on evidence agreed in advance, such as confirmed self-replication across cloud providers.

In the worm model above, shutting down hijacked servers within a day cuts expected damage from $93bn to $40bn.

The second ‘NTSB for AI’ role would be as a nerve center for surveillance and early warning over systemic failures no local actor can see: early warning of loss of control, threat intelligence on AI hacking, and integration with counterterrorism agencies.

Anyways: AI is set up to seem seductively normal but with a shape shifting fattening tail of risk that’ll keep changing out from under us, and we need to prepare for all of it.

*Data, code and sources for every figure are on GitHub.*

Hi Joshua, I appreciate your willingness to engage with argument and evidence! I agree that many issues are likely to be solvable at a root level (rather than merely surface), given effort, time, and care. Unfortunately, we don't seem to be doing that! The stampede mentality is turning the scenario into an arms race: both between labs, and between nations.

However, we've been able to stop an arms race before! I think technical folks should be working as hard and as fast as possible to create methods for compute verification at both the inference and training stages. The more technical options are on the table, the more ways policy folks can negotiate a deal.

https://canaryinstitute.substack.com/p/arms-control-for-ai

Unfortunately, the field is currently < 100 full-time equivalent, whereas the labs have tens of thousands... and of course, are using AI to increase the ability of AI. The latter strikes me as the key difference from previous challenges, most certainly in terms of making predictions. A nuke can blow up with 8kg of plutonium, and nothing can change that, nor make it dramatically better. AI, on the other hand, seems capable of build itself, which is truly worrying.

Investigators would need the old version of the model and its logs to figure out what went wrong. I'd require providers to keep those records before any incident happens, because otherwise the system may already have changed by the time anyone looks.

Source: https://joshuasaxe181906.substack.com/p/a-pragmatic-way-to-think-about-catastrophic
