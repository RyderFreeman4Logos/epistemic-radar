# @fi56622380
**fin**

Source: https://x.com/fi56622380/status/2070276646993829950?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @fi56622380 (fin)

- ID: `2070276646993829950`
- URL: https://x.com/fi56622380/status/2070276646993829950

https://t.co/1nBmcclbXt

---

## AI Semiconductor Endgame: 2026 (II)

As semiconductors structurally evolve toward AI inference as the main storyline, memory and storage have become the biggest bottleneck. 

The market's biggest doubt about memory and storage is this: can HBM/DRAM/SSD escape traditional cyclicality? If they can, how long can it last? Will there come a day when they return to traditional cyclicality? 

Will the GPU architectural evolution path that depends on HBM's exponential growth stop? When will it stop?

How big is the impact of CXMT's capacity expansion? Will it drag this market back into the cyclical mire?

-----------------------------------

Everything is cyclical, and memory's cyclicality is especially strong. The biggest source is that the capacity-expansion cycle is too long, making it impossible to expand quickly and creating a mismatch with periods of demand shortage.

Several possible ways to escape traditional cyclicality

1. Customization:     products aren't interchangeable, capacity can't be freely shifted, and      long-term contracts are required.

1. Structural      exponential demand growth: the demand curve itself is      very steep, and supply perpetually fails to catch up.

1. Fast      technological iteration: each generation rapidly      obsoletes the last.

Satisfy any one of these, and you can partially escape traditional cyclicality; satisfy two or three, and you can escape most of it.

By this framework, HBM satisfies roughly two and a half out of three.

1. Customization (weak, counts as half)

HBM does have a customization and NVIDIA-codesign component, but it isn't very strong. The truly custom part is only in the packaging and the base die; the dozen-plus DRAM dies stacked on top are still fully JEDEC-standardized.

For example, when Samsung's HBM3E failed NVIDIA's qualification and its share fell all the way from roughly 60% to 17%, it didn't write off that capacity as dead stock — it simply turned around and supplied it to Google's TPU and AMD.

Physically, the HBM3E going to NVIDIA and the HBM3E going to AMD are the same thing. So the capacity is still partially free to shift.

Customization after HBM4 is somewhat greater. C-HBM4E is an HBM4E memory stack with a custom base die. But the base die can be customized in multiple ways, including integrating custom logic and/or cache onto it. A more complex approach is to put the HBM4E memory controller and a custom die-to-die interface directly into the logic base die. SemiAnalysis mentions that OpenAI, NVIDIA, and AMD are each doing custom HBM work, but this refers to base-die customization — the DRAM layers on top are still standard.

Because of this partial-customization characteristic, HBM mainly requires collaboration on packaging, which forces customers to sign long-term contracts — but the capacity really can be shifted, so HBM barely counts for half.

2. Structural exponential demand growth (satisfied)

The most intuitive reason is that the hardware-upgrade demand of NVIDIA's token factory token throughput drives extremely fast generational upgrades in HBM bandwidth, along with exponential growth in HBM size demand.

This condition is essentially the conclusion of the previous piece, AI Semiconductor Endgame: 2026 (I):
token throughput = HBM size × HBM bandwidth, doubling every generation.

HBM size per GPU grows roughly 40%+ per year. The steepness of this demand curve is very hard for the DRAM supply side — 14% wafer growth multiplied by 9% density improvement — to keep up with.

In hardware, because of the attention phase's extremely high bandwidth and extremely high memory-size requirements for KV cache, HBM has a unique status. Even if HBM prices rise three to five times, the marginal token throughput gained by spending money on HBM is still far more cost-effective than spending it elsewhere.

The other memory paths — SRAM, HBF, CXL, PIM — currently cannot compete head-on with HBM on its core battleground of KV cache/attention. For at least the next five years, possibly longer, it's unlikely any substitute path will be found.

3. Fast technological iteration (satisfied)

The DDR3 era lasted 15 years and we're still only in the DDR5 era, whereas HBM's upgrade cadence is basically one generation every two years — much, much faster than traditional DDR, and lately there's even an accelerating trend. HBM size × HBM BW doubles every generation, and so far this pattern holds perfectly.

