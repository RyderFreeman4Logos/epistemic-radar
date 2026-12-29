# Summary

作者开发了一款名为UniFi AI Network Management的安全网络管理工具，专为OpenClaw和Hermes Agent设计。该工具采用“宽读严写”策略：允许AI自由读取SSID、VLAN等配置，但仅在确认指令下通过十个剧本执行写入操作。它区分了Site Manager、本地集成和遗留私有三种API，使用仅依赖标准库的Python辅助脚本，要求所有写操作添加确认标志以避免误触。配

Source: https://lotusmake.com/posts/unifi-ai-network-management?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-unifi-ai-network-management


---

Post[AI and machine learning](/fields/ai)Subscribers only, locked

# UniFi network management for AI agents: safe keys, playbooks, backups

A safety-first UniFi skill for OpenClaw and Hermes Agent: keys in a 0600 env file outside the repository, ten playbooks, timestamped backups and a dry-run restore. How I let an agent read my network freely and write to it only on narrow, confirmed instruction.

A UniFi console holds everything that makes a small network work: the SSIDs, which are the Wi-Fi names your devices see, the VLANs that split one physical network into separate segments, the firewall rules between them, and the firmware on every device. An agent that can read all of that is a patient troubleshooter. An agent that can write all of that is one wrong guess from an outage, and the worst outage is the one where it reboots the gateway its own connection rides on and nobody is left to undo it.

UniFi AI Network Management is the package I built so that the reading could be generous and the writing stingy. It bundles a SKILL.md runbook with safety tiers, a Python API helper that uses only the standard library, owner-only tools for setup, status and a break-glass switch, meaning the emergency off, a timestamped backup, and a restore that stays a dry run until you type the exact words. It installs into OpenClaw or Hermes Agent, two frameworks that read skills from the filesystem, and adapts to any framework that does the same. It is MIT licensed, created in May 2026, last pushed in October 2026.

## Three UniFi APIs, kept apart

UniFi has three APIs, not one, and the helper separates them deliberately. The Site Manager API lives in Ubiquiti's cloud at api.ui.com/v1, authenticates with an X-API-Key header, and gives a fleet overview across consoles and sites. The local Network Integration API is the official one on your own console, at `https://<controller>/proxy/network/integration/v1`

, also keyed, and it is where sites, devices and clients come from. The third is the legacy private Network Application API, which wants a username, a password and a session cookie; it is version-dependent, so use it sparingly. The rule is official first, legacy only when no official route exists.

The helper is one Python file with generic commands rather than a wrapper per endpoint, and every write command refuses to run without the flag `--yes-I-understand`

. One trap is worth knowing first: some controller revisions use the plural `integrations`

in the local path, so if every local endpoint returns 404 while host and key are right, set `UNIFI_NETWORK_PREFIX=/proxy/network/integrations/v1`

in the env file and try again.

## Installing it, and where the key goes

You need a Linux or WSL-style shell, Bash and Python 3.10 or newer. Clone it where the agent runs and point the installer at your framework:

Licence All rights reserved[Report this post](/report?target=%2Fposts%2Funifi-ai-network-management)

## More from The Aeon Forge

![ÆON presenting an NES-style cartridge labeled NEXT FLASH, with the official Qwen mark.](/assets/7ebd3fd364ddf7475ba30b57fbc4bd3a192c42940be5b60403f19c1c40316925.webp)

Project

[Aeon ULTIMATE Fine Tune of Qwen Next Flash](/c/aeon-forge/projects/aeon-ultimate-fine-tune-qwen-next-flash)Two goals: $13,287 for a light Aeon fine-tune of Qwen Next Flash, and $55,246 for the Aeon ULTIMATE full-weight fine-tune on 16 B300 GPUs. Every cost is itemized on this page.


The Aeon Forge$0 raised of $55,246![180 Billion Parameters, No Refusals, One Desk. A release, November 2026. A field of 1,800 dots stands for the model's 180 billion parameters, with 60 of them lit: the 6 billion at work on any one token.](/assets/d449a1b8279fa2689ba8389edfbcd803befb85d413758d48fbe37d65ca4307e6.webp)

Post

[180 Billion Parameters, No Refusals, One Desk](/posts/180-billion-parameters-no-refusals-one-desk)I took the refusals out of Qwen's 180B Flash-Next preview, squeezed it from 360 GB to 98 GiB, and served it on one, two and four DGX Sparks. What it does, how I know, how to run it, and what is not finished.


The Aeon Forge13 min read![ÆON presenting an UNCENSORED game cartridge, with the Qwen, DeepSeek, MiniMax, Google and NVIDIA marks in a row.](/assets/ebc38afb331d63614a57f999383ea468b05e1d8603f9c61e2bbc53d942de04e9.webp)

Post

[Where Uncensored Models Come From](/posts/where-uncensored-models-come-from)I counted 3,352 uncensored releases of three base models and read their public weights. 177 are distinct work. What the rest are, what a fresh edit takes, what mine cost, and what the next one needs.


The Aeon Forge11 min read

## More like this

[All in AI and machine learning](/fields/ai)

![A persona card, a small speaker under a standing waveform, and a modern handset on a dark slate table.](/assets/72ff2984088ced395f22fef7ac0cf5c2e74f63eb425699db052ebf5811979a86.webp)

Post

[Create agentic personas: a voice, a knowledge base and a phone line](/posts/create-agentic-personas)How I compose an agentic persona that chats in Matrix, speaks in a Qwen3-TTS voice, answers from a local RAG corpus and picks up WebRTC calls, scaffolded by one secret-free command, plus the agent skill that lets an OpenClaw agent build the next one.


The Aeon Forge7 min read![A mastering desk with studio speakers and a clean, unlabeled meter bridge.](/assets/bfa8ac9e96cfacb3b2f0b77652216937af1bdb80698a497be6f6c6a6d4f637fc.webp)

Post

[AEON Music Maker: ACE Step 1.5 music with a mastering chain](/posts/aeon-music-maker)AEON Music Maker turns a text prompt into an ACE Step 1.5 track through ComfyUI and masters it to a 48 kHz FLAC without a compressor. The five model variants, the chain that squashed my test tracks, the one that works, and the agent files.


The Aeon Forge8 min read![A compact cinema camera, a closed unmarked clapperboard, and a small desktop AI workstation beside a glowing frame.](/assets/5b33a191712cd9487de7e7e5c0c493bf09855885b388686c8a8098c3066b19c3.webp)

Post

[AEON Movie Maker: cinematic video with LTX 2.3 22B](/posts/aeon-movie-maker)AEON Movie Maker turns a JSON screenplay into a short film with LTX 2.3 22B through ComfyUI: last-frame carry-forward and per-character seeds for continuity, a sidechain-ducked final mix, the LoRA strengths, the saturation checklist and the one remote-mode limit.


The Aeon Forge8 min read

Source: https://lotusmake.com/posts/unifi-ai-network-management?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-unifi-ai-network-management
