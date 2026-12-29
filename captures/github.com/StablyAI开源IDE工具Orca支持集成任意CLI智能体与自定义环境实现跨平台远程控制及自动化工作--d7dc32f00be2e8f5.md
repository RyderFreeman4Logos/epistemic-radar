# Summary

StablyAI推出开源IDE工具Orca，支持集成Claude Code、Codex等任意CLI智能体。用户可自定义本地或远程机器及工具，通过Slack或手机远程控制。功能涵盖定时任务触发、Markdown记忆管理、文件拖拽提示、跨工作区跳转、富媒体预览、移动模拟器调试、语音听写输入及用量监控。兼容多平台，提供iOS和Android应用以便移动端监控，采用MIT协议免费开放，适合开发者高效管理多

Source: https://github.com/stablyai/orca


---

[中文](/stablyai/orca/blob/main/docs/readme/README.zh-CN.md) · [日本語](/stablyai/orca/blob/main/docs/readme/README.ja.md) · [한국어](/stablyai/orca/blob/main/docs/readme/README.ko.md) · [Español](/stablyai/orca/blob/main/docs/readme/README.es.md) · [Français](/stablyai/orca/blob/main/docs/readme/README.fr.md) · [Português](/stablyai/orca/blob/main/docs/readme/README.pt.md) · [Türkçe](/stablyai/orca/blob/main/docs/readme/README.tr.md) · [Русский](/stablyai/orca/blob/main/docs/readme/README.ru.md)

Open source. Bring your own everything: your Claude Code or Codex, your local or remote machines, your tools. Ask from Slack or your phone. When it needs you, it's one tab away.

**Also in the box:**

: run a bot every weekday at 9, or when a pull request opens, a check fails, or a webhook fires.[Bot Schedules & Triggers](https://orca.dev/docs/bots#put-it-on-a-schedule): a bot's soul and memory are plain Markdown files ([Bot Memory in Markdown](https://orca.dev/docs/bots/security#what-you-can-review)`SOUL.md`

,`MEMORY.md`

) you can read and edit.: drag files from the explorer, or images from your desktop, straight into an agent's prompt.[Drag Files to Agents](https://orca.dev/docs/editing/file-explorer): one shortcut jumps to any workspace or tab across every repo and host.[Jump Anywhere](https://orca.dev/docs/model/quick-open): open images, PDFs, and Markdown right in the workspace, next to the agent that made them.[Rich Previews](https://orca.dev/docs/editing/viewers): run an iOS Simulator or Android emulator beside your agent, and let it tap, type, and check its own work.[Mobile Emulator](https://orca.dev/docs/cli/overview#mobile-emulator): press a shortcut and talk. Orca types what you say into the agent's prompt or terminal.[Dictation](https://orca.dev/docs/settings#voice): see how much of your agent limits you've used and when they reset, and switch accounts without logging out.[Usage & Accounts](https://orca.dev/docs/agents/usage-tracking): schedule prompts to run on any repo: nightly dependency bumps, weekly triage, flaky-test sweeps.[Automations](https://orca.dev/docs/cli/automations): when there's no CLI or API, agents can see and drive desktop apps and external browsers.[Computer Use](https://orca.dev/docs/cli/computer-use)**And many, many more**: we ship daily, so this list is perpetually behind. The[changelog](https://github.com/stablyai/orca/releases)is the real feature list.

Works with **any CLI agent** — if it runs in a terminal, it runs in Orca.

Claude Code

Codex

Grok

Cursor

GitHub Copilot

![Muse logo](/stablyai/orca/raw/main/src/shared/agent-icons/muse.png)

![DeepSeek Harness logo](/stablyai/orca/raw/main/src/shared/agent-icons/dsh.png)

![ZCode logo](/stablyai/orca/raw/main/src/shared/agent-icons/zcode.png)

OpenCode

MiMo Code

Amp

![OpenClaude logo](/stablyai/orca/raw/main/resources/openclaude-logo.png)

Antigravity

Pi

oh-my-pi

Hermes Agent

Devin

Goose

Auggie

Autohand Code

Charm

Cline

CodeBuddy

Codebuff

![Freebuff logo](/stablyai/orca/raw/main/src/shared/agent-icons/freebuff.png)

Command Code

Continue

Droid

Kilocode

Kimi

Kiro

Mistral Vibe

Qwen Code

Rovo Dev

`+ any CLI agent`

[Download from orca.dev](https://orca.dev/download)- Or grab a build directly:
[macOS Apple Silicon](https://github.com/stablyai/orca/releases/latest/download/orca-macos-arm64.dmg)·[macOS Intel](https://github.com/stablyai/orca/releases/latest/download/orca-macos-x64.dmg)·[Windows (.exe)](https://github.com/stablyai/orca/releases/latest/download/orca-windows-setup.exe)·[Linux AppImage](https://github.com/stablyai/orca/releases/latest/download/orca-linux.AppImage)·[All builds](https://github.com/stablyai/orca/releases/latest)

*Or via a package manager:*

```
# macOS (Homebrew)
# Always use the full name; bare `orca` is an unrelated Plotly cask.
brew install --cask stablyai/orca/orca
# Upgrade an existing install
brew upgrade --cask stablyai/orca/orca
# Release candidates (conflicts with the stable cask; uninstall it first)
brew install --cask stablyai/orca/orca@rc
# Arch Linux (AUR) — or stably-orca-git to build from source
yay -S stably-orca-bin
```

Pair with your desktop app to monitor and steer your agents from your phone.

**iOS:**[Download on the App Store](https://apps.apple.com/us/app/orca-ide/id6766130217)**Android:**[Google Play](https://play.google.com/store/apps/details?id=dev.orca.app)·[Download APK](https://orca.dev/download/android)·[Install guide](https://orca.dev/docs/android-apk)

-
**Discord:**Join the community on.[Discord](https://discord.gg/fzjDKHxv8Q) -
**Twitter / X:**Followfor updates and announcements.[@orca_build](https://x.com/orca_build) -
**WeChat:**Scan to join an Orca community WeChat group.![WeChat QR code for the Orca community](/stablyai/orca/raw/main/docs/assets/wechat-qr.jpg)

-
**Feedback & Ideas:**We ship fast. Missing something?[Request a new feature](https://github.com/stablyai/orca/issues). -
**Privacy:**See the[privacy & telemetry docs](https://orca.dev/docs/telemetry)for what anonymous usage data Orca collects and how to opt out. -
**Show Support:**[Star](https://github.com/stablyai/orca)this repo to follow along with our daily ships.

Want to contribute or run locally? See our [CONTRIBUTING.md](/stablyai/orca/blob/main/.github/CONTRIBUTING.md) guide.



Windows code signing sponsored/provided by [SignPath.io](https://signpath.io), certificate by [SignPath Foundation](https://signpath.org).

Orca is free and open source under the [MIT License](/stablyai/orca/blob/main/LICENSE).

Source: https://github.com/stablyai/orca
