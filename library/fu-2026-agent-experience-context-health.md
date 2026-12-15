+++
id = "fu-2026-agent-experience-context-health"
title = "DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work"
source = "Fu, G., Beitler, J., and Houck, B. DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work. arXiv:2611.33480v1, 2026. https://arxiv.org/abs/2611.33480v1"
kind = "preprint"
date = "2026-11-24"
topics = ["context", "information-organization", "cost-and-models"]
related = ["houck-2026-cafes-context-quality"]
+++

# DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work

## Scope and currency

Full [preprint v1](https://arxiv.org/html/2611.33480v1) checked 2026-12-15. All authors work for DX, and the evaluated rubric and prompt are proprietary to DX's Agent Experience product; this is a material commercial conflict. The survey is a secondary analysis; the sessions come from a DX pilot; the scenario uses Rovo CLI with Claude Opus 5.5 on one data-analysis task. A new preprint version, evaluator, rubric or harness could change these results.

Topics: [context](../TOPICS.md#context), [information organization](../TOPICS.md#information-organization), [cost and models](../TOPICS.md#cost-and-models). The [DX whitepaper](https://getdx.com/uploads/devex-is-for-humans-ax-is-for-agents.pdf) is a derivative presentation, not an independent study. Artifact availability and functional reproduction are unknown; no independent replication was established in the limited search.

## Evidence

### AX rates observed session friction in four dimensions but does not assess security

[Sections 1 and 3.1](https://arxiv.org/html/2611.33480v1#S3.SS1) describe a retrospective language-model judge using a rubric for clarity, actionability, fidelity and efficiency. Each dimension receives a 1–5 friction rating and explanation; 3 is bounded recovery and 5 direct progress. The rubric asks for evidence as context arrives, so later recovery does not erase earlier friction. Security is excluded; the authors state that a favorable rating provides no security assurance and does not establish that the underlying human intent was appropriate or complete ([section 5.2](https://arxiv.org/html/2611.33480v1#S5.SS2)).

This is the authors' instrument, not proof that its scores measure distinct constructs. The paper **extends** [Houck et al.'s conceptual definition](houck-2026-cafes-context-quality.md#cafes-defines-context-quality-and-is-not-a-measurement-system) with a proposed measurement procedure; shared authorship and framework do not provide independent validation. Its target is friction visible in a session, not accepted engineering outcomes.

### Survey context problems were associated with lower perceived AI usefulness

In the [2026 Stack Overflow survey analysis](https://arxiv.org/html/2611.33480v1#S4.SS1), 9,753 respondents met initial eligibility; 7,847 reported selected context problems and 336 met the adequate-context reference definition. Across seven activities, the proportion rating AI “Very useful” was 12.4–28.2% relatively lower in the problem group; six of seven unadjusted 95% intervals excluded one. Activity denominators differ and respondents overlap across activities.

The unweighted cross-sectional self-reports are relevant to perceived usefulness, not measured agent performance or a causal effect. The analysis does not adjust for respondent or organizational characteristics or multiple comparisons. Applicability outside these survey respondents is unknown; independent reproduction is unknown.

### Naturalistic ratings depended on the scoring configuration and incomplete transcripts

The [DX pilot analysis](https://arxiv.org/html/2611.33480v1#S3.SS3) sampled 1,000 sessions, retained outputs for 968 distinct sessions and produced baseline numerical scores for 882. Actionability was at or below 3 in 59.6% of ratings, Fidelity in 26.6%. Scores tended to fall as message counts increased, but task complexity is an alternative explanation. Pilot selection and score eligibility prevent treating these proportions as population prevalence.

Question perspective, scale, anchors, item count and evaluator configuration affected individual ratings or aggregate scores. One model comparison also changed transcript handling, so differences cannot be attributed to model alone. Three identical retained outputs do not establish independent repeatability. One unblinded researcher found all ratings, explanations and suggestions reasonable in 15 randomly sampled sessions; this is not an accuracy or inter-rater reliability test ([results](https://arxiv.org/html/2611.33480v1#S4.SS2)).

Exports omitted separate system instructions and structured tool calls and results; external material was visible only if reproduced in messages. A missing export is not evidence that the executing agent lacked the material. The commercial pilot, partial evidence and lack of independent reference judgments limit validity and transfer. Independent replication is unknown.

### Every intended defect run processed more tokens than the single clean run

In [sections 3.4 and 4.3](https://arxiv.org/html/2611.33480v1#S4.SS3), one researcher guided one execution of each of 12 intended conditions: a clean baseline and 11 single or combined context perturbations. That researcher, an author involved in developing CAFE(S), designed the perturbations and supplied the human turns while knowing the expected analysis and evaluation criteria ([section 5.1](https://arxiv.org/html/2611.33480v1#S5.SS1)). The clean run processed 473,829 input and output tokens; every other run processed more, ranging from 39.7% to 196.3% above it, with a mean of 905,534, or 91.1% above baseline. These totals are dominated by input, including repeated cache reads, and are not bills or elapsed time. Output alone gives a different picture: condition E produced 4,002 output tokens against the clean run's 5,078.

All 12 passed the numerical activity-estimate check. The clean run scored 9/11 on an automated checklist, the others averaged 5.64/11, and one defect condition scored 10/11. The unadjudicated checklist could reject equivalent ratio orientations, denominators or significance procedures. Its gap is checklist agreement, not established task accuracy. Human acceptance, full human effort, monetary cost and cost per accepted result are unknown.

The intended defects were not cleanly isolated: adaptive researcher dialogue repaired some omissions, shared documentation and earlier artifacts were discoverable, and one condition differed from its intended prompt. One execution per condition and one shared baseline cannot estimate stochastic variability or a population effect; the five evaluators assessed the same executions, not independent replications. This is exploratory evidence about a human-assisted agent system on one analysis task, not a measured effect of reorganizing a repository.

### Targeted and non-targeted flags do not establish diagnostic accuracy

[Section 4.4](https://arxiv.org/html/2611.33480v1#S4.SS4) reports five evaluators scoring the same 12 transcripts. An exploratory flag meant a score below 3 or a decline of at least two categories from that evaluator's clean score. Targeted flags ranged from 10/20 to 17/20; non-targeted flags ranged from 4/28 to 10/28, including the clean reference. Fidelity separated most consistently and Actionability least consistently. Alternative thresholds changed the rates.

Non-targeted flags are not necessarily false positives: the delivered AE condition included false factual statements even though Fidelity was not an intended target. Other cross-dimension flags may be warranted, overlapping effects or unwarranted; independent adjudication is absent. Condition labels were visible to four evaluators and clarifications could cue all five. No blinded diagnostic accuracy, discriminant validity or effect of acting on AX feedback is established. Independent replication is unknown.

## Findings

The preprint introduces an operational diagnostic and describes how its ratings vary with configuration and intended defects; it is not a validated general-purpose score. The survey, pilot and scenario answer different questions and should not be pooled as replications. Fixed evaluation configurations and independent blinded reference judgments would be needed to test score reliability and diagnostic validity.
