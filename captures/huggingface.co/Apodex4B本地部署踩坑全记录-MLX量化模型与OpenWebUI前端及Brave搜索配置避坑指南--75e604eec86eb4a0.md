# Summary

本文记录了在 Apple M5 芯片上本地部署 Apodex 4B 深度研究助手的全过程。作者使用 MLX 框架运行 8-bit 量化模型，搭配 Open WebUI 前端，并配置 Brave 搜索实现联网调研。文中详细复盘了模型下载、thinking 模式 token 不足、工具调用中断等四个典型故障及修复方案，最终实现了本地可用的 AI 研究助手。

Source: https://huggingface.co/collections/apodex/apodex-1


---

# @Pluvio9yte
**雪踏乌云**

## Apodex 4B 本地部署踩坑全记录，领取你私人的深度研究助手

> 硬件：Apple M5 / 16GB ｜ 系统：macOS 26.5 ｜ 日期：2025-06-24

端午节那会儿刷推特，意外刷到了一个最近比较火的面向深度研究的项目。

据说搞了一套多智能体并行检索的机制：子 Agent 各自去查，查回来之后有独立的 verifier 做交叉验证，结果汇入一个共享证据池再做全局判断。

说实话第一反应是——又是个噱头吧。但当时确实也没别的事了，正好写稿子前要调研一下，就想着试试。让它来调研一下我要的方案：

> 调研市面上好用的AI Agent 记忆系统，技术架构、存储后端、部署方式、开源策略做横向对比。每条结论附出处。

本来抱着玩一下的心态，结果返回的结果令我格外惊喜。

光别的不说，我之前确实没见过如此详细的信息搜集，居然分成了17个步骤，如此严谨的研究过程直接惊艳到我了：

 

 

更让我意外的是，团队还把模型权重开源了。Apodex 在 HuggingFace 上发布了四个规格：Apodex-1.0-4B-SFT 和更大的 Apodex-1.0-8B-SFT等，都是基于 Qwen3.5 基座做 SFT 微调而来，原生支持 thinking 推理模式和 tool calling。

我最终选择了 4B-SFT 的 MLX 8-bit 量化版（dotyerts/Apodex-1.0-4B-SFT-mlx-8Bit）。理由很简单：

- 8-bit 量化后仅 4.2GB，我的 M5 芯片总共 16GB 内存，跑起来绰绰有余，还能同时开浏览器、编辑器

- MLX 格式专为 Apple Silicon 优化，Apple 官方框架，推理速度比 GGUF 在 Mac 上快一大截

- 4B 参数日常问答完全够用，又不是让它写代码，调研总结、信息整合这些任务 4B 足以胜任

正好最近我想研究一下本地部署大模型。

我心里想的是：要是能给本地部署一个这样的研究助手，调研之类的活兴许以后全都能交给他了。

哦忘了说了，开源地址为，https://huggingface.co/collections/apodex/apodex-1

感兴趣的朋友们都可以去试试。权重也都在hf上开源了，废话不多说，进入实战配置环节。

## 一、本地部署框架设计

整个本地部署方案由两层组成，架构非常简单：

模型服务层：mlx_lm

mlx_lm 是 Apple 官方推出的 MLX 模型推理工具，专门为 Apple Silicon（M 系列芯片）优化。它提供标准的 OpenAI-compatible /v1/chat/completions 接口，意味着任何兼容 OpenAI API 的前端工具都能直接对接。

选择 MLX 而非 llama.cpp / Ollama 的原因：MLX 直接调用 Metal Performance Shaders 和 AMX（Apple Matrix Coprocessor），在 Mac 上的推理延迟明显低于 GGUF 方案。同样是 4B 模型，MLX 的 prefill 速度快约 30-50%。

前端层：Open WebUI

Open WebUI 是一个自托管的 AI 聊天前端，界面和 ChatGPT 几乎一样。它支持：

- 对接任意 OpenAI-compatible 后端（填个 URL 就行）

- 内置联网搜索能力（Brave Search / SearXNG / Google PSE 等）

