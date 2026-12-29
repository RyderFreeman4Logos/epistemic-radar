# Summary

六家中国AI实验室模型在出口管制的NVIDIA Blackwell硬件上启动：腾讯Hy4-flash与阿里Qwen4-35B-A3B匹配152 SM的GB200/GB300布局；阿里日志90个GPU标识符中48个旁注乌兰察布40个、上海8个；profiler PCI字段显示L20与B300矛盾；估计大陆可用约126,000张Blackwell GPU，其中27,000至40,000张在大陆。

Source: https://unemploymentlabs.com/checkpoint-forensics-2


---

# Checkpoint Forensics 2: Mainland Blackwell Clusters, Disguised B300s, and Six Chinese AI Labs

## Executive Summary

**Our forensic analysis finds the fingerprint of NVIDIA’s export-controlled Blackwell GPUs in new models from Tencent and Alibaba, bringing the number of Chinese AI labs we have identified to six, and Alibaba’s public performance logs tie 48 Blackwell GPUs to machines named for Ulanqab and Shanghai.** In November we [reported](/checkpoint-forensics) that models from DeepSeek, Moonshot AI, MiniMax and Ant Group carry the numerical pattern left by Blackwell GPUs. Tencent’s Hy4-flash and Alibaba’s Qwen4-35B-A3B now show the same pattern, while earlier models from both companies read as NVIDIA’s older Hopper generation. Among 90 GPU identifiers in Alibaba’s performance logs, 48 appear beside machine names that point to Ulanqab, in Inner Mongolia, or Shanghai. In all, we recovered 121 distinct Blackwell GPU identifiers from public records.

The evidence comes from public sources: published model weights, logs and profiler files posted to GitHub, and filings on the Beijing Stock Exchange. It shows which hardware created the models’ starting weights and what Alibaba’s machines call themselves. It does not establish where any chip physically sits, how the chips were obtained, or who chose the names they report. Using those findings, we estimate that Chinese operators can use about 126,000 datacenter Blackwell GPUs worldwide, of which our model places 27,000 to 40,000 on the mainland. That estimate rests on assumptions the records cannot confirm.

![Map of China. Filled red markers at Ulanqab (40 B300 IDs) and Shanghai (8 B300 IDs) show regions taken from Alibaba worker names. Hollow blue markers at Harbin, Beijing, Nanjing and Chengdu show institutions linked to other Blackwell logs.](/checkpoint-forensics-2/img/post1_map_v3.png)


![Map of China. Filled red markers at Ulanqab (40 B300 IDs) and Shanghai (8 B300 IDs) show regions taken from Alibaba worker names. Hollow blue markers at Harbin, Beijing, Nanjing and Chengdu show institutions linked to other Blackwell logs.](/checkpoint-forensics-2/img/post1_map_v3.png)

