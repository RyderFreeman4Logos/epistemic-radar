# Summary

本文介绍 Mesh-Proxy 架构蓝图与开发计划。项目基于 Rust 和 iroh，采用控制面星型加数据面网状 P2P 分离架构，通过 TOML 配置实现跨设备 TCP 和 Unix Socket 安全映射，无需 Root 权限。文章详细拆解五个阶段任务：CLI 与 Daemon 分离、节点注册鉴权、端口调度与路由广播、动态监听与热重载、P2P QUIC 流量转发及生命周期管理，并附避坑指南。


---

## Mesh-Proxy 架构蓝图与开发计划

## 📝 项目概述

本项目旨在开发一个基于 Rust 和 `iroh` 的轻量级、去中心化应用层端口转发与服务发现工具。 它采用 **控制面（星型）+ 数据面（网状 P2P）** 分离的架构。通过极其简单的 TOML 配置文件，实现跨设备的 TCP 端口和 Unix Socket 的安全 P2P 映射，无需 Root 权限，无需修改系统路由表，性能优于传统全量 Mesh VPN（如 Tailscale）。

## 🛠 技术栈

*   **核心语言:** Rust (2024 Edition)

*   **异步运行时:**`tokio` (高并发网络处理)

*   **P2P 网络层:**`iroh` (基于 QUIC 的 NAT 穿透、加密通信)

*   **CLI 解析:**`clap` (带 derive 宏), `inquire` (用于交互式终端提示)

*   **配置管理:**`toml_edit` (无损修改 TOML), `notify` (文件热重载), `serde`

*   **进程守护与 IPC:**`daemonize` (或类 Unix 系统的后台 fork 方案), `tokio::net::UnixListener` (用于本地 CLI 与 Daemon 的进程间通信)

*   **终端输出 / 接口:** 支持紧凑列表文本 (适配 Termux 等小屏) 与结构化 JSON 输出 (适配 AI Agent Skill 调用)

## 🗺️ 架构核心概念 (供开发人员阅读)

1.   **节点角色 (Roles):**

    *   **主节点 (Control Plane):** 负责维护节点白名单、校验接入凭证，维护全局可用端口池 (30000-39999)，分配端口，并向全网广播全局路由表。

    *   **边缘节点 (Data Plane):** 运行具体服务（模型、数据库等）的设备。

2.   **ALPN (应用层协议协商) 划分:**

    *   `b"mesh/ctrl"`: 用于控制面通信（注册服务、心跳检查、路由表下发）。

    *   `b"mesh/proxy"`: 用于数据面通信（实际的 TCP/Unix Socket 流量隧道转发）。

3.   **防爆破机制:** 每个边缘节点默认最多允许对外广播 5 个服务，超出部分将被主节点拒绝。主节点管理员可以通过子命令（例如 `mesh-cli quota set <node_name> 10`）调高特定节点的允许数量。

4.   **本地 C/S 架构 (类 Tailscale UX):** 核心网络功能默认在后台以守护进程（Daemon）运行。前端 CLI 工具仅作为交互客户端，通过本地的 Unix Domain Socket (如 `/tmp/mesh_proxy.sock`) 向后台 Daemon 发送指令（如查看状态、停止、暴露新服务）。

## 📅 里程碑与任务拆解 (Milestones)

### 第一阶段：后台守护进程与 CLI 骨架

**目标：** 搭建类 Tailscale 的 CLI 体验，实现前端命令行与后台守护进程的分离及通信。

*   **Task 1.1: 初始化项目与 CLI 路由**

    *   使用 `clap` 定义核心子命令：`start` (后台启动 daemon), `stop` (停止 daemon), `restart` (重启 daemon), `status` (查看状态), `expose` (添加服务), `accept` (主节点接受新节点)。

    *   支持通过命令行参数或环境变量指定节点角色（`--role control` 或 `--role edge`）。

*   **Task 1.2: 进程守护 (Daemonization) 与 本地 IPC**

    *   执行 `mesh-cli start` 时，程序使用类似 `daemonize` 的库 fork 到后台运行（脱离当前终端 session）。

    *   后台 Daemon 启动时，监听一个本地 Unix Domain Socket (如 `/var/run/mesh_proxy.sock` 或 `~/.local/state/mesh_proxy.sock`)。

    *   CLI 的后续所有命令（`status`, `stop` 等），本质上都是向这个本地 Socket 发送结构化请求（例如 JSON 格式），由 Daemon 执行后返回结果。

*   **Task 1.3: 节点初始化与交互式命名**

    *   编写 `IrohNode` 封装结构体。使用 `iroh::Endpoint` 启动节点。

    *   边缘节点首次执行 `start` 时，触发交互式配置：读取当前主机名作为默认节点名，并询问用户是否修改。确认后将节点名称固化到本地配置中。

*   **Task 1.4: 反向鉴权与节点注册 (Security First)**

    *   边缘节点初始化后，生成包含自身公钥和路由信息的 Ticket，并在终端打印出一条需在主节点执行的授权命令（例如：`mesh-cli accept --ticket <TICKET> --name <NODE_NAME>`）。

    *   管理员将该命令复制到主节点执行。主节点解析 Ticket，将该边缘节点的 NodeId 加入信任白名单，并建立初始信任关系。

### 第二阶段：控制面 - 端口调度与路由广播

**目标：** 实现主节点的“端口分配局”逻辑，确保全网端口不冲突。

*   **Task 2.1: 定义控制面通信协议 (Message Enum)**

    *   使用 `serde` 序列化/反序列化。定义如 `RegisterService`, `PortAssigned`, `RouteTableUpdate`, `Ping` 等消息体。

