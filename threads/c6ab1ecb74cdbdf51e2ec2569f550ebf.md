# @joshua_saxe
**Joshua Saxe**

Source: https://x.com/joshua_saxe/status/2081481614304149677?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mooncat_is (julia)

- ID: `2081245252904485128`
- URL: https://x.com/mooncat_is/status/2081245252904485128

I think there’s a shocking lack of imagination in a lot of the CEOs/influencers pushing open models rn.

This time next year there will be Mythos class models rampaging the internet hitting every rural hospital/city council/etc at once with crypto locker attacks.

> **Quoted reply chain (quote depth 1/20): @andy_l_jones/2081217471458201729**
>
> #### Q1 @andy_l_jones (andy jones)
>
> - ID: `2081217471458201729`
> - URL: https://x.com/andy_l_jones/status/2081217471458201729
>
> I think open source is <12 months behind the frontier, and the same security reaction you saw with Mythos/Fable will likely happen with open source sometime in the next year. 
>
> To my mind, the escape routes are  
>
> (1) Frontier models desensitize the security apparatus sufficiently that open source hitting the same levels doesn't spook folks. Could be by genuinely fixing a lot of the worst security issues a la Glasswing, could be by just folks familiarizing themselves and deciding they're not as worried as they were.
>
> (2) Convince decisionmakers that industry benefits to open source exceed the security costs. I think this is an easy case to make now but will be a much harder one after the first effective open-model-driven cyberattacks.
>
> (3) A research program that makes open source models as safe as closed models. This'd mean some combination of
>     (a) Suppressing the concerning capabilities during training
>     (b) Sensitizing the weights somehow so that adding those capabilities later is hard
>     (c) Developing assurances a model doesn't contain backdoors
>
> (3) seems hard but a lot of the things we've accomplished the last few years have seemed hard, and various groups have made inroads on all components of the above. Picking some examples: 
>
> (a) https://www.anthropic.com/research/off-switch-dual-use
> (b) https://arxiv.org/abs/2408.00761
> (c) https://www.microsoft.com/en-us/security/blog/2026/02/04/detecting-backdoored-language-models-at-scale/
>
>> **Quoted reply chain (quote depth 2/20): @tszzl/2081170506305433811**
>>
>> #### Q1 @woke8yearold (Aleph)
>>
>> - ID: `2081133953839173849`
>> - URL: https://x.com/woke8yearold/status/2081133953839173849
>>
>> I'm going to make a concrete prediction here. Open weights AI will prove to be genuinely dangerous and cause a bunch of disasters/be used for bad ends, which will vindicate everyone that warned about this possibility and discredit everyone else
>>
>> ---
>>
>> #### Q2 @tszzl (roon)
>>
>> - ID: `2081170506305433811`
>> - URL: https://x.com/tszzl/status/2081170506305433811
>>
>> @woke8yearold yep - there is no way to hold a consistent belief set where you’re agi pilled and pro open source and this has been obvious since ilya wrote this 2015 or whatever. enormous cope ensues
>>
---

### T2 @NoahLebovic (Noah Lebovic)

- ID: `2081277517709922501`
- URL: https://x.com/NoahLebovic/status/2081277517709922501

I don't think it's a lack of imagination. I also used to work at Anthropic, think trends will continue, and used to agree with this. But I've changed my mind and now disagree with this take.

Open models are already capable enough to do what you described. For example, I used Opus 4.6 to gain access to other folks medical records, hijack bank accounts, etc. back in February. GLM 5.1 is more capable than Opus 4.6 in most pentesting environments, and it came out in April.

Despite capable open-weight models existing, the sketchier folks I know are still using a Claude Code or Codex subscription for hacking. (Even well-resourced groups in other countries! They use the grey/black market of discounted Ant/OAI subscription tokens sold through resellers.) So I see most of the materialized risk here as still coming from Anthropic and OpenAI; safeguards aren't sufficient to stop a moderately dedicated actor.

The groups I know who are using open-weight models are legitimate offensive security companies. They won't break the rules to use subscription-based pricing, the open-weight models are more reliable in that they don't require specific jailbreaks nor hit classifiers, and the labs use massive partnerships or spend as a prereq for lowering classifiers/safeguards. I know of three legitimate groups running GLM 5.2 as their primary model.

That last part applies for Anthropic, too: I know of two instances where two different Anthropic GTM people used large comitted spend contracts as a prereq for lowering safeguards, and I directly witnessed one.

