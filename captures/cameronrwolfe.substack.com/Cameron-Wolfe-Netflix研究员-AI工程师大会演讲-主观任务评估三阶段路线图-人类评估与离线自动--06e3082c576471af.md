# Summary

Cameron Wolfe提出主观任务评估的三阶段路线图：人类评估定义质量基准，离线自动评估使用校准的LLM评分器实现高效迭代，生产监控通过A/B测试和真实用户反馈验证效果。文章强调利用功效分析、置信区间和重采样等统计方法量化不确定性，并通过多样化、现实且具区分度的数据策展构建可靠评测集，以应对代理系统非确定性和主观性带来的噪声挑战。

Source: https://cameronrwolfe.substack.com/p/subjective-evals


---

This overview was written as a corresponding reference for my presentation at the AI Engineer (AIE) conference. You can find the slides for the talk here.

Evaluation is one of the most difficult problems in current AI research. We see evidence of this everywhere—frequent reports of benchmaxxing or saturation, new benchmarks being released constantly, and even established benchmarks being criticized or discontinued. The set of evaluations used for agents and large language models (LLMs) is already broad and continues to expand rapidly; see below.

Recently released benchmarks sourced from Epoch AI

Despite the growing number of benchmarks, measuring agent capabilities is still incredibly difficult. Agents solve a broad range of tasks that are tough to fully capture in a finite evaluation suite, and evaluation can be expensive because many realistic tasks are long-horizon and complex. Combined with the fact that agents are non-deterministic, these factors make it difficult to draw reliable conclusions from evaluation. When we consider subjective or open-ended tasks, these challenges become even more pronounced. For such tasks, solutions cannot always be verified deterministically. We must rely on human evaluation—or other imperfect proxies like LLM judges—to assess quality, which introduces additional sources of noise and subjectivity into an already difficult evaluation process.

Join many others who use Deep (Learning) Focus to understand AI research. Consider a paid subscription if you would like to help support the newsletter.

Despite these challenges, building reliable evaluations—even for highly subjective tasks—is possible with the right approach. In this overview, we will outline a repeatable, three-part roadmap for evaluating subjective tasks that combines human evaluation, offline evaluation, and production monitoring. Additionally, we will cover practical techniques for improving evaluation effectiveness, including statistical methods for reducing noise and quantifying uncertainty, as well as data curation techniques for selecting diverse, realistic, and informative evaluation tasks. Our goal is to make the evaluation process more systematic, efficient, and reliable. Although the focus is on subjective tasks, many of these techniques are broadly applicable to LLM and agent evaluation in general.

Why are evals so difficult?

Evaluating modern LLM agents is difficult for several reasons; see below. Agents have a broad scope of capabilities, which necessitates building evals for many tasks or domains. Additionally, the tasks being solved by these agents are realistic and—in many cases—long-horizon, which can make the evaluation process surprisingly expensive. Combined with the non-deterministic nature of agents—these models produce different outputs across repeated executions—these factors make drawing reliable conclusions from evaluation difficult. An improvement in a benchmark score does not automatically mean that our agent is “better.” A benchmark may not accurately reflect how the agent is used in practice, and the achieved score could fluctuate between trials due to non-determinism.

These issues can mostly be addressed by properly designing the evaluation process. We can cover more scope by formulating a repeatable roadmap that allows us to quickly build evaluation sets across a wide number of domains. Additionally, we can select evaluation data that is realistic and discriminative, enabling us to assess model capabilities more precisely using fewer evaluation samples. Finally, we can use basic statistical techniques to quantify uncertainty in our evaluation results, helping us distinguish meaningful capability improvements from noise. Such techniques are especially important for subjective and open-ended tasks, where evaluation results tend to be much noisier.

Anatomy of an Agent Evaluation

To better understand evaluation difficulty, we can look more deeply into the structure of the evaluation process; see below. Our evaluation suite is composed of a finite number of tasks on which we evaluate the agent. For each of these tasks, we execute our agent, yielding a rollout and a final solution. The rollout or final solution is then passed into a grader for verification, yielding a pass-fail result for that task. Put simply, we are executing our agent on a set of tasks and measuring the proportion of tasks it successfully completes.

Structure of the evaluation process

