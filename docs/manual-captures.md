# 手动抓取全文

[按网站浏览](../captures/README.md)。这是文章机器人收到的公开链接和已迁移的历史文章。推文里自动发现的外链仍在 [articles](../articles/README.md)，两者独立更新。

## 在线阅读讨论

[打开示例讨论](https://ryderfreeman4logos.github.io/epistemic-radar/?tsv=captures/lookup-4b.tsv&key=4b72c0440e497caefd2d34d1ca6086f5)，或直接读取[完整 Markdown](https://raw.githubusercontent.com/RyderFreeman4Logos/epistemic-radar/gh-pages/threads/4b72c0440e497caefd2d34d1ca6086f5.md)。后者无需执行 JavaScript。全文保留存档时的顺序、回复、引用和内嵌图片。它只包含已经抓到的内容，不保证覆盖平台上的所有互动。

- [目录](https://ryderfreeman4logos.github.io/epistemic-radar/)可按标题或存档编号查找。传入 `?tsv=captures/lookup-4b.tsv` 可浏览一个分片。每个分片包含多条记录，追加 `&key=完整键` 可直接打开指定记录。单独传 `?key=完整键` 也可以。
- 默认全文展开。「主线」收起嵌套引用，「逐条展开」先展示作者和编号。「定位」生成可分享的单帖地址。旧格式缺少结构标记时显示原始 Markdown。
- 主分支仍按推文去重。阅读页使用独立的 `gh-pages` 分支，从已公开的 Git 对象还原主文并核验 SHA-256。阅读页的 TSV 依次存放完整键、主分支路径、全文 SHA-256，与主分支含恢复清单的 TSV 分开。

部署时将 GitHub Pages 指向 `gh-pages` 根目录，安装并启用 `systemd/epistemic-radar-reader.{service,timer}`。定时器按抓取发布回执检查变化。远端分支与线上构建标记核对通过后，才向本机通知队列提供就绪摘要。本地预览用 `python3 -m tools.publish_reader --build ./preview`，目标目录须尚不存在。

## 按推文找讨论

在仓库根目录运行以下命令，参数也可以用 X 或 Twitter 的单条推文网址。

```sh
python3 -m tools.manual_captures find 2132613055695786313
```

- `context` 指向引用、回复或提到该 ID 的抓取文件。先打开这里看作者、顺序和上下文。
- `body` 指向独立保存的正文。相同 ID 和内容共用一个文件，有差异的版本都保留。涉及本地配图或格式无法无损拆分的段落留在原处。
- `timeline` 指向日常追踪的时间线。仅出现链接不代表已取得正文。手动抓取不会增加时间线发帖数。

不运行脚本也能查。按 ID 后两位打开 `captures/tweets-XX.tsv` 和 `posts/lookup-XX.tsv`，精确匹配第一列。前者的第三列相对于仓库根目录，后者的路径相对于 `posts/`。正文在 `captures/_tweets/XX/`，文件名包含 ID 和内容的 SHA-256。

## 恢复完整回复链

文章文件名或其所在目录末尾的 `--` 后有 16 位标识。下例中的标识请换成实际值。目标目录必须尚不存在。

```sh
python3 -m tools.manual_captures restore 0123456789abcdef ./restored
```

脚本在本地拼回引用、回复和嵌套层级，拆出单独的摘要，保留配套译文和图片，并核对每份文件的 SHA-256。若短标识冲突，请在 `captures/lookup-01.tsv`（按标识前两位分片）查第一列的完整键。第二列为主文件路径，第三列保存恢复清单。站点目录 `legacy` 保留缺少可靠来源标记的旧文。

## 发布边界与重试

机器人从私有缓存回传完整附件，公开版遮蔽可识别的凭据。直接上传的文件默认留在私有归档。仅将适合公开的链接发给已开启 Radar 的机器人。部分网站有访问或翻页限制，已保存的讨论不保证覆盖来源的所有评论。

发布端在 `$XDG_STATE_HOME/epistemic-radar/manual`（默认 `~/.local/state/epistemic-radar/manual`）接收已完成的抓取。历史快照由 `approved.json` 逐文件锁定，新链接需有机器人写入的来源记录。目录只对当前用户开放。发布前可用 `python3 -m tools.publish_captures --dry-run` 试跑。定时器每分钟检查队列，使用现有发布锁和独立 Git 索引，只增加新抓取和更新目录。校验或推送失败会保留待办。冲突时检查私有的 `rejected.json`，发布统计见 `receipts.jsonl`。相同内容再次入队不会重复提交。

## 补录漏掉的标题和摘要

只处理已有公开来源记录、主文件仍为 `article.md` 且缺少摘要的链接。用原抓取器生成的副本放在私有 `manual/summary-repairs/<完整键>/` 下，目录权限为 0700。包含一份与公开原文 SHA-256 相同的改名 Markdown 和带原始来源的 `summary.md`。不要改写 `manual/items` 或迁移清单。确认已获公开许可后运行以下命令，可指定多个完整键。

```sh
python3 -m tools.publish_captures --dry-run --repair-summary "$key"
python3 -m tools.publish_captures --repair-summary "$key"
```

显式补录只处理所选键，任一项校验失败会取消整批。站点目录显示修正标题，原链接和正文保持不变。用 `restore` 可以取回新文件名和独立摘要。日常重放无需保留补录目录。私人附件、历史迁移稿件和修改过的正文不适用。
