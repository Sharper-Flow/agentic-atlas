+++
id = "tan-2026-scaling-discovery-requires-forgetting"
title = "Scaling Discovery Requires Forgetting"
source = "Tan, S., Zhou, B., Agrawal, L. A., Zhang, J., Chen, Y., Mang, Q., Lee, D., Jacob, D., Sen, K., Dimakis, A., Zaharia, M. Scaling Discovery Requires Forgetting. arXiv:2610.20563, 2026. https://arxiv.org/abs/2610.20563"
kind = "preprint"
date = "2026-10-14"
topics = ["context", "state-concurrency-and-recovery", "orchestration", "cost-and-models"]
related = ["cai-2026-fork-and-flush", "breunig-2026-state-of-context-engineering"]
+++

# Scaling Discovery Requires Forgetting

## Scope and currency

- Source date: submitted 2026-10-14.
- Last checked: 2026-12-15, abstract and HTML full text including appendices
  A and B.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: other models or harnesses; adaptive forgetting triggers,
  which the authors leave as future work (section 6).
- Topics: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the combined model-and-harness system: whether a team that
  restarts from its best candidate with an empty context reaches a higher
  automatic task score than a single agent or independent parallel agents.
- Method (section 3.1, figure 2): at the end of each round the agent discards
  its session and search state (candidate commits, scores and feedback),
  keeping only the best candidate and its score; a new agent starts with an
  empty context and the first-round instructions. Forgetting runs on a fixed
  schedule: three resets, four rounds (section 4).
- Main arms (table 1): a single agent, four independent parallel agents, and a
  four-agent team with forgetting. The team communicates only through
  candidate commits (section 3.2). Table 1 has no full-budget communicating
  team without forgetting, so the headline comparison does not isolate the
  reset from communication. The only continuing-team result is the
  30-proposal extension in table 3.
- Harness and model: the Pi agent harness, version unknown, with DeepSeek
  V4.1 Flash (section 4).
- Tasks (table 4, appendix A): AHC014 (heuristic programming, C++; each score
  is the mean over 30 official test cases), a VLIW kernel optimization task
  (cycles, lower is better), Frontier-CS Q171 and nanochat-autoresearch
  (validation bits per byte, lower is better).
- Runs: three replicates per configuration per task. Figure 1 shows the best
  replicate; table 1 reports best and mean ± s.d. Differences are observed
  scores over three replicates, not tests of significance.
