Title: 如何使用 Gemma 4 和 Pi 运行本地编程智能体 | Patrick Loeber

URL Source: https://patloeber.com/gemma-4-pi-agent/

Published Time: 2026-04-27

Markdown Content:
# 如何使用 Gemma 4 和 Pi 运行本地编程智能体 | Patrick Loeber

[← 首页](https://patloeber.com/)

# 如何使用 Gemma 4 和 Pi 运行本地编程智能体

2026年4月27日 • 7 分钟阅读 • [#llm](https://patloeber.com/tags/llm)

![图片 1: pi-agent](https://github.com/user-attachments/assets/b9db418f-6633-4b46-a363-bf10a288928e)

我最近一直在尝试完全在本地运行编程智能体（coding agents）。我最终选定的方案是：

**LM Studio + Pi agent + Gemma 4 26B A4B (Q4_K_M)**

在 LM Studio 中运行 Gemma 4，并将其连接到 Pi 作为终端智能体。它的效果出奇地好，这篇博文将详细介绍如何搭建这一环境。

以下是我们将要涵盖的内容：

1.  安装 LM Studio
2.  下载 Gemma 4
3.  启动本地服务器
4.  配置上下文大小
5.  安装 Pi
6.  将 Pi 连接到你的本地模型
7.  添加技能（Skills）和扩展（Extensions）

## 1) 安装 LM Studio

[#](https://patloeber.com/gemma-4-pi-agent/#1-install-lm-studio)

你需要一些工具来在本地提供模型服务。我在这里使用的是 [LM Studio](https://lmstudio.ai/) —— 这是一个桌面应用程序，可以处理模型下载、量化，并提供一个本地的 OpenAI 兼容 API 服务器。你可以从 [lmstudio.ai](https://lmstudio.ai/) 下载（支持 macOS、Windows、Linux）。

如果你更喜欢以命令行（CLI）为主的工作流，[Ollama](https://ollama.com/) 和 [llama-server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)（llama.cpp 的一部分）也同样适用。这三者都提供 OpenAI 兼容的端点，所以 Pi 并不在乎你使用哪一个。

本指南的其余部分将使用 LM Studio，但 Pi 的配置适用于其中任何一个 —— 只需更换服务器配置即可。

## 2) 下载 Gemma 4

[#](https://patloeber.com/gemma-4-pi-agent/#2-download-gemma-4)

[Gemma 4](https://ai.google.dev/gemma/docs/core) 是 Google 最新的开源权重模型系列，基于 [Apache 2.0 许可证](https://ai.google.dev/gemma/apache_2)发布。与早期的 Gemma 版本相比，它在编程和智能体用例方面有了质的飞跃 —— 它现在支持原生函数调用、系统提示词以及思考模式，这使其成为本地编程智能体的绝佳选择。该系列包含四种尺寸：

| 模型尺寸 | 架构类型 | 上下文长度 |
| --- | --- | --- |
| Gemma 4 E2B | Dense (稠密) | 128K tokens |
| Gemma 4 E4B | Dense (稠密) | 128K tokens |
| Gemma 4 26B A4B | Mixture of Experts (MoE，混合专家) | 256K tokens |
| Gemma 4 31B | Dense (稠密) | 256K tokens |

**我的建议：选择 26B A4B。** 这是一个混合专家（MoE）模型，这意味着它总共有 26B 个参数，但每个 token 仅激活 4B。在实践中，你可以获得大模型的质量，同时拥有接近小模型的推理速度。它支持文本、图像理解、函数调用和思考模式 —— 这正是编程智能体所需要的。

话虽如此，E4B 以其尺寸而言，能力也惊人地强。如果你的 VRAM（显存）有限，值得一试 —— 但它确实需要更多的引导和更具体的提示词才能获得好的效果。

要下载它，请打开 LM Studio，搜索 `gemma-4-26b-a4b`，并下载量化后的 GGUF 版本（例如 Q4_K_M）。根据你可用的显存选择量化等级：

| 量化等级 | 下载大小 | 质量 |
| --- | --- | --- |
| Q4_K_M | 18 GB | 良好的平衡 |
| Q6_K | 24 GB | 更高质量 |
| Q8_0 | 28 GB | 接近原始 |

![图片 2: gemma4](https://github.com/user-attachments/assets/2e0495a4-8568-42a5-88ad-2f1ded8ea774)

> **注意：** 尽管模型每个 token 仅激活 4B 参数，但所有 26B 参数必须加载到内存中以实现快速路由。这就是为什么显存要求更接近稠密的 26B 模型。

如果你使用的是 Mac，还可以查看 Gemma 4 的 MLX 版本。MLX 是专为 Apple 芯片原生优化的，在 M 系列芯片上可能比 GGUF 格式更快。

## 3) 在 LM Studio 中启动服务器

[#](https://patloeber.com/gemma-4-pi-agent/#3-start-the-server-in-lm-studio)

模型下载完成后：

1.  转到 LM Studio 中的 **Developer**（开发者）选项卡
2.  选择你下载的 Gemma 4 模型
3.  点击 **Start Server**（启动服务器）

![图片 3: server1](https://github.com/user-attachments/assets/b61974b1-5e03-4229-8060-70407b651a81)

服务器默认运行在 `http://localhost:1234`，并提供 OpenAI 兼容的 API。

你可以验证它是否正在运行：

```bash
curl http://localhost:1234/v1/models
```

## 4) 配置上下文大小和 GPU 卸载

[#](https://patloeber.com/gemma-4-pi-agent/#4-configure-context-size-and-gpu-offload)

在开始工作之前，请检查“开发者”选项卡中 **Model Settings**（模型设置）下的上下文大小和 GPU 卸载（GPU offload）设置。

上下文大小直接影响显存占用。该模型支持高达 256K tokens，但你可能在编程任务中并不需要这么多。上下文越多 = 在基础模型权重之外需要更多的显存。

| 用例 | 上下文大小 | 额外显存 (约计) |
| --- | --- | --- |
| 小幅修改，单个文件 | 16K | ~1 GB |
| 标准编程会话 | 64K | ~4 GB |
| 多文件重构 | 128K | ~8 GB |
| 全库上下文 | 256K | ~16 GB |

如果显存允许，我建议选择 **128K**。编程智能体往往会在会话中积累大量上下文 —— 文件内容、工具输出、对话历史 —— 在任务中途耗尽上下文是非常烦人的。

Pi 内置了会话管理功能来提供帮助。`/compact` 会总结旧消息以释放上下文空间。`/new` 开启新会话。`/tree` 让你导航会话历史并跳转回之前的任何节点。`/fork` 从过去的消息创建一个新会话，这在你想朝不同方向尝试而又不丢失历史记录时非常有用。

还要检查 **GPU Offload** 设置。这控制有多少层加载到 GPU 上，有多少留在系统内存中。GPU 上的层越多 = 推理越快，但需要更多显存。如果你的 GPU 容纳不下整个模型，LM Studio 会将其拆分到 GPU 和 CPU 之间运行 —— 它仍然可以工作，只是 CPU 处理的部分会慢一些。我将其保持在最大值（26B A4B 为 30 层）。

如果你遇到显存不足的问题，请先调低上下文大小。

![图片 4: server2](https://github.com/user-attachments/assets/e96ce539-4c44-4500-8fad-ffb68dd2364d)

## 5) 安装 Pi

[#](https://patloeber.com/gemma-4-pi-agent/#5-install-pi)

[Pi](https://pi.dev/) 是由 [Mario Zechner](https://github.com/badlogic) 开发的一个极简终端编程框架。其核心非常精简 —— 模型仅获得四个工具（`read`、`write`、`edit`、`bash`），仅此而已。

你可以通过扩展、技能、提示词模板和主题来定制它。它的 token 效率很高，系统提示词也很小，所以你可以进行实际的上下文工程（context engineering）。当你运行本地模型时，这一点非常重要。

```bash
npm install -g @mariozechner/pi-coding-agent
```

## 6) 在 Pi 中配置本地模型

[#](https://patloeber.com/gemma-4-pi-agent/#6-configure-the-local-model-in-pi)

创建（或编辑）文件 `~/.pi/agent/models.json`，将 Pi 指向你的本地 LM Studio 服务器：

```json
{
  "providers": {
    "lmstudio": {
      "baseUrl": "http://localhost:1234/v1",
      "api": "openai-completions",
      "apiKey": "lm-studio",
      "models": [
        {
          "id": "google/gemma-4-26b-a4b",
          "input": [
            "text",
            "image"
          ]
        }
      ]
    }
  }
}
```

> **注意：** 将模型 `id` 设置为与 LM Studio 服务器选项卡中显示的精确模型名称一致。

然后启动 Pi 并选择你的本地模型：

```bash
pi
# 使用 /model 切换到你的本地 LM Studio 模型
```

就这样。你现在拥有了一个完全在自己机器上运行的本地编程智能体。

![图片 5: pi-start](https://github.com/user-attachments/assets/be9cb5b6-e745-45f7-8e8c-415b9ed4015e)

## 7) 技能（Skills）

[#](https://patloeber.com/gemma-4-pi-agent/#7-skills)

技能是按需提供的能力包，用于扩展 Pi 的功能。它们遵循 [Agent Skills 标准](https://agentskills.io/)，本质上只是带有指令的 Markdown 文件。

通过 git 安装社区技能：

```bash
# 用户级别（在所有项目中可用）
git clone https://github.com/badlogic/pi-skills ~/.pi/agent/skills/pi-skills

# 或者项目级别
git clone https://github.com/badlogic/pi-skills .pi/skills/pi-skills
```

一些我觉得有用的技能：

*   [liteparse](https://github.com/run-llama/llamaparse-agent-skills/blob/main/skills/liteparse/SKILL.md)：快速本地文档解析（PDF、DOCX、PPTX 等）。对 Gemma 特别有用，因为 Gemma 只能理解图像 —— liteparse 将文档转换为模型实际可以处理的格式。
*   [frontend-slides](https://github.com/zarazhangrui/frontend-slides)：使用 HTML 创建演示文稿幻灯片。
*   [pi-skills](https://github.com/badlogic/pi-skills)：pi-coding-agent 的技能集合。
*   [grill-me](https://github.com/mattpocock/skills/blob/main/grill-me/SKILL.md)：通过“拷问”来构思和迭代想法。
*   [gemini-skills](https://github.com/google-gemini/gemini-skills)：针对 Gemini API、SDK 和模型交互的技能。

在会话期间通过 `/skill:name` 调用技能，或者让智能体自动发现并使用它们。

## 8) 扩展（Extensions）

[#](https://patloeber.com/gemma-4-pi-agent/#8-extensions)

扩展是 TypeScript 模块，功能更深一层 —— 包括自定义工具、命令、UI 组件、权限门控，甚至是子智能体（sub-agents）。

有一点需要注意：**Pi 默认以“尽情狂奔”（YOLO）模式运行。** 它会不经询问直接执行 bash 命令。这很快，但也可能有风险，特别是对于可能会幻觉出破坏性命令的本地模型。[permission-gate](https://github.com/badlogic/pi-mono/blob/HEAD/packages/coding-agent/examples/extensions/permission-gate.ts) 扩展会有所帮助 —— 它会在运行潜在危险命令之前提示你确认。不过它不是一个完整的安全沙箱。如果你想要更强大的功能，可以查看 [cco](https://github.com/nikvdp/cco)（在容器中运行命令）或 [sandbox 扩展](https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent/examples/extensions/sandbox)。

```bash
# 使用 --extension 标志加载扩展
pi --extension examples/extensions/permission-gate.ts

# 或者将其复制到扩展目录以便自动发现
cp permission-gate.ts ~/.pi/agent/extensions/
```

这就是全部设置。一旦一切就绪，你会发现这是一个能力出众的工作流 —— 而且知道一切都在你自己的硬件上运行，感觉很棒。本地构建愉快！

## 资源

[#](https://patloeber.com/gemma-4-pi-agent/#resources)

*   [Gemma 4 文档](https://ai.google.dev/gemma/docs/core)
*   [Gemma 4 模型卡](https://ai.google.dev/gemma/docs/core/model_card_4)
*   [Gemma 4 视觉指南](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-gemma-4)
*   [LM Studio](https://lmstudio.ai/)
*   [Pi 编程智能体](https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent)
*   [Pi 技能文档](https://github.com/badlogic/pi-mono/blob/HEAD/packages/coding-agent/docs/skills.md)
*   [Pi 扩展文档](https://github.com/badlogic/pi-mono/blob/HEAD/packages/coding-agent/docs/extensions.md)

## 致谢

[#](https://patloeber.com/gemma-4-pi-agent/#acknowledgements)

感谢我的同事 [Ian](https://x.com/IanBallantyne)，他帮我找到了这个绝佳的配置。他还制作了一个类似的[视频指南](https://x.com/googlegemma/status/2047406475631624285)，展示了如何通过 LM Studio 和 OpenCode 设置 Gemma 4。

*   [2025 年度回顾 →](https://patloeber.com/2025-review/)

版权所有 © 2025 Patrick Loeber

[X](https://x.com/patloeber) • [YouTube](https://youtube.com/@patloeber) • [GitHub](https://github.com/patrickloeber) • [LinkedIn](https://www.linkedin.com/in/patrick-l%C3%B6ber-403022137)

[RSS](https://patloeber.com/rss.xml) • [隐私政策](https://patloeber.com/privacy-policy) • [印鉴](https://patloeber.com/imprint)
