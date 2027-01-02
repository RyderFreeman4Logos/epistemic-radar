# Epistemic Radar

公开推文归档与研究参考资料库。使用现有 [Telegram Archive Bot](https://github.com/RyderFreeman4Logos/telegram-archive-bot) 采集指定账号，按美国洛杉矶日期发布。

在 [YouTube 社区贴文](youtube/UC26hLZoe-haxcuLYxzWAiNg.md)阅读脑总 MrBrain 的公开贴文，按洛杉矶时间倒序排列，配图和视频保留链接。

[为什么人人都想暂停，竞赛却还在继续？](research/pause-incentives/README.md) 这组中英文研究笔记讨论民意如何改变议员的选择、谁能约束最先掌握超级智能的联盟，并附可复现的 Lean 4 证明。

用[命题时间线](docs/claims.md)回看指定日期前的公开判断和归档记录，比较同一证据引发的不同回应。试验样本含真实风速预报和一组模拟预测。

在[讨论阅读页](https://ryderfreeman4logos.github.io/epistemic-radar/)搜索讨论标题或存档编号。默认展开全部回复和引用，也可以只读主线或逐条展开。给 Agent 阅读时可直接复制全文或打开 Markdown 链接。

在[手动抓取全文](captures/README.md)按站点浏览 Telegram 机器人收录的文章。[查找推文与恢复原文](docs/manual-captures.md)介绍如何从推文 ID 找到讨论，或恢复一份完整的 Markdown。

在[推文外链目录](articles/README.md)按网站和标题查找文章，阅读摘要并追溯提及它的推文。详见[外链归档说明](docs/articles.md)。

在[节目与文档目录](podcasts/README.md)按标题阅读中英文全文，或在[文件目录](podcast-files/README.md)查找原稿、译稿、字幕与各版音频。[发布说明](docs/podcasts.md)介绍如何核对交付文件和增量更新。

用 `python3 -m tools.freshness --online` 分别检查最近的首页、推文、导出与远端核验时间。见[按账号检查覆盖和延迟](docs/operations.md#freshness)。

从[推文目录](posts/README.md)选择日期。每天一份 UTF-8 Markdown，每条推文有原帖链接、作者、发布时间、可取得的全长正文，以及采集时可见的回复、引用和媒体上下文。

```sh
rg -n -i --fixed-strings -g '*.md' '技术伦理' posts/
```

在仓库根目录运行[对话阅读器](docs/reply-chain.md)，把不同日期的相关发言按先后顺序串起来。每条发言都标明谁在回复谁、引用谁。默认沿两种关系交叉追溯 20 层。同一条前文只出现一次。照片可点击查看原图。

```sh
url='https://x.com/alltheyud/status/2132613055695786313'
python3 -m tools.reply_chain "$url"
python3 -m tools.reply_chain --author-discussion "$url"  # 包含原作者后续参与的分支
python3 -m tools.reply_chain "$url" --format audio > conversation.txt
python3 -m tools.reply_chain "$url" --format json > conversation.json
```

用 `--date YYYY-MM-DD` 可改为按照归档日期选择起点。朗读稿可交给 `md2audio`。JSON 记录起点、每条发言及其关系，用于检查缺帖、循环和层数截断。命令在本地校验正文和文件摘要。

给定两条分享链接，运行 `python3 -m tools.reply_chain "$url1" "$url2" --format json`，可一次查看共同上文、跨日引用、快照版本、原文行号及各作者的最近首页检查和最新发帖时间。只用 GitHub 时，按 ID 末两位打开 `posts/lookup-XX.tsv`，在第一列精确匹配完整 ID，按第二列定位到同一提交下的正文。

在另一个 Agent 会话里，使用本仓库的 GitHub 连接器打开目录和所需日期，按行范围阅读，用原帖链接引用证据。追问时沿用原提交，刷新时记录新提交。覆盖范围和上下文的缺口写在[归档说明](docs/timeline-observations.md)。

参考长文归档：

- [Wait But Why: The AI Revolution（中英文完整带图版）](references/wait-but-why-ai-revolution/README.md)

[运维](docs/operations.md)