Usually, the number of tasks in our evaluation suite is kept relatively small to limit costs. Combined with agent non-determinism, these factors make evaluation results highly variable—we evaluate our agent on a limited set of tasks, and its behavior often changes between executions. Whether we can derive useful information from this evaluation process is largely dependent upon:

Whether tasks in the evaluation are realistic and representative of the diverse tasks that the agent will encounter in the real world.

Properly accounting for noise and uncertainty to determine whether observed performance improvements are statistically meaningful.

Evaluating Subjective Tasks

Expanding upon the topic of noise, most recent work on agent evaluation focuses on tasks with objectively verifiable outcomes. For these tasks, we can often implement a deterministic grader (e.g., executable test cases, string matching, or symbolic verification) to verify solutions. However, when we look at the set of tasks agents are expected to solve in the real world, they lie on a spectrum of verifiability—not all important tasks are deterministically verifiable; see below.

The spectrum of verifiability

On one end of the spectrum, we have domains like math where solutions can often be verified deterministically. For example, we can validate solutions to many math problems using string matching or—for more robustness—symbolic verification. Alternatively, we can use a targeted, LLM-based verifier when deterministic verification is overly brittle. On the other end of the spectrum, however, we have highly subjective tasks like creative writing. For such tasks, quality is subjective and not fully captured by deterministic pass-fail criteria—we usually have to draw upon human experts or LLM judges to verify solution quality.

However, even getting a reliable verification signal from a human or LLM for an open-ended task is difficult. Disagreement—between both humans and LLMs—is common when evaluation criteria are subjective. Attempting to evaluate open-ended tasks introduces additional sources of noise and subjectivity into an evaluation process that was already difficult to begin with. Therefore, we need to take explicit steps to reduce noise, quantify uncertainty, and provide confidence signals during evaluation that distinguish meaningful capability improvements from variability introduced by agents, judges, or the evaluation data itself.

Techniques for Effective Evaluation

Before introducing our evaluation roadmap, we will cover several techniques that are particularly useful for evaluating subjective tasks. These include LLM judges, statistical methods for quantifying uncertainty, and data curation techniques for constructing reliable evaluation sets. Notably, these methods are also applicable to agent evaluation in general—their utility extends beyond just subjective tasks.

LLM Judges and Rubrics

We will not go deeply into the differences between LLM judges and rubrics in this post. For a full deep dive on these topics, see the following overviews:

Generally, LLM judges are provided with quality criteria that they apply consistently across different evaluation tasks—similarly to how evaluation is performed by humans. An example is shown below, where an LLM judge rates coherence using a 1–5 Likert scale. We can extend this setup by adding more criteria and clearly defining how each should be scored. Numerousresources have been created to explain how to construct and calibrate LLM judges.

(from [1])

Rubrics, on the other hand, decompose solution quality into a checklist of specific criteria. These criteria are usually tailored to each individual task, and each criterion can be independently evaluated using an LLM judge. Structuring evaluation in this way allows us to verify concrete aspects of solution quality rather than relying solely on a holistic, higher-level assessment of quality.

An example of this setup is shown below, where task-specific rubrics are used to validate the outputs of a deep research agent. As we can see, the rubric contains detailed checks that are executed by an LLM judge to verify a solution.

(from [2])

LLM judges and rubrics provide a scalable way to evaluate solution quality. For open-ended tasks, these methods can be an automatic proxy for human evaluation when deterministic verification is not possible. However, we must be aware that LLM judges are imperfect and can exhibit systematic biases—we should carefully calibrate and validate their predictions before trusting the evaluation scores1.

Meta-evaluation. Given that LLM judges and rubrics are imperfect proxies for human evaluation, we need to meta-evaluate these components—or measure if their predictions accurately reflect solution quality. To do this, we can collect a golden dataset of human-created evaluation examples and measure if the LLM judge's predictions agree with these samples. Depending on the scoring setup, we can use metrics like correlation, classification accuracy, or many other inter-rater reliability metrics. However, meta-evaluation is a wide area of research with a variety of different methods available. For example, the blog below explores how LLM judge predictions relate to production metrics like abandonment rate. By validating whether judge scores are predictive of meaningful user outcomes, we can go beyond simply measuring agreement with a golden evaluation dataset.

