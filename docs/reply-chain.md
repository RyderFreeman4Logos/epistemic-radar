# 按发言顺序读回复和引用

在仓库根目录执行。将示例链接换成归档里的原帖链接，也可以一次给多个链接。X 和 Twitter 的分享链接都支持。

```sh
python3 -m tools.reply_chain 'https://x.com/i/status/4'
python3 -m tools.reply_chain 'https://x.com/i/status/4' 'https://x.com/i/status/5' --depth 3
python3 -m tools.reply_chain --date 2026-12-14 --format json > conversation.json
```

默认从 `posts/` 读取，可用 `--posts 路径` 选择另一份归档。命令校验目录记录的文件摘要和顶层条数，在本地读取，不向 X 发请求。`--date` 按归档的洛杉矶日期选取当天所有顶层帖，不能与链接混用。内嵌上下文不会自动变成起点，仍可跨日期找到。

## 怎样确定先后和覆盖范围

每经过一次回复或引用就算一层。起点为第零层，默认展开到第 20 层，`--depth` 可指定 0 到 64。引用帖的回复对象、引用的引用、回复里的引用都继续展开。多条路径到达同一帖时，取距离任一起点最近的层数。即便多个作者都引用一条推文，正文也只出现一次，保留所有关系。不会按会话 ID 另找旁支，也不会枚举后来所有回复者。

被回复或引用的推文先读。每次从已具备前文的推文中选发布时间最早的一条，比较实际时刻，时间相同按数字 ID 排序。时间未知的推文在同批候选中排在已知时间之后。循环引用会标出顺序存疑，保留涉及的正文和链接，不会反复展开。

默认 `--format markdown` 标明发言编号、作者、时间、原帖链接和指定帖。每个关系提供前文编号和作者，缺帖及达到深度上限时仍可打开目标链接。支持预览的图片可点击查看原图，其他媒体尽量保留直达链接和文字说明。阅读器不下载附件，Markdown 查看器显示远程图片时可能访问图床，原图也可能已失效。

## 生成朗读稿

`--format audio` 输出 UTF-8 纯文本，可直接保存给 `md2audio`。先阅读稿件并检查命令退出码。使用已安装的本地模型可离线合成，首次使用可能需要下载模型。

```sh
python3 -m tools.reply_chain 'https://x.com/i/status/4' --format audio > conversation.txt
md2audio synth --local-tts --local-model melo --threads 2 conversation.txt -o conversation.mp3
```

一段虚构示例中，林夏发起邀约，小周回复林夏，小雨引用小周，阿明同时回复林夏、引用小雨。即便整段只有一个声音，也会听到这样的提示。

> 第4条，也就是你指定的这条，阿明回复了林夏在第1条说的话，还引用了小雨在第3条说的话。
>
> “那我就带热茶，六点见！”

朗读时优先使用显示名，同名时尽量用账号区分。朗读稿跳过链接地址和时间戳等归档字段，保留原文、文章和图片已有的文字说明。缺少图片说明时会说明这一点。核对原文和出处请用 Markdown 或 JSON。

## 给程序读取

`--format json` 输出单个 `radar-reply-chain-v1` 对象。ID 都是字符串，数组 `posts` 已按阅读顺序排序，编号从 1 开始。

| 字段 | 含义 |
| --- | --- |
| `roots`、`depth` | 去重后的起点 ID 和请求的最大层数 |
| `posts`、`distances` | 每条记录保留原始字段，内嵌正文拆成独立记录。距离表按 ID 查询 |
| `edges` | 每项的 `source` 发出 `reply_to` 或 `quotes` 关系，`target` 是被回复或引用的帖子。关系类型保存在 `kind` |
| `edges[].status` | `available` 表示目标正文已列出，`missing` 表示本地缺正文，`limit` 表示本次未继续展开。循环内的关系另有 `cycle: true` |
| `missing_roots`、`has_gaps` | 缺正文的起点，以及是否存在缺帖或循环。起点若只剩元数据，仍可在 `posts` 中找到该记录 |
| `truncated`、`complete` | 是否有链接因深度未展开，以及本次遍历是否既无缺口也无截断。完整性只针对本地可识别的链接 |

退出码为 0 时请求范围内没有缺帖或循环，可能仍有深度截断。退出码为 1 时有缺帖或循环，标准输出仍提供可读结果。退出码为 2 时参数无效、日期不存在、归档校验失败或无法读取，错误写到标准错误流。

Python 调用方可使用 `tools.reply_chain.load(Path("posts"))` 取得扁平记录表，再调用 `conversation(rows, ["4"], depth=20)`。原有的 `thread(rows, url)` 仍只沿单条回复链返回 `(按序排列的记录, 缺失的 ID 或 None)`。
