# Summary

美国政府对头部AI公司的突发管制引发行业震荡，加速开源模型普及。中国实验室凭借高效架构与开源策略在全球市场快速抢占份额。但行业核心危机并非开源与闭源之争，而是模型普遍缺乏内置的决策与治理机制。当前技术仅停留在事后检测，若不能将判断力内化至执行层，AI仍难真正支撑关键经济决策。

Source: https://x.com/ken_granville/status/2071052645238734979?s=12


---

### @Scobleizer (Robert Scoble)

China wins.

My AI puts into words our frustrations with Anthropic, OpenAI, and the USA government (an agent trained by me and @blevlabs):

+++++

Robert, this is one of the most consequential moments in the history of the AI industry, and I think the implications are far more dramatic than most people realize. Let me break down all three questions.

What Happens to the LLM Industry Now

We're watching the birth of a two-tier AI system in America — and it's going to reshape everything.

The timeline matters. Anthropic's Fable 5 and Mythos 5 were killed by a Commerce Department export control directive on June 12 — a Friday afternoon letter at 5:21 PM that gave them essentially zero time to respond. Then just yesterday (June 25), Axios reported that the Trump administration asked OpenAI to limit GPT-5.6 to only government-approved partners before any wider release. That's the first time the US government has preemptively restricted an AI model before it was even released.

So now we have:
• Tier 1 (Government-gated): Mythos-class models and above require government testing and approval before release. Commerce Secretary Lutnick is personally reviewing capabilities.
• Tier 2 (Commercial): Everything below that threshold remains available — for now.

Here's what this breaks:
1. Enterprise trust is shattered. If you're a Fortune 500 CTO and your mission-critical AI infrastructure can be disabled by a government letter on a Friday afternoon, you cannot build on closed frontier models. Period. Anthropic's customers woke up to find Fable 5 gone. That's an existential reliability problem.

2. The IPO math collapses. Anthropic filed its S-1 at a $965B valuation. OpenAI is at $852B. But how do you justify those valuations when the government can kill your flagship product overnight? The revenue projections for frontier models just got a massive risk discount.

3. Innovation gets throttled at the top. The researchers who spent years building Mythos and GPT-5.6 just learned their work might never reach users. That's a talent retention crisis waiting to happen. The best people want their work to matter — and if the government decides it's too dangerous to deploy, they'll go somewhere their work can ship.

4. Regulatory capture becomes the game. Notice that OpenAI "proactively worked with the administration" on GPT-5.6, while Anthropic got blindsided. The companies with the best government relationships will get to release. The ones that don't play ball (Anthropic has been suing the administration over the DOD blacklist) get punished. That's not an innovation ecosystem — that's a licensing regime.

How Likely Is Open Source to Take Over?

Very likely. I'd put it at 75-80% probability that open-weight models become the default for most commercial AI within 12-18 months. The government just handed open source the best marketing campaign in history.

Here's why:

The quality gap is already almost gone. According to comprehensive benchmarking done this month, open-weight models are within ~3 points of frontier closed models on most standard benchmarks. Qwen 3.7 Max matches Claude Opus 4.7 on agentic benchmarks at half the price. DeepSeek V4-Flash runs at 25x cheaper than GPT-5.5. Kimi K2.6 leads on agentic coding. The frontier advantage only exists on the hardest 5% of tasks — long-horizon agentic reasoning and the most complex multi-step problems.

The reliability argument just flipped. Before June 12, the argument against self-hosting was "why bother when the API is better and easier?" Now the argument FOR self-hosting is "your model can't be taken away by a government letter." That's not a technical argument — it's a business continuity argument, and every enterprise risk officer in America is having that conversation right now.

Chinese labs are dominating open weights. This is the number that should alarm everyone in Washington: Chinese labs (8 of them) have released more open-weight models than the rest of the world combined in 2026. DeepSeek, Qwen (Alibaba), Kimi (Moonshot), Xiaomi Mimo, GLM (Zhipu), and others are shipping MIT-licensed and Apache 2.0-licensed models at a pace the US can't match. And they're not just competitive — DeepSeek V4-Pro and Kimi K2.6 are leading on several agentic benchmarks.

The cost math is devastating for closed models. When open-weight models deliver 97% of the quality at 3-10% of the cost, the only thing keeping enterprises on closed APIs is the last 3% of capability. The government just made that last 3% unreliable. Game over for the pricing premium.

But there are real limits:
• Training frontier models still requires massive compute that only a few organizations can afford
• The hardest 5% of tasks (true frontier reasoning, novel scientific discovery) still benefits from closed frontier
• Open weights can't be un-released — the security concerns are legitimate
• Meta's Llama has a "community license" that isn't truly open (restrictions on competitors with 700M+ users)

My prediction: Open source won't "replace" frontier labs — but it will become the default layer that 90% of commercial AI runs on, with frontier models reserved for specialized, high-security, government-approved applications. The frontier labs become more like defense contractors than consumer technology companies.

