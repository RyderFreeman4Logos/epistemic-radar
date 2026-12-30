# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2116752856414089298?a=mk9jw8efUopSsH3M9d4&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2116752853918494778`
- URL: https://x.com/mylifcc/status/2116752853918494778

全网都在吹“全自动 AI 程序员”，DeepSeek 却在开源代码第一页写下：别让 AI 废话耗死人类的注意力

硅谷和国内大厂吹了整整一年的“全自主 Agent”，落地到真实研发团队里基本全成了灾难。根本原因只有一个：现在的 Agent 太能刷屏、太耗Token，也太耗人了。 你让它挂在后台改个 Bug，它能在群里连发二十条中间状态，把上下文塞满垃圾信息，最后还得人类花半小时去给它擦屁股。

DeepSeek 10月31日开源的 dsh-superagent-prototype ，不仅能连着飞书和 GitHub 7×24 小时自动接单提 PR，还直接扒下了市面上单层 Agent 的底裤——用高价旗舰模型全天候挂着 Bash 监听群聊，在工程和财务上都是纯粹的傻子行为。

所以他们搞了一套极度冷酷的“包工头制度”：外层常驻的 Router 根本不配拥有编程工具，只用便宜的轻量级模型当客服和总管，负责听群聊、建工单；真正烧钱调最强模型写代码的 Worker 被关在独立隔离目录里，而且定了一条死规矩——干活的 Worker 绝不允许直接跟人类说话。 外面甚至还挂了个 Watchdog 进程，专门盯着 Worker 有没有在代码里死循环瞎忙活。

更打脸行业的是它排在第一篇的 000-philosophy.md。当别家都在秀 AI 交互多拟人时，DeepSeek 直接把“消耗最少的人类注意力”写进了铁律：接单后立刻闭嘴，没写完 PR 别出来刷存在感，彻底卡死时一次只准问人类一个问题。 甚至连这套系统的安装，他们都懒得写人类教程，直接塞了一份 SETUP.md 让你丢给本地的 Claude Code 自动配好。

![image](https://pbs.twimg.com/media/HWA3fYkaQAAqMj7.jpg?name=orig)

---

### T2 @mylifcc (lifcc)

- ID: `2116752856414089298`
- URL: https://x.com/mylifcc/status/2116752856414089298

当 AI 已经进化到“嫌人类配置太慢、嫌人类注意力不够用”的阶段，你觉得团队里最先被这个后台机器人替代的，会是初级程序员，还是每天只会在群里转发需求催进度的项目经理？

来源：https://github.com/deepseek-ai/dsh-superagent-prototype
