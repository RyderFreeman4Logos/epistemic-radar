# Summary

OpenAI公布数据显示，2026年初以来预训练损失下降速度是2022至2025年的7倍。METR分析指出，这一加速可能源于AI辅助研发或更深层的能力提升，但现有基准测试未显示同等进步。文章呼吁业界共享更多数据以澄清趋势成因及持续性，认为若由AI驱动，未来能力将加速增长。

Source: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/


---

OpenAI recently [published](https://openai.com/index/perplexity-and-intelligence/) the base-model log-perplexity of 13 models it has trained since GPT-3.5, measured on a fixed held-out dataset sourced from its own codebase. It shows a very striking acceleration in pretraining loss: since early 2026, it has been falling about seven times faster than it was from 2022 through 2025.

![Scatter plot of log-perplexity on OpenAI's held-out dataset against model release date, from GPT-3.5 (2022) to 2026 models, with a two-segment linear fit. From 2022 to early 2026 log-perplexity falls slowly (about 0.022 per year); after a breakpoint in February 2026 it falls about 0.156 per year, 7.1 times steeper. OpenAI's internal model is shown as a hollow square and is not used in the fit.](/assets/images/pretraining-loss-acceleration/logloss_hinge.png)


![Scatter plot of log-perplexity on OpenAI's held-out dataset against model release date, from GPT-3.5 (2022) to 2026 models, with a two-segment linear fit. From 2022 to early 2026 log-perplexity falls slowly (about 0.022 per year); after a breakpoint in February 2026 it falls about 0.156 per year, 7.1 times steeper. OpenAI's internal model is shown as a hollow square and is not used in the fit.](/assets/images/pretraining-loss-acceleration/logloss_hinge.png)

If the current pace holds, OpenAI would cover the drop in log-perplexity from GPT-3.5 to GPT-4.1, which took three years, in about six and a half months. This acceleration is even more striking because progress in loss should get harder over time: text is never perfectly predictable, so the loss can’t fall below some floor, and gains typically become smaller as models approach it. Under [standard scaling laws](https://arxiv.org/abs/2203.15556), each tenfold increase in compute buys a smaller drop in loss than the last, so naively we would expect progress in loss to slow down over time (see figure below).[1](#fn:1)

![Illustrative schematic with fake data. Log-perplexity against time, with dotted lines for a few possible loss floors above zero and a dashed curve for each showing the default expectation: progress slows as the loss approaches its floor. The observed 2026 pattern instead shows progress speeding up, with the most recent points falling below all of the dashed curves. A hard floor at zero is marked.](/assets/images/pretraining-loss-acceleration/schematic_expected.png)


![Illustrative schematic with fake data. Log-perplexity against time, with dotted lines for a few possible loss floors above zero and a dashed curve for each showing the default expectation: progress slows as the loss approaches its floor. The observed 2026 pattern instead shows progress speeding up, with the most recent points falling below all of the dashed curves. A hard floor at zero is marked.](/assets/images/pretraining-loss-acceleration/schematic_expected.png)

Among METR staff there remains active discussion on how to interpret this dramatic acceleration in pretraining progress, and how to reconcile it with the lack of a comparable acceleration in benchmark scores of OpenAI’s models, e.g. as reflected in [Epoch’s ECI](https://epoch.ai/eci?view=graph&tab=release-date&colorPinned=OpenAI).

Concretely, it remains arguable how much this new information should change our forecasts of future AI capabilities. The following considerations are important:

- It is possible that the data released overstates true progress in pretraining, e.g. through various types of overfitting. More data would help substantially here.
- It is possible that benchmark scores are the best measure of real-world capabilities, and pretraining perplexity is only informative as an input. This implies the new data showing acceleration in pretraining progress would not substantially change our forecasts of future capabilities.
However, to the extent that AI contributed to the acceleration in pretraining, this gives us a sign of AI’s likely future contribution to all parts of the model-training pipeline.[2](#fn:2)[3](#fn:3) - It is possible that pretraining perplexity reflects a fundamentally deeper measure of model capability than the typical benchmarks used to evaluate models. Many AI researchers treat pretraining perplexity in this way, and expect that OpenAI’s rapid acceleration in pretraining will be followed by an acceleration in capabilities measured by real-world impact.
[4](#fn:4)

There remain substantial disagreements on how much this information should modify our projections of the future path of capabilities, and METR does not have a consensus view on this. Some interpretations imply that OpenAI’s data on acceleration in pretraining should make us expect a broad-based acceleration in real-world AI capabilities over the next six months.

To our knowledge, no frontier developer had previously published how the pretraining loss of its successive frontier models has changed over multiple years on a fixed held-out dataset. This information is typically considered highly commercially sensitive. However, we think publishing information about pretraining loss is very valuable for informing the public about the prospect of AI R&D acceleration. We encourage all AI developers to do the same, as Microsoft has since [done](https://x.com/mustafasuleyman/status/2124663594449318173) for its own models using OpenAI’s dataset, and to share additional context that would let external researchers better understand the degree of acceleration, what’s driving it, and whether we should expect it to continue and/or compound.[5](#fn:5)

The following would be especially informative:

**Log-perplexity on other held-out datasets.**Loss measured on a single corpus may not capture progress on other kinds of text. OpenAI’s plot, for example, reports loss on a corpus sourced from its own internal codebase. Recent recipes or data could help on that kind of text (e.g. coding) more than on others, or small parts of the codebase could have leaked into training data. Log-perplexity on other very different held-out datasets (e.g. a corpus of books) would be informative about the robustness of this trend.Eventually, these held-out corpora could be maintained by a third party, making it possible to compare trends in pretraining loss across AI developers.[6](#fn:6)**The rough date that the pretraining run ended for each model.**Plotting models at their public release dates may not capture when pretraining progress happened: log-perplexity is a property of the base model, and base models could be finished months before release. If the lag between the end of the pretraining run and model release shrank over time, the acceleration in loss would be smaller than the plot suggests (and vice versa). More importantly, knowing the lag helps us determine how much AI uplift contributed to the pretraining gains: regardless of when a model was released, we can’t attribute its pretraining gains to AI agents if its pretraining happened when researchers barely used AI agents.**How pretraining compute, labor spending, and experiment compute changed over time.**Lower pretraining loss could be attributable to a number of factors: for example, increased training compute, increased labor or experimental compute spending, or increased uplift from AI assistance. Some of these factors imply that we should expect the growth to be a one-time spike, while others imply that we should expect it to continue; if it is substantially attributable to AI uplift, the acceleration could compound. To understand this, it would be helpful to have a sense of how these resources were growing in the relevant time period.

## Footnotes

-
One way to see this is to convert log-perplexity into “effective compute”: the compute that a single fixed recipe would need to reach a given loss value. If we assumed that all of OpenAI’s models are on the same scaling law with irreducible loss between 0.3 and 0.6, effective compute would have grown roughly 8 to 10 times faster since early 2026 than in 2022–2025, measured in orders of magnitude per year. However, that assumption is unrealistic, since newer recipes likely follow different scaling laws.

[↩︎](#fnref:1) -
For example, architectural changes that spend more computation per token, such as looped transformers, might lower perplexity more than they improve downstream capabilities, since standard models could reach similar capabilities after post-training by reasoning in a chain of thought.

[↩︎](#fnref:2) -
[A footnote](https://openai.com/index/perplexity-and-intelligence/#citation-bottom-5)in OpenAI’s post is consistent with AI playing a small role at the start of the acceleration, but a larger role currently: “We attribute it mostly to the outcomes of long term research and compute investments, and only in a smaller part to automation. However, for the most recent models, we have already seen meaningful design contributions coming from AI.” Similarly, METR’s recent[assessment](/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)of AI R&D acceleration at Anthropic found that the acceleration in late 2025 was likely influenced by non-AI factors, but estimated that “a majority (perhaps ≈80%) of the current (October 2026) acceleration is due to AI.”[↩︎](#fnref:3) -
A related argument why this data on pretraining acceleration should modify our forecasts of real-world capabilities is that our scales of capability, such as ECI,

[MCI](/blog/2026-11-20-q4-2026-capability-update/#metr-capability-index-mci-methodology), and time horizon, are sensitive to delicate statistical assumptions, or rely heavily on a few benchmarks that are close to saturation.[↩︎](#fnref:4) -
Many other kinds of information would also help, but we have focused on a few numbers that we expect companies already collect and should be relatively simple to share.

[↩︎](#fnref:5) -
The other held-out datasets should date from before 2022, so that they don’t contain any AI-generated text. Ideally, they would cover a variety of text types, such as code, scientific writing, and prose, to show how much of the trend on the original held-out set reflects progress on code specifically.

[↩︎](#fnref:6)

Source: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
