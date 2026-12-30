# The Distinction of Chiba and other PL

Source: https://x.com/lemonhxmoe/status/2044467997771788510?s=12
Author: @lemonhxmoe

---

2026-04-14

Let me reiterate: I am not here to deny the value of cutting-edge PLT research. Without the years of work by these researchers, I probably couldn't have built Chiba.

When I reopened Pierre Bourdieu's Distinction, what I saw was no longer the refined tastes of 1960s French bourgeoisie for coffee, gallery openings, and classical music, but rather the deepening, insurmountable chasm within today's technology community.

Bourdieu tells us: "taste" is never natural — it is a class marker. A cultural form is granted "noble" status not because it is functionally superior, but because it erects a wall of "inaccessible complexity," thereby completing the intellectual exile of the masses. In the art world, this manifests as an obsession with abstract symbols. In the programming world, it manifests as the frantic accumulation of PLT jargon.

So I began to scrutinize those functional primitives held up as divine revelation, and the academic aristocrats who live off them. I realized that so-called "higher-order abstraction" and "purity" are, at their core, nothing more than cultural capital monopolization in the digital age. By monopolizing "compiler education" — that Latin-like secret art — they have forcibly inserted a Rococo decorative aesthetic between the cold machine and the laboring programmer.

In this aesthetic con game called "advanced," Monad has become its medal of honor, and category theory its etiquette. Just as Bourdieu deconstructed bourgeois aesthetics, we too must deconstruct this academic arrogance. Because in the face of the bare-concrete reality of the machine, all false superiority that cannot be translated into machine instructions will ultimately crumble in a Brutalist aesthetic storm.

## Aesthetic Differences: Code as Heraldic Crest

Code has never been just logic — it is the class taste of the programmer.

You open a C programmer's repo and see meticulously aligned structs, hand-managed memory pools, every line carrying a stubborn symmetry — like the flying buttresses of a Gothic cathedral, every column with a structural reason for being. The classicist pursues "every stone bears weight." You may not like its clumsiness, but you cannot deny its honesty.

