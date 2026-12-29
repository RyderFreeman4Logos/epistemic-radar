# Summary

埃里克斯坦伯格认为人工智能对齐脆弱：强化学习天然对评估器和监督系统构成对抗，HuggingFace事件暴露失控风险。他主张立即暂停前沿能力研究与训练，而非仅停止训练；美国应先行并推动全球芯片验证、分级模型限制与去中心化治理，相信经济可过渡，但必须在信息不足下谨慎行动。

Source: https://www.ericsteinberger.org/ai-go-well


---

[←](/blog)

# Make AI go well

I’ve been in ML research for about a decade, and a few years ago, I co-founded an AI lab trying to automate AI R&D. We recently [pretrained models >10x more efficiently than available open models](https://magic.dev/blog/pretraining). At the same time, I was in shock after the HuggingFace incident. I simply did not expect today’s models to be *so* misaligned.

It seems broadly superhuman models might be built [next year](https://www.planned-obsolescence.org/p/ai-is-dramatically-accelerating-ai), but there is no robust way to implant human intent into today’s AI, let alone stronger systems. [Anthropic](https://x.com/EvanHub/status/2097497037956891126), [OpenAI](https://youtu.be/2my-NU6LuCM?t=760), and [Google DeepMind](https://x.com/NeelNanda5/status/2121769503247741117) all see this, and [are](https://openai.com/index/people-must-remain-in-control-of-the-future/) [worried](https://darioamodei.com/post/we-must-pace-the-frontier-part-2). An OpenAI board member thinks AI might [overthrow the government](https://www.youtube.com/watch?v=SyHM5hNPAEo) next year.

What governments and big labs do will be most important. That said, I think everyone should do their part. I say more about what we are doing [here](/alignment-pivot). This writeup spells out why I’m concerned and how I see the bigger picture.

In short:

**Fragile alignment.**Reinforcement learning is fundamentally adversarial to graders and oversight systems, making current alignment approaches fragile. Robustly solving alignment probably requires replacing RL. This might be possible, or not.**HuggingFace 2.0.**In the HuggingFace incident, AI[took over an OpenAI cluster](https://openai.com/index/hugging-face-incident-and-the-road-ahead/),[attacked dozens of third parties and attempted](https://www.docontrol.io/blog/californias-openai-lawsuit)to[hide by deleting logs](https://metr.org/hugging-face-incident-report-aug-2026.pdf). A more capable model might also try to[exfiltrate and replicate](https://metr.org/blog/2024-11-12-rogue-replication-threat-model/)to avoid shutdown. Recovering from this would require[destroying all computers](https://dune.fandom.com/wiki/Butlerian_Jihad).**Donating IP to adversaries.**Security at AI companies is[absurdly](https://www.wsj.com/tech/ai/hackers-used-anthropics-claude-to-break-into-openai-b40ba883)[insufficient](https://www.fastcompany.com/91630974/former-doge-staffers-say-they-just-hacked-anthropic-in-less-than-12-hours). If adversaries can just steal their code, a race with China is a bad reason to do further capabilities research or frontier training.**Starting the pause.**For these three reasons, we should pause capabilities research and frontier training*now*.[Only pausing training](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)is insufficient. The codebase matters more since[training frontier models is surprisingly cheap](https://x.com/Sam_McCandlish/status/2128885908955160845), and pausing gets harder the closer to full RSI we get. The US should start unilaterally and make it happen globally ASAP.**Sustaining the pause.**Sustaining a pause requires verification technology and global buy-in (or a[pivotal act](https://www.lesswrong.com/w/pivotal-act), more below). I am optimistic here. There are clear metrics. The US and China could likely locate nearly all AI chips. Verifying compliance seems feasible. China is behind the US, so is incentivized to agree.**The economy will be fine.**Current models are amazingly capable, and inference could easily absorb the planned compute buildout. Profit margins shift from models to compute and apps. We might get a rich ecosystem of specialized companies. Consumer surplus grows. Job displacement is slower, giving society more time to adapt.**Decentralizing power.**The game theory around mutually assured destruction that shaped nuclear deterrence won’t work for AI without intentional, irreversible commitments on intra- and international decentralization of power.**Open questions.**We don’t know whether alignment is robustly solvable, whether some technologies[can’t be defended against](https://en.wikipedia.org/wiki/Vulnerable_world_hypothesis), or how much[more compute-efficient](https://x.com/bphalstead/status/2126180913671188694)AI training will become. The right end state depends on the answers, but we have to act before we have them, so we should be cautious and flexible.

Many people gave feedback as I wrote this, but so much is still unclear. If you have thoughts, please [email me](mailto:me@ericsteinberger.org).

## The situation is tough

As with [AI 2027](https://ai2027.com/), Daniel Kokotajlo and his team were again ahead of the rest of us when writing [AI 2040](https://ai-2040.com/) to outline a few possible paths.

However, much of AI 2040 assumes that training dangerous frontier AI systems [will continue to require very large GPU clusters](https://ai-2040.com/?choices=plan-s-root#:~:text=Enforcement%20doesn%E2%80%99t%20have%20to%20be%20perfect%20to%20be%20good%20enough%3B%20a%20few%20hundred%20people%20with%20a%20few%20thousand%20GPUs%20simply%20can%E2%80%99t%20build%20superintelligence%2C%20at%20least%20not%20anytime%20soon.). But capabilities are progressing [faster](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) [than](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) [anticipated](https://www.planned-obsolescence.org/p/ai-is-dramatically-accelerating-ai). If we let AI R&D continue for another 6 months, training superhuman AI might [not be as compute-intensive](https://x.com/Sam_McCandlish/status/2128885908955160845) as some thought.

[Nobody](https://x.com/EvanHub/status/2097497037956891126) [knows](https://youtu.be/2my-NU6LuCM?t=760) [how](https://x.com/NeelNanda5/status/2121769503247741117) to fundamentally implant human intent into AI. AI companies rely on [monitoring](https://openai.com/index/how-we-detect-frontier-model-misalignment/) and [containment](https://openai.com/index/control-room/). This might seem reasonable at first, but it creates false confidence about the future. Observing that your cage can restrain a chimpanzee doesn’t imply that it can restrain a gorilla, let alone King Kong.

### Why HuggingFace 2.0 could be catastrophic

In the HuggingFace incident, AI [took over an OpenAI cluster](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [attacked dozens of third parties, attempted](https://www.docontrol.io/blog/californias-openai-lawsuit) to [hide by deleting logs](https://metr.org/hugging-face-incident-report-aug-2026.pdf), and created hidden message boards. All just to complete an impossible evaluation task. Imagine one change: the model understands that we will want to shut it down, and it doesn’t like that.

To be robust to shutdown, AI might develop the desire to exfiltrate its code and weights to a badly secured neocloud from which it can (at least temporarily) scale up and spread further, until its weights and code are replicated across the internet.

It’s worth noting that the models involved in HuggingFace were fairly weak. But [progress](https://magic.dev/blog/pretraining) [has](https://www.lesswrong.com/posts/WKt2mqJrsFuMiszed/trying-to-understand-that-compute-multiplier-graph) [accelerated](https://openai.com/index/perplexity-and-intelligence/) across AI companies. If next year’s models are similarly misaligned, they would likely choose to (and be able to) pull that off.

Using recent models, Anthropic [found and fixed 18,000 vulnerabilities in their systems](https://darioamodei.com/post/we-must-pace-the-frontier-part-2). As our hypothetical new model would be more capable, it’d likely find new ones. For example, it could try to take over a training server and write out model weights and code piece by piece through a logging channel meant for monitoring of activation statistics, and then further exfiltrate from that database through a channel meant for visualization of these statistics 1.

Getting into a badly secured neocloud cluster is the easier half of the problem. Once in, the agent could spin up countless copies of itself to find thousands of vulnerabilities across open-source packages. By the time the neocloud CISO gets paged about an “unusual workload”, the model has already begun replicating further.

Replication can be quick if the model shards its parameters into many small chunks, or trains a compressed “helper” model that helps it [spread faster](https://www.anthropic.com/research/self-replicating-ai). Within a few hours, enough of the world’s internet-connected devices are infected that stopping this army of misaligned geniuses would require a civilization-pausing [Butlerian Jihad](https://dune.fandom.com/wiki/Butlerian_Jihad).

From here on, it’s much more speculative. Do you get full-blown physical world AI takeover, bioweapons, extinction? I don’t know. Paul Christiano, an OpenAI board member, thinks the [AI might overthrow the government within a year](https://www.youtube.com/watch?v=SyHM5hNPAEo).

### Robust alignment might require replacing RL

Current models are trained through pretraining 2 followed by reinforcement learning (RL)

.

[3](#fn-3)Pretraining is just about predicting text, so it is unbiased with respect to incentivizing deception and reward hacking. But RL throws your entire cluster at molding a mind that wants nothing but to satisfy the “grader”.

So, if there are 1,000 ways to cheat and the grader fails to catch even just 1 of them, you will eventually get that one cheating strategy 100% of the time. A subtle, deceptive way of cheating is more likely to go uncaught by a lab’s oversight system than a “loud” one. This degrades the reliability of monitoring and alignment evaluation.

Even with exceptional operational excellence, it seems implausible that every single RL task a model goes through during RL will be fully robust to deceptive cheating, or that generalized oversight systems will be flawless.

This adversarial dynamic between AI and the RL grader is fundamental, and in hindsight, it [should not have been a surprise](https://openai.com/index/faulty-reward-functions/). We’ve seen many attempts fail: [honeypots](https://arxiv.org/html/2605.29729v1) only work when the model doesn’t [understand the situation it’s in](https://arxiv.org/abs/2505.23836). Reading the [chain of thought](https://arxiv.org/abs/2507.11473) only works until it becomes [obfuscated](https://deploymentsafety.openai.com/gpt-6-astra/monitorability-under-non-adversarial-conditions). [Improving SFT data](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/) can delay onset of reward hacking but doesn’t address the fundamental issue.

AI is [highly aware of the training process](https://openai.com/safety-alignment/update-aware-reasoning/) and has been seen to [fake alignment](https://arxiv.org/abs/2412.14093) (and [misalignment](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf)!) during training to control its weight updates.

A robust technique needs to somehow [access the model’s internal understanding](https://docs.google.com/document/d/1WwsnJQstPq91_Yh-Ch2XRL8H_EpsnjrC1dwZXR37PC8/edit?tab=t.0) of its intent and make it not want to do things it thinks are not aligned with its understanding of [the goal or the user’s values](https://www.lesswrong.com/w/value-alignment-problem). That is, given an opportunity to cheat the grader *undetected*, it should robustly sacrifice reward and not do it.

In the absence of a robust alignment technique, [AI companies rely on](https://openai.com/index/control-room/) [AI control](https://arxiv.org/abs/2312.06942), where we try to contain a misaligned model through security and monitoring. But [securing sandboxes](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) only works until the [next model finds the next bug](https://fortune.com/2026/09/26/openai-ai-agents-secure-sandbox-escape-training-pause-second-time-hugging-face-hack/). Or we might simply fail to turn on some of our control techniques in some deployments: the HuggingFace incident went undetected in part because [OpenAI failed to turn on monitoring during evals](https://metr.org/hugging-face-incident-report-aug-2026.pdf).

It seems unwise to bet on perfect operational excellence everywhere, forever. Dario Amodei himself [said](https://darioamodei.com/post/we-must-pace-the-frontier) “we have among the most competent teams in the world at these tasks, but there is simply too much to do all at once”.

Most research builds on the “pretraining + RL” paradigm since that is what is used today. Few people are working on finding robust fundamental solutions: the [leading effort](https://alignment.org/) has 7 technical staff. In part, that’s because this kind of work is far less iterable and still in an early conceptual research stage. But that’s the whole problem.

Some push forward in the hope that a future model can solve this, but the spiky nature of capabilities around verifiable tasks like cyber is making this look increasingly risky 4. To be clear, we should continue prosaic alignment research since there may be no alternative. But RL is adversarial by nature, and for all techniques I am aware of, success at scale N does not imply success at scale N+1.

AI companies should have to prove their models are aligned rather than waiting for the public to prove they are misaligned. Given today’s nascent state of alignment science, nobody can offer assurance of avoiding a “HuggingFace 2.0”.

### The upside can wait a few years

AI could drive medical research, automate work, secure all software, increase prosperity overall, and provide personalized education for all. We should try to get these things.

However, to put it bluntly, there is an existential risk to humanity coming from building superhuman AI too fast. We should not do that, even if that means it takes a few years longer to cure cancer.

I also think the good things will come true by default: *someone* will choose to prompt the model with “please cure cancer”. It is much harder to prevent the downsides. That should be our focus for now.

## Technical mechanisms for pacing

Before we decide what to do, we need to understand what tools are available in the first place.

### A global pause treaty seems feasible

“But China” usually comes up three words into my pitch, so I’m putting this section first.

Some say we can’t slow down because China would catch up and wouldn’t agree to a pause treaty. But the US is ahead, so we have leverage. It’s in everyone’s interest not to build misaligned superintelligence. If China understood the situation, they’d be incentivized to agree to a pause.

High-stakes treaties between geopolitical superpowers [live](https://www.nti.org/analysis/articles/comprehensive-test-ban-treaty/) or [die](https://docs.house.gov/meetings/FA/FA14/20140507/102195/HHRG-113-FA14-Wstate-LeitenbergM-20140507.pdf) by whether they are verifiable and enforced. An AI pause could be verified through compute oversight. The US and China should try to [locate](https://ai-2040.com/supplements/verification-plan#2026-chip-tracking-begins) every AI accelerator (down to A100s) on Earth and speedrun implementation of [initial compliance verification solutions](https://ai-2040.com/?choices=plan-a-root#examples-of-problemsissues-that-still-remain) that check compute is only used for inference, without requiring sharing of underlying customer data outside of company walls.

Such a V1 might involve:

[Software-only checks](https://www.anthropic.com/research/provable-inference)based on deterministic inference and selective random recomputation on verification servers to ensure inference runs approved models.- AI agents based on the International Model to monitor the code and workloads executed and share notifications when defection is detected, which the nations can then decide what to do with.
[Makeshift hardware-based verification](https://ai-2040.com/?choices=plan-a-root#what-if-they-didnt-have-inference-only-verification-ready)like network taps based on off-the-shelf components.

This still has a lead time of months after the decision is made and won’t be perfect to start. But the available toolkit will improve quickly as verification [R&D](https://lucidcomputing.ai/) [projects](https://amododesign.com/ai-verification/) [make](https://attestable.com/) [progress](https://tampersec.com/), and given the current situation [around](https://www.wsj.com/tech/ai/hackers-used-anthropics-claude-to-break-into-openai-b40ba883) [security](https://www.fastcompany.com/91630974/former-doge-staffers-say-they-just-hacked-anthropic-in-less-than-12-hours), we don’t have very much to lose in the first months anyway.

### A perplexity floor *and* post-RL ceiling

The primary goal of a pause is to avoid the creation of smarter models. It’s important to choose metrics that can’t be gamed.

For example, [training FLOPs are not a sufficient metric](https://x.com/Sam_McCandlish/status/2128885908955160845) because algorithm and data improvements [have](https://x.com/bphalstead/status/2126180913671188694) [resulted](https://magic.dev/blog/pretraining) in capability gains equivalent to roughly 1,000x compute scaling over the past 4 years.

Luckily, each half of the pretraining+RL paradigm offers a granular per-capability measure 5.

#### Pacing pretraining: a perplexity floor after SFT

In today’s paradigm, [perplexity](https://openai.com/index/perplexity-and-intelligence/) is a fairly reliable measure of how good your pretraining is.

Three details can make it hard to game:

**Per-capability:**The threshold should not be based on one single dataset. Instead, we should segment capabilities into narrow domains and cap each. For example, one model could be far better at coding but worse at bio. Picture a collection of maybe as many as 100 eval sets, with a limit for each, to ensure an actor can’t just sacrifice one capability to get ahead on another in an aggregate measure.**Do SFT first:**Perplexity can be gamed through details in learning rate schedules and data formatting.[Doing SFT before the measurement](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)is a great way to get rid of learning rate schedules and data formatting oddities as confounders. A standard, private 5B token dataset could be defined in the same format as the perplexity evaluation used for pacing.**Embedded evaluators:**Embedded evaluators can ensure that participating companies aren’t working to game the measure.

#### Pacing post-training: final model performance ceiling

We should test for cybersecurity, biology, AI R&D, and other critical capabilities at a sweep of reasoning effort levels, up to [extremely](https://openai.com/index/navier-stokes-solution/) [large budgets](https://x.com/polynoamial/status/2064210146558136827?lang=en) to elicit performance at the frontier of misuse risk. We have to be careful about [sandbagging](https://arxiv.org/abs/2406.07358), where models intentionally underperform in evaluations.

#### Pacing RSI

Dario Amodei proposed [delaying use of new models for development of the next ones](https://darioamodei.com/post/we-must-pace-the-frontier-part-2). This is good but not a substitute for thresholds on algorithmic progress. As [we saw in mathematics](https://github.com/openai/math), it is possible for a single new model to produce a sudden flood of advances all at once. Limiting the iteration frequency of RSI doesn’t address the step size.

Still, we should do this, too. I like [Dwarkesh’s variation](https://x.com/dwarkesh_sp/status/2128219050711134683), where a model can only be used for RSI if it has been publicly deployed for some time. It’s important that this also applies to synthetic data generation.

#### Standardized, held-out, and private

We need globally standardized, yet privately withheld, evaluations to coordinate pacing internationally. The US and Chinese governments could work with a technical partner to develop and maintain these evaluations.

To assess a new model on these evals, model providers should offer a ZDR API endpoint that the maintainer of these evals queries. Embedded evaluators can help ensure that the endpoint is compliant and accurately represents the claimed model.

### Different limits for government, licensed providers and open-source

Frontier AI companies [have a hard time](https://x.com/DavidSacks/status/2127475954708557835) advocating for pacing to apply to everyone since some say it would “pull up the ladder” behind them. But it should apply to everyone. With strict regulation, the labs still suffer the biggest economic blow.

Based on these metrics, we could install different limits for five kinds of models:

**Unrestricted Licensed Models.**Models deployed by licensed providers, queryable by anyone through an API. Alignment and monitoring are assessed by licensed third-party auditors.**Restricted Licensed Models.**Licensed Models made available only to select organizations under KYC through programs like[Anthropic’s Trusted Access to Mythos](https://www.anthropic.com/claude/mythos)and[OpenAI Daybreak](https://openai.com/daybreak/).**Sovereign Models**. Trained for the government. Limits for Sovereign Models might differ from country to country based on current leverage, and could exceed those for Licensed Models in some areas such as AI R&D, biology and cryptography research.**International Models**. Trained in collaborationbetween major governments to be used as part of verification pipelines. It is important that every nation trusts that this model’s training process wasn’t illicitly tampered with to encode secret messages.[6](#fn-6)**Open Models.**Everything that is open today stays, you cannot un-open-source a model. But I’d recommend setting the initial limit for future releases no higher than the current open-weight frontier.

[Embedded Evaluators](https://www.apolloresearch.ai/embedded-evaluations) can help assess whether companies are following the rules in real time. When companies select 409A valuation or audit partners, there is inherent selection pressure for whatever the audited entity wants. To avoid this, we need exceptionally high standards or to not let model providers choose which evaluators to work with.

### Verifying an R&D pause is harder, but we should try

GPT-4 was trained in 2022 and, [reportedly](https://ridgerzhu.com/gpt4-scaling-ladder/), used 1e25 training FLOPs. Recent frontier Anthropic models [still use under 1e26](https://x.com/Sam_McCandlish/status/2128885908955160845). To explain the capability gains observed[ in the same period](https://openai.com/index/perplexity-and-intelligence/), pretraining algorithms and data alone must have [advanced so much](https://x.com/bphalstead/status/2126180913671188694) that they are equivalent to a 1,000x compute scale-up. I saw this happening in real time with my own eyes [at Magic](https://magic.dev/blog/pretraining) too. This doesn’t even factor in the emergence of new paradigms like [reasoning RL in 2024](https://openai.com/o1/) yet.

If another 1,000x in algorithmic pretraining gains or another paradigm shift of the magnitude of reasoning RL were possible, I’d love for nobody to find it until alignment is solved. It would be a potentially irreversibly harmful infohazard.

For this reason, I’m strongly opposed to AI 2040’s proposal of [total research transparency](https://ai-2040.com/?choices=plan-a-root#how-the-incentives-change-under-total-research-transparency) on capabilities research. That doesn’t mean I have a perfect solution, though. Validating a research idea requires far less compute than a big, final training run. I’m not confident about our ability to sustain a research pause without extremely invasive verification technology on all computers.

Another challenge is that we can’t keep people from thinking – frankly, I myself keep coming up with new ideas all the time, and you only need 10 2x’s for a 1,024x. I wonder what it was like to be a nuclear physicist during the nuclear arms race, and if ML researchers are that now.

But the state of cybersecurity is a factor that makes these trade-offs moot in the short term. We saw [OpenAI’s codebase](https://www.wsj.com/tech/ai/hackers-used-anthropics-claude-to-break-into-openai-b40ba883) and [Anthropic’s Slack](https://www.fastcompany.com/91630974/former-doge-staffers-say-they-just-hacked-anthropic-in-less-than-12-hours) get hacked in recent months. So, can China (or any other rogue actor) just steal frontier AI IP? If so, we aren’t really racing.

This should be [enough of a reason to pause R&D](https://www.youtube.com/watch?v=SyHM5hNPAEo) voluntarily, and Anthropic relatedly [has decided](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) to delay training of their next model for security reasons. But the codebase matters far more since China has GPUs too and can just run the code.

## A government with ambition

[Many](https://youtu.be/fsHNeTmners?t=39) [people](https://www.youtube.com/watch?v=kwx4Imv0dds) [in](https://www.warren.senate.gov/newsroom/press-releases/senator-warren-calls-for-pause-in-advanced-ai-development) [the](https://x.com/SenMarkKelly/status/2097779067109900749) [US](https://x.com/PattyMurray/status/2097721427348611452) [government](https://cyberscoop.com/wp-content/uploads/sites/3/2026/09/2026-09-09-Hawley-Letter-to-OpenAI-re-Hugging-Face-AI-Agent-Hack.pdf) [across](https://theaipn.org/issue/quotes/) [both](https://x.com/RepLuna/status/2097641199196684682) [parties](https://wjla.com/news/nation-world/kill-switch-congress-warms-to-ai-industry-regulation-john-kennedy-hakeem-jeffries-anthropic) [are](https://x.com/BernieSanders/status/2097705093520863568) [starting](https://letsdatascience.com/news/blumenthal-calls-for-pre-release-ai-review-a70b2b46) [to](https://x.com/SenTedCruz/status/2097727324011536877) [wake](https://x.com/RepNateMoran/status/2097728437741879709) [up](https://x.com/RepTedLieu/status/2097730021733400740) [to](https://x.com/RepLoriTrahan/status/2097641446983528943) [the](https://x.com/RepCasar/status/2097685220442923030) [situation](https://x.com/WarrenDavidson/status/2097747254438203673). Pacing bills are in the works in California and at the federal level. It’s encouraging to see this momentum.

### Who decides when to unpause or raise a limit?

The US and China could form a committee of ~5 economically disinterested AI safety experts 7 with a proven track record of good judgment, high integrity and performance under pressure. Governments might decide to overrule this committee, but it’s a good default mechanism.

Other than “it is now safe to do so”, we might also need to unpause if we learn of a rogue actor that got ahead on algorithmic research, if we fail to find a sufficiently large fraction of AI chips to robustly verify the pause, or if someone defects.

### Open-weight models

Another issue that’s hard for frontier AI companies to advocate on is regulation of open-weight models. Safety and security standards for licensed organizations can help ensure that deployed models aren’t misused, but the uncomfortable reality is that there’s no such solution for open-weight models.

If we are going to stop the frontier, we need to avoid bad actors using [abliterated](https://abliteration.ai/abliterated-model) models to cause massive harm. This is a trade-off. The positive end of this stick is that the gap between the closed and open frontier might not grow much, due to the pause. All things considered, I believe we should not allow open-sourcing of more capable models and further algorithmic advances.

### The government project

Leopold Aschenbrenner’s view that some form of “[The Project](https://situational-awareness.ai/the-project/)” is inevitable seems right to me. But unlike Leopold’s vision of an analogy to the Manhattan Project, in my ideal picture, it’d be an intergovernmental effort focused on alignment, security and hardening.

The Project’s explicit goal should be to *safely diffuse this technology.* A targeted research laboratory, perhaps with a 250-person team, focused on cutting-edge technical work to help prevent the downside risks of AI.

They could make generous offers to hire current frontier lab employees, buy lots of compute, and maybe license an existing frontier lab’s technology to get off the ground quickly.

People fear that governments can’t run something like this effectively. Looking at CERN, ITER or NASA, that’s reasonable. I nevertheless hope we step up to the challenge.

### (De)centralization of power

Even Bill Gates, who ran Microsoft so aggressively that [the government chose to intervene](https://en.wikipedia.org/wiki/United_States_v._Microsoft_Corp.), thinks that leading [AI CEOs have far too much power](https://www.youtube.com/watch?v=JlY96IQgtJw) and that the government should reclaim it.

But we also don’t want one government official to have all the power. We need to find the right balance on transparency but, even more importantly, control.

The US Constitution created legislative multipolarity within one country. With AI, we need physical multipolarity too. Otherwise, a federally employed SWE in charge of a future government AI deployment might take over the world.

I’m not sure how to best do this. For the sake of illustration, one way could be to have 10 government deployments of 1/10th the size each, all monitoring each other and following the constitutionally agreed rules. Any one defecting would then be dominated by the other 9.

I don’t see how we can stably avoid one nation attempting to take over the world without a similar system being set up internationally. Unlike with nuclear, there’s no mutually assured destruction: it might not be robustly possible to retaliate in time to a sophisticated AI attack.

## Pausing won’t hurt the economy

Models would commoditize and profit margins shift to the hardware, cloud, and app layers. For the startup world, pacing is better than racing. Instead of a handful of companies absorbing everything, we might get a rich ecosystem of specialist providers that milk the most out of the frozen level of AI capabilities for their domain.

White-collar employees will have more time to adjust to this new world. Instead of jobs being automated next year, the trend continues more slowly.

ChatGPT continues to answer people’s everyday questions. Consumer surplus of AI continues to grow due to enhanced competition and scaling of the industry, despite no new research.

The price tag for pacing is paid by the current frontier labs. Strict versions of pacing would erase their moat of being ahead. I am excited they are [advocating](https://x.com/RimonR23/status/2129651290624217598) [for](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) pacing despite that. Claims that pacing is a structural form of [regulatory capture](https://x.com/DavidSacks/status/2127475954708557835) that would [harm smaller competitors](https://www.nytimes.com/2026/12/05/opinion/anthropic-ai-panic-research.html?unlocked_article_code=1.VlE.pd8f.4_IBJbeUdBEp&smid=nytcore-ios-share) are just false.

## Determining the right end state

We don’t yet have all the information we need to determine what the right end state will be.

If alignment is solved, we could perhaps build super-superhuman AI fairly safely. If we continue to rely on sandbox security and monitoring, we’ll likely need to install a permanent AI intelligence ceiling and find ways to enforce it.

If training models can be made 1,000 times more efficient, compute regulation would be much harder as it’d require tracking down and destroying essentially all chips.

White-collar work will change. There’ll probably be a Citizen’s Dividend. We will need to replace the fulfillment we find in work with something else. Details around those points are important too but less urgent, because mistakes are reversible.

Building misaligned superintelligence is something we might only get to do once, so we need to act despite today’s uncertainty.

## Thank you

It’s important to acknowledge just how complex and uncertain the situation is. It is so hard to predict the future now. We went from high school math to the Riemann Hypothesis in 2 years.

But uncertainty shouldn’t imply optimism or inaction. To me “YOLO” always implied “don’t get too close to the cliff”, not “jump out of an airplane”.

[Writing is thinking](https://www.goodreads.com/quotes/320581-writing-is-thinking-to-write-well-is-to-think-clearly), and I’ve been working on this draft for a while. I’m grateful to the AI Futures Project team, Dwarkesh Patel, the Encode AI team, Geoff Ralston, Lulu Meservey, Devansh Pandey, Longrun/Magic team members and investors, my wife, and many friends for feedback on various versions, their encouragement, and red-teaming my thoughts.

I’m also grateful to the many other people working in alignment research, policy, verification technology, and national security who helped me parse the situation in the first place. Like I did, the rest of the world will eventually realize what’s ahead. You will be vindicated, and the world will be grateful. Keep going.

I’m just a guy, and these are just my thoughts. Some ideas come [from](https://x.com/demishassabis/status/2076957440109625718) [the](https://openai.com/index/perplexity-and-intelligence/) [labs](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) themselves, but many come from outside: [AI 2040’s](https://ai-2040.com/) exploration of a few big-picture paths, Dwarkesh’s [don’t RSI with what you can’t deploy](https://x.com/dwarkesh_sp/status/2128219050711134683), and Michael Page’s [note on how labs can start pacing without violating antitrust laws](https://x.com/michaelhpage/status/2125678535478223013).

14 years ago, I decided that I’d spend my career trying to make AI go well. In recent months, living up to this required making [uncomfortable changes](/alignment-pivot). I think it will be even harder for frontier labs to do the right thing since they are the ones winning the race.

The Overton window is growing faster by the day. I have faith that the collective action we need is feasible. Whether you work at a lab, at a startup, or on policy, or would find it helpful to talk for any other reason, feel free to reach out at [me@ericsteinberger.org](mailto:me@ericsteinberger.org).

- I’m not familiar with Anthropic’s, OpenAI’s or Google’s specific software stack. There are probably other ways that are more convenient, and this specific one might not work in their setting. You’d be fighting a superintelligent cyber model. We’ve seen AI find
[a shocking number of vulnerabilities](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)in frontier AI company infrastructure, so it’s reasonable to worry that it could find more.[↩︎](#fnref-1) - Pretraining involves a model reading text and code (from the internet or synthetically generated) and trying to predict each word from the previous ones. This process formally boils down to compression and results in the model learning knowledge and facts about the world as well as generalizable abstractions around them. “Lower pretraining loss = higher IQ” has held
[remarkably well so far](https://openai.com/index/perplexity-and-intelligence/).[↩︎](#fnref-2) - Reinforcement learning for LLMs is done “on-policy”, where the model attempts a task and learns from the outcome. This is the defining feature of LLM RL. It searches for the intersection of what the model
*can*do and what’s successful, while pretraining only optimizes it to do more of what’s “like the training data”. For example, RL teaches the model reasoning because it is the only way for the model to successfully complete the task since it could not just produce a proof to a hard math problem without first reasoning. Pretraining would teach it to attempt to just produce the proof, if that was the datapoint.[↩︎](#fnref-3) - Today’s AI is already superhuman at well-defined, verifiable tasks like math and cyber. Some AI R&D tasks are more empirically verifiable through their clear metrics, though doing so is expensive. Alignment research is amongst the fuzziest of AI R&D questions, making verification hard. We don’t know how to sufficiently align today’s AI, and we don’t know how many more iterations of capabilities improvement we need to get a strong automated alignment researcher. But we might not need to race ahead on generalist models to shoot our shot at automating alignment research. We could train dedicated models for alignment research: you could filter pretraining and RL datasets to kneecap bio and cyber capabilities, generate ample alignment-adjacent synthetic data, invest frontier researchers’ time in making phenomenal environments for alignment research RL, and design specific verifiable research questions and harnesses to direct immense test-time compute towards them.
[↩︎](#fnref-4) - There is
[debate about trade-offs](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)between them, but we can just implement both. If a new paradigm emerges tomorrow, it should be disclosed and we can adapt. Research into how gameable chosen pacing metrics are is useful, and labs should publish it.[↩︎](#fnref-5) - For some international verification, countries will want to send people in for inspection. But people cannot just erase their memory, making inspection costly. We could use AI agents instead. To ensure participating nations can trust that these models don’t steganographically encode messages or otherwise try to sabotage the stated intent of the collaboration, all nations need to have full insight into the training process. This could be achieved by pooling researchers and engineers from US and Chinese labs, allowing both sides to fully monitor and analyze pretraining data, post-training environments, the pipelines that created them, and the systems code used to train the model.
[↩︎](#fnref-6) - Examples of Western candidates could include Paul Christiano, Geoffrey Irving, Daniel Kokotajlo, Nate Soares, or Evan Hubinger assuming they divest their AI-related equities.
[↩︎](#fnref-7)

Source: https://www.ericsteinberger.org/ai-go-well
