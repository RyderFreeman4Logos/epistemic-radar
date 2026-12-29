# Summary

Open Artifact是宝玉开发的开源项目，将Claude风格Artifact转化为通用格式。它通过本地守护进程和统一页面框架，让任意编码智能体生成幻灯片、UI设计、白板等九类可编辑工件。用户可在本地真实编辑器中修改内容并添加评论，再通过“发送回智能体”功能将反馈同步至会话，实现人机协作闭环。项目支持多平台集成，提供MCP工具和Node SDK，强调本地运行、无需账号及厂商中立，适用于桌面应用

Source: https://github.com/JimLiu/open-artifact


---

FormerlyThis project started as`baoyu-design`

.[baoyu-design](the old URL redirects here), which brought claude.ai-style Artifact types to local coding agents as one skill per type. Open Artifact rebuilds them as an open, agent-agnostic format: one local daemon, one page frame, one`/open-artifact`

skill, and a plugin for each agent app.

**Open Artifact lets any coding agent make things people can open, edit and comment on, not just files.** You ask
your agent for a slide deck, a UI design, a design system, a whiteboard, a spreadsheet, a data dashboard, a doc or a short animated film. The agent writes a plain folder of files.
A local page opens it in a real editor, where you can fix a title, move a sticky note, leave comments, and export. Then
"Send to agent" sends your comments back to the agent's session.

## Open.Artifact.mp4

Everything runs on your machine. No account, no upload, no specific model or vendor.

```
you ──"/open-artifact slides a 6-slide pitch"──▶ agent (Claude Code, Codex, Cursor, Copilot, …)
│ writes files
▼
./my-deck/project/deck.json + slides/*.html
│ served by the local daemon
▼
you ◀── edit · comment · export (PDF/PPTX/PNG/HTML) ── http://127.0.0.1:<port>/a/<id>
└──────────────── "Send to agent" ──────────────▶ comments arrive back in the agent's session
```


Start in [docs/](/JimLiu/open-artifact/blob/main/docs/README.md) for full bilingual (English / 中文) guides for both users and AI agents:

[What is Open Artifact?](/JimLiu/open-artifact/blob/main/docs/overview.md)— Core concept, key advantages, and quick start.[Artifact types overview](/JimLiu/open-artifact/blob/main/docs/artifact-types.md)— Compare all 9 types, how to choose, and storage models.[How agents use Open Artifact](/JimLiu/open-artifact/blob/main/docs/agent-guide.md)— MCP tools, CLI fallback, workflow lifecycle, comments, and safety rules.[Settings, and where artifacts are kept](/JimLiu/open-artifact/blob/main/docs/settings.md)— In the project or under`~/OpenArtifact`

, how to choose, and`open-artifact config`

.

If you ship an agent app (desktop, IDE extension, command line, or a web app with a local helper), you can make Open
Artifact part of it: your agent makes artifacts through its own tools, the pages show in your UI, and the comments
people send from a page arrive in the right session. Start at
[Integrating Open Artifact into an agent product](/JimLiu/open-artifact/blob/main/docs/integrating.md); the Node SDK is
[ @open-artifact/harness-kit](/JimLiu/open-artifact/blob/main/packages/harness-kit/README.md), and

[examples/](/JimLiu/open-artifact/blob/main/examples/README.md)has runnable adapters. Apps not written in JavaScript use the stdio bridge (

`open-artifact harness --stdio`

).| Type | What you get | Folder marker | Exports | Guides |
|---|---|---|---|---|
Slides |
A 1920×1080 (or 4:3) deck: slide rail, overview, speaker notes, builds, transitions, presenter mode, polygon picture frames | `project/deck.json` |
PDF, PPTX, HTML, PNG |
|

**Design**`.dc.html`

artboards: screens, components, click-through prototypes, notes, pages`project/canvas.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/design.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/design/SKILL.md)**Design System**`project/design-system.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/design-system.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/design-system/SKILL.md)**Whiteboard**`db/board/meta.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/whiteboard.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/whiteboard/SKILL.md)**Sheets**`sheet/sheet.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/sheets.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/sheets/SKILL.md)**Data**`db/dash/meta.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/data.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/data/SKILL.md)**Docs**`doc/doc.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/docs.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/docs/SKILL.md)**Motion**`db/film/meta.json`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/motion.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/motion/SKILL.md)**Page**`index.html`

[Guide](/JimLiu/open-artifact/blob/main/docs/types/page.md)·[SKILL](/JimLiu/open-artifact/blob/main/artifact-types/page/SKILL.md)Each type folder is a self-contained skill: `SKILL.md`

tells the agent how to write it, `reference/`

documents the
file format, `artifact-type.json`

describes it to hosts, and `scripts/`

(built) holds the CLI and editors.

Install **Node.js 22.18+**, then download `open-artifact-plugins.zip`

