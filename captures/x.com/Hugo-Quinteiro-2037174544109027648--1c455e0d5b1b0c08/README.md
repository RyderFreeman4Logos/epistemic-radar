# Monero, RandomX v2 e Bitmain X5/X9: the new battle has begun!

Source: https://x.com/hugo_quinteiro/status/2037174544109027648?s=12
Author: @Hugo_Quinteiro

---

Co-author: @coffnix 

When Monero adopted RandomX, the goal was clear: to favor general-purpose CPUs and make mining less comfortable for specialized hardware. Moneropedia itself describes the algorithm’s purpose as CPU optimization, using random code execution and memory-intensive techniques to discourage ASICs and preserve greater decentralization in mining.

But profitable markets attract adaptation. And adaptation, sooner or later, becomes specialization.

Bitmain already markets the Antminer X5 for RandomX/XMR, with a public specification of 212 KH/s at 1350 W. In January 2026, the company also announced the X9, presented as a machine aimed at Monero using the RandomX algorithm.

The interesting point is that these machines are not “ASICs” in the classical sense of a rigid pipeline like SHA-256 miners. In the teardown, we see a Sophion SG2042R chip at the center of the board and DDR4-3200 SODIMM modules around it. The public SG2042 is a 64-core RISC-V SoC running at 2 GHz, with 64 MB of system/L3 cache and four DDR4-3200 memory controllers. In other words, the advantage here appears to come less from fixed-function logic and more from a platform built around many cores, large cache, and sufficient memory, packaged specifically to exploit the behavior of RandomX v1. This looks much more like a multi-RISC-V board than a conventional fixed-function ASIC.

That is precisely why RandomX v2 deserves attention.

The RandomX v2.0 release, published on March 25, 2026, explicitly introduces the “RandomX v2 algorithm” and also adds RISC-V support with vectors and hardware AES directly in the codebase. That is an important detail: v2 does not ignore the existence of RISC-V hardware; it starts from the premise that this ecosystem now matters.

The core changes in v2 appear to target exactly the areas where hardware specialized for v1 could accumulate an advantage. The official proposal increases the program size from 256 to 384 instructions, reduces the effective frequency of CFROUND rounding-mode changes by roughly 16x, replaces the mixing between F and E registers from a simple XOR to a sequence of AES operations, and expands dataset prefetching from 1 to 2 iterations ahead.

This part is crucial.

In RandomX v1, the algorithm already used AES in important parts of the flow, including pseudorandom generation and scratchpad fingerprinting. But in v2, AES stops being merely a peripheral component and moves deeper into the VM’s internal dynamics. At the same time, CFROUND, which in v1 imposed a meaningful cost on modern x86 CPUs, is deliberately slowed down. The v2 design document states explicitly that this v1 behavior could cost up to 10% of hashrate on Ryzen and create an “easy advantage” for multi-RISC-V platforms or specially designed CPUs.

That is the heart of the issue: v2 does not look like an attempt to destroy every form of specialization. It looks more like an attempt to remove from v1 a few unintended gifts that had been handed to hardware tuned too closely to that specific profile.

Does that mean the X5 and X9 will necessarily perform worse? No.

But it does mean that the mining software has changed the battlefield.

There is a strong argument that part of the Bitmain X-series advantage came from a very efficient fit between many RISC-V cores, abundant cache, dedicated DDR4, and the behavior of RandomX v1. If that is true, then RandomX v2 is likely to reduce part of that specific optimization. Not because the hardware stops working, but because the map it was designed for has changed.

On the other hand, there is an equally relevant counterargument: release 2.0 not only acknowledges RISC-V, but also adds support for vector and hardware AES on that architecture. That opens the door to another possibility: firmware, microcode, JIT compilation, and implementation tuning may recover part of the lost advantage.

That is where the anti-specialized-hardware war may escalate.

On one side, the protocol increases the amount of internal work per hash and changes the very areas that favored hardware closely tuned to v1. On the other, the manufacturer may respond with new optimizations: better AES utilization, better internal scheduling, better use of vectors, better thread distribution, and perhaps fine-grained adjustments in the memory subsystem.

Politically and economically, this conflict is more interesting than it may first appear.

If the code hardens too aggressively and begins to require frequent changes to keep its distance from specialized hardware, that creates a cost for the entire network: miners, pools, software maintainers, auditing, and social coordination. If the protocol hardens too little, the economic incentive for specialization begins to grow again. The question is no longer simply “multi-RISC-V board or single-processor board,” but rather what degree of specialization the community is willing to tolerate before reacting again.

Today, the most prudent reading is this:

The X5 was launched with strong public numbers for RandomX v1. The X9 was introduced as the continuation of that thesis. RandomX v2 was released with changes that appear to reduce some of the easier advantages embedded in v1 while increasing the algorithm’s real work density. But the same release also strengthens the RISC-V implementation path, which suggests that the next round may not be a simple defeat for specialized hardware, but rather a new cycle of adaptation.

Our hypothesis is this:

v2 is unlikely to turn the X5 and X9 into scrap.

The more plausible scenario is different: a reduction in relative advantage in the short term, followed by attempts to compensate through firmware and optimization in the medium term.

In other words, Monero’s anti-specialized-hardware struggle may be entering a more mature phase.

It is no longer just “CPU versus multi-RISC-V hardware.”

It is software versus incremental specialization.

And, as always happens in markets with strong incentives, each side learns from the other’s previous move.

If RandomX v2 truly enters broad production use, the central question will not be only “how much do the X5 and X9 lose?”

The more important question will be: how much of that loss can Bitmain recover without changing the hardware?

Because if it can recover too much, the next response may not come from firmware.

It may come from Monero’s software again.

After all, the cypherpunk struggle has always been about cryptography, code, and multiple vectors of attack.

Refereces

Monero Project. RandomX [Internet]. Moneropedia. [cited 2026 Mar 26]. Available from: https://www.getmonero.org/resources/moneropedia/randomx.html

1- Tevador. RandomX design [Internet]. GitHub. [cited 2026 Mar 26]. Available from: https://github.com/tevador/RandomX/blob/master/doc/design.md

2- Tevador. RandomX specifications [Internet]. GitHub. [cited 2026 Mar 26]. Available from: https://github.com/tevador/RandomX/blob/master/doc/specs.md

3- SChernykh. RandomX v2.0 [Internet]. GitHub Releases. 2026 Mar 25 [cited 2026 Mar 26]. Available from: https://github.com/tevador/RandomX/releases/tag/v2.0

4- BITMAIN. Antminer X5 product page [Internet]. BITMAIN Shop. [cited 2026 Mar 26]. Available from: https://shop.bitmain.com/product/detail?pid=00020230904213001024q8nRq8Q9067D

5- BITMAIN. BITMAIN launches ANTMINER X9 [Internet]. BITMAIN News. 2026 Jan 1 [cited 2026 Mar 26]. Available from: https://www.bitmain.com/news-detail/bitmain-launches-antminer-x9-430

6- Milk-V. SOPHON SG2042 processor documentation [Internet]. Milk-V Documentation. [cited 2026 Mar 26]. Available from: https://milkv.io/docs/pioneer/getting-started/processor

7- Brown N, Jamieson M. Performance characterisation of the 64-core SG2042 RISC-V CPU for HPC [Internet]. arXiv. 2024 [cited 2026 Mar 26]. Available from: https://arxiv.org/abs/2406.12394

