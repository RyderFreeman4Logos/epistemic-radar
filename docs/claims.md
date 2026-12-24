# 回看某一判断怎样变化

选一个人或机构、一项具体命题和一个截止日期。阅读器按公开时间列出判断、当时提出的改判条件、后续证据和明确回应。它只读本地标注文件，不联网，不更改推文或文章归档。

## 复核一次真实修正

美国国家飓风中心（NHC）对气旋 Milton（AL142024）在 **2024 年 10 月 8 日 06:00 UTC** 的最大持续风速给出过以下预报。打开各期公告，在 `FORECAST POSITIONS AND MAX WINDS` 表中查找 `08/0600Z` 行。

| 公告发布时间（UTC） | 本期预测 | 与表中上条记录的差 | 当期依据 |
| --- | --- | --- | --- |
| [10 月 6 日 09:00 · 第 4 期](https://www.nhc.noaa.gov/archive/2024/al14/al142024.discus.004.shtml) | 90 节 | — | 早期环境有利，强度预报存在较大分歧。 |
| [10 月 7 日 09:00 · 第 8 期](https://www.nhc.noaa.gov/archive/2024/al14/al142024.discus.008.shtml) | 115 节 | +25 节 | 卫星估测上调了起始强度，暖水和中等风切变仍有利于增强。 |
| [10 月 7 日 12:00 · 第 9 期](https://www.nhc.noaa.gov/archive/2024/al14/al142024.discus.009.shtml) | 135 节 | +20 节 | 侦察资料显示气压快速下降，公告明确上调预报。 |

这里只选三期。+25 节是第 4 期到第 8 期的累计变化，期间还有其他公告。各期的提前量、预报中心位置不同，比较对象始终是上述时刻的全气旋最大持续风速。第 4、8 期署名 Beven，第 9 期署名 Blake/Brown，三期归于机构 NHC。这里没有概率，也没有给个人归因。

在仓库根目录执行以下命令，试着把日期从 6 日改成 7 日，再查当时本地实际拥有的材料。

```sh
src=docs/claims/milton.json
python3 -m tools.claims "$src" --author NHC --topic milton --as-of 2024-10-06
python3 -m tools.claims "$src" --author NHC --topic milton --as-of 2024-10-07
python3 -m tools.claims "$src" --as-of 2024-10-07 --clock archive
python3 -m tools.claims "$src" --evidence obs9 --format json
```

默认 `--clock public` 重建截止时公开的材料，晚入库条目注明补录时间。`--clock archive` 只用截止时已入库的记录和可追溯的依赖项。上例第三条命令没有结果，因为[三期公告的标注](claims/milton.json)到 2026 年 12 月才采入本样本。入库时间取此次核对官方 HTML 的实际读取时间，附原始响应字节的 SHA-256。观测公开时间取相应公告的发布时间，更早的披露未核实。

日期取洛杉矶当地日终，也可用带时区的精确时刻，例如 `--as-of 2024-10-07T09:00:00Z`。截止瞬间包含在内。省略截止时间可看全部记录，过滤项按原字符串精确匹配。

## 比较同一报告引发的不同更新

下列[模拟材料](claims/example.json)中的人、报告和链接均为虚构。

```sh
demo=docs/claims/example.json
python3 -m tools.claims "$demo" --author 甲 --topic jobs --as-of 2026-01-03 --clock archive
python3 -m tools.claims "$demo" --evidence report --as-of 2026-01-06
python3 -m tools.claims "$demo" --evidence report --format json
```

- 甲事前说 20%，报告发布后改为 45%。1 月 3 日已公开，5 日才入库。6 日研究方披露抽样偏差，当天对这一质疑的回应仍未知。7 日甲明确调回 30%。两次变化分别为 +25 和 −15 个百分点。
- 乙首次明确说明为何维持 15%。8 日报告撤回，不能把甲过去的 30% 当作撤回后的新判断。乙另谈 2040 年底的 40%，期限已变，不能和 2030 年底相减。
- 对同一报告，甲在另一项子命题上缺上下文，丙仅转发，丁只有团队署名，戊的归档不全。结果中逐项标明未知原因。

`--evidence` 使用原报告 ID，列出各版本、相关回应和它们引用的前序依据。`items` 保留时间线与定位，`responses` 按证据版本、作者、命题列出直接回应的键，能从键查回发布时间。勘误保留旧版及 `superseded_by`，同一回应只取当时可见的最新版本。若勘误删除或改换依据，反查旧报告仍可读到原文与修订记录。旧报告不再计入这条回应，若没有其他回应则标为 `citation_corrected`。若勘误已入库、依赖材料尚缺，旧版标为 `revision_incomplete`，不再计作当前回应，缺失材料不会提前显示。前序判断的勘误也会列出，变化幅度仍按当时明确引用的版本计算。转述只按最新可核的指向归类，不增加独立证据或改判次数。未知只表示这份样本未能证明回应。

按作者或命题筛选时，命中过的报告仍显示截止前可见的后续质疑和撤回。没有匹配对象的后续版本只列报告本身的信息，不推断该作者已经回应，也不展开该版本的其他转述。

## 从来源重建

1. 从[日期归档](../posts/README.md)、[对话阅读器](reply-chain.md)或[文章目录](../articles/README.md)定位原文和上下文。核对作者、时区、版本与归档记录。可把固定 Git 提交、路径和行号写进定位。先检查原文，再人工标注，避免把转发或机构结论归给个人。
2. 复制一个样本的结构。真实来源用 `synthetic: false`，模拟数据单独存放。每条 `records` 记录都有稳定的 `id`、从 1 连续递增的 `version`、`kind`、`published`、`archived`、`url`、`locator` 和 `summary`。时间都须带时区。保留每版的首次入库时间。另有新材料时追加对应版本或新记录，不回填旧版。未知时间先待核，不能用推文日期冒充首次归档时间。
3. 用 `id@版本` 明确引用当时可见的记录。原样重复行自动去重，同键冲突、错引其他作者的前序判断或引用未来材料会报错。给一个实际的新判断分配新 ID，单纯修订原文才沿用旧 ID。
4. 在固定的 Git 提交上再次运行相同命令即可重建结果。输出不作为原始数据回灌。原始归档可单独使用。工具检查记录结构和引用关系，原文含义、时间来源、来源相互独立性仍需人工核对。

| 类型 | 如何填写 |
| --- | --- |
| `claim` 判断 | `author`、`topic`、`definition`、`scope`、`horizon` 确定对象。用 `action` 区分最早收录的判断 `initial`、有理由维持 `maintain`、修正 `revise`、反向调整 `reverse`、撤回 `retract`。后四项要有 `previous` 和 `reason`，明确回应一份报告时填 `evidence`。 |
| `evidence` 证据 | `status` 取 `published`、`challenged` 或 `withdrawn`。每个 `targets` 项列出作者、命题与证据方向 `direction`，可填 `supports`、`weakens`、`mixed`、`unknown`。已知缺口用 `gap` 标明 `missing_context`、`incomplete` 或 `team`。方向由材料标注，不能代表当事人接受。 |
| `reference` 转述 | 用 `author` 记录转述者，`ref` 指向原始证据或判断。多篇帖子转述同一研究时复用同一原始键。 |

判断的 `confidence` 保留原始置信表述。原文明确给出数字时才成对填写 `value` 与 `unit`。同一作者、命题、定义、范围、期限、单位均一致且未撤回判断时才能算差。百分数按 0 到 100 输入，`pp` 表示百分点。将比较基准和条件写入范围，例如把任务被替代与所有新旧职业的净就业变化分开。

事前假设和改判条件分别用 `assumptions`、`condition`。事后归纳用 `retrospective`，须附在事后材料中。明确认错用 `acknowledgment`。有公开出处才能填写利益关系 `interests`、当事人披露的代价 `cost` 与同类论证对照 `comparison`。缺证据就留空，不推断私人动机或给人打分。
