# Epistemic Radar

私有研究工作区。使用 [Telegram Archive Bot](https://github.com/RyderFreeman4Logos/telegram-archive-bot) 已有的采集、F16 Git 投影和 DA09 日语料。优先让 GitHub 连接器读到近期可用语料，再完善对话检索。

## 归档状态

当前是项目初始化。近期语料和日期索引尚未导入。目标从 2026-11-27 00:00 America/Los_Angeles 起，覆盖完整的 136 个账户清单，随采集逐步补齐。任何日期的覆盖结论以实际语料和每日覆盖记录为准。

进度见 [Issues](../../issues)。需求与边界见 [Notion 规格](https://app.notion.com/p/42f17b41f58c81fe885ec68fc45d092a)。

## 仓库约定

`archive-v1/` 归生产者投影管理。读者先查日期索引与覆盖状态，再按 manifest、activity、source/revision 的引用读取证据。采集缺口、正文缺口、发布状态和实际阅读进度分别记录。未核实可导出的正文只列允许的链接、元数据和缺口原因。