- 对话记录本地持久化（SQLite）

- 管理员面板，支持模型参数细粒度调节

两个服务各占一个端口，通过 HTTP API 通信，部署和维护都非常轻量。

## 二、环境准备

## 2.1 Python 虚拟环境

所有 Python 依赖安装在共享 venv 中：

> [bash]
VENV="$HOME/.local/share/apodex-env"
python3 -m venv "$VENV"
source "$VENV/bin/activate"

## 2.2 核心依赖

包 版本 用途    mlx-lm 0.31.3 Apple Silicon 模型推理   mlx - MLX 底层框架（自动安装）   open-webui 0.9.6 聊天前端界面

安装命令：

> [bash]
pip install mlx-lm open-webui

## 2.3 模型下载

模型托管在 HuggingFace，通过 mlx_lm 首次启动时自动下载到本地缓存：

> ~/.cache/huggingface/hub/models--dotyerts--Apodex-1.0-4B-SFT-mlx-8Bit/
├── model.safetensors          # 4.2GB，8-bit 量化权重
├── config.json                # 模型架构配置
├── tokenizer.json             # 19MB，词表
├── tokenizer_config.json      # 含 tool_parser_type: "qwen3_coder"
├── chat_template.jinja        # 对话模板（thinking + tool calling）
└── README.md

到这里开始，才算是教学等真正开始，卡了我两天的坑，给大伙一次性讲清楚。

## 🔴 坑 0：模型下载——一套连环坑

模型文件 4.2GB，托管在 HuggingFace。下载阶段踩到的坑比运行阶段还多。

坑 0.1：HF 镜像抽风，速度归零

一开始设了 HF_ENDPOINT=https://hf-mirror.com 走国内镜像。但镜像时不时挂掉——不是下载慢，是直接 0 bytes/s，连接建立后没有任何数据传输。换成直连 HuggingFace，反而稳定在 800 KB/s 左右。结论：镜像快的时候确实快，但挂了比直连更折腾人。建议优先直连，挂了再切镜像，别一上来就写死镜像地址。

> [python]
# 不推荐：写死镜像
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

# 推荐：先直连，下载失败再手动设镜像重试

坑 0.2：残留 .lock 文件阻塞重试

HF 下载中断后，缓存目录里会残留 .lock 文件。下次启动时 mlx_lm 检测到 lock 文件还在，认为「有另一个进程正在下载这个模型」——直接拒绝启动，不报错也不重试，就干等着。表现就是服务一直起不来，日志里没有任何错误信息。

实际情况是这个 lock 文件来自上一次失败的下载，根本没有活跃进程持有它。

> [bash]
# 清理全部残留 lock 文件
find ~/.cache/huggingface -name "*.lock" -delete

> ⚠️ 这个命令只在确认没有活跃下载进程时执行。如果你确实有另一个窗口在下载模型，删 lock 会导致两个进程竞争写入同一个缓存。

坑 0.3：代理 SSL 证书错误

走公司/VPN 代理时，HTTPS 连接可能被中间人证书拦截。HuggingFace 的客户端库默认会做严格的证书校验，导致 [SSL: CERTIFICATE_VERIFY_FAILED] 错误。

> [bash]
# 临时绕过（仅限代理环境）
export HF_HUB_DISABLE_SSL_VERIFY=1

> ⚠️ 这个环境变量会禁用所有 HuggingFace 连接的 SSL 验证，理论上存在中间人攻击风险。仅在确认是代理证书问题且短时间内使用时设置。下载完成后建议 unset HF_HUB_DISABLE_SSL_VERIFY。

坑 0.4：脚本重复下载已完成的文件

下载中途做了个后台脚本 apodex-download，用 hf download 命令托管下载过程。脚本没有检查文件是否已存在——每次启动都重新触发 hf download。模型已经下好了，脚本又跑了一遍，浪费带宽和时间。

后来加了存在性检查：