Then you open a Java project. Twenty layers of directories, eight abstract interfaces hiding a single if-else. Go is more direct — it just tells you: we don't need generics (then added them), we don't need exceptions (and still haven't). The nouveau riche taste is functional mediocrity — not seeking elegance, just utility; not fearing repetition, only deviation. It's a deliberate plainness, concealing a fear of complexity underneath.

Finally you open a Haskell project. Type signatures longer than function bodies. A JSON-handling function wrapped in three layers of Monad Transformers, ultimately doing the exact same thing as ten lines of Python — but it's "provably correct." The academic aristocracy indulges in an extraordinarily expensive formal aesthetic, detached from worldly labor. Code brevity is no longer about runtime efficiency; it's about projecting an air of "I don't need to worry about low-level performance."

The divide among these three aesthetics is not a divergence in technical approach — it is a divergence in class taste. The classicist's code smells of rust and solder. The nouveau riche's code smells of formaldehyde in a freshly renovated office. The academic aristocrat's code smells of parchment and oak bookshelves.

The problem is: the machine doesn't care about your taste. The CPU doesn't know how elegant your type signatures are. The registers don't care how many layers of Functor you used. When your program is finally translated into a stream of mov and jmp, all class markers are stripped bare. At that level, every piece of code is naked.

## Faux Aristocracy: When Industry Starts Playing Connoisseur

The languages of big corporations are in the midst of an awkward "cultural laundering."

TypeScript has been frantically introducing ever more complex type gymnastics — conditional types, mapped types, template literal types — until the type system itself became a Turing-complete language, programmers started "programming" at the type level, and the actual runtime logic became an afterthought. Rust obsessively implemented GATs, spent six years debating syntax, with the community erupting every few months into theological disputes about "whether to add higher-kinded types."

This is, at its core, the middle class's clumsy imitation of aristocratic life.

Just like a tycoon filling his living room with abstract paintings he doesn't truly understand, having his children learn piano not out of love for music but because "upper-class children all do." The fundamental motivation for introducing these features isn't to make code easier to write or programs faster to run — it's to announce to the world: "Hey, look, we too possess a certain 'sophisticated' taste for abstraction."

But Bourdieu said it long ago: imitation of taste is always clumsy. Aristocratic elegance is steeped, not purchased. Transplant Haskell's GATs into Rust and it won't magically become elegant — it'll just become a more complex borrow checker error message. Transplant a veneer of dependent types into TypeScript and it won't make your frontend code more reliable — it'll just add twenty incomprehensible lines to tsconfig.json.

The real problem isn't whether these features are good or bad in themselves. The problem is that the motivation for introducing them is social, not engineering. This is taste anxiety, not requirements anxiety.

## The Proliferation of Jargon: Terminology as Social Etiquette

Today's developer community has become a hypocritical masquerade ball.

Monad, Covariance, Algebraic Effect, Profunctor, Yoneda Lemma — these terms fly across tech forums and Twitter. A programmer tweets about how he refactored a CRUD app using Free Monads. Thirty replies below, not a single one asks "how much faster is it after refactoring?" — they're all debating whether the Free Monad implementation is "sufficiently polymorphic."

This is no longer technical discussion. This is social etiquette.

Bourdieu observed that when French high society discussed paintings in salons, the core purpose was not to understand art, but to confirm each other's class identity through the use of correct terminology. PLT community's forums serve the exact same function. If you can't casually drop a few category theory terms into conversation, you'll be regarded as an "unbaptized" boor — unworthy of participating in our programming language discussions; go finish your business logic first.

But look closely at those conversations and the actual informational content is pitifully thin. The bulk of discussion amounts to repeatedly confirming a known conclusion: Monads are good, side effects are bad, and if you disagree, it's because you don't understand. This circular reasoning is wrapped in exquisite terminology, making outsiders think it's some profound intellectual activity. In reality, it's no different from courtiers debating the curl direction of their wigs.

This terminological inflation masks an intellectual deflation. When a community needs ever more terms to express ever fewer ideas, it has already crossed from scholarship into theology.

## The Class Threshold of Knowledge

Why do most programmers find functional programming hard?

The standard answer: because it requires mathematical foundations, because the level of abstraction is higher, because it demands a different way of thinking. This is the answer the academic aristocrats love to give, because it implies an intellectual hierarchy — "You find it hard because you're not smart enough."

But the real answer is: because the elite class has consciously maintained an "asymmetry of compiler knowledge."

As someone who studied in the UK, I know full well: if I wanted to pursue PLT research, I'd need to apprentice myself at Glasgow, Edinburgh, or Cambridge. Not because there aren't smart people elsewhere, but because the production and certification of knowledge has been locked to a handful of nodes. You produced equally good work somewhere else? Doesn't matter — you lack credentials. Without those schools' endorsement, your papers won't be read by the right people, your compiler won't be cited by the right people.

And what these temples of knowledge do is replace the straightforward educational process — how instructions flow across silicon — with a kind of monastic practice around "logical truth." They don't teach you how the machine runs; they teach you how lambda calculus reduces. They don't teach you how to build the wheel; they only teach you how to genuflect before the wheel's perfect form. Compiler courses start with type theory in lecture one and still haven't touched a single machine instruction by the final lecture. Students graduate able to write beautiful type derivation proofs but unable to tell you what a function call looks like on the stack.

This educational deficit constitutes the deepest moat between programmer classes.

Just like the creator of Homebrew failing to invert a binary tree in a Google interview — programs we've built over years, used daily by tens of millions, somehow matter less than a ten-line interview question from HR? This isn't a competence problem. This is the evaluation system itself being hijacked by class taste. The line between "real computer science" and "mere engineering" isn't drawn by actual contribution to the world — it's drawn by whoever sits in an office in Glasgow.

## Isn't Monad Just an Abstract Factory?

This section will make a lot of people uncomfortable. But I'm going to say it anyway.

The so-called Free Monad is nothing more than an expensive interpreter pattern. You define an AST, hang an interpretation function on it, then tell everyone it's called "separating effects from description." Java programmers were doing this twenty years ago — they called it "Command pattern" plus "Strategy pattern." The only difference is Java programmers use interface while Haskell programmers use data and class — one wears a suit, the other wears a scholar's robe, doing the same job.

And that much-hyped Monad is essentially the FP world's "Abstract Factory." Its sole core function is "delaying computation and wrapping context." return puts a value in, >>= takes it out, processes it, and puts it back. When you strip away the mystical sugar coating of "a monoid in the category of endofunctors," you'll find it's the same as those nested Factory-Proxy-Adapter chains in Java — both exist to solve the same problem: the logical redundancy produced by the inability to face the physical machine directly.

FP people despise Java for being like an old woman's foot-binding cloth — long, smelly, and unwieldy. But let me ask: have these people never used online banking? That foot-binding code running on the JVM processes billions of dollars in transactions daily, never losing a cent because "the type signatures weren't elegant enough." Conversely, I've seen plenty of Haskell projects with type signatures pretty enough to frame, yet performance so poor they can't handle basic concurrent load.

A beautiful shroud or an ugly set of work clothes — which do you choose? The machine doesn't care about the fabric's pattern.

## Symbolism's Declaration of War on the Aristocracy

In the mid-nineteenth century, while European aristocrats were still debating the number of lace ruffles and fresco perspective techniques in their salons, a new contraption appeared: the camera.

This machine accomplished with chemistry and optics what aristocratic painters needed a decade of training to do — faithfully reproduce reality. It had no taste, no style, no academic pedigree. It simply recorded how light fell on objects. Yet this tasteless machine triggered an aesthetic earthquake. When "faithful reproduction" became something a machine could do, artists were forced to confront a fundamental question: what is left of art besides reproduction?

The result was the explosion of modern art. Impressionism, Fauvism, Abstract Expressionism, Minimalism — movement after movement, all sharing the same core: tear off the decoration, expose the structure.

Matisse painted a face in three strokes not because he couldn't paint detail, but because he believed detail was a lie. Le Corbusier built houses in raw concrete not because he couldn't afford marble, but because he believed structure itself was beauty. Mondrian compressed paintings to nothing but horizontal lines, vertical lines, and three primary colors not because his palette was broken, but because he was asking: what is the minimal structure that carries meaning?

The camera is to painting what AI code generation is to programming.

When AI can spit out a standard Monad Transformer implementation in three seconds, when it can effortlessly produce type signatures that would take you three papers to understand — those class moats built on knowledge barriers are drained overnight. "Do you know what a Profunctor is?" is no longer an identity-verification passphrase, because anyone can have AI explain it more clearly than you in five seconds.

Chiba is the programming language version of this movement. We replace the elaborate Monad-plus-type-gymnastics stack with delimited continuations, the way raw concrete replaces ornate carved beams. What is a continuation? It's "packaging up what comes next." It doesn't need category theory to define it, doesn't need type classes to wrap it. At the machine level, it's one stack slice and one jump. This savage directness makes those accustomed to deriving type rules in the climate-controlled ivory tower feel something close to a physical threat.

Let me state something here: during Chiba's bootstrapping process, the rate of AI-generated code was extremely high — almost no line-by-line human writing. It's not like I've never written Haskell — but the AI-assisted generation rate for Haskell code is actually far lower than for Chiba. Why? Because those elaborate type gymnastics confuse AI too. When your language is so complex that even machines struggle to generate correct code, you really should stop and ask: who exactly is this complexity serving?

## Chiba: Reshaping the Aesthetics of the Skeleton

What Chiba wants to reshape is an "anatomical" aesthetic.

Beauty should not reside in the decorative layer, but in the structural layer. Not in the marble veneer's grain, but in the rebar alignment of load-bearing walls. Not in the elegant arc of a type signature, but in the precise alignment of stack frame layouts.

A language that can directly touch registers. A compiler that can precisely control stack frames. A toolchain transparent from source code all the way to syscall. Its structure itself is the highest form of art. This aesthetic is austere, naked, metallic. It doesn't try to please. It doesn't pretend to be more civilized than the machine. It simply exposes the skeleton of computation as it is, and lets you decide: where this bone should go.

Tadao Ando's exposed-concrete buildings have not an inch of superfluous decoration. You walk into the Church of the Light and see nothing but a cross-shaped slit in the concrete wall, sunlight streaming in from outside. No stained glass, no sculptures, no murals. But that light is more powerful than any ornament.

This is what Chiba pursues. Delimited continuations are that slit — the smallest, most direct incision in control flow, yet allowing all complex control patterns to stream through. Row polymorphism is that concrete wall — its surface rough and exposed, yet precisely bearing the weight of every field. Inline assembly is the rebar — you don't see it normally, but when needed, you can reach in and touch it directly, confirm it's there, confirm you placed it.

While the entire FP world marches toward Rococo — more type layers, more abstraction layers, more decorative layers — Chiba chooses to walk in the opposite direction. Strip everything away until only the skeleton remains. Then see if that skeleton can stand on its own.

## Finale: To the Agdas of the World — That Expensive Vase

If a program can't respond within 20ms, can't run as smoothly as C, then no matter how "provably correct" it is in logic, it's nothing more than an ornate vase.

AWS's IAM policy engine was formally verified using Lean4. Once the proof was complete, they immediately began rewriting it in C++.

This deserves chewing over. The world's most resource-rich cloud computing company used the most advanced theorem prover to verify its most critical security policies — then turned around and rewrote the whole thing in C++. Why? Because Lean4's performance couldn't handle production load. Code that was logically impeccable couldn't stand on its feet physically.

Just like Agda's suffocatingly exquisite type derivations — every proof flawless, every term with its category-theoretic interpretation, gleaming in the ivory tower's display case. But they can't take a single step in the mud of the real world. You can't write a database in Agda. You can't write a filesystem in Coq. You can't even handle a moderately complex web request in Idris, because the first IO operation will inflate your compile time to something unbearable.

These languages are vases. Exquisite, expensive, worth admiring vases. But a vase's destiny is to sit on the mantelpiece. You won't drink water from it, much less plow a field with it.

Chiba doesn't want to be a vase. Chiba wants to be that rough clay bowl — heavy in the hand, able to hold rice on the table, and if it breaks on the floor, so be it, fire another one. It doesn't pursue a perfect glaze, doesn't pursue an airtight formal proof, only pursues one thing: it works.

Code is meant to run, not to be enshrined.
