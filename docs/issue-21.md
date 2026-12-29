# 两条同级回复的采集与发布记录

[#21](https://github.com/RyderFreeman4Logos/epistemic-radar/issues/21) 涉及两条同级回复。下表均为 2026 年洛杉矶时间。12 月 28 日的两个起点分别发布于 18:08:55 和 18:26:24。直到 [18:51 的日档](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/483ce0ba0b93dad685d715f2145b4bcd30ec174c/posts/2026-12-28.md) 仍缺七条记录。

| 帖子 ID | 日期 | 首次可核的本地正文 | 首次导出 | 首次推送 | 远端核验 |
| --- | --- | --- | --- | --- | --- |
| [2137732563938824497](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9902) | 12-28 | 18:52:37 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137736965613092993](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9961) | 12-28 | 18:52:32 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137731453131890884](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9911) | 12-28 | 18:52:43 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137727629046493273](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9924) | 12-28 | 18:52:48 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137696346585129122](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9942) | 12-28 | 18:52:53 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137694781111513242](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/94cb7db99ab463cfdc0196390b90ab4a33e4306c/posts/2026-12-28.md#L9950) | 12-28 | 18:52:58 | 19:03:00 | 19:03:02 | 19:03:03 |
| [2137693482789593392](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/5dd75b394155c593a97c98e2be5de47735ba8940/posts/2026-12-28.md#L9961) | 12-28 | 19:04:01 | 19:15:18 | 19:15:20 | 19:15:20 |
| [2137623569748144587](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/b4ccccb621572d586e59353b3adb97904a96c35d/posts/2026-12-28.md#L8311) | 12-28 | 15:52:34 | 16:19:32 | 16:19:41 | 16:19:41 |
| [2134305189322441081](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/a7da6451a402f56f5a358d836e2a4ba0ea1a96e6/posts/2026-12-19.md#L7543) | 12-19 | 09:05:37 | 09:15:35 | 09:15:37 | 未单独记录 |
| [2134301143689822592](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/a7da6451a402f56f5a358d836e2a4ba0ea1a96e6/posts/2026-12-19.md#L7452) | 12-19 | 09:04:54 | 09:15:35 | 09:15:37 | 未单独记录 |

12 月 19 日两条引用在 09:03:05 和 09:03:04 已有缺正文的记录，表中取首次成功单帖观察，导出与推送取发布日志。12 月 28 日的时间分别取已校验的单帖落盘时间或时间线页入库时间，以及发布回执。只能证明现存证据中的首次留存。推文自带的发布时间、单帖入库、账号首页检查、导出和推送各有不同的含义。

## 首页为何滞后

12 月 28 日该账号窗口的 17 次尝试中有 14 次 HTTP 500、一次分页预算用尽、一次中断。最后一次于 15:02:20 发起，续页返回 403，窗口耗尽重试预算。[重试策略](../tools/retry_timeline.py) 保留访问拒绝，未强制重新请求。403 无法说明该账号是否受保护。

仅 00:31:13 发起的请求取得了可验证的首页。14:50:46 的续页和 14:57:01 的重叠页均不能更新首页时间。两个起点经公开单帖核验后补录，其余节点按显式回复和引用关系读取。首轮补录后，作者最新归档发帖时间由 15:40:02 推进至 18:26:24，首页仍为 00:31:13。

[用两条分享链接复查](reply-chain.md#给程序读取)。共同父帖只出现一次，另有一条跨日引用分支。遍历完整度只针对可识别的上文关系，不能证明账号当天没有其他遗漏。
