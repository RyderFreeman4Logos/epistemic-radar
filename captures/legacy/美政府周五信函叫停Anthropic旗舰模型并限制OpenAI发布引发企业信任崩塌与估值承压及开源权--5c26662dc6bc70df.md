# Summary

Robert Scoble指出美国政府周五下午信函突然叫停Anthropic旗舰模型并限制OpenAI发布，导致企业信任崩塌、估值承压、创新受阻，并预言开源权重模型将在12-18个月内成为商业AI默认层，中国实验室凭借低成本高效率主导开源生态。武止戈补充认为美国管制反而助推中国市场份额，建议管制HBM内存以削弱中国推理性价比，并警告若高显存GPU未受管制，开源模型可能被恐怖组织低成本滥用引发灾难。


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

### @wuzhige4pixel (武止戈👽🦀相比于《1984》, 我宁可《2012》)

大部分我都同意，尤其是现在的“自由市场”已经变成了“在某个政府允许的智能水平之下竞争性价比”，因为你不需要一个博士生为你写邮件、点击电脑屏幕以及大多数白领工作中低技术含量的事情

美国模型的领先优势在这种粗糙的管制可以被认为没有，因为大多数人能买到的token存在政府设置的天花板，中国模型只要趋近于这个天花板并提供更高的性价比就能抢走美国模型的市场份额，除非:

1. 出台疯狂的进口管制甚至合规限制，而且还必须让地球上大部分国家遵守，从而让中国模型以及在中国以外的地区(包括美国)部署模型的实体无法合规提供服务，进而让他们只能选择使用美国供应商（想想可能性、以及总有人愿意冒合规风险）

2. 让美国模型能有更高性价比：但想要让基础设施（比如电力、以及建造数据中心的各种成本）像中国那样便宜很困难因为这本就是中国的强项

不过有个好点子可以考虑，那就是对HBM和ddr3以上的内存颗粒进行出口管制（反正现在HBM也供不应求），这能大幅降低中国芯片的推理性价比，因为LLM decode是内存带宽密集型的，这能够大幅提高推理延迟（降低用户体验）、浪费GPU算力，最终降低中国模型的性价比甚至训练效率，除非他们花好几年将内存工艺赶上来、再花好几年建造内存供应链（我们现在应该都知道内存供应链的周期有多长了吧？不会还有人不知道吧？）

3. 改变中国的政权（包括推翻），使得这个国家的文明程度高到我们可以放心让顶尖的AI由他们来开发的程度

4. 顶尖模型奇迹般地可以完成ROI极高的任务，比如能够快速实现可控核聚变以及某种长生不老方案（都需要大量物理世界的实验），这种情况下倒是不怕政府管制，因为少数使用者可以赚到大多数富人的钱，只需要花相对低非常多的成本使得少数使用者合规即可

现在可能是 @DarioAmodei @sama @demishassabis 最后的机会了，否则美国的AI实验室可能根本没有钱研究AI，甚至连和平安全的研究环境都不会有，除非去中国为权贵们下跪，将自己的良心卖掉（或者消融自己心智中关于政治、历史、人文相关的Expert，就像被毁掉事业的 Manus 创始人们那样）

另外需要纠正的是，出口管制是有用的，因为根据公开信息，现在的优化体现在推理而不是训练，不然我们就能看到他们可以完全脱离NVIDIA只使用华为芯片训练模型

deepseek之所以这么晚（推迟了至少数个月，甚至一年）才释放新模型就是因为他们之前非要用华为芯片来训练，直到最后放弃转而使用nvidia

其他训练中国模型的厂商也同样面临严重的算力不足问题，各种公开资料、访谈都有提到这一点，这也是为什么zai等官方订阅429问题如此严重的原因

难以想象如果他们能无限制获得足够多的算力来训练模型会发生什么，如果你对中国的了解程度让你知道不能让一个邪恶政权获得足够强的AI

> **武止戈👽🦀相比于《1984》, 我宁可《2012》** (@wuzhige4pixel):
> @ihtesham2005 如果美国不出口任何内存带宽足够大的GPU给中国，包括但不限于H20(没错是H20而不是H200)，那么中国模型的研发本能得到延缓
>
> 因为即使可以走私，他们的AI投资规模并不足以支撑厂商购买足够多的芯片用于训练，就算真的能，风险和资金压力也会降低成功率
>
> 与其责怪 @DarioAmodei ，不如去怪 @nvidia

---

### @wuzhige4pixel (武止戈👽🦀相比于《1984》, 我宁可《2012》)

另外，glm5.2的智能水平相当惊艳，它解决了几十个gpt5.5-xhigh全自动修了几天都没修好的问题，包括但不限于性能、可用性（gpt一直在原地打转，merge了PR也还是没能解决问题）

我现在其实可以预言，如果显存容量足够高（装得下glm5.2，能够对它进行微调、消融、量化）的云GPU没有被管制的话，最快几个月，最慢几年，我们一定能够看到LLM导致的911级别灾难

因为资金和技术门槛太低了，对该模型进行去审查最低可能只要几百到几千美元，而从模型到工具链(heretic以及各种衍生品)甚至数据集已经被开源，即使现在闭源也已经没用了

恐怖组织只需要雇佣一个会使用命令行、会看文档查资料的高中生当IT就能做到，即使智能损失可能比专业人士大不少，但这无非是使用时浪费token的问题，不妨碍他们制造灾难的能力（而且伊朗都能请得起博士制造核武器，我不认为恐怖组织会只请高中生）

另外，glm目前在长上下文的质量问题根本不是问题，我自己为了抑制context rot默认将上下文压缩阈值设为20-40万token，搭配harness先进的压缩和记忆机制，对绝大多数都不构成妨碍