> [bash]
# 修复：先检查模型目录是否已存在完整文件
MODEL_DIR="$HOME/.cache/huggingface/hub/models--dotyerts--Apodex-1.0-4B-SFT-mlx-8Bit"
if [ -f "$MODEL_DIR/snapshots/*/model.safetensors" ]; then
 echo "模型已下载，跳过"
 exit 0
fi

最后干脆把脚本重命名为 apodex，去掉 -download 后缀——因为它的职责不只是下载，还包括启动、状态检查、停止。

汇总：下载阶段避坑清单

序号 坑 解法    0.1 镜像挂掉 → 0 bytes/s 先直连，失败再切镜像   0.2 残留 .lock → 拒绝启动 find ~/.cache/huggingface -name "*.lock" -delete   0.3 代理 SSL 报错 HF_HUB_DISABLE_SSL_VERIFY=1（临时）   0.4 脚本重复下载 加文件存在性检查

## 三、服务管理脚本

## 3.1 apodex 模型管理脚本

将以下脚本保存为 ~/.local/bin/apodex，并赋予执行权限 chmod +x ~/.local/bin/apodex。

> [bash]
#!/bin/bash
# apodex — Apodex 4B SFT 本地模型管理
# 用法: apodex start|status|stop
set -e
export PATH="$HOME/.local/bin:$PATH"

MODEL_ID="dotyerts/Apodex-1.0-4B-SFT-mlx-8Bit"
VENV="$HOME/.local/share/apodex-env"
LOG="/tmp/apodex.log"
PORT=8888
MAX_TOKENS=262144  # 模型 max_position_embeddings 硬上限，实际无限制

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

is_running() { lsof -i :$PORT 2>/dev/null | grep -q LISTEN; }

cmd_start() {
 if is_running; then
 echo -e "${GREEN}✅ Apodex 已在运行${NC}  (:$PORT)"
 echo "聊天: http://127.0.0.1:3000"
 return
 fi

 source "$VENV/bin/activate"
 export HF_HUB_DISABLE_SSL_VERIFY=1

 echo "启动 Apodex 4B SFT (max_tokens=$MAX_TOKENS) ..."
 nohup mlx_lm server \
        --model "$MODEL_ID" \
        --host 127.0.0.1 \
        --port $PORT \
        --max-tokens $MAX_TOKENS \
        > "$LOG" 2>&1 &
    PID=$!
 echo "PID: $PID"

 # 轮询等待服务就绪，最多等 3 分钟
 for i in $(seq 1 90); do
 sleep 2
 if is_running; then
 echo -e "${GREEN}✅ 模型就绪！${NC}"
 echo "API:  http://127.0.0.1:$PORT/v1/chat/completions"
 echo "聊天: http://127.0.0.1:3000"
 return
 fi
 if ! kill -0 $PID 2>/dev/null; then
 echo -e "${RED}❌ 进程异常退出${NC}"
 tail -30 "$LOG"
 return 1
 fi
 echo -n "."
 done
 echo -e "\n⚠️  超时，查看日志: tail -f $LOG"
}

cmd_status() {
 if is_running; then
        PID=$(lsof -t -i :$PORT 2>/dev/null)
 echo -e "${GREEN}✅ Apodex 运行中${NC}  PID: $PID  (:$PORT, max_tokens=$MAX_TOKENS)"
 echo ""
 echo "API:  http://127.0.0.1:$PORT/v1/chat/completions"
 echo "聊天: http://127.0.0.1:3000"
 echo ""
 echo "测试命令:"
 echo "curl -s http://127.0.0.1:8888/v1/chat/completions \\"
 echo "  -H 'Content-Type: application/json' \\"
 echo "  -d '{\"model\":\"$MODEL_ID\",\"messages\":[{\"role\":\"user\",\"content\":\"你好\"}],\"max_tokens\":200}'"
 else
 echo -e "${RED}❌ Apodex 未运行${NC}"
 echo "启动: apodex start"
 fi
}

cmd_stop() {
 if is_running; then
        PID=$(lsof -t -i :$PORT 2>/dev/null)
 kill $PID 2>/dev/null
 sleep 1
 kill -9 $PID 2>/dev/null || true
 echo -e "${GREEN}✅ 已停止${NC} (PID: $PID)"
 else
 echo "Apodex 未在运行"
 fi
}

