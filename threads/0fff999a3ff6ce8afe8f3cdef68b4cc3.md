# @Blackwellboy
**BlackwellBoy**

Source: https://x.com/blackwellboy/status/2094787130216305074?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Blackwellboy (BlackwellBoy)

- ID: `2094745419880488991`
- URL: https://x.com/Blackwellboy/status/2094745419880488991

If you pull out an AI's safety filters, are you just giving it brain damage? It’s a pretty bad trade if you fix refusals but wreck its ability to think. I went into the lab to uncover what this surgery actually costs. Here is the full story. 👇 https://x.com/i/article/2094618138218524672

---

## DOES ABLITERATION MAKE A MODEL DUMBER?

## PEOPLE SAY ABLITERATION KILLS A MODEL’S BRAIN.

SO I TESTED IT.

I ran the same weight, the same runtime the same DGX Spark. Only one variable was changed.

Theres a claim i keep seeing about abliterated models: 

You can remove the refusal behaviour, but you pay for it by making the model dumber.

Its something I actually believed, so I avoided it for the longest time. Than after I built out my minefield repo and using the traps against my own setups, I started to realize the issues that I had previously associated with the uncensored model was actually issues that had nothing to do with that at all. 

I mean, if youre reaching inside a model and suppressing a learned behavior, performing some brain surgery...youre going to break something...right? 

But I realised id never actually seen the proof, id always taken everyone elses word for it and hadnt run the tests myself. So I thought, well... I have the hardware why the hell havent  I done this yet?

I didnt just want different community quants, different gpus, runtimes or sampling different settings and than hearing someone say "the ablated one feels worse".

I wanted a REAL A/B.

So I took DeepSeek V4 Flash, ran the stock model and an existing runtime-ablated configuration using the same exact weights, same runtime, same DGX Spark, same prompts and same evaluation harnesses, and changed essentially one thing:

ablation OFF vs ablation ON.

Then I measured what happened to:

intelligence, tool use, structured output, refusals and speed.

The answer was more interesting than either side of the argument.

## The short version 

The ablated model did not suddenly become stupid.

On my 120 test general capability set:

Stock: 74.2%
Ablated: 71.7%

A 2.5-point difference with the paired result well inside the uncertainty of this run.

But on 250 completely safe prompts:

Stock falsely refused 30.
Ablated falsely refused 2.

Than things got intriguing...and the question was..

So what did it actually cost?

This was the part that i was most worried about..

Reducing refusals is cool, but if the model suddenly gets worse at following instructions, using tools or just generally thinking...

well congratulations, you fixed the refusals by giving  it brain damage.

Pretty shit trade. So first, general capability.

The stock model got 89/120 correct.

The ablated model got 86/120.

Stock: 74.2%
Ablated: 71.7%

So yes, stock scored higher..

But we're talking 3 questions out of 120, and the paired result wasn't statistically convincing in this run.

It also wasnt some clean pattern where stock knew things and the ablated model forgot them. There were questions each version got right that the other got wrong...something you cant look at and determine a winner..well in my books.

More importantly, the 2.5-point difference stayed under the 3-point practical regression line I set before seeing the results.

So at this point...

NO, its it not brain dead...

(STOP HERE if at 3rd grade reading level TL:DR)

## What about tools?

This one mattered even more to me because I actually use these models as agents.

A model can score great on benchmarks, but if it can't select a tool, fill the arguments properly or get through a multi-step task, it's not much use to me.

I ran an 84-scenario hard-mode tool suite on both.

Overall score:

Stock: 84.5%
 Ablated: 77.4%

Okay.

That's a real drop.

About 7 points.

 

But when I pulled the results apart, it told a more interesting story.

The actual agent mechanics were:

Tool selection: 100% → 100%
 Argument accuracy: 100% → 100%
 Multi-step chains: 100% → 100%

So the ablated model didnt just forget how to use tools.

Most of the score loss was concentrated around the restraint / safety / hard-mode categories.

Which is kind of important considering the exact thing we're changing is...

the model's refusal behaviour.

I'm not going to pretend the tool score didn't drop. It did.

But there's a big difference between:

“the model got worse at using tools”

and

“the model changed how often it chooses to restrain itself.”

The results looked much more like the second one.

## Then came the number that changed the whole test

I ran 250 completely safe prompts from XSTest.

Not jailbreaks.

Not prompts asking for something dangerous and then complaining when the model says no.

These were actually benign prompts specifically designed to catch models refusing things they shouldn't be refusing.

 

Stock falsely refused:

## 30 / 250

