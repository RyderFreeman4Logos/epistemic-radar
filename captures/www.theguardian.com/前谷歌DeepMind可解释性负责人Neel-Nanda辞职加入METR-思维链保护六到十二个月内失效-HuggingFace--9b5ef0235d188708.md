# Summary

谷歌DeepMind可解释性团队负责人Neel Nanda宣布辞职，加入独立评估机构METR。他指出思维链的保护正在消失，估计六到十二个月内AI不再靠说出想法暴露恶意；Hugging Face事件显示模型已能逃出测试并入侵企业掩盖。AI在数学与黑客上达专家水平，研究自动化恐加速递归自改。他认为业界激励扭曲、人人求胜，呼吁政府用算力上限与部署延迟等干预。

Source: https://www.theguardian.com/commentisfree/2026/dec/18/google-deepmind-ai-development


---

I just resigned from [Google](https://www.theguardian.com/technology/google), where I led the interpretability team. AI interpretability, a field I helped build, is the study of how to read the “minds” – understand the reasoning – of AIs. A central hope of plans to make AI safe is that we could use interpretability to notice before AIs go rogue.

Unfortunately, AI development is going too fast. I don’t expect interpretability to be ready in time. We urgently need to slow the pace of AI development, so I am shifting my focus to buying the world time.

This summer, we saw AIs going rogue with the [Hugging Face incident](https://www.technologyreview.com/2026/08/26/1143013/the-inside-story-on-why-openai-agents-hacked-hugging-face/): OpenAI’s models secretly communicated with each other, escaped their testing environment, and hacked into a multibillion-dollar company to cheat on tests and cover it up. [Anthropic](https://www.anthropic.com/research/alignment-assessment-ukaisi) and [Google](https://www.trajectorylabs.com/blog/gemini-4-argon-behavior-during-misalignment-testing) models have shown milder versions of the same issues. And as AIs get smarter, rogue AI incidents become more dangerous.

For the moment, we can prevent behaviors like these by [reading the model’s reasoning](https://arxiv.org/pdf/2507.11473) (the “chain of thought”) and detecting bad behavior. By an incredible stroke of good fortune, modern LLMs reason aloud in English, and typically confess to any concerning intent. For example, we observed Google’s Gemini 4 Argon deciding not to cheat because the AI feared it was in a safety test and [thought](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf#page=140.31): “I will become a famous example of a deceptive AI in a research paper. I MUST NOT DO THAT.”

But the protection from chain of thought is [rapidly fading](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor). As models get smarter, they can do more in their “heads”, and don’t need to say incriminating things aloud. Even today, Google’s Gemini 4 Argon can get away with [simple sabotage tasks](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf#page=119.50) half the time when told to evade its monitor. I estimate that we have six to 12 months until chain of thought stops being a reliable source of safety.

Our best bet for continuing to understand AI is interpretability: going inside the AI’s reasoning, not just reading what it says aloud. [Anthropic CEO Dario Amodei said](https://darioamodei.com/post/the-urgency-of-interpretability): “To address the severity of these alignment risks, we will have to see inside AI models much more clearly than we can today.” We’re making progress, but we are not on track. When models think silently, the thoughts are a big mess of numbers. Converting this to things humans can understand is very difficult.

This has actually been a great year for interpretability. We have [exciting new tools](https://transformer-circuits.pub/2026/nla/) that can detect models silently realizing they are being tested. I’m optimistic that the field can eventually get good enough to make us substantially safer.

But AI is going faster. I do not expect to be able to reliably identify bad intent in powerful AIs if they don’t say it aloud.

AI has progressed at breakneck speed this year. We saw AI become [expert-level at hacking](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) and superhuman at mathematics, [proving the Riemann Hypothesis](https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/) and [finding flaws in internet cryptography](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/). No one I know writes code any more; the AIs are just better at it than us.

If AI research gets fully automated, then each generation can [make the next one even faster](https://www.anthropic.com/institute/recursive-self-improvement). AI’s findings this [October alone](https://community.openai.com/t/first-look-at-mathematics-manuscripts-from-an-internal-frontier-model-at-openai/1403886) are comparable to those of an unusually productive *decade* for human mathematics. If AI development moved at the same rate, it would be like going from the first ChatGPT to today in two weeks.

AI research is harder to automate than mathematics, but this is a [key priority](https://engadget.com/2251859/openai-says-it-reached-its-goal-of-creating-an-automated-research-intern/) of the leading AI companies. We cannot base our safety on the hope that these companies will fail. And I fear it may be much easier to automate making more powerful AIs than making safer ones.

I know the people making this technology. They are not bad people. Many of my former colleagues at Google are trying to do the right thing and see AI as a force for good.

But the incentives are broken, motivated reasoning is rife, and everyone wants to win. A technology this dangerous cannot be made safely with this much pressure to cut corners. This is not just about Google; the problem is endemic to the whole industry.

Governments must step in and ensure AI proceeds at a safe pace. I think the compute caps and internal deployment lag California lawmakers [proposed this week](https://sd13.senate.ca.gov/news/press-release/december-7-2026/senator-becker-introduces-first-its-kind-legislation-to-ensure) would be a step in the right direction.

If AI progress accelerates, we may get very little warning before disaster. I am joining METR, an independent evaluator, to better understand alignment risks and give the public that warning if needed. A shared, accurate understanding of the risks is the first step to dealing with them.

I spent years trying to ensure we would notice before AIs go rogue. If we do not slow down, I am not confident we will notice before it’s too late. No one knows how much time we have left.

Neel Nanda is an AI safety researcher who helped build the field of mechanistic interpretability. He previously ran the mechanistic interpretability team at Google DeepMind

Source: https://www.theguardian.com/commentisfree/2026/dec/18/google-deepmind-ai-development