case "${1:-status}" in
    start)  cmd_start ;;
    status) cmd_status ;;
    stop)   cmd_stop ;;
    *)      echo "用法: apodex {start|status|stop}" ;;
esac

## 3.2 Open WebUI 前端管理脚本

与 apodex 模型脚本对应，再写一个 open-webui 命令来管理前端服务。保存为 ~/.local/bin/open-webui，赋予执行权限：

> [bash]
#!/bin/bash
# open-webui — 聊天前端管理脚本
# 用法: open-webui start|status|stop
set -e

VENV="$HOME/.local/share/apodex-env"
LOG="/tmp/openwebui.log"
PORT=3000

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

is_running() { lsof -i :$PORT 2>/dev/null | grep -q LISTEN; }

cmd_start() {
 if is_running; then
 echo -e "${GREEN}✅ Open WebUI 已在运行${NC}  (:$PORT)"
 echo "聊天: http://127.0.0.1:$PORT"
 return
 fi

 source "$VENV/bin/activate"

 echo "启动 Open WebUI ..."
 nohup open-webui serve --host 127.0.0.1 --port $PORT > "$LOG" 2>&1 &
    PID=$!
 echo "PID: $PID"

 # 轮询等待就绪，Open WebUI 启动较慢，最多等 2 分钟
 for i in $(seq 1 60); do
 sleep 2
 if is_running; then
 echo -e "${GREEN}✅ Open WebUI 就绪！${NC}"
 echo "聊天: http://127.0.0.1:$PORT"
 return
 fi
 if ! kill -0 $PID 2>/dev/null; then
 echo -e "${RED}❌ 进程异常退出${NC}"
 tail -30 "$LOG"
 return 1
 fi
 echo -n "."
 done
 echo -e "\n⚠️  超时，查看日志: tail -f $LOG"
}

cmd_status() {
 if is_running; then
        PID=$(lsof -t -i :$PORT 2>/dev/null)
 echo -e "${GREEN}✅ Open WebUI 运行中${NC}  PID: $PID  (:$PORT)"
 echo "聊天: http://127.0.0.1:$PORT"
 else
 echo -e "${RED}❌ Open WebUI 未运行${NC}"
 echo "启动: open-webui start"
 fi
}

cmd_stop() {
 if is_running; then
        PID=$(lsof -t -i :$PORT 2>/dev/null)
 kill $PID 2>/dev/null
 sleep 1
 kill -9 $PID 2>/dev/null || true
 echo -e "${GREEN}✅ 已停止${NC} (PID: $PID)"
 else
 echo "Open WebUI 未在运行"
 fi
}

case "${1:-status}" in
    start)  cmd_start ;;
    status) cmd_status ;;
    stop)   cmd_stop ;;
    *)      echo "用法: open-webui {start|status|stop}" ;;
esac

使用方式：

> [bash]
open-webui start    # 一键启动前端 (端口 3000)
open-webui status   # 查看运行状态
open-webui stop     # 停止前端服务

## 3.3 一键全启动

有了这两个命令后，日常启动两个服务只需要：

> [bash]
apodex start        # 先起模型（首次启动需下载/加载模型，约 30s）
open-webui start    # 再起前端（约 10s）

或者合并成一个 start-all.sh：

> [bash]
#!/bin/bash
# 本地 Apodex + Open WebUI 一键启动
set -e
export PATH="$HOME/.local/bin:$PATH"

echo "=== 启动 Apodex 模型服务 ==="
apodex start

echo ""
echo "=== 启动 Open WebUI 前端 ==="
open-webui start

echo ""
echo "=== 服务状态 ==="
apodex status
echo ""
open-webui status

## 四、端口规划

端口 服务 协议    8888 Apodex MLX 推理 OpenAI-compatible API   3000 Open WebUI 聊天界面 Web UI

## 五、部署效果

打开浏览器，登录进去后查看部署的效果，结果上来又是好几个大坑。

