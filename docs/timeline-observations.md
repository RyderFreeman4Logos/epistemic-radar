# 十天回补的先行索引

[目录](../range-observations/catalog.json)覆盖 2026-11-27 至 2026-12-06，日期按洛杉矶时区计算。JSON Lines 每行记录原帖链接、账户 ID、发布时间、类型、原始响应 SHA-256 和从零开始的响应行号。回复和引用也保留对应的原帖链接。

生产采集器在尝试旧日期时会从账户时间线顶部往下翻页，因此已保存的页面也含后续日期的帖子。先行索引只使用指定账户的 HTTP 200 页面，重新验证原始响应字节哈希，并按发帖账户和发布时间归档。可读到帖子的日期仍可能有缺口。转发的发生时间未由来源提供，单列在 `undated-reposts.jsonl`，同一账户指向同一原帖只保留一条观察。

Agent 可固定 Git 提交，从目录按行范围分批读 JSON Lines，按原帖链接和[生产 DA09](../catalog.json)去重。按日期做统计时只计入可定日的行。可用本机命令读原始时间线响应中的文字，也可通过原帖或本机 DA09 精确版本核对。每份数据用各自的覆盖范围和证据，先行索引不能作为日级采集完成的凭据。

发布器每 15 分钟独立尝试同步日清单和先行索引。某份索引刷新失败时，保留它上一次成功发布的版本，并继续发布另一份索引的成功更新。

在本机仓库根目录分批读取正文。后续批次用响应中的 `next_offset`，并以 `--ref` 固定首次结果的 `commit`。

```sh
python3 tools/research.py --date 2026-12-06 --limit 20 timeline --text
```

每条结果验证原始页 SHA-256 和发帖账户，并给出文本长度、哈希、截断状态和文章标记。保留的文本是来源当时返回的快照。X 长文或附件可能需要另查。

可以在本机仓库根目录重新生成索引。

```sh
python3 -m tools.replay_timeline \
  --archive "$HOME/.local/state/telegram-archive-bot/archive.sqlite" \
  --watch-keys "$HOME/.config/telegram-archive-bot/radar-watch-keys.txt" \
  --output range-observations
```
