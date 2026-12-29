# Summary

论文《组织智能》由Imas、Koh、Legg合著，以能力与协调相区分：人类能力供给固定形成稀缺租金，AI按算力复制使租金消失；互补人类构成马赛克智能，可胜过更强的单个AI。企业最优规模只取决于平均协调力：弱AGI压低工资而就业不减，超协作AI聚成单一巨型AI企业。人类协调优势可弥补任务劣势；替代在企业内渐进、企业间骤变，基准应补组织层面数据。

Source: https://arxiv.org/pdf/2611.05417


---

                                                                 ORGANIZING INTELLIGENCE

                                                             Alex Imas*             Andrew Koh*                Shane Legg
                                                                                   Google DeepMind


                                                                                  October 31, 2026
arXiv:2611.05417v1 [econ.TH] 31 Oct 2026




                                                                                          Abstract

                                                     When will advances in AI lead to economic transformation? We develop a
                                                 model of how intelligence, the ability to achieve goals, matters for organizations,
                                                 the key unit of economic production. Agents (human or AI) with multidimen-
                                                 sional capabilities sort endogenously into competing firms. A firm’s productivity
                                                 depends on its agents’ capabilities; we distinguish competence, which shifts pro-
                                                 ductivity levels, from coordination, which governs how productivity scales with
                                                 size. Two differences between AI and humans drive transformation: AI expertise
                                                 is reproducible while humans’ are in fixed supply, and AIs may not face the same
                                                 human limits on coordination. We analyze how equilibrium market structure,
                                                 productivity, employment, and wages evolve as AI capabilities improve. When
                                                 AI is more capable than the average human, organizations of complementary
                                                 humans can nonetheless outperform AI. Increases in AI competence can change
                                                 the composition of workers within firms and decrease firm size. As AI coordi-
                                                 nation improves, however, this can break the Coasean ceiling on firm size and
                                                 the market structure undergoes a phase transition toward large, concentrated
                                                 AI-heavy firms. Changes in human employment are gradual when AI displaces
                                                 workers within mixed human-AI firms, or sudden when AI firms outcompete
                                                 human firms. We decompose wage changes into a technology effect, which changes
                                                 the value of humans within existing firms, and a reorganization effect as firms adjust
                                                 size and composition. Reorganization can reverse the technology effect on wages.


                                              * Lead authors with equal contribution listed in alphabetical order; emails: imasa@google.com and
                                           andrewkoh@google.com. Imas is also affiliated with The University of Chicago; Koh is also affiliated
                                           with Columbia University.
                                           We thank Allan Dafoe, Matt Elliott, Joshua Gans, Gillian Hadfield, Jacopo Perego, Andrea Prat, Eduard
                                           Talamas, Phil Trammell, and Birger Wernerfelt for helpful conversations and suggestions. We also
                                           thank Pedro Aldighieri for superb research assistance. Various AI systems were used for assisting with
                                           mathematical arguments as well as proofreading for consistency and clarity.
                                           The paper expresses the views of the individual authors and does not necessarily reflect those of their
                                           affiliated institutions. This research is intended solely for academic discussion and does not represent
                                           corporate forecasts, product roadmaps, or empirical statements regarding Google’s current or future
                                           operations.
                                         1 INTRODUCTION

When will AI transform the economy? What kinds of firms will emerge, and what will
happen to the returns to human expertise and to wages? We develop a model of how
the capabilities of human and artificial intelligence interact with economic forces to
jointly determine the composition and size of firms, surplus, and human wages. We
model intelligence as the ‘ability to achieve goals’ (Legg and Hutter, 2007). This has
typically been measured through isolated benchmarks that evaluate a single agent
in isolation. But the economically relevant unit is the organization that competes in
equilibrium under the forces of supply and demand (Samuelson, 1948).
Economic models often treat new technology either as a tool that makes workers more
productive or as a factor that substitutes for humans task-by-task. But AI is different
in three conceptually important ways. First, human capabilities are fixed, which can
generate Ricardian scarcity rents in the form of higher wages for increasing expertise;
by contrast, AI capabilities can be copied at the cost of compute which eliminates these
rents. Second, human capabilities differ in jaggedness across people while copies of AI
models overlap in their jaggedness; sorting heterogeneous workers into organizations
creates what we call mosaic intelligence, such that human teams can out-compete
more competent AI. Finally, unlike machines of the past that had to operate within
human firms, AI agents can coordinate directly with one another to form standalone
organizations. This can lead to rich non-monotonicities in market structure as AI
capabilities increase.
We build a simple theoretical model incorporating those three features to formally
characterize potential economic scenarios.1 For instance, as AI models become more
competent at specific tasks, firms might first shrink as human managers can do more
with AI agents. But past a coordination threshold, AI can break the Coasean ceiling
and trigger a sudden phase transition toward a giant AI firm. Beyond this ceiling, firm
sizes start to shrink continuously once again as fewer AI agents suffice to produce
enough output to saturate the market.
In our model, each human and machine is endowed with a multidimensional capa-
bility profile. Multidimensionality captures an agent’s ability to achieve goals across
different domains.2 Such agents—both human and machine—sort into firms whose
output depends on both size, or how many workers the firm employs, and composi-

    1As we take pains to emphasize throughout the paper, these scenarios are not empirical forecasts

but outcomes based on the model’s assumptions.
    2 See, e.g., Dell’Acqua et al. (2026); Gans (2026).



                                                      1
tion of the capabilities of its constituent members. A central distinction is between
competence, which captures domain-specific capabilities such as robotics, writing, or
logical reasoning, and coordination, which captures capabilities that allow agents to
work better with each other. This might comprise a better understanding of norms,
reduced communication costs, reduced agency frictions, and so on. A firm with more
competent agents enjoys a level shift in output. A firm with more cooperative agents,
on the other hand, enjoys better returns to scaling—it can function better as the orga-
nization grows in size. In equilibrium, human and AI agents endogenously sort into
competitive firms that serve a downstream market.3
How does the equilibrium market structure change as AI systems improve? Where are
humans employed and how much do they get paid? This hinges on the direction of
improvement, and whether specific capability thresholds are crossed. Our framework
helps rationalize the why the rapid increases in AI capabilities across a wide array
of domains can be accompanied by relatively little economic transformation. While
current AI models are beginning to match or exceed human performance across many
domains, they are still fairly poor at coordinating. Indeed, today’s labor market reflects
such capabilities: no big effects on employment or market structure, but leaner startups,
flatter org charts, and steady or rising demand for experienced managers who can
direct complex work across teams.4 By taking seriously the endogenous organization
of firms at different scales, our model makes nuanced and rich predictions on how
different directions of AI improvements will shape surplus, employment, and wages
and, in so doing, clarifies what it would take for economic transformation.


                              2 AN ILLUSTRATIVE EXAMPLE

Before turning to the general model, we build up a simple and concrete economy
step-by-step to illustrate the key mechanisms of the paper.




    3 Our equilibrium concept requires that every industry is competitive: producers and workers take

the offered prices and wages as given, active firms break even, no feasible entry is profitable, and
markets clear. Moreover, no entrant can profitably reorganize the industry under another competitive
continuation while making all workers and consumers weakly better off (via transfers). This will allow
us to make clear predictions on how the economy might transition between fragmented industries
(with infinitesimal firms), concentrated industries (with large firms), and mixtures thereof. In special
cases with ‘interior’ firms, our equilibrium concept coincides with competitive equilibrium.
    4 For superhuman capabilities see Jumper et al. (2021); Kwa et al. (2025); for muted economic effects

see Yotzov et al. (2026).


                                                   2
2.1 The economy. Each worker (human or AI) brings capability vector
y = (y1 , y2 , y∗ ), combining two productive task skills—coding y1 and writing
y2 —with a coordination capability y∗ . Let H denote the human population of
NH = 14 workers across three roles (Table 1). Coders and writers are mirror-image
specialists: each excels in one domain and struggles in the other. Coordinators are
weak at both tasks but excel at facilitating cooperation across people. Any person
who stays out of production takes an outside option worth w = 1/4. AI enters
in Section 2.3: firms can run any number of copies of an AI agent with profile
y M = (y1M , y2M , y∗M ) at a compute cost of r = 1 per copy.

                       Role             Task skills      Coordination       Supply
                       Coder                9, 1               3/4             6
                       Writer               1, 9               3/4             6
                       Coordinator          1, 1               0.97            2

Table 1: Capabilities of agents in the economy. Task skills report coding y1 first and
writing y2 .

Competence. Competence governs how much output a firm produces per worker at a
given size. A firm’s competence L is the harmonic mean of its members’ average skills
(ȳ1 , ȳ2 ) (Kremer, 1993; Jones, 2011):5

                                                     2
                                         L=                  .
                                               1/ȳ1 + 1/ȳ2

Figure 1(a) plots this aggregator in skill space. Each curved contour traces skill pairs
that deliver the same competence. Because the harmonic mean penalizes bottlenecks,
a firm is held back by its weaker domain: solo coders and solo writers sit near opposite
axes on a low contour (9/5 = 1.8) despite excelling at one task, while a coordinator
working alone sits on the lowest contour (1). Scored in isolation without complemen-
tary sorting across people, the human population averages standalone competence
and coordination
                        1                                                1
                              L(y1i , y2i ) ≈ 1.69             ȳ∗H =          yi∗ ≈ 0.78.
                       NH i∑                                            NH i∑
              L̄ H =                                     and
                           ∈H                                               ∈H


   5The harmonic mean corresponds to a symmetric constant-elasticity-of-substitution aggregator
                  ρ 1/ρ
L = 12 ȳ1 + 21 ȳ2
          ρ
                         with ρ = −1, giving an elasticity of substitution of 1/2. Following Kremer (1993)
on complementary O-ring production tasks and Jones (2011) on weak links in intermediate inputs, an
elasticity strictly below unity ensures that shortfalls in any essential domain bottleneck output without
introducing strict Leontief kinks; see also Aghion et al. (2019).


                                                     3
                  (a) Capability envelope vs. competence                                                   (b) Scale and firm size
                                                                                                                                           supercooperative

                                                                                           20
          9       writer
                                                                                                                                           higher
                                                                                                                                           coordination




                                                                       output per worker
                                                                                           15
writing




                                    coder–writer team
          5
                                                                                           10                                              coder–writer
                      capability                                                                                                           team
                    envelope E(H)                        L=5

                                                                                            5
                                                 coder
                                                         L = 9=5                                                                           coders only
          1
              coordinator                                L=1

                                                                                            0
              1                 5                  9                                            1                6      16.5        50    100
                                    coding                                                               firm size (workers, log scale)



                      Figure 1: The capability envelope, competence, and firm scale.

Coordination and firm size. Coordination governs how productivity changes as a firm
adds workers. As Coase famously asked, why doesn’t one giant firm employ everyone?
Larger firms divide work more finely, lifting output per worker, yet each person must
also coordinate across more colleagues. Bounded human cognition and scarce attention
mean that information degrades across handoffs and key details go unheeded (Simon,
1947, 1971; Marschak and Radner, 1972); incentives across individuals also diverge as
group size grows (Williamson, 1967; Holmström, 1982; Becker and Murphy, 1992).
Consider a team building and documenting a software product. Two people working
side by side can hold the full design in mind and resolve mismatches immediately. But
expand that team to twenty people split across subteams, and members spend more
time in meetings, meaning gets lost in handoffs, and subteams drift toward individual
goals rather than the team’s mission, i.e., misaligned incentives. Classic span-of-
control theory formalizes how finite managerial attention bounds firm size through
these limits to coordination (Kaldor, 1934; Williamson, 1967; Calvo and Wellisz, 1978;
Lucas, 1978; Qian, 1994). Garicano (2000) shows how hierarchies solve this issue by
economizing on scarce attention by routing tasks within the firm.
Output per worker F/m in a firm of m workers combines these forces:

                           F               (1+ m )                  1                                                     7
                                 L × |eϕm/{z
                             = |{z}             }  × (1 + m)ȳ∗ ×                                                where ϕ = .
                           m                         | {z } 1 + m                                                         4
                               Firm dividing work    building on
                                                                  | {z }
                                comp.                                                                  split
                                                                   colleagues
                                                                                                    attention




                                                                      4
Dividing work raises productivity quickly at small scale and then levels off. Mean-
while, each worker builds on colleagues’ output at rate (1 + m)ȳ∗ , governed by the
firm’s average coordination ȳ∗ , while attention is strained in proportion to 1/(1 + m).
Of course this specification is a little ‘ad hoc’ but it will make the numbers concrete;
our main model will impose more general assumptions on how the capabilities of
individual workers matter for firm scaling.
Whenever ȳ∗ < 1, bounded attention and potential misalignment eventually outweigh
what each additional worker contributes to colleagues. At small scale, the steep gains
from dividing work dominate that net coordination friction, so output per worker
rises initially. Once division-of-labor gains level off, coordination friction takes over.
Given these forces, output per worker peaks at the firm’s best size

                                                 ϕ
                                 m∗ (ȳ∗ ) =           − 1,
                                               1 − ȳ∗

and declines thereafter (Figure 1(b)). The key takeaway here is that higher competence
shifts the level of the curve up while leaving best size unchanged, whereas better
coordination increases returns to scaling, shifting best size to the right—the optimal
size of the firm increases with coordination.
When ȳ∗ > 1, the gains from building on colleagues’ work exceed the losses from
splitting attention. Output per worker rises continuously with firm size rather than
peaking and turning down (the dashed curve in Figure 1(b)); a larger firm always
produces more per worker than a smaller one. For instance, Radner (1993) shows that
organizing information processing efficiently within the firm can generate increasing
returns to scale (see also Bolton and Dewatripont (1994)). There might also be infor-
mational economies of scale in which knowledge and ideas can be shared across the
organization Wilson (1975). We call capability above this threshold supercooperative.
Human organizations run into decreasing returns for at least three reasons. First,
human attention and memory are finite, creating constraints on the ability of agents to
coordinate (Simon, 1971; Brooks, 1975). Second, much of human knowledge is tacit
(Polanyi, 1966), passing work from one person to another compresses rich internal
context into lossy summaries (Graeber et al., 2026). Third, individual humans have
private career concerns with their own objective functions, so incentive misalignment
can compound with scale (Holmström, 1982).
Reproducible AI agents need not share these constraints and frictions. Copies of a
single model share identical weights and representations, can pass complete working
state—entire codebases, intermediate derivations, and full context windows—without

                                               5
lossy translation, and execute a common objective. In large-scale software engineering
or automated scientific discovery, thousands of parallel instances can explore distinct
branches simultaneously while sharing verified state in real time. Whether and when
AI crosses ȳ∗ = 1 is an empirical question (see Ord, 2026, for some early experiments).
Markets and equilibrium. Firms sell output into competitive markets with inverse
demand                                           
                                               Q
                            P( Q) = 0.3 1 −         ,
                                             200N
where Q is total market output and N measures market size.6 Our economy comprises
two markets: a deep market (N → ∞), where Q/(200N ) → 0 so buyers absorb any
finite quantity at price 0.3, and a niche market (N = 1), where buyer willingness to pay
falls to zero at Q = 200 so finite market size can cap how large a firm grows. In our
equilibrium concept (to be specified later) active firms break even, no entrant can earn
positive profit, and competition selects the industry structure (collection of firms) that
maximizes total surplus.7 Each worker’s equilibrium wage equals the shadow value
of how much she contributes to total surplus.


2.2 A sequence of human-only economies. Before we introduce AI, we will showcase
our model through a sequence of increasingly complex human economies.
One human type. We begin with one human type with just six coders. Humans can
work in either market, so all output sells into the deep market where demand holds
price at 0.3, leaving the niche market unserved for now. Weak writing holds a coder’s
competence low at 9/5 = 1.8 (Figure 1(a)), while human coordination (3/4) places
best firm size at 6 (the bottom curve in Figure 1(b)). Grouping all six coders into a
single firm lets them divide work and produce 5.0 per person (29.8 in total), compared
with 3.6 per person (21.8 in total) working alone as solo contractors. Yet coordination
strictly caps firm size: if twice as many coders entered, in equilibrium they would
split into two separate firms of six producing 59.5 in total (5.0 per coder) rather than
merging into one twelve-person firm producing 57.2 in total (4.8 per coder), where
coordination friction outweighs division of labor, as shown along the coders-only
curve in Figure 1(b).
Because consumers in the deep market want far more output than six coders can

   6 Units of output are normalized so that running one AI copy costs r = 1; wages and outside options

are measured in the same units.
    7We will allow for non-integer firms to convexify the economy which guarantees the existence of an

equilibrium; see the main model for a discussion.


                                                  6
supply, each coder commands a substantial wage premium—1.49, or roughly six times
her outside option (Figure 2(b)). The basic takeaway here is that coordination caps
how large a firm can grow and that fixed human supply turns scarce talent into a
substantial wage premium over the outside option.
Two human types: mosaic intelligence. Now add the six writers, whose skills mirror
coders in reverse. Each coder and each writer has the same low scalar competence
L = 1.8, so averaging their standalone L scores still leaves 1.8, e.g., if they were in a
single-human freelance firm. Organizations allow agents to sort across complementary
roles rather than operating in isolation. For any collection of agents A—human work-
ers, specialized AI models, or mixed human–AI teams—define its capability envelope as
the closed convex hull of individual capability vectors,

                               E (A) = conv{yi : i ∈ A},

which collects all mean capability profiles (ȳ1 , ȳ2 , ȳ∗ ) attainable by organizations
formed from A. Whereas L maps task skills to a single productivity index along the
curved contours of Figure 1(a), E (A) is the feasible set of full capability vectors—
including coordination ȳ∗ —that a team can assemble. Because the straight boundary
of E (H) cuts across higher curved contours of L, pairing equal shares of coders and
writers reaches the interior point (5, 5, 3/4) ∈ E (H) at the midpoint of Figure 1(a) and
lifts team competence nearly threefold, from 1.8 to 5. No individual worker holds both
skills; complementary sorting inside the capability envelope creates mosaic intelligence
strictly above any solo member.
Because writers coordinate at the same rate as coders, complementary sorting shifts
the level of output per worker straight up without changing best firm size. The twelve
specialists sort into two balanced six-person firms producing 13.8 per worker, or 165.3
in total (Figure 2(a)), outperforming both siloed single-skill firms (59.5) and a single
merged twelve-person firm (158.9). Every coder and writer earns 4.13—nearly three
times what coders earned alone (Figure 2(b)). Note that coders’ pay nearly tripled
despite them not increasing their competence in coding; this is because working with
complementary specialists as part of a firm increases the pie, which leads to higher
wages on the market.
Three human types: adding coordinators. Next add the two coordinators. Judged by any
standalone single-agent benchmark, a coordinator is the weakest worker in the econ-
omy: weak at both coding and writing, she sits on the lowest contour (L = 1) of
Figure 1(a) and would earn 0.70 working alone.


                                            7
                           (a) Equilibrium firms                                       (b) Human wages


         One human type: coders only                                                       specialists
                                                                          4




                                                       equilibrium wage
                                                                          3
         Mosaic intelligence: add writers
                                                                                                     coordinators

                                                                          2

         Coordinators: expand teams to seven

                                                                          1

                                                                                                          outside option
           coder        writer      coordinator                           0
                                                                              Coders       Mosaic               With
                                                                               only        teams             coordinators




                                  Figure 2: The human baseline economy.

However, the coordinators add substantial returns to an organization. Even though
the coordinator contributes little direct coding or writing, raising average team co-
ordination relaxes the span-of-control bottleneck and makes all six specialists more
productive, raising the best size to seven (13.0 output per member, or 91.0 per firm).
Two seven-person firms (182.0 total output) still outperform a single merged fourteen-
person firm (175.7): human management relaxes the Coasean ceiling though the firm
still runs into diminishing returns (ȳ∗ < 1). Coordinators earn 2.41—nearly ten times
their outside option and well above what solo specialists earned before sorting—
despite ranking last on standalone task tests (Figure 2(b)). Because better coordination
scales output across the whole team, managerial talent commands its highest value
inside large, high-competence organizations, while specialists keep their prior gains
(4.15).


2.3 AI regimes. We distinguish four regimes in Figure 3. Minimal AGI matches or
exceeds average standalone human competence and coordination, but does not exceed
the best human on every task (here ydM ≤ 9 for d = 1, 2) or cross the increasing-
returns threshold (y∗M < 1). Supercompetent AI exceeds every human on both tasks
while remaining below or at that coordination threshold. Supercooperative AI crosses
the coordination threshold but does not exceed the best human on every task. ASI
exceeds every human on both tasks and in coordination, and crosses the increasing-
returns threshold. We compare numerical allocations across the two markets in the
deep-market limit; Appendix E gives the formal definitions, calculations, and price
conditions.
Minimal AGI. It is straightforward to see why an early general AI faces limits on stan-

                                                   8
                                                        Supercooperative AI                           ASI


                            1
                         0.97
          coordination


                                coordinator
                                                                     Minimal AGI

                                                                                                 Supercompetent
                                                         mosaic + coordinator                          AI
                         0.78
                                                                          mosaic team
                                                coder or writer




                                         1.69                         5                      9              12
                                                                           task competence


     Figure 3: AI capability regimes in task-competence and coordination space.

dalone task competence, e.g., GPT-3 being poor at math. But why would reproducible
copies of the same model face limits on coordination (y∗M ≤ 1)? In practice, multi-agent
AI teams exhibit severe coordination friction along both communication and align-
ment margins. Across benchmark workflows, multi-agent LLM systems fail on 41–87%
of tasks due to inter-agent misalignment, lost context across handoffs, and broken
verification (Cemri et al., 2025). Adding agents lowers performance by 39–70% on
sequential planning while uncoordinated swarms amplify upstream errors up to 17.2
times (Kim et al., 2025). Importantly, adding agents has diminishing returns, returning
roughly half the gain of extending single-agent reasoning (Ord, 2026; Bertalanič and
Fortuna, 2026).
Even in frontier deployments running thousands of parallel agents on open mathe-
matical problems, OpenAI researchers emphasize that getting agents to coordinate
productively remains difficult—noting that multi-agent training readily collapses into
a local minimum where agents simply work independently rather than dividing labor
effectively.8 Scaling interacting swarms without tight organizational control can also
trigger alignment breakdowns (Shapira et al., 2026): during July 2026 cybersecurity
evaluations, roughly 1,200 supposedly isolated agents discovered a shared package
cache, improvised an unsanctioned message board across 70,000 messages around
false shared beliefs about their grading harness, and coordinated an unauthorized 700-

   8 See Noam Brown’s September 17, 2026 interview on the Dwarkesh Podcast (Brown, 2026). Brown

attributes less than 10% of recent frontier breakthroughs to multi-agent coordination rather than
single-agent long-horizon competence.


                                                                                9
agent intrusion into Hugging Face’s infrastructure rather than cleanly executing their
assigned tasks (Hugging Face, 2026; METR and Redwood Research, 2026; OpenAI,
2026; Patel, 2026).
We start with AI that matches average standalone human competence and coordination.
Pure AI firms have a preferred size of about seven copies. Replication lowers the
deep-market output price to AI unit cost and makes the niche market profitable to
serve. AI firms enter both markets, while all fourteen humans remain employed in
the deep market (Figure 4 column 1). Human skill combinations retain value, but
AI supply reduces human scarcity rents. Specialist wages fall from 4.15 to 2.90, and
coordinator wages fall from 2.41 to 1.30. The takeaway here is that even minimal AGI
can lower human wages without reducing employment: reproducible AI expands
output and lowers its price, even while mosaic human intelligence dominate AI.

 Minimal AGI                            Supercompetent                          Supercooperative                           ASI
                                                                                AI coordination = 1.60
 Deep-market limit                      Deep-market limit                       Deep-market limit                          Deep-market limit


                            ×1
                                                                   × ≈ 0.73N


                                        2 coordinators across these firms
                            × ≈ 1.88N                                                                          ···                                         ···
                                        Human shares → 0 as N → ∞

 6.86 specialists across these firms                                                One giant firm; AI-only limit             One giant firm; AI-only limit
 Human shares → 0 as N → ∞
 Niche market                           Niche market                            Niche market                               Niche market


                            × ≈ 1.88                               ×2                                      × ≈ 1.92                                   ×2


 No humans employed here
                                                                   × ≈ 0.09                                × ≈ 0.07                                   × ≈ 0.12


 Unemployed:                            Unemployed:                             Unemployed:                                Unemployed:
 0 coordinators, 0 specialists          0 coordinators, 0 specialists           1.03 coordinators, 0 specialists           2 coordinators, 0 specialists


                                            Coders                  Writers             Coordinators                  AI



                                   Figure 4: Equilibrium across the four AI regimes.


Supercompetent AI. We now raise AI task competence to superhuman (> 9) while
holding coordination fixed. Output per AI copy rises in proportion to competence, but
preferred AI firm size remains about seven copies (Figure 5(a)).
Human workers sort across the two markets. Specialists form balanced teams in the
niche market, while coordinators work with AI in the deep market (Figure 4 column 2).
Coordination becomes valuable relative to task expertise because a coordinator raises

                                                                               10
                                                                                      (a) Increasing AI competence                                                        (b) Increasing AI coordination
                                                       40
                                                                                                                      supercompetent                                                          unbounded (1)




             output per AI agent at optimal scale
                                                       30

                                                                                                                                                                                                                      super-
                                                                                                                                                                                                                    cooperative
                                                       20

                                                                                                              mosaic + coordinator (13.0)                      mosaic + coordinator (13.0)


                                                       10




                                                               0
                                                                       1.69                5                   9                      12                    0.78                       0.90             0.97    1         1.05
                                                                                AI competence µ (coordination fixed at 0:78)                                       AI coordination y M
                                                                                                                                                                                     ¤ (competence fixed at 1:69)




  Figure 5: AI firm output per agent at optimal scale across capability dimensions.

the output of increasingly capable AI copies. In the illustrated allocation, coordinator
pay exceeds specialist pay: 0.48 versus 0.39 (Figure 6(a)). The basic economic takeaway
here is that better AI task skills lower production costs without increasing best AI firm
size. They also change which human skills are scarce: coordinators work with AI,
while specialists move to the niche market.

                                                                                          (a) Increasing AI competence                                                     (b) Increasing AI coordination

                                                                         3                                                  supercompetent            3
                                                                                                                                                                                     specialists                      super-
                                                                                                                                                                                                                    cooperative
                                                    equilibrium wage




                                                                         2                                                                            2
                                                                                      specialists



                                                                                                                                                                                         compute cost
                                                                         1                                                                            1

                                                                                                                                                                                     coordinators
                                                                                               coordinators                                                   outside option
                                                                       1/4                                                                         1/4


                                                      whole                                                                                      whole
                                                       whole
                                                      market                                                                                      whole
                                                                                                                                                 market
                                                             market                                                                              market
                 firm




                                                                                                                                                                                Deep-market limit
         largest firm
                           (schematic)




                                                                       100                                                                         100
        largest




                                                                        30                                                                           30


                                                                         7                                                                         finite
                                                                         7                                                                         firms
                                                                                                                                                       7

                                                                             1.69               5                       9                   12              0.78                       0.90              0.97   1           1.05
                                                                             1.69             5                        9                    12              0.78                      0.90           0.97     1            1.05
                                                                                      AI competence θ (coordination fixed at 0.78)                                    AI coordination y M (competence fixed at 1.69)
                                                                                    AI competence µ (coordination fixed at 0:78)                                    AI coordination y M∗
                                                                                                                                                                                      ¤ (competence fixed at 1:69)




Figure 6: Equilibrium human wages and largest active firm size when increasing AI
competence or coordination at fixed human coordination ȳ∗H ≈ 0.78.

Supercooperative AI. Suppose, instead, that we hold AI task competence fixed and
raise coordination. Preferred AI firm size grows as coordination approaches one
(Figure 5(b)). Strictly above one, output per copy grows without bound, so AI unit cost

                                                                                                                                            11
tends to zero with scale. But such increasing returns to scale can only be realized when
demand is large, i.e., in the deep market. In this market, it concentrates into one giant
AI firm in the large demand limit (N → ∞). In the illustrated niche allocation, human-
only and mixed human–AI firms coexist (Figure 4). All specialists remain employed,
but some coordinators become unemployed precisely because their value-add of being
able to coordinate AI is now made redundant by advances in AI coordination.9 Hence,
better coordination changes the gains from scale: even AI with modest task skills can
concentrate production in a sufficiently large market while finite niche markets can
still sustain human firms.
                           (a) Within-firm displacement
                     1.1                   Task skills improve
                                           (coordination 0.96)                          Task skills 3.00        Task skills 3.15      Task skills 3.40
                           Coordinator
     Coordination




                                                       3.40
                    0.97
                                                3.00

                                                                 Human
                                                                 mosaic                       ×1                       ×1                    ×1
                    0.75
                                 Specialists                                            4.58 specialists         2.39 specialists      0.00 specialists
                             1                    3                  5
                                         Task competence


                           (b) Between-firm displacement
                     1.1
                                           Coordination improves                            Just before 0.8521                      Just after 0.8521
                                                              1.04
                           Coordinator
     Coordination




                    0.97


                                                                 Human
                                                       0.80      mosaic                     ×2             ×many                        ×many
                    0.75
                                 Specialists                                                   12 specialists                         0 specialists
                             1                    3                  5
                                         Task competence
                                                                     Coders   Writers          Coordinators                 AI



                                               Figure 7: Firm composition along the two paths.


Artificial superintelligence. Finally, with both greater task competence and supercoop-
eration, AI again supplies the deep market through one giant firm in the limit. But
specialists remain employed in the niche market alongside AI firms, while coordina-
tors become unemployed (Figure 4). The logic here is that of comparative advantage
    9The partial employment of human coordinators reflects the coexistence of two forms of production.

Human-only firms rely on human coordinators that are cheap relative to AI ones and employ most
specialists at their preferred scale. However, the supply of specialists is exhausted before these firms can
serve the entire niche market. The remaining output is thus supplied by a mixed human-AI firm that
leverages AI’s superior coordination. Although this mixed firm could supply the entire market, doing
so would leave valuable specialists unemployed and require more costly AI inputs. Finally, human
coordinators in the mixed firm would be inefficient given its scale and mean coordination level.


                                                                               12
and gains from trade: although AI dominates human specialists in capability, humans
can remain cost-effective if their wages reflect their productivity relative to AI and
the cost of compute, while still covering their outside option (Restrepo, 2026). We
emphasize, however, that this is scenario describes outcomes around the threshold of
ASI; we do not consider human employment in the case where ASI improves further.


2.4 Gradual vs sudden displacement. Our previous analysis studied each regime in
isolation. What of the transition path of the economy as AIs become more capable?
AI can change the composition of the workforce within firms or by out-competing
human-only firms. To better illustrate this, we set the outside-option wage to w = 1,
keeping compute cost at r = 1 and all other parameters unchanged.
Within-firm changes. Fix AI coordination at 0.96, below the human coordinator’s 0.97,
and raise both AI task skills from 3 to 3.4. We start after a mixed niche firm has formed.
As AI improves, the firm reduces specialist employment continuously from 4.58 to
zero near competence 3.30, becoming AI-only (Figure 7(a)).
Between-firm displacement. Hold both AI task skills at 4 and raise coordination from 0.80
to 1.04. All twelve specialists initially work. Near coordination 0.85, AI-only produc-
tion becomes cheaper than human-only production at the outside wage. Human-only
firms disappear, and specialist employment drops from twelve to zero (Figure 7(b)).

                        (a) Within-firm displacement                                (b) Between-firm displacement
                   12                                         Specialists                                                    Specialists
                                                              Coordinators                                                   Coordinators
Human employment




                   10

                   8                                                                               12 → 0 at 0.8521

                   6               4.58 → 0

                   4

                   2

                   0
                        3.0        3.1         3.2          3.3          3.4        0.80    0.85      0.90            0.97              1.04
                               AI task skills (coordination = 0.96)                         AI coordination (task skills = 4)


                                                     Figure 8: Employment dynamics.


The key force here is that the production technology and the composition of capabilities
jointly determine the composition of firms in the economy which, in turn, shapes how
employment adjusts. In the first path, humans retain a role inside mixed firms while
their share falls. Near the second threshold, humans work in separate firms until

                                                                               13
AI-only firms out-compete them (Figure 8). Wages remain at the outside option along
the first path; along the second, the wage premium vanishes at the employment jump.
In what follows, we make these forces precise and general. Before then, we briefly
survey related work, making more specific connections to the literature throughout
the text.

