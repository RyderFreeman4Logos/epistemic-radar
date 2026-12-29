# gstack: Garry Tan's Claude Code Setup
# gstack：Garry Tan 的 Claude Code 独家配置

Source: https://github.com/garrytan/gstack
Author: Garry Tan (@garrytan)

Hi, I'm Garry Tan. I'm President & CEO of Y Combinator, where I've worked with thousands of startups including Coinbase, Instacart, and Rippling...
大家好，我是 Garry Tan。我是 Y Combinator 的总裁兼 CEO，我曾与成千上万的初创公司合作，包括 Coinbase、Instacart 和 Rippling……

In the last 60 days I have written **over 600,000 lines of production code** — 35% tests — and I am doing **10,000 to 20,000 usable lines of code per day** as a part-time part of my day while doing all my duties as CEO of YC.
在过去的 60 天里，我写了**超过 60 万行生产级代码**——其中 35% 是测试代码——而这只是我在履行 YC CEO 日常职责之外，利用业余时间完成的。我**每天能产出 1万到 2万行可用代码**。这不是打字错误。

We are at the dawn of something real — one person shipping at a scale that used to require a team of twenty.
我们正处于某种真实的变革的黎明——一个人就能以过去需要 20 人团队才能达到的规模进行交付。

**gstack is how I do it.** It is my open source software factory.
**gstack 就是我做到这一切的方法。** 它是我开源的软件工厂。

It turns Claude Code into a virtual engineering team you actually manage — a CEO who rethinks the product, an eng manager who locks the architecture, a designer who catches AI slop, a paranoid reviewer who finds production bugs, a QA lead who opens a real browser and clicks through your app, and a release engineer who ships the PR.
它将 Claude Code 变成了一个由你实际管理的虚拟工程团队——一个重新思考产品的 CEO，一个锁定架构的工程经理，一个捕捉 AI 劣质设计的交互设计师，一个发现生产级 bug 的偏执代码审查员，一个打开真实浏览器点击应用的 QA 负责人，以及一个发布 PR 的发布工程师。

Thirteen specialists, all as slash commands, all Markdown, **all free, MIT license, available right now.**
13 位专家，全都是斜杠命令，全是 Markdown 格式，**全部免费，MIT 协议，即刻可用。**

### The Team / 团队配置

| Skill (技能) | Your specialist (你的专家) | What they do (他们做什么) |
| --- | --- | --- |
| `/plan-ceo-review` | **CEO / Founder (CEO / 创始人)** | Rethink the problem. Find the 10-star product hiding inside the request. (重新思考问题。在需求中找出隐藏的 10 星级产品体验。) |
| `/plan-eng-review` | **Eng Manager (工程经理)** | Lock in architecture, data flow, diagrams, edge cases, and tests. (锁定架构、数据流、图表、边缘情况和测试。) |
| `/plan-design-review` | **Senior Designer (资深设计师)** | 80-item design audit with letter grades. AI Slop detection. (80 项设计审计，带字母评级。检测 AI 劣质设计(Slop)。) |
| `/design-consultation`| **Design Partner (设计合伙人)** | Build a complete design system from scratch. (从零构建完整的设计系统。) |
| `/review` | **Staff Engineer (主任工程师)** | Find the bugs that pass CI but blow up in production. Auto-fixes the obvious ones. (找出那些能通过 CI 但会在生产环境中引爆的 bug。自动修复明显的 bug。) |
| `/ship` | **Release Engineer (发布工程师)** | Sync main, run tests, audit coverage, push, open PR. (同步主分支、运行测试、审计覆盖率、推送并开启 PR。) |
| `/browse` | **QA Engineer (QA 工程师)** | Give the agent eyes. Real Chromium browser, real clicks, real screenshots. (给智能体装上眼睛。真实的 Chromium 浏览器、真实的点击、真实的截图。) |
| `/qa` | **QA Lead (QA 负责人)** | Test your app, find bugs, fix them with atomic commits, re-verify. (测试你的应用、寻找 bug、用原子提交修复它们、重新验证。) |

### 10 sessions at once / 同时运行 10 个会话

gstack is powerful with one session. It is transformative with ten.
gstack 在单会话下很强大，在十会话下则是颠覆性的。

Conductor runs multiple Claude Code sessions in parallel — each in its own isolated workspace. One session running `/qa` on staging, another doing `/review` on a PR, a third implementing a feature, and seven more on other branches. All at the same time.
Conductor 可以并行运行多个 Claude Code 会话——每个都在其独立的隔离工作区中。一个会话在 staging 环境运行 `/qa`，另一个在给 PR 做 `/review`，第三个在实现功能，另外七个在处理其他分支。全部同时进行。

One person, ten parallel agents, each with the right cognitive mode. That is a different way of building software.
一个人，十个并行的智能体，每个都处于正确的认知模式下。这是一种截然不同的软件构建方式。