With an HBM upgrade every two years, NV GPU speed has basically risen exponentially: 2TB/s → 3.5TB/s → 4.8TB/s → 8TB/s → 22TB/s. And HBM speed is in perfectly linear proportion to inference token throughput. The marginal cost of using last-gen HBM becomes uneconomical, so everyone is motivated to use the newest product as much as possible — it's pricier, but the return it brings (token throughput) is greater.

The logic of the token factory era is: the more you upgrade technology (HBM bandwidth), the more you earn.

This speed gap creates a situation similar to CPUs: old products depreciate fast, so the value of hoarding declines. For instance, HBM3's value depreciated very fast, and today mainstream products basically won't use it anymore.

So HBM makers' rational choice has shifted from competing on current capacity to capture market share (quantity competition) to competing on technology — on stability and HBM speed, on next-generation qualification share on NVIDIA's platform (quality competition). This avoids the prisoner's dilemma of the traditional cycle's downturn, where nobody is willing to cut production and surrender market share.

 

-----------------------------------

Comparing HBM with traditional DRAM, it satisfies two and a half of the three conditions. So can HBM escape traditional cyclicality?

The mainstream narrative on the source of memory cyclicality is that DRAM has commodity attributes (no differentiation → price wars → inventory can be hoarded), and therefore it is cyclical.

But the commodity attribute itself doesn't generate cyclicality — it is merely an amplitude amplifier. Especially in DRAM, a prisoner's dilemma once arose: in a downturn, Samsung once expanded capacity to grab share, and whoever cut production first lost out, so nobody dared cut easily, and in the end everyone took brutal losses.

In reality, the main structural source of cyclicality is that the supply cycle is too long, making it easy to fall out of sync with the demand cycle. Building a fab takes 3 years and tens of billions of dollars in investment, and once the decision is made it's irreversible. Meanwhile demand growth has instability — every time a new paradigm of growth appears, such as cloud services, the mobile-internet smartphone, or pandemic online demand, there's an explosive surge; then two years later growth slows, supply exceeds demand, prices drop too hard, and it turns into a money-losing cycle.

Everything is cyclical, and HBM can't avoid this either. But as long as token demand remains exponential, structural exponential growth will weaken cyclicality — because demand is more predictable, and once prices fall, customers immediately want to increase HBM size (thereby increasing token throughput). Combined with HBM's slight customization requirement that makes everything long-term contracts, cyclicality is transformed into growth-cyclicality — and this round of the cycle will be especially long.

Cyclicality: earn a lot in the up-cycle, lose a lot in the down-cycle.
Growth-cyclicality: earn a lot in the up-cycle, earn a little in the down-cycle.

In addition, on these three conditions for escaping traditional cyclicality, HBM/DRAM has one more important advantage:

4. Because DRAM density scaling grows slower and slower, and because HBM upgrades increase the DRAM stacking multiple, the difficulty of supply-side capacity expansion keeps rising.

Around the year 2000, DRAM bit density per wafer grew roughly 45% per year — meaning that even without expanding wafer count, supply-side DRAM bits could still grow 45% per year.

Ten years ago, annual DRAM bit-density growth fell to 20%, and now it has fallen to 9%. In the past, DRAM expansion could achieve a 20–30% annual bit-volume increase without even building much new plant; now, expanding DRAM relies more on wafer-count growth — that is, on building new plant and clean rooms.

Another difficulty in rapidly expanding HBM: HBM3E needs roughly 3× the DRAM wafers, and HBM4, due to increased stacking density, needs roughly 4× the DRAM wafers. This is equivalent to HBM bits becoming ever harder to manufacture relative to DRAM bits — fewer and fewer HBM bits made per unit of DRAM wafers, which is effectively deflationary.

-----------------------------------

Will HBM eventually revert from growth-cyclicality back to traditional cyclicality? The most important factor is: in the AI inference era, will this GPU architectural evolution path that depends on HBM's exponential growth stop? When will it stop?

