# @tonysimons_
**Tony Simons**

Source: https://x.com/tonysimons_/status/2077923978249724073?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @tonysimons_ (Tony Simons)

- ID: `2077923978249724073`
- URL: https://x.com/tonysimons_/status/2077923978249724073

## Hermes Agent Master Class Part 9: Browser and Computer Use

Every tool in this series so far has been text-based. The terminal runs commands and returns text. The file tools read and write text. Web search returns text. Even the cron system is text input to text output.

Browser automation and computer use break that pattern. The browser tool navigates real websites, clicks real buttons, fills real forms. The computer use tool drives the actual desktop -- clicking, typing, scrolling, dragging -- on macOS, Windows, and Linux. Your cursor doesn't move. Your focus doesn't shift. The agent works alongside you on the same machine.

These are the tools that let Hermes operate in interfaces that were never designed for APIs.

## Browser Automation

 

The browser toolset turns Hermes into a real web browser. It navigates pages, clicks elements, types text, takes screenshots, runs JavaScript, and scrolls. The agent sees the page as an accessibility tree -- a text-based snapshot with numbered ref IDs for every interactive element. It clicks @e5 to press a button, types into @e3 for a search field, and reads the console for JavaScript errors.

Five backends cover different use cases. Browserbase cloud mode gives you managed cloud browsers with residential proxies and CAPTCHA solving -- useful when sites fight bots.

Browser Use and Firecrawl are alternative cloud providers with their own anti-detection features. Local Chromium via CDP attaches to your own Chrome or Brave through DevTools Protocol. And the default local mode uses a Chromium install driven by the agent-browser CLI.

The hybrid routing feature is worth calling out. With a cloud provider configured, public URLs go through the cloud browser while localhost, 192.168.x.x, and other private addresses automatically route to a local Chromium sidecar. 

Your local dev server never touches a cloud provider's network. The agent can screenshot http://localhost:3000 and scrape https://github.com in the same conversation without switching providers.

The web form example from the docs is the best demonstration. The user says "Sign up for an account." The agent navigates to the signup page, takes a snapshot, sees the form fields with ref IDs, types the email and password into the right inputs, clicks the create account button, and takes another snapshot to confirm success. That's an interaction that was impossible for text-only agents.

## Computer Use

 

Computer use extends the same principle to the entire desktop. The agent can capture any visible window as a screenshot with numbered overlays on every interactive element. It clicks by element index, not pixel coordinates -- dramatically more reliable. It types text, presses key combos, scrolls, and drags.

The background execution model is the key design choice. When the agent clicks something, your real OS cursor stays where it is. The window it's operating on never comes to front. Virtual desktops don't switch. The agent works on your machine while you keep working on your machine. A tinted overlay cursor shows where the agent is acting so you can see what it's doing without losing your place.

The agent cursor is session-scoped. Each Hermes session and each subagent gets its own cursor identity, so concurrent work doesn't produce confusing double-cursor behavior.

Computer use works with any tool-capable model -- Claude, GPT, Gemini, or an open model on a local endpoint. There's no vendor-specific schema to worry about. The toolset speaks MCP over stdio to cua-driver, an open-source background driver that handles the platform-specific accessibility stack.

## The Capability Surface

 

Browser and computer use overlap in capability but serve different purposes.

Browser automation operates inside a Chromium instance. It's isolated from your machine. The agent can't accidentally open a random app or mess with system settings. It navigates websites as a browser session with its own cookies, cache, and fingerprint. The session is automatically cleaned up after inactivity.

Computer use operates on your actual desktop. The agent can open apps, interact with native dialogs, and navigate UIs that have no web equivalent. It can find your latest email from Stripe, open a document in your text editor, or configure a system setting on your behalf. 

This power comes with guardrails -- destructive actions require approval, dangerous key combos are hard-blocked, and the agent's system prompt explicitly prevents it from clicking permission dialogs or typing passwords.

For web-only tasks, use the browser toolset. It's faster, cheaper, isolated, and doesn't need platform-specific permissions. For native desktop tasks -- interacting with apps that have no web interface -- use computer use.

## Safety and Guardrails

 

Both tools have multiple layers of protection.

The browser toolset has no dangerous command concerns because everything runs inside an isolated browser session. The main limitation is what it can't do: it can't download files from the browser, it relies on the accessibility tree rather than pixel coordinates, and sessions expire based on your provider's plan.

Computer use has a more extensive safety model. Every capture that shows a permission dialog is flagged. Actions that would empty the trash, log out, lock the screen, or force delete are hard-blocked at the tool level. Key combos like the Windows key are filtered. 

Typing dangerous shell patterns is blocked. Screenshots are treated as data, not instructions -- the agent is told not to follow directives embedded in screenshots, which prevents prompt injection via UI.

The approval gating means you see every computer use action before it executes. In the CLI, you get an interactive prompt. On messaging platforms, you get approval buttons. The guard can be set to manual mode in config to require confirmation for every action.

## Token Efficiency

 

Screenshots are expensive. A single 1568x900 screenshot costs roughly 1500 tokens. A 20-action session without optimization would burn through context in minutes.

Hermes applies four optimizations. The adapter keeps only the three most recent screenshots in context -- older ones become placeholder text. The context compressor strips old image parts from tool results. 

Each image is counted at Anthropic's flat rate of 1500 tokens regardless of its base64 length. And on Anthropic, old tool results are cleared server-side. A full session typically costs around 30K tokens of screenshot context instead of 600K.

The accessibility-tree mode is the fallback for text-only models or when you want to save tokens entirely. The agent gets the structured tree without the screenshot. It can still navigate, click, and type -- it just can't see visual layout.

## What This Changes

 

Browser automation means the agent can interact with any website, including the ones that fight bots and the ones that depend on JavaScript rendering. 

Computer use means the agent can interact with any application on your desktop, including the ones that have no API and the ones that were never designed for automation.

Both tools extend Hermes into spaces that text-only agents can't reach. If you can see it on screen, the agent can probably interact with it.

The agent can see and click. But managing multiple agents, each with their own tasks and contexts, needs a coordination layer. 

The next article is about kanban -- durable work boards that turn open tasks into claimable, recoverable, schedulable work across multiple agents.

See ya in the next one! 🤘
