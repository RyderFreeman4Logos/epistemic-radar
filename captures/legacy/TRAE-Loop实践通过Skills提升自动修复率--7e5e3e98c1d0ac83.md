# Summary

本文介绍如何利用Skills提升TRAE Loop的自动修复率。实践显示，引入Skills后，32个业务Bug修复率从59%升至100%。缺乏上下文易致AI对话跑偏，Skills能有效沉淀开发者经验。通过Session-Learning机制自动总结任务并沉淀为全局Skills，结合按业务模块纵向划分的方法，可显著优化开发工作流，实现AI在低人工干预下的高效迭代与验证。


---

Title: TRAE Loop 实践：通过Skills提升 Loop 自动修复率

URL Source: https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye

Markdown Content:
# TRAE Loop 实践：通过Skills提升 Loop 自动修复率 - Feishu Docs

header-v2

ByteDance
TRAE Loop 实践：通过Skills提升 Loop 自动修复率

Last updated: Mar 26

Log In or Sign Up

*   [TRAE Loop 实践：通过Skills提升 Loop 自动修复率](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#Xdrzdwzz7oYecWx48fccd3s4n7c)
*   [WHY Context Matters](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#LxbpdyIlWo3ZTcx1LYfc0f9On2b)
*   [How](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#J4grdMOMLoyuQdxThoWcGbjRnIb)
*   [现状](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#UpgbdUx4KoOCwRxJF7kcKQrTnPb)
*   [预期](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#SyDqdhA1dowpQVxVO1Jc74exnGg)
*   [Session-Learning Skill](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#OgfLdN389oDmdqxJECPcZcfnnOg)
*   [Case](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#HFKLdhvaDoxIowxhCa4c8KuonZg)
*   [Case 1](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#CIL7dYFipoNPnBxePEgcnDRRnKd)
*   [Case 2](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#U20GdW5NKojR4wxsAZIc4DtdnIg)
*   [Case 3](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#IxpwdYWLgowEh1x1xjdcWKKjnUh)
*   [Case 4](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#NYgJdThMFoPAzZxjondcQI3XnNe)
*   [Skills @ iCube-Mono](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#FPLodX2P5o55YNxuh4EcS6ZOnjf)
*   [1. 整体仓库架构](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#EmhvdYAg8oMvIjxjr1IcwNutnvb)
*   [2. 如何划分 Skills](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#N2RCdmRdIovVOQxIFAVcUEUlnpq)
*   [3. 纵向：根据业务模块产出 skills](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#PmbUdivoBoKRw3xB1yJcL1qZn6d)
*   [3.1 前端模块 Skills](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#C5QKdpkyEobTh2xOMlScQwQMnMf)
*   [3.2 AI Chat 模块](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#Xj10dQcyYoW4AqxFHhWcouJanMf)
*   [3.3 Design System](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#E0LVdP6TsoOiUxx8SBVchCXTnNd)
*   [3.4 Desktop 模块](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#VtB6dWJxOoSRCHxbnmOcAR8Bn6f)
*   [4. VSCode 模块 Skills](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#B5xqdaNY3ouM5qxBreGcysTznge)
*   [4.1 Platform 服务层](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#FsUpd4UleodxjixJdNqcixVan4e)
*   [4.2 Workbench Contrib](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#FtE8dKP7Zo27kpxxpxHc06HDnKc)
*   [4.3 Workbench Services](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#PCY2drPi5oTvrXxVu9PcG1T3nNh)
*   [5. 举个 🌰](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#Nru7d3xhvoehmvxfoPRcyg0qnHd)
*   [Skills 迭代](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#JiHjdafjtoaJhZxFcUOcQjiXnah)
*   [更多信息请关注TRAE企业版服务号👇](https://bytedance.larkoffice.com/wiki/XuRKwPQePiCAv7k6sQLcNnOynye#IgXLdDi9Wo3phmxQUFQcP3DJnce)

# TRAE Loop 实践：通过Skills提升 Loop 自动修复率​

Modified March 26

WHY Context Matters​

先看结论：​

​

✏️

目前 32 个业务 Bug ​

•

Use Skills，Loop 完成 32/32，100%​

•

Without Skills，Loop 完成 19/32，59%​

​

​

🍞

•

使用 Skills （业务 Context），在业务 Bug 场景可提升 Loop 修复率​

•

业务 Bug 可作为业务 Context 迭代的 Benchmark（越高的 Loop 修复率 说明 Context 越全）​

​

​

​

•

Loop 开发：在 RD 不介入下，Loop 根据 bug 描述直接 Loop 迭代完成问题修复​

•

Loop 验证：在 QA 不介入下，Loop 根据 bug 描述直接 Loop 迭代完成问题验证​

​

How​

现状​

假设 RD 的上下游已经完全准备好了，只需要 coding，那么 RD 日常最高频的工作流是如何的？​

​

0 results

Board

![Image 3](https://bytedance.larkoffice.com/space/api/file/f/cdp-whiteboard-EqGTwjka8h3czubIM95cITssnPh~noop/)

​

上面这个流程会带来几个问题：​

•

在多轮对话后，如果 RD 不能带来增量的上下文输入，那么基本上就是在原地打转，甚至直接跑偏​

•

在一些比较难以修复的问题上，非常依赖 RD 对项目的经验，而这部分经验 AI 当前习得成本很高​

如果遇到了上面问题中的其中一个，基本上你只能再开一轮对话，然后碰碰运气，祈祷这次 AI 能 work​

预期​

上面的流程可以变成这样的：​

​

0 results

Board

![Image 4](https://bytedance.larkoffice.com/space/api/file/f/cdp-whiteboard-LfEvwGTrFhSer8bXwqzc1Tljnlj~noop/)

​

Session-Learning Skill​

定义 Trae - iCube-Mono 项目自动总结 任务 Skill 沉淀至 全局 Skills 的 Skill​
