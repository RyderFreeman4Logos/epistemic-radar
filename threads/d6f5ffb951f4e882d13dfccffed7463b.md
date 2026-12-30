# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2071611538604183800?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2071611521772515380`
- URL: https://x.com/mylifcc/status/2071611521772515380

新论文推荐 | Distilling Feedback into Memory-as-a-Tool (arXiv:2601.05960)
作者：Víctor Gallego（Komorebi AI Technologies）
这篇已被ICLR 2026记忆与Agent Workshop接收的工作，提出一个优雅框架：把LLM的临时反馈“蒸馏”成持久可复用的记忆文件，通过工具调用实现持续学习，同时把高昂的测试时推理成本大幅摊销！

![image](https://pbs.twimg.com/media/HL_W4VRaAAAO0I2.jpg?name=orig)

---

### T2 @mylifcc (lifcc)

- ID: `2071611524653928882`
- URL: https://x.com/mylifcc/status/2071611524653928882

核心痛点：当前LLM“思考”太贵、太健忘
主流System 2方法（self-critique、CoT、搜索等）靠增加测试时计算提升质量，但： • 每次新问题都要重复推理相同洞见 • 改进是临时的，上下文窗口关闭就“遗忘” • 微调虽能持久化，但成本高、难以快速适应新rubric或用户偏好
问题本质：如何让LLM一次吸取教训，就永久受益？

---

### T3 @mylifcc (lifcc)

- ID: `2071611527132840327`
- URL: https://x.com/mylifcc/status/2071611527132840327

核心方案：Memory-as-a-Tool
不是简单存聊天记录，而是把反馈（critiques）抽象蒸馏成通用指导原则（guidelines），存入文件式记忆库。
LLM作为agent，通过工具主动管理记忆： • 列出记忆文件 • 读取相关原则 • 写入/编辑新规则
记忆像一本“经验手册”，而非原始日志。下次任务自动检索并应用，实现一次蒸馏，终身复用。

---

### T4 @mylifcc (lifcc)

- ID: `2071611529477447726`
- URL: https://x.com/mylifcc/status/2071611529477447726

真实工作示例（论文demo简化版）
任务1：写关于编程的俳句 反馈：缺乏感官细节 → LLM蒸馏规则 → 写入 writing_tips.txt：“Focus on concrete sensory details（关注具体感官细节）”
新任务：写关于调试的俳句 → 先检索记忆 → 应用规则 → 输出明显更优（出现“红眼、绿勾”等感官元素）
昂贵的多轮critique只在前几次发生，后续几乎零额外成本！

---

### T5 @mylifcc (lifcc)

- ID: `2071611531805274384`
- URL: https://x.com/mylifcc/status/2071611531805274384

新基准：Rubric Feedback Bench（作者提出）
• 42个场景，覆盖5大类别（创意写作、伦理推理、分析任务等） • 多维度rubric：带权重 + 具体行为描述 • 支持任意LLM作为自动judge评分
特别适合测试Agent在复杂、开放式、需要长期遵循标准的任务上的持续改进能力。

---

### T6 @mylifcc (lifcc)

- ID: `2071611534099505240`
- URL: https://x.com/mylifcc/status/2071611534099505240

实验结果（Claude Sonnet 4.5 / GPT-5.1 / Gemini 3 Pro）
• 连续学习（H=3相关任务）：Memory方法学习曲线陡峭，2-3轮后性能快速追平/超过持续self-critique • 长时程混合任务（H=12）：平均分 0.78±0.10 vs 基线 0.52±0.25，方差更低 • 成本-性能权衡：学习后性能媲美精炼流程，但推理成本接近zero-shot！实现优异Pareto前沿

---

### T7 @mylifcc (lifcc)

- ID: `2071611536314081729`
- URL: https://x.com/mylifcc/status/2071611536314081729

优势、意义与局限
优势： • 成本真正摊销（高成本→持久低成本） • 无需参数微调，适应新rubric极快 • 记忆文件透明、可人工检查/编辑 • 跨任务知识自然迁移
意义：为Agentic AI的“终身学习”提供轻量、实用、可解释的路径，桥接了inference-time scaling与memory-augmented agents。
局限：文件名检索在大规模时效率可能下降；LLM抽象质量直接影响效果；未来需探索层级记忆、智能遗忘机制。

---

### T8 @mylifcc (lifcc)

- ID: `2071611538604183800`
- URL: https://x.com/mylifcc/status/2071611538604183800

arXiv链接：https://arxiv.org/abs/2601.05960 代码开源：https://github.com/vicgalle/feedback-memory-as-a-tool 数据集：https://huggingface.co/datasets/vicgalle/rubric-feedback-bench