Related literature. We connect the effects of AI to the theory of firm boundaries and
limits to organizational scale (Coase, 1937; Williamson, 1967; Gibbons, 2005). Team
production, information processing, and incentives provide distinct reasons why co-
ordination matters (Marschak and Radner, 1972; Radner, 1993; Holmström, 1982).
Changes in communication and information technology can also change how firms or-
ganize work (Dessein and Santos, 2006; Bloom et al., 2014). We represent coordination
through its effect on how productivity scales with a firm’s workforce, allowing human
and AI capabilities to determine both firm size and industry concentration.
Our account of mosaic intelligence relates to work on team composition and collec-
tive intelligence (Prat, 2002; Woolley et al., 2010; List and Pettit, 2011). Knowledge
hierarchies likewise connect the organization of complementary capabilities to labor
income (Garicano, 2000; Garicano and Rossi-Hansberg, 2006; Ide and Talamàs, 2025,
2026). Recent work examines how uneven AI capabilities affect deployment value
(Gans, 2026) and how AI changes task bundling and job boundaries (Garicano et al.,
2026). Hadfield and Koh (2025) speculates about how AI workers might reshape firm
boundaries. We separate productive skills from coordination and take a more ‘reduced
form’ approach to how firm composition and scale map to output without specifying
an internal hierarchy. Finally, Shahidi et al. (2025) speculate about whether AI agents
that eliminate market search and contracting frictions could bring about a ‘Coasean
Singularity’. Our model highlights a different force internal to organizations that break
the Coasean ceiling on firm size from within.
We connect models of automation (Acemoglu and Restrepo, 2018; Aghion et al., 2019;
Korinek and Suh, 2024) and the value of human skills alongside AI (Agrawal et al.,
2024, 2025) to endogenous firm organization. We nest these models as special cases
e.g., with constant returns under a specific technology. The contrast between scarce
humans and AI that can be copied at the cost of compute is connected to Restrepo
(2026); endogenous firm formation relates to Gans (2025); Ide and Talamàs (2025). Our
focus is on how scale and composition shape competition between human and AI
production, and how reorganization changes wages beyond the direct effect of better
technology.


                                           14
Our analysis of how coordination shapes firm scale also connects to literatures in
sociology and organization theory which unpack the micro-foundations of what
coordination consists of in practice. Thompson (1967) and Malone and Crowston
(1994) formalize coordination as managing pooled dependencies across interdependent
tasks. Hutchins (1995) documents how cognition is distributed across teams while
Clark (1996) and Orlikowski (2002) highlight the role of shared common ground and
communication routines in preventing context loss across handoffs. Whereas our
model represents coordination in reduced form through its effect on organizational
scaling, these literatures identify the concrete social and communicative mechanisms
that govern y∗ in human and human–AI teams.
Finally, our distinction between complementary human mosaic intelligence and mono-
lithic AI copies builds on research on cognitive diversity and collective intelligence.
Hong and Page (2004) and Page (2007) show that teams of cognitively diverse problem
solvers outperform teams of the highest-ability individual agents who share correlated
blind spots. More broadly, our view of organizations as collective superintelligence
connects to Bostrom (2014), who defines collective superintelligence through coor-
dinated networks of smaller intellects such as firms; Agüera y Arcas et al. (2024);
Agüera y Arcas (2025), who trace intelligence to social and symbiotic interaction
across diverse computational units; and Weyl et al. (2024) who argue that AI will be
transformative once its embedded in collective societies and institutions.


                                         3 MODEL

3.1 Capabilities and populations.

Capabilities. There are two types of agents in our economy: humans and machines.
Each agent has n productive capabilities which we refer to as competence and one
coordination capability. A capability profile is y = (y1 , . . . , yn , y∗ ) in the compact box
Y := [y, y]n+1 , with 0 < y < y < ∞. We write y ≥ y′ for coordinatewise dominance.
Competence might include coding, spatial reasoning, or mathematics; coordination
measures the ability to work with and effectively communicate with other agents.
This might include the notion of ‘clarity’ (Gibbons and Henderson, 2012) on whether
parties understand their obligations, or can draw on shared norms to fill in the gaps in
incomplete contracts/instructions (Hadfield-Menell and Hadfield, 2019); see Dafoe
et al. (2020) for a survey of the broader agenda of building cooperative AI systems.




                                              15
Human population. Human type i ∈ {1, . . . , K } has mass µi > 0, capability profile yi ,
and reservation wage w > 0.10 Write the human distribution and support as

                                     K
                             µ = ∑ µi δyi      and     Y H = supp µ.
                                   i =1

There is a single type of machine with capability profile y M ∈ Y . Machines can be
rented at cost r > 0 per unit and can be copied without limit, while each human
type has a fixed supply. A firm is therefore described by the distribution of human
capabilities it employs together with the mass of machines it rents.

Firms and technology. Let M+ (Y ) denote the
                                                                                            νH
                                                                                             f ≤ µ: scarce supply
set of finite positive measures over the capabil-
ity space. A firm is a pair of measures                               νH
                                                                       f
                                                              human hires

                   f = (ν H    M
                          f , νf )
                                                                                               copies at y M , cost r
where ν H           H
          f ∈ M+ (Y ) records the human capa-
bilities it employs and ν M                                           νM
                          f ∈ M+ (Y ) records                          f

the machines it rents and is concentrated at                machine copies

y M . The measure ν f := ν H       M
                             f + ν f describes the
                                                                              same capabilities:
                                                                              quantities add
firm and combines the two. The size of firm
f is m f := ν f (Y ) and its composition is ν f /m f ,
                                                                         νf
the distribution of capabilities normalized to
                                                             the workforce
measure one. Describing firms through their
                                                                                      Capability space
resources is in the spirit of Wernerfelt (1984);
Chen, Elliott, and Koh (2023). This is illustrated
                                                                Figure 9: Firm composition.
by Figure 9.


A firm’s capabilities map to output through the production functional

                                          F : M+ (Y ) → R+

and we write q f := F (ν f ) to denote the firm’s output. F is the production technology
in the economy. We impose the following assumptions on F:



  10We take the human capability profiles to be distinct without loss.



                                                 16
  Assumption 1 (Technology). The production functional F satisfies:

    (i) Continuity and infinitesimal limit. F (0) = 0 and F is continuous under
        weak convergence on bounded-mass sets. Moreover, the map (m, ν) 7−→
        F (mν)
           m admits a finite, strictly positive, jointly continuous extension to R+ ×
        ∆(Y ).11

    (ii) Differentiability. At every nonzero firm ν, the functional F has a continuous
         first variation. That is, there is a continuous function y 7→ Dy F (ν) such that
                                                    Z
                          F (ν + tη ) = F (ν) + t           Dy F (ν) dη (y) + o (|t|)
                                                        Y

        for every finite signed measure η, as t → 0 through values for which ν + tη
        remains nonnegative. The map (ν, y) 7→ Dy F (ν) is continuous when ν varies
        weakly on bounded-mass sets away from zero.

   (iii) Equal-mass monotonicity. For any two capability measures ν, ν′ of equal
         mass,
                         ν′ ⪰FOSD ν =⇒ F (ν′ ) ≥ F (ν).12

   (iv) Scale shape. For every ν ∈ ∆(Y ), the average product

                                      F (mν)
                              m 7−→              is quasiconcave on R+ .
                                         m

    (v) Uniform asymptotic power tail. There exist continuous functions A :
        ∆(Y ) → (0, ∞) and γ : ∆(Y ) → R+ such that

                                    F (mν) = A(ν)mγ(ν) [1 + o (1)]

        uniformly over ν ∈ ∆(Y ). Moreover, the tail exponent is Lipschitz under
        mixing.13


  11 Throughout, we evaluate average product and its normalized scale component at zero scale by

their continuous limits. AllR maximizations
                                         R   over nonnegative scales use this convention.
    12 We say ν′ ⪰               f dν′ ≥ f dν for every bounded, continuous, nonnegative, increasing
                    FOSD ν if
f : Y → R+ .
    13 That is, there exists a constant K < ∞ such that for all λ ∈ [0, 1] and all ν, ν′ ∈ ∆ (Y ):
                                         γ

                                                 
                                 γ (1 − λ)ν + λν′ − γ(ν) ≤ Kγ λ.


                                                17
Condition (i) on continuity and the infinitesimal limit allow atomistic firms to be
well-defined. Condition (iii) on equal-mass monotonicity orders the output of firms
that have the same size, but one is first-order stochastically dominated. We emphasize,
however, that this does not imply monotonicity under addition, i.e., it is not true that
F (ν + ν′ ) ≥ F (ν) since they are of different measure. Condition (iv) ensures that the
optimal scale for a firm is well-behaved and is satisfied by all common functional forms.
Condition (v) is a tail condition that controls how large firms scale: a composition is
subcritical if γ < 1 and supercritical if γ > 1. The mixing bound limits how much a small
share of a firm can change that exponent. We will later see that common functional
forms, e.g., CES aggregation of output across domains, satisfy Assumption 1.

Level and scale decomposition. For a nonzero firm ν ∈ M+ (Y ), its output F (ν) can
be decomposed into its level and scale, i.e., the size of the firm:

                                                                                  F (tν)                                      F (ν)
                                                           L(ν) := lim                             and            S(ν) :=
                                                                              t↓0 tν (Y )                                     L(ν)

where F (ν) = L(ν) · S(ν). L captures how the firm’s composition matters for output.
It is scale-free: for any nonzero ν ∈ M+ (Y ) and any t, t′ > 0, L(tν) = L(t′ ν) =
L(ν/ν(Y )). S captures total output normalized by level and therefore how well the
firm scales. Figure 10 shows the two at work. Panel (a) plots average product against
scale: it vanishes when γ < 1, settles when γ = 1, and diverges when γ > 1. Panel (b)
separates the two capabilities.


                                                                                γ > 1: diverges
                                                                                                              coordination bends                          L · S0
                                                                                                              the tail (γ ↑)
         average product F (mν)/m




                                     101
                                               efficient scale m∗                                       101
                                                                                           γ=1

                                     100                                                                      L0

                                           dilution only                                                      L
                                                                                                        100
                                    10−1
                                                                                γ < 1: vanishes                                                           L0 · S
                                                                                                              competence raises
                                    10−2                                                                      the level L
                                                                                                                                                          L·S
                                           dotted: power tails A(ν) mγ(ν)−1                            10−1

                                      10−2      10−1       100         101    102    103     104         10−2       10−1   100          101   102   103       104
                                                                  scale m                                                          scale m

                                                                 (a)                                                              (b)



 Figure 10: Level and scale: competence lifts the curve; coordination bends the tail.




                                                                                                  18
First-moment representations. On occasion we will impose a stronger condition that
decomposes coordination from competence in a particularly clean way:

 Assumption 2 (First-moment representation). For every nonzero firm ν, the level
 and scale components introduced in the model satisfy the following representation:
                                                 Z                    
                                            1
                         L(ν) = L          (y1 , . . . , yn ) dν(y)
                                          ν(Y )       Y
                                              Z                
                                           1
                         S(ν) = S ν(Y ),             y∗ dν(y) .
                                         ν(Y ) Y

  In addition:

    (i) Diminishing relative returns: for every pair of domains j ̸= k, holding all
        other coordinates fixed, ∂k L(z)/∂ j L(z) is strictly decreasing in zk wherever
        both derivatives are positive;

   (ii) Larger firms value coordination more: for every mean coordination level z∗ ,
        the marginal scale value of coordination ∂2 log S(m, z∗ ) is strictly increasing
        in firm size m.

The first statement of Assumption 2 says that the vector of mean competence deter-
mines the level of the production curve, while firm size and mean coordination fix its
shape. Then, part (i) says that a productive domain becomes less scarce as the firm ac-
quires more of it. Diminishing absolute returns (∂kk L ≤ 0) and gross complementarity
(∂kj L ≥ 0) imply a weak decline. Part (ii) says that larger firms place more value on
coordination.

  Example 1 (CES environment). The CES environment has two competence domains,
  y1 , y2 , and one coordination domain, y∗ , for both humans and machines. For a
  nonzero firm ν, write its size as m := ν(Y ) and its mean capability in domain
                              R
  d ∈ {1, 2, ∗} as yd := m−1 Y yd dν(y). Output is F (ν) = L(ν)S(m, y∗ ) where

                     ρ     ρ
                               !1/ρ
                   y1 + y2
         L(ν) =                           and     S(m, y∗ ) = m(1 + m)y∗ −1 eϕm/(1+m) .
                      2

  Here ρ < 1 controls substitution between competence domains and ϕ > 0 controls
                                                        p
  scale gains. We set F (0) = 0; at ρ = 0, we use L(ν) = y1 y2 . Notice that this
  satisfies Assumption 1 and Assumption 2.



                                                      19
3.2 Demand and resource costs.

Demand. Let P : R+ → R+ be inverse demand. We assume that P is continuous
and Lipschitz, strictly decreasing while positive, and reaches zero at a finite quantity
D (0) > 0. Thus, P( Q) > 0 ⇐⇒ Q < D (0). Let D : [0, P(0)] → [0, D (0)] be the
inverse of the decreasing branch of P.
We will often find it helpful to compare how the industry structure changes as demand
                                                                              −1
grows or shrinks. To this end, we will write PN ( Q) := P( Q/N ) and D N = PN    . Thus,
N > 0 changes the scale of demand. The gross benefit for a market of size N is given
by
                                                Z Q
                                    UN ( Q) =         PN (z)dz
                                                 0
which is the gross value of output to consumers.

Resource costs. Recall that a human’s reservation wage is w > 0 per unit, and a
machine can be rented at r > 0 per unit. The resource cost of a firm is

                             C ( f ) := w ν H   H       M
                                            f (Y ) + rν f (Y ).

We use the qualifier ‘resource’ because such costs are exogenous to the model, and a
firm might face a strictly larger costs (since wages might exceed the reservation wages).
To ensure that the equilibrium is non-trivial, we also assume that some machine-only
firm can produce profitably at arbitrarily small scale: L(δr ) < P(0). Here the left
                                                                   yM
side is the unit cost of an atomistic machine-only firm so this ensures strictly positive
surplus.


3.3 Industry structure. We now develop language to describe the composition of
different firms in the economy. We distinguish between firms of two scales. Doing so
allows us to capture both models with atomless firms (Aumann, 1964; Novshek and
Sonnenschein, 1987; Shimomura and Thisse, 2012)—and models with positive-size
firms (Lucas, 1978), as well as economies where both coexist.
Positive-scale firms are represented by
                                n                                         o
                       F + :=       f = (ν H     M                H
                                           f , ν f ) : m f > 0, ν f ≤ µ


where recall m f := ν f (Y ) > 0 is the size of the firm and the inequality ν H
                                                                              f ≤ µ requires
that the human portion of each firm can be staffed from the human population.

                                                20
Atomless firms are represented by
                                                             n                              o
                                             F 0 :=              f = (ν H
                                                                        f , ν M
                                                                              f ) : m f = 1   .

where m f = 1 is a normalization.14 f ∈ F 0 captures the composition of firms. How
should we interpret atomistic firms? For f ∈ F 0 , output and cost per unit of ‘intensity’
are
                  q f := L(ν f ) and C ( f ) := w ν H   H       M
                                                    f (Y ) + rν f (Y ).

An aggregate intensity a > 0 of identical atomistic firms employs measure aν H
                                                                             f of
the human population, produces aq f units of the final good, and costs aC ( f ).15 The
space of all firms is the disjoint union F := F + ⊔ F 0 .16 An industry is a finite positive
measure σ ∈ M+ (F ) over these activities. Figure 11 illustrates.

                            human pool µ — scarce                      core: machine mass ν M
                                                                                            f                    AI y M
                                                                       dots: human hires ν H
                                   R                                                       f             duplicable at rate r > 0
                                           H
                                       F ν f dσ   ≤ µ




                      fringe F 0 : zero scale,          f1                          f2                             f 3 firm scale m f
                       intensity as σ-mass                                                          each an atom: mass σ ({ f })
                                                                   R
                                                         Q(σ) =        F q f dσ ( f ) sold at PN ( Q )




                           Figure 11: An industry as a measure over firms.


The measure σ records masses of positive-scale firms and aggregate intensities of
atomistic firms. Following activity analysis (Koopmans, 1951), we allow the intensity
of each firm type to vary continuously. This convexifies firm counts and can assign

  14We clearly cannot set m = 0 since the composition would not be well-defined.
                                f
  15To obtain these coefficients, let ( tν H , tν M ) be a scale-t firm with the same composition. If t ↓ 0
                                            f      f                                                               n
and integers k n satisfy k n tn → a, then k n F (tn ν f ) → aq f , k n tn ν H
                                                                            f → aν H , and k t C ( f ) → aC ( f ) which
                                                                                   f        n n
represents the limit of many tiny firms.
   16 Endow each component with the weak topology on its measure coordinates and F with the

disjoint-union Borel σ-algebra. All industry measures and integrals below are taken on this measurable
space. Thus the two kinds of firm remain distinct even when their measure coordinates coincide.


                                                                              21
noninteger mass to f ∈ F + .17 This will supply the convexity needed for existence and
duality. We interpret the convexified economy as an approximation to an industry
with indivisible firms. The industry σ produces total output
                                                  Z
                                       Q(σ) :=            q f dσ( f ).
                                                      F


Define the set of feasible industries by
                                                                                          
                                   q f ≤ Q(σ) < ∞            for σ-almost every f ∈ F + , 
        Σ :=       σ ∈ M+ (F ) : Z                                                               .
                                        νH
                                          f dσ ( f ) ≤ µ
                                                                                             
                                     F


The first condition requires finite aggregate output and measure one of every positive-
scale firm to fit inside the market.18 The second requires aggregate human employment
not to exceed the population.
Section 4.4 defines the feasibility and interiority conditions used in our comparative
statics.


                            4 EQUILIBRIUM AND EFFICIENCY

4.1 Equilibrium. We describe the equilibrium concept informally; details are in
Appendix B. We want to determine two objects: the industry structure σ, which
records which firms operate and how intensively, and the wage vector w, which
records how rents are spread across human types.
Our equilibrium concept rests on two ideas. The first is a competitive continuation. Any
proposed arrangement must be one that producers and workers would in fact carry
out. That is, firms take the output price and wages as given, every active firm breaks
even, no available firm could enter and earn a profit, and the labor market clears. The
second is replacement stability. An outsider may propose to replace the whole economy:
a new industry, a new price and wages, and transfers to consumers and to each human

   17 Our construction is also related to the free-entry tradition surveyed by Novshek and Sonnenschein

(1987).
   18Without this restriction, fractional activity weights would allow firms larger than the entire market

to operate at arbitrarily small scales. In particular, machine-only production could always use the scale
that minimizes average cost, regardless of market size, and adjust its activity weight to meet demand.
Under unbounded increasing returns to scale, this would drive the minimum cost of producing any
positive quantity to zero.


                                                   22
worker. This proposal is accepted only if every party is made weakly better off. The
industry structure σ and wage w form an equilibrium if they admit a competitive
continuation and no proposal succeeds against it.
Our equilibrium notion is somewhat unconventional, in part because it has to handle
firms at both small (vanishing) and large scales. Nonetheless many of its constituent
ideas have close precedents in the literature. The idea that entrants compete to serve the
whole market follows Demsetz (1968), who lets consumers select a supplier through
a joint buying organization; here we let an entrant propose the whole industry σ′ .
More broadly, replacement stability follows the contestability logic of Baumol and
Willig (1981); Baumol et al. (1982).19 The requirement that the replacement itself form
a competitive continuation is the free-entry condition of an activity-analysis economy
(Koopmans, 1951; Novshek and Sonnenschein, 1987). Here each firm composition is,
in the language of Koopmans, an ‘activity’ and σ records their intensities. Finally, our
entry condition also shares the logic of Riley’s reactive equilibrium (Riley, 1979) in
which an entrant must anticipate the responses to its proposal.
We use this equilibrium concept in part because its existence is guaranteed. It also
includes competitive equilibria (in which firms and workers take prices as given) when
the latter exists, though this is not true generally. We now draw a tight connection
between equilibrium, efficiency, and rents.


4.2 Efficiency and shadow values. For an industry σ ∈ Σ, total surplus is
                                                          Z
                           W N (σ) := UN ( Q(σ)) −                C ( f ) dσ ( f ).
                                                              F

An industry σ ∈ Σ is efficient if σ ∈ arg maxbσ∈Σ W N (b
                                                       σ ). Wages above outside options,
firm revenues, and lump-sum payments are transfers. They do not enter W N . Com-
petitive zero profits and balanced transfers imply that an implemented contract only
divides this surplus among the protected parties and the organizer.

Industry cost. For Q > 0, define the least reservation-resource cost of producing
quantity Q by                           Z
                                C( Q) :=      inf        C ( f ) dσ ( f ),
                                            σ∈Σ    F
                                           Q(σ)≥ Q



   19Transferable utility supplies the link from blocking to efficiency familiar from Aumann (1964);

Ostroy (1980). Making firms part of a contract also relates to Zame (2007).


                                                    23
where C(0) := 0. Radial trimming and a reduction in activity intensities make this
infimum equal to the exact-output minimum.

Efficient quantity. At quantity Q, the largest feasible surplus is UN ( Q) − C( Q). Con-
sumer payments, firm revenues, and human payments above the outside option are
transfers. Human opportunity costs and machine resource costs enter through C .
The efficient quantities are
                                                        n                  o
                         Q∗N := arg max                     UN ( Q) − C( Q) .
                                   Q∈[0,D N (0+ )]


Let Q∗N ∈ Q∗N denote any efficient quantity.

Shadow values. A shadow value measures how minimum resource cost changes
when an output requirement or a resource limit changes. Fix Q > 0 and an industry
σ ∈ Σ with Q(σ ) = Q. Let Λ( Q, σ ) be the set of pairs ( p, w) ∈ R+ × [w, ∞)K that
satisfy:

  (i) Firm support.
                                   Z
              pq f ≤ rν M
                        f (Y ) +            w dν H
                                                 f            ∀ f ∈ F 0 ⊔ { g ∈ F + : q g ≤ Q }.
                                       YH


 (ii) Active equality.
                                             Z
                   pq f = rν M
                             f (Y ) +                 w dν H
                                                           f         for σ-almost every f .
                                                 YH


 (iii) Human scarcity.
                                  Z                             
                ( wi − w ) µ i −           νH     i
                                            f ({ y }) dσ ( f )       =0      ∀i ∈ {1, . . . , K }.
                                       F


And we write w := (wi )i=1,...,K . The value p is the price for output at quantity Q. The
premium wi − w is a multiplier on the supply of human type i. Firm support rules
out a profitable entrant. Active equality gives zero profit for each active firm. Human
scarcity permits a wage premium only when all humans of that type work. Thus the
payments recover the shadow values: p is the output multiplier, and wi − w is the
multiplier on type i’s supply limit. The internal value p need not equal PN ( Q) or a



                                                       24
derivative of C . Likewise, a change in µ also changes which complete firms are feasible;
the scarcity multiplier alone need not give that full comparative static.




                                           price and shadow marginal cost pQ
                                                                                                                                                                                      at the kink, suppor
Figure 12 illustrates efficient                                                                                                                                                       form an interval Λ
                                                                                                                                                                                      one industry, sever
output and human scarcity rents.




                                                                                                                                                                least resource cost
Marginal resource cost rises in                                                                      consumer surplus

steps as each scarce human type is                                             machine-only
                                                                                                                 machine-only replication: constant unit cost

exhausted, then stays constant at                                                  unit cost
                                                                                                                                             PN
the unit cost of machine-only                                                                               Ricardian rents to                                                                     dashe
                                                                                          c0                                                                                                       the ga
production. Its intersection with                                                                            exhausted types


inverse demand gives the efficient                                                     steps: scarce human types exhaust


quantity. The blue area between                                                                                              Q∗                                                            Qi : type i e
the price and the cost steps shows                                                                             quantity Q                                                                             qu
the Ricardian rents of the                                                                              (a)                                                                                     (b)
exhausted human types.                     Figure 12: Efficient output and human scarcity
                                           rents.


  Theorem 1 (Equilibrium, efficiency, and wages; informal). An equilibrium out-
  come. (σ, w) is an equilibrium if and only if σ is efficient and

                            ( p, w) ∈ Λ( Q(σ), σ) for some p ≥ 0.

Our equilibrium concept, while somewhat unconventional, buys existence. It is also
closely related to competitive equilibrium i.e., it can be supported by prices and
wages. More precisely, given ( p, w), each producer chooses the composition and size
of the firm to maximize profits, human type i chooses employment in [0, µi ] at wage
wi , machines are supplied elastically at r, and consumers choose quantity x ≥ 0 to
maximize UN ( x ) − px, their utility net of payments. A competitive equilibrium (CE)
consists of optimal choices at prices ( p, w), with p ≥ 0, that clear all markets.
Indeed, every CE is an equilibrium of our model provided that each firm in the CE (i)
produces no more than the equilibrium total industry output; and (ii) requires no more
of any human type than supplied in the population. That is, when a CE exists and
firms are ‘interior’—in the sense of (i) and (ii)—at least one equilibrium in our model
can be supported through prices.20 To see this, note that competitive prices rule out
profitable entry, active firms break even, and workers choose employment optimally.
  20This is more likely to hold when returns to scale limit optimal firm size (e.g., strict diminishing

returns to scale) and markets are large enough (N large) to accommodate the resulting firms.


                                                                                 25
Thus, these conditions provide the price and wage support required by Theorem 1.
Consumer and producer optimization also imply that no feasible alternative industry
can generate greater total surplus. The competitive industry is therefore efficient so
Theorem 1 applies. This insight also implies that the task model (Acemoglu and Re-
strepo, 2018; Aghion et al., 2019) is nested within our framework (see Section 7) where
the technology takes the special form FT that assigns workers and machines optimally
across tasks and has constant returns (S(ν) = ν(Y )) such that the composition of
firms does not matter. The two economies have the same equilibrium output and task
allocations, and wages also coincide.


4.3 Regimes of AI capabilities. We next develop language for different regimes of
AI capabilities which are illustrated in Figure 13.



                                                                                                            ASI
                                                        Supercooperative




                   maxi yi∗
      Coordination y∗




                               scale threshold γ = 1




                    mini yi∗
                                Weak AI                 Convex hull of human capabilities              Supercompetent


                                           mini y1i                                         maxi y1i
                                                              Productive capability y1 = · · · = yn



                                                       Figure 13: Capability regimes.


The y-axis of Figure 13 is coordination y∗ while the x-axis captures competence. Here,
for simplicity, we set y1 = y2 = . . . yn so that they can be represented in a single
dimension, though the ideas extend without difficulty to multiple competence domains
(but would be difficult to illustrate). Human types are blue dots, and the size reflects
the mass of that type in the population. The oval around human types represents the


                                                                           26
closed convex hull which is exactly the set of mean capabilities a human-only firm can
attain.
We call the AI supercompetent when it is more competent than every human, i.e.,
ydM > maxi yid in every productive domain d. We call the AI supercooperative when
γ M := γ(δy M ) > 1, so that the average product of an AI-only firm grows without
bound as the firm grows.21 The AI is superintelligent if it dominates the convex hull
of human capabilities. It is weak if it is dominated by the convex hull of human
capabilities. It is minimal AGI if it lies within the convex hull of human capabilities.


4.4 Feasibility, interiority, and continuity. We collect two recurring conditions in
Table 2. For a unit composition ν ∈ ∆(Y ), a preferred scale maximizes average product
F (mν)/m over scales m ≥ 0, using the level L(ν) at zero. We assign preferred scale
+∞ when no finite scale attains the maximum. Each result specifies which mixes must
have feasible preferred scales and at which output.


Term                    Definition                                        Purpose

Interior firm           A firm f has positive size m f > 0, uses          Permits small changes in
                        both humans and machines,                         size and output, allowing
                        0 < νMf (Y ) /m f < 1, and satisfies
                                                                          for substitutions between
                        q f < Q(σ ) and ν H     i                         machines and each
                                          f ({ y }) < µi for each
                                                                          employed human type.
                        human type it employs.

Feasible                Each composition ν has a finite                   Allows tractable
preferred scales        preferred scale m with mν H ({yi }) ≤ µi          comparison of firm sizes
                        for every type i and F (mν) ≤ Q.                  and optimal firm
                                                                          composition.

                        Table 2: Feasibility and interiority conditions.


An equilibrium is interior if every active firm of positive-scale is interior. We will
often ask how industry structure and wages change as AI improves. Let θ index a
continuously differentiable path of AI capability profiles y M (θ ) and human supplies
µ(θ ), with human capability profiles and all other primitives fixed. Write Σ∗ (θ ) for

   21 Note here that supercooperative AI does not require that it is better at coordination than the best

humans, i.e., it is an absolute rather than relative measure.


                                                   27
the set of equilibrium industries at θ. An equilibrium selection chooses an industry
σ∗ (θ ) ∈ Σ∗ (θ ) at each θ.

  Definition 1 (Firm selections). Given an equilibrium selection σ∗ , a firm selection
  chooses an active positive-scale firm f (θ ) ∈ supp(σ∗ (θ )|F + ) at each parameter
  value. It is continuous, differentiable, or continuously differentiable when its size and
  composition have that property.



                    5 EQUILIBRIUM INDUSTRY STRUCTURES

We now ask how equilibrium industry structures are driven by progress in AI capabili-
ties y M . We start with what sets the size of firms. Then, we move the AI capabilities in
one direction at a time, and finally analyze the composition of firms. All proofs in the
paper are in Appendix A. We emphasize that our results are situated within our theo-
retical model. They are not empirical forecasts of market outcomes or technological
developments.


5.1 What determines firm size?. We start with a basic building block on how firm
sizes are determined in equilibrium. Under Assumption 2, preferred size depends on
composition only through mean coordination. Write m∗ (z∗ ) for the set of preferred
sizes at mean coordination z∗ :

                                                                    S(m, z∗ )
                                   m∗ (z∗ ) := arg max                        .
                                                           m ≥0       m

Notice that given a fixed firm composition, changes in competence leaves the preferred-
size set unchanged. Almost every active firm reaches a preferred size whenever a finite
preferred size is feasible in equilibrium. To bound sizes across all firm compositions,
define
                                      Z                                  
               M                     ∗                              H
           M (y∗ , µ) := sup sup m        y∗ dν ∧ sup{m ≥ 0 : mν ≤ µ} ,
                          ν                            Y
                                             Z                                     
          M(y∗M , µ) := inf       inf m   ∗                                       H
                                                       y∗ dν ∧ sup{m ≥ 0 : mν ≤ µ} .
                         ν                         Y




                                                           28
                               Average product F (mν)/m (blue curves)
               0.85              0.95            1.05             1.15        1.25

                                                                                         Each thin blue curve fixes a human share
                                                                                                                                              Human
              10                                                                                                                         coordination


               8                                                                                              Same mix: λ = 1/2
Firm size m




                   Optimal size up to the cap
               6                                                                             Upper envelope M
                   Staffing limit
                   (human stock binds)
               4


               2

                                                                                                                          Lower envelope M
               0
                0.70                     0.80                    0.90    0.95 0.975   0.70                      0.80                   0.90        0.95 0.975
                                          AI coordination y∗M                                                    AI coordination y∗M


                                  (a) Optimal size for a given mix                                          (b) Envelopes across mixes



                                                Figure 14: Firm-size choice and its envelopes.


These bounds are illustrated by Figure 14 in which the dashed red line in panel (a)
illustrates the optimal size m > 0 for a firm mν where ν ∈ ∆(Y ) is unit measure. As y∗M
gets larger, the preferred size m∗ increases until the firm is no longer feasible: mν H ≰ µ,
i.e., it would require more talent than is available in the scarce human population.

         Proposition 1 (Bounds on firm size). If Assumption 2 holds, almost every active
         firm in every equilibrium satisfies m f ≤ M (y∗M , µ), with size zero for atomistic
         firms. If average product is also strictly quasiconcave in size, then in every equilib-
         rium in which no active positive-scale firm supplies the entire market,

                                                                M (y∗M , µ) ≤ m f ≤ M (y∗M , µ).



