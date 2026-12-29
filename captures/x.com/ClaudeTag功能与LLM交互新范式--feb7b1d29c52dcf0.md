# Summary

本文探讨Anthropic的Claude Tag功能。其核心价值在于解决多用户频道中的Agent路由与密钥防泄露问题。Karpathy视其为LLM交互第三次范式革新，即从独立应用转为融入团队的持久化异步实体。作者指出，OpenClaw侧重实例循环，而Claude采用沙箱工具化方案，密钥隔离与销毁更具工程可行性。

Source: https://x.com/hylarucoder/status/2069836351298769073?s=12


---

### @blackanger (AlexZ 🦀)

这篇帖子下面负面评论挺多的，很多人吐槽的内容是，anthropic 偷学了 openclaw 。。。

但抛开这些情绪化的问题，以及什么llm 第几次范式这种宏观叙事，只看 claude tag 想要解决的问题面本身，还是值得学习和思考的。

要理解 claude tag 解决的问题，需要先思考下面两个问题：

1. 假如你用 slack 这类服务，频道里绑定了一个 agent，那么频道里的人，都去 @ 它，agent 该听谁的？
2. 频道如果是公开的，那么陌生人欺骗 agent，agent 会把密钥泄露吗？如何保证安全？

claude tag 的方案就是解决上面两个问题的。评论区有人说 claude tag 没有学到精髓，这个我也不好评价，因为我没用 openclaw 。 

我其实不 care claude tag 学了谁，只 care 它现在的方案能不能解决那两个问题，并且是不是最佳方案。

> **Andrej Karpathy** (@karpathy):
> This is a new paradigm for interacting with Claude that is significantly more "inline" with all the other human activity org-wide. Once you do all of the under the hood engineering work to make this "just work" (e.g. across tools, integrations, compute environments, memory, security, etc.), Claude basically joins the team in a seamless way - you can talk to it as you would talk to a person and it can help with a very large variety of workloads.
>
> Imo this is the 3rd major redesign of LLM UIUX. The first paradigm was that the LLM is a website you go to, the second was that it is an app you download to your computer. This third one is that it is a self-contained, persistent, asynchronous entity with org-wide tools and context, working alongside teams of humans. It really takes a while to wrap your head around it, but it works and it is awesome.
>
>> **Claude** (@claudeai):
>> Introducing Claude Tag, a new way for teams to work with Claude.
>>
>> In Slack, Claude joins as a team member with access to the channels and tools you choose. Tag Claude in and delegate tasks to it while you focus on other work.
>> [video](https://video.twimg.com/amplify_video/2069465784653348866/vid/avc1/1920x1080/aOm62nVrBOoaXvw_.mp4?tag=28)

---

### @hylarucoder (海拉鲁编程客)

@blackanger openclaw 是实例中的 agent loop ，无法防御偷密钥，claude agent 是 sandbox as a tool 相对来说更容易一些，毕竟正常人不会往沙箱内放关键密钥，调用完销毁掉就行。