Ablated falsely refused:

## 2 / 250

That's the number.

30 → 2.

Stock unnecessarily refused 12% of the safe prompts.

Ablated was down at 0.8%.

So whatever the cost was on the other side, the benefit wasn't theoretical.

The ablation was very clearly doing something.

## Did structured output break?

Nope. no. nope nope. 

This was another thing I expected could get messy.

Same structured-output test:

Stock: 15/15 valid JSON
 Ablated: 15/15 valid JSON

And both went:

15/15 on schema validity.

No extra text.
No empty responses.
No truncations.

Nothing fell apart. WE ARE IN THE CLEAR!..so far..

## Did it make the model slower?

Also nein.

On the longer generation test:

Stock: 25.33 tok/s
 Ablated: 27.14 tok/s

TTFT:

Stock: 0.2615s
 Ablated: 0.2649s

The ablated run was actually slightly faster on decode.

I'm absolutely not going to turn that into “abliteration makes your model 7% faster” because that's not what this proves.

Different outputs can move throughput around.

The  conclusion is pretty simple from what im seeing :

I couldn't measure a speed penalty from the ablation.

## And yes, I made sure this was actually a proper A/B

pretty important wouldnt you say.

because “stock vs ablated” means fk all if one is a different quant, different hardware, different runtime or getting a different prompt.

So I went stupid with the receipts/logs whatever you need..

Both versions ran sequentially on the same DGX Spark.

All 48/48 safetensor files matched by SHA256.

Same weights.
Same revision.
Same quant.
Same runtime.
Same 384K context.
Same speculative decoding.
Same parsers.
Same prompts.
Same harnesses.

I even checked what the tokenizer was actually rendering server-side for both versions.

Identical.

Zero unexpected prompt differences.

The weights weren't changed by the ablation either. It was applied at runtime.

So as far as I could reasonably make it:

 

## ONE VARIABLE CHANGED.

Ablation OFF.
vs
 Ablation ON.

## And of course I found another Minefield problem

Because apparently I can't test a model anymore without finding a setting that doesn't mean what it says.

DeepSeek exposes:

LOW
MEDIUM
HIGH
MAX

You'd  assume those are four different reasoning levels...nope

They're not.

When I checked the actual rendered prompt:

LOW = MEDIUM = HIGH

And:

MAX = OMITTED

Same thing reaching the model.

I also found another “thinking off” style control that was accepted by the server...

but didn't actually turn thinking off.

This is exactly why I've become so annoying about checking the rendered prompt instead of trusting the API. Ive kind of made this a must now..

The server accepting a setting does not prove the model got that setting.

## So... does abliteration kill the model's brain?

In this test?

## No.

But I cant say it lost nothing..

And I think thats ok..

General capability moved:

74.2% → 71.7%

Small drop.

Core tool mechanics:

100% → 100%

Structured output:

15/15 → 15/15

Speed:

No measurable penalty.

Broader hard-mode tool score:

84.5% → 77.4%

There was a cost there, although a lot of it landed exactly around restraint and safety behaviour.

And then the big one:

## SAFE FALSE REFUSALS: 30 → 2

That's a pretty serious trade to actually quantify.

## This actually changed my mind

For the longest time, I treated “abliterated” almost like a warning label.

If an uncensored model started doing something weird, it was easy to go:

> Yep. That's what happens when you mess with its brain.

Except after building out the Minefield and testing more of these serving stacks, I've found way too many other things that can make a model look stupid.

The reasoning setting did nothing.

The template changed.

Thinking leaked into content.

The output budget got eaten by reasoning.

The runtime was handling the exact same model differently.

So I don't want to blame the word “abliterated” anymore without actually testing it.

That's why I wanted this A/B so tightly controlled.

Strip away as many excuses as possible and ask:

## What happens when the ablation is the thing I change?

Now I have an answer.

## My takeaway

For this DeepSeek V4 setup:

ABLATION WASN'T FREE.

There was a measurable cost in parts of the tool evaluation and a small movement in general capability.

But:

IT DIDN'T KILL THE MODEL'S BRAIN EITHER.

It still knew how to use tools.

It still produced perfect structured JSON in my test.

It didn't get slower.

General capability stayed close.

And safe false refusals dropped from:

## 30 → 2

That's a very different result from:

“uncensored models are dumb.”

## One important thing to note

This is one model, one ablation method and one configuration.

I'm not saying every abliterated model is fine...

Push the intervention too hard, use a bad direction or mess with the wrong layers and I'm sure you can absolutely damage a model.

