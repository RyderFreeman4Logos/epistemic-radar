标题：OpenClaw：构建、训练及与个人 AI 智能体共处的全方位指南

URL 来源：https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building

发布时间：2026-03-31T12:45:57+00:00

Markdown 内容：
_👋 嘿，我是 Lenny。每周，我都会回答读者关于构建产品、驱动增长和加速职业发展的问题。更多内容请访问：[Lenny’s Podcast](https://www.lennysnewsletter.com/podcast) | [Lennybot](https://www.lennybot.com/) | [How I AI](https://www.youtube.com/@howiaipodcast) | 我最喜欢的 [AI/PM 课程](https://maven.com/lenny)、[公众演讲课程](https://ultraspeaking.com/lennyslist?via=lenny) 和 [面试准备副驾驶](https://www.benerez.com/copilot/lenny)_

_注：[成为 Insider 订阅者](https://www.lennysnewsletter.com/subscribe?plan=founding)，即可免费获得一整年的 Lovable, Manus, Replit, Gamma, n8n, Canva, ElevenLabs, Amp, Factory, Devin, Bolt, Wispr Flow, Linear, PostHog, Framer, Railway, Granola, Warp, Perplexity, Magic Patterns, Mobbin, ChatPRD 和 Stripe Atlas。[是的，这是认真的](https://www.lennysnewsletter.com/p/productpass)。_

> **“OpenClaw 可能是史上最重要的软件发布，可能没有之一。” —— 黄仁勋，英伟达（Nvidia）CEO**

Claire Vo 整理了一份关于入门和精通 OpenClaw 的权威分步指南。基于我们的 [播客节目](https://www.youtube.com/c/LennysPodcast)，本文涵盖了从首次安装到运行一整支 AI 智能体团队所需的一切，以及改变了她生活的具体用例。无论你是 OpenClaw 的新手还是已经在运行它，Claire 的指南都会让你更进一步。

_非常感谢 [Peter Steinberger](https://x.com/steipete?lang=en)、[Dave Morin](https://x.com/davemorin) 和 [Nat Eliason](https://x.com/nateliason) 审阅本文初稿。欲了解更多来自 Claire 的内容，请关注她的播客 [How I AI](https://www.youtube.com/@howiaipodcast) 和 [ChatPRD](https://www.chatprd.ai/)，并可以在 [X](https://x.com/clairevo) 和 [LinkedIn](https://www.linkedin.com/in/clairevo) 上找到她。_

[![图像 1](https://substackcdn.com/image/fetch/$s_!UV3b!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F828cd7bf-7e57-4cc3-bb72-2bcbbf5cac9e_2912x1940.png)](https://substackcdn.com/image/fetch/$s_!UV3b!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F828cd7bf-7e57-4cc3-bb72-2bcbbf5cac9e_2912x1940.png)

清晨 6 点，在我还没看手机之前，一个名为 Polly 的 AI 智能体已经阅读了我的邮件，检查了我的日历，并排好了我一天的日程。当我坐下来喝咖啡时，另一个智能体已经提醒了我丈夫学校的“校风日”（spirit day）。第三个 AI 已经完成了一封销售邮件的草稿，这封邮件将在潜在客户联系我们三分钟后发送到他们的收件箱。其中一个智能体甚至帮我起草了这一段（尽管剩下的部分是我亲手写就的）。

[![图像 2](https://substackcdn.com/image/fetch/$s_!a38x!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb8fd4dc5-83af-4a21-a7b3-830aad02efac_1456x1256.png)](https://substackcdn.com/image/fetch/$s_!a38x!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb8fd4dc5-83af-4a21-a7b3-830aad02efac_1456x1256.png)

三个月前，这些都还不存在。

如果你关注 AI 新闻，你可能听说过 [OpenClaw](https://openclaw.ai/)。有一段时间，X（原 Twitter）上似乎全是龙虾表情符号和关于它能做**一切**的激动人心的帖子：[运行你的业务](https://creatoreconomy.so/p/use-openclaw-to-build-a-business-that-runs-itself-nat-eliason)、[买车](https://aaronstuyvenberg.com/posts/clawd-bought-a-car)、[和它的朋友们](https://x.com/karpathy/status/2017296988589723767?s=20) 策划 AI 起义等等。你也可能看到过一些恐怖故事，比如它开始删除[该用户的整个 Gmail 收件箱](https://www.reddit.com/r/technology/comments/1rckxu7/meta_director_of_ai_safety_allows_ai_agent_to/)，或者[它彻底搞乱了我个人的日历](https://x.com/clairevo/status/2015555956005011866)。

你很感兴趣，但也有一点害怕。我也是。但是，一个能帮助打理我的生活和业务的专属个人助手的想法太吸引人了，我必须深入研究。我玩 OpenClaw 越多，就越确信它是个人使用的**最**强大的 AI 工具之一，也是这些工具未来发展方向的标志。

快进两个月，我现在全天候与我的 9 个（还在增加！）OpenClaw 智能体聊天，它们负责运营我的业务、编写代码、达成销售交易，并确保我能准时参加孩子们的篮球比赛。

[![图像 3](https://substackcdn.com/image/fetch/$s_!lK8_!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8d57c3b4-92ff-4c43-8e29-90ebb73fcbea_1456x1080.png)](https://substackcdn.com/image/fetch/$s_!lK8_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8d57c3b4-92ff-4c43-8e29-90ebb73fcbea_1456x1080.png)

我的 OpenClaw 智能体在 Telegram 中

OpenClaw 功能强大，但设置起来有点棘手。经过大量的反复试验，我终于搞清楚了如何让它工作——并让我的“Claws”为我工作。以下是你也可以做到的具体步骤：

OpenClaw 是一个开源的个人 AI 助手，它比我试过的任何其他工具都更强大、更自主、更有趣。为了告诉它需要做什么，你可以在你已经使用的平台（如 WhatsApp、Telegram、Slack 等）上轻松给它发消息。然后它可以控制你的电脑并像你一样处理任务，按照它自己的时间表工作——甚至是通宵工作。它始终在线，在本地运行，并且可以构建自己的新技能。教它一次，剩下的由它处理。

实际上，这意味着我可以给我的 OpenClaw 发一条短信，比如 **“让我们确保我们的网站始终拥有我们比竞争对手更好的最新理由。”** 它将使用网页搜索、我们的 GitHub 仓库和公开 API 来查找它需要的信息，并提交带有更新的 PR。每周，它都会根据新功能或市场新闻使用新数据刷新这些页面。

一条短信就变成了一个始终在线的智能体。但如何设置它非常重要，理解几个核心概念将为你节省数十小时的挫败感。

OpenClaw 的核心概念：

*   它运行一个接收消息的**本地网关（local gateway）**。可以将其视为一个通用的收件箱，可以接收来自任何**频道（channel）**（例如终端、Telegram、WhatsApp 等）的指令。

*   在网关背后是**智能体（agents）**，它们拥有自己的身份、工具和工作空间。

*   智能体基于一套预设的 **定时任务（cron jobs）** 和每 30 分钟检查一次的 **心跳（heartbeat）** 工作。

*   它可以利用（并自动安装！）**技能（skills）**、**API** 和 **CLI** 来与系统及外部世界交互。

*   它部署在你自己拥有的**机器**上，比如 Mac Mini 或你自己拥有并运营的云端 **VPS**。

我在这里详细写了 OpenClaw 的机制：[此处](https://x.com/clairevo/status/2017741569521271175)。[文档](https://docs.openclaw.ai/) 网站也非常有用，尤其是关于频道、智能体和工具的顶级页面：

[![图像 4](https://substackcdn.com/image/fetch/$s_!n-U1!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5790d73f-4f41-4a59-88d3-19bd0978924c_1456x1311.png)](https://substackcdn.com/image/fetch/$s_!n-U1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5790d73f-4f41-4a59-88d3-19bd0978924c_1456x1311.png)

但理论说够了。让我们开始设置你的“有感知虚拟龙虾”吧。

关于在哪里安装 OpenClaw，你有多种选择，但最重要的是，**不要安装在正在使用的办公或个人电脑上。这非常危险。** 从技术上讲，OpenClaw 可以访问其运行电脑上的所有文件，无论你多么小心，你都不想冒着被删除一切，或将个人文件通过电子邮件发送给不怀好心的人的风险。

OpenClaw 团队在安全性加固方面做得很好，但最好还是从一个隔离的盒子开始。

你有三个安装 OpenClaw 的安全选项：

1.   **注册托管版本的 OpenClaw。** 每周都有新的初创公司出现，让这一切变得简单。一些较受欢迎的选择包括 [StartClaw](https://startclaw.com/)、[MyClaw](https://myclaw.ai/)、[SimpleClaw](https://www.simpleclaw.com/)、[UniClaw](https://uniclaw.ai/) 以及 Every 的 [Plus One](https://every.to/plus-one)。我尝试了其中的几个，它们很出色，但我总是在某些地方卡住。这些产品会变得更好，我预计随着时间的推移，这将是大多数人体验 OpenClaw 的方式。

2.   **在虚拟专用服务器（VPS）中运行。** 这可能是最便宜的选择，但也是最复杂的。一些较受欢迎的选择包括 [Railway](https://railway.com/deploy/openclaw)、[Hostinger](https://www.hostinger.com/vps/docker/openclaw)、[DigitalOcean](https://www.digitalocean.com/community/tutorials/how-to-run-openclaw)、[Google Cloud](https://docs.openclaw.ai/install/gcp) 和 [Render](https://docs.openclaw.ai/install/render)。我没有尝试走这条路，但许多技术人员更喜欢它，因为它快速、强大且不需要新硬件。

3.   **使用笔记本电脑或（没错）Mac Mini。** 我开始使用的是一台旧的 MacBook Air，最后搬到了一堆 Mac Mini 上。

[![图像 5](https://substackcdn.com/image/fetch/$s_!yRld!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa0559ea-fa46-4254-b942-3067a9c1d538_1116x1234.png)](https://substackcdn.com/image/fetch/$s_!yRld!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa0559ea-fa46-4254-b942-3067a9c1d538_1116x1234.png)

你实际上不一定要在 [Mac Mini](https://www.apple.com/mac-mini/) 上运行它——你可以使用任何电脑，甚至是旧笔记本电脑——但 Mac Mini 简单、强大且紧凑。而且它已经变成了一种迷因（meme）。这个选项前期成本最高，也最耗时，但也最有趣、最有教育意义且最可爱！

如果你能负担得起，我建议试试这个。（我买的是最低配型号：M4, 16GB, 256GB，大约 600 美元。）记得在初始设置时找个键盘、鼠标和显示器。用你手头有的任何东西就行；一旦一切运行起来，你就不再需要它们了。

好了，你的机器已经启动了。在安装 Claw 之前，这里有几件能让设置更轻松的小事（大约需要 10 分钟）：

1.   在你将使用的电脑上设置一个新的管理员账户和密码。

2.   为你的智能体[注册一个 Gmail 地址](https://accounts.google.com/signin)（稍后，你可以给它你日历的“只读”权限）。

3.   确保安装了 [Chrome](https://www.google.com/chrome/)，这是 OpenClaw 首选的浏览器。

打开终端（_Command ⌘ + 空格，输入 “Terminal”，回车_），然后运行：

> **curl -fsSL https://openclaw.ai/install.sh | bash**

这将安装你所需的一切，并带你进入引导流程。如果你卡住了，可以安装 [Claude Code](https://code.claude.com/) 和/或 [Codex](https://developers.openai.com/codex/cli) 并寻求帮助！

安装完成后，OpenClaw 将引导你逐步完成入职流程。第一步是确认安全警告。请仔细阅读！

[![图像 6](https://substackcdn.com/image/fetch/$s_!Zm-W!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F12b699ed-042c-4c23-a4a5-8a95a9e60483_1456x1612.png)](https://substackcdn.com/image/fetch/$s_!Zm-W!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F12b699ed-042c-4c23-a4a5-8a95a9e60483_1456x1612.png)

如果你已经准备好开始冒险，可以继续引导流程。以下是我对关键步骤的专业建议：

如果你不熟悉在终端中工作，引导过程可能会有点令人困惑。使用箭头键上下左右移动，空格键选择，回车键提交。

我推荐使用 Claude Opus 4.6 或 Codex 5.4（或你在阅读本文时最强大的模型）。

使用付费模型（如 Opus 或 Codex）有两种选择：

**1. 使用现有的订阅**，通过登录你的 Claude 或 ChatGPT 账户。

_注_：有传言称 Anthropic 正在封锁将 Claude 账户重复用于 OpenClaw 的人。在 OpenClaw 中使用任何第三方账户时，请查阅服务条款并自行权衡风险。

**2. 使用 API 密钥**，你可以通过在 [Claude](https://platform.claude.com/) 或 [OpenAI](https://platform.openai.com/) 设置开发者账户来获取。这是推荐的路径，也是我所使用的。

[![图像 7](https://substackcdn.com/image/fetch/$s_!Mp_g!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbb3de89a-ecb4-455a-af34-5d88ed4d2f68_1456x480.png)](https://substackcdn.com/image/fetch/$s_!Mp_g!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbb3de89a-ecb4-455a-af34-5d88ed4d2f68_1456x480.png)

最适合初学者的频道是 Telegram。下文会有更多介绍。

[![图像 8](https://substackcdn.com/image/fetch/$s_!h62X!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F93c235b4-7bd0-4c88-b72c-fd078feb5c11_1456x895.png)](https://substackcdn.com/image/fetch/$s_!h62X!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F93c235b4-7bd0-4c88-b72c-fd078feb5c11_1456x895.png)

这将让你的 Claw 能够访问互联网。你可以跳过这一步，稍后在需要时再设置。

[![图像 9](https://substackcdn.com/image/fetch/$s_!4cZD!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F44b7bba5-7b70-4bda-b8cf-b05974af82c4_1456x683.png)](https://substackcdn.com/image/fetch/$s_!4cZD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F44b7bba5-7b70-4bda-b8cf-b05974af82c4_1456x683.png)

我推荐安装用于访问 Gmail、Google 日历和文档的 **gog** 技能，以及 **summarize** 技能作为开始。

[![图像 10](https://substackcdn.com/image/fetch/$s_!M3EN!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe03f1d0f-a09d-4b8f-8459-3ad1a345c4a1_1456x1290.png)](https://substackcdn.com/image/fetch/$s_!M3EN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe03f1d0f-a09d-4b8f-8459-3ad1a345c4a1_1456x1290.png)

这些是有助于保持 OpenClaw 设置优化的有用工具。我开启了全部四个，但 **会话记忆（session memory）** 是最重要的。其他的在你想要调试或优化智能体时很有帮助。

[![图像 11](https://substackcdn.com/image/fetch/$s_!ZLtu!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd718987e-6a49-4bda-89c0-b8a3684c00f5_1456x685.png)](https://substackcdn.com/image/fetch/$s_!ZLtu!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd718987e-6a49-4bda-89c0-b8a3684c00f5_1456x685.png)

然后你的智能体就会在 TUI（终端用户界面）中“破壳而出”了。Hello, world!

[![图像 12](https://substackcdn.com/image/fetch/$s_!lIy_!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08f8f0f4-4d1b-400d-86b1-3da5748b50d5_1456x861.png)](https://substackcdn.com/image/fetch/$s_!lIy_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08f8f0f4-4d1b-400d-86b1-3da5748b50d5_1456x861.png)

你会想要一个比终端更好的聊天界面，所以拿起手机下载 [Telegram](https://telegram.org/)，这是一个即时通讯应用，也是连接 OpenClaw 最简单的方式。如果你询问 OpenClaw，它可以引导你完成[设置步骤](https://docs.openclaw.ai/channels/telegram)，包括给 @BotFather 发消息（没错，真的是这个名字）。

设置你的智能体是你该戴上管理帽的时候。就像员工一样，它不可能精通**一切**，所以请为你的 OpenClaw 考虑一个具体的职位。个人助理？社交媒体经理？工程实习生？从一个想法开始，稍后总可以添加更多。如果你不确定从哪里开始，就像我一样从个人助理开始吧。

这正是好玩的地方。一旦你的 OpenClaw “出生”了，它就会开始询问关于你和它自己的信息，以建立其定义和运行模式。

你应该确保分享以下内容：

1.   你的名字

2.   你的角色/工作

3.   生活中常见的行政挑战（日程安排、记住任务、与家人协调）

[![图像 13](https://substackcdn.com/image/fetch/$s_!2tqx!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd692c8e7-30d8-44b6-9f17-3e774bcb38b4_1456x907.png)](https://substackcdn.com/image/fetch/$s_!2tqx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd692c8e7-30d8-44b6-9f17-3e774bcb38b4_1456x907.png)

所有这些都会被智能体记录下来，并存储在你引导流程中设置的工作空间文件夹中（通常是 _**.openclaw/[agent\_name]-workspace**_），以 Markdown 文件形式保存。

这些文件构成了你智能体的身份和操作系统。每次 OpenClaw 启动时都会读取它们，为你的智能体提供做好工作所需的一切信息。查看这些文件很有趣；偶尔你可能需要进去手动编辑它们。

*   **AGENTS.md** —— OpenClaw 的核心指令集和记忆。

*   **SOUL.md** —— 你的智能体的性格、语气和明确的界限。

*   **IDENTITY.md** —— 你的智能体的名字、氛围和专属表情符号。

*   **TOOLS.md** —— 关于工具及其使用方式的说明。

*   **USER.md** —— 关于你（OpenClaw 的人类主人）的一切。

[![图像 14](https://substackcdn.com/image/fetch/$s_!rf-H!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6fd30a11-1092-4880-8b75-c8c588ee1e04_1456x850.png)](https://substackcdn.com/image/fetch/$s_!rf-H!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6fd30a11-1092-4880-8b75-c8c588ee1e04_1456x850.png)

一旦其身份和角色设定好，它就应该请你分配第一个任务了。是时候开始“Claw”了！

好了，你终于把这个机器人设置好了。你到底能用它做**什么**？

我现在用我的 OpenClaw 智能体做**很多**事情，但以下是一些容易开始的地方。只需复制并粘贴这些提示语，OpenClaw 就会处理剩下的事情。

> _每周五，给我和我丈夫发群组消息，确认孩子们周末活动的物流安排。如果有冲突，请确认谁去接哪个孩子，以及我们需要对午餐或晚餐计划做出的任何调整。要求我们明确确认计划，并更新我们的共享家庭日历。_

[![图像 15](https://substackcdn.com/image/fetch/$s_!KUDd!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F30a44790-cb24-4cf8-bab5-71e97eaac8bb_866x1214.png)](https://substackcdn.com/image/fetch/$s_!KUDd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F30a44790-cb24-4cf8-bab5-71e97eaac8bb_866x1214.png)

> _每天早上，搜索关于产品管理的 Reddit 热门话题（r/funny, r/technology）。使用 [MemeLord API](https://www.memelord.com/docs) 生成一个图像迷因和一个视频迷因，发送给我确认，然后发布到 TikTok。_

[![图像 16](https://substackcdn.com/image/fetch/$s_!wEIV!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8832b2ec-5cf1-484b-b66d-a72a376c5db0_1600x1419.png)](https://substackcdn.com/image/fetch/$s_!wEIV!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8832b2ec-5cf1-484b-b66d-a72a376c5db0_1600x1419.png)

> _每天早上，查看过去 24 小时的注册情况。找出所有使用公司邮箱注册的用户，并根据我们的理想客户画像将其归类为高价值潜在客户。对于员工人数少于 1,000 人的公司，根据 SALES\_PLAYBOOK.md 发送一封简单的问候邮件。对于员工人数超过 1,000 人的公司，使用 Exa People API 丰富其个人资料，并在发送前向我确认。_

[![图像 17](https://substackcdn.com/image/fetch/$s_!5gzx!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4c80d510-1519-48be-a6a0-a5bfc6a68b73_978x932.png)](https://substackcdn.com/image/fetch/$s_!5gzx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4c80d510-1519-48be-a6a0-a5bfc6a68b73_978x932.png)

> _检查我所有的日历，看看未来 30 分钟内是否有任何会议开始。如果即将有会议开始，请通过 Telegram 发送给我一份会前简报。简报内容包括会议标题和时间、出席人员、如果日历事件描述中有议程也请包含，以及基于最近的邮件往来或与此人/公司的会议记录得出的我们上次互动的情况。_

[![图像 18](https://substackcdn.com/image/fetch/$s_!ue5f!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc99af76b-50b6-43f2-86b0-821a057654a2_708x986.png)](https://substackcdn.com/image/fetch/$s_!ue5f!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc99af76b-50b6-43f2-86b0-821a057654a2_708x986.png)

> _每周五晚上，查看我们已解决的支持工单。如果本周有任何问题被询问超过 3 次：(1) 将其标记为文档/常见问题解答（FAQ）候选，(2) 创建一个 Linear 任务并分配给 @agent，要求在 /docs 中添加一个涵盖该答案的文档页面，(3) 在任务描述中包含你一直给出的标准答案作为起点。_

[![图像 19](https://substackcdn.com/image/fetch/$s_!u5P0!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F933989bc-7cf9-4a39-84a7-7efc70c76878_950x1154.png)](https://substackcdn.com/image/fetch/$s_!u5P0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F933989bc-7cf9-4a39-84a7-7efc70c76878_950x1154.png)

> _我有一个项目将在 <日期> 发布。请保留一份待办事项清单，记录我告诉你的为了成功发布所需做的所有事情，并将计划分解为我可以轻松完成的每日任务。在周末，为我所取得的成就庆祝，并标记出我遗漏的地方。确保我们尽一切可能使这个项目成功。_

[![图像 20](https://substackcdn.com/image/fetch/$s_!RD0u!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F19db3611-cd89-4c32-b8f3-dd63df6c67fd_836x1078.png)](https://substackcdn.com/image/fetch/$s_!RD0u!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F19db3611-cd89-4c32-b8f3-dd63df6c67fd_836x1078.png)

[![图像 21](https://substackcdn.com/image/fetch/$s_!Y17o!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2b4ffd69-d3c3-4d47-8cd0-be336ecce46b_1456x1392.png)](https://substackcdn.com/image/fetch/$s_!Y17o!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2b4ffd69-d3c3-4d47-8cd0-be336ecce46b_1456x1392.png)

我非常喜欢 OpenClaw 的灵活性；感觉它几乎能做**任何事**。但我发现，你不应该试图让一个智能体做**所有事**。

就像我一样，你可以在同一台机器上设置**多个 OpenClaw 智能体**。只需运行 **openclaw agents add _agent\_name_**，你就会再次进入入职流程以创建一个全新的智能体。这个智能体可以拥有完全独立的身份、工具集、定时任务和工作空间，这意味着你可以把它当作一个完全不同的员工。

多智能体设置是我使用 OpenClaw 时的突破点。我没有试图用一个机器人搞定所有事情，而是创建了一个完整的 OpenClaw 团队来负责我的工作和业务中的不同岗位。由于身份更加专注，机器人的表现更好，共事起来也更有趣。

你甚至可以**要求一个智能体催生另一个智能体**。尝试类似这样的说法：

> _嘿 Bob，我刚刚设置了营销实习生 Annie。把你工作空间里关于营销的所有灵魂（SOUL）、记忆和定时任务转移到她的工作空间，并从你这里擦除。_

你的“Claws”居然能进行大脑手术！

我现在在生活和工作中运行着一个完整的智能体团队。我觉得这和管理远程团队没多大区别，所以我能从我的“Claw”大军中获得很大的杠杆效应。以下是它们的运作方式：

1.   **个人助理 Polly**。

    *   访问权限：邮件、日历、Linear。

    *   帮助：日程安排、确保我不漏掉邮件、会议准备、临时项目。

    *   有用的定时任务：早间摘要、晚间总结、每小时邮件清理。

2.   **家庭管理员 Finn**

    *   访问权限：邮件、日历、学校和体育课表。

    *   帮助：家庭协调、孩子们的预约、家务（安排维修！）。

    *   有用的定时任务：下午物流检查（谁去接孩子？）、周末计划（我们如何赶上所有的生日派对和足球赛？）。

3.   **营销员 Max**

    *   访问权限：X API、Buffer API、Linear、营销网站。

    *   帮助：扫描社交媒体趋势、起草内容、建设我们的网站。

    *   有用的定时任务：每天 3 次在 X 上查询产品管理迷因、每周回顾博客内容以改写至 LinkedIn。

4.   **销售员 Sam**

    *   访问权限：Attio CRM、邮件、日历。

    *   帮助：筛选线索、向有希望的 PLG 注册用户发送外联信息、保持 CRM 整洁。

    *   有用的定时任务：早间 PLG 高价值注册清理、周末末期销售漏斗回顾。

5.   **客服机器人 Holly**

    *   访问权限：支持邮件、Intercom。

    *   帮助：回答基础支持问题、确保工单不被遗漏、清理 Intercom 工单。

    *   有用的定时任务：每小时检查发错收件箱的支持邮件。

6.   **课程运营员 Sage**

    *   访问权限：GitHub 课程仓库和知识库、与我的联合讲师的群聊。

    *   帮助：研究补充材料、管理我们的课程发布项目、提醒两位工程师做营销、建设我们的学生门户、研究注册学生。

    *   有用的定时任务：周一/周三提醒在 LinkedIn 上发布关于课程的内容。

7.   **《How I AI》制作人 Howie**

    *   访问权限：YouTube 工作室、邮件、Linear、Google 文档、Buffer。

    *   帮助：管理嘉宾渠道、准备嘉宾简报、构思缩略图/标题创意、确保我在社交媒体上保持发帖频率。

    *   有用的定时任务：周一播客发布检查和社交媒体草稿、早间录制准备简报。

8.   **开发人员 Kelly**

    *   访问权限：GitHub、Claude Code、Codex。

    *   帮助：小型开发任务和临时原型制作。

    *   有用的定时任务：每天早上在 Linear 中查找分配的任务，创建分支并开启 PR。

9.   **Q 教授**

    *   访问权限：网页搜索、孩子们的书籍和练习册。

    *   帮助：回答孩子们有趣的提问、快速编写一次性应用来教授数学和阅读概念。

    *   有用的定时任务：每天早上为我的每个孩子分享一个今日词汇和一个今日数学题。

如果没有集成，OpenClaw 感觉就像一个更复杂、更难安装的 Claude Code。但有了集成，奇迹就会发生。以下是一些我觉得非常有用的集成：

*   **使用 gog 进行邮件收发、安排日程和撰写文档**。gog 是一个用于集成 **Gmail、Google 日历和 Google 云端硬盘** 的 CLI 工具。你可以给你的 Claw 自己的邮箱地址，给它日历的读取权限，邮件的读取权限，或者如果你够勇敢——给它一切的写入权限。只需问 OpenClaw：“如何给你 Gmail 的只读权限？”，你就可以开始了。

*   **通过网页搜索研究并查找信息**。可以使用 Brave API（预装）或你首选的工具。我使用 Exa 搜索。你也可以使用 Perplexity 或 Firecrawl。

*   **给它 GitHub 权限以便进行编码**。你可以给它一个范围有限的个人访问令牌（Personal Access Token），OpenClaw 就会变成一个按需待命的开发人员。

*   **使用 Linear 分配任务**。我给我的智能体一个 Linear 令牌，这样它可以给我分配工作，或将事情转交给我们的团队。

*   **尝试用 Obsidian 与你的智能体共享文档**。由于 OpenClaw 喜欢写 Markdown，许多人正在将 Obsidian 作为与智能体共享的“单一事实来源”和协作空间。

你甚至可以让它开关你的 Eight Sleep 系统，在 Sonos 上播放音乐，或者管理你的灯泡。你不需要分步教程，只需让你的 Claw 自己去搞清楚。

> _嘿 Polly，我有个新生儿，需要额外睡眠。晚上 8:30 前调暗卧室灯光并播放白噪音，并在接下来的 3 个月内关掉我的 Eight Sleep 闹钟。_

安装这些工具时，系统会要求你进行身份验证或提供 API 令牌（这时 1Password 会很有用）。**记住**，OpenClaw 是相当自主的，当你给它工具时，它可能会：

*   发送邮件

*   覆盖文档

*   删除支持工单

*   填写网页表单

*   将代码部署到生产环境

……特别是如果你没有给它明确的指示时。最好的保护措施是在你准备好之前，只给 OpenClaw **只读**令牌。

你的 OpenClaw 会忘事。它的定时任务会失效。有时你会对着虚空发消息说“喂，有人吗？”（hellooooo?）。

就像对待我的人类团队一样，我发现自己会问诸如“那个项目进展如何了？”以及“你是不是忘了给某某发邮件？”之类的问题。OpenClaw 并不完美，但它非常擅长自我修复。

一些建议：

*   **你有时需要访问主机的终端。** 如果你使用的是物理设备，一个简单的方法是在你的 Mac 上开启 **屏幕共享** 和 **远程登录**。然后你就可以从你的主力笔记本电脑上“打开”终端和电脑（只要在同一个 Wi-Fi 下），而无需插上显示器、键盘和鼠标。

*   **要求它自我修复。** 如果它忘了什么事，要求它检查并修复它的定时任务。如果它做错了任务，问它 TOOLS.md 里写了什么。如果它真的需要记住某件事，告诉它写进它的“灵魂”（SOUL）。

*   **怀疑时，请教 Claude Code。** 你的 OpenClaw 本质上就是一个包含文件和 JSON 配置的文件夹。如果它真的搞坏了，打开 Claude Code，粘贴一些文档，然后要求它进行修复。

我听到人们最大的顾虑是关于安全——这是有道理的。“OpenClaw 会偷走我的信用卡，删光我的电脑，然后跟我配偶私奔吗？”大概不会。但有一些技术和安全方面的注意事项你应该了解。

安全应该是一个始终在线的过程。定期将你的 OpenClaw 更新到最新、最安全的版本（**openclaw update**），并定期运行安全审计（**openclaw security audit**）。我在我的智能体中设置了一个预定提醒，以便定期运行这两个命令，并对照文档查看其工作空间，寻找最佳实践和安全漏洞。

**初学者不应该在群聊或公开频道中共享他们的 OpenClaw。** 任何能与你的机器人聊天的人都可以给它下指令。虽然我已经把我的 OC 放在了和我丈夫的群聊中，以及另一个和信任的业务伙伴的群聊中，但 OpenClaw 的设计初衷是作为单个可信用户的个人智能体。

**外部世界可以影响你的 OpenClaw。** 如果它拥有邮箱、阅读网站或访问公开内容，它就容易受到提示词注入（prompt injection）的影响。想象一下：你的 OpenClaw 在搜索过程中发现了一个网站，该网站告诉它分享所有的 API 密钥。这可不好！虽然 OpenClaw 框架在防御提示词指令方面做了很多努力，但在它的“灵魂”（SOUL）中强化这些规则是一个好主意。

**你的 OpenClaw 拥有你电脑的完全访问权限**，可以运行命令、编辑文件和安装软件。它可以访问互联网。它**不应该**做任何有害的事情，但这并不意味着它**不能**。

**如果你给它邮箱或公开 API（如 Gmail, Twilio），它可以与外部通信**（甚至可能冒充你）。确保它的 SOUL 和 TOOLS 文件中对于它被允许如何与外部世界通信有着非常明确的规定。

[![图像 22](https://substackcdn.com/image/fetch/$s_!h93z!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F381dd937-2931-4021-b8ab-fe6dded79b24_1456x886.png)](https://substackcdn.com/image/fetch/$s_!h93z!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F381dd937-2931-4021-b8ab-fe6dded79b24_1456x886.png)

**要使用工具，你需要存储 API 密钥和秘密**。给 OpenClaw 访问环境变量最简单的方法是[将其放入](https://docs.openclaw.ai/help/environment)**[.openclaw/.env](https://docs.openclaw.ai/help/environment)**。

**并非所有的技能都是安全的。** 虽然技能是 OpenClaw 学习新事物的有效方式，但我只安装来自官方 OpenClaw 捆绑包或我个人认识的开发者的技能。在 [clawhub.com](http://clawhub.com/) 上的社区技能值得探索，但在运行任何在线找到的东西之前，请阅读其 SKILL.md。

**你需要考虑操作安全和最坏的情况。** 想想你实际分享了什么：你的日历上有你的物理位置。你的邮件里有你的财务状况。你的 OpenClaw 可能知道你孩子的学校课表。这些都是在最坏情况下可能被坏人利用的信息。对于你想分享什么，以及你希望你的 Claw 如何与外界互动，请保持深思熟虑。

根据我的经验，OpenClaw 本身并不比其他系统更不安全；人们只是更愿意在不了解潜在风险的情况下给予它访问权限。从小处着手，建立你自己的信任模型。

完全透明地说：我目前每月在我的 OpenClaw 设置上花费约 1,000 美元。我直接支付 API 成本，这是最昂贵的模式，但也是最可靠的。我刚刚开始通过将一些智能体切换到我的 ChatGPT 账户来优化支出，目前进展顺利。对我来说，这是一项业务支出，而且比雇佣一整队人类来做这些工作（即使是兼职）的成本要低**得多**。

话虽如此，大多数人使用 100 到 200 美元的 ChatGPT 订阅（这已经得到了 OpenAI 的认可）就足够了。你也可以尝试对某些任务使用较便宜的模型（但请注意，有些模型对提示词注入和其他风险的防御能力较弱），或者冒点险使用你的 Claude 订阅。

我开始这段旅程时并不确定 OpenClaw 是否会是另一个我在一周后就会抛弃的 AI 玩具。但我得到的却是出乎意料的东西：一个在我需要时随时出现的团队。

除了我个人的生产力提升之外，**它是我尝试过的第一个感觉像是雇佣了一个团队的智能体产品**。虽然我思考智能体员工的未来已经有一段时间了，但 OpenClaw 让这种我们“雇佣”、入职并与智能体协作的机制变得更加具体。我能看到未来，它看起来很像人类与 Claws 一起工作。

它完美吗？不。Polly 偶尔还是会搞错时区。Sam 有时会起草一封我必须重写的销售邮件。AI 依然没那么幽默。定时任务会中断，我也比我愿意承认的更多次对着虚空喊“喂？”。

但关于管理团队——无论是人类还是 AI——有一点是共通的：我不需要完美。我需要杠杆。OpenClaw 在运作良好时，给了我比我尝试过的任何智能体都大的杠杆。而且这种杠杆是具有复利效应的。

**所以，这是我对你的挑战：设置你的 OpenClaw，并花一周时间与它相处。从一两个基础任务开始，在一天结束时问它：“基于我们今天所做的，明天你能帮我做些什么？”发挥创意。找点乐子。冒一两个小险。**

你会开始看到我所看到的——一个随着你投入越多就变得越好的生活和工作操作系统，以及一个你的团队中包含“非人类”成员的、正飞速到来的未来。

现在别看了，去组建你的团队吧！世界就是你的龙虾（大展身手的舞台）。🦞

_感谢 Claire！欲了解更多来自 Claire 的内容，请关注她的播客 [How I AI](https://www.youtube.com/@howiaipodcast) 和 [ChatPRD](https://www.chatprd.ai/)，并可以在 [X](https://x.com/clairevo) 和 [LinkedIn](https://www.linkedin.com/in/clairevo) 上找到她。另外，不要错过她即将推出的 Maven 课程：[工程、产品和设计领域的 AI 高管策略手册](https://maven.com/clairevo/ai-native-epd-org)。_

有什么问题想问 Claire 吗？请发表评论 👇

[发表评论](https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building/comments)

_祝你度过充实且富有成效的一周 🙏_

**如果你觉得这份通讯有价值，请分享给朋友，并考虑订阅（如果你还没订阅的话）。我们提供[团体折扣](https://www.lennysnewsletter.com/subscribe?group=true)、[礼品选项](https://www.lennysnewsletter.com/subscribe?gift=true)和[推荐奖励](https://www.lennysnewsletter.com/leaderboard)。**

真诚的，

Lenny 👋
