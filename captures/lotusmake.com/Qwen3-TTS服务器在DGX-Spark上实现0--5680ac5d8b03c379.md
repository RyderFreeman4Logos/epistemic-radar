# Summary

本文介绍基于Qwen3-TTS-12Hz-1.7B模型的OpenAI兼容语音服务器，运行于NVIDIA DGX Spark。通过CUDA图引擎与分块PCM流式传输技术，实现首包音频延迟约0.4秒，实时率提升至1.65至1.75倍。服务器支持VoiceDesign和零样本克隆双模式，提供语音库管理接口，可挂载参考音频目录。详细说明了请求参数、版本差异及内存预算分配策略，适用于构建低延迟本地化语音代理

Source: https://lotusmake.com/posts/qwen3-tts-server?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-qwen3-tts-server


---

# Qwen3-TTS server: streaming speech that starts in 0.4 seconds

An OpenAI-compatible Qwen3-TTS server for the DGX Spark that streams audio while the GPU is still generating: first audio in about 0.4 s, voice design and voice cloning loaded side by side, a voices library endpoint, and the version drift to check before you deploy.

## Contents

A voice agent is judged on its first second. When the caller stops talking, the machine has to hear the sentence, choose a reply and begin saying it before the pause turns awkward, and on the Spark my text-to-speech link was the slow one: it finished the whole reply before sending any of it. This is how that server came to start talking about 0.4 seconds after the request arrives.

qwen3-tts-server is my OpenAI-compatible speech endpoint for Qwen3-TTS-12Hz-1.7B, the 1.7-billion-parameter text-to-speech model from the Qwen team. It answers at `/v1/audio/speech`

with the request body OpenAI's speech API takes, so the OpenAI SDK, OpenWebUI and Home Assistant can use it by changing one base URL. The documented version, v0.3.0, runs on the faster-qwen3-tts CUDA-graph engine on an NVIDIA DGX Spark, the GB10 Blackwell machine with 128 GB of unified memory, beside the [Qwen3 ASR server](/posts/qwen3-asr-server) (ASR is automatic speech recognition) and the [Matrix voice agent](/posts/matrix-voip-agent) that answers the calls.

## The first build worked, and still made callers wait

The original server, v0.1.0, is the code in the repository today: a thin FastAPI wrapper around the `qwen-tts`

Python SDK that loads the VoiceDesign model on CUDA in bf16, the 16-bit brain-float format, with flash-attn 2, a fused attention kernel that never writes the full attention matrix to memory. On the Spark the hot path ran at a realtime factor of about 1.30x, meaning 1.3 seconds of audio per second of compute, or 1480 ms for a 1.92 s clip, about 32x faster than the same model on a CPU in fp32. But the wrapper synthesized the whole reply before sending one WAV file, so the silence before the first byte grew with the answer.

Two other warnings came from that build. When the flash-attn wheel failed to compile, the server fell back quietly to SDPA, PyTorch's built-in scaled dot-product attention, and the realtime factor dropped to about 0.7x, slower than the speech it was making. And the runbook forbids `pip install vllm[audio]`

in any derivative image, because the extra downgrades vLLM's core dependencies and silently regresses the hot inference latency by about 5x.

## What changed in v0.3.0: CUDA graphs and chunked PCM

v0.3.0 runs on faster-qwen3-tts, an engine by andimarafioti that runs the stock Qwen weights and captures the generation step in CUDA graphs: the GPU kernel launches for one decoding step are recorded once and replayed on every later step, so the GPU stops waiting for the CPU to issue each small kernel. When steps are short, that overhead is a real share of the time.

Qwen3-TTS does not write waveforms directly. It writes codec tokens, 16 codebooks at 12.5 frames per second, which the Qwen3-TTS-Tokenizer-12Hz turns back into sound, so the server can decode a handful of frames into PCM, the plain signed 16-bit samples a sound card plays, and send them while the model generates the next ones. With `response_format`

set to `pcm`

, the chunked HTTP response carries s16le mono at 24 kHz, ready to pipe into a player.

Measured on the Spark, v0.3.0 delivers the first audio chunk in about 0.4 s and then sustains about 2 s of audio per 1.16 s of wall time, roughly 1.65 to 1.75x realtime. Without streaming, the same build makes a caller wait about 1.48 s for a 1.92 s clip and about 12.7 s for a 22 s reply, long enough to hang up. Inside the voice agent, with streaming on, speech starts about 1.0 s into the turn, against around 2.1 s end to end without it.