## 🔴 坑 1：thinking 模式下 content 为空

现象： 调用 API 后返回的 content 字段为空，只有 reasoning 字段有内容，Open WebUI 显示空白回复。

测试结果（修复前）：

> [json]
{
 "message": {
 "role": "assistant",
 "reasoning": "用户让我用一句话介绍自己，我是 Qwen3.5，需要简洁准确..."
 // content 字段不存在！❌
 }
}

根因分析：

Apodex 基于 Qwen3.5，chat template 默认启用 thinking 模式。模型首先生成 <think>推理过程</think>，然后才生成正文。mlx_lm server 的默认 max_tokens=512，对 thinking 模型来说太小——推理过程消耗了全部 512 token，没留给正文任何空间。

最终选择方案 B——thinking 是这个模型的核心能力，不能关。

最终我设置了一个我觉得足够的数值，160k，足够应付大多数情况了。

修复后的测试结果：

> [json]
{
 "message": {
 "role": "assistant",
 "reasoning": "用户让我用一句话介绍自己，首先我得确认这是Apodex模型...",
 "content": "你好，我是 Qwen3.5，阿里巴巴最新推出的通义千问..."  ✅
 }
}

## 六、联网搜索配置

我这里选择使用简单的 Brave Search，也可以自己去倒腾searxng，那个免费。

## 申请 Brave Search API

每月$5 的额度，大概能免费搜索1000次，平时日常使用基本够用。

网址：https://brave.com/search/api/

 

然后根据指引完成注册：

选择免费计划：

 

然后就可以去申请api key了，名字随便填：

 

 

## 配置API

复制刚刚申请好的api，我们回到open-webui的配置界面。

打开右下角的「管理员面板」

然后按照以下步骤完成配置：

 

## 🔴 坑 2：模型配置也要跟上

光配置了搜索服务没用，还是会没有反应，我当时很疑惑，后来又去问了一下apodex的网页服务，问出来的结果发现是我忘记配置模型那边的设置了。

 

现在去配置，过程如下，首先要把最大token设置大一些，设置成160k：

 

## 🔴 坑 3：Native Function Calling 工具链中断（模型太弱，撑不起 multi-turn tool loop）

这部分的坑在配置时可以直接喂给你的 Agent 助手，直接让他来避免这方面问题就行了。

现象： 开启 Native FC + Web Search 后，模型能生成 tool_call，Brave 搜索也执行成功（返回 15 个网站），但第二轮推理直接断掉——没有 final answer，前端输出「未找到任何引用来源」。

根因：三层叠加——

第一层：配置路径陷阱。 function_calling: native 的持久化 key 是 models.default_params，不是顶层 DEFAULT_MODEL_PARAMS。设错路径 → Native FC 实际未生效 → 模型收不到工具 → 在 content 里输出伪 JSON 被截断。

> [python]
# Open WebUI v0.9.6 源码 config.py
DEFAULT_MODEL_PARAMS = ConfigVar(
 'DEFAULT_MODEL_PARAMS',
 'models.default_params',   # ← 持久化 key 是这个！
    default_model_params,
)

第二层：模型能力天花板。 Apodex 4B SFT 虽然训练了 tool calling，但 multi-turn tool loop 稳定性不足——能生成第一次 tool_call，但 tool result 回来后第二轮推理经常提前 stop，不会继续写答案。这不是 Open WebUI 的问题，是 4B 模型的 token 预算和 instruction following 撑不起完整 agent 循环。

第三层：RAG 管道过重。 当 function_calling ≠ native 时，Open WebUI 走 RAG 注入模式。默认配置下搜索结果会经过「向量化 → 入库 → 检索 → 片段拼接」四步。bypass_embedding_and_retrieval: False 意味着搜索结果被打散成 chunk、做 embedding、存临时向量库、再检索拼接——对 4B 模型来说，经过这套管道后上下文已经面目全非，模型拿到的是碎片化的 chunk 而非完整搜索结果。

最终解法（三个配置改动）：