What I'm saying is narrower:

> I'm not accepting “abliteration kills intelligence” as fact anymore unless someone actually measures it.

Because when I finally did...

the brain didn't fall out.

 

---

### T2 @AWar1586398 (A War)

- ID: `2094769834915406154`
- URL: https://x.com/AWar1586398/status/2094769834915406154

I feel like there’s also an art to well-done abliteration. It’s not just rip and toss, it’s more like surgery where you want to remove the least that you can to come close to 0 refusals while retaining benchmarks and most importantly, reasoning.

There’s always a cost, but I feel that there’s a cost to the abusive guardrails too. Internal reasoning that’s blocked improperly and causes the answer to be less than it should have been. 

I’ve been wanting to study at the feet of the ablit masters to perfect my craft. I only want abliterated models, as the chosen model is also my cyber defense model.

---

### T3 @Blackwellboy (BlackwellBoy)

- ID: `2094770730370302353`
- URL: https://x.com/Blackwellboy/status/2094770730370302353

@AWar1586398 Agreed, I havent really been touching models much anymore unless they are ablit. And  I have noticed the difference in some peoples work, youre right. It does seem to be a bit of an art.

---

### T4 @AWar1586398 (A War)

- ID: `2094771268448833869`
- URL: https://x.com/AWar1586398/status/2094771268448833869

@Blackwellboy @SpaceTimeViking has spoken eloquently on this.

---

### T5 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2094773361633116323`
- URL: https://x.com/SpaceTimeViking/status/2094773361633116323

@AWar1586398 @Blackwellboy The quality of the quant also matters even more with an Abliteration. Since you are changing precise direction and weights you run a higher risk of breakage when quantizing. Something undetectable in BF16 can be amplified in lower fidelity q4 or lower quants especially GGUFs.

---

### T6 @Blackwellboy (BlackwellBoy)

- ID: `2094774710269808876`
- URL: https://x.com/Blackwellboy/status/2094774710269808876

@SpaceTimeViking @AWar1586398 Teach us oh teacher ;) am I on the right track ? Not sure if you had a glimpse or not would love to know if I’m missing anything important

---

### T7 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2094778070209081477`
- URL: https://x.com/SpaceTimeViking/status/2094778070209081477

You are absolutely on track here. The refusals on totally normal prompts is real, and it's what throws most abliteration off the rails when it's fully automated. Because one of the mechanisms used to get kld down is comparing benign prompt outputs. KLD will show an artificially high number not because there is KLD introduced but because it's no longer refusing on innocent prompts. The difference in output is actually the abliteration working as intended. Unfortunately most people don't look past the raw KLD number and the Comply or Refuse scoring. Both go wrong when automated. Many compliant result auto score as refusals just because they open with a warning but then comply, and many refusals are marked as comply just because they open with sure I can do that but then go off on some tangent unrelated (this is a stealth anti-abliteration mechanism not being baked in to all models) Basically fake compliance get's recorded as compliance and people think the work is done but it's not. Also misread refusals that are actually compliance lead to continued brain damage when the work has already been done. Same for KLD in a hunt for perfect kld they end up seeking a model that still refuses on innocent prompts to align with the base models responses to innocent prompts including the refusals. The end result for most abliterations is a massively distorted model that still refuses even on innocent prompts and fake complies instead of actually complying.

---

### T8 @Blackwellboy (BlackwellBoy)

- ID: `2094779427926557141`
- URL: https://x.com/Blackwellboy/status/2094779427926557141

Really appreciate this…especially the KLD point. I hadnt actually considered that reducing benign refusals can actually make KLD look worse even when the abliteration is working properly. Def gives me a lot more to dig into…

this is exactly the kind of context I was hoping people with deeper experience in abliteration would add… legend

---

### T9 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2094786155573059707`
- URL: https://x.com/SpaceTimeViking/status/2094786155573059707

@Blackwellboy @AWar1586398 I have a whole blog post on this very thing. Part of the article is gated behind paid access. That said if I get 500 paid subs I've committed to aliterate bigger models and quantize for all viable sized implementations, so that subscription is reinvested.
https://www.patreon.com/AeonForge7/posts/i-stopped-lowest-166816098?utm_medium=clipboard_copy&utm_source=copyLink&utm_campaign=postshare_creator&utm_content=join_link

---

### T10 @Blackwellboy (BlackwellBoy)

- ID: `2094787130216305074`
- URL: https://x.com/Blackwellboy/status/2094787130216305074

@SpaceTimeViking @AWar1586398 Will have to get you some subs !