Given that LLM and agent evaluations are inherently noisy, we need techniques for quantifying uncertainty and drawing reliable conclusions from evaluation results. Luckily, we can accomplish this with a small set of well-established statistical tools. In this section, we will cover three key ideas—power analysis, confidence intervals, and re-sampling—that can be used to:

Provide clear confidence signals along with our evaluation result.

Reduce the variance of the evaluation process so that we are more likely to reach a statistically significant conclusion.

These techniques lay the foundation for handling noise and drawing useful conclusions even when evaluating especially noisy or subjective tasks. For a deep dive on these techniques with code examples, please see the overview below.

Power analysis. Before running an evaluation, we need to determine how much data is needed to produce a reliable result. Power analysis2is a statistical tool that can be used to estimate this required sample size based on:

The minimum performance improvement we want to detect (i.e., effect size).

The expected variability of evaluation scores.

Our desired level of statistical significance and power.

In practice, we usually derive quantities like the variability of evaluation scores by empirically estimating them from sampled evaluation data. In contrast, quantities like the minimum detectable effect and significance level are chosen by us, based on the goals of the evaluation. Once these quantities are available, we can put them into a formula to solve for the required number of samples; see below.

Larger effect sizes and lower variance require fewer samples to draw reliable conclusions and vice versa. Power analysis allows us to estimate the number of evaluation samples needed to detect a meaningful performance improvement.

Confidence intervals. An evaluation score is only an estimate of a model’s true performance on an underlying distribution of tasks. Because we estimate performance with a finite set of tasks, the result is subject to sampling uncertainty—we can obtain a different score by evaluating the agent on a different set of tasks.

To quantify this uncertainty, we can construct a confidence interval around the evaluation score. The Central Limit Theorem (CLT) tells us that, given sufficiently many independent samples, the sampling distribution of the mean is approximately normal. We can estimate the standard error of this mean by dividing the standard deviation of evaluation scores by the square root of the sample size. Then, we can construct a 95% confidence interval using this standard error with the following form: mean ± 1.96 × standard_error; see below.

Narrower confidence intervals indicate more precise estimates. However, we should keep in mind that the tasks used for evaluation are not always independent.For example, we can have multiple tasks that are derived from the same codebase or document. In these cases, we can use clustered standard errors to account for correlations between tasks and avoid underestimating the level of uncertainty in our evaluation. When comparing two agents, we can also consider evaluating them on the same tasks and constructing a confidence interval over their paired performance differences to (potentially) yield narrower confidence intervals.

Re-sampling is another simple trick that can be used to reduce uncertainty. Agent evaluations are non-deterministic. Given a single task, our agent can produce multiple different outcomes when we re-run it on this task. Additionally, the LLM judge or rubric used to verify the agent’s solution can also produce multiple different results when re-run. Rather than executing each task once, we can reduce the impact of non-determinism by running the agent multiple times and evaluating the resulting solutions, potentially with repeated grading as well.

By repeating the same evaluation multiple times and averaging the results, we provide a more stable estimate of expected performance on each task. This approach reduces within-task variance and can yield narrower confidence intervals. However, re-sampling only reduces within-task noise and does not address variability across tasks, so higher confidence is not guaranteed.

Using statistics. These techniques provide a simple framework for making agent evaluations more reliable. We use power analysis to determine how much evaluation data we need, confidence intervals to quantify uncertainty and determine whether observed improvements are statistically meaningful, and re-sampling to reduce noise in our results. The primary takeaway is quite simple: evaluation results should always be accompanied by clear confidence signals. Without these signals, we risk mistaking noise for meaningful capability improvements.

Sampling Useful Evaluation Tasks

Beyond accounting for noise, we also need to carefully consider the tasks used to evaluate our agent. Both the amount and quality of evaluation data are important for drawing reliable conclusions. As discussed above, power analysis can help us estimate the required sample size. However, choosing the right type of evaluation data requires considering several additional factors, which we outline below.

Diverse. To comprehensively characterize and measure agent behavior, we need an evaluation set that covers the diverse set of tasks our agent is expected to solve in the real world. Otherwise, we risk artificially inflating evaluation scores by evaluating the agent primarily on tasks where it performs well and excluding areas where it struggles. Put differently, we need to ensure that our evaluation suite is diverse and tests agent behavior across all (or most) use cases that are relevant.

