# Summary

本文指出 coding agent 不应将所有输入均作为 prompt 发送给模型。提出 Input Router 概念，将斜杠命令识别为用户控制工具，用于检查、重置、暂停或诊断运行时状态。强调 /goal 等特殊命令应本地处理，避免模型误判。诊断类命令如 /audit、/doctor 应直接检查确定性状态，而非询问模型。最终结论：prompt box 用于请求工作，斜杠命令用于控制 worker


---

# @dongxi_nlp
**马东锡 NLP**

Harness 系列文章之 4，斜杠让 coding agent 超出单纯 prompt box。

> 不是所有的 input，都可以成为 prompt。

每个 coding-agent UI 都从一个简单想法开始：

输入请求，发给 model，拿回结果。这是 prompt-box 视角下的 agent。

普通请求很适合这样处理：

 

但产品级的 coding agent 还有另一类 input：

 

这些 input 不该交给 model 当普通请求理解。

它们是用户用来控制 agent runtime 的 tools。

> Do not send control-plane intent to the model as ordinary chat.

 

## The Naive Prompt Box

tiny agent 往往把所有 text 都用同一条路径处理：

 

这样很简单，也会让产品陷入困境。

- 用户输入 /status，model 可能编一个 status

- 用户输入 /reset，model 可能讨论 reset，却没有清理 session state

- 用户输入 /goal pause，model 可能把它当成当前 task 里的 instruction

- 用户把 /status 打成 /statsu，model 可能试图帮忙猜，而非返回 command help

问题发生在 model quality 之前。harness 没有正确 route input。

## Slash Commands Are User Tools

Article 03 说，model tools 是 contracts。

slash commands 属于另一类 tool，它们属于用户和 harness。

它们可以在 model call 出现之前 inspect，steer，reset，pause，diagnose，configure runtime。

一个简单的 command families 如下：

 

- 有些 command 产生 local output

- 有些 command 修改 session state

- 有些 command 展示 harness metadata

- 有些 command 为下一轮 model turn 准备 context

它们都需要在 prompt construction 之前被 route。

此时的关键词已经出来了，那就是

>  Input Router

## The Input Router

有用的 coding-agent harness 有两个 parser boundary。

第一层处理 user input，后一层处理 model output。

input router 应该判断：

 

只有最后一条路径应该进入 agent.ask()

Prompt box 不再是唯一入口，Harness 拥有自己的 control surface。

> Not Every Input Becomes A prompt

 

## The Special Case: /goal

/goal 是最有意思的 slash command，因为它夹在 user control 和 model work 之间。

> goal 是显式 session state

 

user-facing command 控制 lifecycle：

/goal <objective> / /goal pause / /goal resume / /goal complete / /goal clear

 

Model 可以在 prompt 里看到 goal context。

但 model 不能随意 create，pause，resume，clear goals。

> get_goal() / update_goal(status="complete")

goal 可以引导 model，用户仍然拥有 control state。

completion 应该依赖 evidence，而非 model 觉得已经完成。

## Diagnostics Should Stay Local

有些 command 应该直接 inspect harness。

/audit 和 /doctor 是很好的例子。

它们不应该问 model：

> does my session look healthy?

它们应该检查 deterministic state，例如使用 /audit 或者 /doctor

 

第一步检查应该在 local 完成。

diagnostics 作为 local command 时，harness 可以报告真实 invariants。

## Why This Changes The Product

一旦有 slash commands，用户拥有的不只是 prompt box。

用户可以问：

- 当前 workspace 是哪里？

- 有哪些 tools 可用？

- 当前 active goal 是什么？

- 哪些 state 会进入下一轮？

- 上次 edit 之后发生了什么？

- harness 内部是否一致？

- 这个 session 应该 reset、pause、resume，还是 compact？

这些是 runtime questions，它们需要 runtime answers。

slash 后面的 text 属于 harness，而非 model。

所以 coding-agent harness 应该有：

 

Prompt box 是用户请求工作的地方。

Slash 是用户控制 worker 的地方。

这就是 agent toolkit 从 / 开始的原因。
