标题：@isaakfreeman 在 Thread Reader App 上的推文合集

URL 来源：https://threadreaderapp.com/thread/2045238887065530533.html

Markdown 内容：
[![图片 1：Isaak 头像](https://pbs.twimg.com/profile_images/2044899403983679488/KF05dads_bigger.jpg)](https://threadreaderapp.com/user/isaakfreeman)

我决定离开麻省理工学院 (MIT)，不再继续攻读博士学位。AI 的发展速度太快，人类已经难以跟上。

但也许还有一条路：我意识到“数字人类”的可能性比大多数人想象的要大。在有能力的 AI 研究人员的帮助下，也许投入 100 亿美元，不到 10 年时间，利用 5 万块 H100 GPU 就能实现。 [![图片 2：插图](https://pbs.twimg.com/media/HGIl7ewaEAAD_LM.jpg)](https://pbs.twimg.com/media/HGIl7ewaEAAD_LM.jpg)

运行一个人类大脑可能只需要约 50,000 块 H100 GPU。而 xAI 已经拥有 200,000 多块 H100 或更高性能的 GPU。

为了展开讨论，我做了一些非常粗略的草图计算：在相当悲观的假设下，使用当前的高分辨率神经元模型（如 Hodgkin-Huxley）和多状态突触，模拟一个人类大脑可能需要约 600 exaFLOP/s 的算力、每块 GPU 700 GB 的存储空间以及 24 GB/s 的互连带宽。这在当今的集群规模下已经是可以实现的！

如果更简单的神经元模型（如 Leaky-Integrate-and-Fire）就足够了——这还需要更多的实证研究来确定——那么模拟一个人类大脑的成本可能低至约 2-3 petaFLOP/s。这几乎只需单块 H100 在 FP16 精度下的算力。（显存和互连带宽可能是更紧缺的限制因素。）

但是该运行哪些神经元？使用什么参数？怎样的连接方式？

了解更多

军事历史书籍

移动应用开发

阅读 Twitter 推文合集

因此，数据生成才是真正的瓶颈，有许多问题待解：我们需要数百台下一代显微镜运行数年。需要自动化的、大规模的组织采集和染色。

约 20 倍的膨胀显微技术 (Expansion microscopy)，并对 30 多种受体、神经递质和神经肽进行彻底的分子染色。X 射线显微技术，最终在不到一年的时间内完成整个人脑的成像。

能够成像大脑活动的全身功能成像仪，跨越蠕虫和鱼类大脑，以破解结构到功能的转换。

此外，我们还需要结构到功能的预测模型、校对模型、严密的基准测试，以及作为概念验证的完整动物仿真。[! [图片 3：插图](https://threadreaderapp.com/images/1px.png)](https://pbs.twimg.com/media/HGIl9LcbIAAhjdS.jpg)

该领域正在形成：早期蠕虫仿真的尝试（如 BAAIWorm）、包含 140,000 个神经元的果蝇连接组、在 X 上走红的不完整果蝇仿真尝试、由脑机接口 (BCI) 工作生成的数据集、即将面世的斑马鱼连接组、能够以千兆赫速度成像的显微镜…… [![图片 4：插图](https://threadreaderapp.com/images/1px.png)](https://pbs.twimg.com/media/HGIl-GXbsAEFaeJ.jpg)

为了让这个领域更易于接触，我利用在 MIT 的最后时光草拟了一份深入的论文，探讨如何从蠕虫走向数字人类。虽然还很粗糙且不完美，但我倾注了大量的心血，希望这篇论文读起来是有趣的！

[![图片 5](https://pdf.isaak.net/og.png)](http://pdf.isaak.net/thesis)

发现更多

移动应用及加载项

社交媒体自动化

财经新闻订阅

非常感谢回答我许多问题的每一个人。感谢那些不懈的写作会议、指导以及贯穿始终的关键对话：@eboyden3 @kesvelt @geochurch @tylercowen @mxschons @nc_znc！

如果你有志于此或愿意提供资助：请通过 axon@mit.edu 联系我。

@eboyden3 @kesvelt @geochurch @tylercowen @mxschons @nc_znc 下一步是什么？在 AI 能力飞跃的时代，人类正处于落后地位。我们一直在努力开发一个平台，以快速生成数据和治疗方法，让人类变得更好……敬请期待！ [![图片 6：插图](https://threadreaderapp.com/images/1px.png)](https://pbs.twimg.com/media/HGI4bqzbsAAiyT3.jpg)

• • •

推文分析工具

本推文合集中是否有遗漏的推文？你可以尝试[强制刷新](https://threadreaderapp.com/thread/2045238887065530533.html#)