One useful approach for handling diversity is to construct a structured taxonomy of the tasks an agent must solve, which allows us to more systematically measure and improve the coverage of our evaluation suite. For example, GDPval [3] organizes tasks into a hierarchical taxonomy that considers the economic sector, occupation, and exact work activity being tested by each task; see below.

(from [3])

Many other popular benchmarks (e.g., Terminal-Bench, SWE-Bench, Agents’ Last Exam, OSWorld, etc.) organize tasks into categories or taxonomies as well, though the level of detail and structure varies between benchmarks. Organizing evaluation tasks into a taxonomy is useful for several reasons:

Simplifies verification of benchmark diversity and coverage.

Allows performance to be analyzed granularly in each taxonomy area.

Enables extension into new domains by expanding the taxonomy.

Creates a modular setup in which we can improve specific areas of the benchmark without impacting others.

Notably, evaluation taxonomies have always been popular in LLM research—early benchmarks like BIG-Bench, MMLU, and more adopted a similar approach.

Realistic. We want the tasks used for evaluation to be an accurate reflection of how the agent is used in the real world. When curating evaluation data, we should aim to find realistic tasks, ideally sourced from actual production usage of the agent. For example, CursorBench sources tasks from real Cursor sessions to use for evaluation, while SWE-Lancer uses paid freelance software engineering tasks from Upwork to create evaluation examples. By sourcing tasks from the real world, we can reduce the gap between evaluation and how an agent is actually used, increasing the likelihood that benchmark results reflect true capabilities.

(from [4])

Difficult. To meaningfully distinguish agent capability levels, evaluation tasks must be sufficiently challenging to avoid benchmark saturation. In other words, if every agent solves almost every task, the benchmark provides little useful information for comparing their capabilities. Several techniques can be used to assess difficulty:

Infer the difficulty from the source of the questions; e.g., MMLU uses the domain from which questions are sourced as a proxy for difficulty, while τ-bench assigns a difficulty level based on the number of sub-components that are combined to form a single question.

Ask humans to assess question difficulty; e.g., GPQA has human experts write difficult questions that are verified to be difficult by other experts.

Use model-based difficulty filtering by executing one or more agents on candidate tasks and estimating their success rates. We can then identify difficult tasks by filtering for low success rates or tasks that challenge frontier models. For example, model performance is often used to identify difficult subsets of popular benchmarks like BIG-Bench.

These techniques can also be combined to source difficult problems. For example, Terminal-Bench combines model-based difficulty filtering and human review to assess problem difficulty and quality. Additionally, the benchmark creators use targeted failure analysis to identify and resolve quality issues. More specifically, tasks that strong agents consistently fail are passed to an additional failure analysis stage using an LLM-based auditor. By examining the task specification, agent trajectories, and grading results, the auditor helps distinguish legitimate agent failures from potential issues with the task or grader. These findings can then guide further review and improvements to benchmark quality.

Discriminative. In addition to being difficult, problems in a benchmark should be discriminative—meaning that they differentiate between the capabilities of different models. Importantly, difficult tasks are not always discriminative. For example, a task that every agent fails provides little information about which agent is better, even if it is technically difficult. Discriminability can be measured in several ways, including methods from Item Response Theory (IRT). Coming from the field of psychometrics, IRT estimates the probability of answering a question correctly based on the following factors:

The ability of the individual (i.e., a person or model) being evaluated.

Properties of the question itself (e.g., difficulty and discriminative power).

IRT is often used for standardized testing, but the same concepts can be used to find informative evaluation samples; e.g., see DatBench or tinyBenchmarks.

Accurate. Finally, we want to ensure that the tasks and grading criteria used for evaluation are accurate. To do this, we usually use some combination of human and model-based auditing. As described above, one useful approach is failure analysis—executing agents on evaluation tasks and examining failure patterns to identify any issues that exist with the task. We can perform these checks with an LLM auditor, as described in the quote below, or with a human auditor. Usually, model-based auditing is used to scale the quality validation process, while human auditors perform in-depth checks on a select number of difficult or ambiguous cases.