token throughput = HBM size × HBM bandwidth. In this first principle of HBM's exponential growth, the reason HBM size grows is precisely the growth of KV cache. The properties of KV cache and the properties of attention also fit HBM extremely well — so well that they put HBM ahead of other technological paths, able to maximize utilization in the KV cache and attention phases.

In other words, if KV cache architecturally ceased to exist, then the logic of HBM size's exponential growth would also be challenged.

So the essence of this question is really: will this round's attention mechanism — represented by the Transformer — and the KV cache mechanism derived from it, disappear? After the tide goes out, will they be replaced?

From the patterns of history: in every AI model-architecture revolution, what truly gets preserved are the primitive operations that possess some kind of mathematical universality.

For example: FFN (feed-forward networks — the many MLP layers in a model) is a product of the 2012 deep-learning era, but it has survived all the way into today's large language models, and still occupies a considerable fraction of model parameters. Why did it survive? Because this too is a kind of universal approximation theorem: any sufficiently wide MLP can approximate any continuous function.

Attention is most likely also a primitive that will be preserved. Because what it solves is an equally fundamental problem: dynamic routing between any two positions in a sequence, letting any two positions in a sequence establish connections on demand. Once this capability is verified as effective, it's very hard to discard.

So even if future architectures evolve from pure Transformers toward hybrid architectures, or toward world models, the attention layer will still exist, KV cache (or its equivalent after latent compression) will still be needed, and HBM will still be one of the cores of inference. This GPU KV-cache architectural evolution path that depends on HBM's exponential growth will not stop.

-----------------------------------

So what about DRAM? Is there any possibility it escapes traditional cyclicality in the future?

There's a degree of market consensus that HBM escapes cyclicality, but on DRAM escaping cyclicality, the market currently has basically no consensus.

Returning again to that framework: of the three conditions for escaping traditional cyclicality, DRAM has no customization, so we can only look at the speed of technological iteration — and most critically, at whether there is structural exponential growth. The answer is yes.

Within the AI token factory concept, the structural exponential growth is indeed mainly HBM. But things changed after late 2025: as agentic CPU began to unleash its potential, the portion of DRAM demand attached to the CPU is becoming a new source of structural exponential growth for DRAM.

-----------------------------------

The growth logic here splits into two layers: the first layer is the rapid growth of server CPU TAM; the second layer is the rapid growth of DRAM usage per CPU core driven by agentic flow.

The four logics behind rapid server CPU TAM growth were written about in detail in April's CPU special. In brief:

1. In AI      accelerator clusters, the CPU-to-GPU ratio is shifting from the      traditional 1:4 to 1:2, and possibly heading toward 1:1.

1. In      agentic flow, the latency share handled by the CPU is very high — 50–90% —      becoming a major bottleneck that requires synchronized expansion.

1. AI      coding massively boosts SDE efficiency, code volume grows by orders of      magnitude, software API calls grow exponentially, and this directly      translates into an exponential rise in this portion of CPU hours.

1. Sandboxes,      to ensure data security and isolation — e.g., an Analytical Agent must      replicate large amounts of database and user context for each task — cause      severe waste of memory (DRAM) and CPU cores, and this waste problem won't      be solved for five years or longer. Moreover, CPU hours are technically      very hard to deflate through optimization.

This is why, two quarters ago, AMD's earnings said CPU TAM would reach 60B by 2030; two months ago, AMD/ARM doubled the 2030 CPU TAM forecast to 120B; one month ago, NVIDIA again doubled the 2030 CPU TAM forecast to 200B.

And last week, Bernstein again raised its 2030 CPU TAM guidance to 223B. In my view, CPU TAM being revised up to 400B in the future is not much in doubt — the only suspense is when the various giants will announce the upward revision of this guidance.

Now the second layer: why does DRAM usage per server CPU core grow rapidly in the agentic era?

1. An agent is a stateful, long-running process, not a stateless      request-response.

Traditional web/SaaS is stateless: a request comes in, memory is allocated, and once processing is done the memory is immediately reclaimed. But an agent task can run from one minute to one hour, and throughout this entire span, its message history, system prompt, working memory, long-term memory, and tool-result buffers all reside permanently in DRAM. Like CPU hours, each task's memory footprint is technically very hard to compress, because of the stateful and sandbox-isolation requirements (each task replicates the database and context).

