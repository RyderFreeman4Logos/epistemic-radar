# @light_foundry
**Light Foundry Notes**

Source: https://x.com/light_foundry/status/2079383079551115710?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @light_foundry (Light Foundry Notes)

- ID: `2079158726658060652`
- URL: https://x.com/light_foundry/status/2079158726658060652

Ported our 8x GB10 cluster to the v16 unified base + b12x sparse indexer. All measured, TP8.

prefill pp2048: 880 -> 1,101 tok/s @4k depth (+28% vs our old stack)
depth prefill: 1052 / 940 / 838 at 77K / 231K / 395K (was 653/441/319)
single-stream decode: 42.1 tok/s median
860K max_len serving, KV pool 903K tokens. needle recovered at 845K, still decoding 10.9 tok/s at that depth.

Two traps if you're on this base: cold inductor cache makes first-boot lazy compiles (~53s each) look exactly like a shm-broadcast hang. warm restart -> 3s, gone. and available KV drifts 47->41 GiB over repeated boots from GPU memory fragmentation. full node reboot resets it.

Thanks @anuntrapid_auto  your repo + patch pointer were the starting point. GLM-5.2 Int4-Int8Mix, fp8 sparse-MLA KV, MTP.

https://x.com/anuntrapid_auto/status/2077123292352204943

![image](https://pbs.twimg.com/media/HNqnpbaaIAAL5Qf.jpg?name=orig)
![image](https://pbs.twimg.com/media/HNqnwETa4AE_vko.png?name=orig)

> **Quoted reply chain (quote depth 1/20): @anuntrapid_auto/2077123292352204943**
>
> #### Q1 @anuntrapid_auto (llmwish.open)
>
> - ID: `2077123292352204943`
> - URL: https://x.com/anuntrapid_auto/status/2077123292352204943
>
> GLM-5.2-Int4-Int8 on 8× GB10: ~1,200 t/s prefill, 33–54 t/s avg decode (generic - coding/structured)  and memory remaining to run also a Mimo 2.5 in parallel for image/audio input, both tp 8.  https://forums.developer.nvidia.com/t/glm-5-2-int4-int8-on-8x-gb10-1-200-t-s-prefill-33-54-t-s-avg-decode-generic-coding-structured/376831
>  https://github.com/ciprianveg/gb10-glm-5.2
>
> ![image](https://pbs.twimg.com/media/HNNsoHYXsAAgFND.jpg?name=orig)
>
---

### T2 @pavel_4_ai (Pavel Stoev, M.Eng. P.Eng.)

- ID: `2079375294176047293`
- URL: https://x.com/pavel_4_ai/status/2079375294176047293

@light_foundry @4k why not NVFP4 ? https://huggingface.co/nvidia/GLM-5.2-NVFP4

---

### T3 @light_foundry (Light Foundry Notes)

- ID: `2079383079551115710`
- URL: https://x.com/light_foundry/status/2079383079551115710

@pavel_4_ai @4k Fair question. It's actually heavier, so ~5 GiB less KV per rank, and no 8-node run exists yet. Planning to just try it and post numbers.