“Each task is attempted four times by a coding agent. An auditing agent receives all four rollouts in a shared workspace containing the problem statement, tests, reference patch, and each rollout’s submitted patch, test output, and full conversation log. The auditor … then evaluates each submitted solution against the specification using its patch and conversation log, and compares this assessment with the observed reward. A passing solution judged incorrect is flagged as a potential false positive, suggesting incomplete verification. A failing solution judged correct is flagged as a potential false negative, suggesting overly restrictive tests or execution failures. These disagreements identify tasks requiring further review and provide concrete evidence of possible mismatches between the intended behavior and the implemented verification.” - from [5]

A Roadmap for Subjective Evaluation

Now that we have covered the necessary tools, we will introduce a roadmap for evaluating subjective tasks. This roadmap consists of three main components: human evaluation, offline evaluation, and production monitoring. We will cover each component individually before explaining how they fit together to form a comprehensive evaluation process. Like before, many of the relevant concepts are applicable to evaluation in general, not just evaluation for subjective tasks.

Human Evaluation

The first step of evaluating subjective tasks is setting up the human evaluation process. Human evaluation serves as our North Star for defining, measuring, and improving quality on subjective tasks over time. In order for humans to evaluate a task reliably, however, we need to create a clear definition of quality. To do this, we usually partner with a small number of subject-matter experts3 to create qualityguidelines for our task. These quality guidelines include:

A small set of quality criteria (e.g., coherence, accuracy, and clarity).

Scoring instructions for each criterion, typically using a binary or Likert scale.

Details on how to properly score each criterion, along with several concrete evaluation examples and corresponding explanations.

Our goal is to create clear evaluation guidelines that minimize unnecessary subjectivity and make the evaluation process as consistent and reliable as possible.

Calibration. Even if we create the best-possible quality guidelines, we should not simply assume that the human evaluation process is reliable—we need to calibrate extensively. Concretely, this means that we should:

Sample multiple human evaluations for the same data.

Update guidelines based on observed sources of disagreement.

Put simply, calibration is an iterative, human-centric process. We test our evaluation guidelines on real data, identify sources of disagreement, and address them through clearer explanations or additional examples. Over time, this process helps to improve agreement between human evaluators—calibration improves the clarity of our quality guidelines and, in turn, benefits agreement.

However, what if agreement remains low despite repeated calibration? In such cases, we may need to reconsider the quality criteria themselves. Our goal is to define criteria that are clear, sufficiently objective, and possible for humans to evaluate reliably. Some aspects of quality are inherently subjective or difficult to assess consistently, even with detailed guidelines. Rather than trying to evaluate everything, we need to be selective—focusing on criteria that are both meaningful and possible to measure reliably. If a criterion yields consistent disagreement, we can simplify it, break it into more specific checks, or even remove it entirely.

Continual monitoring. Calibration is also not a one-time investment—we must continually monitor agreement levels during evaluation to avoid drift. Agreement can degrade over time due to various factors, such as onboarding new human evaluators or simply forgetting guideline details over time. To address these issues, we can continue computing agreement throughout the human evaluation process—by having multiple people evaluate a subset of tasks, setting up intermittent calibration exercises, or even re-evaluating tasks that already have known results—and continue to address any sources of disagreement as they arise.

Running human evaluation. Once we have clear quality guidelines and have calibrated the evaluation process, we are ready to perform human evaluation. First, we sample tasks for our evaluation using the concepts we have covered before—power analysis to estimate volume and several methods to ensure diversity and quality. Then, we sample rollouts for these tasks from our agent and pass them into the human evaluation process. Here, human evaluators serve as the grader, assessing the quality of each generated solution according to our guidelines.

Offline (Automatic) Evaluation

Human evaluation provides useful quality signals, but manually evaluating every new agent or model quickly becomes a bottleneck—we want to test new ideas and iterate on model quality as quickly as possible. To enable this, we can invest in offline (automatic) evaluations. The key idea here is that instead of verifying the quality of a solution with a human, we use an automatic proxy—usually an LLM judge or rubric-based judge. This allows us to evaluate new models and experiments more efficiently and reserve human evaluation for the most promising candidates.

