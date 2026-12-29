# OpenFang v1.0.0 故障排除 (Troubleshooting)

汇总了在开发和运行 OpenFang 过程中常见的技术问题及解决方案。

## 1. 常见问题排查

| 现象 | 解决方法 |
| :--- | :--- |
| **智能体陷入死循环** | OpenFang 内置 **Loop Guard** 机制。请检查 `HAND.toml` 中的 `max_iterations` 配置是否合理。 |
| **WASM 内存溢出 (OOM)** | 默认沙箱内存为 256MB。可在配置中通过 `[security.wasm] memory_limit` 调高限制。 |
| **API 密钥无效** | 运行 `openfang doctor` 进行诊断。系统采用零化技术（Zeroization），请确保环境变量配置正确。 |
| **MCP 服务器连接失败** | 检查 MCP 服务器是否已启动，并确保协议版本与 OpenFang v1.0 匹配。 |
| **桌面端白屏或卡死** | 清理缓存目录 `~/.openfang/cache/gui` 后重启应用。 |

## 2. 升级建议
从 v0.x 升级至 v1.0.0 涉及重大架构调整，建议先备份 `openfang.db` 数据库，并重新执行 `openfang init` 进行初始化。

---
*文档版本：v1.0.0*
*更新日期：2026年3月6日*
