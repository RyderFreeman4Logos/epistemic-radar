# Summary

开发者分享与AI Agent交互的高效工作流：先让Agent输出编码计划并反复确认，生成任务列表后再编程。另一位开发者展示自研的三件套工作流：autoissue自动拆解需求为GitHub Issue；autodev按优先级自动开发、提交PR并迭代修复；reviewPro多维度自动代码审查。该自动化流程单晚可处理30余个Issue，消耗超140亿Token，极大提升开发效率，成为难以回退的AI协作习

Source: https://x.com/fengxia17063046/status/2066139681075458348?s=12


---

### @huangyun_122 (黄赟)

有什么与 AI Agent 交互的习惯，你一旦开始后就再也回不去的？

我先来一个 —— 先让 Agent 把 coding plan 写出来，反复确认后，汇总一个 task 列表，最后再编程，同时把 task 标记已完成

---

### @fengxia17063046 (OwlWorks)

我现在主要用自己写的 3 个 skills
1、autoissue——将所有任务按照背景、目标、风险、测试计划、验收标准
将需求拆解成多个 issue 提交到 github
2、autodev——检索所有 issue 排出优先级，按照优先级进行开发从 main 上开出新分支开发，开发完成提交 PR，自动调用 review Pro ，如果通过合并进 main，自动处理下一个 issue。否则对 reciw 出的问题修复，并自我迭代，
3、reviewPro——针对 PR 从代码质量等各个维度进行 review。
以上工作流我最多晚上处理了 30 多个 issue，消耗了 14 亿多的 token
