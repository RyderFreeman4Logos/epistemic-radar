# Summary

RMUX 是一款面向智能体时代的现代 Rust 终端复用器。提供兼容 tmux 的 CLI、守护进程支撑的 SDK 及原生 Ratatui 集成，支持会话分离、脚本化与状态检查。内置混合后量子端到端加密的 Web 分享功能，跨平台原生运行。提供官方 Python SDK 与终端自动化示例，适用于多智能体编排与终端浏览器镜像等场景。

Source: https://github.com/Helvesec/rmux/blob/main/README.zh-CN.md


---

**面向智能体时代的通用 Rust 终端复用器：可分离、可脚本化、可检查，提供兼容 tmux 的 CLI、由守护进程支撑的 SDK，以及原生 Ratatui 集成。**

[English](/Helvesec/rmux/blob/main/README.md) · [Français](/Helvesec/rmux/blob/main/README.fr.md) · 简体中文 · [日本語](/Helvesec/rmux/blob/main/README.ja.md)



Note

RMUX 现在包含通过静态前端实现的混合后量子、端到端加密 Web 复用能力。可在[仓库 Web Share 文档](/Helvesec/rmux/blob/main/docs/web-share.md)中了解更多。

RMUX 现在提供官方 Python SDK：[librmux](https://github.com/Helvesec/rmux-python/)。

功能请求或问题反馈可提交到 [issues](https://github.com/Helvesec/rmux/issues)。

RMUX 是一个现代、异步、类型化的 Rust **复用器**，在 macOS、Linux 和 Windows 上原生提供 90 多条 tmux 命令，无需 WSL。

它提供公共 Rust SDK 和原生 Ratatui 集成。

它可以从 CLI 使用，把会话分享到浏览器，也可以从 Rust 驱动。

一些简短、真实的例子，展示 RMUX 可以用来做什么。

|


**多智能体编排**≃ 514 行

![Agent Broadcast Arena 演示预览](https://camo.githubusercontent.com/785dba827dc192936b28fcc5dd5dc3831cdac04f1e470577fe3296cf6b5a4549/68747470733a2f2f726d75782e696f2f64656d6f732f64656d6f2d62726f6164636173742e706e67)

**Agent Broadcast Arena**≃ 2,171 行![Mini-Zellij 演示预览](https://camo.githubusercontent.com/a14818e0f85454a84d62a58ade6e03779e005f3fbb2684d68d207236e86f812a/68747470733a2f2f726d75782e696f2f64656d6f732f64656d6f2d7a656c6c696a2e706e67)

**Mini-Zellij**≃ 944 行![终端浏览器镜像演示预览](https://camo.githubusercontent.com/4cb86e62375ff92633b01f088df145182c233f9311937c16af5defde93155fef/68747470733a2f2f726d75782e696f2f64656d6f732f64656d6f2d6d6972726f72696e672e706e67)

**终端 <> 浏览器镜像**≃ 649 行![Playwright 测试演示预览](https://camo.githubusercontent.com/c0fd60853f2320a5b03222b6e8c2a0ce4fe66ab6df71e9d712df049612513e22/68747470733a2f2f726d75782e696f2f64656d6f732f64656d6f2d706c61797772696768742e706e67)

**Playwright 测试**≃ 1,495 行RMUX 可以在浏览器中分享 pane 或 session，创建 pane，调整 split 大小，并让终端执行保持在本地。

```
# 在 loopback 上启动本地 Web Share
rmux web-share
# 分享一个命名 session
rmux new-session -d -s work
rmux web-share -t work
# 分享到 localhost 之外
rmux web-share --tunnel-provider localhost-run
```

可以使用 tunnel provider，接入自己的 ingress，或把静态前端部署在自己的域名上。

有用入口：

macOS 和 Linux 预构建二进制：

`curl -fsSL https://rmux.io/install.sh | sh`

macOS Homebrew：

`brew install rmux`

Linux 软件包：

```
sudo install -d -m 0755 /etc/apt/keyrings
curl -fsSL https://packages.rmux.io/debian/rmux.asc | sudo tee /etc/apt/keyrings/rmux.asc >/dev/null
echo "deb [signed-by=/etc/apt/keyrings/rmux.asc] https://packages.rmux.io/debian stable main" | sudo tee /etc/apt/sources.list.d/rmux.list >/dev/null
sudo apt update
sudo apt install rmux
```

Windows PowerShell 预构建二进制：

`irm https://rmux.io/install.ps1 | iex`

Windows Scoop：

```
scoop bucket add rmux https://github.com/Helvesec/scoop-rmux
scoop install rmux
```

Windows WinGet：

`winget install rmux`

Windows Chocolatey：

`choco install rmux`

直接下载和 SHA256 校验和可在 [v0.6.1 GitHub Release](https://github.com/helvesec/rmux/releases/tag/v0.6.1) 找到。

使用 Cargo 从 crates.io 安装：

`cargo install rmux --locked`

从本地 checkout 安装：

`cargo install --path . --locked`

Rust 应用：

```
cargo add rmux-sdk
cargo add ratatui-rmux
```

完整 RMUX 文档可在 [rmux.io/docs](https://rmux.io/docs/) 查看。

其中包括[安装指南](https://rmux.io/docs/get-started/)、[CLI 参考](https://rmux.io/docs/cli/)、[SDK 示例](https://rmux.io/docs/examples/)、[终端自动化示例](https://rmux.io/docs/examples/#/terminal-playwright)，以及 [API 文档](https://rmux.io/docs/api/)。

```
rmux new-session -d -s work
rmux split-window -h -t work
rmux send-keys -t work 'echo "hello from rmux"' Enter
rmux attach-session -t work
```

查看本地命令帮助：

```
rmux list-commands
rmux new-session --help
rmux split-window --help
```

```
[dependencies]
rmux-sdk = "0.6"
tokio = { version = "1", features = ["rt-multi-thread", "macros"] }
```

```
use std::time::Duration;
use rmux_sdk::{
EnsureSession, EnsureSessionPolicy, Rmux, SessionName, TerminalSizeSpec,
};
#[tokio::main]
async fn main() -> rmux_sdk::Result<()> {
let rmux = Rmux::builder()
.default_timeout(Duration::from_secs(5))
.connect_or_start()
.await?;
let session_name = SessionName::new("work").expect("valid session name");
let session = rmux
.ensure_session(
EnsureSession::named(session_name)
.policy(EnsureSessionPolicy::CreateOrReuse)
.detached(true)
.size(TerminalSizeSpec::new(120, 32)),
)
.await?;
let pane = session.pane(0, 0);
pane.send_text("printf 'ready\\n' && sleep 1\n").await?;
pane.wait_for_text("ready").await?;
let snapshot = pane.snapshot().await?;
println!("{}x{}", snapshot.cols, snapshot.rows);
Ok(())
}
```

```
use ratatui::{buffer::Buffer, layout::Rect, widgets::Widget};
use ratatui_rmux::{PaneState, PaneWidget};
use rmux_sdk::PaneSnapshot;
fn render(snapshot: PaneSnapshot, area: Rect, buffer: &mut Buffer) {
let state = PaneState::from_snapshot(snapshot);
PaneWidget::new(&state).render(area, buffer);
}
```

`rmux`

把 shell、session、window、pane 和 PTY process 保留在本地 daemon 中。本地 client 使用 IPC。Web Share 是显式的浏览器访问：daemon 通过端到端加密的 WebSocket 暴露选中的 pane 或 session，而执行仍留在你的机器上。

| Crate | 角色 | 发布状态 |
|---|---|---|
`rmux-types` |
共享的跨平台低层值类型 | 公开 |
`rmux-proto` |
分离式 IPC DTO、帧格式、适合 wire 传输的错误 | 公开 |
`rmux-os` |
小型 OS 边界辅助工具 | 公开 |
`rmux-ipc` |
本地 IPC endpoint 和传输 | 公开 |
`rmux-sdk` |
由守护进程支撑的 Rust SDK | 公开 |
`ratatui-rmux` |
Ratatui 集成组件 | 公开 |
`rmux-pty` |
PTY 分配、resize、子进程控制 | 支持 crate |
`rmux-core` |
session、pane、layout、format、hook、buffer | 支持 crate |
`rmux-server` |
Tokio 守护进程和请求分发 | 支持 crate |
`rmux-client` |
本地 IPC client 和 attach plumbing | 支持 crate |
`rmux` |
CLI 和隐藏的守护进程入口 | 公开二进制 |
`rmux-render-core` |
共享 snapshot 渲染核心 | workspace 内部 |

| 平台 | PTY 后端 | IPC 后端 | 默认 endpoint |
|---|---|---|---|
| Linux | Unix PTY | Unix socket | `/tmp/rmux-{uid}/default` |
| macOS | Unix PTY | Unix socket | `/tmp/rmux-{uid}/default` |
| Windows | ConPTY | 命名管道 | 每用户命名管道 |

在 Linux 和 macOS 上，RMUX 会从标准系统和用户位置读取 `.rmux.conf`

：

`/etc/rmux.conf`

`~/.rmux.conf`

`$XDG_CONFIG_HOME/rmux/rmux.conf`

`~/.config/rmux/rmux.conf`


在 Windows 上，RMUX 也会读取 `.rmux.conf`

，位置如下：

`%XDG_CONFIG_HOME%\rmux\rmux.conf`

`%USERPROFILE%\.rmux.conf`

`%APPDATA%\rmux\rmux.conf`

`%RMUX_CONFIG_FILE%`


当 RMUX 使用默认配置搜索启动，并且没有加载任何 RMUX 配置文件时，它可以读取经过过滤的
`tmux.conf`

作为迁移回退。通过 `-f`

显式指定配置文件时，不会使用这个回退。

回退查找位置：

- Linux 和 macOS：
`/etc/tmux.conf`

、`~/.tmux.conf`

、`$XDG_CONFIG_HOME/tmux/tmux.conf`

、`~/.config/tmux/tmux.conf`

- Windows：
`%XDG_CONFIG_HOME%\tmux\tmux.conf`

、`%USERPROFILE%\.tmux.conf`

、`%APPDATA%\tmux\tmux.conf`


导入范围刻意保持很窄：RMUX 只保留已支持的静态配置项和取消按键绑定，
并跳过 tmux 按键绑定、环境或终端能力修改、插件用户配置项、hooks、
shell 命令、命令块、条件块、`#(cmd)`

这样的格式任务、
递归 `source-file`

条目，以及不支持的配置项，而不是执行它们。
设置 `RMUX_DISABLE_TMUX_FALLBACK=1`

可以完全禁用该回退。
回退文件按尽力原则读取；非普通文件和超过 1 MiB 的文件会被忽略。

RMUX 可以配合会查询终端能力的 shell 使用，包括 fish。它会响应终端属性查询， 并处理 Escape 键的时序，因此 fish prompt 和按键序列可以在 RMUX pane 中正常工作。

Kitty 图形透传可用于支持 Kitty 图形协议的外层终端，包括 Kitty、Ghostty 和 WezTerm。 该功能需要显式开启：

`set -g allow-passthrough on`

如果你的终端支持 Kitty 图形，但没有被自动检测到，可以添加终端能力覆盖：

`set -as terminal-features 'xterm-kitty:kitty-graphics'`

在 Windows 上，如果系统支持，RMUX 会启用现代 ConPTY 透传模式。排查问题时可以设置
`RMUX_CONPTY_NO_PASSTHROUGH=1`

来禁用该后端模式。

该工作区设计为可从源码使用锁定依赖进行检查：

```
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked --no-fail-fast
```

额外的本地检查：

```
scripts/cfg-check.sh
scripts/unsafe-check.sh
scripts/no-network-in-runtime.sh
scripts/check-platform-neutrality.sh
scripts/ratatui-rmux-budget.sh
scripts/verify-package.sh
```

发布产物检查由以下脚本驱动：

```
scripts/release-local.sh
scripts/package-unix.sh
```

上层 crate 使用 `#![forbid(unsafe_code)]`

。OS 和终端边界代码被隔离在较低层运行时 crate 中。

RMUX 采用双许可证，可任选其一：