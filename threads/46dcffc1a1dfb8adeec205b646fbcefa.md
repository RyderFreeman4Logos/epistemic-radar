# @SpaceTimeViking
**ÆON FORGE ✨**

Source: https://x.com/spacetimeviking/status/2133287401447424277?a=0OTN97J-c0qHDb07B6s&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Haki0x (Haki0x)

- ID: `2133202461221351774`
- URL: https://x.com/Haki0x/status/2133202461221351774

My last Qwen4 post was v1.2.0. I’ve just shipped v1.6.0 for one NVIDIA DGX Spark.

I only ship a speedup for stock Qwen4 if my quality checks hold up.

On the 256K code test, my last chart showed 4,054 input tokens/s. This one shows 4,614 (+13.8%). Prose went from 4,135 to 4,576 (+10.7%). Those are single-stream cold prefill results from separate runs with different settings and trial counts.

What happened to quality?

• SixCat strict went from 91/120 to 93/120 (+1.67 percentage points). Code went from 15/20 to 16/20.
• Tool Eval Hard held at 190/208.
• Local Coding Eval passed 33/38 tests and solved 4/6 tasks in the latest rerun.
• Chronos scored 84/100. The rubric changed, so I’m leaving out the old score.

For short code prompts, I measured 79.4 output tokens/s with one client and 268.4 total with four. That includes prompt time, with 256 output tokens per request.

What changed since v1.2.0?

I moved structured-output masking onto the GPU and switched the default drafter from separate DFlash2 weights to Qwen4’s embedded MTP head with four draft tokens. Patch 0023 fixes the CUDA graph cleanup and cache reuse issue.

PRESET=coding gives you four 512K slots, adaptive reasoning and lean prefill. The prompt cache drops from 36 to 12 GiB. In a separate, matched test of the two presets on the 22-patch build, the first token arrived 0.39 s earlier on fresh 63K prompts. Prefill improved 2.76%. Decode stayed within normal variation.

Stock Qwen4 is still the default. LIBERATED=1 loads AEON-7’s abliterated AEON4 checkpoint. In the same rerun, AEON4 scored 14/20 on SixCat code against 16/20 for stock. Both got 17/20 on tools. The overall gap was larger at 79/120 versus 93/120.

I also published the shell-free Chainguard image on Hugging Face’s Xet-backed registry. I pulled all 787.8 MB into an empty directory in 10.25 seconds on my connection and verified every layer. That’s just the container. Model weights download separately.

The Grype reports for v1.2.0 and v1.5.0 each showed 0 CVEs at scan time. I don’t have a verified scan for v1.6.0 yet.

https://huggingface.co/containers/devopsfortunato/qwen4-35b-a3b-spark-tensorfold

Repo, credits and the #2 bug report are in the first reply.

![image](https://pbs.twimg.com/media/HZqn6iXWQAAXaJz.png?name=orig)

---

### T2 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2133279738341064766`
- URL: https://x.com/SpaceTimeViking/status/2133279738341064766

Interesting results, all my quality tests came back either flat with stock, or better. 

Are you using a limited ngram search for performance boost that might impact the quality results especially since I preserve the ngram table in BF16. 

Was that a test of my FP8 version or the NVFP4 version?

---

### T3 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2133281228224614486`
- URL: https://x.com/SpaceTimeViking/status/2133281228224614486

I did just publish a fresh recipe and inference engine with some major bug fixes so curious what you see if you test that out. Have not completed tests for FP8 or BF16 but would be great to see what you get on NVFP4 which should still have some solid quality even though it's at a disadvantage from FP8

---

### T4 @Haki0x (Haki0x)

- ID: `2133282986766512174`
- URL: https://x.com/Haki0x/status/2133282986766512174

@SpaceTimeViking Gonna test tonight and share the result

---

### T5 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2133283694182084652`
- URL: https://x.com/SpaceTimeViking/status/2133283694182084652

@Haki0x Were the original results you got above from the NVFP4 Aeon4 quant?

---

### T6 @Haki0x (Haki0x)

- ID: `2133284186744398078`
- URL: https://x.com/Haki0x/status/2133284186744398078

@SpaceTimeViking Are you referring to the graph? The graph is the base fp8 image of qwen. I added the option with yopur fp8 recipe for the "liberated" option and the quality was slightly worse. As i said, I gus it is due to the conversion i made for tensorfold.

---

### T7 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2133287401447424277`
- URL: https://x.com/SpaceTimeViking/status/2133287401447424277

@Haki0x AHHH, that might make sense. I would be curious if you ran my FP8 in the aeon-vllm-ultimate inference engine how that would differ. 

What conversion did you have to do to run it in TensorFold?
