# 推文归档

[目录](../posts/catalog.json)从 2026-11-27 更新至当天。文件名按洛杉矶当地日期，记录里的时间使用 UTC。每个 `YYYY-MM-DD.jsonl` 都是 UTF-8，一行一条推文。字段包含原帖 ID 和 URL、公开作者、发布时间、类型、可取得的全长正文、链接及媒体引用。引用的正文和可解析的回复关系随记录提供。来源只提供引用或回复链接时，可按链接回查。媒体保存原始链接。

```sh
rg -n -i --fixed-strings '想找的文字' posts/2026-12-*.jsonl
rg -n --fixed-strings 'https://x.com/i/status/123456789' posts/
python3 tools/research.py --date yesterday --limit 8 search '想找的文字'
```

目录的 `sha256` 和 `rows` 可用于核对各日期文件。转发记录保留转发者和可确认的原帖时间，未知的转发时间为 `null`。`undated-reposts.jsonl` 收录无法并入日期文件的转发原帖。按日期统计发帖时使用日期文件。已收录条数代表从保留的成功时间线响应中读出的记录，窗口的完整性继续由采集器核验。

从 2026-11-27 至 12-06 的十天任务仍以原 136 个账号为准。之后新增的账号进入日常发布范围。以前发布的 DA09 版本和试采快照可以在原 Git 提交读取。