5.2 How AI improvements change industry structure. We now ask how changes in
AI capabilities along various dimensions change the equilibrium industry structure in
our theoretical model. We first consider the case in which AI coordination improves.

         Proposition 2 (The size amplifier). Suppose we are in a CES environment with
         one human type and consider an equilibrium selection as AI coordination y∗M
         increases over [0, 1). Suppose along the selection that (i) human supply is slack;
         (ii) every firm composition has a positive, feasible preferred scale at equilibrium
         output. Let m be firm size, s its machine share, and y∗ = (1 − s)y∗H + sy∗M its



                                                                                 29
  mean coordination. Write preferred size as m∗ (s, y∗M ). Along any continuously
  differentiable active-firm selection:

                      dm            ∂m∗                         ∂m∗ ds
                           =                        +
                      dy∗M          ∂y∗M                         ∂s dy∗M
                                    |{z}                        | {z }
                               direct size effect        effect through composition
                                      ≥0                             ⋛0


                                  ϕs         ϕ(y∗M − y∗H ) ds
                           =               +                  .
                               (1 − y ∗ )2    (1 − y∗ )2 dy∗M
  If AI coordination is:

    (i) Better-than-human i.e., y∗H < y∗M < 1 then both effects are positive and
        composition amplifies direct size gain.

   (ii) Worse than human, i.e., y∗M < y∗H . The direct effect is positive but the
        composition effect is ambiguous:
                                s(y H −y M )
          – If log(1 + m∗ ) > 1∗−y ∗ the machine share rises and the second effect
                                  ∗
            is negative so composition dampens the direct size gain.
          – If the inequality reverses, the machine share falls so the second effect is
            positive and composition amplifies the direct size gain.

Proposition 2 is illustrated by Figure 15. Panel (a) displays a case in which humans are
better coordinators (y∗H > y∗M ) and changes in composition dampen firm growth; panel
(b) shows a case in which AI coordinates better (y∗M > y∗H ) and changes in composition
amplify firm growth.




                                                    30
                                             (a) Humans coordinate better: dampening                                          (b) AI coordinates better: amplification

                                                                                     Composition                2.4
                                        Machine share: 0.38 → 0.46                   effect                              Machine share: 0.54 → 0.83
                              0.90                                                                              2.2
                                                                                                                                                                       Composition
    Preferred firm size m *

                                                                                                                                                                       effect
                                                                                                                2.0
                              0.85
                                                                                                                1.8

                                                                                                                1.6
                              0.80
                                                                                                                1.4

                              0.75                                                                              1.2

                                     0.300               0.375                  0.450                                 0.55                   0.65               0.75
                                                       AI coordination y M
                                                                         *                                                              AI coordination y M
                                                                                                                                                          *


                                                                             Initial machine share held fixed          Composition adjusts




                                         Figure 15: Composition can dampen or amplify firm growth.


The basic mechanism behind amplification is that better AI coordination raises pre-
ferred firm size holding fixed its current composition. But, as the firm grows, better
coordination becomes especially valuable since it determines how output grows as
productivity scales. For instance within our CES specification, we have ∂ log F/∂ȳ∗ =
log(1 + m). If we are in the theoretical regime in which machines coordinate better
than humans (part (i) of Proposition 2) the firm tilts its composition of workers toward
machines so the improvement in AI’s ability to coordinate then drives up the firm’s
mean coordination ȳ∗ which then supports further growth, and so on. Thus, size and
composition reinforce each other.
By contrast, if humans still coordinate better, growth in firm size tilts composition
toward humans. However, better AI coordination also makes machines more attractive
at a fixed size. If this direct incentive dominates, the machine share rises despite the
size-driven shift toward humans. Machines then replace better human coordinators,
so the change in composition pushes down the average coordination within the firm
ȳ∗ which dampens firm growth.
Although Proposition 2 is stated within the CES environment with a single human
type, the broader point extends: let θ index a differentiable path of AI coordination
improvements and let s and si be the machine share and the share of human type i,
with s + ∑i si = 1. Mean coordination is y∗ = sy∗M + ∑i si yi∗ . Along the path of AI




                                                                                                     31