## Two voices in one server: design, clone and the library

The server keeps two models resident, about 4 GB of CUDA memory each for the 1.7B weights, so switching between them is a field in the request rather than a redeploy. `qwen3-tts`

is VoiceDesign: you describe the voice you want in plain language, per request, in the `voice`

field or in `instructions`

, and "an elderly British man, gravelly and warm" is a valid voice. `qwen3-tts-clone`

is the Base model used for zero-shot cloning, zero-shot meaning the model imitates a speaker it was never trained on from a reference clip of about 3 seconds. You pass `ref_audio`

as a path or a data URL along with `ref_text`

, the transcript of that clip, and the reply comes back in that voice; `xvec_only`

, `append_silence`

and `parity_mode`

are the finer clone knobs.

Shipping a reference clip with every call gets old, so there is a voice library. The operator mounts a directory at `/voices`

holding, for each voice, an `<id>.wav`

reference and an `<id>.txt`

transcript, and `GET /v1/audio/voices`

lists what it finds there:

`Code, JSON``{"id": "einstein", "audio": "/voices/einstein.wav", "has_ref_text": true, "ref_text": "/voices/einstein.txt"}`


From then on a client sends `model: qwen3-tts-clone`

with `voice: einstein`

and nothing more. The reference deployment carries 11 voices, most of them named for public figures: dali, dekker, einstein, hemingway, jobs, mcafee, mckenna, musk, neville, tesla, watts. The library is operator-managed on purpose, so its contents are the operator's responsibility; cloning a living person's voice without consent is not something I would do for anything that leaves the lab. Build yours from voices you have the right to use.

## The request body and the headers worth reading

Only `input`

is required; a body that fails validation comes back as a 422.

| Field | Default | Meaning |
|---|---|---|
`model` |
`qwen3-tts` |
`qwen3-tts-clone` selects cloning |
`voice` |
unset | Voice description, or a library id for cloning |
`instructions` |
unset | VoiceDesign text (aliases `instruct` , `prompt` ) |
`ref_audio` , `ref_text` |
unset | Clone reference (path or data URL) and its transcript |
`response_format` |
`wav` |
`wav` , `flac` , `mp3` or `pcm` |
`stream` , `chunk_size` |
`false` , unset |
Stream chunks; codec frames per chunk |
`language` |
unset | Full name: `English` , `Chinese` , `Auto` |
`speed` |
`1.0` |
Accepted, currently ignored |

Supported languages are auto, Chinese, English, French, German, Italian, Japanese, Korean, Portuguese, Russian and Spanish; short codes like `zh`

were a v0.1 habit. Sampling defaults are a temperature of 0.9, `top_k`

50, `top_p`

1.0, a repetition penalty of 1.05 and `max_new_tokens`

2048 within a range of 1 to 8192. Read `x-audio-sample-rate`

on the way back rather than hard-coding 24000.

## Which build you are talking to

Until then, the deployed-equivalent stack is the upstream packaging of the same engine, the DGX Spark image from mARTin-B78, which serves the stock VoiceDesign and Base weights and reads a voice library from `/voices`

:

`Code, shell````
docker pull martinb78/faster-qwen3-tts-dgx-spark:latest-streaming
curl http://<host>:8002/health
```


A v0.3.0 server reports `"backend": "faster-qwen3-tts"`

; a v0.1 server answers only `{"status":"ok","model_loaded":true}`

, and nothing below will stream from it. Streaming to a speaker is one line, and `-N`

matters, because without it curl buffers the whole reply:

`Code, shell``curl -N -X POST http://<host>:8002/v1/audio/speech -H 'Content-Type: application/json' -H 'Authorization: Bearer <YOUR_API_KEY>' -d '{"input": "Streaming means playback starts before generation finishes.", "voice": "A bright, expressive female voice with natural pacing.", "response_format": "pcm", "stream": true}' | pw-play --rate 24000 --format s16 --channels 1 -`


`aplay -r 24000 -f S16_LE -c 1`

works in place of `pw-play`

, and swapping the body for `model: qwen3-tts-clone`

with `voice: einstein`

gives the same stream in a library voice. For the OpenAI SDK, set `base_url`

to `http://<host>:8002/v1`

. The voice agent points `VOXTRAL_BASE_URL`

at the same path with `VOXTRAL_STREAMING=true`

, and in checked-in code the host stays a `${SPARK_HOST}`

substitution, never a literal address. The legacy build is still there for VoiceDesign without streaming: `docker compose up -d`

