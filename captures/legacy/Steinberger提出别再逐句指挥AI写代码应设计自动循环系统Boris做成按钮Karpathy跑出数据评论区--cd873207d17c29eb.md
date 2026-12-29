# Summary

Peter Steinberger提出别再逐句指挥AI写代码，应设计自动循环系统。Boris Cherny将其做成Claude Code的/loop按钮，Karpathy用autoresearch跑出硬数据。评论区爆发冲突：有人质疑无人真懂loop，有人批评这是烧钱特权。核心共识：真正稀缺的是能对AI说“不”的裁判机制，否则循环只是自我确认垃圾。


---

# @BadUncleX
**BadUncle**

这周整个 AI coding 圈被六个词锁了喉。

一个叫 Peter Steinberger 的人，像发月度提醒一样甩了句话：别再一句句指挥你的 AI 写代码了，你该去设计一个 loop，让这个 loop 去指挥它。

六个词，790 万次观看，评论区当场打成一团。最离谱的是——连转发这句话的人自己，都说不清这个 loop 到底是什么。

 

 

一句话讲明白这篇在说啥：

所谓 loop，就是你不再当那个一句句敲指令的人，而是搭一个会自己找活、自己干、自己检查的系统——你只设计这个系统，剩下交给它转。

为什么全网跟疯？Matt Van Horn 说：贵的不再是模型，是 loop 本身。他还补充：这句话有五年的来路，是真的；但六个词火到 305 万阅读，推手却在评论区互相问“这到底啥意思”。

 

 

出场的人（这场戏的主角）

- Peter Steinberger @steipete——点火人。自己同时开 8 个 AI 一起干活，嘴硬。

- Boris Cherny @bcherny——Claude Code 的负责人。别人喊口号，他把 loop 做成了产品里的一个按钮。

- Andrej Karpathy @karpathy——前特斯拉 AI 总监。唯一一个把 loop 真用在严肃研究上、还跑出了数据的人。

- Addy Osmani @addyosmani——Google 的工程主管，给这事正式起了个名：Loop Engineering。

- Geoffrey Huntley @GeoffreyHuntley——前传角色。一年前他用一个土到极致的办法干了同样的事。前情提要：一年前的土办法

在这一切之前，有个叫 Ralph 的笨招：拿一段 bash 脚本，把同一句话反复喂给 AI，一遍一遍地跑；进度不存在 AI 脑子里，而是落在文件和 git 里，AI 脑子满了就换个新的接着干。

发明人 Huntley 自己都说它“在一个不确定的世界里，确定地很烂”。但就这么个土办法，有人拿它把一个报价 5 万美元的项目，烧了 297 美元做了出来。

记住 Ralph 这个名字——它是这一波 loop 概念的祖宗，但已经是旧版本了。（原帖：ghuntley.com/ralph）

 

时间线：火是怎么烧起来的

- 2025 年 7 月｜Ralph 出生。土办法，但跑通了。

- 2026 年 3 月 7 日｜同一天两件大事：Boris 给 Claude Code 上线 /loop 命令；Karpathy 甩出 autoresearch。一个把 loop 做成产品，一个把 loop 用进科研。

- 2026 年 6 月 7 日｜Steinberger 六个词，790 万次观看，点燃全场。

- 6 月 8 日｜Matt Van Horn 写解说（305 万），Addy Osmani 给它命名 Loop Engineering（118 万）。

- 6 月 9 日｜有人开始反杀，把这事拉到更高维度。

三天，从一句嘴炮烧成一门“工程学”。

 

冲突核心：同一个词，三个人三个意思

这是评论区炸锅的原因——大家以为在吵同一件事，其实各说各的。

① Steinberger：loop 是一种“姿态”。你别动手 prompt 了，去当那个设计 loop 的人。他自己开一排 AI，把自己当项目经理。

② Boris：loop 是一个“按钮”。他直接把 loop 做进了 Claude Code，一条 /loop 就能让 AI 自己跑上三天。他的态度更彻底——人不用再 prompt 了，是 loop 在 prompt AI，你只管写那个 loop。

 

③ Karpathy：loop 是一种“科研方法”。他用 630 行代码搭了个 loop：人负责改思路（.md），AI 负责改训练代码（.py），自己跑了两天，自动找出约 20 个改进，把“训练到 GPT-2 水平”的耗时砍了 11%。这是全场唯一拿得出硬数据的人。

 

讽刺的一幕：喊得最响“自己去设计 loop”的 Steinberger，用的是 OpenAI 的工具；把 loop 做成一键按钮、说“我不 prompt 了”的 Boris，在 Anthropic。同一个 loop，一个当信仰，一个当功能。

 

评论区口水

口号一出，板砖横飞。

最毒舌也最一针见血的，来自一个叫 Mo 的人：设计 loop 只是一半，另一半是往 loop 里放个能说“不”的东西——一个测试、一个报错。否则你那 loop，就是 AI 在反复跟自己点头。

最扫兴的，是一句“皇帝新衣”：Matthew Berman 回了句——除了他和 Boris，没人懂这是啥。这句话成了全场的背景音。

还有一票人骂这是烧钱特权：你敢这么潇洒地让 AI 自己转，是因为你 token 管够；对普通人这不是技术问题，是钱的问题。

Steinberger 的回应也很 Steinberger：“我的垃圾比你的垃圾好。”

 

 

题眼：吵了三天，其实他们都同意一件事

把所有人的话叠在一起，会冒出一个反转——

没有一个人真觉得 loop 本身值钱。Boris 说“给 AI 一个自我验证的办法，质量翻 2-3 倍”；Karpathy 靠的是一个 AI 改不动的评分标准；连骂街的 Mo 要的也是同一个东西。真正稀缺的，是 loop 里那个会对 AI 说“不”的裁判。

所以“别再 prompt 了，去设计 loop”这句话，真正缺的是下半句——先设计那个能说“不”的东西。没有裁判的 loop，token 烧再多，也只是把同一份垃圾在里面确认一百遍。

 

升维的一派（@koylanai）说：模型会越来越强，但工程问题不会消失，它只是换了个承重墙的位置——从“怎么写 prompt”挪到了“怎么设计这个会自我改进的 loop”。

炒作很累，但底下这股劲是真的。

tips：

这一年，词换了好几茬——提示词工程、上下文工程、缰绳工程，现在轮到 loop 工程。名字一年一换，免费；但每换一次，那堵真正吃力的墙，都在往离你更远的地方挪一格。
