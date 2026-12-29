# Summary

Saad Kamal用Codex打造开源项目Opensky，用语音或文字控制macOS、Windows、Linux桌面：打开应用、点击、输入、跨窗口操作，无账号也能跑离线命令。0.7.0版可自选ChatGPT/Codex、Gemini 4 Live、Ollama本地模型。本机Whisper下滚动命令约266毫秒，标签命令中位7.7毫秒。作者按每小时30条命令估算成本，MIT许可开源。

Source: https://github.com/saadkamal/opensky


---

[Español](/saadkamal/opensky/blob/main/docs/languages/es.md) ·
[Français](/saadkamal/opensky/blob/main/docs/languages/fr.md) ·
[Deutsch](/saadkamal/opensky/blob/main/docs/languages/de.md) ·
[Português](/saadkamal/opensky/blob/main/docs/languages/pt-BR.md) ·
[العربية](/saadkamal/opensky/blob/main/docs/languages/ar.md) ·
[Kiswahili](/saadkamal/opensky/blob/main/docs/languages/sw.md) ·
[हिन्दी](/saadkamal/opensky/blob/main/docs/languages/hi.md) ·
[বাংলা](/saadkamal/opensky/blob/main/docs/languages/bn.md) ·
[简体中文](/saadkamal/opensky/blob/main/docs/languages/zh.md) ·
[日本語](/saadkamal/opensky/blob/main/docs/languages/ja.md) ·
[한국어](/saadkamal/opensky/blob/main/docs/languages/ko.md) ·
**All languages →**

