# OpenFang v1.0.0 配置指南 (Configuration)

OpenFang 使用 `config.toml` 文件来管理其核心设置。该文件通常位于 `~/.openfang/` 目录下，并支持通道适配器的热重载功能。

## 1. 初始化
使用 `openfang init` 命令可以快速搭建工作区并生成默认配置文件。

## 2. 核心设置示例
以下是一个标准的 `config.toml` 配置片段：

```toml
[server]
host = "0.0.0.0"
port = 4200

[agents.defaults]
model = "gpt-4o" # 智能体默认使用的模型
max_tokens = 8192

[security]
wasm_sandbox = true # 启用 WASM 沙箱
audit_trail = true   # 启用审计追踪
```

## 3. 热重载
OpenFang 的架构允许在不重启主进程的情况下，动态更新通道适配器的配置，这对于生产环境下的实时调整至关重要。

---
*文档版本：v1.0.0*
*更新日期：2026年3月6日*
