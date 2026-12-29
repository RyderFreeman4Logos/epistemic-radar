# Summary

文章指出中文开源仓库中名为L20D等的GPU并非对应型号：L20D实为B300，L20C为B200，L20B为GB300，L20A为GB200，L20X为H200等；通过UUID、PCI、容量与命名可定位阿里巴巴乌兰察布WLCB/NA130集群，进而推断国内多家公司拥有B200/B300/GB300等黑威尔芯片。

Source: https://promontorylabs.com/blog/chips-1/?utm_source=chatgpt.com


---

# Some weird things about chips: part 1

I was messing around with a bunch of data I had downloaded, when I accidentally noticed something funny: certain Chinese repositories kept referring to a GPU called the “L20D”. Now, an L20 is, nominally, a mild-mannered GPU: similar to the L40 you can get in the US,1 but with one-third less throughput. Now, you might wonder, in that case, what is an L20D? A more powerful variant of the L20, akin to the L40S? Well. It is indeed more powerful.

1As of the time of writing, for 80 cents an hour on Runpod.

I’d never heard of this before, but Alibaba’s [RTP-LLM project](https://github.com/alibaba/rtp-llm) is some sort of inference accelerator, like vLLM or SGLang, but with additional support for Yitian CPUs and the like. Now, if you open a September 28

![archived copy](/blog/images/weird_chips/internet-archive.png)

thPyTorch profile trace

![GitHub breadcrumb: rtp-llm / example / k3 / main_migration / handoff / 20260928_fp8_snapshot / evidence / vllm_3df4_pd / dp0_pp0_tp0_dcp0_ep0_rank0.1790554554862239049.pt.trace.json.gz](/blog/images/weird_chips/trace-file-path.png)

and decompress it, you’ll see the following `deviceProperties`

:

"schemaVersion": 1, "deviceProperties": [ { "id": 0, "name": "NVIDIA L20D", "totalGlobalMem": 287428771840, "computeMajor": 10, "computeMinor": 3, "maxThreadsPerBlock": 1024, "maxThreadsPerMultiprocessor": 2048, "regsPerBlock": 65536, "warpSize": 32, "sharedMemPerBlock": 49152, "numSms": 148, "regsPerMultiprocessor": 65536, "sharedMemPerBlockOptin": 232448, "sharedMemPerMultiprocessor": 233472 } …

This is a B300 SXM6.

The total memory is 287.4 GB (a B300 has 288 GB). Not bad for an L20! Beyond that, `computeMajor`

and `computeMinor`

encode the “compute capability” of the chip—in this case, 10.3—which, according to [NVIDIA](https://developer.nvidia.com/cuda/gpus), corresponds to the B300 series:

![archived copy](/blog/images/weird_chips/internet-archive.png)

![NVIDIA table row: compute capability 10.3, data center NVIDIA GB300 and NVIDIA B300, workstation NVIDIA GB300 (DGX Station)](/blog/images/weird_chips/nvidia-compute-capability.png)

But, turns out my deep forensics were unnecessary. In a [handoff page](https://github.com/alibaba/rtp-llm/blob/e140b0a3d04371099b30195509b83c8721ff4af1/example/k3/main_migration/HANDOFF_BF16_20260925.md?plain=1#L125) in the same repository, they just

![archived copy](/blog/images/weird_chips/internet-archive.png)

[tweet it out](https://x.com/JYSexton/status/884798748152483840)

:

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

![Line 125 of a Chinese markdown file under the heading 8. 环境与构建: 实验机器为同集群的144/145，每台8×B300。机器名 L20D 不代表 L20 GPU。](/blog/images/weird_chips/handoff-l20d-note.png)

Which says, literally, “the experimental machines are 144/145 in the same cluster, each with 8×B300. The machine name L20D does not represent an L20 GPU.”

If that weren’t enough, in their open-source kernel-tuning agent, they [acknowledge exactly what’s happening](https://github.com/alibaba/atrex-kernel-agent/blob/ac16c190e5fd56e505c15c8ac1c59688263e9a4a/orchestrator/optimize.py#L196):

![archived copy](/blog/images/weird_chips/internet-archive.png)

![Python docstring for detect_arch(): uses torch as the authoritative source, which stays correct even when the GPU name / vendor SMI is DESENSITIZED (e.g. a B300 reporting as L20D)](/blog/images/weird_chips/atrex-detect-arch.png)

Ok, great, so L20Ds are B300s.

(In fact, [L20Cs](https://github.com/alibaba/rtp-llm/blob/bddcc05f8ec1601bb228e75509af15704889a781/docs/glm53_decode_optimization_20261104.md#L3)![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://github.com/NVIDIA/cudnn-frontend/blob/main/test/python/determinism_goldens/842e0ee8788d6de6/csa-compressor-r4-c2-fprop.json)![archived copy](/blog/images/weird_chips/internet-archive.png)

[B200s](https://github.com/NVIDIA/Megatron-LM/issues/6471),

![archived copy](/blog/images/weird_chips/internet-archive.png)

[L20Bs](https://github.com/lightseekorg/tokenspeed/issues/1783)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are GB300s](https://github.com/lightseekorg/tokenspeed/issues/3861)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[L20As](https://github.com/alibaba/gc-moe/blob/main/docs/sm100/gb200_gc_moe.md#L17)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://github.com/alibaba/rtp-llm/pull/1209)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[GB200s](https://github.com/lightseekorg/tokenspeed/issues/1420)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[L20Xs](https://docs.nvidia.com/cudnn/operations/sparse_attention/dsa)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://github.com/inclusionAI/Duo/blob/068e357ede2bdea233b408645301e522f560da73/duo/runtime/tools/utils.py#L71-L72)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H200s](https://github.com/sgl-project/sglang/issues/5347)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[L20Ys](https://github.com/sgl-project/sglang/issues/19408)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://github.com/vllm-project/vllm/issues/28901)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H800s](https://wandb.ai/fudannlp/vlm_verl_grpo_geo3k/runs/ogul3q6c)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[L20Zs are H100s](https://github.com/alibaba/gc-moe/blob/main/docs/sm90/h100_gc_moe.md#L14)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H20Ds](https://github.com/vllm-project/vllm/issues/47528)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are H200s](https://swanlab.cn/@JoyVL-ImageRLVR/MOPD/runs/wkrpszxi37njfadyegqzx)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H20Zs](https://bce.bdstatic.com/doc/bce-doc/GPU/image_42a9c00.png)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://cloud.baidu.com/doc/AIHC/s/Imb0gupts)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H200s](https://github.com/pytorch/pytorch/issues/170163)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[B30Zs](https://github.com/sgl-project/sglang/issues/33356)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://cloud.baidu.com/doc/AIHC/s/6mvhdmd19)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[B300s](https://cloud.baidu.com/doc/AIHC/s/pmvhpkbg7)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[B20Zs](https://github.com/NVIDIA/cudnn-frontend/pull/1635)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are (usually)](https://github.com/jd-opensource/JoyAI-Video-Edit/blob/9bfe25a7979c6daaa7528e7197bb642b754c8541/deploy/joyomni_ops/README.md#L65)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[B200s](https://github.com/sgl-project/sglang/issues/23203)

(

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[but sometimes,](https://github.com/sgl-project/sglang/issues/49089)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[weirdly, B300s](https://github.com/sgl-project/sglang/issues/49295)

),

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[CF-NG-BZZ2-Os are B200s](https://github.com/sgl-project/sglang/issues/26289)

,

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[M403s](https://github.com/sgl-project/sglang/issues/7256)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are H200s](https://github.com/sgl-project/sglang/commit/8115810f4675a32dc04db10b35604df5e1a79d09)

, and

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[H20Gs](https://github.com/flashinfer-ai/flashinfer/issues/6741)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[are](https://github.com/redai-studio/Relax/blob/main/examples/mini_swe_agent/run_mini_swe_agent_pd_blackwell.sh#L3)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[B300s](https://github.com/sgl-project/sglang/issues/52222)

, all of which you can confirm in a similar way.)

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

## Where are these chips located?

But ok, everyone already knew China had access to Blackwells. Can we figure out *where* these chips are located? Turns out, we might be able to!

Remember the Atrex kernel agent, the one where Alibaba just wrote a comment explaining that B300s are “desensitized” as L20Ds?

Well, there are a bunch of snapshots of the internal kernel wikis floating around, including one from October 30, 2026. If we look at the summary for some [random benchmark](https://github.com/bcacdwk/KernelSchema/blob/2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9/kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16/performance/ncu/result.json#L737-L754), we see this:

![archived copy](/blog/images/weird_chips/internet-archive.png)

"environment": { "uuid": "153af237-eab4-3b61-87cb-7efbcd4c48d5", "name": "NVIDIA L20D", "torch": "2.9.0+cu130", "torch_cuda": "13.0", "clock_mhz": 2032, "gpu_uuid": "GPU-153af237-eab4-3b61-87cb-7efbcd4c48d5", "clock_lock_requested_mhz": 2032, "clock_lock_output": "GPU clocks set to \"(gpuClkMin 2032, gpuClkMax 2032)\" for GPU 00000000:EB:00.0\nAll done.", "nvcc": "nvcc: NVIDIA (R) Cuda compiler driver\nCopyright (c) 2005-2025 NVIDIA Corporation\nBuilt on Tue_Dec_16_07:23:41_PM_PST_2025\nCuda compilation tools, release 13.1, V13.1.115\nBuild cuda_13.1.r13.1/compiler.37061995_0\n", "ncu": "NVIDIA (R) Nsight Compute Command Line Profiler\nCopyright (c) 2018-2025 NVIDIA Corporation\nVersion 2025.4.1.0 (build 37053803) (public-release)\n", "driver": "580.105.08", "build_target": "10.3a", "allocation": "Agate platform single GPU; existing CUDA_VISIBLE_DEVICES preserved" }, "measured_shapes": 10, "kernel_sum_us": 250.36800000000002, "finished_at": 1793245188.5473266

Once again, an “L20D”. Quick check: is this also a B300? This doesn’t immediately tell us; however, what we *do* get from here is the GPU’s UUID (`GPU-153af237-eab4-3b61-87cb-7efbcd4c48d5`

) and its PCI bus (`EB:00.0`

). If we look at [0.csv](https://github.com/bcacdwk/KernelSchema/blob/2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9/kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16/performance/ncu/0.csv) in the same folder, line 6 has the following data:

![archived copy](/blog/images/weird_chips/internet-archive.png)

```
device__attribute_pci_domain_id = 0 # 0000
device__attribute_pci_bus_id =
```**235** # hex 0xEB
device__attribute_pci_device_id = 0 # slot 00
device__attribute_display_name = NVIDIA L20D
device__attribute_compute_capability_major = 10
device__attribute_compute_capability_minor = 3
device__attribute_multiprocessor_count = 148
device__attribute_total_memory = 287428771840
device__attribute_l2_cache_size = 132644864
device__attribute_gpu_pci_device_id = 649728222 # hex 0x26BA10DE
device__attribute_gpu_pci_sub_system_id = 425136350 # hex 0x195710DE
device__attribute_gpu_pci_ext_device_id = 12674 # hex 0x3182


The PCI bus ID is 235 (0xEB), slot 00, domain 0; so it’s the same GPU. Aha! 287.4 GB of memory, compute capability 10.3, 148 SMs, the usual.2 One additional funny thing here is the device ID: 0x26BA10DE; the subsystem ID is 0x1957. If we look up the NVIDIA GPU device ID list, that indeed matches the L20:

2And the memory clock × bus width gives 7672 GB/s, which is above the 6500 GB/s export-control cap...

![NVIDIA driver 580.105.08 supported chips list: NVIDIA L20 is 26BA 10DE 1957 and 26BA 10DE 1990; NVIDIA B300 SXM6 AC is 3182 10DE 20E6](/blog/images/weird_chips/nvidia-supported-chips.png)

But if we look at the *extended* device ID, 0x3182, that matches the B300 SXM6! So, I don’t know who’s working on this obfuscation, but their heart really isn’t in it.

Anyways, so we have this B300, with UUID `153af237-eab4-3b61-87cb-7efbcd4c48d5`

, that Alibaba is running various benchmarks on. Funnily enough, if we simply search this UUID in the same repository, we get its *host*:

"environment": [ { "host": "agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694", "gpu_uuid": "153af237-eab4-3b61-87cb-7efbcd4c48d5", "torch": "2.9.0+cu130", "cuda": "13.0", "sm_count": 148, "cpu_affinity": [ 16, 17 ], "nvcc": "nvcc: NVIDIA (R) Cuda compiler driver\nCopyright (c) 2005-2025 NVIDIA Corporation\nBuilt on Tue_Dec_16_07:23:41_PM_PST_2025\nCuda compilation tools, release 13.1, V13.1.115\nBuild cuda_13.1.r13.1/compiler.37061995_0\n", "source_job_key": "paired_reverse", "job_id": "dv_d9c208a6cdb8" }

agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694.

After looking through 20 profile captures across 87 different UUIDs, I’m pretty sure the host decodes as follows:

**agate**: the GPU gateway for Atrex Kernel Agent**l20d**: the “GPU type”, LOL**asi**: an internal container manager**wlcb**: the site, Wulanchabu (Ulanqab)**1-0-v1-tct5f-worker-d7da**: job, pod**worker-5n694**: seems random

Now, the crux here is: is `wlcb`

actually Ulanqab? Well, it sure seems so.

Back to rtp-llm, Alibaba’s OSINT bane. In some random [JIT cache warmup comparison](https://github.com/alibaba/rtp-llm/blob/fda7e789dc76a32ecab2c4169e6dd6e1c62bee49/docs/remote_jit_cache_warmup_comparison.md?plain=1#L35), they link to a dashboard called

![archived copy](/blog/images/weird_chips/internet-archive.png)

`asi_wlcb_ai_infra_lj_01`

,4listed under site code

`na130`

. Now, Alibaba just [directly](https://help.aliyun.com/zh/user-center/product-overview/regional-name-change-announcement)


![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[tells us](https://help.aliyun.com/zh/ecs/user-guide/regions-and-zones)

that na130 is the site code for Ulanqab, and a random page on the

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[Uptime Institute](https://uptimeinstitute.com/uptime-institute-awards/client/alibaba-group-inc-/752)

even calls Alibaba’s Ulanqab datacenter the “Alibaba (

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

**Ulanqab-NA130**) Building-A Data Center”.

5

4In fact, based on the profile logs, this dashboard is for the sibling cluster,

`asi-wlcb-ai-infra-lj-01`

, to the cluster we were just looking at, `asi-wlcb-lj-01`

. The GPUs in asi-wlcb-ai-infra-lj-01 all have 148 SMs and report as L20Ds, so they’re almost certainly B300s, but we don’t know this with *quite*as much certainty as the UUID-matched one.

5Additional circumstantial evidence all points the same way: the Alibaba model bucket

`atp-modelzoo-wlcb-pai`

is in the `cn-wulanchabu`

region ([source](https://github.com/alibaba/Pai-Megatron-Patch/blob/a098ca5acbdeaf7172ce0393fa309b39a77506db/toolkits/sft_data_preprocessing/README.md?plain=1#L11)

), and Alibaba’s Cloud SDK has an example in which the “Create a Lingjun cluster” operation gives a

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

[response object](https://github.com/aliyun/alibabacloud-sdk/blob/d6476915e45377924143123c7e14b758745b061c/eflo-controller-20221215/main.tea?plain=1#L4005-L4018)

with the hostname

![archived copy](/blog/images/weird_chips/internet-archive.png)

![archived copy](/blog/images/weird_chips/internet-archive.png)

`aly`**wlcb**-lingjun-gpu-0025

and the zone `cn-wulanchabu-a`

. Additionally, other Alibaba GPU hostnames also name their locations, such as their overseas Kimi-serving GB300s in Johor that have the pool name `l20b-4-288g-johor-dev`

.And, once again, based on [another random readme in rtp-llm](https://github.com/alibaba/rtp-llm/blob/cbccbf610304080c048a6e5e3519499148f79e88/rtp_llm/flexlb/tools/whale_mock/README.md?plain=1#L13), Alibaba runs GLM-5.3 inference on their B300s out of Ulanqab:

![archived copy](/blog/images/weird_chips/internet-archive.png)

![Chinese README excerpt under the heading GLM-5.3 标定配置（显式启用）: glm53-calibration.json 保存 WLCB l20d_wlcb_zhipu 的近似标定，不能作为所有 GLM 硬件的通用公式。](/blog/images/weird_chips/glm53-calibration.png)

`glm53-calibration.json`

stores the approximate calibration for WLCB `l20d_wlcb_zhipu`

; it can’t be used as a general formula for all GLM hardware.”## How far does this go?

Pretty far! Using similar techniques, we’ve found mainland Blackwells (B200s, B300s, and GB300s) belonging to over a dozen Chinese companies. It’s pretty outrageous how much is out there if you do the least bit of digging!

Source: https://promontorylabs.com/blog/chips-1/?utm_source=chatgpt.com
