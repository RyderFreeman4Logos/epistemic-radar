# Summary

Alma 是 AI 智能体框架兼 herdr 全平台客户端，覆盖 macOS、Windows、Linux、iPhone、Android：把 Claude Code、Codex、pi 智能体呈现为对话，提示哪个待你回复，桌面或手机均可作答；自带智能体接入主流模型、技能、MCP、内置浏览器与本地记忆。仓库含 Go 桌面端、alma-server、iOS 与安卓原生工程，MIT 许可。

Source: https://github.com/yetone/alma


---

Alma is an AI agent harness and the GUI client for [herdr](https://herdr.dev)
on macOS, Windows, Linux, iPhone and Android. It shows every Claude Code, Codex
and pi agent as a chat, tells you which one needs you, and lets you answer from
your desk or your phone. It also has its own agent with every major model
provider, skills, MCP, a built-in browser and local memory.

Downloads and docs: [alma.now](https://alma.now)

| Path | What it is |
|---|---|
`desktop-native/` |
The desktop app: Go +
`third_party/mygo` ), native windows on macOS, Windows and Linux |

`electron/`

`alma-server`

, the headless Node.js backend the desktop app runs as a sidecar: REST + WebSocket API, SQLite (Drizzle), AI SDK providers, channels, relay and push`server-go/`

`alma-server`

; it owns the port and runs the Node server as a child for what is not ported yet`ios-native/`

`android-native/`

`relay-server/`

`shared/`

`website/`

`postmortem/`

Requirements: Go (version in `desktop-native/go.mod`

), Node.js 22+, pnpm 10.

```
pnpm install
pnpm build:server # bin/server.mjs, the alma-server bundle
cd desktop-native && go run . # the desktop app; it starts alma-server on 23001+
```

Packaging: `desktop-native/scripts/package.sh`

(see `desktop-native/PACKAGING.md`

).

Mobile:

```
cd ios-native && xcodegen generate && open Alma.xcodeproj
cd android-native && ./gradlew :app:assembleDebug
```

```
cd desktop-native && go test ./... # desktop
cd server-go && go test ./... # Go server
pnpm exec vitest run # Node server and shared TypeScript
pnpm typecheck
cd android-native && ./gradlew :app:testDebugUnitTest
```

See [CONTRIBUTING.md](/yetone/alma/blob/main/CONTRIBUTING.md). Report security issues privately as described in [SECURITY.md](/yetone/alma/blob/main/SECURITY.md).

[MIT](/yetone/alma/blob/main/LICENSE). Bundled third-party code keeps its own license: see `desktop-native/THIRD_PARTY_NOTICES.md`

and the `LICENSE`

files next to vendored code.

Source: https://github.com/yetone/alma
