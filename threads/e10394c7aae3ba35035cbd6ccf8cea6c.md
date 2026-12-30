# @Blackwellboy
**BlackwellBoy**

Source: https://x.com/blackwellboy/status/2091532929856057360?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @LeimrothScott (Scott R. Leimroth)

- ID: `2091530947607020031`
- URL: https://x.com/LeimrothScott/status/2091530947607020031

Found out the hard way: on a DGX Spark, the standard Linux memory limit (cgroup MemoryMax) cannot see CUDA allocations at all. We allocated 12 GB of GPU memory inside an 8 GB limit. The limit saw 0.41 GB and never fired. A plain malloc test in the same setup was killed correctly, so the limiter works, it just can't see the GPU. We were only testing this because @sudoingX  dgx-spark-ling recipe documents that over-allocating unified memory reboots the whole box, so a working guard actually matters here. MemAvailable in /proc/meminfo tracks CUDA 1:1, watch that instead. Written up in Blackwellboy's model-serving-minefield: http://github.com/Blackwellboy/model-serving-minefield/issues/57 Truely a great resource thanks @Blackwellboy 

In plain terms: Linux lets you put a memory cap on any app. Cap it at 8 GB, and if it tries to use more, Linux kills that one app and everything else on the computer keeps running. Docker limits work the same way.
Running AI on a box like this means running a serving app. We use vLLM; plenty of Spark owners run Ollama or llama.cpp. That app loads a model file into memory, and those files are 20 to 100 GB. Nothing else on the machine comes close, so it's the one app you'd most want capped.
Turns out the cap can't see it. These apps get their memory from the NVIDIA driver rather than from Linux, and Linux doesn't count what the driver hands out. Our test used 12 GB under an 8 GB cap. Linux's meter read 0.41 GB. Nothing was killed.
Why it matters: if a model ever uses up all the memory, the cap was supposed to kill it and save the rest of the machine. Instead, nothing stops it. The whole machine locks up and you have to reboot it by hand.

![image](https://pbs.twimg.com/media/HQaaWhraUAAA5_k.png?name=orig)

---

### T2 @Blackwellboy (BlackwellBoy)

- ID: `2091532929856057360`
- URL: https://x.com/Blackwellboy/status/2091532929856057360

@LeimrothScott such a useful find…exactly the kind of Spark specific behaviour that looks safe on paper and only shows itself once someone actually pushes it properly…really glad you documented it and added it to Minefield this is the stuff that can save someone hours of pain later 👏