[Download](#download) ·
[Shopping demo](https://saadkamal.github.io/opensky/#demo) ·
[Desktop demo](https://saadkamal.github.io/opensky/#stargazing) ·
[Quick start](#quick-start) ·
[Screenshots](#inside-opensky) ·
[Latency](#how-fast-is-it) ·
[Engineering blog](https://saadkamal.github.io/opensky/inside-opensky/) ·
[Models](#choose-a-connection) ·
[Costs](#what-does-it-cost) ·
[Omarchy](/saadkamal/opensky/blob/main/docs/linux.md) ·
[Contribute](/saadkamal/opensky/blob/main/CONTRIBUTING.md)

# An open-source alternative to [OpenAI Skydive](https://openai.com/index/meet-skydive/)

**Opensky lets you control your desktop by voice or text on macOS, Windows and Linux.**

On a video call with an unfamiliar toolbar? Try **“Point to the mute button.”** Browsing a gallery? Try **“Download the one with the rings.”** Opensky can open apps, click, type and work across windows.

What caught my eye in [OpenAI’s Skydive demo](https://openai.com/index/meet-skydive/) was the speed. If I can find the button and click it myself before the assistant responds, I’ll just use the mouse. I started Opensky as an experiment to see how close I could get with public APIs.

I built Opensky with ** GPT-6.3 Astra in Codex**. Astra wrote the app and tests, helped me cut latency and packaged the builds for all three platforms.

[You choose the model](#choose-a-connection)when you run it.

[Opensky 0.7.0](https://github.com/saadkamal/opensky/releases/tag/v0.7.0) · [SHA-256 checksums](https://github.com/saadkamal/opensky/releases/download/v0.7.0/SHA256SUMS) · [Build from source](#build-from-source)

| Desktop | Download | First launch |
|---|---|---|
| macOS · Apple Silicon |
Mac installer (.dmg) |

[ZIP](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-mac-arm64.zip)

[·](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-win-x64-Setup.exe)**Windows installer (.exe)**[ZIP](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-win-x64.zip)`Opensky.exe`

.[·](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-linux-x64.AppImage)**AppImage**[tar.gz](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-linux-x64.tar.gz)[desktop tools](/saadkamal/opensky/blob/main/docs/linux.md)and make the AppImage executable. For tar.gz, extract it and run`./opensky`

.We signed the Mac and Windows downloads. Apple notarized the Mac app and disk image.

**Using voice on Mac?** Use the current Mac download. Open **Settings → Permissions → Microphone** and click **Allow**. If the button says **Settings**, enable Opensky in **Privacy & Security → Microphone**, then quit and reopen the app. Choose a model marked **Voice** or **Live audio + video** in **Connection**.

**Using Omarchy?** Follow the [Hyprland guide](/saadkamal/opensky/blob/main/docs/linux.md) to float the bar and bind shortcuts to show and stop it. Hyprland support is experimental and requires one active display. X11 uses `xdotool`

.

**Using GNOME on Wayland?** The source build has experimental support. [Set it up](/saadkamal/opensky/blob/main/docs/linux.md#gnome-on-wayland) and approve GNOME’s permission dialog once.

If you’re on Windows 0.6.0, quit Opensky from the tray and run the latest installer once. On Windows, Mac and Linux AppImage, choose **Check for Updates** from the tray or **Settings → Preferences**. Opensky asks before downloading and again before restarting. To hear about new releases automatically, turn on **Check GitHub daily for updates**.

Keep the AppImage in a folder you can write to. The Linux archive and source builds open the release page for manual updates.

I asked Opensky to find a pink Instax Mini 13 at JB Hi-Fi. Then I asked, **“Can you pull up the reviews?”** It opened the review, added the camera to my cart when I asked and stopped there.

[ Watch with captions · 33 seconds](https://saadkamal.github.io/opensky/#demo) ·

[Download the MP4](https://saadkamal.github.io/opensky/demo/shopping.mp4)·

[Latency tests](#how-fast-is-it)

I recorded this on Linux with ChatGPT and GPT-6.3 Astra in Fast mode. The run took 73 seconds. I trimmed the pauses and added a generated voiceover and music.

**“Hey Opensky, can you open Chrome?”** I play a few moves, hand over the game, then ask Opensky to put a screenshot of the board beside a poem in LibreOffice. We plan a night of stargazing in Excalidraw and pick a new desktop background from the Webb gallery.

[ Watch with captions · 3 min 40 s](https://saadkamal.github.io/opensky/#stargazing) ·

[MP4](https://saadkamal.github.io/opensky/demo/stargazing.mp4)·

[How I recorded it and image credits](https://saadkamal.github.io/opensky/#recording)

I edited together several real Linux runs, shortened the waits and added a voiceover. For unedited timings, see [the latency tests](#how-fast-is-it).

Onboarding, settings, and the main controls follow your operating system’s preferred language, with English as the fallback. The 0.7.0 installers support Korean and English. For a Simplified or Traditional Chinese interface, [build from the latest source](#build-from-source).

For Chinese, an explicit script (`zh-Hans`

or `zh-Hant`

) takes priority. Otherwise Taiwan, Hong Kong, and Macao use Traditional Chinese and other Chinese locales use Simplified Chinese.

The **Language** menu controls commands and replies independently. Changing the interface language does not change built-in command syntax or which languages a model understands.

To try Opensky without an account or key, choose **Skip for now**, type `label Hello`

and press Enter. A label should appear on your screen. [More offline commands ↓](#local-commands)

For voice control or questions about your screen, open **Connection** during setup or in **Settings**.

**Pick a model.**Opensky starts with**Gemini 4 Live**if you have a Google AI Studio key. It can also pick up a configured provider or an existing ChatGPT sign-in through Codex. If it finds neither, setup offers Gemini 4 Live first. You can always switch providers, change the model or[run one locally](/saadkamal/opensky/blob/main/docs/local.md). For speech, look for**Voice**or**Live audio + video**next to the model.- Select
**Continue → Check all permissions**. On Mac, allow Accessibility and Screen Recording, then reopen Opensky if prompted. On Windows, Opensky can’t control elevated windows. On Linux, it checks for the required desktop tools. Allow microphone access for voice. - Choose
**Start listening**or**Use text only**. For a text model, choose**Save changes**. The bar shows your provider and model below the input. Change either in**Settings → Connection**.

Press `Ctrl` + `Space` or choose **Show Opensky** from the tray. In 0.7.0 the compact bar keeps the model under your command. Drag the logo to move it. Settings opens at full width, then the bar returns to the spot you chose. Check **Preferences** for your shortcut if another app already uses it.

Important

Use **Stop** in the bar or tray to end the session. **Gemini Live and MiniCPM Live share your mic and primary screen even when you’re silent.** MiniCPM processes them locally. If you enable **Listen automatically on launch**, sharing starts as soon as you open Opensky. Close private windows and watch each action. [What leaves your computer?](/saadkamal/opensky/blob/main/SECURITY.md)

Where global shortcuts work, press `Esc` during a task to stop. Press it again within a second to hide the bar. On Hyprland, use the [stop shortcut](/saadkamal/opensky/blob/main/packaging/omarchy/opensky.lua) or run `opensky --stop`

.

**Try “point to the Search button.”** Opensky 0.7.0 checks the active window locally first. When it finds a matching control, it can point without sending a new screenshot to the model. For supported buttons, it can perform a requested click without moving your mouse. Review prompts let you inspect the proposed action and choose **Allow once** or **Cancel**. [How targeting and review work](/saadkamal/opensky/blob/main/docs/commands.md#how-opensky-checks-a-target)

**Using a gamepad to move the mouse?** Choose **Settings → Preferences → Pointer tolerance → Controller** if stick drift keeps pausing commands. It works without an account or API key. [How to test it](/saadkamal/opensky/blob/main/docs/commands.md#gamepads-and-pointer-drift)

[Read Opensky’s README in 74 languages](/saadkamal/opensky/blob/main/docs/languages/README.md). Each guide covers installation, permissions, choosing a model, local voice control, latency, costs and troubleshooting. I kept the setting names in English so you can find them in the app.

Open **Settings → Connection → Language**. Leave it on **Automatic** to switch languages, or pick one for short voice commands and replies. [See the picker](/saadkamal/opensky/blob/main/docs/screenshots/languages.png).

Try typing `Desplázate hacia abajo`

, `مرر للأسفل`

, `Sogeza chini`

or `向下滚动`

in Automatic mode. All four scroll down locally. More complex requests depend on your model. For offline speech, use [multilingual Whisper](/saadkamal/opensky/blob/main/docs/local.md#add-voice-with-whisper). [See which commands it recognized and how long they took](/saadkamal/opensky/blob/main/docs/benchmarks/whisper.md).

These screenshots show Opensky on macOS with sample data. Permission checks vary by desktop.

**“Scroll down” took 266 ms** on my Mac with local Whisper and my ChatGPT subscription connected. I measured from the last voiced audio block to the first changed pixels in an offscreen Electron window. I picked GPT-6.1 Terra for harder requests. The scroll itself used **zero screenshots, zero model calls and no OpenAI API key**. With just Whisper, the median was 267 ms.

All 20 warm scrolls went the right way in **262–271 ms**. I used generated speech on an M3 Max. A real microphone, OS input and physical display add work. Finding a button or finishing a task takes a different test.

** Get the same setup, see how it works and rerun the test →** ·

[Raw data](/saadkamal/opensky/blob/main/docs/benchmarks/README.md)·

[Engineering blog](https://saadkamal.github.io/opensky/inside-opensky/)

| I want to… | I’d start with | What I measured |
|---|---|---|
| Get started with live screen sharing | Gemini 4 Live and a
|
1.31 s to request a label after a color change. |
| Navigate quickly with my ChatGPT plan | Local Whisper + ChatGPT via Codex. Select Terra if your account offers it. Requires Opensky 0.7.0 or later. |
266 ms to see a scroll in the test window. A request that needs ChatGPT takes longer. |
| Keep speech and images on my computer | with
`qwen3-vl:2b-instruct` , or a vision model in .
|
1.14 s for the 2B model to point at a control from a screenshot. Built-in scroll commands skip the vision model. |

Those are three different tasks. [How I timed each one](/saadkamal/opensky/blob/main/docs/latency.md)

I asked Gemini Live to label the background color on a simulated desktop. Halfway through the voice clip, I switched the screen from blue to red. **All eight runs came back red**, four per model.

| Live model | Time to connect | End of speech to first action request |
|---|---|---|
| Gemini 4 Live · Google AI Studio | 0.83 s | 1.31 s |
| Gemini 3.8 Live · OpenRouter | 3.47 s | 1.16 s |

These are medians from real API calls with generated speech. Setup happens once per session. The second timer starts at the end of the clip and stops when an action is ready, before any click or keystroke. [See all eight runs and try the test yourself](/saadkamal/opensky/blob/main/docs/latency.md).

I asked each model to point at seven controls in the [original screenshots](/saadkamal/opensky/blob/main/docs/benchmarks/screenshots). The clock starts with an image in memory and stops when Opensky has checked the proposed mark. Every attempt counts, including misses.

| Vision model | Median wait | Points inside the control |
|---|---|---|
| Qwen3-VL 2B · Ollama | 1.14 s |
7/7 |
| Gemma 3 4B · Ollama | 1.58 s | 1/7 |
| Qwen4 35B-A3B ·
|

**MiniCPM Live** answered a different question. I changed the color of a circle while speaking. It named the new color in all six warm trials, with a median wait of **1.31 s** for text. Studio’s Memory Saver reduced the server’s sampled peak from **11.47 to 9.89 GiB** in a separate session. MiniCPM can answer questions on its own. For desktop actions, choose a vision model and Whisper.

[Run locally](/saadkamal/opensky/blob/main/docs/local.md) · [How I timed each task and corrected a scoring error](/saadkamal/opensky/blob/main/docs/latency.md#local-models) · [Raw results](/saadkamal/opensky/blob/main/docs/benchmarks)

### Does it work like [Skydive](https://learn.chatgpt.com/docs/features/skydive)?

[OpenAI’s Skydive](https://openai.com/index/meet-skydive/) streams screen video and voice to the model while it works. Opensky’s closest option is **Gemini Live**. It streams speech and checks for screen changes about once a second. A change immediately after a frame can take nearly a second to show up.

For “scroll down” I took a shortcut. Whisper starts transcribing while Opensky waits for the pause at the end of the command. If you keep talking, Opensky throws away that early transcript. If you stop and the command matches, it can scroll immediately.

[OpenAI’s speed test](https://openai.com/index/meet-skydive/) starts with new information on screen and ends with a click. My scroll test starts with the end of speech and measures a page moving. The results can’t establish which app is faster.

In Opensky 0.7.0, open **Settings → Connection → Help me choose** for a recommendation. [Compare the three setups](/saadkamal/opensky/blob/main/docs/fast-voice.md) or pick a provider below.

| In Settings → Connection | How it works | What you need |
|---|---|---|
| ChatGPT subscription · Codex | Sends a voice clip and screenshot after you pause. With
|

[Codex CLI](https://developers.openai.com/codex/cli/)signed in with ChatGPT. Choose a**Voice**model or enable**Use local Whisper for voice**in Opensky 0.7.0.`gemini-4-live`

.[Google Gemini API key](https://aistudio.google.com/apikey)`google/gemini-3.8-live`

.[OpenRouter key](https://openrouter.ai/settings/keys)with realtime access (alpha)`gpt-realtime-2.1`

.[OpenAI-compatible API](/saadkamal/opensky/blob/main/docs/screenshots/custom.png)· 0.7.0[local Whisper](/saadkamal/opensky/blob/main/docs/local.md#add-voice-with-whisper)for voice.`google/gemini-4-neon-fast`

.[AI Gateway key](https://vercel.com/d?to=%2F%5Bteam%5D%2F%7E%2Fai-gateway%2Fapi-keys)and optional[local Whisper](/saadkamal/opensky/blob/main/docs/local.md#add-voice-with-whisper)for voice.`google/gemini-4-neon`

when available.[OpenRouter key](https://openrouter.ai/settings/keys)and a[model](https://openrouter.ai/models)that supports images and tools. Look for**Voice**for audio.[Ollama](https://ollama.com/)with`qwen3-vl:2b-instruct`

or another installed vision model.[MonstarX Studio](https://github.com/saadkamal/monstarx-studio)[local API](/saadkamal/opensky/blob/main/docs/local.md#monstarx-studio)on this computer.[Studio’s MiniCPM server](/saadkamal/opensky/blob/main/docs/local.md#minicpm-live). No second model or API key.## Signing in, changing models and tuning voice speed

**ChatGPT.**Select**Sign in**or run`codex login`

. Opensky keeps Codex ready between requests. On supported models such as[GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), choosing**Fast**or**Ultrafast**also shortens the pause that ends a command from 360 to 260 ms. Both can use more of your allowance. If you pause mid-sentence, stick with**Use Codex settings**. A failed request never switches you to API billing.**Gemini Live.**Use the mic to start sharing.**Stop**ends both streams. In text-only mode, Opensky sends images on demand. Replies appear as text in the bar.**OpenAI Realtime.**Try[GPT-Realtime-2.1 mini](https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini)for short commands. Opensky uploads a screenshot when you start speaking and sends a fresh one if the screen has changed by the time you pause. Select a model or enter its ID. A saved choice overrides`OPENSKY_MODEL`

.**OpenAI-compatible API.**Open[Settings → Connection](/saadkamal/opensky/blob/main/docs/screenshots/custom.png)and enter the model ID your gateway uses. With`https://gateway.example.com/v1`

as the base URL, Opensky sends requests to`/v1/chat/completions`

. For a server on this computer, you can use an address like`http://127.0.0.1:8080/v1`

. Leave the key blank for a server that accepts anonymous requests. For voice, start[local Whisper](/saadkamal/opensky/blob/main/docs/local.md#add-voice-with-whisper)and click**Refresh**.[What the server receives and how to set an environment key](/saadkamal/opensky/blob/main/SECURITY.md#custom-gateways).**Vercel AI Gateway.**In**Settings → Connection**, choose**Vercel AI Gateway**, paste your gateway key and[pick a model](/saadkamal/opensky/blob/main/docs/screenshots/vercel.png). The default is[Gemini 4 Neon Fast](https://vercel.com/ai-gateway/models/google/gemini-4-neon-fast). It uses a higher-priced tier. For continuous voice and video, use**Gemini Live · Google AI Studio**with a Google key. The list shows models that advertise image input and tool calls. You can also enter a custom`provider/model`

ID. For voice, start[Whisper](/saadkamal/opensky/blob/main/docs/local.md#add-voice-with-whisper)and click**Refresh**. Audio stays on your computer. Vercel and the model provider receive the transcript and screen images when you need the model.**API keys.**Paste your key in Settings or set`GEMINI_API_KEY`

,`OPENROUTER_API_KEY`

,`AI_GATEWAY_API_KEY`

or`OPENAI_API_KEY`

before launch. Both OpenRouter options share one key. Switching providers turns off automatic listening until you enable it again.**Ollama.**Start Ollama, run`ollama pull qwen3-vl:2b-instruct`

and select the model in Settings. Opensky connects to`127.0.0.1:11434`

. Disable Ollama’s cloud features for offline use.

Opensky is free. Built-in commands and [local models](/saadkamal/opensky/blob/main/docs/local.md) have no API fees. ChatGPT uses your Codex allowance.

For paid APIs, I assumed 30 six-second voice commands per hour, one action and a follow-up per command, and a new session every three commands.

| Connection | 1 hour | 5 hours | 8 hours |
|---|---|---|---|
| OpenAI · GPT-Realtime-2.1 mini | $0.22 | $1.10 | $1.76 |
| OpenAI · GPT-Realtime-2.1 | $1.33 | $6.63 | $10.61 |
| Vercel AI Gateway · Gemini 4 Neon Fast | $0.92 | $4.58 | $7.34 |
| OpenRouter · Gemini 4 Neon | $0.55 | $2.76 | $4.41 |
| Gemini Live · 10 min of sharing per hour | $0.63 | $3.15 | $5.04 |
| Gemini Live · 60 min of sharing per hour | $3.08 | $15.39 | $24.63 |

Both Gemini Live estimates cover the same 30 commands. The difference is how long you leave sharing on between requests. [See the rates and adjust the estimate for your own use](/saadkamal/opensky/blob/main/docs/costs.md). All amounts are in USD.

Type one command at a time to skip the model. If you’re already sharing your screen or mic, press **Stop** first to end that stream.

Try `open downloads`

, `next tab`

, `zoom in`

, `double click`

and `bold the selection`

. For a follow-up, enter `scroll down a bit`

, then `a little more`

within 15 seconds. With local Whisper, the same shortcuts work by voice with Ollama, MonstarX Studio, Vercel AI Gateway and OpenAI-compatible APIs.

[Browse the local commands and see what stays on your computer →](/saadkamal/opensky/blob/main/docs/commands.md)

| Type this | What happens |
|---|---|
`open calculator` · `open files` · `open browser` |
Open an app. The available apps depend on your desktop. |
`scroll down` · `scroll up 400` |
Scroll under the pointer. |
`click` |
Click at the pointer. Submit with Enter. |
`type Hello` |
Type `Hello` into the active app. |
`press primary+a` |
Send Command+A on Mac or Ctrl+A on Windows and Linux. |
`label Look here` |
Show a temporary label on the screen. |
`screenshot` |
Copy the screen to the clipboard, replacing its contents. |
`record 3` |
Save a silent WebM in Movies or Videos. Choose 1–15 seconds. |

I ran `label`

20 times on an Apple Silicon Mac with the bar already open. The median was **7.7 ms** and the 95th percentile was **10.1 ms** from submission to the overlay update, before the screen refreshed. Try `npm run smoke`

on your machine.

Use Node.js 24 and npm. On Linux, install the [desktop tools](/saadkamal/opensky/blob/main/docs/linux.md) first.

```
git clone https://github.com/saadkamal/opensky.git
cd opensky
npm ci
npm start
```

| Command | Purpose |
|---|---|
`npm run check` |
Check formatting and run the offline tests. |
`npm run audit:deps` |
|

`npm run test:scroll`

[local Whisper](/saadkamal/opensky/blob/main/docs/fast-voice.md#run-the-test).`npm run test:gemini`

[Gemini Live request](/saadkamal/opensky/blob/main/docs/latency.md#run-it-yourself)with a simulated desktop. API charges may apply.`npm run smoke`

`npm run pack`

`npm run dist`

`npm run test:local -- ollama`

[Test a local model](/saadkamal/opensky/blob/main/docs/latency.md#local-models)on the sample screenshots.If you try Opensky on a new desktop, I’d love to hear which shortcuts worked and whether the clicks landed where you expected. [Report a bug](https://github.com/saadkamal/opensky/issues/new?template=bug.yml) or [find your way around the code](/saadkamal/opensky/blob/main/CONTRIBUTING.md).

Opensky is an independent project. You can use, change and fork the app under the [MIT license](/saadkamal/opensky/blob/main/LICENSE). The desktop drivers, tests and artwork are here too. You don’t need an Opensky account or a private backend. Third-party tools, models and hosted services have their own terms. [Benchmark credits](/saadkamal/opensky/blob/main/demo/README.md#credits).

Copyright 2026 Saad Kamal and Opensky contributors.

Source: https://github.com/saadkamal/opensky
