# @IgalPines
**Igal Pines**

Source: https://x.com/igalpines/status/2108247811728835034?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @kunchenguid (Kun Chen)

- ID: `2108244512808243470`
- URL: https://x.com/kunchenguid/status/2108244512808243470

woke up to a hot discussion on testing :) many good points raised, but also a lot of confusion, both from people not reading the post and misinterpretations of it

let me dive into it deeper here:

1. "tests are for catching regression"

first, that's false. tests were very helpful for humans even in the first pass development. that's why we used to do TDD and it was genuinely useful for many years. seeing agents not inheriting this trait is already pretty interesting by itself to deserve digging deeper

secondly, the eval covered regression testing already. in the random sampled 44 subset, the existing test suite was disabled wholesale, and the agents caused no more regression than otherwise

it may sound counter-intuitive, but that's why sometimes we need to be willing to challenge previous assumptions, and think from first principles

2. "but bun did the whole rewrite largely because they had tests"

yes! that actually gets to the key point. bun's test suite was a massive asset carefully curated by humans to represent the desired behavior of the system

this eval is specifically about tests written by LLM's default behavior without human input. when you ask your agent to make a change, it will most likely write some tests without you asking. these are the tests i'm talking about

many project owners started being suspicious when they reviewed some of the tests. the point of my post here is to bring some quantified data so we aren't guessing

3. "LLMs write bad tests because your codebase is bad"

deepswe uses many good repos like fastapi. are you sure your codebases will be better maintained than fastapi?

that said, there's some truth to it - the structure and patterns in your codebase can influence how agents write tests for you. more to it later, but that's orthogonal to the point, because this is another form of human guidance

4. "but i'll do mutation testing and X, Y, Z to fix it"

sorry, you can't. mutation testing helps steer your test cases to be sensitive about changes, but the core problem is they can't distinguish intended vs unintended changes

when a test fails, and the test was previously written by your agents when no one asked for it, how do you know whether it's the test that's wrong, or the code breaking it? the agents can modify either the code or the test to fix the failure - which way does it go?

to judge that, there has to be another more trusted source of truth for what the desired behavior really is. the tests are just an intermediate representation of what the truth may be, but when it's written by LLMs autonomously, they aren't any more trusted than your implementation code

if your source of truth is simply tests written by agents that no one asked for or certified, you are in a pretty deep hole

for next step, i'm still waiting for my eval about e2e tests to finish. once i have that, i'll write more about concrete recommendations! stay tuned

> **Quoted reply chain (quote depth 1/20): @kunchenguid/2108030810691629403**
>
> #### Q1 @kunchenguid (Kun Chen)
>
> - ID: `2108030810691629403`
> - URL: https://x.com/kunchenguid/status/2108030810691629403
>
> ok it's official... AI-written unit tests and integration tests are empirically proven to be unhelpful. you should tell your agents to stop writing tests by themselves
>
> on the deepswe eval set, banning sonnet 5.5 high from writing any tests actually resulted in slightly higher success rate (non stat-sig), with less time and token spent (stat-sig). this is pretty hard empirical evidence
>
> across the tests that were written by the "tests allowed" baseline arm, 65% of them were unit tests, 35% were integration tests, neither bucket resulted in any improvement compared to not writing any tests at all
>
> i also picked a random sample of 44 tasks subset where i completely disabled executing even existing tests - it also did not affect success rate at all
>
> i spot checked many tests written in the baseline arm, and my intuition is that most tests are simply a repetition of the implementation
>
> agent-written tests do not add any value because both the implementation and the tests were simply the agent's interpretation of our intent. the tests aren't any more accurate than the implementation itself
>
> i suspect we can still extract some value from unit tests and integration tests if we describe them ourselves when we believe we can articulate our intent better through test cases than through requirements. but i have not proven this yet
>
> also worth noting, during deepswe eval the agent wrote almost no e2e tests (only 17, compared to 3000+ unit/integration tests written). so this analysis does not prove nor disprove the value of e2e tests - i will do another eval specifically for that
>
> ![image](https://pbs.twimg.com/media/HUE2QnpakAAmtGc.jpg?name=orig)
>
---

### T2 @IgalPines (Igal Pines)

- ID: `2108247811728835034`
- URL: https://x.com/IgalPines/status/2108247811728835034

Few thoughts:
- mutation testing can cover the unnecessary tests as well. You can generate a matrix with mutations killed and infer from that the importance of tests.

- The bun rewrite, to my understanding were e2e tests or blackbox tests observing the system from the outside.

- The same way that you perform a review in make no mistakes, you can pass the intent and let an agent do "the devil's advocate procedure", it works really well.

- Saying all of that, I'll add that agents are okayish at pure code tests and terrible at integration tests because they mock the shit out of the system. While I didn't test it empirically like you did, good guidance for tests and deterministic blocks for bad testing patterns, produce good results for me.

- But... Black box tests are the most important anyway. The others are nice to have. The challenge is how to test non functional requirements, that's where engineering comes.