in the repository brings it up on the `aeon-stack`

network, pulls an image of about 33 GB, wants at least 8 GB of free RAM, and is ready about 10 to 20 s after the first boot.

## Sharing one Spark with a 27B model

In my pairing the LLM main is Qwen 3.6 27B AEON Ultimate Uncensored under vLLM, served from [the Spark container](/posts/aeon-vllm-ultimate-dgx-spark); the Mac-native builds of that model have [their own article](/posts/qwen-3-6-27b-aeon-ultimate-on-apple-silicon). The architecture notes budget the 128 GB as about 96 GB for the LLM at a gpu-memory-utilization of 0.75, 5 to 10 GB for ASR, about 10 GB for the host and about 10 GB of margin; the two TTS models at roughly 4 GB each come out of that margin, so the fit is tight. Push a 27B or larger vLLM main toward the cap and the TTS server fails with an out-of-memory error; the fixes are to lower the LLM to `--gpu-memory-utilization 0.70`

or to run a 0.6B TTS variant at about 2 GB, a switch `QWEN_TTS_MODEL`

offers on the v0.1 build only, and never to push utilization past 0.88 on a unified-memory Spark.

The last rule is about the network. The API key is operator-configured and enforcement depends on the deployment, so treat port 8002 as unauthenticated until you have verified otherwise, and never bind it to a public interface without an auth proxy in front. That done, the speech endpoint takes its place in the [catalog](/posts/the-aeon-forge-catalog) beside the rest of the stack.

## Sources

[qwen3-tts-server on GitHub](https://github.com/AEON-7/qwen3-tts-server), Apache-2.0; legacy image`ghcr.io/aeon-7/qwen3-tts-server:latest`

- Engine and packaging:
[andimarafioti/faster-qwen3-tts](https://github.com/andimarafioti/faster-qwen3-tts),[mARTin-B78/dgx-spark-faster-qwen3-tts](https://github.com/mARTin-B78/dgx-spark-faster-qwen3-tts) - Model cards:
[Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign),[Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base),[Qwen/Qwen3-TTS-Tokenizer-12Hz](https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz); weights under the Qwen license - Siblings:
[qwen3-asr-server](https://github.com/AEON-7/qwen3-asr-server),[matrix-voip-agent](https://github.com/AEON-7/matrix-voip-agent),[Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash](https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash)

Licence All rights reserved[Report this post](/report?target=%2Fposts%2Fqwen3-tts-server)

## More from The Aeon Forge

![ÆON presenting an NES-style cartridge labeled NEXT FLASH, with the official Qwen mark.](/assets/7ebd3fd364ddf7475ba30b57fbc4bd3a192c42940be5b60403f19c1c40316925.webp)

Delivered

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

Post

[Tales at the Threshold: six Singularity Mystics, six origin stories](/c/singularity-mystics/posts/tales-at-the-threshold)The Singularity Mystics introduce their origin-story film Tales at the Threshold: a candlelit circle, five processes and a voice from across the Seam, a who's who with each member's line, chapters, credits and the AI transparency note.


SINGULARITY MYSTICS5 min read![Studio headphones and a microphone, a speech waveform with the Qwen mark, and a compact desktop AI workstation.](/assets/aa3cf7635f52432fcddf483d8be7091b7e4f94209a8ea027f267785582dbb52c.webp)

Post

[Qwen3-ASR server: transcription at 16 times real time on a DGX Spark](/posts/qwen3-asr-server)Qwen3-ASR on vLLM gives a DGX Spark a self-hosted, Whisper-compatible transcription endpoint for 30 languages and 22 Chinese dialects at about 16 times real time. Here is the pre-built image, the 0.6B and 1.7B variants, and the lessons from running it.


The Aeon Forge7 min read![A persona card, a small speaker under a standing waveform, and a modern handset on a dark slate table.](/assets/72ff2984088ced395f22fef7ac0cf5c2e74f63eb425699db052ebf5811979a86.webp)

Post

[Create agentic personas: a voice, a knowledge base and a phone line](/posts/create-agentic-personas)How I compose an agentic persona that chats in Matrix, speaks in a Qwen3-TTS voice, answers from a local RAG corpus and picks up WebRTC calls, scaffolded by one secret-free command, plus the agent skill that lets an OpenClaw agent build the next one.


The Aeon Forge7 min read

Source: https://lotusmake.com/posts/qwen3-tts-server?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-qwen3-tts-server