from the **Assets** section of a
[GitHub Release](https://github.com/JimLiu/open-artifact/releases). Extract it to a permanent location and use the
extracted `open-artifact-plugins/`

folder in the steps below. The plugins include the skill, daemon and editors.
DeepSeek Harness installs its prebuilt package directly from npm.

| Agent app | Install |
|---|---|
|

`open-artifact@open-artifact`

.[Codex](/JimLiu/open-artifact/blob/main/plugins/codex/README.md)(CLI, app) and ChatGPT desktop`codex plugin marketplace add`

, then install **Open Artifact**in Plugins.[Cursor](/JimLiu/open-artifact/blob/main/plugins/cursor/README.md)`cursor/`

folder to `~/.cursor/plugins/local/open-artifact`

, then run **Developer: Reload Window**.[GitHub Copilot](/JimLiu/open-artifact/blob/main/plugins/copilot/README.md)CLI`open-artifact@open-artifact`

.[GitHub Copilot](/JimLiu/open-artifact/blob/main/plugins/copilot/README.md)in VS Code**Chat: Install Plugin from Source**and select the extracted`copilot/`

folder.[Antigravity](/JimLiu/open-artifact/blob/main/plugins/antigravity/README.md)`antigravity/`

folder with `agy plugin install`

or copy it to `~/.gemini/config/plugins/open-artifact`

, then restart the app.[ZCode](/JimLiu/open-artifact/blob/main/plugins/zcode/README.md)`zcode/`

folder as a plugin marketplace, then install **Open Artifact**from the listing.[ChatGPT on the web](/JimLiu/open-artifact/blob/main/plugins/chatgpt/README.md)`chatgpt/`

folder and connect it over HTTPS.[DeepSeek Harness](https://www.npmjs.com/package/dsh-open-artifact)**Add plugin**and enter`dsh-open-artifact`

as the npm package. In the CLI, run `dsh plugin --profile web add dsh-open-artifact`

for the web profile.[Pi](/JimLiu/open-artifact/blob/main/plugins/pi/README.md)`pi install npm:pi-open-artifact`

, then start a new Pi session.To upgrade, download the new ZIP, replace the extracted folder at the same path, and follow your app's update steps in the linked guide. If your marketplace still points to a source checkout, register the extracted folder using the migration steps in your app's guide.

In DeepSeek Harness, use **Update** on the Open Artifact page when a new version is offered. If you previously
linked a local checkout, remove the linked plugin in Plugins and add `dsh-open-artifact`

from npm.

In a new session, try one of these prompts.

```
/open-artifact slides a 6-slide pitch for this repo
/open-artifact design three landing page options for a coffee shop
/open-artifact whiteboard a retro board for last sprint
/open-artifact sheets a monthly budget with categories and totals
/open-artifact data a dashboard of signups by month from signups.csv
/open-artifact docs a hiring plan for 2027 with roles, budget and timeline
/open-artifact motion a 20-second launch animation for this app
/open-artifact page a team lunch poll that remembers every vote
```


The plugin adds the `Artifact`

, `ArtifactData`

and `ArtifactComments`

MCP tools, the skill, and hooks that bring
page comments back into the session. How each app gets comments back, and what was tested in each, is in
[plugins/README.md](/JimLiu/open-artifact/blob/main/plugins/README.md).

In an app that shows [MCP Apps](https://modelcontextprotocol.io/docs/extensions/apps), the agent also gets a
`ShowArtifact`

tool: it puts the artifact's live page in the conversation, where you can edit and comment without
leaving the chat, go full screen, open it in a browser or send your comments to the agent. Apps that don't show
MCP Apps never see the tool. Codex shows only https pages in these cards, so there the card offers Open in browser and
the page's address instead.

Copy `codex/skills/open-artifact/`

from the extracted plugin bundle to your agent's skill directory. It carries
the daemon, and the agent drives it from the command line. From the extracted bundle root, you can try:

`node codex/skills/open-artifact/scripts/open-artifact.mjs artifact '{"action":"list","scope":"types"}'`

After [building from source](#build-from-source), every built type folder runs by itself, without the daemon:

```
node artifact-types/design/scripts/cli.mjs open ./my-design --type design # starts a local server, prints the URL
node artifact-types/design/scripts/cli.mjs wait ./my-design # blocks until someone presses "Send to agent"
```

Other commands: `check`

, `generate`

, `upload`

, `context`

, `comments`

, `history`

, `share`

, `status`

, `stop`

, … Run the
CLI with no arguments for the full list.

A site gives your artifacts a web address that works when your computer is off: people sign in, open what is shared
with them, edit and comment together, and your agents publish to it. The guides are in [docs/](/JimLiu/open-artifact/blob/main/docs/README.md):

[Putting artifacts on a site](/JimLiu/open-artifact/blob/main/docs/hosting.md): how a site works and which kind to run. Start here.[On your home or office network](/JimLiu/open-artifact/blob/main/docs/hosting-lan.md): no domain, plain http.[On your own server, with a domain](/JimLiu/open-artifact/blob/main/docs/hosting-server.md): Docker Compose with Caddy, sign-in providers, AWS.[On Cloudflare](/JimLiu/open-artifact/blob/main/docs/hosting-cloudflare.md): a Worker with D1 and Durable Objects.[Connecting your computers and agents](/JimLiu/open-artifact/blob/main/docs/connecting-agents.md):`open-artifact remote add`

, publishing, publishing new artifacts by themselves, install-time presets, remote MCP, dashboards' data.[Plugins](/JimLiu/open-artifact/blob/main/docs/plugins.md): your company's sign-in, permissions from your own service, rules, events and invitation e-mails; using plugins and writing one.

From a source checkout, install dependencies and build the workspace and plugin folders.

```
npm ci
npm run build
node scripts/build-plugins.mjs
```

For local plugin development, use `dist/plugins/`

wherever the installation guides use the extracted folder.

```
npm run typecheck
npm test # unit tests (node --test)
npm run e2e # end-to-end: drives the built types with the CLI and Chrome, see e2e/README.md
```

The Rust crates in `crates/`

compile to WebAssembly. Their output is committed under `packages/wasm-*/generated/`

,
so you only need Rust when you change a crate:

`node scripts/build-wasm.mjs # needs cargo + wasm32-unknown-unknown, wasm-bindgen, wasm-opt`

`node scripts/build-npm.mjs`

stages the npm packages in `dist/npm/`

: the `@open-artifact/*`

libraries (compiled to
JavaScript with type declarations), `@open-artifact/cli`

(the `open-artifact`

command with the daemon vendored),
`dsh-open-artifact`

and `pi-open-artifact`

. To release:

- Raise the versions (every package and plugin manifest shares one version).
- Run
`node scripts/changelog.mjs`

for the commits since the last tag, and add a`## [x.y.z] - date`

entry at the top of[CHANGELOG.md](/JimLiu/open-artifact/blob/main/CHANGELOG.md)that says what changed for people using it (Added / Changed / Fixed), plus its compare link at the bottom. - Commit, then push a tag (
`v0.9.0`

). The[Publish to npm](/JimLiu/open-artifact/blob/main/.github/workflows/publish-npm.yml)workflow requires a changelog entry for the tag. It publishes new package versions through npm trusted publishing, attaches`open-artifact-plugins.zip`

to the tag's GitHub release and uses the changelog entry as its release notes.

A package npm doesn't have yet is claimed once from a computer before its first release:
`node scripts/publish-npm.mjs --claim`

publishes its staged version and sets the workflow as its trusted publisher.
`node scripts/publish-npm.mjs`

publishes from a computer too (`--dry-run`

to look first).

Open Artifact Desktop uses the same version, with separate `desktop-v<version>`

tags. Its [Desktop macOS workflow](/JimLiu/open-artifact/blob/main/.github/workflows/desktop-macos.yml)
signs with Developer ID, notarizes and publishes ZIP / DMG assets and update metadata to GitHub. The signed macOS Apple Silicon app
checks GitHub for desktop updates by default; a button beside Settings in the sidebar offers download with progress
and restart to install. Automatic download is optional.
See [desktop release setup](/JimLiu/open-artifact/blob/main/apps/desktop/RELEASING.md).

| Path | Contents |
|---|---|
`artifact-types/` |
The nine types as skills: `SKILL.md` , `reference/` , `artifact-type.json` (`page` has no editor or CLI of its own). |
`skills/open-artifact/` |
The one `/open-artifact <type>` skill; `vendor/` (built) carries the daemon. |
`plugins/` |
The skill packaged per agent app, with hooks and MCP config (
|

**Platform**`packages/daemon`

`open-artifact`

daemon: type registry, artifact library, agent tools, MCP, wake routing, the Harness API.`packages/shell`

`packages/protocol`

`packages/harness-kit`

[README](/JimLiu/open-artifact/blob/main/packages/harness-kit/README.md)).`packages/runtime`

`window.openartifact`

, the capability API pages use (files, uploads, user, agent, presence, downloads).`packages/type-server`

, `packages/server-sdk`

`cli.mjs`

; shared server code.**Types**`packages/slides-core`

, `slides-editor`

`deck.json`

) and editor.`packages/design-core`

, `design-editor`

, `dc`

`canvas.json`

), editor, and the `.dc.html`

artboard format.`packages/design-system-core`

, `design-system-editor`

`packages/whiteboard-core`

, `whiteboard-editor`

`packages/sheets-core`

, `sheets-editor`

`packages/data-core`

, `data-editor`

`packages/docs-core`

, `docs-editor`

`packages/motion-core`

, `motion-stage`

, `motion-audio`

, `motion-export`

, `motion-editor`

`kit`

, score synthesis, MP4/GIF/HTML/ZIP export, and the player.**Shared**`packages/live-store`

`packages/ui`

, `editor-kit`

, `export-kit`

`packages/canvas-engine`

, `wasm-*`

, `crates/`

`examples/`

[README](/JimLiu/open-artifact/blob/main/examples/README.md)).`e2e/`

`scripts/`

`build.mjs`

, `build-plugins.mjs`

, `build-skill.mjs`

, `build-wasm.mjs`

.[Apache License 2.0](/JimLiu/open-artifact/blob/main/LICENSE). Copyright 2026 Jim Liu 宝玉; see [NOTICE](/JimLiu/open-artifact/blob/main/NOTICE).

Source: https://github.com/JimLiu/open-artifact