Meta-evaluation. Automatic metrics can be used to verify solution quality similarly to a human, but they are still only an imperfect proxy—human evaluation results remain our North Star in terms of quality. Therefore, we need to meta-evaluate these components using golden data derived from the human evaluation process. Put simply, this golden data includes task solutions paired with validated human quality judgments that serve as high-quality reference evaluation results.

We can measure and improve the agreement of our judge with these golden evaluation samples and iterate upon the judge to improve agreement. The level of agreement we should aim for depends upon the task being solved—subjective tasks often exhibit lower levels of agreement. As a practical baseline, we can measure inter-annotator agreement during the human evaluation process and compare it against the agreement achieved between our LLM judges and human evaluators, aiming to achieve a similar level of agreement between judges and humans.

Creating benchmarks. Once our automatic verifiers have been created and meta-evaluated, we can begin to build benchmarks around them. To do this, we sample tasks using the same principles outlined earlier, execute our agent on these tasks, and verify solutions with our LLM judge or rubric. As with human evaluation, our goal is to measure agent performance across a diverse set of tasks—the difference is that solution quality is now assessed automatically. We should continually improve our benchmarks over time by i) sourcing new evaluation tasks and ii) improving existing tasks so that we can avoid saturation and reduce unnecessary noise.

Handling noise. As mentioned before, we are working with subjective tasks in which both the agent and the verification process are non-deterministic. We need to take concrete steps towards mitigating the level of noise in the evaluation process. Concretely, we can address evaluation noise by adopting a combination of statistical techniques:

Power analysis can be used to estimate the proper benchmark size.

Confidence intervals can be reported along with all evaluation results.

Re-sampling of both agent and judge completions can be used to reduce the variance of the evaluation result.

Our goal is to ensure that every evaluation result provides clear measures of uncertainty that allow us to assess if capability improvements are meaningful.

Production Monitoring

At this point, we have a calibrated human evaluation process and automatic benchmarks for efficiently measuring agent performance. We can use these benchmarks to iterate on model quality, then send promising candidates to human evaluation for a more reliable quality assessment. If the results of this human evaluation process are positive, we might begin to wonder: are we ready to deploy this new agent? Although the answer to this question could be yes, we would be skipping another critical component of the evaluation process.

Production monitoring allows us to define and track key metrics as our agent is used in production. There are a variety of metrics that could be used:

Implicit: session length and abandonment rate.

Explicit: thumbs up or down and user preference feedback.

These metrics provide quality signals that can be used to evaluate our agent based upon how users are interacting with it. Production monitoring provides a complementary perspective on agent quality—rather than evaluating an agent on a curated set of tasks, we measure its performance through real-world interaction.

A/B testing. We can measure these production metrics in an A/B test to better understand the capabilities of our new agent relative to an existing baseline. By doing this, we can perform a kind of “soft” model rollout, in which we vet the quality of our agent before fully deploying it to production. This allows us to evaluate the agent on real-world traffic before committing to a full rollout—production usage becomes an important part of the evaluation process.

Monitoring and improvement. Even after we have A/B tested and deployed a new model, we can continue to monitor production metrics over time so that any concerning trends can be detected and addressed. Production monitoring can also be used to find realistic and difficult tasks to add into other phases of the evaluation process. By analyzing production interactions, we can identify new use cases, difficult tasks, and recurring failure modes that are not yet represented in our existing benchmarks. We can then incorporate these tasks into our human and offline evaluations, creating a feedback loop that continually improves benchmark coverage and grounds the evaluation process in real-world usage of the agent.

Continual Evolution

Even after establishing this evaluation framework, we should continually improve each component by:

Defining new or better evaluation criteria.

Improving human or judge calibration.

Sourcing new evaluation tasks.

Additionally, we can even repeat this entire framework in another domain to build an entirely new evaluation set. Put simply, evaluation is a continually evolving process. As agents become more capable, we need more informative evaluations that can measure performance with greater precision and detect meaningful improvements. Therefore, we must continually work to improve benchmark quality, coverage, and difficulty so that we can avoid saturation and reliably detect any improvements or regressions in agent capabilities.

As we work to improve the evaluation process, there are several common methods or directions that are often targeted, such as:

Difficulty-based refinement: curating more difficult tasks or data to use for evaluation within a benchmark.

