# Tweet by ayushagarwal027

Source: https://x.com/ayushagarwal027/status/2045053802156572697?s=12
Author: @ayushagarwal027

---

Async Rust is great. Until your binary won't fit the device.

Tweedegolf just published a sharp breakdown of async bloat and how to fight it:

• No awaits? Skip the state machine. Use `ready()`.
• Pass-through async? Return `impl Future` instead.
• Too many await points? Merge them : less assembly, more optimizer headroom.
• Big buffers by value? The state machine stores them twice. Pass references.

Small habits. Big savings : especially on embedded and serverless.

🔗 https://tweedegolf.nl/en/blog/235/debloat-your-async-rust