*   **Task 2.2: 主节点状态机 (State Manager)**

    *   在主节点内存中维护三个关键结构：

        1.   节点白名单与配额: `HashMap<NodeId, NodeInfo>`。

        2.   可用端口池: `HashSet<u16>` (初始化为 30000-39999)。

        3.   全局路由表: `HashMap<u16, RouteEntry>`。

*   **Task 2.3: 动态分配逻辑**

    *   处理边缘节点的 `RegisterService` 请求。校验配额。

    *   从端口池中分配空闲端口。处理边缘节点上报的端口占用 (Bind Error) 冲突，标记脏端口并重新分配。

*   **Task 2.4: 路由表广播**

    *   每当有节点上线、掉线或新增服务时，主节点主动向所有在线边缘节点发送 `RouteTableUpdate` 消息。

### 第三阶段：边缘节点 - 动态监听与配置热重载

**目标：** 边缘节点能读取 TOML，并根据主节点下发的路由表动态绑定本地端口。

*   **Task 3.1: TOML 读写与 IPC 唤醒**

    *   实现 `mesh-cli expose ...` 子命令。使用 `toml_edit` 修改 `config.toml` 中的 `[[services]]` 数组。

    *   **交互流程：** CLI 修改完文件后，通过本地 IPC Socket 通知后台 Daemon 重新加载配置（或者依赖下面的 `notify` 自动发现）。

*   **Task 3.2: 配置文件热监听 (Hot-Reload)**

    *   使用 `notify` 库在 Daemon 中监听 `config.toml` 的修改事件。

    *   文件变动后，Daemon 重新读取配置，并向主节点发送更新后的服务列表。

*   **Task 3.3: 动态端口/Socket 监听器池**

    *   接收到主节点的 `RouteTableUpdate` 后，边缘节点需要对比新旧路由表。

    *   动态地 `spawn` 新的 `tokio::net::TcpListener` 或 `tokio::net::UnixListener`，使用 `tokio::select!` 或任务句柄映射 (`HashMap<u16, JoinHandle>`) 管理生命周期。

### 第四阶段：数据面 - P2P QUIC 流量转发

**目标：** 实现真正的应用层流量劫持和点对点透明传输。**(核心难点)**

*   **Task 4.1: 拦截与寻址**

    *   当本地动态监听器收到连接时，通过查阅本地缓存的全局路由表，找到目标 NodeId。

*   **Task 4.2: 发起 P2P 直连**

    *   调用 `iroh_endpoint.connect(target_node_id, b"mesh/proxy").await`。通过 `open_bi()` 开启双向流。

*   **Task 4.3: 流量泵送 (Traffic Pumping)**

    *   使用 `tokio::io::copy_bidirectional` 将本地的 Tcp/Unix 流与 Iroh 的 `(SendStream, RecvStream)` 进行桥接。

*   **Task 4.4: 目标节点接收与解包**

    *   目标节点监听 ALPN 为 `mesh/proxy` 的连接。在本地使用 `TcpStream::connect` 或 `UnixStream::connect` 连接到真实的本地服务，再次使用 `copy_bidirectional` 转发。

### 第五阶段：生命周期管理与 UI 优化

**目标：** 提供优雅的监控界面，实现进程的平滑重启与退出。

*   **Task 5.1: 实现 Daemon 生命周期管理 (`stop`, `restart`)**

    *   `stop`: CLI 通过 IPC 向 Daemon 发送关闭指令。Daemon 收到后，执行优雅退出（关闭本地监听器、断开 Iroh 连接、清理 `/tmp` 下创建的 Socket 文件），然后 `std::process::exit(0)`。

    *   `restart`: CLI 调用 `stop` 等待 Daemon 退出，随后再次拉起新的 Daemon 进程。

*   **Task 5.2: 状态输出 (`status`, `quota`)**

    *   CLI 向 Daemon 拉取内存中的路由表和各服务延迟数据。

    *   实现**紧凑的纯文本列表输出**，适配小屏幕终端（如 Android Termux），避免宽表格造成的换行错乱（例如：`[ONLINE] llama3_api (Node: node_gpu1) -> :32553`）。

    *   增加 `--output json` 参数，直接输出结构化 JSON 数据。

*   **Task 5.3: 断线重连与自愈**

    *   如果主节点宕机，边缘节点需要进入重试循环。主节点恢复后，边缘节点重新发送服务注册信息（无状态恢复）。

## 避坑指南 (Tips)

1.   **本地 IPC 安全性:** 负责本地通信的 Unix Socket 文件（如 `/tmp/mesh_proxy.sock`）的权限必须严格限制为当前用户（如 `chmod 600`），防止同机器的其他恶意用户越权调用 `stop` 或篡改配置。

2.   **关于 `tokio` 的阻塞:** 永远不要在 async 环境中执行耗时的 CPU 密集操作或同步 IO（比如直接用 `std::fs::read_to_string` 读大文件），这会饿死其他网络任务。TOML 读取虽快，但也建议在启动时或通过 `tokio::fs` 处理。

3.   **优雅退出 (Graceful Shutdown) 与信号处理:** 除了通过 CLI 发送 `stop`，Daemon 还需要监听系统信号（`SIGTERM`，`Ctrl+C`），在退出时清理掉创建的纯数字 Unix Socket 文件 (`/tmp/mesh_proxy/*.sock`)，否则下次启动会报 `Address already in use`。可以使用 `tokio::signal` 来捕获系统信号。

4.   **QUIC Stream 不是 TCP:** QUIC stream 是极其轻量级的，创建成本极低。不要试图自己写连接池去缓存 Stream，直接随用随开 (`open_bi`)。
