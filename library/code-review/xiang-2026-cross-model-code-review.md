+++
id = "xiang-2026-cross-model-code-review"
title = "Cross-Model LLM Code Review: Should you use Claude to review Codex or vice versa?"
source = "https://arxiv.org/html/2607.21656"
kind = "preprint"
date = "2026-07-22"
topics = ["verification", "orchestration", "cost-and-models"]
related = []
+++

# Cross-Model LLM Code Review: Should you use Claude to review Codex or vice versa?

## Scope and currency

Zuodong Xiang, Yike Zhang, YueMing Zhang and Hailu Xu, arXiv:2607.21656v1,
22 July 2026. This four-author preprint names a conference but does not
establish refereeing. Last checked: 2026-12-14. Changes to model versions,
prompts, CLI harnesses, reasoning effort, task distribution or pricing can
change the results. Topics: [verification](../../TOPICS.md#verification),
[orchestration](../../TOPICS.md#orchestration),
[cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Static review effects differed by writer and reviewer on LiveCodeBench

Xiang et al. report that “the useful pairing is asymmetric”
([abstract and §§3–4](https://arxiv.org/html/2607.21656)).
They compare six conditions over 116 complete-case medium and hard
LiveCodeBench tasks: Claude Opus 4.7 and Codex GPT-5.5 each solo, each
reviewing its own draft, and each reviewing the other model's draft. The
reviewer sees the problem and draft, returns the final Python program, and
cannot execute tests or see their results. An evaluator then runs hidden tests.

Codex drafts passed 83 of 116 tasks (71.6%); Claude review passed 104
(89.7%, adjusted p = .0010) and Codex self-review passed 98 (84.5%,
adjusted p = .0222). Claude drafts passed 106 (91.4%); Codex review passed
96 (82.8%, adjusted p = .0456) and Claude self-review passed 106 (91.4%,
adjusted p = 1.0000). The p-values are Benjamini–Hochberg-adjusted paired
McNemar tests against the respective solo writer. The direct comparison of
the two cross-model orderings was not significant after adjustment
(p = .1444), so the authors do not claim the orderings are separable as
standalone conditions.

The target is the combined writer, reviewer and harness, not review comments,
human acceptance or actual engineering outcomes. All turns used high
reasoning effort; incomplete turns could be retried up to four attempts.
The study evaluates one final artifact per condition and complete-case task;
total attempted tasks, accepted results outside the complete cases and human
effort are unknown. Hidden test passage is the acceptance criterion used by
the benchmark evaluator, not proof of integration or merge.

The controlled paired comparison and disclosed prompts help interpretation,
but this is a preprint with refereeing unverified and a selected complete-case sample. The
authors state that writer strength and role direction are not fully separable.
The paper links an artifact; its functionality and independent reproduction
are unknown. Single-file contest tasks provide partial, not direct, evidence
for repository-scale review.

### Review added cost and sometimes regressed passing drafts

The authors report “a review pass is not free”
([§§4.3–4.4, Tables 2 and 4](https://arxiv.org/html/2607.21656#S4)).
Claude review of Codex fixed 26 failing drafts and regressed five passing
drafts; Codex review of Claude fixed three and regressed 13. Average reported
API cost per task was $0.190 for Codex solo and $0.443 with Claude review,
versus $0.226 for Claude solo and $0.382 with Codex review. These are
point-in-time token-based estimates, not total human or organizational cost.
Across all six conditions on the 116 complete cases, the authors estimate
roughly $225 to reproduce the experiment; the cost of excluded or failed
attempts is not separately established here.

These results measure test-passing outcomes for the paired benchmark systems,
not human review quality. The selected cases and model pair limit transfer;
the paper's own analysis says its explanation of edit patterns is
interpretive, not a measured rewrite-frequency result. Independent
reproduction and artifact functionality are unknown.

### The authors frame the experiment as a first diagnostic

The authors describe the 116-task design as “a first diagnostic”
([§5.5](https://arxiv.org/html/2607.21656#S5.SS5)). They identify static
review without test execution, sensitivity to prompt wording, one model pair,
high reasoning effort and self-contained Python tasks as limits. The results
do not establish security, maintainability, integration or multi-file review
quality. Future models, prompts or tool access could change the outcome.
This is the authors' assessment of their experiment, not independent
replication; the released artifact's functionality is unknown.