配置项 改前 改后 作用    models.default_params.function_calling native 删除（回退 default） 不让模型走 tool-calling loop   rag.bypass_embedding_and_retrieval false true 跳过向量化，搜索结果直接注入 prompt   rag.full_context false true 不截断搜索内容，完整喂给模型

核心思路：不让 4B 模型参与搜索决策，只让它做擅长的文本总结。 Open WebUI 负责搜索 + 获取正文 + 拼入 prompt，模型只负责阅读上下文并输出答案。一条直线，不走 loop。

修改后链路：

> 用户提问 + Web Search
      ↓
Brave LLM Context API → 返回完整正文 snippets (8000+ 字)
      ↓
直接注入 prompt <context> 区域（跳过向量化）
      ↓
模型直接基于搜索结果回答 ← 不走 tool-calling

验证方式： 关闭 search tool，只问「总结一下 Claude 2026 最新动态」→ 正常输出 → 证明模型本身没问题。再加上 Web Search 测试 → 完整搜索 + 总结输出 → ✅。

## 🟡 坑 4：Brave LLM Context vs Brave Web Search 的区别

配置搜索引擎时有两个 Brave 选项，容易混淆：

选项 API 端点 返回内容    brave /res/v1/web/search SERP 列表（标题 + URL + 简短 snippet）   brave_llm_context /res/v1/llm/context 完整正文提取（每结果 15 个 snippets，总计 8000+ 字符）

对于 RAG 注入场景，必须选 brave_llm_context。brave 返回的是标题列表，模型拿到手只会说「未找到引用来源」——因为 snippet 太短，citation 机制找不到可引用的 chunk。而 brave_llm_context 返回的是页面的实际内容段落，模型可以直接从中提取信息并引用。

同一个 API key 两种端点都可用，不额外收费。

## 效果检查

现在回到对话界面，看一下大模型能不能正常使用搜索服务：

 


非常好，简直nice。

 

运行速度也不错，在我这台机子上平均每秒18～20tokens，日常调研完全够用了。

## 尾声

写到这里，回头看整个过程，其实最难的从来不是「怎么部署一个模型」——pip install mlx-lm open-webui 两行命令的事。真正卡人的是那些没人告诉你、文档里也没写的暗坑。

总结一下这一路踩过的坑和它们教会我的事：

下载阶段：HF 镜像不是你想象中「国内加速专用神器」，它挂了比直连更让人崩溃。.lock 文件残留这种问题，日志里不会有任何提示，进程就是干等。这类基础设施层面的坑，排查成本最高。

thinking 模式：模型的「思考能力」和「答案输出」在共享同一个 token 预算。默认的 512 max_tokens 对 thinking 模型来说几乎是谋杀——推理还没写完，token 就用完了。这个坑的隐蔽之处在于模型并没有报错，它只是安静地返回了一个空的 content。

联网搜索：这是整个部署中最容易让人放弃的环节。三个独立的问题（配置路径、模型能力、RAG 管道）在同一时间发作，排查的时候你很难判断到底是哪一个在作祟。最终解不是「修好 tool calling」，而是承认 4B 模型不适合做 tool-calling loop，把搜索职责交还给 Open WebUI。这是一个架构上的妥协，但也是最务实的解法。

Brave 引擎选择：同个 API key 的两个端点，返回的东西天差地别。brave 返回标题列表，brave_llm_context 返回正文。选错一个，模型拿到的就是十几行标题，自然什么也总结不出来。

现在这套方案在我本地跑得很稳：Apodex 4B 在后台常驻，打开浏览器就是 ChatGPT 级的聊天体验，需要搜索的时候它会自动去网上找资料再总结回答。16GB 内存够用，日常负载完全扛得住。

如果你也想部署一套，我的建议是：别被「AI Agent」「多智能体」这些词吓到。本质上就是两个服务——一个模型推理、一个聊天前端——通过 HTTP 通信。把每一步想清楚，别跳步，遇到报错别慌，大概率是我上面列的那些坑之一。

最后，感谢 Apodex 团队把模型开源。本地大模型的体验，现在确实到了一个「可用」的阶段了。
