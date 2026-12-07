# Epistemic Radar

私有研究工作区。使用 [Telegram Archive Bot](https://github.com/RyderFreeman4Logos/telegram-archive-bot) 的现有采集器和 DA09 日语料，按洛杉矶本地日期回补 2026-11-27 起的 136 个指定账户。

## 阅读归档

- [生产日期目录](catalog.json)由恢复后的采集器生成。目录记录目标窗口、已入队窗口、各日期最新 manifest 和覆盖缺口。
- [十天回补的先行索引](range-observations/catalog.json)按发帖时间列出已归档的原帖、回复和引用。生产日清单尚在回补时可以先读这一份。[范围与读法](docs/timeline-observations.md)
- [首个生产快照试读](docs/first-production-reading.md)链接到固定提交、原帖、独立报告和可继续追查的讲座。
- [2026-12-06 试采快照](samples/2026-12-06/manifest.json)有一个指定账户的 53 条实际活动，其中 7 条标为 captured、46 条为 partial。重启后保留首版 45 条活动，并新增 8 条。这是隔离试采的暂定数据。可先读[试采简报](samples/2026-12-06/brief.md)。
- 每个 manifest 链接到分页活动。活动记录含原帖链接、观察版本、原帖时间与活动时间、引文与其他上下文引用。local_revision 表示本机存有精确版本。GitHub 保留允许回查的链接与元数据，阅读原帖或本机 DA09 导出才能核对正文。

可以让使用 GitHub 连接器的 Agent 读取日期目录和相应 manifest，按事件汇总关键进展、独立证据、主要反方论证和值得深入的节目，并逐项引用原帖和标出缺口。

进度见 [Issues](../../issues)。运维见 [恢复、暂停和同步](docs/operations.md)。[Notion 规格](https://app.notion.com/p/42f17b41f58c81fe885ec68fc45d092a)