Quality-based refinement: identifying and fixing issues in the benchmark (e.g., mislabeled data, vague or unrealistic questions, poor format, etc.).

Diversity-based refinement: expanding the scope of questions and topics covered by a particular benchmark.

However, these are just a few ways to approach improving evaluation quality. For a deeper overview, see the blog linked below, which examines how popular LLM benchmarks have evolved over time to remain relevant and useful.

Evaluation is already difficult, and it becomes even harder when working with subjective tasks due to the additional noise and uncertainty involved. In this overview, we have outlined a framework for building reliable agent evaluations in the presence of noise, along with practical techniques for reducing variance and quantifying uncertainty. Our roadmap consists of three main components:

Human evaluation serves as our North Star by providing a clear definition of quality that human evaluators can consistently apply.

Offline evaluation uses calibrated LLM judges or rubrics as an automatic proxy for human evaluation, allowing us to scale experimentation.

Production monitoring provides additional quality signals from real-world agent usage and enables A/B testing before a full deployment.

At every step, we can leverage the statistical techniques covered in this overview—power analysis, confidence intervals, re-sampling, and more—to reduce noise and provide clear confidence signals alongside evaluation results.

Put together, these components form a multi-layer evaluation strategy that allows us to comprehensively measure agent performance and reliably improve quality over time. We use offline evaluation to test many ideas, progress the most promising candidates to human evaluation, and then validate successful candidates through production A/B testing before a full rollout. Once deployed, we continually monitor agent behavior to identify new evaluation tasks and improve our evaluation process. Through this cycle, we can keep our evaluations grounded in real-world usage and continually adapt them as agent capabilities improve.

Further reading. We have covered a wide variety of ideas in this overview. To help learn more about each topic, an index has been created below that provides links to further reading on various evaluation-related topics relevant to this post:

Hi! I’m Cameron R. Wolfe, Deep Learning Ph.D. and Staff Research Scientist at Netflix. This is the Deep (Learning) Focus newsletter, where I help readers better understand important topics in AI research. If you like the newsletter, subscribe, consider a paid subscription, share it, or follow me on X, Medium, and LinkedIn!

Bibliography

[1] Liu, Yang, et al. “G-eval: NLG evaluation using gpt-4 with better human alignment.” Proceedings of the 2023 conference on empirical methods in natural language processing. 2023.

[2] Shao, Rulin, et al. “Dr tulu: Reinforcement learning with evolving rubrics for deep research.” arXiv preprint arXiv:2511.19399 (2025).

[3] Patwardhan, Tejal, et al. “Gdpval: Evaluating ai model performance on real-world economically valuable tasks.” International Conference on Learning Representations. Vol. 2026. 2026.

[4] Rein, David, et al. “Gpqa: A graduate-level google-proof q&a benchmark.” arXiv preprint arXiv:2311.12022 (2023).

[5] Qiao, Zongming, et al. “MiMo-V2. 6: Scaling reinforcement learning towards self-improvement.” arXiv preprint arXiv:2610.11959 (2026).

We should note, however, that even deterministic verifiers can provide inaccurate results in some cases. For example, the suite of test cases used for coding tasks may contain false positives or insufficient coverage to verify correct behavior.

The idea of power in statistics refers to the ability of some statistical experiment to make a valid measurement in the presence of noise. For example, we want to know whether one model actually improves over the performance of another in the LLM evaluation setting.

In some tasks, we as researchers may already by subject-matter experts (e.g., coding or RSI). For other tasks (e.g., creative writing or workplace tasks in a domain in which we do not work), we must parter with a subject-matter expert who understands the task and can, in turn, identify the difference between a good and bad solution. Usually, keeping the group of subject-matter experts small enables faster iteration and consensus.

Cameron, Your Newletter / Substack articles are very thorough, and at very good length. I am always amazed by the (almost) Thesis level depth that you go to for each substack article.

thanks Cameron! I’m building in this space (automated evals for coding agents) and your posts are always extremely informative. Appreciate all of the work that goes into these!

Cameron, Your Newletter / Substack articles are very thorough, and at very good length. I am always amazed by the (almost) Thesis level depth that you go to for each substack article.

thanks Cameron! I’m building in this space (automated evals for coding agents) and your posts are always extremely informative. Appreciate all of the work that goes into these!