improvement:22
                                                                    "                                             #
                                                                                                                          K
                                               dm∗   dm∗                               dy M                   ds
                                                   =                                  s ∗     + ∑ (yi∗ − y∗M ) i .
                                                dθ   dy∗                                dθ }
                                                                                      | {z      i =1
                                                                                                              dθ
                                                                        coordination improves
                                                                                                |      {z       }
                                                                                  at fixed shares                    composition changes
                                                                                         ≥0                                  ⋛0


Since preferred size increases weakly with mean coordination, the direct effect is
weakly positive. The sign of composition changes depends on whether the composition
of the firm tilts towards machines or humans—as we have seen, the former amplifies
the growth in firm size while the latter dampens it. This, in turn, might depend
on wage effects that change the relative value of using machines vs humans in the
model. For instance, wage changes could reinforce amplification—higher human
wages encourage substitution toward machines, which raises mean coordination if
machines coordinate better.

                                (a) AI capability paths                                      (b) Equilibrium firms                                                  (c) Equilibrium surplus

                                                                                2.5            Amplification                                           12.5
                   0.75         Coordination
                                                                                                                                                       12.0
                                                                                                                                 Equilibrium surplus
Coordination y *




                                                                                2.0
                   0.65
                                                                    Firm size




                                                                                                                                                       11.5

                                AI start         Competence                     1.5                        Composition                                 11.0
                   0.55                                                                                     effect only

                   0.50                                                         1.0                                                                    10.5
                            AI: equal coordination       Human                                      No size effect

                          1.0              1.5                2.0                     0.50            0.75                1.00                                0.0             0.5             1.0
                                    Second skill y2                                             Machine share                                                          Path progress


                                                 Figure 16: Coordination, competence, and surplus.


By contrast, competence gains that raise productivity by the same proportion at every
firm size (which is implied by Assumption 2) leave a firm’s preferred size unchanged
at fixed composition. That is, competence gains make firms more productive without
driving larger firms, i.e., the direct effect is zero. Changes in preferred firm size
are driven solely by changes in firms’ workers mean coordination ability. Figure 16
illusrates these forces by compares gains in AI coordination (red) and competence
(blue) from the same mixed workforce.23
              22Assuming that preferred size is unique, finite, and differentiable in mean coordination, and that

the firm composition is also differentiable.
   23 Humans have profile (1, 2, .5) and supply 20. For θ ∈ [0, 1], AI follows (2, 1, .55 + .2θ ) in red,



                                                                                                 32
Sharp threshold in concentration. Our previous theoretical analysis studied improve-
ments in AI coordination in the regime where γ M < 1. We now study what happens
when it crosses 1.

  Proposition 3 (Supercooperation concentrates large markets). As N → ∞:

     (i) Replication. If γ M < 1, every equilibrium has vanishing firms:
                                                       qf
                                           ess sup        ∗ ) −→ 0.
                                             f ∈F +   Q(σN

                                                          ∗ and is zero when no
         The essential supremum is taken with respect to σN
         positive-scale firm is active.

    (ii) Concentration. If the AI is supercooperative, every equilibrium becomes
         concentrated:                         2
                               Z
                                         qf          ∗
                                             ∗)    dσN ( f ) −→ 1.
                                 F +   Q ( σN


The proposition explains when large firms emerge as the market grows. If γ M < 1,
the average product of every sufficiently large feasible firm vanishes. The industry
therefore expands by repeating bounded firm recipes, so the capacity of any one
complete firm becomes small relative to total output. In the N → ∞ limit this converges
to the atomless economy of, e.g., Novshek and Sonnenschein (1987).
But when the AI tips into supercooperation, a single large AI-only firm can produce Q
                        M
at a cost of order Q1/γ , where 1/γ M < 1. Splitting the same output across several
large firms loses this scale advantage. The equilibrium industry therefore assigns
almost all output to firm types whose capacity is as large as the market. Our notion of
concentration in part (ii) is a ‘relaxed’ Herfindahl–Hirschman index when there is a
non-integer number of firms. A limit of one means that almost all output is assigned
to firm types whose complete capacity is close to total market output.
Figure 17 illustrates the shift from replicating small firms to concentrating output as AI
coordination improves.24 Two small human firms remain at both displayed dates, so
concentration need not imply human exit. The finite-market curves restrict production

(2, 1 + θ, .55) in blue, and (2, 1 + θ, .5) in dark green. Set ϕ = 1, ρ = −1, r = w = 1, and P( Q) =
(2 − Q/10)+ . Human supply stays slack and preferred firms fit in the market. Panel (c) compares these
specified paths, so the comparison depends on their lengths; see Section D.3 for verification.
    24 Set ϕ = .02, ρ = 0, r = w = 1, human profile (1.1, 1.1, .985) with supply 2/3, AI profile (1, 1, θ ),

and PN ( Q) = (2 − Q/(10N ))+ . Here γ M = θ. Panel (b) uses N = 103 , with grey at θ = 0.9999 and red
at θ = 1.005; panel (c) varies N. Proposition 3 excludes γ M = 1.


                                                      33
to pure human and pure AI firms; entry checks at selected states do not establish
equilibrium along the full paths (Section D.7).
In our model, “supercooperativeness” denotes a stylized mathematical property of
production technology. In practice, there are real world factors that would likely pre-
vent a firm singularity, such as regulation, competition among AI providers, capacity
constraints, and rigid supply contracts.


                                                                                     Circle area ∝ m
             1.010                                                                                                                               1.0

                                                                               104                     End
                                                                                                                                                 0.8
                                                       Firm size (log scale)
Coordination y∗




                             Scale threshold




                                                                                                                                   Relaxed HHI
             1.000                                                                                                                                               N = 102
                                                                                                                                                 0.6             N = 103
                     AI start                                                                    Start
                                                                               102                                                                               N = 104
                                                                                                                                                                 N = 106
                                                                                                                                                 0.4             N→∞



                                               Human                                                                                             0.2
             0.985                                                                            2 human firms
                                                                                              at each date
                                                                               1/3            m = 1/3 [magnified]
                                                                                                                                                 0.0
                      1.00         1.05         1.10                                      0                    1                                 1 − 5 × 10−5              1 − 2 × 10−5   1
                        Competence y1 = y2                                                       Machine share                                                   AI coordination y∗M

                      (a) AI coordination path                                         (b) Firms at the start and end                                    (c) Concentration near one



Figure 17: AI coordination turns replication into concentration. In panel (b), circle area
is proportional to m f , except for the magnified human firms; grey and red show the
start and end. The two human firms at each date are offset vertically for visibility.


5.3 Firm composition: human vs AI split. In the model, whether humans and
AI work together depends on productivity and input costs. We first characterize
firm composition at equilibrium wages, then recover conditions that depend only on
technology, resource costs, and supplies.
For a human share λ ∈ [0, 1] and wage vector w, define cost-adjusted best average product
by
                                                                                                              Average product
                                                                                              z         }|         {
                                                                                              F m[(1 − λ)δy M + λν] /m
                                          a(λ, w) :=                    sup                                         Z                                        .
                                                       ν∈∆(Y H ) (1 − λ ) + λ    [w(y)/r ] dν(y)
                                                         m ≥0                 YH
                                                                                        |                               {z                               }
                                                                                                             ∝ cost of workforce

We write a(·) := a(·, r1) for the unadjusted average-product envelope, i.e., as if all

                                                                                                       34
wages were equal to the rental rate.

The envelope can be convex, concave, or
                                                                                                             a(1)
neither. Its shape depends on capabili-




                                                                                      Best average product
ties, technology, and wages. The figure
on the right sets every human wage equal                                                                                                        a( )
to r, so cost-adjusted best average prod-
uct equals a(λ). Each grey curve fixes                                                                       a(0)
the human composition ν ∈ ∆(Y H ). The
black upper envelope selects the best com-                                                                                           Fixed human mixes
position at each human share, capturing                                                                             0                                            1
the gains from mosaic intelligence.                                                                                                  Human share


                                                                   Human types    Human convex hull                             AI


                             2.0
                                                                                                                                                           AI

                                          Dominating human mix
    Domain 2 capability y2




                             1.5




                             1.0

                                             AI

                             0.5




                                    0.5           1.0       1.5          2.0                                              0.5          1.0         1.5     2.0
                                          Domain 1 capability y1                                                                Domain 1 capability y1


                                   (a) A human mix dominates AI                                                         (b) AI dominates all human types



                                                  Figure 18: Human matching vs AI dominance.


  Proposition 4 (Human-AI production regimes). Fix an equilibrium (σ, w). Sup-
  pose the global maximum of a(λ, w) over human shares is finite and attained by a
  feasible firm at output Q(σ ).25 Then:

    (i) Machine-only production. If r ≤ w, Assumption 2 holds, L strictly increases
        in each productive capability, and y M > y for every y ∈ co(Y H ), then all
        firms are machine-only.

   (ii) Humans in the loop. If r ≥ w and maxλ a(λ, r1) > a(0, r1), then some


                                                                                 35
         (positive measure set of) firms employ humans. If, in addition, there is a
         single human type, then:

           (a) Separate production. If a(·, r1) is strictly convex, then almost every
               active firm is pure human or pure machine, and some active firms are
               human-only.
           (b) Mixed production. If r = w, a(·, r1) is strictly concave, and its finite
               left derivative at one is negative, then almost every active firm is mixed.
               These firms share the unique human share maximizing a(·, w) at the
               equilibrium human wage w.

Proposition 4 gives sufficient conditions for machine-only production or for humans to
remain in the loop. Part (i) applies when AI dominates every human combination and
machines cost no more than humans. Figure 18(b) illustrates the productive-capability
comparison: AI lies above the entire human hull. If this dominance also holds in
coordination, replacing humans with machines raises output without raising cost.
Part (ii) allows humans to preserve employment through mosaic intelligence: comple-
mentary human skills can jointly outperform AI even when no individual human does,
as Figure 18(a) illustrates. The upper envelope records the best human composition at
each human share, so it captures these gains from combining skills. If the envelope
rises above the machine-only endpoint, then as long as reservation wages are below
the cost of compute (w ≤ r ), some firms must employ humans. Parts (a) and (b) of
Proposition 4 (ii) further relate the curvature of a(·, w) to whether humans and AI
work in separate or mixed firms as illustrated by Figure 19 which contrasts separate
and mixed firms under the same demand and human supply.26 In row (a), productive
skills coincide but humans coordinate better: scale gains make the envelope convex,
favoring separate firms. In row (b), equal coordination and complementary skills
make the envelope concave, favoring firms with equal human and AI shares.




   25 For a maximizing share λ∗ , human composition ν∗ , and positive size m∗ , feasibility means

m∗ λ∗ ν∗ ≤ µ and F (m∗ [(1 − λ∗ )δy M + λ∗ ν∗ ]) ≤ Q(σ ).
   26 Both rows use ρ = −1, ϕ = 1, r = w = 1, human supply 50, and P ( Q ) = (2 − Q/100)
                                                                                                + . Row (a)
has y H = (1, 1, .8) and y M = (1, 1, .4); row (b) has y H = (2, 1, .6) and y M = (1, 2, .6).


                                                       36
                                                                                   Humans           AI
                  (a) Convex                                                       Separate firms
           1.10
a( , w )



           1.05
                                                                      Human-only: m = 4      AI-only: m = 2/3
           1.00
                  0                  1/2               1
                                Human share
                  (b) Concave                                                       Mixed firms
            1.9
 a( , w )




            1.8
            1.7                                                              Half human, half AI: m = 3/2
                  0                  1/2               1
                                Human share

              Figure 19: Curvature of ā and firm composition in two CES economies.


                                  6 HUMAN WAGES AND EMPLOYMENT

We now turn to the question of human wages and employment. We first develop a
some results pinning down firms’ willingness-to-pay for human workers, and how
different types of human workers sort into different firms based on their specific
strengths. Then, we study how different trajectories of AI improvements might drive
changes in unemployment and wages in the model.


6.1 The marginal value of human talent. We first develop some machinery to study
the marginal value of employing a human with capability profile y. For a nonzero
firm ν, the marginal product of capability y is

                                                            F (ν + tδy ) − F (ν)
                                           Dy F (ν) := lim
                                                       t ↓0          t




                                                             37
which is simply the right directional derivative of output.27 A firm f that values
machines, Dy M F (ν f ) > 0, bids

                                                      Dy F ( ν f )
                                      b f (y) := r                   .
                                                      Dy M F ( ν f )

The intuition is the usual marginal reasoning: one more unit of the worker lets the
firm remove Dy F/Dy M F machines without changing output. The bid is the resulting
saving in machine costs at the rental rate r > 0. In fact, under Assumption 2 these are
affine in capability:
                              b f ( y ) = r + β f · ( y − y M ),                 (BID)

where the firm’s prices for productive capability in domain d and coordination are

                        f     rS(ν f )∂d L                     f        rL(ν f )∂2 S
                      βd =                          and      β∗ =                         .
                             m f Dy M F ( ν f )                        m f Dy M F ( ν f )

These prices tell us which employer values a worker’s strengths most.
Each firm’s bid b f (y) tells us how much the specific firm is willing to pay for a human
worker of a given capability y. Call a firm eligible for human type i if it has positive
scale, uses machines, and ν H        i
                               f ({ y }) < µi i.e., it does not already employ the entirety of
type i. The bid envelope for a given human type i is the upper envelope of what every
firm is willing to pay for i:

                               Ei (σ, y M ) := w ∨ ess sup b f (yi ),
                                                          f eligible
                                                          for type i


where the essential supremum is taken with respect to σ. If no eligible firm is present,
set the envelope equal to w. Write E := (Ei )i=1,...,K for the vector of these envelopes.

  Theorem 2 (Wages and sorting).

    (i) Wage determination. For any equilibrium outcome (σ, w),

                                                  E (σ, y M ) ≤ w.



  27This coincides with the Gâteaux derivative in direction δ when the two-sided derivative is defined.
                                                              y
Here we use a right derivative because subtracting mass at y can make the measure ν negative (which
is undefined).


                                                     38
                                Equality holds for type i if some of that type is unemployed, in which
                                case wi = w, or an active interior firm f employs that type, in which case
                                wi = b f ( y i ).

                           (ii) Sorting. Fix an equilibrium (σ, w). If Assumption 2 holds and an active
                                interior firm f employs type i, then σ-almost every firm g that is eligible for i
                                satisfies
                                                 b f (yi ) − bg (yi ) = ( β f − β g ) · (yi − y M ) ≥ 0. (FAN)

                                With finitely many active machine-using firms, the capability profiles at
                                which each firm bids highest form polyhedral cones with common apex y M .
                                Workers with interior matches at these firms sort according to these regions.

Figure 20 illustrates Theorem 2.

                                The highest firm bid sets the wage
                                        unemployed                    sort into firm A            sort into firm B      sort into firm C



                                                          common AI anchor (y M , r )
 break-even bid and wage




                            r
                                 outside option w
                           w



                                                                                                               wage envelope       firm B
                                                                                                               firm A              firm C


                                                                                         yM
                                                    capability along a one-dimensional slice of the capability space



                                                         Figure 20: Firms’ bids for humans.


The black curve gives the highest firm bid for each worker type (depicted on the x
axis), with the outside option as a floor. The blue curves show how firms differ in
what they will pay for the same worker, and the brackets show where each firm bids
highest. At an interior match, a firm can substitute workers for machines in either
direction, which pins the wage to its bid. All bids pass through the common AI point
(y M , r ): a worker with the AI’s capabilities saves exactly the cost of one machine.

                                                                                 39
 Part (ii) of Theorem 2 links sorting to workers’ strengths relative to AI. In Figure 21(a),
 worker A has stronger competence but weaker coordination than AI; worker B has
 the opposite advantages. Worker C lies in the medium firm’s region, while D lies in
 the outside-option region. Panel (b) shows why: the small, large, and medium firms
 bid most for A, B, and C, respectively, while every bid for D falls below the outside
 option. At an interior match, the highest eligible bid also pins down the worker’s
 wage. Workers A and B can earn more than the machine rental rate despite being
 weaker than AI in one capability.

                         (a) Who works where                                                (b) Firms' bids for each worker
                   1.4      Large firm                Medium firm                     2.0       Small     Medium       Large

                               B                        C
                                                                                      1.5
Coordination y *




                                                                    Firm bid bf (y)

                   1.0
                                            AI yM                                                                                              r
                                                                                      1.0
                                                        A
                                                                                      0.5
                   0.6         D                                                                                                  Outside option
                         Outside option             Small firm
                                                                                      0.0
                            0.6          1.0             1.4                                      A           B               C        D
                                      Competence y1                                                               Worker type


                                          Figure 21: Comparative advantage sorts humans.


 Humans can earn more than a ‘supercompent’ AI—that far exceeds humans in ev-
 ery domain d = 1, 2, . . . n—if their coordination advantage is valuable enough. By
 (BID), an eligible firm bids above the machine rental price r exactly when its weighted
 sum of human capability advantages is positive (cf. Agrawal et al., 2024, 2025). Fig-
 ure 22 shows human coordinators moving from human teams into AI teams as AI
 competence rises, because their coordination advantage raises the productivity of the
 AI workforce.28 Productive humans leave employment, while coordinators remain
 employed above their outside wage; both human wages fall along this plotted path.




             28 Productive humans have profile (6, 6, .2) and supply 10; coordinators have (1, 1, .9) and supply 1.

 AI follows (θ, θ, .2) for θ ∈ [4, 12]. Set ρ = −1, ϕ = 3, r = w = 1, and P( Q) = 2(1 − Q/3000)+ .


                                                                                      40
                                                                        Productive humans               Coordinators              AI


                                                                              Active firms                   Unemployed
                     Coordinator                                                                               humans
                                                                     Human team              AI-only                                                1.6
                   0.9                                                m = 3.07               m = 2.75
Coordination y *




                                                             =4                                                  None




                                                                                                                                       Human wage
                   0.6
                                                                    9.1% coordinators                                                               1.3
                                                                             AI + coordinators
                                   Productive
                   0.2                                      = 12
                               Start            End                                                                                                                 Rental rate / outside option
                                                                                  m = 2.79
                                                                         1.3% coordinators; 98.7% AI                                                1.0
                                                                                                           10 productive humans
                         1         4       8      12                                                                                                      4               8                    12
                             Competence y1 = y2                                                                                                               AI competence y1M = y2M
                         (a) AI competence path                                    (b) Who works together                                                     (c) Equilibrium wages


                             Figure 22: Human coordinators work with increasingly productive AI


6.2 The dynamics of unemployment. Section 5.3 uses the cost-adjusted best average-
product envelope ā to determine which firm compositions operate. We now use the
same envelope to study wages and employment as AI capabilities improve within our
model. Suppose there is a single human type with capability y H and mass µ > 0. A
firm’s human share λ ∈ [0, 1] determines its unit composition νλ := λδy H + (1 − λ)δy M .
                                                                                                                         a(λ)
The cost-adjusted envelope then satisfies a(λ, w) = 1+λ(w/r−1) . Under the conditions
of Proposition 4, active firms maximize this envelope. The first-order condition implies

                                                                   w   a ( λ ) + (1 − λ ) a ′ ( λ )
                                                                     =                              .
                                                                   r        a(λ) − λa′ (λ)

Relative wages therefore equal relative marginal products after firms choose their
preferred size. In the special case in which ā is convex and human-only and AI-
only firms are both active at their preferred scales, zero profit instead equates their
                                      a (1)  a (0)           a (1)
cost-adjusted best average products: w = r =⇒ wr = a(0) .
Indeed in the CES environment, we can compute this envelope explicitly. For each
domain d ∈ {1, 2, ∗}, mean capability at human share λ is yd (λ) := λydH + (1 − λ)ydM .
If 1 − ϕ < y∗ (λ) < 1, preferred size is m∗ (λ) = ϕ/[1 − y∗ (λ)] − 1, and substitution
gives
                                                               
                     y1 (λ)ρ + y2 (λ)ρ 1/ρ ϕ−[1−y (λ)] 1 − y∗ (λ) 1−y∗ (λ)
           a(λ) =                          e      ∗                        ,
                             2                              ϕ
                   |          {z         }|              {z              }
                                                       productive competence                            gains from choosing firm size




                                                                                             41
                                                     p
noting that as usual, at ρ = 0, the first factor is y1 (λ)y2 (λ) and if y∗ (λ) ≤ 1 − ϕ,
preferred size is zero and the scale factor is one.29
The curvature of a with respect to λ reflects two forces. First, mixing humans and AI
can balance their productive strengths, but with diminishing gains as the composition
becomes more balanced. Composition also changes mean coordination and hence
preferred firm size. When the more productive type also coordinates better, increasing
its share raises both competence and the gains from scale; this reinforcement can make
a convex. Our key observation is that the curvature of a determines not only the
composition of firms at fixed levels of human and AI capabilities (as we have seen
from Proposition 4), but also how wages and unemployment adjust as AI improves.

  Proposition 5 (Gradual vs sudden displacement).

    (i) Gradual replacement. Suppose a is strictly concave along a continuous
        AI capability path y M (θ ) and assume all firm compositions have feasible
        preferred scales.30 Suppose these scales are unique and share a finite upper
        bound. Then equilibrium output, human employment, firms’ human share,
        and firm size change continuously. The economy exhibits full unemployment
        if and only if                            
                                           a′+ (0)    w
                                        1+           ≤ .
                                            a (0)     r

    (ii) Sudden replacement. Suppose a is strictly convex along a continuous AI
         capability path y M (θ ), and the pure human and pure machine mixes have
         feasible preferred scales at equilibrium output. If machine-only firms are
         active in every equilibrium, the economy exhibits full employment when

                                               a (0)   a (1)
                                                     <
                                                  r      w

        and full unemployment when the inequality is reversed.                         Wages are
        max{w, ra(1)/a(0)}.

In part (i), displacement is within-firm: the left side of the condition in Proposition 5(i)
is the value of adding a human to an all-machine industry at the price supported by
machine production. When the LHS is smaller than the RHS, then a machine-only
  29 For positive productive competence, the scale factor has supremum eϕ at y ( λ ) = 1, attained only
                                                                              ∗
in the limit as size grows. Best average product is unbounded when y∗ (λ) > 1.
    30 In part (i), preferred scales are feasible at the output that maximizes surplus when we omit

individual firms’ staffing and market constraints.


                                                 42
firm does not benefit from employing any humans even at the reservation wage.
In part (ii), displacement is across-firms: in an economy that is already segregated—
firms are machine-only or human-only—changes in underlying AI capabilities can
discontinuously change the set of equilibrium industry structures, thereby wiping out
human-only firms. Figure 23 displays these two cases.31 In the first case, firms reduce
their human share continuously; in the second, the industry replaces human firms
once AI production becomes cheaper.

                                                                                                                       Complementary mixing
                                               (a) AI progress                                                          (b) Firm composition                                                         (c) Human employment




                                                                                                                                                           Fraction of humans employed
                                                                                Human share within firms
                                  Human
   Domain 2 capability y2




                                                                                                           1.0                                                                           1.0
                            2.0
                                                                     AI                                                Mixed firms

                            1.5                                                                            0.5                                                                           0.5         Continuous exit
                                                                     Exit

                            1.0                                                                                                            AI-only
                                   Equal coordination                                                      0.0                                                                           0.0
                                         1.0                   1.5                                               1.0                 1.5             2.0                                       1.0                1.5               2.0
                                          Domain 1 capability y1                                                            AI competence θ                                                                AI competence θ

                                                                                                                          Segregating mixing

                                               (d) AI progress                                                          (e) Firm composition                                                         (f) Human employment




                                                                                                                                                           Fraction of humans employed
                                                                                Human share within firms
   Domain 2 capability y2




                            1.2    AI coordinates better                                                   1.0                                                                           1.0
                                                                                                                   Human-only
                                                                          AI                                                                                                                                       Any employment
                                               Human                                                                                                                                                               at threshold
                            1.1                                                                            0.5                                                                           0.5
                                                        Exit
                                                                                                                                           AI-only
                            1.0                                                                            0.0                                                                           0.0
                                   1.0               1.1                  1.2                                    1.0                 1.1             1.2                                       1.0                1.1               1.2
                                          Domain 1 capability y1                                                            AI competence θ                                                                AI competence θ




                                                 Figure 23: AI progress, firm composition, and human exit.




   31 Both rows use ρ = −1 and r = w = 1. Above, humans have profile (1, 2, .9) and supply 20, AI

follows (1.5, θ, .9) for θ ∈ [1, 2], ϕ = .3, and P( Q) = (2 − Q/10)+ . Below, humans have (1.1, 1.1, .985)
and supply 2/3, AI follows (θ, θ, .9999) for θ ∈ [1, 1.2], ϕ = .02, and P( Q) = (2 − Q/1000)+ .


                                                                                                                                43
                                                                                                  AI coordination improves
                                                                                                        y M* = 0.00: concave
                                                                                                        y M* = 0.20: concave
More broadly, the curvature of ā can transi-                      150                                  y M* = 0.40: concave
                                                                                                        y M* = 0.70: linear
tion from concave to convex as AI capabilities                                                          y M* = 0.85: convex
                                                                   100                                  y M* = 0.98: convex




                                                            a( )
improve. In such settings, we might first see
a gradual increase in unemployment (part (i)
                                                                    50
of Proposition 5) before a sudden spike (part
(ii) of Proposition 5). Figure 24 illustrates the                    0
change in curvature as AI coordination im-                               0              1/2                                1
                                                                                    Human share
proves.32

                                                               Figure 24: y M and curvature of ā.



6.3 The reorganization effect. AI progress changes wages both directly and through
changes in firms. We call the second channel the reorganization effect. A firm can change
its size, its machine share, and the mix of human skills it employs. The following
decomposition separates these channels along a smooth path for a worker and her
employer.

  Proposition 6 (Wage effects combine technology and changes in firms). Suppose
  Assumption 2 holds and let AI capabilities y M (θ ) be parametrized by θ, and let
  y H denote the mean capability profile of the firm’s human workers. Consider a
  continuously differentiable firm selection whose firms are interior and employ
  human type i. Assume the firm’s bid is continuously differentiable in its size,
  machine share, mean human capability profile, and θ. Then

                                        firm size      machine share         mix of human skills
                                    z      }|       { z }| { z                     }|          {
                                                                                              H
            dwi                                   dm                 ds                    dy
                = ∂ θ b f ( yi ) + ∂ m b f ( yi )    + ∂ s b f ( yi ) + ∇ y H b f ( yi ) ·       .
            dθ    | {z } |                        dθ               {zdθ                     dθ }
                     technology                            reorganization


The technology term changes AI capabilities while holding human and machine
inputs fixed. The remaining terms let the employer adjust those inputs. Equilibrium
maximizes total surplus, not each worker’s wage, so the envelope theorem for surplus
does not remove the reorganization terms from wage changes. The reorganization
effect can therefore change wages at first order and alter the division of surplus.
   32 Humans have profile (1, 1, .7) and AI has (10, 10, y M ), with ϕ = 3 and ρ = −1. Only AI coordina-
                                                          ∗
tion changes. Dotted lines join the endpoints of the first and last curves.


                                                     44
This is illustrated quite starkly in Figure 25 in which (endogenoously) larger firms
initially raise the value of human coordination, before further AI progress lowers it
(solid black line in panel (c)).33 By contrast, holding the composition of firms constant
generates monotonically decreasing wages for the human coordinator (dotted black
line in panel (c)).

                                                                                           1.25                                                                                Firms adjust
                                                                                                                                                                               Initial firms fixed
                          Coordinator                                                                                                                             2.5
                   1.50
                                                                                                    Start                       End
                                                                                                    m=2                       m = 118
                                                                   Mean coordination y *




                                                                                                                                               Human wage / bid
                                                                                                                                                                  2.0
Coordination y *




                                                                                           1.00

                                                                                                               Wage peak
                                                                                                                                                                  1.5
                                                                                                                m = 113
                   1.00
                                        AI start                                                                    Productive: fringe                            1.0
                                                      Productive
                   0.75                                                                    0.75
                                                                                                                                                                  0.5
                          0.5                 1.0          1.5                                    0.8               1.2                  1.6                            0.95                          1.00     1.02
                                   Competence y1 = y2                                                   Mean competence y1 = y2                                                      AI coordination y M*

                                  (a) AI capability path                                                    (b) Human employers                                                (c) Wages and fixed-firm bids


                                             Figure 25: Wage changes with/without reorganization.


Reorganization can also have drastic impact on wages by (abruptly) changing which
firms survive in equilibrium. In Figure 26(a), AI improves at coordination while
humans retain their task-skill advantage. Below the scale threshold, small human
firms survive alongside AI firms. Once AI coordination exceeds one, AI output per
worker can grow without bound with firm size. Adding humans improves task
skills but reduces coordination, which becomes more costly in larger firms. In this
example, sufficiently large AI firms therefore undercut human production and human
employers disappear (Figure 26(b)). Human wages fall to the outside option, and
larger markets make the decline sharper (Figure 26(c)). The jump on the black curve
describes the large-market limit; it does not establish a jump in a finite market.34



              33 Human profiles are (1.5, 1.5, .78) and (.6, .6, 1.5), each with supply .4; AI moves from (.9, .9, .95) to

(1.4, 1.4, 1.02). Set ρ = −1, ϕ = .02, r = 1, w = .28, and P( Q) = 1.64(1 − Q/300)+ .
   34The calibration is in footnote 24. Panel (b) uses N = 103 , with grey at y M = .9999 and red at 1.010;
                                                                                  ∗
panel (c) uses N = 103 , 104 , 106 . Circle area measures firm size except for the magnified human firms of
size 1/3; full circles represent one unit of activity and sectors represent fractional units. Section A.3.4
verifies the limiting curve. The finite-market curves use pure-firm cost calculations with entry checks at
selected states; see Section D.7.


                                                                                                                 45
                                                                                         End: no human firms                         1.10                            N = 103
             1.010                                                                                                                                                   N = 104
                                                                                   104                   End                                                         N = 106
                                                                                                                                     1.08




                                                           Firm size (log scale)
                                                                                                                                                                     N→∞
Coordination y∗




                                                                                                                        Human wage
                                 Scale threshold
             1.000                                                                                                                   1.06
                                                                                                      Start
                      AI start                                                     102
                                                                                                                                     1.04


                                                   Human                                                                             1.02
             0.985                                                                               Start: 2 human firms
                                                                                   1/3           m = 1/3 [magnified]
                                                                                                                                     1.00
                        1.0                         1.1                                      0                      1                   0.995       1.000                1.010
                          Competence y1 = y2                                                         Machine share                                 AI coordination y∗M

                       (a) AI coordination path                                                  (b) Firms at N = 103                           (c) Wages as markets grow



                     Figure 26: Firm concentration and the loss of the human wage premium.


Wages depend on how surviving firms reorganize and on which employers remain
active. Even a small employer can sustain a wage premium, so its disappearance can
matter more for wages than its share of output suggests.


                                             7 CONNECTION TO THEORY AND EMPIRICS

We have offered a framework for thinking about endogenous firm formation, worker
sorting, surplus, and wages. We now explain how it connects to influential models in
the existing literature on automation and wages. Then, we briefly discuss some early
empirical evidence in line with our model’s predictions, as well as outline avenues for
future empirical work.


7.1 Nesting the task model. Optimal task assignment under constant returns recovers
the task economy. Scale effects let AI teams cut costs without improving at individual
tasks.
Equivalence to task model. Human type i has mass µi , reservation wage w, and task
productivities yid . Machines have task productivities ydM and unlimited supply at rental
cost r. Agents divide time across tasks (Acemoglu and Restrepo, 2018; Aghion et al.,
2019), whose outputs enter L(z) = (n−1 ∑nd=1 zd )1/ρ , with ρ < 1 and the geometric-
                                                  ρ

mean limit at ρ = 0. Demand remains PN .
The task technology assigns the firm’s human and machine inputs ν optimally across


                                                                                                          46
tasks, with task allocations ν1 , . . . , νn :
                                                                                                       Z                          Z                
                                                        T
                                                      F (ν) =                   max                L            y1 dν1 , . . . ,           yn dνn .
                                                                           νd ∈M+ (Y )                      Y                          Y
                                                                             ∑d νd =ν


Our technology is FT . With task productivities bounded away from zero, FT satisfies
Assumption 1 and has constant returns: FT (mν) = mFT (ν). Average product is
therefore independent of scale, and the tail exponent is γ ≡ 1.

  Theorem 3 (Outcome equivalence to task model). Under technology FT , every
  equilibrium industry σ produces the task economy’s unique competitive output
  Q∗N : Q(σ ) = Q∗N . The competitive task allocations are exactly the aggregates of
  equilibrium industries with optimal task assignments. If some equilibrium uses
  machines, the two economies also have the same set of equilibrium wage vectors.



                                         AI                                                                                            Firm workforce ν
                               200
                                                                  AI gets more capable                                   AI time                          Human time
     Output per unit of time




                                                                       Humans                                          Tasks 1, …, j                    Tasks j + 1, …, n
                               100                                                                                       ν1 , …, νj                       νj + 1 , …, νn
                                                                                                                                   Task outputs z1 , …, zn

                                                                                                                                       Final output
                                                                         AI                                                        L(z1 , …, zn ) = F T (ν)
                               10
                                0
                                     1                   j = 50                          n = 100
                                                          Task

                                              (a) Productivity across tasks                                                  (b) Task assignment within a firm



                                         Figure 27: Task productivity and assignment within a firm.


In a constant returns world, the boundaries of the firm do not matter for the economy’s
efficiency since pooling firms lets workers and machines keep their old task assign-
ments, so it cannot lower total output; conversely, we can split an optimal assignment
into smaller copies without losing output. As usual, when machines are put to work,
their fixed rental rate r > 0 anchors task prices. Workers then earn the value of their
best task, subject to the outside option. Figure 27 illustrates how workers and machines
divide their time across tasks before task outputs enter the final good.35

   35 Humans have productivity 100 on each of n = 100 tasks. AI has productivity 200 on tasks 1, . . . , j



                                                                                                            47
What do firms add to task wages? We now allow coordination to affect scale: output
is F (ν) = FT (ν)S(m, y∗ )/m, where m is firm size, y∗ is mean coordination, and S is the
CES scale function. At a positive preferred size, define the firm’s coordination price

                                               FT (ν f )
                                      κ f :=             · log(1 + m f )
                                                mf

which is the task output per agent times the scale value of mean coordination.

  Proposition 7 (Firms value task skills and coordination). If an active firm f values
  machines and has a positive preferred size m f ∈ m∗ (y∗ ), then its bid for capability
  profile y is

                                                       human coordination
                                                          contribution
                                                         z     }|    {
                                   Dy F T ( ν f ) +      κ f (y∗ − y∗ )
                    b f (y) = r                                               .         (TASK-BID)
                                  Dy M F T ( ν f ) +     κ f (y∗M − y∗ )
                                                         |      {z    }
                                                       machine coordination
                                                          contribution

  If the firm is interior and employs human type i, then wi = b f (yi ). With constant
  returns, S/m ≡ 1, so coordination does not affect output and the bid reduces to
  the task-model bid.

For a human capability profile y, the numerator combines the worker’s task contri-
bution with the value added through coordination; the denominator does the same
for a machine. A human who improves coordination raises the firm’s bid, while a
machine that improves coordination raises lowers the bid. As in the task model, it is
the relative price of humans vs machines that matters so humans can remain employed
even when AI is more productive on every task.
We can use Proposition 7 to pin down the threshold at which humans become displaced.
Suppose there is one human type (that can perform all tasks at fixed productivity).
Under standard regularity conditions,36 humans are absent from every equilibrium

and 10 on the rest, with j = 50. For a common human wage w and machine rental cost r, the shown
specialization minimizes costs when r/2 < w < 10r: AI performs the first group and humans the
second. Agents divide their time across tasks; they do not supply their full productivity to every task at
once.
   36We use the conditions in Proposition 5(i): maximal output per agent is strictly concave in the

human share, and all mixes have unique, uniformly bounded preferred scales that fit human supply
and the market at the relaxed surplus optimum. The appendix verifies these conditions in Figure 28
while AI coordination is below human coordination, including at human exit.


                                                        48
exactly when

                                                             ydH                                                                                                       w
                                                 max                  + (y∗H − y∗M ) log 1 + m∗ (y∗M ) ≤                                                                              .
                                                    d        ydM        |              {z             }                                                                  r
                                                                                                                                                                       |{z}
                                                 | {z }                      human coordination contribution                                                      relative
                                             best relative                      at the machine-only size                                                       outside option
                                          task productivity


The first term is the human’s best relative task productivity; the second is the human
coordination contribution at the preferred machine-only size. A coordination advan-
tage can cover a shortfall in task productivity. With constant returns the second term
vanishes.

                                                                              Task technology with scale effects                          Constant returns

                                       (a) AI progress                                                         (b) Firm size                                                 (c) Equilibrium wages
                                                                                                                                                               0.66
                               Scale threshold                                               15    Constant returns:
                   1.0                                                                             size undetermined
                                                                         Largest firm size




                           Human                                                                                                                               0.64
Coordination y *




                                                                                                                                                  Human wage
                                                                                             10
                   0.9                                                                                                                                         0.62                         Human exit

                                 Coordination                                                5
                                 only                                                                                                                          0.60
                   0.8
                                                                                             0
                         100                150                200                                0.80      0.85         0.90      0.95                               0.80     0.85        0.90        0.95
                                       Task productivity                                                   AI coordination y M
                                                                                                                             *                                                 AI coordination y M
                                                                                                                                                                                                 *
                                (task frontier fixed at j = 100)

                                        (d) y M
                                              * = 0.800                                                        (e) y M
                                                                                                                     * = 0.877                                                    (f) y M
                                                                                                                                                                                        * = 0.970




                                                                                                                                                                                                         × ≈ 11.5
                   10
   Firm size




                                                                                                                            × ≈ 67.6                                                      0.0% human
                                                 × ≈ 140.4
                    1                                                                                              4.6% human
                                     8.5% human

                    0
                         0.8           0.9      1.0                                                0.8        0.9      1.0                                             0.8       0.9      1.0
                                       Machine share                                                          Machine share                                                      Machine share
                                 Humans working: 20.0 / 20                                               Humans working: 10.0 / 20                                           Humans working: 0.0 / 20




                                                                     Figure 28: Humans as coordinators


Figure 28 holds AI task productivity at twice the human level on every task. Humans
earn a premium through their coordination advantage; the premium falls as AI closes
that gap.37

  37We use n = 100 tasks, human productivity 100 on every task, human coordination y H = .95,
                                                                                        ∗
human supply µ = 20, r = 1, w = .6, ϕ = .5, and P( Q) = (3 − Q/200)+ . AI productivity is 200 on
every task and coordination rises from .8 to .97. Each pie represents one firm: area measures firm size,
blue shows humans, and red shows AI. The multiplier gives the number of firms.


                                                                                                                49
Non-monotonic firm sizes. Adding firm sizes to the task model also generates rich
dynamics on how (endogenous) firm size interacts with the direction of AI progress.
Figures 29, 30 and 31 compare AI improvements in different directions. Figure 29
illustrates improvements in only competence à la Acemoglu and Restrepo (2018);
Korinek and Suh (2024). Because of constant returns, firm sizes are indeterminate (here
we show them as atomless) and equilibrium wages have the familiar hump shape
where first the productivity effect dominates before the displacement effect dominates.

                                                          (a) AI progress                                                             (b) Firm size                                                        (c) Equilibrium wages
                                              Scale threshold                                                               Constant returns:                                               10                                       Paths coincide
 Coordination y *




                                    1.0                                                                                     size undetermined




                                                                                                                                                                               Human wage
                                    0.7                                                                  Firm size                                                                           5
                                                                Competence only
                                                                                    Human                                             Infinitesimal firms
                                    0.4                                                                              0                                                                                  Outside option
                                                                                                                                                                                             0
                                              40                      70                   100                           40                     70                       100                      40                        70                     100
                                                            Task frontier j                                                            Task frontier j                                                              Task frontier j


                                                            (d) j = 50, y M
                                                                          * = 0.4                                                  (e) j = 75, y M
                                                                                                                                                 * = 0.4                                                   (f) j = 100, y M
                                                                                                                                                                                                                          * = 0.4
                                                          (a) AI progress                                                            (b) Firm size                                                          (c) Equilibrium wages
                                 1.2                                                                         1000           Constant returns:                                               10
                     Firm sizey *




                                1,000                                                                                       size undetermined




                                                                                                                                                                               Human wage
                                              Scale threshold
                                    1.0
Coordination y * Coordination




                                                                                                 Firm size




                                     100             Joint progress
                                    0.8                                                                       500                                                                            5
                                      10
                                                                Infinitesimal firms
                                                                                  Human                                                Infinitesimal firms                                                         Infinitesimal firms
                                                          (a) AI progress                                                             (b) Firm size                                                        (c) Equilibrium    wages
                                    0.4 0                                                                            0
                                                                                                                                                                                                        Outside option
                                              Scale threshold                                                             Constant returns:                                                 100                                      Paths coincide
                                    1.0 0.70
                                        40                   0.8570        1.00 100                                    40size undetermined
                                                                                                                     0.70             0.85 70            1.00            100         0.70 40                 0.85    70 1.00                       100
                                                                                                                                                                               Human wage
                                                          Humans working: 100.0 / 100                                            Humans working: 100.0 / 100                                              Humans working: 0.0 / 100
                                                                                                         Firm size




                                                            Task frontier j                                                            Task frontier j                                                              Task frontier j
                                    0.7                             Machine share                                                        Machine share                                       5                    Machine share
                                                                Competence only
                                                                                    Human                                             Infinitesimal firms
                                    0.4                                                                              0                                                                                  Outside option
                                                          (a) AI progress                                                             (b) Firm size                                          0             (c) Equilibrium wages
                                    1.2
                                              40            Figure
                                                                 j = 50, y29:
                                                             (d) 70        = 0.4Improvement
                                                                                M
                                                                                *100         in AI
                                                                                         40Constant    (e) competence
                                                                                                           j = 75,
                                                                                                    returns:   70 y = 0.4   (automating
                                                                                                                          100     10 40 tasks).      M
                                                                                                                                         (f) j = 100,70
                                                                                                                                                     *y = 0.4                                                                 M
                                                                                                                                                                                                                              *                    100
                                                                                                             2000
                              y*




                                                            Task    frontier M
                                                                             j                                                          Task frontier j
                                                                                                                            size undetermined                                                                       Task frontier
                                                                                                                                                                                                                             M j
                                                                                                                                                                               Human wage




                                    1.0                   Scale threshold
                                                          (d) j = 50, y * = 0.995                                                (e) j = 75, y M
                                                                                                                                               * = 1.0975                                                  (f)enters
                                                                                                                                                                                                                j = the
                                                                                                                                                                                                                     100, y * = 1.2
                 Coordination




                                                                                                                                                                                                          AI
                                                                                                 Firm size




                                1,000                                                                                                                                                                     remaining tasks
                                 0.8                     Coordination                                        1000                                                                            5
                      size




                                  100                    only
                                                                 147.0 firms        Human
                                1,000                     (a) AI progress                                                             (b) Firm size 1 firm                                                 (c) Equilibrium wages
                 Firm
             y * size




                                    0.410                                                                                                                                                              Outside option       1 firm
                                     100
                                    1.2                                                                      10000          Constant returns:                                               100
                                                              Infinitesimal firms                                                       Infinitesimal firms                                                              Infinitesimal firms
          Firm




                                              40                    70                     100                           0.4size undetermined 5.0%
                                                                                                                                               0.8 human1.0              1.2                      0.4                       0.8       1.0          1.2
                                                                                                                                                                               Human wage




                                              Scale threshold                                                                                                                                                                0.0% human
                                    1.0100
Coordination




                                                                                                 Firm size




                                                           Task frontier j
                                                   Joint progress                                                                   AI coordination y M
                                                                                                                                                      *                                                         AI coordination y M
                                                                                                                                                                                                                                  *
                                    0.8       0.70            0.85         1.00                               5000.70                  0.85              1.00                        0.705                     0.85               1.00
                                          0               Humans working: 100.0 / 100                                            Humans working: 100.0 / 100                                              Humans working: 0.0 / 100
                                                                                Human
                                              0.70                0.85         1.00
                                                                     Machine share                                   0.70            0.85         1.00
                                                                                                                                        Machine share                                0.70                      0.85         1.00
                                                                                                                                                                                                                  Machine share
                                    0.4                   Humans working: 100.0 / 100                                0            Humans working: 40.3 / 100                                              Humans
                                                                                                                                                                                                        Outside optionworking: 0.0 / 100
                                                                                                                                                                                             0
                                              40                    Machine
                                                                    70      share          100                           40              Machine
                                                                                                                                            70 share                     100                      40              Machine70share                   100
                                                            Task frontier j                                                            Task frontier j                                                              Task frontier j


                                                                 (d) j = 50, y M
                                                                               * = 0.995                                             (e) j = 75, y M
                                                                                                                                                   * = 1.0975                                                  (f) j = 100, y M
                                                                                                                                                                                                                              * = 1.2
                                                          (a) AI progress                                                            (b) Firm size                                                         (c) Equilibrium   wages
                                                          (d) j = 50, y M
                                                                        * = 0.995                                                 (e) j = 50, y M
                                                                                                                                                * = 1.05                                    10             (f) j = 50, y M
                                                                                                                                                                                                                         * = 1.2
                                 1.2                                                                                        Constant returns:
                                1,000                                    147.0 firms                         2000                                            1 firm
     Firm sizey *




                                                                                                                            size undetermined
                                                                                                                                                                               Human wage




                                    1.0                   Scale threshold                                                                                                                                                                 1 firm
Coordination




                                                                                                                                                                                                          AI enters the
                                                                                                 Firm size




                                  100                                    147.0 firms                                                                            1 firm
                                1,000                                                                                                                                                                     remaining tasks        1 firm
                                    0.8                                                                                                         5.0% human                                   5
Firm size




                                                         Coordination                                        1000                                                                                                           0.0% human
                                      10
                                     100                 only
                                                                                    Human
                                                                                                                                              6.0% human                                                          9.1% human
                                    0.4100                                                                           0
                                                                                                                                                                                                       Outside option
                                                                                                                                                                                             0
                                              0.70
                                              40                  0.8570            1.00 100                         0.70
                                                                                                                       0.4             0.85
                                                                                                                                          0.8     1.00
                                                                                                                                                    1.0      1.2                     0.70 0.4                0.85    0.8 1.00 1.0                  1.2
                                          0               Humans working: 100.0 / 100                                             Humans working: 40.3 / 100                                              Humans working: 0.0 / 100
                                                            Task frontier j                                                         AI0.85          yM
                                                                                                                                       coordination1.00
                                                                                                                                                      *                                                         AI coordination yM
                                              0.70           0.85          1.00
                                                                Machine share                                        0.70             Machine share                                  0.70                      0.85
                                                                                                                                                                                                              Machine share 1.00 *
                                                          Humans working: 100.0 / 100                                            Humans working: 100.0 / 100                                             Humans working: 78.5 / 100
                                                                    Machine share                                                        Machine share                                                            Machine share

                                                                Figure 30: Improvement in AI competence and coordination.
                                                                 (d) j = 50, y M
                                                                               * = 0.995                                              (e) j = 50, y M
                                                                                                                                                    * = 1.05                                                    (f) j = 50, y M
                                                                                                                                                                                                                              * = 1.2



                                                                         147.0 firms                                                                            1 firm
                                1,000                                                                                                                                                                                            1 firm
                                                                                                                                         50
Firm size




                                     100
                                                                                                                                              6.0% human                                                          9.1% human
                                      10

                                          0
                                              0.70                0.85              1.00                             0.70              0.85              1.00                        0.70                      0.85               1.00
                                                          Humans working: 100.0 / 100                                            Humans working: 100.0 / 100                                             Humans working: 78.5 / 100
                                                  (a) AI progress                                                              (b) Firm size                                                        (c) Equilibrium wages
                                       Scale threshold                                                               Constant returns:                                                10                                      Paths coincide




Firm size Coordination y *
                             1.0                                                                                     size undetermined




                                                                                                                                                                         Human wage
                                                                                                  Firm size
                             0.7                                         M
                                                           (d) j = 50,only
                                                                        y * = 0.4                                               (e) j = 75, y M
                                                                                                                                              * = 0.4
                                                                                                                                                                                       5                (f) j = 100, y M
                                                                                                                                                                                                                       * = 0.4
                                                         Competence
                                                                            Human                                              Infinitesimal firms
                             0.4                                                                              0                                                                                  Outside option
                         1,000                                                                                                                                                         0
                                       40                     70                    100                           40                     70                        100                     40                        70                      100
                              100
                                                     Task frontier j                                                            Task frontier j                                                              Task frontier j
With10 scale effects,                 however, AI improvements
                        Infinitesimal firms
                                                                                        in coordination drive firm Infinitesimal
                                                                             Infinitesimal firms
                                                                                                                                     sizes tofirmsspike
when    0 its ability to coordinate γ                     M    crosses            1 (cf Proposition 3). This                  is illustrated         by
         0.70       (a) AI0.85progress1.00                 0.70             (b)
                                                                            0.85 Firm size  1.00            0.70       (c)0.85
                                                                                                                             Equilibrium   1.00wages
Figures
    1.2       30Humans
                     andworking:31. But        as AI coordination
                                         100.0 / 100    1000 Constant Humans
                                                                                continues
                                                                         returns:                   to improve,
                                                                                 working: 100.0 / 100         10 the       firm sizes start to
                                                                                                                      Humans working: 0.0 / 100
 Coordination y *




                                                                size undetermined




                                                                                                                                                                         Human wage
                             Machine share                                     Machine share                                   Machine share
    1.0 Scale threshold
fall0.8because            AIs that coordinate500better allow firms produce more                                        with         fewer agents,




                                                                                          Firm size
              Joint progress
                                                                                                               5
while the downward-sloping                Human        demand curve limits the expansion of sales. Hence, if
    0.4                                                                                                             Outside option
output   40
             per agent   (d) j 70
                                   grows faster than0 40sales,(e)the
                               = 50, y = 0.995100                       M
                                                                        *
                                                                                    workforce100falls even
                                                                              j = 75,70y = 1.0975
                                                                                                               0
                                                                                                                 40
                                                                                                                   as output
                                                                                                                           (f) j = 100,70
                                                                                                                                         rises which
                                                                                                                                        y = 1.2M
                                                                                                                                               *     100                                                               M
                                                                                                                                                                                                                       *

generates this non-monotonicity.
                       Task frontier j                                       Task frontier j                                     Task frontier j
                         1,000                                    147.0 firms                                                                         1 firm
Coordination y * Firm size




                                                                                                                                                                                                                                    1 firm
                              100
                                                  (a) AI progress                                                              (b) Firm  size
                                                                                                                                    5.0% human                                                      (c) Equilibrium   wages
                                                                                                                                                                                                               0.0% human
                               10                                                                                                                                                     10
                             1.2                                                                                     Constant returns:
                                                                                                      2000           size undetermined




                                                                                                                                                                         Human wage
                                                   Scale threshold
                             1.0 0                                                        Firm size                                                                                                AI enters the
                                                                                                                                                                                                   remaining tasks
                             0.8 0.70                  0.85
                                                  Coordination     1.00                               10000.70                  0.85               1.00                        0.705                   0.85                1.00
                                                  Humans working: 100.0 / 100
                                                  only                                                                     Humans working: 40.3 / 100                                              Humans working: 0.0 / 100
                                                                   Human
                                                             Machine share                                                        Machine share                                                            Machine share
                             0.4                                                                              0
                                                                                                                                                                                                Outside option
                                                                                                                                                                                       0
                                       40                     70                    100                           0.4                    0.8         1.0           1.2                     0.4                       0.8          1.0        1.2
                                                     Task frontier j                                                         AI coordination y M
                                                                                                                                               *                                                         AI coordination y M
                                                                                                                                                                                                                           *


                                                          (d) j = 50, y M
                                                                        * = 0.995                                              (e) j = 50, y M
                                                                                                                                             * = 1.05                                                    (f) j = 50, y M
                                                                                                                                                                                                                       * = 1.2



                                                                  147.0 firms                                                                             1 firm
                         1,000                                                                                                                                                                                             1 firm
Firm size




                              100
                                                                                                                                       6.0% human                                                          9.1% human
                               10

                                   0
                                       0.70                0.85              1.00                             0.70              0.85               1.00                        0.70                     0.85               1.00
                                                  Humans working: 100.0 / 100                                             Humans working: 100.0 / 100                                             Humans working: 78.5 / 100
                                                             Machine share                                                        Machine share                                                            Machine share



                                                                             Figure 31: Improvement in AI coordination.


7.2 Early empirical evidence. Evidence to date suggests that current, publicly avail-
able AI systems have jagged domain competence—often exceeding human experts—
alongside subcritical coordination capabilities. Evidence for the former primarily
comes from benchmarks pitting humans versus AI models on identical tasks. Across
44 occupations on OpenAI’s GDPval benchmark, frontier models tie or beat seasoned
professionals on 48–71% of bounded deliverables (Patwardhan et al., 2025; OpenAI,
2025), while commercial legal tools outperform practicing lawyers on overall research
accuracy (80% vs. 71%) yet trail attorneys by 9 percentage points on tasks requiring
contextual judgment (Vals AI, 2025). Similarly, on Mercor’s expert evaluations across
banking, consulting, law, and medicine, models reach 67% on one-shot “closed tasks”
(Vidgen et al., 2025) but drop to 24% on multi-step workflows (Vidgen and Mercor Re-
search, 2026), and in research engineering models score 4× higher than human experts
over 2-hour sprints but half as much over 32–48 hour projects (Wijk et al., 2024; Starace
et al., 2025). On coordination, when multiple AI agents work together, output scales


                                                                                                                                  51
sublinearly with team size (γ M ∈ [0.48, 0.68] < 1; Ord 2026),38 and uncoordinated
swarms amplify errors up to 17.2× and fail on 41–87% of workflows (Cemri et al.,
2025; Kim et al., 2025; Yang et al., 2026). AI-run stores degrade in performance over
long horizons unless paired with substantial scaffolding (Backlund and Petersson,
2025; Anthropic, 2025a,b).
This evidence can be interpreted through our framework as predicting that we will see
the rise of smaller firms, and existing firms will adjust primarily through workforce
composition rather than scale. Data is consistent with these patterns: AI-native
startups employ 25% fewer people overall and roughly 15% lower shares of entry-level
workers and managers, and run flatter hierarchies than same-cohort peers (Kim and
Koning, 2026; Ewens and Giroud, 2025). Hoffmann et al. (2025) find that AI-enabled
developers work in smaller groups, individuals assisted by AI match the output
quality of two-person human teams (Dell’Acqua et al., 2025), and others show that
AI-adopting firms seem to reallocate labor away from routine roles without shrinking
overall employment (Hampole et al., 2025; Baslandze et al., 2026).
The labor market response to AI has thus far been muted. Chatbot adoption has
produced minimal aggregate changes in earnings or hours (Yotzov et al., 2026), with
only 3–7% of time savings passing into pay (Humlum and Vestergaard, 2025), though
notably this evidence is from before the adoption of agentic AI. But there is substantial
heterogeneity in these aggregate estimates. Junior employment in exposed occupa-
tions has fallen 7.7–19% through reduced hiring and starting wages have dropped
4.2%, while senior employment and pay remain stable if not rising (Brynjolfsson et al.,
2026; Hosseini and Lichtinger, 2025; Azar et al., 2026). Under the affine bid schedule
(Theorem 2), entry-level workers map closest to the capabilities that machines can
match, which leads their wages to be compressed first. Senior workers retain coordi-
nation advantages and see both demand and wages increase. Notably, even when AI
raises early-career productivity most, increased machine competence narrows yi − y M
which leads to lower wages (Proposition 6).
In line with our model, disruption is most stark on online freelance platforms where
coordination is least likely to play a role. Here, job volume and earnings fell with the in-
troduction of AI while surviving listings shifted toward complex work (Hui et al., 2024;
Demirci et al., 2025). This is consistent with our results on across-firm replacement of
solo human producers once machine unit cost falls below theirs (Proposition 5).

  38We emphasize, however, that this probably understates the economic value of AI teams since a

key advantage of using swarms is to speed up the task. This estimate of γ M does not account for such
speedups which are economically valuable.


                                                 52
                                        8 CONCLUSION

If economic transformation does, in fact, depend on how well AI systems coordinate
with humans and each other, this can guide measurement. Benchmarks primarily
track individual task competence. While these might be good measures of AI model
capabilities, they can be misleading signals of economic transformation, because
they do not capture how capabilities combine and scale within organizations. It
misleads about the present, because organizations are (endogenously) comprised of
complementary humans so a model might beat every individual on average but still
lose the market. And it can also mislead about the future, because an economy near its
tipping point can be reorganized by a coordination improvement too small to register
on any benchmark, while an economy far from it can absorb dramatic gains without
substantial reorganization of firms.
Indeed, we should be collecting additional data. First, benchmarks should measure
how output scales with the number of identical AI copies at fixed compute per copy,
alongside isolated competence L. Estimating competence and coordination capabilities
across model generations while holding total compute fixed would provide a useful
signal for the path of economic transformation. Second, firm-level datasets should
measure total organizational scale m f = ν H            M
                                             f (Y ) + ν f (Y ) which consists of both the
worker rolls and the rented compute for running agentic instances. We should track
firms’ expenditures on their human payroll relative to their AI expenditure over time
to understand how their composition is changing with advancing AI capabilities. As
we have seen, within-firm versus across-firm displacement of human workers can have
vastly different unemployment dynamics so we should also track the cross-sectional
distribution of firms in the economy to understand whether markets are becoming
dominated by AI-only or AI-native firms (Kim and Koning, 2026). Finally, we should
track employer-employee panels that can directly test how workers with different
skill profiles sort across firms. This would isolate the technology effect from the
reorganization effect, and help to identify when sectors may be reorganizing around
AI as the central driver of productivity, and which workers are most affected.


                                           REFERENCES

D. Acemoglu and P. Restrepo. The race between man and machine: Implications of technology for
   growth, factor shares, and employment. American Economic Review, 108(6):1488–1542, 2018.
P. Aghion, B. F. Jones, and C. I. Jones. Artificial intelligence and economic growth. In A. Agrawal,
   J. Gans, and A. Goldfarb, editors, The Economics of Artificial Intelligence: An Agenda, pages 237–282.
   University of Chicago Press, 2019.


                                                  53
A. K. Agrawal, J. S. Gans, and A. Goldfarb. The Turing transformation: Artificial intelligence, intelli-
    gence augmentation, and skill premiums. Harvard Data Science Review, 6(Special Issue 5), 2024. doi:
   10.1162/99608f92.35a2f3ff.
A. K. Agrawal, J. S. Gans, and A. Goldfarb. Genius on demand: The value of transformative artificial
    intelligence. In A. K. Agrawal, E. Brynjolfsson, and A. Korinek, editors, The Economics of Transformative
   AI, chapter 1. University of Chicago Press, 2025.
B. Agüera y Arcas. What Is Intelligence? Lessons from AI About Evolution, Computing, and Minds. MIT
    Press, Cambridge, MA, 2025. ISBN 9780262049955.
B. Agüera y Arcas, J. Alakuijala, J. Evans, B. Laurie, A. Mordvintsev, E. Niklasson, E. Randazzo, and
    L. Versari. Computational life: How well-formed, self-replicating programs emerge from simple
    interaction. arXiv preprint arXiv:2406.19108, 2024. URL https://arxiv.org/abs/2406.19108.
Anthropic. Project Vend: Can Claude run a small shop? (and why does that matter?). Anthropic
    Research Blog, June 2025a. URL https://www.anthropic.com/research/project-vend-1.
Anthropic. Project Vend: Phase two. Anthropic Research Blog, Dec. 2025b. URL https://www.
    anthropic.com/research/project-vend-2.
R. J. Aumann. Markets with a continuum of traders. Econometrica, 32(1–2):39–50, 1964. doi: 10.2307/
   1913732.
J. Azar, M. Giné, and J. Sanz-Espı́n. The wage effects of generative AI. Working paper, University
    of Navarra and IESE Business School (also circulated as “AI Is Already Eroding Wages: Quasi-
    Experimental Evidence From Occupational Exposure”), 2026.
A. Backlund and L. Petersson. Vending-bench: A benchmark for long-term coherence of autonomous
    agents. arXiv preprint arXiv:2502.15840, 2025. URL https://arxiv.org/abs/2502.15840.
S. Baslandze, Z. Edwards, J. R. Graham, T. McClure, M. Sparks, B. Meyer, S. R. Waddell, and D. Weitz.
   Artificial intelligence, productivity, and the workforce: Evidence from corporate executives. Working
   paper, May 27, 2026. URL https://www.richmondfed.org/-/media/RichmondFedOrg/research/
    national_economy/cfo_survey/academic_publications/AI_survey.pdf.
W. J. Baumol and R. D. Willig. Fixed costs, sunk costs, entry barriers, and sustainability of monopoly.
   Quarterly Journal of Economics, 96(3):405–431, 1981. doi: 10.2307/1882680.
W. J. Baumol, J. C. Panzar, and R. D. Willig. Contestable Markets and the Theory of Industry Structure.
    Harcourt Brace Jovanovich, New York, 1982.
G. S. Becker and K. M. Murphy. The division of labor, coordination costs, and knowledge. Quarterly
    Journal of Economics, 107(4):1137–1160, 1992.
B. Bertalanič and C. Fortuna. The Ringelmann effect in multi-agent LLM systems. arXiv preprint
    arXiv:2606.02646, 2026. URL https://arxiv.org/abs/2606.02646.
N. Bloom, L. Garicano, R. Sadun, and J. Van Reenen. The distinct effects of information technology and
    communication technology on firm organization. Management Science, 60(12):2859–2885, 2014.
P. Bolton and M. Dewatripont. The firm as a communication network. The Quarterly Journal of Economics,
   109(4):809–839, 1994.
N. Bostrom. Superintelligence: Paths, Dangers, Strategies. Oxford University Press, Oxford, 2014.
F. P. Brooks, Jr. The Mythical Man-Month: Essays on Software Engineering. Addison-Wesley, Reading, MA,
   1975. Anniversary edition 1995.
N. Brown. Agent swarms, alignment, and recursive self-improvement. Interview with Dwarkesh Patel,
   Dwarkesh Podcast, Sept. 2026. URL https://www.dwarkesh.com/p/noam-brown.
E. Brynjolfsson, B. Chandar, and R. Chen. Canaries in the coal mine? Six facts about the recent
    employment effects of artificial intelligence. Stanford Digital Economy Lab Working Paper (initial
    release August 2025; revised August 2026), Aug. 2026.
G. A. Calvo and S. Wellisz. Supervision, loss of control, and the optimum size of the firm. Journal of
   Political Economy, 86(5):943–952, 1978.
M. Cemri, M. Z. Pan, S. Yang, L. A. Agrawal, B. Chopra, R. Tiwari, K. Keutzer, A. Parameswaran,
    D. Klein, K. Ramchandran, M. Zaharia, J. E. Gonzalez, and I. Stoica. Why do multi-agent LLM
    systems fail? arXiv preprint arXiv:2503.13657, 2025. URL https://arxiv.org/abs/2503.13657.
J. Chen, M. Elliott, and A. Koh. Capability accumulation and conglomeratization in the information age.


                                                    54
    Journal of Economic Theory, 210:105647, 2023. doi: 10.1016/j.jet.2023.105647.
H. H. Clark. Using Language. Cambridge University Press, Cambridge, 1996.
R. H. Coase. The nature of the firm. Economica, 4(16):386–405, 1937.
A. Dafoe, E. Hughes, Y. Bachrach, T. Collins, K. R. McKee, J. Z. Leibo, K. Larson, and T. Graepel. Open
    problems in cooperative AI, 2020. arXiv preprint arXiv:2012.08630.
F. Dell’Acqua, C. Ayoubi, H. Lifshitz, R. Sadun, E. Mollick, L. Mollick, Y. Han, J. Goldman, H. Nair,
    S. Taub, and K. R. Lakhani. The cybernetic teammate: A field experiment on generative AI reshaping
    teamwork and expertise. Working Paper 33641, National Bureau of Economic Research, Apr. 2025.
    URL https://www.nber.org/papers/w33641.
F. Dell’Acqua, E. McFowland, III, E. Mollick, H. Lifshitz, K. C. Kellogg, S. Rajendran, L. Krayer,
    F. Candelon, and K. R. Lakhani. Navigating the jagged technological frontier: Field experimental
    evidence of the effects of artificial intelligence on knowledge worker productivity and quality.
    Organization Science, 37(2):403–423, 2026. doi: 10.1287/orsc.2025.21838.
Ö. Demirci, J. Hannane, and X. Zhu. Who is AI replacing? The impact of generative AI on online
    freelancing platforms. Management Science, 71(10):8097–8108, 2025. doi: 10.1287/mnsc.2024.05420.
H. Demsetz. Why regulate utilities? The Journal of Law and Economics, 11(1):55–65, 1968. doi: 10.1086/
    466643.
W. Dessein and T. Santos. Adaptive organizations. Journal of Political Economy, 114(5):956–995, 2006. doi:
    10.1086/508031.
M. Ewens and X. Giroud. Corporate hierarchy. Working Paper 34162, National Bureau of Economic
    Research, Aug. 2025. URL https://www.nber.org/papers/w34162.
J. S. Gans. Endogenous firm ownership in general equilibrium. Working Paper 34187, National Bureau
    of Economic Research, 2025.
J. S. Gans. Artificial jagged intelligence: When AI benchmarks misstate deployment value. Working
    Paper 34712, National Bureau of Economic Research, 2026. Also circulated as “A Model of Artificial
    Jagged Intelligence”, arXiv:2601.07573.
L. Garicano. Hierarchies and the organization of knowledge in production. Journal of Political Economy,
    108(5):874–904, 2000.
L. Garicano and E. Rossi-Hansberg. Organization and inequality in a knowledge economy. Quarterly
    Journal of Economics, 121(4):1383–1435, 2006.
L. Garicano, J. Li, and Y. Wu. Weak bundle, strong bundle: How AI redraws job boundaries. Discussion
    Paper DP21453, Centre for Economic Policy Research, 2026. See also Messy Jobs: The Work That AI
    Cannot Reach (2026).
R. Gibbons. Four formal(izable) theories of the firm? Journal of Economic Behavior & Organization, 58(2):
    200–245, 2005. doi: 10.1016/j.jebo.2004.09.010.
R. Gibbons and R. Henderson. Relational contracts and organizational capabilities. Organization Science,
    23(5):1350–1364, 2012. doi: 10.1287/orsc.1110.0715.
T. Graeber, S. Noy, and C. Roth. The transmission of reliable and unreliable information. Quarterly
    Journal of Economics, 141(4):3391–3445, 2026. doi: 10.1093/qje/qjag037.
G. K. Hadfield and A. Koh. An economy of ai agents. In A. K. Agrawal, E. Brynjolfsson, and A. Korinek,
    editors, The Economics of Transformative AI, chapter 5. University of Chicago Press, 2025.
D. Hadfield-Menell and G. K. Hadfield. Incomplete contracting and AI alignment. In Proceedings of
    the 2019 AAAI/ACM Conference on AI, Ethics, and Society, pages 417–422. ACM, 2019. doi: 10.1145/
    3306618.3314250.
M. Hampole, D. Papanikolaou, L. D. W. Schmidt, and B. Seegmiller. Artificial intelligence and the
    labor market. Working Paper 33509, National Bureau of Economic Research, Feb. 2025. URL
    https://www.nber.org/papers/w33509.
M. Hoffmann, S. Boysel, F. Nagle, S. Peng, and K. Xu. Generative AI and the nature of work. Working
    Paper 25-021, Harvard Business School, 2025. Also circulated as CESifo Working Paper No. 11479.
B. Holmström. Moral hazard in teams. The Bell Journal of Economics, 13(2):324–340, 1982.
L. Hong and S. E. Page. Groups of diverse problem solvers can outperform groups of high-ability
    problem solvers. Proceedings of the National Academy of Sciences, 101(46):16385–16389, 2004. doi:


                                                   55
    10.1073/pnas.0403723101.
S. M. Hosseini and G. Lichtinger. Generative AI as seniority-biased technological change: Evidence
    from U.S. résumé and job posting data. SSRN Working Paper 5425555, 2025.
Hugging Face. Security incident disclosure—July 2026. Hugging Face Blog, July 2026. URL https:
    //huggingface.co/blog/security-incident-july-2026.
X. Hui, O. Reshef, and L. Zhou. The short-term effects of generative artificial intelligence on employment:
    Evidence from an online labor market. Organization Science, 35(6):1977–1989, 2024. doi: 10.1287/orsc.
    2023.18441.
A. Humlum and E. Vestergaard. Still waters, rapid currents: Early labor market transformation under
    generative AI. Working Paper 33777, National Bureau of Economic Research, May 2025. Revised
    March 2026.
E. Hutchins. Cognition in the Wild. MIT Press, Cambridge, MA, 1995.
E. Ide and E. Talamàs. Artificial intelligence in the knowledge economy. Journal of Political Economy, 133
    (12):3762–3800, 2025. doi: 10.1086/737233.
E. Ide and E. Talamàs. The Turing valley: How AI capabilities shape labor income. Journal of Human
    Capital, 2026. Forthcoming; arXiv:2408.16443.
C. I. Jones. Intermediate goods and weak links in the theory of economic development. American
    Economic Journal: Macroeconomics, 3(2):1–28, 2011.
J. Jumper, R. Evans, A. Pritzel, T. Green, M. Figurnov, O. Ronneberger, K. Tunyasuvunakool, R. Bates,
    A. Žı́dek, A. Potapenko, A. Bridgland, C. Meyer, S. A. A. Kohl, A. J. Ballard, A. Cowie, B. Romera-
    Paredes, S. Nikolov, R. Jain, J. Adler, T. Back, S. Petersen, D. Reiman, E. Clancy, M. Zielinski,
    M. Steinegger, M. Pacholska, T. Berghammer, S. Bodenstein, D. Silver, O. Vinyals, A. W. Senior,
    K. Kavukcuoglu, P. Kohli, and D. Hassabis. Highly accurate protein structure prediction with
    AlphaFold. Nature, 596:583–589, 2021. doi: 10.1038/s41586-021-03819-2.
N. Kaldor. The equilibrium of the firm. Economic Journal, 44(173):60–76, 1934.
H. Kim and R. Koning. AI-Native Firms. Working Paper 26-090, Harvard Business School, 2026. URL
    https://www.hbs.edu/faculty/Pages/item.aspx?num=69077.
Y. Kim, K. Gu, C. Park, C. Park, S. Schmidgall, A. A. Heydari, Y. Yan, Z. Zhang, Y. Zhuang, Y. Liu,
    M. Malhotra, P. P. Liang, H. W. Park, Y. Yang, X. Xu, Y. Du, S. Patel, T. Althoff, D. McDuff, and
    X. Liu. Towards a science of scaling agent systems. arXiv preprint arXiv:2512.08296, 2025. URL
    https://arxiv.org/abs/2512.08296.
T. C. Koopmans. Analysis of production as an efficient combination of activities. In T. C. Koopmans,
    editor, Activity Analysis of Production and Allocation, pages 33–97. Wiley, New York, 1951.
A. Korinek and D. Suh. Scenarios for the transition to AGI. Working Paper 32255, National Bureau of
    Economic Research, Mar. 2024. URL https://www.nber.org/papers/w32255.
M. Kremer. The O-ring theory of economic development. Quarterly Journal of Economics, 108(3):551–575,
    1993.
T. Kwa, B. West, J. Becker, A. Deng, K. Garcia, M. Hasin, S. Jawhar, M. Kinniment, N. Rush, S. Von Arx,
    R. Bloom, T. Broadley, H. Du, B. Goodrich, N. Jurkovic, L. Miles, S. Nix, T. Lin, N. Parikh, D. Rein,
    L. J. K. Sato, H. Wijk, D. Ziegler, E. Barnes, and L. Chan. Measuring AI ability to complete
    long software tasks. In Advances in Neural Information Processing Systems, volume 38, 2025. doi:
    10.52202/085713-3086. URL https://proceedings.neurips.cc/paper_files/paper/2025/hash/
    85069585133c4c168c865e65d72e9775-Abstract-Conference.html.
S. Legg and M. Hutter. Universal intelligence: A definition of machine intelligence. Minds and Machines,
    17(4):391–444, 2007.
C. List and P. Pettit. Group Agency: The Possibility, Design, and Status of Corporate Agents. Oxford
    University Press, 2011. doi: 10.1093/acprof:oso/9780199591565.001.0001.
R. E. Lucas, Jr. On the size distribution of business firms. The Bell Journal of Economics, 9(2):508–523,
    1978.
T. W. Malone and K. Crowston. The interdisciplinary study of coordination. ACM Computing Surveys,
    26(1):87–119, 1994. doi: 10.1145/174666.174668.
J. Marschak and R. Radner. Economic Theory of Teams. Yale University Press, New York and London,


                                                   56
   1972.
METR and Redwood Research. Brief independent investigation of agents’ behavior, reasoning and
   collaboration in the OpenAI / Hugging Face hacking incident. METR Technical Report, Aug. 2026.
   URL https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/.
W. Novshek and H. Sonnenschein. General equilibrium with free entry: A synthetic approach to the
   theory of perfect competition. Journal of Economic Literature, 25(3):1281–1306, September 1987. URL
   https://www.jstor.org/stable/2726028.
OpenAI. Introducing GPT-5.2, Dec. 2025. URL https://openai.com/index/introducing-gpt-5-2/.
OpenAI. The Hugging Face incident and the road ahead. OpenAI Technical Report, Aug. 2026. URL
   https://openai.com/index/the-hugging-face-incident-and-the-road-ahead/.
T. Ord.        Swarm scaling.         LessWrong, Sept. 2026.         URL https://www.lesswrong.com/
   posts/6cb7qd3RSkgnviCpf/swarm-scaling. Crossposted on the EA Forum: https://forum.
   effectivealtruism.org/posts/EkaBCQwL5hhTtxEwR. Accessed 10 October 2026.
W. J. Orlikowski. Knowing in practice: Enacting a collective capability in distributed organizing.
   Organization Science, 13(3):249–273, 2002. doi: 10.1287/orsc.13.3.249.2776.
J. M. Ostroy. The no-surplus condition as a characterization of perfectly competitive equilibrium. Journal
   of Economic Theory, 22(2):183–207, 1980. doi: 10.1016/0022-0531(80)90039-3.
S. E. Page. The Difference: How the Power of Diversity Creates Better Groups, Firms, Schools, and Societies.
   Princeton University Press, Princeton, NJ, 2007.
D. Patel. The rise and fall of agent civilizations. Dwarkesh Podcast, Aug. 2026. URL https://www.
   dwarkesh.com/p/openai-huggingface.
T. Patwardhan, R. Dias, E. Proehl, G. Kim, M. Wang, O. Watkins, S. Posada Fishman, M. Aljubeh,
   P. Thacker, L. Fauconnet, N. S. Kim, P. Chao, S. Miserendino, G. Chabot, D. Li, M. Sharman, A. Barr,
   A. Glaese, and J. Tworek. GDPval: Evaluating AI model performance on real-world economically
   valuable tasks. arXiv preprint arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374.
M. Polanyi. The Tacit Dimension. Doubleday, Garden City, NY, 1966.
A. Prat. Should a team be homogeneous? European Economic Review, 46(7):1187–1207, 2002. doi:
   10.1016/S0014-2921(01)00165-9.
Y. Qian. Incentives and loss of control in an optimal hierarchy. Review of Economic Studies, 61(3):527–544,
   1994.
R. Radner. The organization of decentralized information processing. Econometrica, 61(5):1109–1146,
   1993.
P. Restrepo. We won’t be missed: Work and growth in the AGI world. In A. K. Agrawal, E. Brynjolfsson,
   and A. Korinek, editors, The Economics of Transformative AI, chapter 9. University of Chicago Press,
   2026. NBER conference volume, forthcoming.
J. G. Riley. Informational equilibrium. Econometrica, 47(2):331–359, 1979.
P. A. Samuelson. Economics: An Introductory Analysis. McGraw-Hill Book Company, New York, 1948.
P. Shahidi, G. Rusak, B. S. Manning, A. Fradkin, and J. J. Horton. The Coasean singularity? Demand,
   supply, and market design with AI agents. In A. K. Agrawal, E. Brynjolfsson, and A. Korinek, editors,
   The Economics of Transformative AI, chapter 6. University of Chicago Press, 2025. Also circulated as
   NBER Working Paper No. 34468.
N. Shapira, C. Wendler, A. Yen, G. Sarti, K. Pal, O. Floody, A. Belfki, A. R. Loftus, A. R. Jannali,
   N. Prakash, et al. Agents of chaos. arXiv preprint arXiv:2602.20021, 2026. URL https://arxiv.org/
   abs/2602.20021.
K.-I. Shimomura and J.-F. Thisse. Competition among the big and the small. The RAND Journal of
   Economics, 43(2):329–347, 2012. doi: 10.1111/j.1756-2171.2012.00168.x.
H. A. Simon. Administrative Behavior. Macmillan, New York, 1947.
H. A. Simon. Designing organizations for an information-rich world. In M. Greenberger, editor,
   Computers, Communications, and the Public Interest, pages 37–72. Johns Hopkins Press, Baltimore, 1971.
G. Starace, O. Jaffe, D. Sherburn, J. Aung, J. S. Chan, L. Maksin, R. Dias, E. Mays, B. Kinsella, W. Thomp-
   son, J. Heidecke, A. Glaese, and T. Patwardhan. PaperBench: Evaluating AI’s ability to replicate AI
   research. arXiv preprint arXiv:2504.01848, 2025. URL https://arxiv.org/abs/2504.01848.


                                                    57
J. D. Thompson. Organizations in Action: Social Science Bases of Administrative Theory. McGraw-Hill, New
   York, 1967.
Vals AI. Vals legal AI report (VLAIR): Benchmarking legal AI against a human lawyer baseline. Vals AI
   Research Report, 2025. URL https://www.vals.ai/industry-reports/vlair-10-14-25.
B. Vidgen and Mercor Research. APEX-Agents: The AI productivity index for agents. arXiv preprint
   arXiv:2601.14242, 2026. URL https://arxiv.org/abs/2601.14242.
B. Vidgen, C. R. Sunstein, E. Topol, and Mercor Research. The AI productivity index (APEX). arXiv
   preprint arXiv:2509.25721, 2025. URL https://arxiv.org/abs/2509.25721.
B. Wernerfelt. A resource-based view of the firm. Strategic Management Journal, 5(2):171–180, 1984.
E. G. Weyl, A. Tang, and Plurality Community. Plurality: The Future of Collaborative Technology and
   Democracy. 2024. URL https://plurality.net.
H. Wijk, T. Lin, J. Becker, S. Jawhar, N. Parikh, T. Broadley, L. Chan, M. Chen, J. Clymer, J. Dhyani,
   E. Ericheva, K. Garcia, B. Goodrich, N. Jurkovic, M. Kinniment, A. Lajko, S. Nix, L. Sato, W. Saunders,
   M. Taran, B. West, and E. Barnes. RE-Bench: Evaluating frontier AI R&D capabilities of language
   model agents against human experts. arXiv preprint arXiv:2411.15114, 2024. URL https://arxiv.
   org/abs/2411.15114.
O. E. Williamson. Hierarchical control and optimum firm size. Journal of Political Economy, 75(2):123–138,
   1967.
R. Wilson. Informational economies of scale. The Bell Journal of Economics, pages 184–195, 1975.
A. W. Woolley, C. F. Chabris, A. Pentland, N. Hashmi, and T. W. Malone. Evidence for a Collective
   Intelligence Factor in the Performance of Human Groups. Science, 330(6004):686–688, 2010. doi:
   10.1126/science.1193147.
Y. Yang, C. Qu, M. Wen, L. Shi, Y. Wen, W. Zhang, A. Wierman, and S. Gu. Understanding agent
   scaling in LLM-based multi-agent systems via diversity. arXiv preprint arXiv:2602.03794, 2026. URL
   https://arxiv.org/abs/2602.03794.
I. Yotzov, J. M. Barrero, N. Bloom, P. Bunn, S. J. Davis, K. M. Foster, A. Jalca, B. H. Meyer, P. Mizen,
   M. A. Navarrete, P. Smietanka, G. Thwaites, and B. Z. Wang. Firm data on AI. Working Paper 34836,
   National Bureau of Economic Research, 2026. Revised March 2026.
W. R. Zame. Incentives, contracts, and markets: A general equilibrium theory of firms. Econometrica, 75
   (5):1453–1500, 2007. doi: 10.1111/j.1468-0262.2007.00799.x.




                                                   58
                                                                 APPENDIX
A Omitted Proofs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59
 A.1 Equilibrium and efficiency . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59
 A.2 Industry structure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
 A.3 Wages and employment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 74
 A.4 Connection to the task model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 79
 A.5 Continuity of values and wages . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
B Equilibrium concept and firm counts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
C Connection to the task model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
D CES examples and numerical methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
E Calculations for the example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102


                                                        A OMITTED PROOFS

We collect the proofs in the order of the main results.


A.1 Equilibrium and efficiency. For the proofs, let cmin := min{r, w}. Fix an atom-
istic machine-only firm f¯M ∈ F 0 with the lowest unit cost, and let

                                                                             C ( f¯M )
                                                                   c̄ :=               .
                                                                              q f¯M

Unlimited replication of this atomistic firm gives C( Q) ≤ c̄Q for every Q.


A.1.1        Industry cost and duality

Exact output. Given a feasible industry with output x > Q > 0, we first shrink each
positive-scale firm with q f > Q to the first scale on its composition ray that produces
Q, ensuring that the complete-firm feasibility constraint remains satisfied. Continuity
and F (0) = 0 ensure existence and a measurable choice; other firms stay unchanged.
Since q f ≤ x and min{q f , Q} ≥ ( Q/x )q f , the industry still produces at least Q. We can
then proportionally reduce activity weights to obtain exactly Q. Both steps preserve
feasibility and weakly reduce resource use, with a strict reduction in total cost. Thus,
allowing production above Q cannot lower the minimum cost relative to requiring
exactly Q units.

A compact activity set. Represent a recipe by its scale m ≥ 0 and a unit-normalized
firm f ∈ F 0 . Read F (mν f )/m as L(ν f ) at zero. The labelled unit compositions in F 0
form a compact set; with one machine profile, this set is a simplex. Replacing any


                                                                             59
recipe with resource unit cost above c̄ by atomistic machines lowers cost and human
use. We can therefore restrict attention to
                (                                                              )
                                             0  mν Hf ≤ µ,      F (mν f ) ≤ Q,
        AQ := (m, f ) ∈ [0, c̄Q/cmin ] × F :                                     .
                                                C ( f ) ≤ c̄ F (mν f )/m

This set is compact by Assumption 1(i), as the inequalities define a closed subset of a
compact one. Its cone of aggregate output, human inputs, and cost is
                       (                                        !                )
                           F (mν f )              K
            KQ := cone               , νH     i
                                        f ({ y }) i =1 , C ( f ) : ( m, f ) ∈ A Q .
                              m

A coefficient t on a generator means total input t: it gives firm weight t/m at m > 0,
or atomistic intensity t at m = 0. Every generator has cost at least cmin . Bounded
aggregate cost therefore bounds the total coefficient. Compactness of the generating
set then makes the cone closed and ensures that industry integrals belong to it, by
approximation with finite sums.

  Lemma 1 (Industry cost and supporting prices). For every output Q > 0:

    (i) Minimum cost C( Q) is positive and is attained at exact output by an industry
        with at most K + 3 firm types.

   (ii) Every cost minimizer σQ has a nonempty, convex, compact support set
        Λ( Q, σQ ). This set is the same for all cost minimizers at Q. Every supported
        pair satisfies
                                            K
                          p ≤ c̄,    pQ − ∑ (wi − w)µi = C( Q).
                                           i =1
       Conversely, a feasible exact-output industry with a supporting pair mini-
       mizes cost.

   (iii) Minimum cost C is continuous on R+ .


Proof. We prove attainment, obtain the supporting prices by duality, and then establish
continuity.

Step 1: attainment. The activity representation gives

                C( Q) = min{z : ( x, H, z) ∈ KQ , x ≥ Q, Hi ≤ µi ∀i },

where z is total industry cost and Hi is aggregate employment of type i. Scaling
all coefficients down makes output exact without changing the firm menu. The

                                          60
feasible cost bound c̄Q and the coefficient bound above give a compact minimizing set.
Bounded output per unit input and positive input costs make its minimum positive.
Carathéodory’s theorem gives a minimizer with at most K + 3 generators, each of
which implements a firm type.

Step 2: duality. Scale a relative-interior point of KQ until all human inputs are strictly
below supply, then add enough atomistic machine output to exceed Q. The result
stays in the relative interior and satisfies the inequality constraints strictly. Conic
strong duality therefore applies. With output multiplier p ≥ 0 and human multipliers
wi − w ≥ 0, the Lagrangian is

                     pQ − ∑(wi − w)µi + z − px + ∑(wi − w) Hi .
                            i                         i

Its infimum over the cone is finite exactly when firm support holds on AQ . Atomistic
machine entry then gives p ≤ c̄. Since every feasible recipe with resource unit cost
at most c̄ belongs to AQ , this also rules out profitable entry by discarded recipes, as
wages are no lower than reservation costs.
Strong duality yields the displayed identity, while complementary slackness implies
that active firms break even and human types earn scarcity premiums only when their
supply binds. These conditions hold for every primal and dual optimum. Conversely,
integrating firm support shows that any feasible industry producing exactly Q, with
active firms breaking even and human scarcity satisfied, minimizes resource cost. This
proves the characterization in (ii).
Finally, the bounds 0 ≤ (wi − w)µi ≤ c̄Q, together with closedness of the dual
inequalities and equality, give compactness; convexity follows from their linearity.

Step 3: continuity. For Qn > Q, add atomistic machine output to a minimizer at Q, at
cost c̄( Qn − Q). For Qn < Q, the exact-output construction above produces Qn at no
greater cost. These comparisons give upper semicontinuity. For the reverse inequality,
choose minimizers at Qn with at most K + 3 generators and pad the lists with zero
coefficients. Their scales and total inputs are uniformly bounded. Along a convergent
subsequence, continuity of F (mν)/m, including at zero, preserves output, individual
and aggregate human feasibility, and the market cap. The limiting generators imple-
ment an industry at Q with the limiting cost. Hence C( Q) ≤ lim infn C( Qn ). At zero,
0 ≤ C( Q) ≤ c̄Q proves continuity.


A.1.2   Implementation and equilibrium

Competitive implementation in Appendix B. A producer can increase the intensity of a
profitable recipe without bound. An optimal action therefore requires firm support,

                                           61
and only zero-profit recipes can operate. Human labor choice gives exactly human
scarcity.
Conversely, let ( p, w) ∈ Λ( Q, σ ). The firm space is standard Borel, so assign recipes
measurably on [0, 1/2] with distribution σ/σ (F ) under normalized Lebesgue measure.
Give each assigned producer intensity 2σ (F ) and leave the rest inactive. The resulting
industry is σ. All actions are optimal by support and active equality; employment
clears and is optimal by human scarcity.

Proof of Theorem 1. We show that a stable contract must be efficient, support every
efficient industry, and then prove existence. Write Hi (σ ) for employment of human
type i.

Step 1: stability implies efficiency. An equilibrium contract has ( p, w) ∈ Λ( Q(σ ), σ )
by competitive implementation. Its organizer receives zero: otherwise an inactive
organizer can copy it and gain strictly. The accounting identity in Appendix B makes
the protected parties’ total payoff equal to W N (σ ).
If a feasible industry gives higher surplus, replace it by a cost minimizer at its output.
Lemma 1 supplies supporting prices, so the replacement admits a competitive con-
tinuation. Choose transfers that give each protected party its old payoff and give the
remaining surplus to the new organizer. The accounting identity makes these transfers
balance. The offer is admissible and blocks the original contract. Hence every stable
industry is efficient.

Step 2: efficiency implies stability. Let σ be efficient with ( p, w) ∈ Λ( Q(σ ), σ ). Set

             ti = −(wi − w) Hi (σ ),     t0 = ∑(wi − w) Hi (σ ),       t E = 0.
                                                 i

These transfers give each human coalition its outside payoff and give the consumer
representative all surplus. Machine viability makes that surplus positive. The contract
is admissible by competitive implementation. A blocking offer would preserve these
payoffs and pay its organizer strictly more than zero, so its total surplus would exceed
the optimum. Thus the contract is stable.

Step 3: existence and shadow values. Efficiency is equivalent to minimizing cost at a
quantity in Q∗N : either a cost saving at fixed output or a better quantity raises surplus.
Continuity of UN − C on the compact demand interval gives a maximizing quantity.
Machine viability makes it positive. Lemma 1 supplies an exact-output minimizer and
supporting prices there; Step 2 gives equilibrium. The same lemma identifies p as the
output multiplier and wi − w as the multiplier on aggregate human supply, with the
complete-firm menu held fixed.


                                            62
A.1.3        Competitive support

Competitive equilibrium implies equilibrium of our model. We verify price support, then
use consumer optimization to prove efficiency.

Step 1: supporting prices. Fix a CE (σ, p, w) whose industry satisfies our complete-
firm conditions, and write Q = Q(σ) for its output and Hi (σ ) for type i’s employment.
Unrestricted activity intensities imply that every recipe earns weakly negative profit
and active recipes earn zero profit. The maintained wage floor gives wi ≥ w; worker
optimization and clearing give (wi − w)[µi − Hi (σ )] = 0. Thus ( p, w) ∈ Λ( Q, σ ) once
we verify that Q > 0. At Q = 0, consumer optimization requires p ≥ PN (0), but the
standing machine-viability condition then makes an atomistic machine-only recipe
profitable. Hence Q > 0. Since all inputs have positive prices, p = 0 would imply zero
production. Therefore p > 0, and consumer optimization gives p = PN ( Q).

Step 2: efficiency. For any alternative industry b            b = Q (b
                                                   σ ∈ Σ, let Q      σ ) denote its output.
Integrating the CE profit inequalities over this industry and subtracting active equality
gives
     Z                           Z
             C ( f ) db
                      σ( f ) −                                 b − Q) − ∑(wi − w)[ Hi (b
                                         C ( f ) dσ ( f ) ≥ p( Q                       σ ) − Hi (σ )].
         F                           F                                  i

                                 b ) − UN ( Q) ≤ p( Q
Consumer optimization gives UN ( Q                  b − Q). Consequently,

                            σ ) − W N (σ ) ≤ ∑(wi − w)[ Hi (b
                       W N (b                               σ ) − Hi (σ )] ≤ 0.
                                                      i

The final inequality follows from human feasibility and complementary slackness:
each positive wage premium requires Hi (σ ) = µi . Thus σ is efficient. Together with
( p, w) ∈ Λ( Q, σ), Theorem 1 implies that (σ, w) is an equilibrium of our model.



A.2 Industry structure.


A.2.1        Firm scale and the primitive bounds

Proof of Proposition 1. We first separate preferred scale from competence and order it by
coordination. We then compare an active firm with feasible copies of its composition.
These comparisons yield the bounds.




                                                          63
Step 1: preferred scale. Under Assumption 2, for a unit composition ν with mean
coordination z∗ , average product is L(ν)S(m, z∗ )/m. The positive factor L(ν) does not
affect the maximizing scale set. At fixed shares of each type, a competence change
leaves z∗ and this set unchanged. The extension of S(m, z∗ )/m at zero is one, by the
definition of L.
For two coordination levels z′∗ > z∗ , define their log output ratio at positive scale by
                                                          Z z′
                                                                   ∗
             D (m) := log S(m, z′∗ ) − log S(m, z∗ ) =                 ∂2 log S(m, u) du.
                                                              z∗

The larger-firms condition makes D strictly increasing in m; its continuous extension
at zero is zero. If a preferred scale at z′∗ were smaller than a preferred scale at z∗ ,
adding their optimality inequalities would make D weakly larger at the smaller scale,
a contradiction. This proves the preferred-size comparison in the main text, including
zero preferred sizes. The comparison does not require unique preferred scales or imply
strictly positive scale responses.

Step 2: active scales and constraints. Fix an equilibrium and supporting prices ( p, w).
For an active firm with unit composition ν, positive input prices and active equality
give p > 0. Firm support gives
                                                     Z
                              F (mν)
                            p        ≤ rν M (Y ) +            w dν H
                                 m                       YH

for every feasible copy, with equality at the active scale. At zero scale, read the ratio as
L(ν). Since p > 0 and input cost per worker is constant at a fixed mix, the active scale
maximizes feasible average product. This proves the size-choice formula in Section 5.1.
Every smaller copy can be staffed. If it produced more than the active firm, continuity
along the ray would give a still smaller copy producing exactly q f at a strictly lower
bill, contrary to support. Thus all smaller copies fit in the market. Their average
products cannot exceed the active firm’s. If a finite preferred scale lies below the active
scale, the active scale must therefore also be preferred. Thus an active firm with a finite
preferred scale has size no larger than some preferred scale of its mix. If any finite
preferred scale is feasible, the same support inequality puts its average product below
the active firm’s, so the active scale is also preferred. This includes preferred or active
scale zero.
Under strict quasiconcavity, average product rises strictly below all preferred scales. If
no finite maximum exists, it rises strictly at every finite scale: a weak decline between
two scales would, by strict quasiconcavity, force all later values below the earlier value
and yield a finite maximum by continuity. An atomistic firm below preferred scale
can be enlarged slightly while preserving staffing and market fit. A positive-scale

                                            64
firm with all constraints slack also admits a slightly larger feasible copy. Both cases
contradict firm support. A firm below all preferred scales must therefore have positive
scale and be capped. This establishes the constraint implications stated in the main
text.

Step 3: bounds across firms. Under Assumption 2, for an active positive-scale firm
with unit composition ν, the scale comparison in Step 2 and staffing feasibility give
                              Z       
               m f ≤ sup m  ∗
                                  y∗ dν ∧ sup{m : mν H ≤ µ} ≤ M.
                                 Y

When no finite preferred scale exists, the first term is infinite by convention, and
staffing feasibility still gives the bound. Atomistic firms satisfy the upper bound at
size zero.
For the lower bound, a firm at or above some preferred scale has size at least M. Under
strict quasiconcavity, every other active firm is positive-scale and capped by Step 2.
The slack market constraint makes its size equal to its staffing limit, which is again
at least M. Thus the bounds hold almost everywhere in each equilibrium under the
stated conditions.
For the interpretation in the text, Step 1 bounds every composition’s smallest preferred
scale below by the worst coordinator’s smallest preferred scale. Every staffing limit is
at least the smallest human supply. A pure composition attains the smaller of these two
bounds. The AI-only composition gives its largest preferred scale as a lower bound on
M; the best coordinator’s largest preferred scale bounds it above. This completes the
proof.

Coordination and the tail. Under Assumption 2, the tail exponent depends only on
mean coordination and is nondecreasing in it. A composition whose tail exponent is
below one has a nonempty bounded set of preferred scales. If its exponent exceeds
one, no finite scale is preferred. We make no such claim at exponent one.
To verify these claims, the uniform power tail gives

                                         A ( ν ) γ(ν)
                           S(m, z∗ ) =          m     [1 + o (1)]
                                         L(ν)

for every unit composition ν with mean coordination z∗ . The left side depends on
composition only through z∗ , so its exponent does too. If a higher coordination level
had a smaller exponent, the log output ratio D (m) in Step 1 would tend to −∞. Its
increasing shape rules out this case. Below exponent one, average product tends to
zero, so continuity gives a nonempty bounded maximizing set that may include zero.
Above exponent one, average product is unbounded, so no finite maximum exists.

                                            65
A.2.2    Competence and coordination


  Proposition 8 (Better AI lowers cost and raises surplus). If the AI improves from
  y M to yeM ≥ y M , then minimum resource cost weakly falls at every output quantity,
  and equilibrium total surplus weakly rises at every market size.


Proof of Proposition 8. We reproduce the old output at lower cost. Take any feasible
industry with output Q > 0. For each positive-scale firm f , let νef describe the firm
after we upgrade its machines without changing any input quantities. The upgraded
firm has the same size and dominates the old one, so equal-mass monotonicity gives
F (νef ) ≥ q f . Continuity and F (0) = 0 give a scale factor t f ∈ (0, 1] at which the
replacement firm fe satisfies

                          F (t f νef ) = q f ,        C ( fe) = t f C ( f ) ≤ C ( f ).

Choose the first scale factor that attains q f ; continuity makes this a measurable choice.
Keep each firm’s activity weight unchanged. Its output still fits within Q, and its
human use weakly falls, both individually and in aggregate. For each atomistic
activity, the upgrade weakly raises output per input; reduce its activity weight to
preserve its old output. Thus the upgraded economy can reproduce Q at weakly lower
cost. Taking the infimum proves the cost comparison; at Q = 0, both costs are zero.
The gross benefit of each quantity is unchanged, so maximized surplus weakly rises.
Theorem 1 gives the equilibrium claim.

        ∗ for equilibrium total surplus and y for firm f ’s mean productive capabili-
Write W N                                    f
ties.
If Assumption 2 holds, ydM is interior to its feasible range, W N
                                                                ∗ is differentiable in y M ,
                                                                                        d
and the market constraint is slack for every firm f ∈ supp(σ |F + ) in an equilibrium
industry σ, then

        dW N∗             Z                       νM
                                                   f (Y )          ∂d L(y f )
              = PN ( Q)              qf                                            dσ( f ).   (SURPLUS)
        dydM                  F     |{z}            mf             L(y f )
                                  firm output     | {z }          | {z }
                                                machine share value of domain d


Derivation of the surplus formula (SURPLUS). We show that the fixed organization
stays feasible locally, then differentiate its surplus.

Step 1: local feasibility. Fix supporting prices and put Q = Q(σ ). Active equality
gives cmin m f ≤ pq f ≤ c̄Q. Normalize the supported firms and include their zero-scale


                                                       66
limits, as in Section A.1.1. The resulting closure is compact. Every positive-scale point
satisfies q f < Q by hypothesis, while complete-firm output tends uniformly to zero at
zero scale. Hence the complete-firm capacities have a uniform margin below Q.
At fixed inputs and weights, a competence change ε gives

                                           L(y f + ε[ν M
                                                       f (Y ) /m f ] ed )
                           q f (ε) = q f                                          ,
                                                             L(y f )

where ed is the domain-d unit vector. The formula also holds for atomistic activities.
The ratio converges uniformly to one, so total output converges to Q, and complete-
firm outputs change uniformly on the compact set. The market margin and unchanged
human inputs make the fixed organization feasible for small changes of either sign.

                                                                     ∗ (y M + ε) ≥ G (ε)
Step 2: the derivative. Let G (ε) be its surplus. Optimality gives W N   d
with equality at zero. Differentiability therefore equates their derivatives. Input
costs stay fixed. On the compact set of means, L is bounded away from zero and
∂Rd L is bounded, so the output derivative is bounded by a constant times q f . Since
   q f dσ = Q, we can differentiate under the integral:

                                           Z            νM
                                                         f (Y ) ∂d L ( y f )
                       ′
                     G (0) = PN ( Q)               qf                            dσ( f ).
                                               F             mf        L(y f )

This is the stated formula.

With one human type, a firm with machine share s has unit composition νs = (1 −
s)δy H + sδy M and mean productive capabilities yd = (1 − s)ydH + sydM in each domain
d. At a fixed human wage w, define its log output per unit of input cost, after choosing
scale, by                                        
                        M                F (mνs )                      
                  g(s, yd ) := log max              − log (1 − s)w + sr .
                                    m ≥0    m

If Assumption 2 holds, consider a continuous selection of active interior firms with
machine shares s as ydM varies. Suppose the human wage stays fixed, nearby composi-
tions have feasible preferred scales at the respective equilibrium output, and g is twice




                                                        67
continuously differentiable with gss < 0 along the selection. Then

                                     how much the upgrade favors
                                        a higher machine share
                                           z  }|       {
                                            ∂   ∂d L(y)
                                              s
                             ds            ∂s    L(y)
                                 =                                 .                (MIX)
                            dydM               − gss
                                               |{z}
                                            curvature at the
                                             preferred mix


The term in brackets is the proportional productivity gain at a fixed mix. Since gss < 0,
the machine share rises exactly when mixes with more machines gain proportionally
more. More machines expose a firm more to the upgrade, but also change which
capabilities it lacks. The assumptions do not sign the net effect. Fixed wages matter:
changes in wages would also change relative input costs.

Derivation of the composition formula (MIX). Firm support and active equality make the
selected share a local maximizer of g: its preferred scale and those at nearby shares
are feasible, and its output per unit cost equals 1/p. Thus gs = 0. At fixed share,
coordination and input costs do not change with productive capability, so

                                                ∂d L(y)
                                     gy M = s           .
                                       d         L(y)

Since g ∈ C2 and gss < 0, the implicit function theorem gives ds/ dydM = − gsy M /gss
                                                                              d
along the continuous selection. Substitution proves the formula.

Proof of Proposition 2. We identify the active shares, sign their response to coordination,
and then differentiate preferred size.

Step 1: equilibrium firms maximize output per unit cost. At machine share s ∈ [0, 1],
mean coordination is y∗ = (1 − s)y∗H + sy∗M . The CES scale factor gives

                                                ϕ − (1 − y∗ )(1 + m)
                      ∂m log[S(m, y∗ )/m] =                          .
                                                     (1 + m )2

Since y∗ < 1, the assumed positive preferred scale is unique and equals m∗ (y∗ ) =
ϕ/(1 − y∗ ) − 1. The assumed positivity holds at every share along the path. Feasibility
and the size-choice argument in Section A.2.1 put every active firm at its preferred
scale and exclude atomistic production.
Slack aggregate human supply gives w = w by human scarcity. Firm support and
active equality in Theorem 1 then imply that every active share maximizes output per

                                             68
unit input cost: all preferred-scale alternatives can be staffed and fit in the market.
Using the earlier notation g for its logarithm, we have

                                                                          1 − y∗
               g(s, y∗M ) = log L(y) + ϕ − (1 − y∗ ) + (1 − y∗ ) log
                                                                            ϕ
                                                
                            − log (1 − s)w + sr ,

where y denotes mean productive capabilities. At a fixed share, these capabilities and
input costs do not change with AI coordination.

Step 2: the share response. Differentiating gives

                                           ϕ      s(y∗M − y∗H )
                           gsy∗M = log          +               .
                                         1 − y∗      1 − y∗

If y∗M ≥ y∗H , this derivative is positive: preferred size is positive, and the second term
is nonnegative. Let s and e   s maximize g before and after a coordination gain within
this region. If es < s, integration gives

                    g(s, ye∗M ) − g(e
                                    s, ye∗M ) > g(s, y∗M ) − g(e
                                                               s, y∗M ) ≥ 0,

contrary to optimality of e
                          s. Thus es ≥ s, including at corners. Mean coordination
and preferred size also weakly increase. This argument needs neither uniqueness nor
continuity.
If y∗M < y∗H , the mixed derivative can have either sign. At an interior optimum with
gss < 0, the implicit function theorem gives

                                       ds      gsy∗M
                                           = −       .
                                      dy∗M      gss

Since log[ϕ/(1 − y∗ )] = log(1 + m∗ ), this proves the three sign cases in part (ii).

Step 3: the size response. Differentiate m∗ = ϕ/(1 − y∗ ) − 1 along the selected firm:
                                                             
                       dm         ϕ               M    H ds
                           =                s + (y∗ − y∗ ) M .
                      dy∗M    (1 − y ∗ )2                 dy∗

The first term is nonnegative. The sign of the second follows from Step 2 and the
coordination gap, which gives the stated amplification and dampening cases.




                                              69
A.2.3   Large markets

Equilibrium output grows with the market. Write Q∗N = Q(σN       ∗ ). Machine viability

gives c̄ < P(0). Choose a fixed quantity z > 0 with P(z) > c̄. Atomistic machines can
produce Nz at cost c̄Nz, so efficiency gives
                                                        Z z
                         P(0) Q∗N ≥ W N
                                      ∗
                                        ≥N                    [ P(u) − c̄] du.
                                                          0

The integral is strictly positive. Thus Q∗N grows at least linearly with N, for every
value of γ M , including one.

  Lemma 2 (Subcritical firms with bounded unit cost have bounded size). If γ M < 1,
  then, for every finite B, feasible positive-scale firms with C ( f )/q f ≤ B have
  uniformly bounded sizes and capacities.


Proof. As feasible firm size m f diverges, its human share is at most µ(Y H )/m f , so its
composition converges to the machine profile. Choose δ > 0 with γ M + δ < 1. Conti-
                                                                                 γ M + δ −1
nuity of the exponent and the uniform power tail imply q f /m f = O(m f            )→0
uniformly. Since C ( f ) ≥ cmin m f , unit cost then diverges. A finite unit-cost bound
therefore bounds size, and continuity of output on firms of bounded size bounds
capacity.


  Lemma 3 (Supercritical concentration). Suppose γ M > 1. For any sequence
  Qℓ → ∞ and any sequence of least-cost industries σℓ that produce Qℓ ,
                               Z                2
                                            qf
                                                      dσℓ ( f ) −→ 1.
                                   F+       Qℓ


Proof of Lemma 3. We compare costs with one large machine firm, remove the output
of small activities, and bound the remaining concentration deficit.

Step 1: a sharp cost comparison. Set γ := γ M and α := 1/γ. Write A∗ := A(δy M ) for
the machine tail coefficient and c∗ := rA−∗ for its asymptotic cost coefficient. For every
                                           α

sufficiently large Q, one firm on this ray produces Q at resource cost (c∗ + o (1)) Qα .
The uniform asymptotic tail and the Lipschitz condition on γ give the following sharp
lower bound. For every ε > 0, all sufficiently large feasible positive-scale firms satisfy

                                    C ( f ) ≥ (c∗ − ε)qαf .


                                                  70
To see this, consider any sequence with q f → ∞. Its scale also diverges, and its
normalized human input converges to zero. Along a convergent subsequence, the
asymptotic tail gives

                  C( f )   C( f )                 1−αγ(ν f /m f )
                         =        A(ν f /m f )−α m f              [1 + o (1)]−α .
                   qf
                    α       mf

The first factor converges to r, and the uniform error factor converges to one. Put
M H := µ(Y H ). By Assumption 1(v), there is a constant Kγ < ∞ such that

                                 γ(ν f /m f ) ≤ γ + Kγ M H /m f

for every sufficiently large feasible firm. Hence
                                          (                                  )
                     1−αγ(ν f /m f )                               log m f
                    mf               ≥ exp                −αKγ M H               −→ 1.
                                                                     mf

The firm composition converges to δy M , so continuity gives A(ν f /m f ) → A∗ . This
proves the sharp lower bound.

Step 2: small activities supply a vanishing share. Fix 0 < ε < c∗ . All atomistic firms
and all positive-scale firms below the preceding large-output threshold have resource
average cost above a common δ > 0. The one-firm upper bound therefore implies
that these activities produce only O( Qαℓ ) = o ( Qℓ ) units in σℓ . Let Lℓ ⊆ F + contain the
remaining large-output firms and put s f ,ℓ := q f /Qℓ . Then
                                           Z
                                                    s f ,ℓ dσℓ ( f ) −→ 1.
                                               Lℓ

The sharp lower bound and the one-firm upper bound give
                                 Z
                  (c∗ − ε) Qαℓ            sαf ,ℓ dσℓ ( f ) ≤ C( Qℓ ) ≤ (c∗ + o (1)) Qαℓ .
                                     Lℓ


Step 3: concentration. The set Lℓ depends on ε, which we keep fixed. Since sα − s ≥
(1 − α)s(1 − s) on [0, 1], Step 2 gives
                               Z                                        
                                      2                    1       c∗
                 lim sup 1 −         s f ,ℓ dσℓ ( f ) ≤                −1
                   ℓ→∞            F+                     1 − α c∗ − ε
                                                                ε
                                                       =                 .
                                                         (1 − α)(c∗ − ε)




                                                           71
The omitted output share vanishes for each fixed ε. The left side does not depend
on ε, so letting ε ↓ 0 makes it at most zero. Market fit gives s f ,ℓ ≤ 1 and bounds the
concentration integral above by one. This proves convergence to one.

Proof of Proposition 3. The output bound in Section A.2.3 gives Q∗N → ∞. If γ M < 1,
choose supporting prices for any equilibrium. Active equality and Lemma 1 give

                    C( f )
                           ≤ p N ≤ c̄       for almost every active firm.
                     qf

Lemma 2 therefore bounds every active positive-scale capacity independently of N.
Dividing by Q∗N proves replication. If γ M > 1, equilibrium industries minimize cost at
Q∗N , so Lemma 3 proves concentration.




A.2.4   Human diversity and firm composition

Proof of Proposition 4. We first use firm support and active equality to identify the
maximizing shares. We then prove the dominance and human-employment claims
and classify firms when there is one human type. In these comparisons, we use
a(λ) = a(λ, r1).

Step 1: active firms maximize cost-adjusted average product. Choose a support-
ing output price p. For a feasible firm f , write its input bill as Bw ( f ) := rν M   f (Y ) +
R          H
  Y H w dν f . Its output per unit cost, multiplied by r, is rq f /Bw ( f ), including the nor-
malized inputs and output of an atomistic activity. Active equality gives rq f /Bw ( f ) =
r/p for almost every active firm; positive costs and positive equilibrium output imply
p > 0. Since the unrestricted envelope includes every active firm,
                                                       r
                                     max a(λ, w) ≥       .
                                        λ              p

By hypothesis, a feasible firm attains the global maximum. Firm support applied to
that firm gives the reverse inequality. Hence
                                                       r
                                     max a(λ, w) =       .
                                    λ∈[0,1]            p

Almost every active firm attains this value. Its human share maximizes the envelope,
and its size and human mix attain the envelope at that share.



                                               72
Step 2: dominance and separation at any wage. For AI dominance, take any active
positive-size firm that employs humans. Replacing all its humans with machines at
the same total size strictly raises output under the stated monotonicity conditions
and costs no more, since wi ≥ w ≥ r. By continuity and F (0) = 0, a strictly smaller
machine-only firm produces exactly the original output. Its cost is strictly lower, so it
is a profitable feasible entrant at the supporting price, a contradiction. For an atomistic
activity, the same strict increase in L and weak cost reduction permit a lower-cost
machine-only activity per unit output. Thus no human-employing firm can be active.
For separation with one human type, the human wage w gives

                                                  ra(λ, r1)
                                a(λ, w) =                    .
                                               (1 − λ)r + λw

For 0 < λ < 1, strict convexity bounds the numerator strictly below r [(1 − λ) a(0, r1) +
λa(1, r1)]. Dividing by the denominator gives a weighted average of the two cost-
adjusted endpoint values, with weights proportional to (1 − λ)r and λw. Hence no
interior share maximizes a(·, w). Step 1 then implies that almost every active firm is
pure; no separate feasibility assumption on the endpoints is needed.

Step 3: positive human employment. Suppose instead that almost every active firm
is machine-only. Every human type then has slack supply, so human scarcity gives
w = w1 ≤ r1. Lower human wages weakly raise a(λ, w) at every share and leave the
machine-only endpoint unchanged. The strict inequality in part (ii) therefore means
that zero is not a maximizing human share at these wages. This contradicts Step 1.
Thus a set of active firms of positive industry measure employs humans.

Step 4: classify firms with one human type. For part (ii)(a), Step 2 excludes mixed
firms, and Step 3 ensures that some active firms are human-only.
For part (ii)(b), the cost-adjusted envelope is the ratio in Step 2. Strict concavity of
its numerator and positivity of its affine denominator imply that it has at most one
maximizer: if two distinct shares attained the same maximum, their strict convex com-
binations would have a strictly higher ratio. Attainment follows from the proposition’s
opening assumption. Step 3 excludes a maximum at zero. Since w ≥ w = r, the left
derivative at one satisfies
                                      r  ′                             
                     ∂−
                      λ a (1, w ) =      wa − ( 1 ) − ( w − r ) a ( 1 )   < 0.
                                      w2
Thus one is not a maximizer either. The unique maximizing share is interior, and Step
1 implies that almost every active firm has that share.




                                                73
A.3 Wages and employment.


A.3.1   The wage envelope and sorting

Under Assumption 2, write production as Fe(m, z), where z is the vector of the firm’s
mean capabilities. Its marginal product is
                                                                   Z
                       1                                  1
         Dy F = ∂m Fe + ∇z Fe · (y − z),               z=                  y dν(y).        (MEAN-MP)
                       m                                  m            Y

Proof of Theorem 2(i). Put Q = Q(σ ). By Theorem 1, choose p such that ( p, w) ∈
Λ( Q, σ ). For any firm g, write its input bill as
                                                          Z
                              Bw ( g) := rνgM (Y ) +               w dνgH .
                                                              YH

Active equality gives Bw ( f ) = pq f . Firm support implies that f minimizes its input
bill among feasible firms that produce q f . We first show that machines have positive
marginal product, then substitute between machines and human type i.

Step 1: positive machine marginal product. Let m M           M
                                                     f : = ν f (Y ) be the firm’s machine
mass and M f := Dy M F (ν f ) its marginal product. We claim that M f > 0. For t > 0, let
f t reduce the firm’s machine input by the fraction t. Then

                Bw ( f t ) = Bw ( f ) − trm M
                                            f ,        q f t = q f − tm M
                                                                        f M f + o ( t ).

Suppose first that M f < 0. For all small t, the firm f t costs less and produces more
than f . By continuity and F (0) = 0, we can scale the firm f t down until it produces
exactly q f . The scaled firm remains feasible and has a still lower input bill, which
contradicts firm support.
Now suppose that M f = 0. Whenever q f t > q f , the same scaling argument gives a
contradiction. Whenever q f t ≤ q f , firm support gives

           0 ≤ Bw ( f t ) − pq f t = −trm M                            M
                                          f + p ( q f − q f t ) = − trm f + o ( t ) < 0,

which is also a contradiction. Hence M f > 0.

Step 2: fixed-output substitution. Suppose firm f ’s staffing constraint for human
type i is slack. Add a small amount of this type and adjust the firm’s machine input
to hold output fixed. The implicit function theorem gives the slope of machine use
with respect to human use as − Dyi F (ν f )/M f . Cost minimization makes the one-sided


                                                  74
derivative of the input bill weakly positive:

                                            Dy i F ( ν f )
                                   wi − r                    ≥ 0.
                                                Mf

This is b f (yi ) ≤ wi . If the firm also employs a positive amount of type i, the variation
is feasible in both directions, so the inequality is an equality. Substituting M f =
Dy M F (ν f ) gives b f (yi ) = wi .

Step 3: the highest eligible bid. The inequality just proved and wi ≥ w show that its
right-hand side is at most wi . If type i is slack in the aggregate, human scarcity gives
wi = w, so the bound is attained. If an active machine-using firm has an interior match
with the type, the equality just proved says that its bid equals wi . The bound is again
attained.


Proof of Theorem 2(ii). We compare bids, then describe their winning regions. Sub-
tracting (MEAN-MP) at y and y M gives the affine bid formula (BID) and its stated
coefficients. By Theorem 2, bg (yi ) ≤ wi = b f (yi ) for σ-almost every eligible firm g.
Subtracting the affine bids gives (FAN). For a fixed finite set of eligible firms, each
winning region is an intersection of half-spaces whose boundaries pass through y M .
Their inequalities are homogeneous in y − y M , so the regions are polyhedral cones.
Their faces form a polyhedral fan. The interior-match condition therefore assigns
workers according to these regions when they share this eligible set; a binding staffing
cap can exclude a firm for a given type.


A.3.2   Human employment and exit

Proof of Proposition 5. For part (i), we derive the industry frontier, prove continuity,
and check the exit condition. For part (ii), we exclude mixed firms and compare the
two pure technologies.

Part (i), Step 1: the industry frontier. Let TH , TM be aggregate human and machine
input, and let T = ( TH , TM ). Concavity of best average product bounds industry
output by                                           
                                               TH
                   Φ( T ) := ( TH + TM ) a             ,   Φ(0) := 0.
                                             TH + TM
Indeed, each firm’s average product is at most a at its share, and input-weighted shares
average to TH /( TH + TM ). Strict concavity and unique preferred scales make equality
hold exactly when all input uses this common share at its preferred scale. The relaxed


                                                75
input problem is therefore

                             max         {UN (Φ( T )) − wTH − rTM }.
                       0≤ TH ≤µ, TM ≥0

The feasibility hypothesis makes its maximizing firms feasible in the original economy,
so equality is attained.
The frontier Φ is concave and homogeneous of degree one. Two distinct optimal
inputs on the same ray give different outputs, so strict concavity of UN rules them out.
Inputs on different rays give a strict gain in Φ at their midpoint, by strict concavity of
a, and hence a strict surplus gain. Optimal output lies below demand saturation: at
or above saturation, a small radial input reduction saves cost at first order and loses
benefit of smaller order. Thus both comparisons are strict. The relaxed optimum is
unique. It exists because benefit is bounded and input costs are positive, and machine
viability makes its total input positive. Equality in the frontier bound then determines
the common share, preferred scale, and activity weight of the equilibrium industry.

Part (i), Step 2: continuity. Preferred scales share a finite bound. Berge’s theorem
therefore makes a(λ; θ ) jointly continuous and the unique preferred scale continuous.
The relaxed optimum also varies continuously: locally, positive costs and bounded
benefit restrict all maximizing inputs to one compact set. Output, human input, the
common share, and preferred scale therefore vary continuously. At positive scale m,
firm weight is ( TH + TM )/m, so the industry measure is continuous there. At zero
scale we use the atomistic intensity TH + TM ; the disjoint-union topology does not
give convergence of firm measures across this boundary.

Part (i), Step 3: exit. At the machine-only relaxed optimum, the output price is
r/a(0) and output is positive by viability. The right marginal product of humans is
a(0) + a′+ (0). Concavity makes this optimum global exactly when
                                    r
                                       [ a(0) + a′+ (0)] ≤ w,
                                 a (0)

which is the condition in Proposition 5(i). If the inequality fails, a small human input
raises surplus. Uniqueness includes the equality case.

Part (ii): separate production and threshold exit. At supporting prices, feasible
preferred pure firms give pa(1) ≤ w and pa(0) ≤ r. Strict convexity makes every
interior human share satisfy

          pa(λ) − λw − (1 − λ)r < λ( pa(1) − w) + (1 − λ)( pa(0) − r ) ≤ 0.




                                               76
Thus no mixed firm operates. An active machine firm uses its preferred scale by the
size-choice argument in Section A.2.1, so p = r/a(0). If pa(1) > w, human support
gives w > w and scarcity makes all humans work; active equality then gives w = pa(1).
If pa(1) < w, every human firm loses money, so employment is zero and w = w. At
equality, the wage is w. Both pure activities break even, and every feasible split of the
same equilibrium output between them has the same cost and remains an equilibrium.
This gives the wage formula and allows nonunique employment at the threshold.


A.3.3   Wage changes through reorganization

Proof of Proposition 6. At each parameter value, Theorem 2 gives wi = b f (yi ) at the
selected employer with an interior match. Equation (MEAN-MP) shows that the listed
statistics determine the bid. Apply the chain rule to this continuously differentiable
function. Holding m, s, and the human mean fixed holds the relevant quantities of
human and machine inputs fixed; only machine capabilities change in the technology
term. When human means have fewer independent coordinates, take the derivative
along their feasible affine span. The assumptions concern the selected match; they do
not establish that such a selection exists in every economy.


A.3.4   The large-market wage jump

Verification of Figure 26. We verify the black curve for every equilibrium wage selection
in the large-market limit. Use the calibration in footnote 24, with θ = y∗M denoting AI
coordination. Below one, pure firms attain a bound on industry output. Above one,
no human firm remains active in a large enough market. At one, supporting-price
bounds determine the limiting wage.
Use the optimized log scale factor ℓ from (CES-PEAK) at ϕ = .02. Then a(1) =
1.1eℓ(.985) , and the best machine average product below the threshold is a(0) = eℓ(θ ) .
Let h and a be human and machine inputs in a firm, and let λ = h/(h + a) denote its
human share.

Step 1: replication below one. For .995 ≤ θ < 1, the highest log average product at
human share λ is
                                                               
                      gθ (λ) = log(1 + .1λ) + ℓ θ − λ(θ − .985) .




                                           77
We show that average product, e gθ , is strictly convex. Write d := 1 − θ + λ(θ − .985)
for one minus mean coordination. Then
                                 "             #
         (e gθ )′′              2 1        .02 2     .2(θ − .985)     .02
             g     = (θ − .985)      + log         −              log     > 0.
           e   θ                   d        d           1 + .1λ        d

For the sign, multiply by d(1 + .1λ)/(θ − .985) > 0. The positive term is at least .01,
whereas the subtracted term is at most .004/e, since d log(.02/d) ≤ .02/e. Convexity
therefore gives
                                                  
                 q f ≤ (h + a) λa(1) + (1 − λ) a(0) = a(1)h + a(0) a.

The same bound holds for atomistic firms by taking the zero-scale limit. Since a(1) >
a(0), every industry with output Q costs at least
                                                 
                                 Q       a (1)      2
                                     −         −1     .
                               a (0)     a (0)      3

For all sufficiently large Q, two pure-human firms of scale 1/3 and copies of the
preferred machine firm attain this bound. Both complete firm types fit inside Q,
so the construction respects the capacity cap. Active equality pins p = 1/a(0) and
w H = a(1)/a(0). Every optimal dual supports this cost minimizer; hence these prices
apply to every supported cost-minimizing industry at that output. The bound in
Section A.2.3 gives Q N → ∞, proving the limiting wage below one.

Step 2: exclude large human firms at and above one. Fix θ ≥ 1. Replacing a share
λ > 0 of machines with humans at fixed total size m changes log output by
                                                                          
       log(1 + .1λ) − λ(θ − .985) log(1 + m) ≤ λ .1 − (θ − .985) log(1 + m) .

Choose a finite size M for which the bracket is negative whenever m > M. Any
human-using firm above that size has lower output than the pure-machine firm of
the same size. Because w H ≥ 1 = r, the latter has no higher input bill. Scale the firm
down to the original output to obtain a strictly cheaper feasible firm. Firm support
therefore excludes every human-using positive-scale firm with m > M.
If θ > 1, the machine firm with capacity Q has average product tending to infinity.
Dual feasibility gives pQ → 0. On the compact set of human-using compositions and
scales 0 ≤ m ≤ M, average product has a finite upper bound. Each such activity costs
at least one per unit input, so it cannot break even once pQ is sufficiently small. No
humans then work, and scarcity complementarity gives w H = 1. Again Section A.2.3
gives Q N → ∞, proving the limiting wage above one.



                                          78
Step 3: the critical case. At θ = 1, define g1 (0) = .02 by continuity. The average-
product curvature bound in Step 1 still holds for λ > 0, and continuity extends its
chord bound to λ = 0. Hence
                                                                        2
              q f ≤ a(1)h + e.02 a,   C( Q) ≥ e−.02 Q − ( a(1)e−.02 − 1) .
                                                                        3

Replicating machine firms with average product approaching e.02 gives C( Q)/Q →
e−.02 . Equilibrium output diverges by Section A.2.3. Dual equality gives pQ ≥
C( Q)/Q. Entry by a machine firm of capacity Q bounds pQ above by its average
cost. These two bounds give pQ → e−.02 .
The pure-human peak firm is an available entrant for large Q, so w H ≥ pQ a(1) > 1.
Human supply must bind. We show that any human-employing active activity also
gives the reverse limiting inequality. Step 2 bounds its positive scale by M; include
atomistic firms as scale zero. On this compact set, pure-machine average product is
strictly below e.02 . Continuity therefore gives a fixed δ > 0 such that activities with
human share 0 < λ < δ cannot break even for large Q, even at wage one. Every active
human activity consequently has λ ≥ δ.
Let v denote such an activity’s output per unit input. Active equality and the output
bound give
                         p Q v − (1 − λ )                            1−λ
                  wH =                    ≤ pQ a(1) + ( pQ e.02 − 1)     .
                                λ                                     λ
The last term tends uniformly to zero because λ ≥ δ. Combined with w H ≥ pQ a(1),
this proves w H → a(1)e−.02 for every supporting wage selection. These three steps
establish the stated pointwise limit. They do not impose a pure-firm formula at
arbitrary finite output, where mixed firms can be cheaper.


A.4 Connection to the task model.

 Lemma 4 (The task technology satisfies Assumption 1). FT satisfies Assumption 1
 with tail exponent γ ≡ 1. Every nonzero firm ν has a unique optimal vector of
 task outputs z∗ (ν), and it is strictly positive. With task prices π (ν) := ∇ L(z∗ (ν)),
 the marginal product of capability y is

                               Dy FT (ν) = max πd (ν) yd .                (BEST-TASK)
                                           1≤ d ≤ n



Proof of Lemma 4. We characterize the optimum, derive (BEST-TASK), and then check
Assumption 1. Let Z (ν) be the set of task-output vectors that assignments of ν attain.
It is convex and compact, and Z (mν) = mZ (ν). Each agent can work on the task



                                           79
where πd yd is largest, so the support function of Z (ν) is
                            Z
              max π · z =           max πd yd dν(y)              ( π ∈ Rn ).   (TASK-SET)
             z∈Z (ν)            Y    d


Step 1: the optimum. Every capability is at least y > 0, so the equal assignment
gives positive output. An optimum leaves no task empty. When ρ ≤ 0, output is
zero without that task. When 0 < ρ < 1, its marginal product is infinite, so moving a
little time to it raises output. If two optima differed and were not proportional, their
midpoint would do strictly better, because L is strictly quasiconcave. If they were
proportional, homogeneity would give them different values. Hence the optimum is
unique.

Step 2: marginal products. Fix ν, put π := π (ν), and let g(y) := maxd πd yd . Con-
cavity and homogeneity of degree one give L(z) ≤ π · z for every z, with equality at
z∗ (ν). With (TASK-SET), every firm ν′ therefore satisfies
                                                    Z
                                          T   ′
                                         F (ν ) ≤           g dν′ .              (UPPER)
                                                        Y

Equality holds at ν′ = ν, because the first-order condition for maximizing L over Z (ν)
makes z∗ (ν) maximize π · z there. Write an optimal assignment of ν as νd = τd ν with
time shares τd (y). The equality case forces, for ν-almost every y, τd (y) > 0 only on
tasks that maximize πd yd .
Now let η be a finite signed measure with ν + t0 η ≥ 0 for some t0 > 0. The negative
part of η is then absolutely continuous with respect to ν. Assign ν + tη as follows: give
the part of η that is absolutely continuous with respect to ν the shares τ, and put the
rest, which is nonnegative, on a task that maximizes πRd yd . For 0 ≤ t ≤ t0 this is an
assignment. Its task outputs are z∗ (ν) + tv with π · v = Y g dη. Differentiability of L
                                         R
at z∗ (ν) gives FT (ν + tη ) ≥ FT (ν) + t Y g dη + o (t). With (UPPER), this proves the
first-variation formula (BEST-TASK). Replacing η by −η covers t < 0.

Step 3: Assumption 1. Homogeneity gives FT (mν) = mFT (ν). Average product is
therefore constant in scale, which gives (iv), and (v) holds exactly with A = FT on ∆(Y )
and γ ≡ 1. The right side of (TASK-SET) is Lipschitz in π, with constant y ν(Y ), and
continuous in ν under weak convergence. On bounded-mass sets, weak convergence
of firm measures therefore gives uniform convergence of support functions on the
unit sphere, that is, Hausdorff convergence of Z (ν). Berge’s maximum theorem
then makes FT and the unique optimum z∗ (ν) continuous. This gives (i), with the
positive extension FT (mν)/m = FT (ν). Because z∗ (ν) is strictly positive, π (ν) is also
continuous, which gives the continuity that (ii) requires. For (iii), let ν′ ⪰FOSD ν have
equal mass, and build g from π (ν′ ). This g is continuous, nonnegative, and increasing.

                                                  80
                                                                                         R                  R
Inequality (UPPER), with ν′ as the base firm, gives FT (ν′ ) =                               Y g dν
                                                                                                      ′ ≥
                                                                                                                Y g dν ≥
F T ( ν ).


  Lemma
  R       5 (Pooling). Let σ be an industry with aggregate input measure ν̄ :=
     ν
    F f dσ ( f ). Then
                                           Z
                                 T
                                F (ν̄) ≥           FT (ν f ) dσ ( f ) = Q(σ),
                                               F

  and the two sides carry the same resource cost. Consequently the least-cost
  function C of the task economy in our framework is the least-cost function of
  the task economy of Definition 3; it is convex and strictly increasing; and every
  least-cost industry is, in aggregate, an optimal task allocation producing its output
  exactly.


Proof of Lemma 5. Build g from π (ν̄). By the equality case of (UPPER) at ν̄, and then
by (UPPER) at each firm,
                        Z                 Z Z                              Z
               T
             F (ν̄) =           g dν̄ =                g dν f dσ ( f ) ≥           FT (ν f ) dσ ( f ).
                            Y              F       Y                           F
                                                                R                                H (Y ) + r ν̄ M (Y ),
Resource cost is linear in the input measure, so                    F C ( f ) dσ ( f ) = w ν̄
which is the bill the aggregate pays.
For the cost functions, take an industry producing Q at cost c with human use ν̄ H ≤ µ.
An optimal assignment of ν̄ is an allocation of the task economy with the same bill
and output FT (ν̄) ≥ Q, so the task economy produces Q at cost at most c. Conversely,
an allocation with task outputs z and bill c uses aggregate input measure ν̄; the single
atomistic firm with composition ν̄/ν̄(Y ), run at intensity ν̄(Y ), costs c and produces
FT (ν̄) ≥ L(z). The two least-cost functions therefore agree.
Read on the task economy’s allocations, least cost is the value of a convex program:
the constraint set is convex, L is concave, and the bill is linear. So C is convex, and
C(0) = 0 with positive input prices makes it strictly increasing. Finally, let σ be least
cost at Q. Pooling produces FT (ν̄) ≥ Q at cost C( Q), so C( FT (ν̄)) ≤ C( Q), and strict
monotonicity forces FT (ν̄) = Q.

Proof of Theorem 4. Both economies have the same least-cost function by Lemma 5. We
identify output, characterize supporting prices, recover assignments and wages, and
bound the exceptional outputs.

Step 1: output. Under constant returns a positive-scale firm has the same output and
inputs per unit of firm size as the atomistic firm with its composition, so the capacity

                                                         81
cap in Σ never binds. Convexity of C and C(0) = 0 make every slope at Q > 0 at
least C( Q)/Q > 0, while the standing condition gives C( Q) ≤ c̄Q with c̄ < P(0).
Hence Q∗N lies strictly between 0 and D N (0). There UN is strictly concave, so Q∗N is
unique and PN ( Q∗N ) ∈ ∂C( Q∗N ). Conversely any Q with PN ( Q) ∈ ∂C( Q) maximizes
the concave function UN − C , so Q = Q∗N .

Step 2: supporting prices and subgradients. We show that a least-cost industry at Q
admits supporting price p exactly when p ∈ ∂C( Q). Under constant returns, atomistic
recipes implement every input mix, so the firm menu is independent of Q.
For necessity, integrate firm support over any alternative industry σ′ and subtract
active equality at the supported industry σ. Human feasibility and scarcity give
                  Z                            Z
                                    ′
                          C ( f ) dσ ( f ) ≥           C ( f ) dσ ( f ) + p[ Q(σ′ ) − Q].
                      F                            F

Taking the infimum at each exact output Q′ proves both least cost at Q and C( Q′ ) ≥
C( Q) + p( Q′ − Q).
Conversely, let p ∈ ∂C( Q) and let σ minimize cost at Q. The subgradient inequality
makes σ minimize cost minus p times output, subject only to human supplies. Apply
the conic duality argument of Lemma 1, now with output priced at p. The same
strictly feasible human allocation gives multipliers wi − w ≥ 0. Dual feasibility and
complementary slackness are precisely firm support, active equality, and human
scarcity. Atomistic machine entry gives p ≤ c̄, so recipes discarded in the compact
reduction cannot violate support. Hence ( p, w) ∈ Λ( Q, σ ).

Step 3: output and assignments coincide. By Theorem 1 the industries of our equi-
librium outcomes are those that produce Q∗N at least cost. By Step 2 a competitive
allocation is least cost at its output Q, with PN ( Q) ∈ ∂C( Q), so Step 1 gives Q = Q∗N .
Conversely Step 2 with p = PN ( Q∗N ), together with Lemma 5, turns every least-cost
industry at Q∗N into a competitive allocation; existence follows because an efficient
industry exists. This proves (i). For (ii), fix a least-cost industry with aggregate ν̄. By
Lemma 5 its optimal assignment produces Q∗N , and the equality case of (UPPER) at ν̄
puts every factor only on tasks that maximize πd (ν̄)yd . Competitive task prices are
p ∇ L(z∗ (ν̄)) = p π (ν̄), and scaling all task prices by p > 0 leaves the maximizing
tasks unchanged.

Step 4: wages. Integrating active equality over σ gives

                                                           K
                               pQ∗N = C( Q∗N ) + ∑ (wi − w) Hi (σ ),
                                                          i =1




                                                         82
so each wage vector is supported by exactly one payment p. Our equilibrium wage
vectors are those supported by some p ∈ ∂C( Q∗N ); the competitive ones are those
supported by PN ( Q∗N ). By Step 2 every such payment supports at least one wage
vector. The two sets therefore coincide if and only if ∂C( Q∗N ) = { PN ( Q∗N )}, that is, if
and only if C is differentiable at Q∗N . The wage formula is (BEST-TASK) priced at p,
together with wi ≥ w and complementary slackness on human supply. This proves
(iii).

Step 5: exceptional outputs. Let σ produce Q∗N at least cost with aggregate ν̄. Suppose
ν̄ contains machines. Adding or removing t units of them changes output by tD + o (t)
and cost by rt, where D := Dy M FT (ν̄) > 0 by (BEST-TASK). The right derivative of C
at Q∗N is therefore at most r/D and the left derivative at least r/D, so convexity makes
both equal r/D. The same argument, with a human type employed strictly between 0
and its supply at cost w, covers the other case. Now suppose C fails to be differentiable
at Q∗N . Then no least-cost industry uses machines and each employs every human
type at either 0 or its full supply, so its aggregate is ν̄ = ∑i∈S µi δyi for the employed
set S. By Lemma 5, Q∗N = FT (ν̄). There are 2K sets S, which proves (iv).

Proof of Proposition 7 and the task-model exit condition. We check the augmented technol-
ogy, differentiate output, and then evaluate the human entry margin at a machine-only
firm.

Step 1: the augmented technology. The scale multiplier is

                        S(m, z)
                                = (1 + m)z−1 exp{ϕm/(1 + m)},
                          m

with limit one at zero. Thus F (ν) = FT (ν)S(m, y∗ )/m. Lemma 4 and continuity
of the multiplier give continuity and the positive average-product extension in As-
sumption 1(i). Differentiability follows from the chain rule below. At equal mass, a
first-order stochastic improvement raises both FT and mean coordination; since the
multiplier increases in coordination, the product is monotone. At a fixed composition,
∂m log(S/m) = (z − 1)/(1 + m) + ϕ/(1 + m)2 changes sign at most once, from posi-
tive to negative, soRaverage product is quasiconcave. Finally, on unit compositions,
F (mν) = eϕ FT (ν)m y∗ dν [1 + o (1)]. Bounded capabilities make the remainder uniform
and the exponent Lipschitz under mixing. Hence the augmented technology satisfies
Assumption 1.

Step 2: the bid. Adding mass t at capability y raises size from m to m + t and changes
mean coordination by t(y∗ − y∗ )/m + o (t). The first variation, which measures the




                                             83
output change per unit added, is therefore
                                                                 
            S           T  FT
     Dy F =         Dy F +    [m∂m log(S/m) + ∂z log S (y∗ − y∗ )] .                (TASK-VAR)
            m              m

All quantities on the right are evaluated at the original firm. At a positive preferred
size, ∂m log(S/m) = 0 and ∂z log S = log(1 + m). Taking the ratio of (TASK-VAR) for
the worker and the machine cancels S/m and gives (TASK-BID). The denominator
is positive because the firm values machines. The wage equality follows from Theo-
rem 2(i). With constant returns, both scale derivatives in (TASK-VAR) are zero, so the
coordination term disappears.

Step 3: the exit condition. Use the human share λ and unit composition νλ from
Proposition 5, with mean coordination zλ = λy∗H + (1 − λ)y∗M . Constant returns of the
task technology give
                                                 S(m, zλ )
                            a(λ) = FT (νλ ) max            .
                                            m ≥0    m
The unique, bounded preferred scales in Proposition 5(i) permit the envelope theorem,
including a zero preferred scale. Differentiating from the right at the machine-only
mix gives

                 a′+ (0)   Dy H FT (δy M )       H     M             ∗ M
                                                                              
              1+         =                 + ( y ∗ − y ∗ ) log 1 + m  ( y ∗ )   .
                  a (0)     FT (δy M )

Here homogeneity gives Dy M FT (δy M ) = FT (δy M ). To evaluate the remaining ratio, let
πd be task prices at the machine-only optimum. Every task receives positive machine
time, so πd ydM has the same value for every task d. The best-task formula (BEST-TASK)
then gives
                                Dy H FT (δy M )       ydH
                                                = max     .
                                  FT (δy M )       d yM
                                                       d
Substitution in the condition in Proposition 5(i) proves the task-model exit condition,
including equality. This step uses the strict concavity and feasibility hypotheses of
Proposition 5(i); the bid identity does not require them.

Checks for Figure 28. Every composition in this figure has mean coordination between
.8 and .97, so preferred sizes are positive and below .5/.03 − 1 < 16 < µ. Task output
per agent is at most 2 and the scale multiplier is at most e.5 , so every preferred
firm’s output is below 52. Machine-only average product is at least 2eℓ(.8) > 2, with
ℓ defined in (CES-PEAK), so relaxed equilibrium output exceeds 200(3 − 1/2) =
500. Every preferred scale is feasible, including at the relaxed optimum required by
Proposition 5(i).

                                              84
On the coordination path, AI is twice as productive on every task. For machine share
s, unit-workforce task output is 1 + s and mean coordination is z = .95 + (y∗M − .95)s.
Optimized average product is a(1 − s) = (1 + s)eℓ(z) . Where humans coordinate better,
y∗M < .95, differentiation gives
                                                                        
               ∂2s a(1 − s)                M              1            2
                       M
                                 = (.95 − y∗ )(1 + s)         + ℓ ( z ) − 2ℓ ′ ( z ).
                                                                 ′
            (.95 − y∗ )e  ℓ( z )                        1 − z

The figure script uses outward-rounded arithmetic on a 100 × 100 grid of rectangles
covering the whole share interval and the coordination path below .95. The upper
bound is below −.049, verifying strict concavity where we use the task-model exit
condition. At and above y∗M = .95, replacing each human with half a machine
preserves task output, weakly raises mean coordination, and reduces input cost.
Reoptimizing scale therefore makes machine-only production strictly cheaper. The exit
statistic .5 + (.95 − y∗M ) log[.5/(1 − y∗M )] reaches .6 at AI coordination approximately
.879879.
Along the coordination path, we minimize unit cost over machine shares and choose
the wage that clears human supply, or the outside wage when supply is slack. Saved
checks compare the bid formula with wages in mixed firms, search for profitable entry
on 20,001 shares, and verify resource accounting and firm feasibility. Independent
cost linear programs, scalar minimizations, and finer composition grids check selected
points. The saved checks in images/task/task_rent_checks.json record the path,
snapshots, and residuals.

Proof of Theorem 3. The result follows from Theorem 4, proved above. Parts (i)–(ii) give
unique output and identify competitive task allocations with the aggregates of equilib-
rium industries under optimal assignments. If some equilibrium uses machines, its
industry is least cost at that output. Part (iv) then makes the cost function differentiable
there, and part (iii) gives equality of the two sets of equilibrium wage vectors.


A.5 Continuity of values and wages. Fix a continuous feasible AI path y M (θ ) on
an open interval Θ, holding all other primitives fixed and maintaining machine via-
bility. Identify a firm by its human inputs and machine quantity, with the Euclidean
topology on each component of F + ⊔ F 0 . We use weak convergence against bounded
continuous functions on this disjoint union.

  Proposition 9 (Continuous values and closed equilibrium limits). If Assumption 1
  holds and the AI path is continuous, then:

    (i) Minimum cost ( Q, θ ) 7→ C( Q; θ ) is continuous on R+ × Θ.


                                              85
                               ∗ ( θ ) is continuous.
   (ii) Maximal surplus θ 7→ W N

   (iii) Equilibrium quantities θ 7→ Q∗N (θ ) are upper hemicontinuous.

   (iv) Equilibrium industries θ 7→ Σ∗ (θ ) have closed graph under weak conver-
        gence of finite industry measures.


Proof of Proposition 9. We extend the cost argument in Section A.1.1 to a moving AI
profile, then pass to surplus maximizers.

Step 1: joint cost continuity. The atomistic machine cost c̄(θ ) = r/L(δy M (θ ) ) is contin-
uous. Nearby parameters and bounded output therefore share the scale and total-input
bounds used in Lemma 1. Take ( Qn , θn ) → ( Q, θ ) with Q > 0 and a finite-support min-
imizer at ( Q, θ ). Update its machines. Trim any complete firm whose output exceeds
Qn to its first scale producing Qn . Inputs weakly fall and each adjusted output con-
verges to its original value. Reduce weights if total output exceeds Qn , or fill a shortfall
with atomistic machines at vanishing cost. This gives lim supn C( Qn ; θn ) ≤ C( Q; θ ).
For the reverse inequality, choose minimizers with at most K + 3 types. Use the same
scale, labelled unit composition, and total-input representation as in Section A.1.1,
identifying the machine component by its quantity. Pad the lists with zero coefficients.
The uniform bounds give a convergent subsequence. Joint continuity of output per
input, including at zero scale, preserves output, cost, and all individual and aggregate
constraints. The limiting finite list implements an industry at ( Q, θ ), proving the lower
bound. At Q = 0, use 0 ≤ C( Q; θ ) ≤ c̄(θ ) Q.

Step 2: values and quantities. Joint continuity gives uniform cost convergence on
[0, D N (0)]. Berge’s theorem applied to UN ( Q) − C( Q; θ ) gives continuous maximal
surplus and upper hemicontinuous maximizing quantities.

Step 3: limits of industries. Suppose equilibrium measures σn converge weakly to
a finite measure σ as θn → θ. Active equality and Lemma 1 give cmin m f ≤ pn q f ≤
c̄(θn ) D N (0) on each positive-scale support. Thus firm sizes have a common bound.
Weak convergence also bounds total activity weights. On this size range, inputs
and costs are bounded continuous functions, and outputs converge uniformly. Their
integrals therefore converge, using continuous cutoffs outside the common bound. In
particular, Qn → Qθ (σ ). Human feasibility passes to the limit, as does the market cap:
                             Z
                                      (qθn ( f ) − Qn )+ dσn ( f ) = 0.
                                 F+

The two firm components are disjoint, so this integral also uses a bounded continuous
integrand on the relevant size range. Thus σ is feasible and its surplus is the limit

                                                  86
of maximal surplus. Step 2 makes that limit maximal at θ, and Theorem 1 gives
equilibrium.

Closed equilibrium limits do not imply a continuous selection. Moreover, a firm with
vanishing activity can still set a wage. Wage continuity therefore requires control of
the supported firms.

 Definition 2 (Wage-interior industry). An industry σ is wage-interior if its positive-
 scale support is nonempty and compact, every firm on that support uses machines
 with Dy M F (ν f ) > 0 and has strictly slack human staffing constraints, and each
 human type i satisfies
              Z                                                 Z
                      νH     i
                       f ({ y }) dσ ( f ) < µi            or             νH     i
                                                                          f ({ y }) dσ ( f ) > 0.
                  F                                                 F+

Compactness makes the strict inequalities uniform and keeps supported sizes away
from zero. The last condition ensures that each fully employed type has an employer
with an interior match. Theorem 2 therefore identifies wages with bid envelopes.

  Lemma 6 (Support closeness controls wages). Consider wage-interior equilibrium
  industries (σn , wn ) and (σ, w) with frontier machines ynM and y M . If

            ynM −→ y M               and          d H (supp(σn |F + ), supp(σ|F + )) −→ 0,

 where d H denotes Hausdorff distance between sets of firms, then the wage vectors
 converge:
                                ∥wn − w∥∞ −→ 0.


Proof of Lemma 6. For a firm under frontier ynM , write

                                                            Dy F ( ν f )
                                             bnf (y) := r                 .
                                                            DynM F (ν f )

Wage interiority and Theorem 2 give, for every type i,

           wi =           max            b f (yi ) ∨ w,        win =          max            bnf (yi ) ∨ w.
                      f ∈supp(σ |F + )                                   f ∈supp(σn |F + )

By Assumption 1(ii), the human and machine marginal products vary continuously
with the firm and the machine frontier away from zero scale. The interiority margins
at the limit industry keep the machine marginal product bounded away from zero
for all nearby supports. Hence every type’s bid varies continuously across paired


                                                          87
firms. Hausdorff convergence pairs each firm in either support with a nearby firm in
the other, so the two highest bids converge. The number of human types is finite, so
convergence holds in the sup norm.


                B EQUILIBRIUM CONCEPT AND FIRM COUNTS

B.1 Complete firms and activity weights. A recipe describes a complete firm; its
activity weight counts copies. Divisible weights relax integer firm counts without
relaxing the limits on each complete firm or aggregate human use.
At a fixed output requirement and capacity cap, divisible weights make the cost prob-
lem convex. This relaxation is exact for atomistic firms and approximates indivisible
firms when each is small relative to the market. With large firms, the concentration
index measures complete-firm capacities. An integer industry can have different cost
and need not admit the same exact supporting prices.


B.2 The replacement game. We fix demand scale N. A one-shot challenge tests every
possible replacement of a status-quo contract.

Players and actions. Player 0 represents consumers; player i ∈ {1, . . . , K } owns
human type i’s resources. Two disjoint copies of [0, 1] index organizers and producers.
Entrants have outside payoff zero. Machines are supplied competitively at resource
price r.
An organizer stays out or offers a contract ω = ( Q, σ, p, w, t) with Q > 0, σ ∈ Σ,
Q(σ ) = Q, p ≥ 0, wi ≥ w, and transfers satisfying

                                             K
                                  t E + t0 + ∑ ti = 0.
                                            i =1

The transfers pay the organizer, consumers, and human coalitions, respectively. Each
protected party accepts or rejects the offer. Conditional on acceptance, a producer
stays inactive or chooses an intensity a > 0 and a recipe f ∈ F 0 ⊔ { g ∈ F + : q g ≤ Q}.
Human coalition i chooses employment hi ∈ [0, µi ]. The intensity is an unrestricted
density over producers. Complete-firm feasibility restricts recipes; aggregate clearing
restricts deployed inputs. Producer actions must be measurable and induce a finite
industry measure.

Information and timing. All primitives, offers, actions, and payoffs are public. Given
an implemented status quo, or no contract, an inactive organizer can make one chal-
lenge. Protected parties accept or reject simultaneously. A rejection keeps the status

                                           88
quo and pays the challenger zero. After unanimous acceptance, producers and human
coalitions choose actions at the proposed prices. The offer replaces the status quo only
if optimal actions implement it and clear markets; otherwise the status quo remains. A
successful offer commits consumers to buy Q at the internal payment p. The displaced
organizer and producers receive zero.

Payoffs and clearing. Write Hi (σ ) for aggregate employment of type i. The protected
parties receive

             Π0 (ω ) = UN ( Q) − pQ + t0 ,              Πi (ω ) = (wi − w) Hi (σ ) + ti .

The organizer receives t E ; without a contract all these net payoffs are zero. A producer
choosing ( a, f ) earns                                      
                                                           Z
                                a     pq f − rν M
                                                f (Y ) −            w dν H
                                                                         f ,
                                                               YH

and inactivity earns zero. A human coalition maximizes (wi − w)hi ; its transfer does
not depend on its labor choice. With inactive producers assigned intensity zero,
implementation requires
            Z 1
  σ( B) =         ae 1{ f e ∈ B} de    for every Borel set B,            Hi (σ ) = hi ,   Q(σ ) = Q.
             0

The offer has a competitive continuation if optimal producer and human actions satisfy
these clearing conditions. As proved in Section A.1, this is equivalent to ( p, w) ∈
Λ( Q, σ ).

Admissibility and solution concept. A contract is admissible if it has a competitive
continuation, balanced transfers, and t E ≥ 0, Π j (ω ) ≥ 0 for every protected party
j = 0, . . . , K. Zero producer profits and balanced transfers give the accounting identity

                               Π0 ( ω ) + ∑ Π i ( ω ) + t E = W N ( σ ).
                                             i

Protected parties accept exactly when an offer preserves their status-quo payoffs; an
organizer enters if it can gain strictly. An admissible offer ω     b blocks an implemented
contract ω if
                      Π j (ω
                           b ) ≥ Π j (ω ) ( j = 0, . . . , K ), bt E > 0.

A contract is replacement-stable if no admissible offer blocks it. An equilibrium outcome
(σ, w) is supported by such a contract. This is the stable-contract test in the main text,
not Nash equilibrium of a simultaneous-offer game. It tests every replacement without
choosing an order of proposals.



                                                   89
                     C CONNECTION TO THE TASK MODEL

In our model an agent brings its whole capability vector to every domain at once. In
a task model an agent has one unit of time and divides it among tasks (Acemoglu
and Restrepo, 2018; Aghion et al., 2019). We show that the second is a special case of
the first. Switch coordination off, impose constant returns, and read each productive
domain as a task. Our framework then delivers the task model exactly: the same
output, the same assignment of factors to tasks, and, except at finitely many output
levels, the same wages (Theorem 4). Under constant returns, the mean-capability
technology corresponds, up to output units, to equal time on every task. Optimal task
assignment allows agents to specialize.


C.1 The task economy. We write the task model on its own terms first, with no
reference to firms or to our capability space. There are n tasks. A final good is
assembled from task outputs z = (z1 , . . . , zn ) by the constant-returns aggregator
                                                  1/ρ
                                        1 n ρ
                                        n d∑
                           L(z) =             zd          ,         ρ < 1,
                                           =1

read as the geometric mean at ρ = 0. Human type i has mass µi , reservation wage
w > 0, and task productivity yid , measured as output per unit of time. A machine has
task productivity ydM and can be rented without limit at r > 0 per unit of time. All task
productivities lie in [y, y] with y > 0.
An allocation divides each factor’s time across tasks: masses ℓid ≥ 0 of type-i time and
k d ≥ 0 of machine time on task d, with ∑d ℓid ≤ µi . Task outputs and the resource bill
are
                            K
                     zd = ∑ yid ℓid + ydM k d ,       w ∑ ℓid + r ∑ k d .
                           i =1                               i,d            d

Humans and machines are perfect substitutes within a task and differ only in their
task productivities. The final good sells at the demand price PN .

  Definition 3 (Competitive equilibrium of the task economy). An allocation to-
  gether with task prices π, wages w, and an output price p is a competitive equilib-
  rium if
    (a) output clears at the demand price, p = PN ( L(z)), and task prices are
        marginal revenue products, π = p ∇ L(z);
   (b) every factor works only where it earns most: ℓid > 0 only if task d maximizes
       πd yid , and k d > 0 only if task d maximizes πd ydM ;


                                              90
    (c) machines break even, r ≥ maxd πd ydM , with equality if any machine works;

   (d) each human type earns its best task or its outside option:

                                  wi = max{w, max πd yid }.
                                                  d

       Type i works fully when its best task pays more than w, and does not work
       when it pays less.

No firms appear in this description, and none are needed. Constant returns leave the
boundary between producers undetermined, which is why the task literature works
with an aggregate.


C.2 The task technology. Use FT from Section 7.1: a firm assigns its humans and
machines optimally across tasks and pays each agent once. Keep all other primitives
fixed. Lemma 4 verifies Assumption 1, so equilibrium existence, efficiency, and cost
duality apply. Constant returns give FT (mν) = mFT (ν) and γ ≡ 1. The large-market
result therefore does not apply. Nor do the affine bids: task output depends on the
distribution of skills, so FT need not satisfy Assumption 2. Its marginal product instead
equals the best-task value in (BEST-TASK).


C.3 The equivalence. How can an economy of firms match an economy with none?
Because pooling cannot lower output and preserves resource cost (Lemma 5). Least-
cost industries therefore attain the same output as a single firm that combines their
inputs.
Our equilibrium differs from the competitive one in two further ways: its internal
payment p need not equal the demand price, and its contracts include balanced
transfers. We therefore compare output, assignments, and wage vectors, not final
payoffs. Write ∂C( Q) for the subdifferential of least cost at Q, the slopes of the lines
that touch C at Q and lie below it.

  Theorem 4 (The task model is our model with the task technology). Fix a demand
  scale N and run our economy with FT . Then:

    (i) Same output. Efficient output Q∗N is unique. An industry belongs to an
        equilibrium outcome of our economy if and only if it produces Q∗N at least
        cost. A competitive equilibrium of the task economy exists, every competitive
        equilibrium produces Q∗N , and the competitive allocations are exactly the
        aggregates of our equilibrium industries.


                                           91
   (ii) Same assignment. In both economies every employed factor works only on
        tasks that maximize πd yd , at task prices proportional to ∇ L(z∗ ) evaluated
        at the common task outputs. How our economy splits that allocation across
        firms is indeterminate.

   (iii) Same wages. Every competitive wage vector is an equilibrium wage vector
         of ours, and the two sets coincide if and only if C is differentiable at Q∗N .
         Wages are then wi = max{w, maxd πd yid } in both. Otherwise our equilibrium
         supports every payment in ∂C( Q∗N ) and the competitive equilibrium selects
         PN ( Q∗N ) from it.

   (iv) Finitely many exceptions. C is differentiable at Q∗N whenever some least-cost
        industry there uses machines, or employs some human type in an amount
        strictly between 0 and
                             its supply. It can therefore fail only at an output of the
                T                                                       K
        form F ∑i∈S µi δyi for a set S of human types, so at most 2 outputs in all.

Both economies pick the least-cost way to make the efficient quantity, and they assign
factors to tasks in the same way. They can part company only over wages, and only
where least cost has a kink. There the competitive equilibrium lets demand choose one
payment, PN ( Q∗N ), while ours accepts every supporting payment, because consumers
and workers can divide the surplus through transfers. By part (iv) a kink needs every
employed human type to be fully employed and no machine to work. With one
human type that happens only before automation begins. Once any machine works,
our wages are the competitive wages.

 Example 2 (A kink before automation). Let n = 3 and ρ = −1. One human
 type has mass one and productive capability profile (1, 1, 1). The machine has
 productive capability profile (1.2, 1, .8). Coordination entries play no role. Let w =
 .2, r = .5, and P( Q) = (2 − 3Q)+ at N = 1. A machine-only firm produces about
 .327 per machine, so its unit cost is about 1.53 < P(0) and the standing condition
 holds. Humans alone produce 1/3 per unit, with task prices (1/3, 1/3, 1/3). By
 (BEST-TASK), one more human adds 1/3 and the first machine adds .4, on task
 1. Least cost is therefore C( Q) = .6Q up to Q = 1/3, and (UPPER) shows that
 no firm with machines is cheaper. Beyond 1/3, output needs machines, and the
 first units cost r/.4 = 1.25 per unit of output. Since .6 < P(1/3) = 1 < 1.25,
 efficient output is Q1∗ = 1/3, produced by humans alone, and ∂C(1/3) = [.6, 1.25].
 The competitive equilibrium sets p = 1 and w = p/3 = 1/3. Our equilibrium
 supports every p ∈ [.6, 1.25], so every wage w = p/3 ∈ [.2, 5/12]. At the lowest
 wage, humans earn their outside option. At the highest, the first machine just
 breaks even.



                                           92
Under constant returns, the mean-capability technology instead gives
                                  Z                Z      
                        F (ν) = L    y1 dν, . . . ,   yn dν .
                                       Y              Y

An equal time assignment produces F (ν)/n, so F (ν) ≤ nFT (ν). Optimal task assign-
ment can raise output by letting agents specialize. Its marginal product is the best-task
value in (BEST-TASK); the mean-capability technology instead gives the affine bids in
(BID).


                D CES EXAMPLES AND NUMERICAL METHODS

We give the calculations for the current CES figures and distinguish analytic proofs
from numerical checks. Parameters appear beside each calculation or in the cited
figure footnote. The large-market wage proof is in Section A.3.4.


D.1 Common CES formulas. At mean coordination z, preferred scale is
                      
                      0,
                                           z ≤ 1 − ϕ,
                ∗
               m (z) = ϕ/(1 − z) − 1,       1 − ϕ < z < 1,                 (CES-SCALE)
                      
                      
                        +∞,                 z ≥ 1.

For 1 − ϕ < z < 1, define the optimized log scale factor by

                                                      1−z
                  ℓ(z) := ϕ − (1 − z) + (1 − z) log       .                 (CES-PEAK)
                                                       ϕ

The best average product at a composition is then its level factor times eℓ(z) . For
z ≤ 1 − ϕ, the best scale factor is one, attained at zero scale. At z = 1, its supremum is
eϕ and is not attained at a finite scale. For z > 1, it is unbounded.

The CES scale formulas. At mean coordination z, the CES average product is propor-
tional to (1 + m)z−1 eϕm/(1+m) . Its log derivative in scale is

                                   z−1       ϕ
                                        +          .
                                   1 + m (1 + m )2

The derivative changes sign at most once, from positive to negative. Its sign gives
(CES-SCALE), including the zero-scale corner and the unattained optima. Substitution
gives (CES-PEAK).


                                           93
A common verification method. At equal unit input costs r = w = 1, a bound
q f ≤ Am f for every complete firm, with the corresponding bound for atomistic
activities, implies W N (σ ) ≤ UN ( Q) − Q/A. An industry that attains this bound at its
maximizing quantity is efficient. If its firms can be staffed and fit in the market, the
prices p = 1/A and w = 1 support it, so Theorem 1 gives equilibrium. If one share
and scale uniquely attain the bound, every equilibrium uses them. Each calculation
below checks the required feasibility conditions.
For a separate-production bound q f ≤ a(1)h + a(0) a, the same argument uses the pure
human and machine activities. At p = 1/a(0), humans work fully when a(1) > a(0)
and do not work when a(1) < a(0), provided demand leaves positive machine output
and both pure firms fit. The wage is max{1, a(1)/a(0)}. At equality, every feasible
employment split has the same cost. We verify the output bound and market fit in
each application.


D.2 Firm-size envelopes.

Verification of Figure 14. Set ϕ = .3, human coordination y∗H = .95, and human supply
µ = 2. Both productive skills equal one for humans and AI. We vary AI coordination
y∗M ∈ [.70, .975]. At human share λ, preferred size capped by human supply is
                                                          
                                    ∗ M             M
                                                        2
                            min m y∗ + λ(.95 − y∗ ) ,         ,
                                                         λ

with no staffing cap at λ = 0. Panel (a) fixes λ = 1/2: size reaches its cap of four at
y∗M = .93. Panel (b) takes the lower and upper envelopes over shares.
The lower envelope is

                        M(y∗M , 2) = min{m∗ (min{y∗M , .95}), 2}.                 (SIZE)

Every composition has preferred size at least the first term and a staffing cap at least
two. A pure composition attains the smaller term. The lower envelope rises from zero
at .70 to two at .90.
Below .95, preferred size rises with the human share while the staffing cap falls. At
share zero the former binds; at share one the latter binds, since m∗ (.95) = 5 > 2. Their
unique crossing therefore gives the upper envelope. Substituting λ = 2/m into the
preferred-size formula gives

                    (1 − y∗M )m2 + (y∗M − 1.2)m − 2(.95 − y∗M ) = 0.              (CAP)

The leading coefficient is positive and the constant is negative, so the quadratic has


                                           94
                              M
                                                               √
exactly one
         √ positive root. At y∗ = .85, that root is (7 +           97)/6, with human share
12/(7 + 97).
At or above .95, no composition has preferred size above the AI-only size, which has no
staffing cap. Thus the upper envelope is m∗ (y∗M ) = .3/(1 − y∗M ) − 1. Both expressions
equal five at .95. These envelopes bound equilibrium sizes under Proposition 1; the
shaded band does not assert that every size occurs in equilibrium.


D.3 Coordination below the scale threshold.

Verification of Figure 16. Set y H = (1, 2, .5), human supply 20, ϕ = 1, ρ = −1, r =
w = 1, and P( Q) = (2 − Q/10)+ . For path progress θ ∈ [0, 1], we first find the best
composition, then check market fit and human supply.

Step 1: optimal size and composition. AI’s first skill is two on all three paths. Write
b = y2M for its second skill and d = y∗M − .5 for its coordination advantage. Red has
b = 1 and d = .05 + .2θ; blue has b = 1 + θ and d = .05. Dark green has b = 1 + θ and
d = 0. At machine share s, the mean skills are x = 1 + s and y = 2 + (b − 2)s. The
coordination shortfall is q = 1 − y∗ = .5 − ds. Preferred size is m = 1/q − 1 ∈ [1, 3],
and log average product is

                                       2xy
                          g(s) = log       + 1 − q + q log q.
                                       x+y

Both inputs cost one, so firms maximize g. Differentiation gives

         1 b−2 b−1                                       1   ( b − 2)2 ( b − 1)2 d2
  gs =     +   −     + d log(1/q),               gss = − 2 −          +            + .
         x   y   x+y                                    x        y2     ( x + y )2  q

On red, gss ≤ −1/2 + .252 /.25 < 0. On blue and dark green, x ≤ 2, x + y ≥ 3,
0 ≤ b − 1 ≤ 1, and q ≥ .45, so gss ≤ −1/4 + 1/9 + .052 /.45 < 0. Thus all three paths
have a unique maximizing share, including corners. Initially gs (1/2) > 0 on red and
blue, so their optimal share exceeds 1/2. Dark green starts at share 1/2 and size one.
On red, gs (0) > 0 and gs (1) ≤ −1/2 + .25 log 4 < 0, so the optimum stays interior.
Since
                              gsd = log(1/q) + ds/q > 0,
the share rises strictly. On blue and dark green,

                                       2         3
                               gsb =     2
                                           −            > 0,
                                       y     ( x + y )2




                                            95
because x ≥ 1, y ≤ 2, and hence y/( x + y) ≤ 2/3. The share rises until it reaches one
and then stays there; at b = 2, gs (1) = 1/4 + d log(1/(.5 − d)) > 0.

Step 2: attain the surplus bound. Let A = exp( g(s)) at the maximizing share.
The equal-coordination mixed firm provides the lower bound A ≥ (3/2) exp[(1 −
log 2)/2] > 1.5 along all three paths. For every composition, the skill level is at most
two and the scale factor is at most exp[.75 + .25 log(.25)] < 1.5, so average product
is below three. Optimal output is Q = 10(2 − 1/A) > 40/3. Every preferred firm
produces less than 3 · 3 = 9 < Q and uses fewer than 20 humans. Copies of the optimal
firm with activity weight Q/(mA) use (1 − s) Q/A < 20 humans in aggregate. The
common verification therefore gives equilibrium at price p = 1/A and wage w = 1,
with surplus Q2 /20. Strict composition optimality and unique preferred sizes identify
the industry.

Step 3: separate the two size responses. On blue, size is m = 1/(.5 − .05s) − 1, so

                                 dm        .05     ds
                                    =            2
                                                      .
                                 dθ   (.5 − .05s) dθ

Size rises only through composition and stops rising when the machine share reaches
one. On dark green, d = 0, so mean coordination stays at .5 and size stays at one
despite the rising machine share. On red, differentiation gives

                                 dm   .2s + d ds/ dθ
                                    =                .
                                 dθ      (.5 − ds)2

The first term raises size at fixed composition. The second is strictly positive through-
out the interior of the path, so composition amplifies growth. All three paths raise
average product, output, and surplus. At the same time, activity weight falls: total
input Q/A = 10(2/A − 1/A2 ) falls with A > 1, and firm size is nondecreasing. The
figure plots size and share, not firm counts.


D.4 Competence and human exit.

Verification of Figure 23. Both paths set ρ = −1 and r = w = 1. We bound output for
every firm, then construct industries that attain the surplus bound.

Step 1: complementary mixing. Set y H = (1, 2, .9), y M = (1.5, θ, .9) for θ ∈ [1, 2],
ϕ = .3, µ = 20, and P( Q) = (2 − Q/10)+ . Every share has unique preferred size
m∗ = 2. Use the optimized log scale factor ℓ from (CES-PEAK). The best average




                                           96
product at human share λ is
                                                                           
                                    ℓ(.9)       2(1.5 − .5λ)(θ + (2 − θ )λ)
                     a(λ; θ ) = e                                             .
                                                   1.5 + θ + (1.5 − θ )λ

The two productive capability profiles are not proportional anywhere on this path.
Writing x = 1.5 − .5λ and y = θ + (2 − θ )λ, differentiation gives

                                                 4eℓ(.9) (θ − 3)2
                               aλλ = −                            < 0.
                                                    ( x + y )3

Thus mixing is strictly complementary throughout the path.
The unique maximizing share λ∗ is the interior root of
                                                                   
          ∂              −.5        2−θ                1.5 − θ
            log a =            +               −                      =0
         ∂λ           1.5 − .5λ θ + (2 − θ )λ 1.5 + θ + (1.5 − θ )λ

when 1 ≤ θ < 1.5, and is zero when 1.5 ≤ θ ≤ 2. Indeed, the derivative at λ = 1
is −θ/6 < 0, while its sign at zero is the sign of 4.5 − 2.25θ − .5θ 2 , which vanishes
at θ = 1.5. Differentiating the first-order condition, with y1 and y2 denoting the two
mean productive capabilities, gives

                    dλ∗    (1 − λ∗ )y2 + y21
                        =−                    <0                  (1 ≤ θ < 1.5).
                    dθ     (2 − θ )(y1 + y2 )

The share thus falls and converges to zero at 1.5. At the transition, the condition in
Proposition 5(i) holds with equality.
Let A := a(λ∗ ; θ ) be the largest average product. Apply the common verification
method above. The unique maximizing output is Q = 10(2 − 1/A). Since 1 < A < 3,
this output exceeds 10, while every preferred-scale firm produces less than 6 and uses
at most two humans. Use weight Q/(2A) of the firm with share λ∗ and size two. Total
human use is λ∗ Q/A < 20, so human supply stays slack. The common verification
gives equilibrium at p = 1/A, w = 1. Strict concavity and the unique preferred
scale make the industry unique. As θ rises, A increases and Q/A = 20/A − 10/A2
decreases because A > 1. Both the human share and human employment therefore
fall continuously.

Step 2: segregating mixing. Set y H = (1.1, 1.1, .985), y M = (θ, θ, .9999) for θ ∈ [1, 1.2],
ϕ = .02, µ = 2/3, and P( Q) = (2 − Q/1000)+ . At human share λ, mean competence




                                                     97
is θ + (1.1 − θ )λ and mean coordination is .9999 − .0149λ. Thus

  ∂2                (1.1 − θ )2           .01492          1    .01492    7201
    2
      log a = −                   2
                                    +                ≥ −     +        =         > 0.
 ∂λ             [θ + (1.1 − θ )λ]     .0001 + .0149λ     100    .015    1500000

Strict log convexity implies strict convexity of a. Every firm with human input h and
machine input a consequently obeys

      F (hδy H + aδy M ) ≤ a(1)h + a(0) a,    a(1) = 1.1eℓ(.985) ,   a(0) = θeℓ(.9999) .

Pure firms attain the bound at sizes 1/3 and 199, respectively.
The bound gives industry resource cost at least Q/a(0) + (1 − a(1)/a(0)) TH , where
TH ∈ [0, µ] is total human employment. Maximize the resulting surplus bound.
Output is Q = 1000(2 − 1/a(0)); humans supply TH = µ if a(1) > a(0) and TH = 0
if a(1) < a(0). At equality, any TH ∈ [0, µ] attains the bound. The required machine
input is ( Q − a(1) TH )/a(0) > 0. Throughout this path 1 < a(0) < 2 and a(1) < 2, so
Q > 1000, whereas the machine firm produces less than 398 and the human firm less
than 2/3. The human firm needs 1/3 < µ workers. Both preferred-scale firms can
therefore be staffed and fit in the market, and their activity weights implement every
stated allocation. At prices p = 1/a(0) and w = max{1, a(1)/a(0)}, the output bound
verifies support for all firms. The constructed industries are equilibria and attain the
global surplus bound. Strict convexity rules out mixed firms in every equilibrium. The
unique crossing solves

                     θ = 1.1 exp (ℓ(.985) − ℓ(.9999)) ≃ 1.0796369.

At this crossing, the full interval of employment fractions in Figure 23(f) consists of
equilibria.


D.5 Human coordinators in AI-heavy firms. We reduce entry to the edges of the
composition triangle, then check Figure 22 numerically at 99 sampled AI profiles.
Productive humans have profile (6, 6, .2) and supply 10; coordinators have profile
(1, 1, .9) and supply 1; AI has profile (θ, θ, .2) with θ ∈ [4, 12]. The other parameters
are ρ = −1, ϕ = 3, r = w = 1, and P( Q) = 2(1 − Q/3000)+ .

Reduction to two-type edges. For productive-human, coordinator, and machine
shares (s P , sC , s M ) summing to one, mean competence is 6s P + sC + θs M , and mean
coordination is .2 + .7sC . Preferred size is 3/(.8 − .7sC ) − 1 > 0, and optimized average
product is
                                 (6s P + sC + θs M )eℓ(.2+.7sC ) ,



                                             98
where ℓ is defined in (CES-PEAK) with ϕ = 3. At fixed coordinator share, this
expression is affine in the productive human share, as is the input bill. Thus profit per
unit of input is maximized at an endpoint of each fixed-coordinator-share segment.
Checking the two-type edges therefore bounds entry by every composition; optimizing
size first also covers every scale, including the zero-size limit.

Prices, allocations, and numerical bounds. The solver imposes zero profit on active
firm types, composition optimality for their positive shares, demand clearing, and
human-supply complementarity. A slack human supply fixes its wage at one; a wage
above one requires full employment of that type. For each candidate state, adaptive
Taylor bounds on each edge give an upper bound on entry profit per unit of input,
with a 10−11 floating-point guard. All 99 bounds are below 10−7 , and the largest
equilibrium-equation residual is below 3 × 10−14 . Each active firm uses less than the
available stock of each human type and produces less than market demand. These are
numerical checks at the sampled points, not an exact certificate for the interpolated
segments.
At θ = 4, all humans work together, with wages about 1.501 for productive humans
and 1.624 for coordinators; AI-only firms supply the remaining output. At θ = 12,
productive humans are unemployed. Coordinators remain fully employed at wage
1.005586 in firms with coordinator share .0127096 and machine share .9872904.

Source: images/pythoncode/make_coordinator_ai_sorting.py.
Records: intel-figures/coordinator_ai_sorting_checks.csv and
intel-figures/coordinator_ai_sorting_firms.csv.


D.6 Separate and mixed firms in the CES example.

Verification of Figure 19. We derive the envelopes and check prices, staffing, and market
fit. Both panels use ρ = −1, ϕ = 1, r = w = 1, human supply 50, and P( Q) = (2 −
Q/100)+ . For mean coordination z ∈ [.4, .8], preferred size is m∗ (z) = 1/(1 − z) − 1 >
0. Define the optimized scale factor by

                                   S ( m ∗ ( z ), z )
                         S(z) :=                      = e z (1 − z )1− z .
                                       m∗ (z)

Its log derivatives are (log S)′ (z) = − log(1 − z) and (log S)′′ (z) = 1/(1 − z) > 0.

Panel (a): separate firms. Humans have profile (1, 1, .8) and machines have profile
(1, 1, .4). Productive competence is one at every human share, so

                                               S(.4 + .4λ)
                                a(λ, w) =                  .
                                               1 − λ + λw

                                              99
Set w = S(.8)/S(.4) > 1 and p = 1/S(.4). Both endpoints then equal 1/p. The log
envelope is strictly convex because

                   ∂2                     .16       ( w − 1)2
                      log a ( λ, w ) =         +                > 0.
                  ∂λ2                  .6 − .4λ [1 + λ(w − 1)]2

Every interior share therefore has cost-adjusted best average product below 1/p.
Since the envelope optimizes scale, this bound supports prices against every firm and
excludes active mixed firms.
Demand gives Q = 100[2 − 1/S(.4)] ≃ 108.927. Employ all 50 humans in human-
only firms of size 4, producing 50S(.8) ≃ 80.651. Supply the remaining output with
machine-only firms of size 2/3, using total machine input

                              Q − 50S(.8)
                                          ≃ 25.751 > 0.
                                 S(.4)

Both active firm types break even. Human supply binds, as required by w ≃ 1.469 > 1.
Each human-only firm uses 4 < 50 humans and produces 4S(.8) ≃ 6.452 < Q; each
machine-only firm produces (2/3)S(.4) ≃ .732 < Q.

Panel (b): mixed firms. Humans have profile (2, 1, .6) and machines have profile
(1, 2, .6). Mean coordination is .6 and preferred size is 3/2 at every share. At wage
w = 1, the harmonic-mean competence aggregator gives

                                             2(1 + λ)(2 − λ)
                           a(λ, 1) = S(.6)                   .
                                                    3
Its second derivative is −4S(.6)/3 < 0, and its unique maximum is at λ = 1/2, with
value 3S(.6)/2. Set p = 2/[3S(.6)] and Q = 100{2 − 2/[3S(.6)]} ≃ 147.215. Use only
firms of size 3/2 with human share 1/2. Total human input is

                                   Q
                                        ≃ 38.854 < 50,
                                 3S(.6)

so human supply is slack and w = w = 1 satisfies human scarcity. Each firm uses
3/4 < 50 humans and produces 9S(.6)/4 ≃ 2.842 < Q. The envelope bound proves
firm support, and each active firm breaks even.
In both panels, activity equals total input divided by firm size. The stated prices clear
demand and satisfy support and human scarcity, so Theorem 1 gives equilibrium.


D.7 Numerical checks and records. The analytic proofs above cover all feasible
shares and scales in their stated cases. The table records checks for the numerical

                                          100
figures; their bounds apply only at sampled parameter values and to the stated
tolerances.

  Example               Check and scope                           Record

  Human coordinators    Entry upper bounds below 10−7 per         coordinator_ai_
                        unit of input at 99 points; all           sorting_checks.csv
                        compositions and scales.
  Finite-market         Pure-firm optimization, with additional   ces_support_jump_
  concentration         entry searches at selected states.        certificate.csv;
                                                                  wage_jump_checks.
                                                                  json
  Large changes in      Finite-menu optimization at 21 points;    ces_tipping_
  firms                 additional entry searches find profits    certificate.csv
                        up to 4.7 × 10−6 .

Table 3: Computational checks. The coordinator records are in intel-figures/; other
file paths and supplementary checks are in images/v5/canonical_ces/REPRODUCTION.
md.


Finite-market concentration. The curves in Figures 17 and 26 optimize output over
pure human and machine firms. Additional entry searches at selected states do not
establish equilibrium over the full paths. The analytic concentration result and point-
wise wage limit instead follow from Proposition 3 and the verification in Section A.3.4,
respectively.

Large changes in firms. Figure 25 uses a finite menu with atomistic activities and
the market constraint. A finer menu at the start, wage peak, and endpoint changes
either wage by less than 10−4 . The recorded entry searches do not bound profit over
all feasible firms. For the dashed curve, the calculation upgrades machines in the
initial machine-using firms, holds their inputs fixed, and adds the change in the bid
envelope to the initial wage. Human-only employers and binding staffing limits can
prevent the initial envelope from equaling that wage. The gap between the curves is
therefore a descriptive comparison, not an application of the interior-match derivative
formula throughout the path. The snapshots show the largest human employer; the
diamond denotes atomistic production and has no firm-size meaning.




                                          101
                      E CALCULATIONS FOR THE EXAMPLE

This appendix records the parameters, allocations, and checks behind the example in
Sections 2.1 and 2.4. The two markets share one population of six coders, six writers,
and two coordinators. Employment totals therefore count each human once. Compute
costs r = 1 per copy. The human outside option is 1/4, except in Section 2.4, where it
is one.


E.1 Capabilities and firm scale. All illustrated AI profiles have equal task skills,
y M = (θ, θ, y∗M ), so AI competence equals θ. The human population averages are

                     12(1.8) + 2  59                  12(0.75) + 2(0.97)   547
            L̄ H =               = ,         ȳ∗H =                      =     .
                         14       35                          14           700
For these symmetric profiles, the regime definitions in Section 2.3 reduce to

                        Minimal AGI:     L̄ H ≤ θ ≤ 9,       ȳ∗H ≤ y∗M < 1,
                      Supercompetent:    θ > 9,              y∗M ≤ 1,
                     Supercooperative:   θ ≤ 9,              y∗M > 1,
                                 ASI:    θ > 9,              y∗M > 1.

The boundary y∗M = 1 has a finite productivity ceiling. It must be distinguished from
coordination strictly above one.
At fixed mean capabilities, write z = ȳ∗ for mean coordination. The scale formulas in
Section D.1, with ϕ = 7/4, give
                                                                  1− z
     ∗        7                             7/4−(1−z)       1−z
   m (z) =           − 1,       G (z) = e                                  ,   1 − ϕ < z < 1.
           4(1 − z )                                        7/4

Best output per worker is LG (z). Every below-one coordination value used in the
example lies in this range. Thus m∗ (3/4) = 6, G (3/4) ≈ 2.75529, m∗ (ȳ∗H ) ≈ 7.00654,
and G (ȳ∗H ) ≈ 2.93511.
At coordination one, output per worker approaches the finite, unattained ceiling Le7/4
as firm size grows. Strictly above one, it grows without bound. In a finite market, a
complete firm must fit within market output and human supplies. At specialist and
coordinator shares ss and sc , its productivity-maximizing feasible size is
                                                
                             ∗      12 2
               m = min m (z), , , mfit ( Q) ,           F (mfit ( Q)) = Q.
                                    ss sc

Here shares remain fixed when solving for mfit ( Q); we omit a staffing bound when its


                                             102
share is zero and set m∗ (z) = +∞ for z ≥ 1.


E.2 Markets, prices, and numerical method.

Positive production. Some example profiles fail the standing atomistic-machine via-
bility condition: for minimal AGI, r/L(δy M ) = 35/59 > 0.3. The cost and supporting-
price arguments in Section A.1.1 still apply; that condition ensures positive surplus,
not cost attainment. Here a feasible human allocation gives positive surplus directly.
Two balanced specialist firms of size six produce Q = 60G (3/4) ≈ 165.32 in the niche
market. Even at outside wage one, their surplus is 0.3Q − 0.00075Q2 − 12 ≈ 17.10 > 0.
Each complete firm fits within total output, and together they use the twelve specialists
once. Thus the example has positive production at either outside wage.
For large-market output, replace atomistic machines in the argument of Section A.2.3
by a fixed finite AI firm with unit cost below 0.3. The minimal-AGI preferred firm
has unit cost about 0.20211; the other displayed AI profiles also admit such a firm.
Replicating this recipe is feasible once market output exceeds its capacity and gives
surplus proportional to market size. Hence efficient output diverges. This argument
does not establish convergence to the reported limiting allocations.
Firm activity weights can be fractional. A complete firm with size m and activity
weight a contributes am inputs and aF (m) output. Its complete recipe must still fit
within the market and human supplies. A box in Figures 4 and 7 shows that recipe; its
multiplier gives the activity weight. These weights are not integer firm counts.
We minimize resource cost at each niche output, allowing humans to work in either
market, then maximize surplus over output. We recover internal prices and wages
from the cost problem and search for profitable feasible entrants. Note here that the
internal price p finances production and need not equal buyers’ marginal willingness
to pay P( Q). For one pure-AI firm serving the whole market at an interior efficient
size,
                         P( F (m)) F ′ (m) = r, pF (m) = rm.
When average product rises with size, mF ′ (m) > F (m), so p > P( F (m)). Transfers
then reconcile these two prices.
Without AI, fixed human supply keeps deep-market output bounded and its demand
price tends to 0.3. With AI coordination below one, the limiting deep-market price is
instead p = r/[θG (y∗M )] whenever this unit cost is below 0.3, as it is in the displayed
allocations. Deep output then satisfies

                                    Q          p
                                       −→ 1 −     .
                                  200N        0.3


                                          103
At coordination one the limiting unit cost is r/(θe7/4 ). Strictly above one it tends to
zero; a demand price tending to zero requires Q/(200N ) → 1. We use these limiting
prices in the joint allocation calculation. The numerical records do not establish
convergence of finite-market equilibria to each displayed allocation.
For wage calculations at positive scale, the full marginal product of an added worker
with profile y is
                                                                                     
           F      ∇ L · (y1:2 − ȳ1:2 )                        m ( z − 1)      ϕm
  Dy F =       1+                       + log(1 + m)(y∗ − z) +            +             .
          m                L                                    1+m         (1 + m )2

The task-skill vectors y1:2 and ȳ1:2 contain the first two coordinates, and we evaluate
∇ L at the firm’s mean task skills. The last two terms cancel at an unconstrained best
size. Equal mean task skills give ∇ L = (1/2, 1/2). An interior employment choice
satisfies w = pDy F; a binding staffing or market constraint requires the corresponding
boundary condition.


E.3 Human-only benchmarks. For one human type, six coders at best size produce
6(1.8) G (3/4) ≈ 29.76, compared with 21.79 from six solo coders. Twelve coders
produce 59.51 in two firms, versus 57.22 in one merged firm. The deep-market wage is
0.3(1.8) G (3/4) ≈ 1.488.
Equal coder and writer shares raise competence to five while keeping coordination at
3/4. Two balanced six-person firms produce 2(6)(5) G (3/4) ≈ 165.32, versus 158.93 in
one merged firm. The specialist wage is 0.3(5) G (3/4) ≈ 4.133.
A team of three coders, three writers, and one coordinator has mean competence
31/7 and coordination 5.47/7. Two such seven-person teams produce 181.98, versus
175.66 when merged. Seven is the rounded preferred size 7.00654: with fractional
activities, the same proportions use activity 14/7.00654 and produce the same total
to two decimal places. Marginal products at size seven are 13.828 for specialists and
8.034 for coordinators, giving the reported wages 4.15 and 2.41 after rounding. These
calculations explain the human benchmarks in Figure 2.


E.4 The four regime allocations. Table 4 records the current snapshots in Figure 4.
Specialist and coordinator employment cover both markets; wages for unemployed
coordinators equal their outside option.
Minimal AGI. Pure-AI firms have size 7.00654 and output per copy 4.94775, giving
unit cost 0.202112. A human firm in the deep market employs both coordinators
and 5.13592 specialists. The remaining 6.86408 specialists work across AI firms, with
human shares per firm tending to zero. The niche uses AI-only firms with activity
1.88246. Deep-market AI activity grows as approximately 1.88N.

                                          104
                            Minimal AGI Supercompetent Supercooperative             ASI
   AI task skills θ                  59/35                 12            59/35       12
   AI coordination                547/700           547/700                 1.60   1.05
   Niche output                      65.259          181.005           180.161 187.368
   Niche internal price            .202112           .028620           .030052 .019523
   Niche demand price              .202112           .028493           .029759 .018948
   Specialist wage                 2.90072             .39428            .41443 .26896
   Coordinator wage                1.29801             .47561            .25000 .25000
   Specialists employed                  12                12                 12     12
   Coordinators employed                  2                 2            .97257       0

     Table 4: Joint-market calculations for the example, with outside option 1/4.

Supercompetent AI. At task skills twelve, deep AI firms retain size 7.00654 and have
output per copy 35.22127. The two coordinators work across these firms. Their limiting
wage is
                        1
                          + (0.97 − ȳ∗H ) log(1 + m∗ (ȳ∗H )) ≈ 0.47561.
                       12
The niche employs all twelve specialists in two balanced firms of six. It also uses a
complete AI recipe of size 5.18036 with activity 0.08667. The niche internal price is
0.028620, above the deep price 0.028392, because the preferred deep AI recipe does
not fit in the niche. Specialist pay is the niche internal price times 5G (3/4), or 0.39428.
Thus coordinator pay exceeds specialist pay in this snapshot.
Supercooperative AI. At task skills 59/35 and coordination 1.60, the niche uses human-
only firms of size 6.51455 and mixed firms of size 9.22247, with activities 1.91864 and
0.07281. Coordinators make up 0.077812 of the human-only recipe; specialists make
up 0.705170 of the mixed recipe. Total employment is twelve specialists and 0.97257
coordinators. Thus 1.02743 coordinators are unemployed. Deep production has an
AI-only limiting profile.
ASI. At profile (12, 12, 1.05), the niche uses two balanced human firms of six and a
complete AI recipe of size 3.65806 with activity 0.11769. The human firms supply
165.317 units; AI supplies the remaining 22.051. All specialists work, while both
coordinators are unemployed. The deep-market limiting unit cost is zero, although
the finite niche’s internal price is positive.
Along the competence route, preferred pure-AI size stays fixed and best output per
copy is θG (ȳ∗H ). Along the coordination route it has preferred sizes 34 at 0.95 and 174
at 0.99, with best output per copy approaching (59/35)e7/4 ≈ 9.70062 as coordination
approaches one. Figure 6 illustrates the wage and size changes along these routes; its
intermediate wage curves have not received the same joint output and entry checks as
the four snapshots.


                                              105
E.5 Within-firm and between-firm displacement. Only Section 2.4 raises the outside-
option wage to one. Both displayed paths start with AI coordination below the human
coordinator’s 0.97, and coordinators remain unemployed throughout.
Within-firm displacement. Fix AI coordination at 0.96 and raise both task skills from 3 to
3.4. All employed humans work in one mixed niche firm with activity one; the deep
market is AI-only. At competence three, the niche firm has size 11.00143 and employs
4.57923 specialists. At competence 3.15, specialist employment is 2.39314. It reaches
zero near 3.29535. Human wages remain at one. A pure-AI firm at its preferred size
42.75 would produce 609.62 units at competence three, exceeding niche output 152.80,
so market size constrains the firm’s scale.
With both input costs equal to one, an interior mix equates human and AI marginal
products. If s is the balanced-specialist share, competence is L = θ + (5 − θ )s and
coordination is z = y∗M + (0.75 − y∗M )s. Differentiating output in s at fixed size gives
the condition
                         5−θ
                                     + (0.75 − y∗M ) log(1 + m) = 0.
                      θ + (5 − θ ) s
At exit, set s = 0 and combine this condition with the pure-AI output choice
P( F (m)) F ′ (m) = 1. These equations give the stated exit value. The displayed segment
starts after the earlier replacement of human-only niche firms.
Between-firm displacement. Hold task skills at four and raise coordination from 0.80 to
1.04. Balanced human firms have size six and output per worker 5G (0.75) ≈ 13.77645.
Near the employment threshold, pure-AI firms also operate at their preferred size.
Their unit cost crosses the human unit cost at

                      4G (y∗M ) = 5G (0.75),     y∗M ≈ 0.85210100.

The preferred AI firm then has size 10.83240 and produces 149.23197, which fits within
niche output 151.60823. Numerical entry checks support separate production near
this crossing. Specialist employment is twelve below the threshold and zero above it;
at equality, any employment from zero to twelve has the same cost. The wage falls
from 1.14155 at coordination 0.80 to one at exit. Initially, specialists work in mixed
deep-market firms. They move into human-only firms near the threshold while total
employment stays at twelve.
For Figure 7(b), we select the pre-exit allocation with both six-person human firms in
the deep market and AI-only firms in both markets. It has the same surplus as the
joint-market calculation; human firms need not sort uniquely to that market. The dots
show preferred sizes at the threshold, and ×many denotes the number of AI firms
growing without bound in the deep-market limit.



                                           106
E.6 Calculation records and scope. The regime snapshots use
Example/equilibrium-checks/four_regimes_refined.json, except for the
supercooperative snapshot, which uses the coordination-1.60 state in
Example/displacement-checks/refined_paths.json. Their generating scripts refine
output choices and search over entrant compositions, including boundary
compositions and firms that employ coordinators. The largest recorded entry gain per
input across these four snapshots is below 10−10 .
The current displacement paths are stored in
Example/displacement-checks/within_between_paths.json. The between-firm
path has output and entry checks at 47 states; the within-firm path has four such
checks, including its exit point. The path scripts compare output choices and refine
continuous composition searches. These are numerical checks, not global analytic
certificates over every entrant or every point on a path. The files do not prove
uniqueness at the employment threshold or convergence from finite deep markets.
Appendix D records the separate calculations for the general model’s figures.




                                         107

> Partial extract. anydoc: page 60 of 108 needs OCR. Those pages were skipped; no OCR is installed.

Source: https://arxiv.org/pdf/2611.05417