2. The      context window is growing exponentially longer, and each session's working      set swells accordingly — concurrency × per-session memory footprint, a      multiplicative amplifier.

The context window goes from 32K → 256K → 1M, and will keep growing in the future. The resident messages of each active session grow linearly with context length.

Now multiply the two layers together.

The first layer, the TAM of CPU servers, looking toward 2030–2031, is on the order of 5–7× (60B → 120B → 200B → 223B, and I think it'll reach 400B).

The second layer, the DRAM ratio per CPU, is roughly 3–4× (4–8GB → 16–32 GB/core), but most of this growth may be a one-time dividend.

Multiply the two independent variables, and the server-side DRAM demand grows by orders of magnitude.

In 2030, even at a conservative 300B CPU TAM, with a CPU core at $50, and conservatively 16GB/core in the agent era, the incremental volume works out to at least 96EB — whereas this year's total DRAM output is only 47EB, and next year barely 60EB. This is a staggering increment.

Although this DRAM exponential growth driven by agentic CPU is, in the second layer, largely a one-time dividend, it will last for a very, very long time, because the size of this shortage gap is simply too large.

------------

Back to the framework at the start of the article. Of the three conditions for escaping traditional cyclicality, the first — DRAM customization — can basically be ignored.

But the second — a structural, exponential, and very-hard-to-reverse demand source — holds. Commodity DRAM now also has partial qualification to escape cyclicality. Not as thoroughly as HBM (two and a half), but it's already a substantive change.

The third, the speed of technological iteration: DRAM's cadence is now different from before, too.

Because in the past, DRAM's technological-iteration speed was heavily dependent on consumer electronics, and DDR's progress was of little use to performance. But in the foreseeable future, carbon-based consumer (traditional) DRAM will be far smaller than silicon-based consumer (CPU server) DRAM usage.

In the past, the marginal utility of DRAM speed upgrades was very low, but now — because CPU servers' demand for memory has grown, and because on-device AI's demands on DDR speed have grown too (e.g., Apple making LPDDR faster and faster to run local large models) — the marginal utility of speed upgrades has risen quite a bit. So the iteration demand for DDR6 and LPDDR6 speed has increased far more than before. This can be seen in the chart too: the iteration time for LPDDR6/DDR6 has shortened, and the speed slope has begun to tilt upward again.

In the past, when a new generation of DDR/LPDDR technology came out, everyone's reaction was lukewarm — they'd wait for prices to fall before adopting. But now when LPDDR6 comes out, everyone is scrambling to adopt it as early as possible, because the performance improvement that the speed boost brings is within easy reach.

In addition, DDR's supply gets taxed once more by HBM. HBM's annual capacity expansion is too fast, so every year a batch of wafers that could have made commodity DDR gets pulled away to make HBM — and HBM's conversion ratio is extremely low: HBM3E needs about 3 DDR wafers' worth of capacity to make an equivalent amount of bits, and HBM4 needs 4. So roughly 3% to 5% of annual DDR bit growth gets eaten directly by this HBM bit tax.

So although DRAM bit volume can grow roughly 24% per year in the future (14% from wafer growth, 9% from per-wafer DRAM density growth), after accounting for the HBM bit tax, the traditional, non-HBM commodity DDR only sees roughly 20% annual bit growth (about 10% wafer growth × about 9% node density improvement).

-----------------------------------

How big is the impact of China's CXMT expansion? If it expands recklessly without honor, will it drag this market back into the cyclical mire?

CXMT's expansion pace these past few years has been quite fast: 200,000 wafers per month in 2025, and in 2026 the Beijing fab plus new production lines can contribute up to 320,000–350,000.

For the Shanghai plant under construction, Phase 1 and Phase 2: Phase 1 is expected to add 100,000 wafers/month of capacity by 2027, and Phase 2 another 100,000 wafers/month by 2028. That means 420,000 wafers/month in 2027, and 500,000 wafers/month in 2028.

But note: CXMT's DRAM bit density is only about half that of the Big Three, so CXMT's 500,000 wafers/month produces only half the DRAM bit volume of the others. When computing wafers per month here, we count it as half-equivalent.

After applying this discount, CXMT's impact on the entire DRAM industry is much smaller. From end-2025 to end-2028, CXMT's impact on DRAM bit-capacity CAGR is only about 1.5%, taking the whole industry's DRAM capacity CAGR from roughly 12.7% to 14.2%.

DRAM monthly capacity (kwspm) 2025E → 2028E
Samsung                    685K → 920K 10.3%
SK Hynix                     519K → 725K 11.8%
Micron                          340K → 560K 18.1%
Other ex-China           150K → 218K 13.3%
China (density-halved) 117K → 274K 32.8%
—————————————————
Total incl. China 1811K → 2697K 14.2%
Total excl. China 1694K → 2423K 12.7%

Even if CXMT can maintain its expansion pace in the future, by 2030 its impact on the whole industry's equivalent-capacity annual DRAM bit-volume growth CAGR will be under 3% — taking it from 20% CAGR to 23% CAGR, nothing more.

In addition, CXMT is limited by lithography machines, and DDR6 may not be easy to produce.

06/25: Zephyr's comment: "I disagree on CXMT points (they are quite active in 3D DRAM, and we may see results in 2028, capacity will also be greater than 500k WPM)"

3D DRAM could be a potential game changer for CXMT, indeed

--------------------------------

Even in a growth-cycle, why will this round of DRAM's super-cycle last a very long time — at least five years with no end in sight?

The first reason is the structural exponential DRAM demand growth brought by the huge growth on the CPU-server demand side just discussed. Combining this with the DRAM supply side's roughly stable 20% annual bit-volume CAGR, you can very clearly see why DRAM's gap will grow larger and larger over the coming years:

Non-HBM traditional DRAM supply grows roughly 20% per year, while on the demand side: at 60B CPU TAM in 2026, with each CPU consuming an average of 8GB/core of DRAM, at $30–35 per core, demand is 16EB. In 2030, at 400B CPU TAM, each CPU consuming an average of 16GB/core, at $80 per core (CPU prices more than doubling), demand is 80EB — a CAGR of roughly 50% for this slice of DRAM, far exceeding current estimates.

Unlike HBM, which is directly tied to token throughput and thus directly tied to the GPU's money-making efficiency, DRAM shortfall mainly affects speed for agent flow. For example, compared with 16GB/core, 8GB/core might slow some workloads by 30%, and some low-value tasks can tolerate waiting. The motive for structural exponential growth is strong, but the demand isn't as rigid as for GPUs.

SemiAnalysis says this year's DRAM gap is a single-digit percentage, and next year it's over 10%. From the perspective of DRAM structural demand driven by the surge in agent-CPU count, this gap will keep widening every year, with no chance of shrinking before 2030.

 

-----------------------------------

Another logic for DRAM's prolonged strength is that once DRAM prices rise, the demand eliminated by the price increase isn't truly gone — it's merely delayed. There are too many demand reservoirs.

By "reservoir" I mean that "latent demand that gets released the instant memory prices fall." Their existence means that even if supply catches up for a phase, prices are hard to crash, because there's always new demand surging out of the reservoir to take up the slack:

Memory-for-compute/speed is one reservoir:
There's a large amount of demand that would normally rely on extra memory to optimize speed and compute, suppressed when memory is too expensive, released the moment memory prices fall. For example, NVIDIA's CPX prefill acceleration was originally designed to use extra low-cost GDDR7 to build a dedicated prefill accelerator — but LPDDR/GDDR all got too expensive, pricier even than pre-hike HBM, so this scheme's ROI no longer made sense. But once ordinary memory prices fall, optimization schemes like CPX will come back.

Low-value tasks are one reservoir: when memory price hikes keep token prices stubbornly high, high-value tasks are prioritized and low-value tasks are deferred; once memory prices fall, this deferred demand returns.

On-device AI is one reservoir: AI PC memory configurations may climb all the way from 24GB to 128GB. Apple has already explicitly required that the latest full-spec on-device AI upgrade from 8GB to 12GB of memory.

Regular consumer electronics, agent PCs, low-end phones — all the demand reduced by memory price hikes is a reservoir.

So many reservoirs stacked together form an extremely thick demand buffer. This is why this round of DDR's structural growth will be far more resilient than the market imagines.

-----------------------------------

Another reason DRAM prices are hard to drop sharply is that HBM and DRAM capacity can be converted into each other, so the entire DRAM complex re-rates together.

In the up-cycle, DRAM's margins far exceed HBM's, and HBM's price hikes even come to be driven by DRAM. The price of HBM4 newly contracted this year is simply the current DRAM price × 4 — that is, HBM4's price corresponds to the normal stacking multiple.

Once DRAM prices fall and gross margins decline, because of the transparency of HBM's long-term contracts, margins are guaranteed — so HBM will indirectly pull away even more DRAM capacity, and HBM's price decline will also give GPU makers more motive to upgrade HBM size as much as possible, which in turn indirectly secures DRAM's price floor.

The structural exponential demand growth for DRAM is there, density scaling is slowing and the difficulty of capacity expansion is rising, makers' expansion plans are all cautious, and CXMT's impact over these past few years has been limited — add to this the enormous demand reservoir, and these four reasons mean that for the foreseeable five years or longer, it will be very hard for DRAM to enter a cyclical trough.

-----------------------------------

Is there hope for NAND SSD to escape traditional cyclicality?

 

NAND's structural growth momentum isn't as strong as DDR's. This year's shortage is mainly because the major players have maintained good production discipline and haven't expanded capacity on a large scale; the annual capacity increase comes mainly from technological improvement: increasing the number of NAND stacking layers.

The first structural growth comes from AI, mainly from KV cache offloading — offloading the warm/cold KV cache that overflows from HBM onto NAND SSD.

But the magical thing is, this growth in KV cache offloading hasn't even happened at scale yet, and SSD is already in shorter supply than DRAM, with prices rising even more than DRAM. Once Rubin CMX ramps up next year, combined with large-scale application of KV cache offloading, SSD shortages will also grow because of this structural growth.

The second — another structural increment with promising prospects that I mentioned in last year's annual summary, from AI video — has already shown signs of breaking out this year.

Seedance's volume is growing at a rate of 10× to 40× per year. It's currently still stuck in a phase of insufficient compute due to a GPU shortage, with demand suppressed by compute and not fully released. But once the GPU-shortage phase passes, AI video's structural demand growth for NAND storage will continue for quite a long time.

The third structural growth also comes from the exponential growth in sandbox usage driven by agent flow. Sandboxes, to ensure data security and isolation — e.g., an Analytical Agent must replicate large amounts of database and user context for each task, causing severe waste of memory (DRAM) and CPU cores — will likewise bring a large amount of SSD waste (demand).

The fourth structural growth, which may come into play after 2030, comes from the HBF path needing SSD. In quite a few investment-bank analyses it's held in high hopes, but this technological path is still somewhat distant. Its main role can only be to store the weights of large models — write the weights once and then read-only — and it must be packaged together with the GPU/HBM (48TBps/96TBps), otherwise relying on PCIe7/8 is far too slow to be usable at all. We can only say the future holds promise; the next piece, AI Semiconductor Endgame: 2026 (III), will have a more detailed analysis.

In sum, NAND SSD's structural growth isn't as strong as HBM's, but it wins on being cheap — its price will be only $0.8/GB by 2027, one-fortieth of DRAM in the same period. So it also has a do-it-all quality within the multi-tier cache, with extremely broad sources of structural growth.

That is to say, there's no scenario where DRAM/HBM alone enjoys a price boom while SSD doesn't rise, because if that happened, everyone would find ways to use SSD to carry part of DRAM/HBM's functions, achieving similar effects at lower cost.

The structural exponential demand growth is there — has NAND SSD escaped the cycle? That depends on NAND SSD makers' production discipline. The only one that might not abide by production discipline is YMTC. After all, this is a prisoner's dilemma: once one player expands recklessly without honor, the difficulty of expanding capacity for the whole NAND industry is much simpler than for DRAM.
