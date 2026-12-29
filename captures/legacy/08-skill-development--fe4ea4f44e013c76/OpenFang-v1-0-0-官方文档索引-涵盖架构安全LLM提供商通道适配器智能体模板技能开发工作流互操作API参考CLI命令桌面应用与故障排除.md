# OpenFang v1.0.0 官方文档索引

欢迎查阅 OpenFang v1.0.0 的全量中文技术文档。OpenFang 是一个基于 Rust 开发的、高性能且安全的智能体操作系统（Agent OS）。

## 📖 文档目录

### 第一部分：核心入门
- [01-入门指南 (Introduction)](01-introduction.md) - 项目概述与快速上手。
- [02-架构详解 (Architecture)](02-architecture.md) - 内核设计、"Hands" 机制与技术规格。
- [03-配置指南 (Configuration)](03-configuration.md) - `config.toml` 配置与工作区初始化。

### 第二部分：核心机制
- [04-安全白皮书 (Security)](04-security.md) - WASM 沙箱、污点追踪与 16 层安全防护。
- [05-LLM 提供商支持 (LLM Providers)](05-llm-providers.md) - 多供应商路由、智能降级与成本跟踪。
- [06-通道适配器 (Channel Adapters)](06-channel-adapters.md) - 社交与协作平台集成（Twitter, Discord, Slack 等）。

### 第三部分：开发与进阶
- [07-智能体模板 (Agent Templates)](07-agent-templates.md) - 30+ 预置模板与四层性能划分。
- [08-技能开发 (Skill Development)](08-skill-development.md) - "Hands" 开发流程与 `SKILL.md` 规范。
- [09-工作流 (Workflows)](09-workflows.md) - 任务编排、自动化计划与状态持久化。
- [10-MCP 与 A2A (Interoperability)](10-mcp-a2a.md) - 模型上下文协议与智能体间自主协作。

### 第四部分：技术参考
- [11-API 参考 (API Reference)](11-reference-api.md) - REST/WS 接口与 OpenAI 兼容性说明。
- [12-CLI 命令参考 (CLI Reference)](12-reference-cli.md) - 命令行工具使用详解。
- [13-桌面应用指南 (Desktop App)](13-desktop-apps.md) - 基于 Tauri 2.0 的可视化管理工具。
- [14-故障排除 (Troubleshooting)](14-troubleshooting.md) - 常见问题排查与升级建议。

---

*文档整理于：2026年3月6日*
*适用版本：v1.0.0 Stable*