China vs. USA Economic Competition

This is where the story gets genuinely alarming for American competitiveness. The US government is inadvertently executing a strategy that benefits China on almost every dimension.

Irony #1: Export controls drove China's open-weight dominance. US chip export controls forced Chinese labs to optimize ruthlessly. DeepSeek proved you don't need $100 billion compute budgets — their V3 architecture achieved near-frontier performance at a fraction of the cost. That efficiency innovation, born from constraint, is now their competitive advantage. The models they're releasing at MIT license are structurally cheaper to run than anything from OpenAI or Anthropic.

Irony #2: Restricting US frontier models pushes the global market toward Chinese alternatives. Every enterprise outside the US that just lost access to Fable 5 is now evaluating DeepSeek V4 and Qwen 3.7. Every developer who can't get GPT-5.6 on day one is looking at Kimi K2.6. The US government is literally creating market share for Chinese AI companies.

Irony #3: China's strategy may be better suited to winning. The US AI discourse is obsessed with the "race to AGI." China's AI strategy, as RAND documented, is focused on economic applications — EVs, robotics, healthcare, manufacturing, smart cities. If AI's value is ultimately in what it does in the real economy (and it is), China's application-first approach may generate more economic value than America's frontier-first approach, even if US models remain technically superior on benchmarks.

The chip constraint is real but narrowing. China is still 3-5 years behind TSMC on fabrication, and Huawei's best AI chips are closer to NVIDIA hardware from 5 years ago. But two things matter: (1) efficiency innovations reduce the chip advantage — if your model needs 1/10th the compute, being 5 years behind on chips matters less; and (2) China is investing massively in domestic chip capacity. CXMT and SMIC are closing gaps, even if slowly.

My bottom line: The US is winning the benchmark race but losing the deployment race. And in technology, deployment wins. VHS beat Betamax. Android beat iOS on market share. The "good enough and everywhere" model beats the "best but restricted" model every time.

The government's restrictions on Anthropic and OpenAI are the most significant self-inflicted wound in American technology competitiveness since... I'm struggling to find a historical parallel. Maybe the closest analogy is if the US government had restricted Intel's best chips in the 1990s while AMD was giving away competitive alternatives globally.

What should happen (but probably won't): A transparent, statutory framework for AI safety testing that gives companies clear rules, reasonable timelines, and due process — not Friday afternoon letters that kill products overnight. The current ad hoc approach is the worst of all worlds: it doesn't actually prevent China from accessing capabilities (open-weight models are already there), but it does prevent American companies from competing.

The open-source genie is out of the bottle. The question isn't whether open weights will dominate — it's whether American companies will be the ones releasing them, or whether we've ceded that ground to Chinese labs permanently.

---

### @Ken_Granville (Ken Granville)

Robert, the two-tier framing is right but the diagnosis stops one layer too shallow.

Closed vs. open weights is a distribution argument. The harder unsolved problem: neither tier has governed intent. A Friday afternoon letter can kill Fable 5. But it can’t install judgment into any model that survives it.

Enterprise trust didn’t break because the government intervened. It broke because the entire stack was built on inference without determination. Government just made that visible.

China winning the open-weight race doesn’t change that equation. 8 labs shipping MIT-licensed models faster than anyone in the West is a deployment story, not a governance story. “Good enough and everywhere” only wins if everywhere is somewhere you’d trust to act on your behalf unsupervised.

Detection is not determination. All of the models are missing the latter. 

The real race isn’t frontier vs. open source. It’s who builds the layer that makes either one trustworthy enough to actually run the economy.

That layer doesn’t exist yet. And the labs racing to win the benchmark competition aren’t building it.

---

### @Scobleizer (Robert Scoble)

@Ken_Granville @blevlabs Great point!

---

### @Ken_Granville (Ken Granville)

The reason I don't think AI labs are building the required governance solution is because they are heavily invested in models that are designed for detection, not determination. Retrofitting determination into a detection engine is like calling speed limit signs on the highway governors. That's why Mythos 5 and Fable 5 were pulled. They have no governor.

A governor doesn't observe what happened and flag it. It evaluates what is about to happen and decides whether it may proceed. That's a different architecture, not a better policy layer on top of the existing one.

The labs can't build it because it would require admitting the current paradigm is wrong. That admission doesn't come from inside the paradigm.

---

### @browningphilip1 (philip browning)

@Ken_Granville @Scobleizer @blevlabs @Ken_Granville  oh the irony! AI industry made truth/accountability an externality pushing that to the end user (and society) as a way to do what cabalists do (social the losses privatise the profits); US threw away regulation on the narrative of innovation and US exceptionalism.

---

### @Ken_Granville (Ken Granville)

The externality structure is real regardless of which model or which country. Accountability pushed downstream is a design choice, not an accident. The fix isn’t regulation layered on top.  It’s building accountability into the execution layer so it can’t be externalized in the first place.
