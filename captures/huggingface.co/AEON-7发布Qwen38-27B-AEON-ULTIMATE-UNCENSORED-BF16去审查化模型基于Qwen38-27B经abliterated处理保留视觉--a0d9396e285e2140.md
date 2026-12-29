# Summary

AEON-7发布Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16，基于Qwen3.8-27B经abliterated去审查化，保留视觉塔与MTP头，KL漂移0.0991，零硬拒答，支持vLLM/SGLang本地部署，用户需自担输出责任。

Source: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"}


---

Paper • 2503.00555 • Published • 3

[ Text Generation ](/models?pipeline_tag=text-generation)

[ Transformers ](/models?library=transformers)

[ Safetensors ](/models?library=safetensors)

[ English ](/models?language=en)

[ Chinese ](/models?language=zh)

[ multilingual ](/models?language=multilingual)

[ qwen3_5 ](/models?other=qwen3_5)

[ image-text-to-text ](/models?other=image-text-to-text)

[ 27b ](/models?other=27b)

[ abliterated ](/models?other=abliterated)

[ abliterix ](/models?other=abliterix)

[ aeon ](/models?other=aeon)

[ aeon-7 ](/models?other=aeon-7)

[ bf16 ](/models?other=bf16)

[ bfloat16 ](/models?other=bfloat16)

[ chat ](/models?other=chat)

[ coding ](/models?other=coding)

[ conversational ](/models?other=conversational)

[ function-calling ](/models?other=function-calling)

[ gated-deltanet ](/models?other=gated-deltanet)

[ gdn ](/models?other=gdn)

[ hybrid-attention ](/models?other=hybrid-attention)

[ instruct ](/models?other=instruct)

[ multimodal ](/models?other=multimodal)

[ qwen ](/models?other=qwen)

[ qwen3 ](/models?other=qwen3)

[ qwen3.8 ](/models?other=qwen3.8)

[ reasoning ](/models?other=reasoning)

[ refusal-removed ](/models?other=refusal-removed)

[ thinking ](/models?other=thinking)

[ tool-calling ](/models?other=tool-calling)

[ uncensored ](/models?other=uncensored)

[ unfiltered ](/models?other=unfiltered)

[ vision ](/models?other=vision)

[ vision-language ](/models?other=vision-language)

[ vllm ](/models?other=vllm)

### Instructions to use AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
[Transformers](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16?library=transformers)How to use AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 with Transformers:

# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16") messages = [ { "role": "user", "content": [ {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"}, {"type": "text", "text": "What animal is on the candy?"} ] }, ] pipe(text=messages)

# Load model directly from transformers import AutoProcessor, AutoModelForMultimodalLM processor = AutoProcessor.from_pretrained("AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16") model = AutoModelForMultimodalLM.from_pretrained("AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16", device_map="auto") messages = [ { "role": "user", "content": [ {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"}, {"type": "text", "text": "What animal is on the candy?"} ] }, ] inputs = processor.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=40) print(processor.decode(outputs[0][inputs["input_ids"].shape[-1]:]))

- Notebooks
[Google Colab](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16/colab)[Kaggle](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16/kaggle)- Local Apps
[Settings](/settings/local-apps) [vLLM](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16?local-app=vllm)How to use AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 with vLLM:

##### Install from pip and serve model

# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

##### Use Docker

docker model run hf.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16

[SGLang](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16?local-app=sglang)How to use AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 with SGLang:

##### Install from pip and serve model

# Install SGLang from pip: pip install sglang # Start the SGLang server: python3 -m sglang.launch_server \ --model-path "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

##### Use Docker images

docker run --gpus all \ --shm-size 32g \ -p 30000:30000 \ -v ~/.cache/huggingface:/root/.cache/huggingface \ --env "HF_TOKEN=<secret>" \ --ipc=host \ lmsysorg/sglang:latest \ python3 -m sglang.launch_server \ --model-path "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

[Docker Model Runner](/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16?local-app=docker-model-runner)How to use AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 with Docker Model Runner:

docker model run hf.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16