[Link ↗](#figure-1)

## Main Findings

**Tencent and Alibaba bring the number of labs to six.**Tencent’s Hy4-flash and Alibaba’s Qwen4-35B-A3B match the layout of NVIDIA’s GB200 or GB300, which have 152 streaming multiprocessors (SMs) (**Table 1**). In Hy4-flash, 119 entire rows of the token embedding table match bit for bit. In Qwen4, the 152-SM layout leads in three groups of weights that played no part in choosing it (**Table 2**). Their predecessors, Hy4-preview and Qwen3.8, read as Hopper.**DeepSeek’s newest model retains a different trace.**In November we found no fingerprint in DeepSeek-V4.1-Flash. We have now reproduced 2,105,600 selected values from its two embedding tables exactly by emulating NVIDIA’s random-number arithmetic on a CPU (**Figure 2**). This identifies NVIDIA’s arithmetic, not a chip generation, and we exclude V4.1-Flash from every Blackwell count.**Alibaba’s performance logs name two regions.**Of 90 distinct GPU identifiers in Alibaba’s kernel performance logs, 40 appear beside worker names containing`wlcb`

, the abbreviation Alibaba Cloud uses for Ulanqab, and eight beside names containing`sh`

, for Shanghai (**Figure 1**,**Table 3**). The names point to regions; they are not a site inspection.**Alibaba’s profiler files report two conflicting chip identifiers.**In 201 distinct profiler files, one field reports the PCI device ID of NVIDIA’s China-market L20 while another reports the ID of a B300 (**Figure 3**,**Table 4**). All 38 cards in a separate set of Alibaba selection logs report the name “NVIDIA L20D,” and four of those names are padded with spaces to the exact length of “NVIDIA B300 SXM6 AC.”**Chinese operators posted Blackwell logs within weeks of the first U.S. deployment.**Logs from eight B300s on an Alibaba Cloud Linux kernel appeared 36 days after Microsoft Azure announced its GB300 cluster for OpenAI, and a 128-GPU B300 test followed at 147 days (**Figure 4**). These early records give no location.**Every networking record we found from eight Chinese operators points to NVIDIA’s Mellanox line.**The configurations Huawei lists for its Atlas 950 and 960 SuperPoDs also include NVIDIA ConnectX-7 and BlueField-3 cards (**Figure 5**).**Fifteen of 86 watched repositories returned errors, and one proposal would remove the fingerprint.**On December 11, 15 of the 86 GitHub repositories we were tracking returned HTTP 404; we have published twelve archives of watched and related repositories. Baidu’s HALOps added and then reverted 17,295 lines of Blackwell kernels within 209 minutes, and a pull request to NVIDIA’s cuDNN frontend that cites our November report proposes an initializer that leaves no SM-count trace (**Figures 6 and 7**).**The fingerprinted training alone implies tens of thousands of Blackwell GPUs.**Training the fingerprinted cases once would take a median of about 19,500 GPUs if each lab used its own hardware, or about 10,500 if the labs shared pools. Adding the rest of the fleets Chinese operators can reach gives a median of about 126,000, with 27,000 to 40,000 on the mainland (**Table 5**,**Figure 8**). Exchange filings put mainland installed costs at about $109,000 per B200 or B300 and $141,000 per GB200 or GB300 (**Figure 9**).

## Our investigation

### Tencent and Alibaba

We used the method described in the [November report](/checkpoint-forensics#investigation). On the PyTorch CUDA path we studied, each SM contributes 2,048 threads to the generator that fills a model’s starting weights, so the number of SMs sets the spacing of the random values: 303,104 positions apart on a 148-SM chip (B200 or B300) and 311,296 on a 152-SM chip (GB200 or GB300). The same seed on a different chip puts the same numbers in different places.

**Table 1. Hardware fingerprints in Tencent and Alibaba models, and the four labs reported in November** [Link ↗](#table-1)

| Lab | Model | Released | Chip the model was started on |
|---|---|---|---|
| Tencent | Hy4-preview | Aug 2026 | NVIDIA Hopper |
| Hy4-flash | Nov 2026 | • NVIDIA Blackwell GB200/GB300 | |
| Alibaba | Qwen3.8 | Aug 2026 | NVIDIA Hopper |
| Qwen4-35B-A3B | Dec 2026 | • NVIDIA Blackwell GB200/GB300 | |
| DeepSeek | DeepSeek-V4-Flash, V4-Pro | Apr 2026 | • NVIDIA Blackwell |
| Moonshot AI | Kimi K3, K3.1-Pro | Jul 2026 | • NVIDIA Blackwell GB200/GB300 |
| MiniMax | MiniMax-M3 | Jun 2026 | • NVIDIA Blackwell B200/B300 |
| Ant Group | Ling-3.1-flash | Oct 2026 | • NVIDIA Blackwell GB200/GB300 |

*• Requires a U.S. license for export to China; none have been reported.*

*The last four rows were reported in November; see Table 1 of that report for each lab’s earlier models. Kimi K3.1-Pro was released in November 2026. The Hopper readings for Hy4-preview and Qwen3.8 are from the November report and cannot distinguish an H800 from an H100 SXM or H200.*

[Tencent’s Hy4-flash](https://huggingface.co/tencent/Hy4-flash) preserves its starting values almost intact. We regenerated the last 512 rows of its token embedding table with seed 3952 on the 152-SM layout. **119 entire rows, of 3,072 values each, matched bit for bit**, and 510 of the 512 rows exceeded a cosine similarity of 0.99. Across all 512 rows the cosine similarity was 0.999757; with seed 3951 it was 0.000264.

Training changed the output layer of [Alibaba’s Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) far more. We subtracted each column’s mean and measured the remaining correlation with the regenerated starting values; a small but consistent correlation means a trace of the starting values survived training. We chose the seed (3952), the offset (6980, the position in the random sequence where this layer’s values begin) and the layout using rows 1,024 to 5,120, then fixed them and tested three later groups of rows (**Table 2**). In each, the 152-SM layout gave the highest correlation of the 22 layouts we tested. On the last group, moving the offset forward by four reduced the correlation to 0.000150, and seed 3951 gave 0.000235. Among the NVIDIA layouts tested, 152 SMs fits the GB200 or GB300; the [specially configured AMD alternative](/checkpoint-forensics#limitations) described in November applies here as well.

**Table 2. Qwen4’s output weights. We chose the seed and offset using the first group of rows; the 152-SM layout gave the highest correlation in each of the other three groups** [Link ↗](#table-2)

| Output rows (end excluded) | Use | Correlation | Best of 22 layouts |
|---|---|---|---|
| 1,024 to 5,120 | Chose seed and offset | 0.055471 | 152 SMs |
| 16,384 to 32,768 | Test | 0.011335 | 152 SMs |
| 65,536 to 81,920 | Test | 0.003080 | 152 SMs |
| 131,072 to 147,456 | Test | 0.002359 | 152 SMs |

We also found Blackwell layouts in a smaller part of other Alibaba models: the connector that passes a vision model’s output to the language model, in Qwen3.8-Flash-Next and eight Qwen3.5 models. These matches cover only the connector. In Qwen3.5-35B-A3B, the language model’s output layer reads as Hopper while its connector reads as B200 or B300, so the two parts were started on different hardware.

### DeepSeek-V4.1-Flash

The November method found nothing in [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/314113f8a7dadb388215396ba5fbee2c610a04d6) because its starting values were generated in a single linear sequence, in which each value depends only on its position. The number of SMs leaves no spacing to detect. The arithmetic that turns those random numbers into starting values does leave a trace. NVIDIA’s `curand_normal4`

computes logarithms, sines and cosines in a particular way, and when a value lands close to a rounding boundary, small differences in that arithmetic change the last bit stored.

We emulated NVIDIA’s arithmetic on a CPU, including the special-function unit through the [SFU-Sim library](https://github.com/hzX40000000/SFU-Sim/tree/42926e7c95e210e21b2a5a624368d60b24cbabfa), with DeepSeek’s seeds 953049583 and 413393092. We selected rows whose first half agreed on at least 99 percent of values with a separate double-precision calculation, then compared every selected value. **The emulation reproduced all 2,105,600 selected 16-bit values exactly**: 389 rows of 5,120 values and 445 rows of 256 values across the two embedding tables (**Figure 2**). The second halves of those rows, 1,052,800 values that played no part in selecting them, are included in the total. These are rows we had examined before, so this is a retrospective check.

![Chart titled DeepSeek-V4.1-Flash: whose math? Across 2,105,600 selected BF16 weights, standard double precision misses 469 values, fast math misses 114 and an emulation of NVIDIA cuRAND arithmetic misses none.](/checkpoint-forensics-2/img/post5_deepseek_v3.png)


![Chart titled DeepSeek-V4.1-Flash: whose math? Across 2,105,600 selected BF16 weights, standard double precision misses 469 values, fast math misses 114 and an emulation of NVIDIA cuRAND arithmetic misses none.](/checkpoint-forensics-2/img/post5_deepseek_v3.png)

[Link ↗](#figure-2)

The emulation produces identical values for NVIDIA’s Ampere (`sm_80`

) and Blackwell (`sm_100`

, `sm_120`

) targets, so the result identifies NVIDIA’s arithmetic, not a chip generation. We have not repeated it on a physical GPU, and another implementation of the same arithmetic would produce the same values. We exclude V4.1-Flash from every Blackwell count in this report.

### Regional names in Alibaba’s performance logs

Alibaba’s kernel performance tests, preserved in our [KernelSchema archive](https://github.com/macrogrants/bcacdwk-KernelSchema/tree/3b565254559df049f7906d122c69bfc2721f1d14), record a worker name on the line before each GPU identifier (UUID). The archive holds 90 distinct Alibaba-linked Blackwell UUIDs. Across 133 observations, 48 of them appear beside a regional worker name, as 48 distinct pairs of UUID and worker, and each of the 48 appears in only one region (**Table 3**). The other 42 carry no regional tag. Alibaba Cloud’s [region list](https://www.alibabacloud.com/help/en/ecs/user-guide/regions-and-zones) uses `wulanchabu`

for Ulanqab and `shanghai`

for Shanghai, which is why we read `wlcb`

and `sh`

as those cities (**Figure 1**). Andrew Gritsevskiy at [Promontory Labs](https://promontorylabs.com/blog/chips-1/) first flagged the B300 clues in these files.

**Table 3. Worker names beside Alibaba-linked GPU identifiers** [Link ↗](#table-3)

| Worker name contains | Region suggested | Distinct GPU UUIDs |
|---|---|---|
`asi-wlcb-` |
|

`asi-sh-`

[Shanghai](https://github.com/macrogrants/bcacdwk-KernelSchema/blob/3b565254559df049f7906d122c69bfc2721f1d14/kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_fp8/performance/SUMMARY.json#L31-L32)The profiler files discussed below contain no UUIDs, so they cannot be joined to a region directly. One GPU links them across runs. The first five kernel names and timings in [a profiler capture](https://github.com/macrogrants/bcacdwk-KernelSchema/blob/3b565254559df049f7906d122c69bfc2721f1d14/kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16/performance/ncu/0.csv) match [the profiling results](https://github.com/macrogrants/bcacdwk-KernelSchema/blob/3b565254559df049f7906d122c69bfc2721f1d14/kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16/performance/ncu/result.json#L737-L752) for the GPU whose UUID begins `153af237`

, and that UUID appears beside a [worker name containing wlcb](https://github.com/macrogrants/bcacdwk-KernelSchema/blob/3b565254559df049f7906d122c69bfc2721f1d14/kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_nvfp4/performance/ACCEPTANCE.json#L265-L270). We found no such link for any other UUID, and none for Shanghai.

The other 31 UUIDs in our ledger come from six further sources: course and research code from Peking University, the Harbin Institute of Technology and groups associated with the University of Chinese Academy of Sciences and the University of Electronic Science and Technology of China, a JD.com collaborator, and an openEuler report. At Peking University, students in a [high-performance computing seminar](https://github.com/lcpu-club/wmhpc-training-camp-x-lcpu-ai-infra-seminars/blob/main/assignment02/README.md) ([hpcgame.pku.edu.cn](https://hpcgame.pku.edu.cn/)) posted 12 B300 profiler captures, and four distinct B300 UUIDs appear in [separate experiment records](https://github.com/bianwoyali-design/c1-flashkda/tree/956856853531ac42c16de982631ade7bd431a81b/experiments). An affiliation does not locate the machines. The ledger also records nine B200 board serial numbers, listed in [Appendix 2](#appendix-2) with the Sand AI test machines.

### The “L20D” name

In 201 distinct Nsight Compute profiler files from Alibaba’s logs, the field `pciDeviceId`

reports the ID of NVIDIA’s China-market L20 (`0x26BA`

) while `pciExtDeviceId`

reports `0x3182`

, which [NVIDIA’s name table](https://github.com/NVIDIA/open-gpu-kernel-modules/blob/580.105.08/src/nvidia/generated/g_nv_name_released.h#L5480) lists as a B300 (**Table 4**). In [NVIDIA’s open driver](https://github.com/NVIDIA/open-gpu-kernel-modules/blob/580.105.08/src/nvidia/src/kernel/gpu/bus/kern_bus_ctrl.c#L202-L209), the second field is taken from the upper 16 bits of the first, so the two should agree. The same files report 148 SMs and compute capability 10.3; an L20 has compute capability 8.9. The subsystem code matches the L20 entry (`1957`

) rather than the listed B300 pairing (`20E6`

).

**Table 4. PCI fields in Alibaba’s profiler files** [Link ↗](#table-4)

| Profiler field | Decimal | Hex | Reads as |
|---|---|---|---|
| PCI device and vendor | 649728222 | `0x26BA10DE` | L20 (`26BA` ) |
| Extended PCI device | 12674 | `0x3182` | B300 |

A separate set of selection logs for driver 580.105.08 lists 38 Alibaba-linked cards, all reporting the name “NVIDIA L20D”: 34 as the plain name and four followed by eight spaces. Those spaces bring the name to 19 bytes, the length of “NVIDIA B300 SXM6 AC” (**Figure 3**). “L20D” does not appear in the name table of that driver version. The selection logs and the profiler files are different records, and neither shows who chose the name.

![Graphic comparing the 19-byte name NVIDIA L20D padded with eight spaces with NVIDIA B300 SXM6 AC, and the profiler fields pciDeviceId 0x26BA (L20) and pciExtDeviceId 0x3182 (B300).](/checkpoint-forensics-2/img/post7_disguise_v3.png)


![Graphic comparing the 19-byte name NVIDIA L20D padded with eight spaces with NVIDIA B300 SXM6 AC, and the profiler fields pciDeviceId 0x26BA (L20) and pciExtDeviceId 0x3182 (B300).](/checkpoint-forensics-2/img/post7_disguise_v3.png)

[Link ↗](#figure-3)

### When Chinese operators reported Blackwell systems

We measured from October 9, 2025, when Microsoft Azure [announced](https://blogs.nvidia.com/blog/microsoft-azure-worlds-first-gb300-nvl72-supercomputing-cluster-openai/) a cluster of more than 4,600 GB300s for OpenAI (**Figure 4**). On November 14, 36 days later, a developer posted logs from eight B300s running Ubuntu on an Alibaba Cloud Linux 3 kernel ([vllm#28707](https://github.com/vllm-project/vllm/issues/28707)); the kernel does not identify who operated the machines. In January 2026, at 103 days, the Shanghai cloud company DaoCloud reported four GB300s in two issues that may describe the same node ([vllm#32647](https://github.com/vllm-project/vllm/issues/32647), [#33074](https://github.com/vllm-project/vllm/issues/33074)). On March 5, at 147 days, an engineer affiliated with the Chinese network equipment maker Ruijie Networks reported a bug while benchmarking 16 servers with eight B300s each and 128 ConnectX-8 network cards ([NVIDIA/nccl#2035](https://github.com/NVIDIA/nccl/issues/2035)); the reporter later said the cluster had been reclaimed. None of these records gives a location.

![Timeline of B300 and GB300 reports after Azure’s announcement on October 9, 2025: eight B300s on an Alibaba Cloud Linux kernel after 36 days, four GB300s in a DaoCloud report after 103 days, 128 B300s in Ruijie’s 16-server test after 147 days, and 48 Alibaba-linked B300s with Ulanqab and Shanghai worker names after 386 days.](/checkpoint-forensics-2/img/post6_timeline_v3.png)


![Timeline of B300 and GB300 reports after Azure’s announcement on October 9, 2025: eight B300s on an Alibaba Cloud Linux kernel after 36 days, four GB300s in a DaoCloud report after 103 days, 128 B300s in Ruijie’s 16-server test after 147 days, and 48 Alibaba-linked B300s with Ulanqab and Shanghai worker names after 386 days.](/checkpoint-forensics-2/img/post6_timeline_v3.png)

[Link ↗](#figure-4)

The Alibaba records with regional worker names sit in a directory labeled October 30, 2026, 386 days after the Azure announcement. Each interval runs to the date a record was posted or labeled; the hardware could have been running earlier. The records also describe systems of different sizes and models.

### Networking

Training across many servers depends on network cards that move data directly between the memory of different machines, a technique called remote direct memory access (RDMA). In public records from eight Chinese AI operators, every networking reference we found is to NVIDIA’s Mellanox line: six show mlx5 driver interfaces ([Alibaba](https://github.com/sgl-project/sglang/issues/34522), [Baidu](https://github.com/sgl-project/sglang/issues/29731), [Tencent](https://github.com/liuhanzuo/Mixture-of-Memory), [Xiaohongshu](https://github.com/redai-studio/Relax), [Zhipu](https://github.com/THUDM/slime) and [Huawei Cloud](https://github.com/TokensService/tokens-worktable/commit/771c050f5968b8d96d63366987a55dd4e26fd5d0)), one the Mellanox OFED driver ([Sand AI](https://github.com/SandAI-org/MagiAttention/actions)) and one a ConnectX-8 card ([DeepSeek](https://github.com/deepseek-ai/DeepEP/issues/797)). None refers to a domestic network card (**Figure 5**). An interface name identifies a driver family, not the precise adapter.

![Table of NVIDIA Mellanox networking traces at eight Chinese operators: Alibaba, Baidu, DeepSeek, Sand AI, Tencent, Xiaohongshu, Zhipu and Huawei Cloud, with the ConnectX-7, BlueField-3 and Hi1822 options listed in Huawei’s Atlas 950 and 960 SuperPoD profiles.](/checkpoint-forensics-2/img/post4_mellanox_v3.png)


![Table of NVIDIA Mellanox networking traces at eight Chinese operators: Alibaba, Baidu, DeepSeek, Sand AI, Tencent, Xiaohongshu, Zhipu and Huawei Cloud, with the ConnectX-7, BlueField-3 and Hi1822 options listed in Huawei’s Atlas 950 and 960 SuperPoD profiles.](/checkpoint-forensics-2/img/post4_mellanox_v3.png)

[Link ↗](#figure-5)

Huawei’s [openUBMC/vpd](https://gitcode.com/openUBMC/vpd) repository holds the hardware descriptions its server management controllers use to recognize installed parts. The profiles for the [Atlas 950](https://raw.gitcode.com/openUBMC/vpd/raw/1a229d1a893d286bad99e6b3c75958b5afa9b316/vendor/Huawei/Server/Ascend/Atlas950_SuperPoD/profile.txt) and [Atlas 960](https://raw.gitcode.com/openUBMC/vpd/raw/1a229d1a893d286bad99e6b3c75958b5afa9b316/vendor/Huawei/Server/Ascend/Atlas960_SuperPoD/profile.txt) SuperPoDs, Huawei’s large Ascend systems, both list NVIDIA ConnectX-7 and [BlueField-3](https://raw.gitcode.com/openUBMC/vpd/raw/1a229d1a893d286bad99e6b3c75958b5afa9b316/vendor/Mellanox/BF-3/14140130_15b3a2dc_15b30044.sr) cards (`BD_0000000004`

, SKU `900-9D3B6-F2SV-PA0`

) alongside Huawei’s own Hi1822; only the Atlas 950 profile lists Huawei’s Hi1872. A profile shows that a system is built to accept a card, not how many systems carry one. Links are pinned to commit `1a229d1a`

.

### Repository changes

At 7:12 pm PST on December 11, 15 of the 86 GitHub repositories we were tracking returned HTTP 404. A 404 can follow a deletion, a rename or a change in access, and it does not give a reason. We have published twelve archives at [github.com/macrogrants](https://github.com/macrogrants/): nine dedicated mirrors of watched repositories that returned 404, two dedicated mirrors of repositories outside our watch list, and one collection of event records covering four repositories, two of which are among the 15. Event records preserve metadata, not source code. The archives are listed in [Appendix 1](#appendix-1).

In repositories that remained online, Baidu’s [PaddlePaddle/HALOps#55](https://github.com/PaddlePaddle/HALOps/pull/55) added 17,295 lines across 41 files on December 10, including SM100 and SM103 Blackwell kernels, benchmarks and documentation; [#57](https://github.com/PaddlePaddle/HALOps/pull/57) reverted the change 209 minutes later (**Figure 6**). Xiaohongshu’s Relax added Blackwell GPU names to its secret-scanning rules in [pull request 965](https://github.com/redai-studio/Relax/pull/965), and a [NumericBridge commit](https://github.com/FreedomIntelligence/NumericBridge/commit/cfe7a4ce3368078a53d40f583d58b4f0b2f578fd) checks pull request drafts for the string “H20Z.”

![Screenshot of the PaddlePaddle/HALOps pull request that reverted 17,295 lines of SM100 and SM103 kernels, benchmarks and documentation.](/checkpoint-forensics-2/img/post8_halops_revert.png)


![Screenshot of the PaddlePaddle/HALOps pull request that reverted 17,295 lines of SM100 and SM103 kernels, benchmarks and documentation.](/checkpoint-forensics-2/img/post8_halops_revert.png)

[Link ↗](#figure-6)

On December 11, a contributor cited our November report in [NVIDIA/cudnn-frontend#3423](https://github.com/NVIDIA/cudnn-frontend/pull/3423), which proposes an optional initializer, `oblivious_uniform`

, that would leave no SM-count trace on one uniform-initialization path (**Figure 7**). An automated review approved it 18 minutes later, and it was unmerged when we captured it. It would not change PyTorch’s defaults or the normal initialization that Tencent’s Hy4-flash used.

![Screenshot of the description of NVIDIA/cudnn-frontend pull request 3423, which cites the Checkpoint Forensics report and proposes an oblivious_uniform initializer.](/checkpoint-forensics-2/img/post8_pr3423_body_crop.png)


![Screenshot of the description of NVIDIA/cudnn-frontend pull request 3423, which cites the Checkpoint Forensics report and proposes an oblivious_uniform initializer.](/checkpoint-forensics-2/img/post8_pr3423_body_crop.png)

[Link ↗](#figure-7)

### How many GPUs would the training require?

For each fingerprinted case, we divided the training work attributed to Blackwell by the sustained throughput of one GPU and the time available. The cases are seven models fingerprinted in their language weights (DeepSeek-V4-Flash and V4-Pro, Kimi K3, MiniMax-M3, Ling-3.1-flash, Hy4-flash and Qwen4-35B-A3B), plus Qwen3.8-Flash-Next and eight Qwen3.5 models whose connectors carry the fingerprint; Kimi K3.1-Pro shares K3’s initialization and is counted once. Training them once would take a median of about 19,500 GPUs if each lab used its own hardware, or about 10,500 if labs shared pools of each GPU family (**Table 5**). The estimate assumes the connector cases were trained on the hardware that created their connectors, which the weights do not establish.

Adding the labs’ research, reinforcement learning, closed-model and serving fleets, and the operators that leave no open-weight fingerprint, including ByteDance, Baidu, Alibaba Cloud’s commercial pools and Chinese GPU rental clouds, gives a median of about 126,000 GPUs that Chinese operators can use, in China and in offshore Asian clouds (**Figure 8**). We estimated and deducted overlap between hosts and tenants, and excluded Paratera’s planned 2027 capacity and UCloud’s withdrawn expansion plan. Our model places about 40,000 of these GPUs on the mainland, or about 27,000 without assumed expansion at unnamed mainland clouds. At that median, the hardware represents about $12.3 billion at owner-equivalent cost, or $11.1 billion to build in the United States, and about 337 MW of provisioned facility power.

![Bar chart of median Blackwell GPU counts: 19,576 for the 16 fingerprinted cases with dedicated pools, about 11,000 if shared across labs, and 125,744 accessible to Chinese operators, of which about 27,000 to 40,000 are on the mainland.](/checkpoint-forensics-2/img/post2_scale_v3.png)


![Bar chart of median Blackwell GPU counts: 19,576 for the 16 fingerprinted cases with dedicated pools, about 11,000 if shared across labs, and 125,744 accessible to Chinese operators, of which about 27,000 to 40,000 are on the mainland.](/checkpoint-forensics-2/img/post2_scale_v3.png)

[Link ↗](#figure-8)

**Table 5. Estimated Blackwell GPUs, by scenario** [Link ↗](#table-5)

| Scenario | Median GPUs | 10th to 90th percentile | Provisioned power |
|---|---|---|---|
| Training the fingerprinted cases, shared pools | 10,500 | 8,000 to 14,000 | |
| Training the fingerprinted cases, dedicated pools | 19,500 | 15,500 to 25,000 | 53 MW |
| Usable by Chinese operators, worldwide | 126,000 | 105,000 to 150,500 | 337 MW |

*Counts cover datacenter B200, B300, GB200 and GB300 GPUs, rounded to the nearest 500, and exclude Hopper, consumer and workstation cards, and domestic chips. Each input is a range rather than a point; we drew from those ranges 100,000 times and report the median and the 10th to 90th percentile. The dedicated case assumes each lab trained on its own hardware; the shared case assumes labs drew on common pools of each GPU family, and that reducing a lab’s language-model work shortens its training window in proportion. Modeled average operating power is lower than provisioned power: about 44 MW and 278 MW. Regional medians need not sum to the total.*

*We are not confident in these estimates. They rest on assumptions the records cannot confirm: how efficiently each lab used its GPUs, how many tokens each model was trained on, how long each run lasted, whether training stayed on the hardware that created the weights, and the size of fleets that leave no public trace. The ranges reflect those assumptions, not measurement error, and they do not distinguish owned from rented capacity. The Monte Carlo simulation behind these figures is not in the evidence packet; the packet’s calculator recomputes the public workload scenarios for DeepSeek-V4-Pro, V4-Flash and Kimi K3 from the labs’ own model cards. A separate scenario based on regional server trade is described in Appendix 3.*

Exchange filings give a sense of mainland prices. On December 10, the GPU cloud provider Paratera (920493.BJ) [answered an inquiry](https://static.cninfo.com.cn/finalpage/2026-12-10/1225719545.PDF) from the Beijing Stock Exchange, with a [non-audit verification by BDO China](https://static.cninfo.com.cn/finalpage/2026-12-10/1225719543.PDF). It lists RMB 4.42 million to 9.90 million per server for deliveries from June to October, without naming the GPU model of every delivery, and cites U.S. export controls for tight supply. Assuming eight GPUs per server, 13 percent VAT included and RMB 7.20 per dollar, that is $67,900 to $152,100 per GPU before VAT. Combining Paratera with filings from [CapitalOnline](https://static.cninfo.com.cn/finalpage/2026-10-21/1225613232.PDF) and [UCloud](https://static.cninfo.com.cn/finalpage/2026-07-29/1225445187.PDF), whose expansion plan was [later withdrawn](https://static.cninfo.com.cn/finalpage/2026-09-03/1225544108.PDF), our model puts installed mainland costs at about $109,000 per B200 or B300 and $141,000 per GB200 or GB300 before VAT (**Figure 9**). These are modeled costs, not prices any buyer reported.

![Bar chart of hardware cost per GPU before VAT: U.S. medians of $55,900 to $66,100 for B200 and B300 and $57,700 to $67,500 for GB200 and GB300, against mainland China blends of $95,800 and $128,100, or $109,000 and $141,000 installed.](/checkpoint-forensics-2/img/post3_prices_v3.png)


![Bar chart of hardware cost per GPU before VAT: U.S. medians of $55,900 to $66,100 for B200 and B300 and $57,700 to $67,500 for GB200 and GB300, against mainland China blends of $95,800 and $128,100, or $109,000 and $141,000 installed.](/checkpoint-forensics-2/img/post3_prices_v3.png)

[Link ↗](#figure-9)

## Limits of this update

The regional evidence is a machine name, not a site visit. For 48 GPUs, Alibaba’s worker names point to Ulanqab or Shanghai; only one of them, `153af237`

, links to a profiler file, and no other record we found places a machine in a city. Confirming where any of these GPUs sits would require the operator’s records. Affiliations with universities and companies locate people, not machines.

The fingerprint identifies the hardware that created a model’s starting weights. As in November, that supports, without proving, the inference that the same hardware trained the model, and we have not tied any training run to the machines in Alibaba’s logs. For Qwen3.8-Flash-Next and the Qwen3.5 models, the fingerprint covers only the vision connector. DeepSeek-V4.1-Flash matches NVIDIA’s arithmetic under CPU emulation; we have not repeated the comparison on a physical GPU, and it does not identify a chip generation.

The fleet and cost figures are scenario medians built on assumptions, not a census. The records also say nothing about how the chips reached their operators, whether export controls were violated, who chose the “L20D” name, or why any repository went offline. Finally, we searched for the layout of NVIDIA’s next generation, Rubin, in 64 Chinese open-weight models and found no match; a negative result covers only the layouts and seeds tested ([Appendix 3](#appendix-3)).

## Verifying our findings

The hardware records, the weight comparisons and the repository records can be rechecked from a [3.8 MB archive](/checkpoint-forensics-2/evidence.zip) with three commands, run from the extracted folder:

python3 verify.py hardware bash weights/replay.sh python3 verify.py records

Each command first checks the archive’s SHA-256 hashes. The first counts 121 distinct GPU UUIDs and nine board serials, reduces 133 worker observations to 48 pairs (40 Ulanqab, 8 Shanghai), and checks the 201 profiler files and the four padded names. The second regenerates the weights: Hy4-flash gives 510 of 512 rows above 0.99 cosine similarity, Qwen4-35B-A3B gives the 152-SM layout the lead in all four groups, and DeepSeek-V4.1-Flash gives 389 × 5,120 + 445 × 256 = 2,105,600 exact values. The third recounts the eight networking records, both Atlas profiles, the 15 404s among 86 repositories, the twelve archives, the HALOps interval and the timeline dates, and recomputes the public workload scenarios against a reference digest.

The first and third commands run offline with Python 3.10 or later; they check saved records and do not fetch the original logs. The replay needs Linux on x86-64 with FMA, g++ with C++20 and OpenMP, NumPy, requests and 2 GB of temporary space. It downloads about 228 MB of pinned model weights and links a prebuilt [SFU-Sim](https://github.com/hzX40000000/SFU-Sim/tree/42926e7c95e210e21b2a5a624368d60b24cbabfa) library, which readers should review before running. To follow a record by hand, `hardware/worker-pairs.csv`

gives the line of each UUID, with the worker name on the line before, and `hardware/profiles.csv`

gives the path and hash of each profiler file.

## Conclusion

Based on this investigation, we believe that **six Chinese AI labs have created models on export-controlled NVIDIA Blackwell hardware, and that Alibaba’s own performance logs name Blackwell machines in Ulanqab and Shanghai**. The records do not show how the chips were obtained, and the names are not proof of location. We believe both questions deserve urgent attention from the public.

## Appendix 1: The twelve archivesMirrors and event records published at github.com/macrogrants.

Where a clone or surviving fork existed, we pushed the saved Git history unchanged, with the original commit SHAs. Commit counts cover what is reachable through saved refs; we cannot establish that every former ref survived. “Watched” marks repositories among the 15 that returned 404.

| Archive | Original repository | Watched | What is preserved |
|---|---|---|---|
|

`alibaba/rtp-llm`

[alibaba-gc-moe](https://github.com/macrogrants/alibaba-gc-moe)`alibaba/gc-moe`

[alibaba-atrex-kernel-agent](https://github.com/macrogrants/alibaba-atrex-kernel-agent)`alibaba/atrex-kernel-agent`

[alibaba-atrex-kernels](https://github.com/macrogrants/alibaba-atrex-kernels)`alibaba/atrex-kernels`

[bcacdwk-KernelSchema](https://github.com/macrogrants/bcacdwk-KernelSchema)`bcacdwk/KernelSchema`

`3a5d31e5`

) in one new commit (`3b565254`

); the parent commit was not saved. Holds the logs, worker names and profiler files used above[MARD1NO-gc-moe](https://github.com/macrogrants/MARD1NO-gc-moe)`MARD1NO/gc-moe`

[guoyuqi020-atrex-kernel-agent-runtime](https://github.com/macrogrants/guoyuqi020-atrex-kernel-agent-runtime)`guoyuqi020/atrex-kernel-agent-runtime`

[guoyuqi020-atrex-bench-upstream](https://github.com/macrogrants/guoyuqi020-atrex-bench-upstream)`guoyuqi020/atrex-bench-upstream`

[guoyuqi020-atrex-kernel-agent-evolver](https://github.com/macrogrants/guoyuqi020-atrex-kernel-agent-evolver)`guoyuqi020/atrex-kernel-agent-evolver`

[PFCCLab-flash-linear-attention](https://github.com/macrogrants/PFCCLab-flash-linear-attention)`PFCCLab/flash-linear-attention`

[PaddlePaddle-PaddleFleet](https://github.com/macrogrants/PaddlePaddle-PaddleFleet)`PaddlePaddle/PaddleFleet`

[rescued-404-gharchive-snapshots](https://github.com/macrogrants/rescued-404-gharchive-snapshots)`amdpilot-org/sglang`

, `seedleap/LynnReal-Omni`

, `PACTHEMAN123/Tiny-DSV41`

, `wuli-art/MiniMax-H3-Turbo-ComfyUI`

Four further watched repositories have recoverable Git material that we have not published; they are listed in the evidence packet’s inventory.

## Appendix 2: Board serials and other hardware recordsB200 serial numbers, Sand AI’s test machines and other GPU sources.

The ledger records board serial numbers for nine B200s, eight from one [benchmark log](https://github.com/xuhao77/swa_replay_perf/blob/54995c9c9992c773039713dac893d35ea66a7c13/host_results/01_bounded_on_l2/gpu_after.txt) and one from an [NVIDIA driver issue](https://github.com/NVIDIA/open-gpu-kernel-modules/issues/971#issuecomment-3570702775). They belong to GPUs already counted among the 121, and none is among the 48 with regional names. Serial numbers could help the U.S. Commerce Department or NVIDIA trace the original purchasers.

1650625080736 1654925170141 1654925170158 1654925170171 1655025041909 1655025041951 1655025041978 1655025042226 1655025042237

Sand AI’s [MagiAttention](https://github.com/SandAI-org/MagiAttention/actions) and [MagiCompiler](https://github.com/SandAI-org/MagiCompiler/actions) test jobs ran on 42 named machines, each reporting eight B300-class GPUs, or 336 reported slots over time. Their package settings point to mainland mirrors, which establishes neither where the machines are nor how many ran at once. Build logs on GitHub may expire; the job list is in `hardware/sand-ai.csv`

.

Other UUIDs come from the Harbin Institute of Technology (6 B200s), groups associated with the University of Chinese Academy of Sciences (8 B200s) and the University of Electronic Science and Technology of China (4 GB200s, [dcgm-exporter#581](https://github.com/NVIDIA/dcgm-exporter/issues/581)), a JD.com collaborator (8 B300s) and an openEuler report (1). The author of [NVIDIA/nccl#2363](https://github.com/NVIDIA/nccl/issues/2363), who lists Nanjing University, reported eight B300s on one node; those are not in the ledger.

## Appendix 3: Trade scenario and Rubin searchA separate estimate from regional trade, and a search for NVIDIA’s next generation.

A separate scenario starts from regional server trade through Southeast Asia and Hong Kong, assumed diversion and enforcement cases, and gives a median of about 277,000 GPUs worldwide, about 107,000 of them on the mainland. It depends heavily on who the customers of offshore capacity are: moving the assumed Chinese share of Southeast Asian capacity from 25 to 75 percent moves the median from about 195,000 to about 331,000. It overlaps with the estimate in Table 5, cannot be added to it, and is not independent confirmation of it. Its inputs are not part of the evidence packet.

We also searched for the layout of NVIDIA’s Rubin generation. Of 76 Chinese open-weight models we targeted, 66 were accessible and 64 were scanned, with no Rubin match. A deeper search of 35 of them covered 10.70 trillion trials of seed and layout, counting repeated tests across slices. A negative result covers only the layouts and seeds tested.

We thank Andrew Gritsevskiy at [Promontory Labs](https://promontorylabs.com/blog/chips-1/), whose work flagged the B300 clues behind the “L20D” name.

## Sources

- Checkpoint Forensics, November 12, 2026:
[“Top Chinese Frontier AI Models Carry the Fingerprint of Export-Controlled NVIDIA Blackwell GPUs”](/checkpoint-forensics); code at[github.com/macrogrants/checkpoint-forensics](https://github.com/macrogrants/checkpoint-forensics). - Andrew Gritsevskiy, Promontory Labs:
[“Chips 1”](https://promontorylabs.com/blog/chips-1/). - Model weights:
[Hy4-flash](https://huggingface.co/tencent/Hy4-flash),[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B),[DeepSeek-V4.1-Flash (revision 314113f8)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/314113f8a7dadb388215396ba5fbee2c610a04d6). - Alibaba performance logs:
[KernelSchema archive, commit 3b565254](https://github.com/macrogrants/bcacdwk-KernelSchema/tree/3b565254559df049f7906d122c69bfc2721f1d14). Alibaba Cloud[regions and zones](https://www.alibabacloud.com/help/en/ecs/user-guide/regions-and-zones). - NVIDIA open driver 580.105.08:
[kern_bus_ctrl.c](https://github.com/NVIDIA/open-gpu-kernel-modules/blob/580.105.08/src/nvidia/src/kernel/gpu/bus/kern_bus_ctrl.c#L202-L209),[g_nv_name_released.h](https://github.com/NVIDIA/open-gpu-kernel-modules/blob/580.105.08/src/nvidia/generated/g_nv_name_released.h#L5480). - Timeline: NVIDIA, Oct. 9, 2025,
[Microsoft Azure GB300 NVL72 cluster for OpenAI](https://blogs.nvidia.com/blog/microsoft-azure-worlds-first-gb300-nvl72-supercomputing-cluster-openai/);[vllm#28707](https://github.com/vllm-project/vllm/issues/28707),[#32647](https://github.com/vllm-project/vllm/issues/32647),[#33074](https://github.com/vllm-project/vllm/issues/33074);[NVIDIA/nccl#2035](https://github.com/NVIDIA/nccl/issues/2035). - Huawei hardware profiles:
[openUBMC/vpd](https://gitcode.com/openUBMC/vpd), commit 1a229d1a. - Repository changes:
[HALOps#55](https://github.com/PaddlePaddle/HALOps/pull/55)and[#57](https://github.com/PaddlePaddle/HALOps/pull/57);[Relax#965](https://github.com/redai-studio/Relax/pull/965);[NumericBridge commit cfe7a4ce](https://github.com/FreedomIntelligence/NumericBridge/commit/cfe7a4ce3368078a53d40f583d58b4f0b2f578fd);[cudnn-frontend#3423](https://github.com/NVIDIA/cudnn-frontend/pull/3423). - Exchange filings: Paratera, Dec. 10, 2026,
[inquiry response](https://static.cninfo.com.cn/finalpage/2026-12-10/1225719545.PDF)and[BDO China verification](https://static.cninfo.com.cn/finalpage/2026-12-10/1225719543.PDF);[CapitalOnline, Oct. 21, 2026](https://static.cninfo.com.cn/finalpage/2026-10-21/1225613232.PDF); UCloud,[July 29, 2026](https://static.cninfo.com.cn/finalpage/2026-07-29/1225445187.PDF)and[withdrawal, Sept. 3, 2026](https://static.cninfo.com.cn/finalpage/2026-09-03/1225544108.PDF). - CPU emulation library:
[SFU-Sim, commit 42926e7c](https://github.com/hzX40000000/SFU-Sim/tree/42926e7c95e210e21b2a5a624368d60b24cbabfa). - U.S. export licensing rule:
[15 CFR 742.6](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-742/section-742.6). - Evidence and code for this update:
[evidence.zip](/checkpoint-forensics-2/evidence.zip).

## How to cite this report

Suggested citation:

Will DePue, “Checkpoint Forensics 2: Mainland Blackwell Clusters, Disguised B300s, and Six Chinese AI Labs,” Unemployment Labs, December 12, 2026, https://unemploymentlabs.com/checkpoint-forensics-2.

BibTeX:

@techreport{depue2026alibabatencent, author = {DePue, Will}, title = {{Checkpoint Forensics 2: Mainland Blackwell Clusters, Disguised B300s, and Six Chinese AI Labs}}, institution = {Unemployment Labs}, year = {2026}, month = dec, url = {https://unemploymentlabs.com/checkpoint-forensics-2} }

Contact: Will DePue, will@unemploymentlabs.com.

In news coverage, please attribute the findings to Will DePue and link to this page.

Source: https://unemploymentlabs.com/checkpoint-forensics-2
