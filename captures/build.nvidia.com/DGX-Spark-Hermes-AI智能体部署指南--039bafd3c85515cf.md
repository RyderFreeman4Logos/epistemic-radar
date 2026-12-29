# Summary

本指南介绍如何在NVIDIA DGX Spark上部署Hermes AI智能体。通过vLLM运行本地大模型，结合Telegram网关实现手机与电脑的无缝交互。支持技能自进化、记忆持久化及定时任务。部署约需30分钟，强调通过限制用户ID和保护本地端点来确保数据安全，适合追求隐私与自动化效率的用户。

Source: https://build.nvidia.com/spark/hermes-agent/overview


---

## Basic idea

[Hermes Agent](https://github.com/NousResearch/hermes-agent) is a **self-improving** AI agent built by [Nous Research](https://nousresearch.com). It runs as a terminal TUI on your machine and, through a built-in gateway, can also be reached from messaging platforms like Telegram, Discord, and Slack. It creates skills from experience, improves them during use, persists memory across sessions, and can run scheduled tasks via its built-in cron.

Running Hermes and its LLM **fully on your DGX Spark** keeps your conversations and data private and avoids ongoing cloud API costs. DGX Spark is well suited for this: it runs Linux, is designed to stay on, and has **128GB memory**, so you can serve large local models for better reasoning quality and connect to the agent from your phone over Telegram while the heavy work runs locally.

## What you'll accomplish

You will have Hermes installed on your DGX Spark and connected to a local LLM served by **vLLM** (the agent-ready `nvidia/Qwen3.6-35B-A3B-NVFP4`

recipe). You can chat with the agent from the DGX Spark terminal and from Telegram on your phone or laptop. The gateway runs as a system service, so the agent stays reachable across reboots without anyone logging in.

- Serve a local model with vLLM
- Install Hermes and configure it against the local vLLM endpoint
- Set up a Telegram bot so you can message Hermes from any Telegram client
- Resume past sessions, switch models, update, and uninstall using the
`hermes`

CLI

## Popular use cases

**Personal assistant from your phone**: Chat with Hermes via Telegram while the model runs on your Spark — manage email drafts, summarize docs, or answer questions on the go.
**Multi-step task automation**: Ask the agent to walk you through configurations (e.g., setting up email); on non-trivial tasks Hermes can autonomously persist a reusable skill for next time.
**Scheduled checks**: Use the built-in cron to watch a product price online or run a daily check, and have results delivered to your Telegram home channel.
**Reasoning-visible problem solving**: Use `/reasoning show`

in the TUI to follow the agent's intermediate reasoning on complex problems.

## What to know before starting

- Basic use of the Linux terminal and a text editor
- Familiarity with Docker and vLLM, or willingness to follow the
[vLLM for Inference playbook](https://build.nvidia.com/spark/vllm) first
- A Telegram account if you want to use the messaging gateway
- Awareness of the security considerations below

## Important: security and risks

AI agents that can execute commands and reach external services introduce real risks. Read the upstream guidance, especially the dedicated security topics: [Hermes Agent — Security](https://hermes-agent.nousresearch.com/docs/user-guide/security).

Main risks:

**Data exposure**: Personal information or files on your DGX Spark may be leaked through agent actions or messaging channels.
**Unauthorized access**: A Telegram bot left open to anyone who finds it can be misused; a model endpoint exposed beyond `localhost`

can be abused.

You cannot eliminate all risk; proceed at your own risk. **Recommended security measures:**

**Restrict the Telegram bot** by entering one or more numeric Telegram user IDs at the *"Allowed user IDs"* prompt during install. Leaving this blank allows anyone who finds the bot to use it.
- Keep the vLLM endpoint bound to the Spark; do not forward
`http://<spark-ip>:8000`

to your LAN or the public internet without strong authentication.
- Run Hermes on a Spark dedicated to this purpose where possible, and only place files on it that the agent is allowed to access.
**Monitor activity**: Periodically review the gateway service logs (`sudo journalctl -u <hermes-gateway-unit> -e`

) and the Hermes session history.

## Prerequisites

- DGX Spark running Linux, connected to your network
- Terminal (SSH or local) access to the Spark
`curl`

and `git`

installed (verified in Step 1 of the instructions)
- Interactive terminal access for the setup wizard and any
`sudo`

password prompts. Non-interactive SSH is supported with the config-command fallback in the Instructions tab.
- Docker with the NVIDIA Container Toolkit, plus a HuggingFace token to download the model (the playbook serves
`nvidia/Qwen3.6-35B-A3B-NVFP4`

with vLLM)
- A Telegram account and the ability to create a bot via
[@BotFather](https://t.me/BotFather) if you plan to use the messaging gateway

## Time and risk

**Duration**: About 30 minutes for install and first-time setup; model download time depends on size and network speed.
**Risk level**: **Medium** — the agent can execute commands, persist skills, and is reachable from Telegram. Risk increases if you skip the allowed-user-IDs restriction or expose the local model endpoint beyond `localhost`

. Always follow the security measures above.
**Rollback**: Run `hermes uninstall`

(with `sudo`

if you installed the gateway as a system service) to remove Hermes, the gateway service, and the shell-profile entry. The data directory `~/.hermes`

may still be present afterward; remove it manually if you want a full reset (see the Cleanup and Troubleshooting tabs). Stop the vLLM container separately (`docker rm`

/`docker rmi`

) if desired.
**Last Updated**: 2026-06-12
- Switch local inference backend to vLLM (agent-ready Qwen3.6 35B recipe)
- First Publication