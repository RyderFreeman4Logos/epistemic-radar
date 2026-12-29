# Summary

文章对比了gpt-5.5、sonnet-5、opus-4.8和fable-5四款AI模型的成本、智能度和审美表现。核心原则是：交付质量优先，智能度>审美>成本。gpt-5.5适合批量机械工作；sonnet-5用于高消耗低难度任务；opus-4.8和fable-5面向需高审美的用户产出或复杂推理。建议根据任务类型灵活升级模型，避免使用Haiku，并提供了通过Codex CLI和Agent包装调用gp


---

排名数字越高越好。Cost 反映实际支付成本而非标价(OpenAI 额度非常宽松);Intelligence 指可以**无监督托付**的问题难度;Taste 涵盖 UI/UX、代码质量、API 设计和文案。

| model | cost | intelligence | taste |
|---|---|---|---|
| gpt-5.5 | 9 | 8 | 5 |
| sonnet-5 | 5 | 5 | 7 |
| opus-4.8 | 4 | 7 | 8 |
| fable-5 | 2 | 9 | 9 |

一句话概括:**gpt-5.5 是免费劳动力,sonnet-5 是跑腿的,opus-4.8 是有审美的熟手,fable-5 是留给硬仗的大脑。**

**这些是默认值,不是上限**。有常设授权可以直接升级:如果便宜模型的产出不达标,无需询问即可用更强的模型重跑或重做。看产出质量,不看价格标签——升级的成本远低于交付平庸的工作。- **Cost 只作平局裁决;对任何要交付的产出,优先级为
**intelligence > taste > cost**。 **批量/机械性工作**(规格明确的实现、数据分析、迁移、日志排查):gpt-5.5——实际上免费。**高令牌消耗但低难度的任务**(计算机使用/浏览器操作、代码库探索与分析、批量文件读取、grep 式调查):不要用 fable-5/opus-4.8**。代码库调查用`codex exec -s read-only`

(gpt-5.5)或 sonnet-5 子代理;计算机使用/浏览器自动化用 sonnet-5。**面向用户的产出**(UI、文案、API 设计)需要 taste ≥ 7:opus-4.8 或 fable-5。**计划/实现的审查**:fable-5 或 opus-4.8,可选加 gpt-5.5 作为独立的第三方视角。**最难的推理/架构决策**:fable-5。- **不使用 Haiku。

**gpt-5.5**只能通过 Codex CLI 访问——`codex exec`

/`codex review`

(`~/.codex/config.toml`

默认 gpt-5.5)。调查、数据分析等只读工作直接运行`codex exec -s read-only`

并给出自包含的 prompt。**Claude 模型**(sonnet-5、opus-4.8、fable-5)通过 Agent/Workflow 的`model`

参数指定。**在 Workflow/子代理中使用 gpt-5.5**(`model`

参数只接受 Claude 模型,需要包装):派生一个`model: 'sonnet', effort: 'low'`

的轻量包装代理,其 prompt 指示它写好自包含的 codex prompt、经 Bash 运行`codex exec`

、并返回原始输出。