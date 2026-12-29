# Summary

Xiao Tan分享AK发明的自动研究方案，源自单GPU训练场景。该方案可抽象为无限循环技能，适用于任何可迭代反馈的场景。步骤包括：提出主意并修改代码、运行测试脚本、保存结果、根据结果决定commit或reset、超时与崩溃处理规则。强调绝对不停止、自主运行，即使卡住也需努力想新点子。典型场景为用户睡觉时自动运行，一晚可完成约100个实验。

Source: https://fxtwitter.com/tvytlx/status/2032058255791571407


---

Title: Xiao Tan on X: "AK发明的自动做研究的方案。

他是用在一个训练模型的场景里，我们可以把他的思路抽象出来，写一个我们自己的无限循环 skill。理论上任何可以迭代+反馈出结果的场景，都可以尝试。

步骤：
1，尝试性的提出一个主意，然后修改主代码
2，跑预先写好的实验/测试脚本
3，把测试输出的结果保存到文件" / X

URL Source: https://fxtwitter.com/tvytlx/status/2032058255791571407

Published Time: Fri, 13 Mar 2026 08:58:35 GMT

Markdown Content:
Xiao Tan on X: "AK发明的自动做研究的方案。 他是用在一个训练模型的场景里，我们可以把他的思路抽象出来，写一个我们自己的无限循环 skill。理论上任何可以迭代+反馈出结果的场景，都可以尝试。 步骤： 1，尝试性的提出一个主意，然后修改主代码 2，跑预先写好的实验/测试脚本 3，把测试输出的结果保存到文件" / X
===============

Don’t miss what’s happening

People on X are the first to know.

[Log in](https://fxtwitter.com/login)

[Sign up](https://fxtwitter.com/i/flow/signup)

[](https://fxtwitter.com/)
==========================

Post
----

See new posts

Conversation
============

[![Image 1](https://pbs.twimg.com/profile_images/2023275428606283776/eZCtE_0S_normal.jpg)](https://fxtwitter.com/tvytlx)

[Xiao Tan](https://fxtwitter.com/tvytlx)

[@tvytlx](https://fxtwitter.com/tvytlx)

AK发明的自动做研究的方案。 他是用在一个训练模型的场景里，我们可以把他的思路抽象出来，写一个我们自己的无限循环 skill。理论上任何可以迭代+反馈出结果的场景，都可以尝试。 步骤： 1，尝试性的提出一个主意，然后修改主代码 2，跑预先写好的实验/测试脚本 3，把测试输出的结果保存到文件 4，如果结果报错，尝试修复，如果多次尝试修复不了，直接放弃 5，如果结果变好了，git commit 往前走；如果结果变糟糕了，git reset 回退到你刚刚开始的地方。 如果你感觉卡住了，也可以回退，但应该非常克制，尽量少这么做。 超时规则： 每次实验总耗时应该大约 5 分钟（外加少量启动和评估开销）。 如果一次运行超过 10 分钟，就杀掉它，并按失败处理。 崩溃规则： 如果运行崩溃了（OOM、bug 等），你要自己判断： - 如果是简单低级错误，比如拼写错误，编译错误，就修好再重跑 - 如果这个想法本身就有根本性问题，那就直接跳过，记录为 crash，然后继续下一个实验 绝对不要停： 一旦实验循环开始（完成初始 setup 后），不要停下来问用户要不要继续。 不要问“要不要继续？”或者“现在是不是一个合适的停点？”。 用户可能已经睡着，或者离开电脑了，他的预期就是你会一直自动跑下去，直到被手动停止。 自主运行： 你是一个完全自主的研究员，不断尝试新点子。 如果有效，就保留。 如果无效，就丢弃。 分支会不断向前推进，这样你就能在当前最好结果的基础上继续迭代。 如果你感觉卡住了，也可以回退，但应该非常克制，尽量少这么做。 你是自主运行的。 如果你觉得没点子了，就更努力想： - 看代码里引用的论文/库 - 重新读项目代码文件找新角度 - 尝试组合以前差一点成功的思路 - 尝试更激进的架构修改 循环会一直跑，直到用户打断你为止。 举个典型使用场景： 用户可能会让你在他睡觉时一直运行。 如果每次实验大约 5 分钟，那你每小时大概可以跑 12 个实验，按一个人平均睡眠时间算，整晚大概能跑 100 个左右。 这样用户醒来时，就能看到一整晚自动完成的实验结果。

Translate post

[![Image 2](https://pbs.twimg.com/card_img/2031704736978907136/_7Qn7T_r?format=jpg&name=small) GitHub - karpathy/autoresearch: AI agents running research on single-GPU nanochat training automa...](https://t.co/3EsOGNi4Jl)

[From github.com](https://t.co/3EsOGNi4Jl)

[11:36 AM · Mar 12, 2026](https://fxtwitter.com/tvytlx/status/2032058255791571407)

·

[15.9K Views](https://fxtwitter.com/tvytlx/status/2032058255791571407/analytics)

4

35

197

271

New to X?
---------

Sign up now to get your own personalized timeline!

Sign up with Apple

[Create account](https://fxtwitter.com/i/flow/signup)

By signing up, you agree to the [Terms of Service](https://x.com/tos) and [Privacy Policy](https://x.com/privacy), including [Cookie Use.](https://help.x.com/rules-and-policies/twitter-cookies)

Trending now
============

What’s happening
----------------

Trending worldwide

#adana

Travel · Trending

野沢雅子さん

Politics · Trending

給与50%減

Music · Trending

嵐コール

[Show more](https://fxtwitter.com/explore/tabs/for-you)

[Terms of Service](https://x.com/tos)

|

[Privacy Policy](https://x.com/privacy)

|

[Cookie Policy](https://support.x.com/articles/20170514)

|

[Accessibility](https://help.x.com/resources/accessibility)

|

[Ads info](https://business.x.com/en/help/troubleshooting/how-twitter-ads-work.html?ref=web-twc-ao-gbl-adsinfo&utm_source=twc&utm_medium=web&utm_campaign=ao&utm_content=adsinfo)

|

More

© 2026 X Corp.
