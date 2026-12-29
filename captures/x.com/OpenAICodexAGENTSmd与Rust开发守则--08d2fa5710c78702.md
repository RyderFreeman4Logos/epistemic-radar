# Summary

OpenAI公开了Codex项目的内部开发守则AGENTS.md，涵盖Rust编码规范、Sandbox安全红线、模块大小控制、测试策略及上下文管理。该文档强调技术债务防控与流程化治理，为Rust+AI基础设施开发提供高价值参考。作者同步分享了可自动生成同类配置文件的Skill工具，推荐开发者细读并实践。

Source: https://x.com/mylifcc/status/2069823617853182171?s=12


---

# @mylifcc
**lifcc**

OpenAI 把 Codex 项目的 AGENTS.md 公开在 GitHub 了！
这是他们 Rust 代码库（codex-rs）的内部开发守则，干货密度极高，包含代码风格、模块治理、测试策略、App-server API 设计、Model Context 管理等。
强烈推荐所有做 Rust + AI Infra 的人细读。

![image](https://pbs.twimg.com/media/HLl8XXBWsAAU_fr.jpg?name=orig)

---

Rust 编码铁律（高频规则）

Crate 必须以 codex- 前缀命名
format! 必须 inline 变量
强制执行 Clippy：collapsible_if、uninlined_format_args、redundant_closure_for_method_calls
避免用 bool 或模糊 Option 做参数（调用方容易看不懂），优先用 enum / newtype
必须传字面量时，用 /*param_name*/ 注释标注
match 必须 exhaustive，避免 _ 通配
新增 trait 一定要写清晰的 doc comment
优先原生 impl Future<Output = T> + Send（RPITIT），而不是 async_trait

---

Sandbox 安全红线（非常有意思）

永远不要新增或修改任何跟 CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR / CODEX_SANDBOX_ENV_VAR 相关的代码。

因为 Codex agent 运行在 sandbox 里，这些 env var 会被自动注入，用于让某些测试提前退出。现有代码已经适配了这个限制。

类似用 Seatbelt 时也会设置 CODEX_SANDBOX=seatbelt。 这体现了他们对 agent 执行环境安全的极致重视。

---

坚决抵制 codex-core 膨胀
codex-core 已经很大了，他们明确写着：resist adding code to codex-core！
新功能/概念引入前，必须先考虑：

是否有其他现有 crate 更合适？
是否应该新建一个 crate？

Review PR 时也要勇敢 push back。这种「技术债务防控」意识很强。

---

模块大小与可维护性（治本很狠）

目标：模块 < 500 LoC（不含测试）
文件接近 800 LoC 就必须拆分新 module
特别点名了几个高频核心文件（http://app.rs、http://chatwidget.rs、chat_composer.rs 等），要求保持专注
拆分时要把相关 test 和类型文档一起移过去

他们把「大模块 = 代码腐化」这个问题解决在流程层面。

---

测试文化（非常务实）

Agent 逻辑改动 → 必须写 integration test（core/suite）
UI 改动 → 强制加 insta snapshot test，并 review snapshot 更新
测试模块必须放独立 *_tests.rs，用 #[path = "..."] 声明
优先 assert_eq! 整个对象，而不是逐字段比
不要给静态值或已删除的逻辑写测试
推荐用 pretty_assertions

---

Model Context 管理规则（直接影响 Codex 能力）

Context 必须 incremental 构建，不能 rewrite history
所有注入 model 的 item 必须有 hard size cap（单条 < 10k tokens）
1k tokens 的新内容要特别 highlight，做 P0 review
必须实现 ContextualUserFragment trait

这些规则直接服务于缓存命中率、成本控制和行为一致性。

---

变更管理与 Code Review

单次 PR 改动尽量控制在 < 800 行，复杂逻辑 < 500 行
太大就拆成可独立 review 的阶段
大改前必须跑 just fix -p <project> 修 lint
改完自动跑 just fmt（不需要问）
Breaking change 要全面检查 app-server、CLI、config、session resume 等表面

流程化 + 工具化，把 review 负担降到最低。

---

我把这些设计思路做成了skill

如果你也想为自己的每个库做一个合理的优雅的agents.md
可以使用这个skill
https://github.com/majiayu000/spellbook/tree/main/skills/agentsmd-scaffold
直接说：

“用 agentsmd-scaffold 帮我为这个仓库生成符合 Codex CLI 最佳实践的 AGENTS.md”

---

它不瞎写：
• 先诊断你当前的 context 情况
• 必须先出计划 + 用你仓库真实命令填充的内容
• 只有你明确说 “apply” 或 “scaffold it” 才真正生成文件

严格 plan-first。