- Run budget: the same total budget per configuration in the main comparison,
  $20 per replicate except $40 for VLIW (table 4; table 1 says "same total
  token cost"). Token counts and wall-clock time per configuration are not
  reported.
- Total effort: development runs, retries, discarded or repeated runs, human
  effort, accepted-result counts, total study cost and cost per accepted result
  are not reported; unknown.
- Acceptance: each task's automatic score. No human review.
- Source quality: limited. Methods and prompts are public (appendix B) and the
  main comparison holds the dollar budget fixed. Limits: one model, one
  harness, four tasks, three replicates and a fixed schedule. Peer-review
  status is unknown.
- Artifacts and reproduction: no code release stated; artifact availability and
  functionality and independent reproduction are unknown.

## Evidence

### A team with forgetting had the best mean on all four tasks; the comparison bundles communication with resets

- Author's claim, source and locator: "The team with forgetting achieves the
  best result on every task" (section 4.2); in table 1 it has the best mean
  and best run on all four tasks. Table 1 means, team with forgetting against
  four parallel agents and against a single agent: AHC014 1,103 against 964
  and 795 (×10³; +14% and +39%); VLIW 1,097 against 1,220 and 1,426 cycles
  (−10% and −23%); Frontier-CS Q171 80.8 against 70.2 and 64.0 (+15% and
  +26%); nanochat 0.961 against 0.980 and 0.980 bits per byte (−2% against
  both). Separately, parallel agents beat a single agent on three of four
  tasks, with no gain on nanochat (section 4.1).
- Evidence and conditions: the main arms in the
  [evaluation setup](#evaluation-setup), at a matched dollar budget.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup). Three replicates leave wide
  uncertainty on individual tasks.
- Independent reproduction: unknown.
- Applicability: optimization tasks with an automatic score. Software
  engineering tasks judged by tests, review or merge are not covered.
- Limitations and unknowns: the winning arm both communicates and forgets, so
  this result does not show what resetting alone contributes; for that, see
  [the same-state comparison](#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend).
  Gains generally shrink with each reset but not always: on Q171 the second
  gain (+4.7%) exceeded the first (+3.6%) (table 2). Parallel agents kept
  improving on Frontier-CS (section 4.1). Accepted-result counts and cost per
  accepted result are unknown.
- Relations: supports
  [fork-and-flush beat single runs and best-of-4 at a matched budget](cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)
  — an independent run with a different harness, model and combined method
  (forking and selection rather than communication), pointing the same way;
  neither isolates the reset, and this is not a reproduction.

### From the same plateaued state, forgetting gained more per proposal than continuing, at lower spend

- Author's claim, source and locator: on AHC014 only, from the same plateaued
  state, each agent made 30 more proposals, either continuing or after
  forgetting (section 4.3, table 3). Mean gain over the starting best, with
  spend per replicate: single agent +1.6 ± 0.2% continuing ($6.66) against
  +4.5 ± 2.1% forgetting ($3.44); four parallel agents +1.9 ± 1.5% ($27.51)
  against +7.0 ± 3.3% ($13.97); team of four +1.4 ± 1.3% ($24.67) against
  +9.2 ± 6.9% ($15.32). Three replicates each.
- Evidence and conditions: AHC014 only, with the harness and model in the
  [evaluation setup](#evaluation-setup). This test holds the starting state and
  proposal count fixed, not the dollar budget. Forgetting discards search state
  as well as session context and spent less in every arm.
- Source quality and rationale: limited, but the most direct test of resetting
  in the paper, because the starting state is fixed and the team arm compares
  communication with and without forgetting. One task, three replicates, high
  variance.
- Independent reproduction: unknown.
- Applicability: AHC014; other tasks are untested here.
- Limitations and unknowns: matched on proposals, not spend; whether the gap
  holds with more replicates or tasks is unknown. Lower spend per proposal
  after a reset is an observation on this task, not a general cost result.
- Relations: none.

### Edits and reasoning shrank as a single agent's history grew, and were larger after forgetting

- Author's claim, source and locator: two measurements in section 5. First,
  in the pooled AHC014 runs over three replicates binned by spend (figure 5),
  "By the fourth dollar, the single agent only edits a few lines." Second, in
  the same-state AHC014 runs of figure 4, median edits over the first ten
  proposals per agent were 40 lines after forgetting against 6 when
  continuing, and median reasoning tokens 9.4k against 2.9k. The authors
  interpret both as anchoring on past attempts.
- Evidence and conditions: trajectory measurements from the runs named above,
  within the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; the measurements are direct, the
  anchoring explanation is the authors' interpretation, not a tested
  mechanism.
- Independent reproduction: unknown.
- Applicability: AHC014.
- Limitations and unknowns: smaller edits could also reflect convergence on a
  good solution; the paper does not separate the two.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures the narrowing of edits that the hypothesis describes, on one task.

## Findings

On four optimization tasks with one model, a communicating team that
periodically restarts from its best candidate had the best mean score on all
four at a matched dollar budget, but that comparison bundles communication
with resets. The direct test of resetting is narrower: on AHC014, from the
same plateaued state, forgetting gained more per proposal than continuing in
every arm, at lower spend. Edits narrowed as a single agent's history grew.

## Hypotheses

Resets help because accumulated history anchors the agent. A matched-budget
comparison of a communicating team with and without forgetting, on more tasks
and models and on tasks with human acceptance, would test this; no gain from
forgetting there would weaken it. Convergence on a good solution is the
competing explanation for smaller edits.
