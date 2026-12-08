# 推文归档

[目录](../posts/README.md)从 2026-11-27 更新至当天。文件名按洛杉矶当地日期，记录里的时间使用 UTC。每个 `YYYY-MM-DD.md` 都是 UTF-8，每条推文的标题链接到原帖。正文下方保留采集时可见的回复、引用、文章和媒体。来源只提供引用或回复链接时，可按链接回查。媒体保存原始链接。

```sh
rg -n -i --fixed-strings '想找的文字' posts/2026-12-*.md
rg -n --fixed-strings -g '*.md' 'https://x.com/i/status/123456789' posts/
python3 tools/research.py --date yesterday --limit 8 search '想找的文字'
```

程序可用 [`catalog.json`](../posts/catalog.json) 的 `sha256` 和 `rows` 核对各日期文件。Markdown 注释保留供读取工具使用的结构化字段，正文直接写在对应章节。转发记录保留转发者和可确认的原帖时间。`undated-reposts.md` 收录无法并入日期文件的转发原帖。按日期统计发帖时使用日期文件。已收录条数代表从保留的成功时间线响应中读出的记录，窗口的完整性继续由采集器核验。

从 2026-11-27 至 12-06 的十天任务仍以原 136 个账号为准。之后新增的账号进入日常发布范围。以前发布的 DA09 版本和试采快照可以在原 Git 提交读取。
