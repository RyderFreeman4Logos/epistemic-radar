# Summary

本文探讨AI编码代理虽能快速完成任务，但团队面临的核心瓶颈已从代码生成转向验证与信任。文章指出，测试、审查机制决定能否安全发布；团队角色边界模糊，工程师需从手写代码转向管理代理；清晰表达与规划能力更重要。同时涵盖LLM生产部署中的成本与延迟权衡、上下文图谱的治理难题，以及一个因时区未归一化导致特征失效的教训。

Source: https://mlopscommunity.substack.com/p/your-agent-works-can-you-prove-it


---

Title: Your Agent Works. Can You Prove It?

URL Source: https://mlopscommunity.substack.com/p/your-agent-works-can-you-prove-it

Published Time: 2026-04-16T15:58:11+00:00

Markdown Content:
**HOT TAKE**

“I need to understand the code” is the new bottleneck.

What matters more: Shipping or Knowing?

**[SHIPPING](https://go.mlops.community/NL_HT1_Apr16_Sub)** or **[KNOWING](https://go.mlops.community/NL_HT1_Apr16_Sub)**

**LAST WEEK’S TAKE**

“We upgraded the model and nothing changed” has played out enough times that interface wins comfortably.

[![Image 1](https://substackcdn.com/image/fetch/$s_!dSZQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff9e0833d-d123-4518-ada7-0e7bf131f7ba_1044x438.png)](https://substackcdn.com/image/fetch/$s_!dSZQ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff9e0833d-d123-4518-ada7-0e7bf131f7ba_1044x438.png)

**PRESENTED BY CLERIC AI**

[![Image 2](https://substackcdn.com/image/fetch/$s_!pJEz!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3cec440a-44d3-45c5-a5f9-5da9bc7948a7_602x399.png)](https://substackcdn.com/image/fetch/$s_!pJEz!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3cec440a-44d3-45c5-a5f9-5da9bc7948a7_602x399.png)

Some of the best conversations happen between sessions.

**Cleric AI** is bringing those conversations to the table instead - a small dinner for engineering leaders at José Andrés’ renowned restaurant, [Zaytinya](https://maps.app.goo.gl/gBH5iGPJQCRfzY4x6), on Tuesday, April 21.

A chance to compare notes on how AI is changing the way teams build and ship software, with people running systems in production.

Small group, limited seats.

**[Request an invite](https://go.mlops.community/NL_Ad1_Image_Apr16_Sub)**

**HIDDEN GEMS**

**[Autonomously completing 66 engineering tickets via agents](https://go.mlops.community/NL_Gem1_Apr16_Sub)** using structured workflows, task decomposition, and iterative feedback for real-world software development.

**[A standardized method for scaling autonomous agents](https://go.mlops.community/NL_Gem2_Apr16_Sub)** using OpenClaw architecture to demonstrate separating high-level logic to ensure scalable, reproducible task execution.

**[LLM workflows orchestrated with tmux panes,](https://go.mlops.community/NL_Gem3_Apr16_Sub)** enabling parallel tool use, inspection, and control with transparent, reproducible, debuggable execution.

**[Detecting humans vs machines in call audio within milliseconds](https://go.mlops.community/NL_Gem4_Apr16_Sub)** to route calls efficiently, balancing latency, accuracy, and scale at high volume.

**💡Job of the week**

**[Senior Machine Learning Platform Engineer](https://go.mlops.community/NL_Job1_Apr16_Sub) // Zip Co Limited (US Remote)**

Senior ML platform role focused on building and scaling production systems across Databricks and Spark. Covers full lifecycle from feature pipelines to model serving, with emphasis on reliability, observability, and distributed data performance in production environments.

**Responsibilities**

*   Build batch and streaming feature pipelines using PySpark and Spark SQL

*   Design and operate offline and online feature store patterns

*   Define MLflow registry standards and model promotion workflows

*   Deploy, monitor, and scale model serving endpoints on Databricks

**Requirements**

*   Strong PySpark and Spark SQL experience with distributed data systems

*   Hands-on MLflow, feature stores, and production model serving experience

*   Experience implementing CI/CD pipelines for ML workflows in production

*   Experience with Databricks, Delta Lake, and Azure-based data platforms

Find more roles on our new **[jobs board](https://go.mlops.community/NL_Jobs_Board)** - and if you want to post a role, get in touch.

**MLOPS COMMUNITY**

AI coding agents can finish a task before you’ve finished framing it, but that speed hides a harder problem: how much of the work can you trust, verify, or even understand? This discussion looks past the demo magic and into the practical bottlenecks teams are hitting as agents move from autocomplete to semi-autonomous collaborators.

*   Validation is the real constraint. Agents can generate code fast, but tests, checks, and review harnesses still decide what is safe to ship.

*   Team structure is starting to shift. Product, engineering, and design roles are bleeding into each other as more people can inspect code, propose changes, and unblock themselves.

*   The skill gap is changing shape. Clear articulation, planning, and delegation matter more when engineers are effectively managing agents instead of writing every step by hand.

The hard part is no longer getting code written but knowing what to trust, what to verify, and where humans still need to hold the line.

**[Video](https://go.mlops.community/NL_Pod1_G_Apr16_Sub) || [Spotify](https://go.mlops.community/NL_Pod1_S_Apr16_Sub) || [Apple](https://go.mlops.community/NL_Pod1_A_Apr16_Sub)**

Cut latency 70% or burn cash on idle GPUs - running LLMs in production is a constant trade-off. This breakdown shows what it takes to move from demos to real systems, where cost, throughput, and architecture decisions matter more than model choice.

*   Cost isn’t fixed - it’s shaped by architecture. Bigger GPUs can be cheaper overall if higher throughput reduces total runtime.

*   Cold starts and scaling are the hidden bottlenecks. Preloading models, faster storage, and scheduled or dynamic scaling cut minutes off spin-up times.

*   Optimization compounds. Techniques like TensorRT, batching, and KV cache usage unlock major gains without changing models.

The real advantage comes from tuning the system around your workload, not chasing the next model release.

**[Video](https://go.mlops.community/NL_Pod2_G_Apr16_Sub) || [Spotify](https://go.mlops.community/NL_Pod2_S_Apr16_Sub) || [Apple](https://go.mlops.community/NL_Pod2_A_Apr16_Sub)**

If context graphs are meant to become the memory layer for agents and organizations, the hard part is not drawing nodes and edges. It is capturing why a decision happened, who approved it, what constraints shaped it, and whether it later proved right. This piece argues that context graphs only become useful when they can survive real company messiness like review workflows, legal sensitivity, local jargon, and scale.

*   Decision traces need governance. If humans do not review, correct, and approve them, the graph risks becoming a polished record of bad reasoning.

*   Reasons need dual encoding. Short natural-language explanations plus structured tags give humans something readable and agents something stable to reason over.

*   The data layer has to handle reality. Time-aware context, multimodal artifacts, integrations, retention rules, and fast writes are all part of making this work outside a demo.

The real blocker is not the graph itself but whether an organization can turn judgment into something structured, reviewable, and worth trusting later.

**[Read the blog](https://go.mlops.community/NL_Blog1_Apr16_Sub)**

**IN PERSON EVENTS**

*   **[Amsterdam](https://go.mlops.community/NL_IPERT1_Apr16_Sub)** - April 21

*   **[Boston](https://go.mlops.community/NL_IPERT2_Apr16_Sub)** - April 27

*   **[San Francisco](https://go.mlops.community/NL_IPERT3_Apr16_Sub)** - May 15

**MEME OF THE WEEK**

[![Image 3](https://substackcdn.com/image/fetch/$s_!5rDl!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F991ea3e9-ff55-41a0-9a1c-d78300437517_422x585.png)](https://substackcdn.com/image/fetch/$s_!5rDl!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F991ea3e9-ff55-41a0-9a1c-d78300437517_422x585.png)

**ML CONFESSIONS**

I spent three weeks building what I was convinced was a breakthrough feature for our recommendation model. Pulled in user session duration, did some clever windowing, engineered a rolling average that captured engagement patterns nobody else had tried. Offline metrics jumped. I wrote up the results, put together slides, and booked time with the team lead to talk about promoting it to the next A/B test.

She looked at it for about ten minutes. Asked me what timezone the session timestamps were in. I said UTC. She pulled up the ingestion pipeline docs and showed me they were in the user’s local timezone, mixed across regions, with no normalization. My rolling averages were blending Tuesday morning in Tokyo with Monday evening in Chicago. The “signal” was just timezone noise creating artificial variance that happened to correlate with the label in the test set.

She was nice about it. That almost made it worse. I still think about it every time I touch a timestamp column.

Share your confession **[here](https://go.mlops.community/NL_MLC_Apr16_Sub).**

[Share](https://mlopscommunity.substack.com/p/your-agent-works-can-you-prove-it?utm_source=substack&utm_medium=email&utm_content=share&action=share)
