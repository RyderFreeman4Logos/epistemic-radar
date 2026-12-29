# Summary

Moonshot AI发布开源模型Kimi K3，性能媲美顶级美国系统，价格仅为Claude的三分之一。作者实测发现两者输出质量与token消耗几乎一致，但Kimi订阅更实惠且无隐藏限制。文章批评美国政府AI政策失败，导致Claude受限而中国开源模型不受监管，并警告美国可能重蹈汽车产业保护主义覆辙，最终沦为唯一无法获得最优最便宜模型的国家。

Source: https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems


---

# The Kimi K3 Moment

![The Kimi K3 Moment](/assets/posts/2026-07-18-the-kimi-k3-moment.png)

Iâve been running [Kimi K3](https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems) alongside Claude on my normal coding work, and for all practical purposes I canât tell them apart. Same tasks, same quality of output, and near identical token counts to get there. I expected an open model to be sloppier or to grind through more tokens on the way to the same answer, and neither turned out to be true.

The prices are nowhere near each other. K3âs API runs $3 per million input tokens and $15 per million output. Claudeâs top model costs $10 and $50 for the same units. The subscription side is even more lopsided. Kimiâs paid plans start at $19 a month, and the $39 coding tier is far more generous than anything Claude sells anywhere near that price. Claudeâs plans are metered tightly enough that a normal day of agent work can chew through the allowance before lunch.

Then thereâs the fine print. Claude couldnât sustain Fable access on the twenty dollar plan, so they turned it off, and the plan quietly falls back to Opus. When the headline model on your plan can be switched off because the economics donât work, the plan was never really selling you the headline model. Kimiâs tiers donât come with that asterisk.

Step back and the bigger story is what an unmitigated failure US AI policy has been. The administration held Fable back, and what finally shipped is a hindered version that refuses whole categories of work. Meanwhile a frontier quality model with none of those restrictions is a download away, released by a Chinese lab the US government has no ability to regulate. Whatever the theory behind gating American models was, it plainly wasnât thought through, because the only people the gates constrain are American customers. [Semgrep found GLM 5.2 beating Claude on their cyber benchmarks](https://semgrep.dev/blog/2026/we-have-mythos-at-home-glm-52-beats-claude-in-our-cyber-benchmarks/) for exactly this reason. The restricted model declines the work and the open one just does it.

And it isnât only Kimi. GLM 5.2 came out under an MIT license, beats the latest Opus release on real work while not even claiming to be frontier, and costs a fraction of it. OpenAI got pushed through the same government gauntlet with [GPT-5.6](https://www.cnbc.com/2026/07/08/openai-expanding-gpt-5point6-ai-model-release-ending-government-limits.html) but came out the other side able to put their flagship on the twenty dollar plan. Whatever you think of OpenAI, they have runway here that Anthropic clearly doesnât.

I think I can see where this goes. The government will try to regulate AI and open source in particular, and it will run the playbook it ran for the auto industry. Decades of subsidies, bailouts, and protective tariffs produced American carmakers that sell trucks at home and barely register anywhere else in the world. I expect the current administration to reach for the same tools here. Public private partnerships propping up domestic models that only get used inside the US and canât compete internationally. Thatâs a sad future where America is the one country without access to the best models at the best prices, buying models deeply tied to the corrupt Trump administration that are neither the highest quality nor the cheapest. Until then, at least, I canât come up with a reason to keep paying for Claude.