On the inside, I know the narrative and intent is genuinely about safety. But from the outside, Anthropic-the-system seems to be optimizing for revenue and control/power, isn't diffusing capabilities to defenders, and also doesn't have adequate safeguards to prevent misuse from dedicated bad actors.

As a result, I now lean towards a future where capable open models are freely available (at least for cyber, bio is harder); I don't trust Anthropic or other frontier labs to handle this sufficiently well without diffused capabilties given what I've seen so far.

---

### T3 @mooncat_is (julia)

- ID: `2081286920668160353`
- URL: https://x.com/mooncat_is/status/2081286920668160353

@NoahLebovic I think there’s a real problem with diffusing cyber capabilities to defenders. I guess if you assume a world where the open labs start releasing high cyber no bio models (which, okay but you want centralized life science research? The argument isn’t THAT different) then…

---

### T4 @mooncat_is (julia)

- ID: `2081287502078337337`
- URL: https://x.com/mooncat_is/status/2081287502078337337

@NoahLebovic that still leaves you in a world where eventually safeguards get better and open models get better and then the mass crypto locker happens

To say “things are worse elsewhere today, so them getting worse here won’t happen” is logically inconsistent and basically a “no they won’t”

---

### T5 @NoahLebovic (Noah Lebovic)

- ID: `2081314173330612544`
- URL: https://x.com/NoahLebovic/status/2081314173330612544

I think the raw capabilities for a lone wolf actor to cause massive harm are already here, and actual diffusion through Anthropic et al to the average defender (e.g. the community hospital in your example) has been slower than to the average bad actor.

In an ideal world, I'd prefer a closed model operating behind perfect safeguards at a perfect frontier lab with unlimited staffing/resources in a perfect country. But based on what I've seen so far, it's easier for me to imagine a future without the crypto locker scenario with open access to capabilities paired with an offensive (even kinetic!) response by governments to infra used by bad actors.

I lean this way for cyber because of the symmetry between offense and defense. Bio is harder because of its asymmetry, so I'm somewhere in the middle there.

---

### T6 @mooncat_is (julia)

- ID: `2081322223374123413`
- URL: https://x.com/mooncat_is/status/2081322223374123413

@NoahLebovic My point is basically that diffusion to bad actors worsens as open models get better, that the average good actor does not have an IT team, and that model access for defenders is a solvable policy problem, while unrestrained Mythos level open models is not.

---

### T7 @NoahLebovic (Noah Lebovic)

- ID: `2081329475158249751`
- URL: https://x.com/NoahLebovic/status/2081329475158249751

Gotcha. I largely agree, but I don't think the "model access for defenders" policy problem is trending towards being solved with closed models, which is why I lean towards open models – even at the Mythos level – being preferable here if the capabilities exist in the first place. (I'd prefer they didn't.)

As an aside, I think we're almost at Mythos-level open cyber models; Kimi K3 is pretty capable. If it responds like the last generation to RL on pentesting envs, it seems capable of surpassing Mythos as a specialised finetune.

---

### T8 @mooncat_is (julia)

- ID: `2081332596550631801`
- URL: https://x.com/mooncat_is/status/2081332596550631801

@NoahLebovic UK AISI suggests it’s behind. 

I agree at current capabilities open looks situationally more promising than policy. I think that dynamic changes as models get more dangerous, but I can see why you’d have different expectations.

---

### T9 @NoahLebovic (Noah Lebovic)

- ID: `2081338529918091667`
- URL: https://x.com/NoahLebovic/status/2081338529918091667

On the aside: while I love the UK AISI, I think they underelicited capabilities on Kimi K3.

Kimi K3 is a token inefficient model. The UK AISI's eval budget is 100M tokens (including cache hits), and scores don't always clearly plateau before 100M tokens. Given where it fell short – the final exploits – it seems possible that Kimi K3 with quintuple the budget may have perfomed much better. While I don't have access to raw Mythos to compare, Kimi K3 performed between Opus 4.8 and GPT 5.6 Sol on my pentesting eval (10 high-fidelity recreations of vulnerabilities in actual systems, including the aforementioned bank).

I still don't think it's a drop-in replacement, but it's a good base for more post-training.

---

### T10 @joshua_saxe (Joshua Saxe)

- ID: `2081481614304149677`
- URL: https://x.com/joshua_saxe/status/2081481614304149677

Wow, I so totally agree with your original post and commentary in this thread Noah!  I have the same question about AISI under eliciting via harness bias (did they reuse a harness they hill climbed with the closed models such that it was underfit/biased?).  Also, open weights vs closed in dangerous capabilities evals is apples and oranges given you can fine tune, distill, and quantize open weights
