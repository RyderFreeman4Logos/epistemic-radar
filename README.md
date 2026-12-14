# Epistemic Radar

私有推文归档。使用现有 [Telegram Archive Bot](https://github.com/RyderFreeman4Logos/telegram-archive-bot) 采集指定账号，按美国洛杉矶日期发布。

从[推文目录](posts/README.md)选择日期。每天一份 UTF-8 Markdown，每条推文有原帖链接、作者、发布时间、可取得的全长正文，以及采集时可见的回复、引用和媒体上下文。

```sh
rg -n -i --fixed-strings -g '*.md' '技术伦理' posts/
```

在仓库根目录执行下面的命令，可按从根帖到指定回复的顺序读整条已收录的对话。也接受带分享参数的链接。命令会校验各日期文件，缺帖时列出缺少的 ID 并返回非零状态。

```sh
python3 -m tools.reply_chain 'https://x.com/alltheyud/status/2132613055695786313'
```

在另一个 Agent 会话里，使用本仓库的 GitHub 连接器打开目录和所需日期，按行范围阅读，用原帖链接引用证据。追问时沿用原提交，刷新时记录新提交。覆盖范围和上下文的缺口写在[归档说明](docs/timeline-observations.md)。

[运维](docs/operations.md) · [Notion 规格](https://app.notion.com/p/42f17b41f58c81fe885ec68fc45d092a)
