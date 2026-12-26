# perf(core): optimize engine token parsing, dispatch, and CSS generation by antfubot · Pull Request #5516 · unocss/unocss

<https://github.com/unocss/unocss/pull/5516>

摘要 · 网站简介或正文摘录

> Summary CPU profiling of UnoGenerator.generate() on large token sets (31k tokens with presetWind3 / presetWind4, 24k-25k core workloads) showed over 70% of runtime spent on Promise allocations, mic...

提及这篇文章的推文 · [2129775245821399127](https://x.com/i/status/2129775245821399127)

归档文件 SHA-256 `a624f71d7237d5ab691428d07377b2810e4b40f602f94cf2277f0fa10fa15251`
