# @wuzhige4pixel
**武止戈👽🦀相比于《1984》, 我宁可《2012》**

Source: https://x.com/wuzhige4pixel/status/2106263585769001318?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @wuzhige4pixel (武止戈👽🦀相比于《1984》, 我宁可《2012》)

- ID: `2106263585769001318`
- URL: https://x.com/wuzhige4pixel/status/2106263585769001318

近期，本地推理领域的3个颠覆性的大项目:
@0xBakeer: https://github.com/0xBakeer/TandemLLM

@ashxhart: https://github.com/ashhart/TensorFold

@coldniko: https://github.com/Niko1221/Strata

对推理性能的提升幅度是草稿模型级别的，非常值得深入研究

CC @mylifcc @SpaceTimeViking @mr_r0b0t @Chinese_XU @wquguru @chaojidigua

> **Quoted reply chain (quote depth 1/20): @0xBakeer/2105053472009646290**
>
> #### Q1 @0xBakeer (0xBakeer)
>
> - ID: `2105053454641041537`
> - URL: https://x.com/0xBakeer/status/2105053454641041537
>
> The engine from Sunday's demo is out today, with the code and the weights. And a paper.
>
> The paper is about one decision the engine makes every round. A drafter guesses a tree of up to 31 next tokens and the big model checks the whole tree in one pass, so somebody has to decide how big that tree should be.
>
> It measures what a check costs on the Spark and cuts the tree to the size that pays best. 49.9 tok/s on the benchmark row. A fixed draft of 8 does 47.1, a fixed 16 does 44.8, and the same weights with no drafter do 13.7.
>
> 6 min of video: the cut, the dashboard, opencode doing a task on it, and the caches. Links are in the last post.
>
> [video](https://video.twimg.com/amplify_video/2105047636386439169/vid/avc1/1920x1080/ynNxs_L7A8Xysuux.mp4?tag=29)
>
> ---
>
> #### Q2 @0xBakeer (0xBakeer)
>
> - ID: `2105053457967124903`
> - URL: https://x.com/0xBakeer/status/2105053457967124903
>
> Checking 16 guesses costs the same as checking 8.
>
> At 1k context, one verify pass on the Spark takes 75.5 ms for 8 rows, 74.4 for 16, 83.1 for 24 and 87.8 for 32. The cost goes up in steps, with a flat step between 8 and 16.
>
> My old router used one flat price for the verify, and the price was wrong. Most requests sat on the wide draft and paid about 6.8 ms extra per step.
>
> StairCut measures the staircase per context length, from 1k to 32k. At 32k the extra rows cost more. Then every round it builds a candidate tree and cuts it to the node count with the most expected committed tokens per millisecond, at the measured price, snapping to 7, 15, 23 or 31 nodes. It also decides per round whether the lookup drafter, the one that copies from the context, is enough on its own.
>
> Same 25 texts forced through every setting: 90.5 tok/s average against 82.0 for a fixed block of 16 and 59.3 for a fixed 8. Above block 16 on 23 of the 25 texts, above block 8 on 22.
>
> ---
>
> #### Q3 @0xBakeer (0xBakeer)
>
> - ID: `2105053461993959667`
> - URL: https://x.com/0xBakeer/status/2105053461993959667
>
> The dashboard can show precisely what the current request is doing atm, its decode and prefill speeds
>
> ---
>
> #### Q4 @0xBakeer (0xBakeer)
>
> - ID: `2105053465927880864`
> - URL: https://x.com/0xBakeer/status/2105053465927880864
>
> Coding agents resend the whole conversation on every turn. At 128k that resend was the part you wait for, and now you wait for it once.
>
> Cold first read of a 128k prompt: 208.3 s. Next turn of the same conversation, 1.1 s. 64k goes from 93.7 s to 0.6 s, and 32k from 44.4 s to 0.3 s.
>
> ---
>
> #### Q5 @0xBakeer (0xBakeer)
>
> - ID: `2105053469434409417`
> - URL: https://x.com/0xBakeer/status/2105053469434409417
>
> One line installs it on a Spark:
>
> curl -fsSL https://raw.githubusercontent.com/0xBakeer/TandemLLM/main/install.sh | bash
>
> It checks the GPU, downloads the base model, the NVFP4 weights and both drafters, then starts an OpenAI-compatible server with a dashboard.
>
> I only have the one Spark. Other CUDA GPUs are best effort and I have not run it on any of them.
>
> ---
>
> #### Q6 @0xBakeer (0xBakeer)
>
> - ID: `2105053472009646290`
> - URL: https://x.com/0xBakeer/status/2105053472009646290
>
> Paper, StairCut: sizing speculative draft trees on a measured verification-cost staircase. Zenodo preprint, CC BY 4.0.
> https://doi.org/10.5281/zenodo.23045275
>
> Engine, TandemLLM, AGPL-3.0 or commercial:
> https://github.com/0xBakeer/TandemLLM
>
> Weights, Apache-2.0, quantised once to NVFP4 from Qwen's BF16 release:
> https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4
>
> Drafters:
> https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b16
> https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b8
>
