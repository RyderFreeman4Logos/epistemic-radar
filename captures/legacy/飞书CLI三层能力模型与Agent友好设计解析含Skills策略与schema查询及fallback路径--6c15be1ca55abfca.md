# Summary

飞书CLI设计精巧，具备三层能力模型、agent友好命名、结构化输出协议、安全确认机制、身份权限隔离、业务策略Skills、schema查询、fallback探索路径、版本同步提示及面向Agent成功率的测试策略，值得开发者学习。


---

# @wquguru
**WquGuru🦀** | Fri May 15 02:29:17 +0000 2026

飞书CLI做得不错，设计的很精巧，三层能力模型，参数设计，还有配套的20+ skills都值得Agent开发者学习一下：

1. 三层能力模型

shortcut 高级命令 → service/resource/method 注册 API → api METHOD /open-apis/... 裸调用，逐级深入底层

高频任务走稳定 shortcut，复杂任务走 schema/API，没覆盖时还能降级到 raw API。能力边界不会因为没封装某接口就断掉。

2. 命令命名agent-friendly

shortcut 用 +agenda、+create、+freebusy、+messages-send 这种动作式命名，天然适合LLM，避免让 agent 直接猜底层 REST 参数，看这个调用例子就能发现非常精妙：lark-cli docs +create --title ... --markdown ...

3. 输出协议非常适合机器消费

成功/失败都包成结构化 envelope：ok、identity、data、error、meta、_notice。错误不是普通 stderr 文本，而是带 type/code/message/hint/risk，Agent一眼就能知道问题在哪里。

4. 安全不靠 prompt，而是靠 CLI 协议

它把命令标成 read | write | high-risk-write。高风险操作不带 --yes 会返回 confirmation_required，并带上 action/risk 详情。再配合 --dry-run，agent 可以先展示请求预览，再等用户确认。

5. 身份和权限是一等公民

通过--as user 和 --as bot，CLI 明确告诉 agent 两者差异：bot 看不到用户日历/云盘/邮箱，user 需要 OAuth 授权。缺权限时按身份给不同修复路径，天然对workspace/profile 隔离、身份切换、最小权限、审计友好的授权流程支持的比较友好。

6. Skills 不只是命令说明，而是操作策略

例如skills/lark-calendar/SKILL.md，写了很多业务判断：新建 vs 编辑日程、过去会议要去 vc 查会议记录、会议室必须先确认时间块、重复日程要定位 instance event_id。这样就把领域 SOP、坑点、安全规则、路由规则写进 skill，让 agent 少犯业务级错误。

7. schema

lark-cli schema <service.resource.method> 会列出参数、body、response、identity、scopes、CLI 示例。agent 在调用底层 API 前先 schema，减少猜参数。

8. fallback：未覆盖能力也有探索路径

lark-openapi-explorer skill 明确规定：先查现有 command，不够再去官方 llms.txt 文档层级找 API，最后用 lark-cli api 裸调。这相当于把能力发现也产品化了，而不是让 agent 胡乱 Web 搜。

9. CLI 和 Skills 版本绑定

JSON _notice.skills 会提示本地 skills 与 binary 不同步，并建议 lark-cli update。工具输出里主动暴露版本漂移，agent 在完成当前任务后也能提醒用户修复。

10. 测试策略围绕 agent 成功率

每条错误信息都会被 AI Agent 解析，还通过 dry-run E2E来专门验证 shortcut 生成的请求结构。