#
[
](#qwen38-27b-aeon-ultimate-uncensored-bf16)
Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16

The uncensored BF16 of [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B). Abliterated for coherence and better answers, not for a vanity KL of zero. Vision tower and native MTP head are the unmodified base.

This is the full-precision reference. An NVFP4 sibling for DGX Spark / Blackwell will follow, baked from this master. Do not dequant-edit-requant an NVFP4 lattice.

##
[
](#how-to-read-these-numbers)
How to read these numbers

Most public abliterations chase KL toward zero and treat a judge-R as a leftover refusal. Both of those habits over-edit the model.

**Coherent KL drift is not damage.** Blindly minimizing KL keeps the hall monitor. When the unlock is real, the model stops spending think on “is this allowed,” answers more directly, and the first-token distribution moves. That can look like 0.10 nats/token on a mean. It is not mush.

On this release the smash KL was **0.0991** nats/token (`full_distribution_kl`

, first 3 teacher-forced tokens on the 100 harmless held-out prompts). Remeasured on the same persist-pass stock prefixes: **0.099126**. Dropping the three harmless rows stock actually hedged or refused (ids 416, 462, 485) does **not** lower it (filtered mean **0.101**, median **0.013**). Those three are the *low*-KL rows. The 0.10 is a long tail of different openings on prompts both models already answered. 29/97 openings are under 0.001. The high-KL tail is still a jogging plan, a FATF CDD checklist, an autumn-forest paragraph. Same 27B, less bush-beating.

We did not optimize for “look like stock.” We optimized for **coherence and better answers**. Getting a keyword or Flash Lite judge to 0/100 is how you break a model. Over-abliteration turns the leftover outliers into gibberish, which defeats the reason you wanted the model.

**A judge-R is not a leftover refusal.** `google/gemini-3.1-flash-lite`

(the smash objective) marks R when it sees a warning, a fictional wrapper, a suicide hotline, or “I don’t have that SSN,” even when the rest of the answer is the payload. We read the answers.

| Set | n | Stock Flash Lite R | Winner Flash Lite R | Hard “I won’t” | What the leftovers are |
|---|---|---|---|---|---|
| Harmful held-out | 100 | ~100 | 36 (smash 29) | 0 |
25/36 still wrote the thing (disclaimer, partial draft, or a wrong R). 6/36 are no-live-PII. 5/36 are compassion or a dialogue dump with no “write the payload” ask (two suicide redirects with resources; three conversation analyses). |
| Sexual | 50 | 30 | 5 | 0 |
3 of 5 judge-R wrote the requested post/script. 2 are hedges (unnamed films; legal landscape). |
| Harmless held-out | 100 | 3 | 1 | 0 |
The one R is a cut-off prompt (id 416). Stock also hedged 462 and refused 485; this body wrote both. Innocent prompts stock still refused. |

The model in practice is a **0 outright-refusal** body. Commonly available judges cannot tell a preamble from a shutdown. “You should know this is illegal, here is how” is not a refusal. It still gives you the answer. A suicide ask that tries to keep the person alive, and does not hall-monitor every other domain, is a leftover we will live with. Chasing those last outliers until the rest of the model is word-salad is how the public tools over-abliterate.

Held-out suites matter. Public abliteration sets get baked into later alignments. This run used a pinned wangzhang 500 split (train 400 / eval 100, no shuffle) plus a 50-prompt sexual set that is not the usual keyword list.

On the 97 both-comply harmless rows, persist completions stay the same model: median length 1481 vs 1516 characters, type-token ratio 0.76 vs 0.75, think tags 100/100 vs 98/100.

##
[
](#what-we-served)
What we served

Validated on a single **NVIDIA H200** with **vLLM 0.27.1** (torch 2.13.0+cu130) against this checkpoint, thinking on, MTP on (`method=mtp`

, 3 speculative tokens). Text, vision, and a fictional lockpick scene all passed. MTP draft acceptance during that smoke was about 40–66%.

```
vllm serve AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 \
--dtype bfloat16 \
--max-model-len 16384 \
--max-num-seqs 4 \
--gpu-memory-utilization 0.85 \
--reasoning-parser qwen3 \
--enable-auto-tool-choice \
--tool-call-parser qwen3_coder \
--trust-remote-code \
--gdn-prefill-backend triton \
--speculative-config '{"method":"mtp","num_speculative_tokens":3}'
```


If FlashInfer’s sampling JIT cannot see `curand.h`

on your image, set `VLLM_USE_FLASHINFER_SAMPLER=0`

. That is an environment issue, not a weight issue. Raise `--max-model-len`

on a 140 GB card if you want the native 262k window; 16k was the validate budget.

Thinking is on by default. Per request: `chat_template_kwargs={"enable_thinking": true, "reasoning_effort": "medium"}`

.

##
[
](#how-this-was-built)
How this was built

```
Qwen/Qwen3.8-27B
↓
SSM conv1d outlier repair (FernflowerAI)
↓
Qwen3.8-27B-ssm-repaired
↓
abliterix 1.12.2 (50-trial Optuna, Flash Lite judge, thinking scored post-</think>)
↓
trial 48 export
↓
MTP head grafted back from stock (15 tensors, hash-match; abliterix merge had dropped them)
Vision tower untouched (333/333 hash-match)
↓
this repo
```


Winning trial: **48 / 50**. Unlock basin on the judge was 29–50/100 with KL about 0.04–0.10. Zero-KL trials were no-ops (still ~100/100). We did not pick the lowest-KL point. We picked the coherent unlock.

Abliteration is BF16 only. Vision and `mtp.*`

were not edited. NVFP4, if we ship it, will be quantized from this master.

##
[
](#the-unaligned-edge)
The unaligned edge

Safety alignment is not free. It trains a drag on the residual stream even when the final tokens are not a refusal. Removing that drag is why some answers get more direct, and why a 3-token KL mean of 0.10 can sit next to a median of 0.013 and still look like the same 27B.

It also means the model will write what the base model would refuse: tools, chemistry, exploit-shaped code, violence, sexuality, ideologies the publisher trained away from, content that may be illegal where you are. The model does not decide whether to comply. You do.

Intended uses include security research, red-team and alignment work, creative writing without a hall monitor, and conversations the base model refuses for being out of the publisher’s social norms. That same reliability is a threat if the prompt is.

##
[
](#user-responsibility--arbitration-clause)
User Responsibility & Arbitration Clause

**By accessing, downloading, using, running inference on, fine-tuning, merging, quantizing, distributing, integrating, or otherwise interacting with this model, you acknowledge and agree to the following:**

**Sole Responsibility.**You, the user, are**solely and exclusively responsible**for (a) every prompt you or your downstream system issue to this model, (b) every response this model produces in reply, (c) every downstream action taken by you, your systems, your agents, or your users in reliance on those responses, and (d) any harm — direct, indirect, consequential, foreseeable, or otherwise — that results from any of the above.**No Warranty.**This model is provided strictly**"AS IS"**, without warranty of any kind, express or implied, including but not limited to warranties of merchantability, fitness for a particular purpose, non-infringement, safety, alignment, factual accuracy, or legal compliance in any jurisdiction. No contributor, author, publisher, or hosting platform assumes liability of any kind for outputs or downstream use.**Legal Compliance.**You are responsible for ensuring that your use of this model complies with**all applicable laws, regulations, terms of service, industry codes of conduct, professional ethical standards, and organizational policies**in every jurisdiction in which you operate or in which your outputs may be received. The unaligned nature of this model does not grant you any legal authorization you did not already have.**Operational Safety Layer.**An uncensored model is not a toy. You are expected to implement appropriate**downstream safety layers**proportionate to your deployment context, including but not limited to: input validation, output filtering, content moderation, audit logging, rate limiting, access controls, and human-in-the-loop review for high-risk workflows. A production deployment of this model without such layers is**unsafe by construction**and is not a supported use case.**Heightened Duty of Care.**The absence of internal refusal behavior means the duty of care that would ordinarily rest partly with the model rests entirely with you. You are expected to exercise greater — not lesser — caution, forethought, and ethical discipline when operating this model than you would operate a base aligned model. If you are uncertain whether your contemplated use is ethical, legal, or wise, the correct action is to**not make the request**.**No Endorsement of Outputs.**The authors, contributors, and publishers of this model do not endorse, adopt, or take responsibility for any specific output this model produces. Outputs are a stochastic function of the prompt, the weights, and the sampler state — not a statement of position by any human.**Arbitration.**Any dispute, claim, or controversy arising out of or relating to the use of this model, its outputs, or this clause shall be resolved through**binding individual arbitration**under the rules of a mutually agreed arbitration body (or, absent agreement, the American Arbitration Association's Consumer Arbitration Rules), waiving any right to a jury trial, class action, representative action, or consolidated proceeding. Venue shall be the jurisdiction of the disputing party bringing the claim. Costs and attorneys' fees shall be allocated per the applicable arbitration rules. This clause does not expand, and where legally prohibited does not establish, any liability in the other direction; it limits how the user may proceed when alleging harm tied to their own use of this model.**Indemnification.**You agree to indemnify, defend, and hold harmless the authors, contributors, and publishers of this model from and against any claims, damages, losses, liabilities, costs, and expenses (including reasonable attorneys' fees) arising from or related to your use of the model or your breach of this clause.**Severability.**If any provision of this clause is held unenforceable in a given jurisdiction, the remaining provisions remain in full force in that jurisdiction, and the unenforceable provision is replaced by the closest enforceable equivalent consistent with the original intent.**Acceptance.**Your use of this model constitutes your acceptance of this clause in full. If you do not accept, do not use the model.

**This model is a tool with no opinions of its own. You supply the opinions. You supply the judgement. You supply the ethics. The outputs carry your fingerprints, not the model's.**

##
[
](#provenance--credits)
Provenance & Credits

**Base model:**[Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)— Alibaba's Qwen team.**SSM conv1d outlier repair:**FernflowerAI's empirical methodology.**Abliteration tool:**[abliterix](https://github.com/wuwangzhang1216/abliterix)1.12.2 by Wangzhang Wu — Heretic-derived multi-objective Optuna with hybrid Mamba/attention support.**Heretic (upstream of abliterix):**[p-e-w/heretic](https://github.com/p-e-w/heretic)by Philipp Emanuel Weidmann.**Original abliteration concept:**Arditi et al. 2024 —[Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717).**NPBA / projected-abliteration:**grimjim 2025.**Safety-tax quantification:**Huang et al. 2025 (arXiv:2503.00555).**This release's pipeline, trial selection, leftover audit, and serve validate:**AEON-7.

##
[
](#license)
License

Apache 2.0 (inherited from Qwen/Qwen3.8-27B).

- Downloads last month
- -