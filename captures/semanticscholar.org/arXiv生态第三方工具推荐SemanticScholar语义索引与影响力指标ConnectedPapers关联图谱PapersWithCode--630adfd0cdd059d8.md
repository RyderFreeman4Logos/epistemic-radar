# Summary

本文介绍了五个arXiv生态系统的第三方工具：Semantic Scholar提供语义索引和影响力指标；Connected Papers生成论文关联图谱；Papers With Code关联论文与代码实现；ar5iv将LaTeX源码渲染为HTML；Hugging Face Daily Papers提供每日精选论文投票。

Source: http://semanticscholar.org


---

# @PandaTalk8
**Mr Panda**

arXiv 生态系统里有一批非常好用的第三方工具，每个解决一个特定痛点。

Semantic Scholar

地址：http://semanticscholar.org

Semantic Scholar 对 arXiv 论文做了语义索引，它的"Related Papers"功能比 arXiv 原生的好用得多。输入一篇你觉得重要的论文，它能找到内容真正相关（而不只是关键词匹配）的其他论文。

它还提供影响力指标——"Highly Influential Citations"只统计那些实质性引用了这篇论文的后续工作，过滤掉了"Related Work 里随手一提"的水引用。

Connected Papers

地址：http://connectedpapers.com

输入一篇论文，它会生成一张可视化的关联图谱。节点是论文，边表示相似度。你能一眼看出一个研究方向的脉络——哪些是开创性工作，哪些是最新进展，哪些是连接不同方向的桥梁论文。

最适合的场景： 你刚进入一个新领域，需要快速建立全景认知。

Papers With Code

地址：http://paperswithcode.com

这个工具的核心价值是把论文和代码实现对应起来。看到一篇论文，直接跳到它的 GitHub 仓库看实现。它还维护了各个 benchmark 的排行榜（State-of-the-Art），你能看到每个任务上当前最好的方法是什么。

ar5iv

地址：http://ar5iv.labs.arxiv.org

把 arXiv 论文的 LaTeX 源码渲染成 HTML 页面。阅读体验比 PDF 好很多，尤其在手机上。用法很简单——把论文 URL 里的 http://arxiv.org 换成 http://ar5iv.labs.arxiv.org 就行。

Hugging Face Daily Papers

地址：http://huggingface.co/papers

Hugging Face 社区每天投票选出最值得关注的 AI 论文。如果你不想自己筛选，这是一个高质量的"人肉过滤器"。
