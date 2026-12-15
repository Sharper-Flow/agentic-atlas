+++
id = "cai-2026-fork-and-flush"
title = "Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents"
source = "Cai, Z., Ziakas, C., Kontonis, V., Pearce, T., Sen, S., Krishnamurthy, A., Garg, S., Papailiopoulos, D. Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents. arXiv:2610.07447, 2026. https://arxiv.org/abs/2610.07447"
kind = "preprint"
date = "2026-10-05"
topics = ["context", "state-concurrency-and-recovery", "orchestration", "cost-and-models"]
related = ["tan-2026-scaling-discovery-requires-forgetting", "breunig-2026-state-of-context-engineering"]
+++

# Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents

## Scope and currency

- Source date: submitted 2026-10-05.
- Last checked: 2026-12-15, abstract and HTML full text including appendices
  A, B, D and E. No code or data release statement was found.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: other harnesses or models; a working adaptive trigger.
- Topics: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the combined model-and-harness system: whether periodically
  forking an agent into branches with fresh chat contexts, then continuing from
  the best branch, reaches a higher graded score than single runs or best-of-4
  at the same credit budget.
- Method (abstract; section 4): branches keep the accumulated workspace but
  start with an empty chat context; each runs for a fixed horizon and the
  highest-scoring one continues. The main schedule is fixed: an initial round
  of four from empty workspaces, then fork-and-flush rounds at 33% and 66% of
  the budget, each branch getting about 6% of the total (section 4;
  appendix D). Appendix G also describes some kernel and tinyCIFAR runs with
  one round at 50%. Two of four branches receive a diversity prompt
  (appendix I).
- Baselines: single runs, and best-of-4 runs splitting the budget four ways.
  An ablation adds flush only (one branch, context cleared at each forced
  round) and fork only (four branches that keep the trunk's context)
  (section 5.3, appendix A). Agents also periodically compact conversational
  history, including in the baselines (section 7).
- Harness and models: GitHub Copilot CLI v1.0.73 with the same tools, base prompt
  and task workspace in every arm; GPT-5.6-terra (high reasoning) for 11 tasks and
  GPT-5.5 (extra-high) for kernel and tinyCIFAR (sections 2 and 5.1).
- Tasks: 13 — nine from Frontier-CS, two from EdgeBench, a VLIW kernel task
  and a custom tinyCIFAR task (section 2; appendix B, table 4).
- Runs: 8 single-run baselines per task; 5 fork-and-flush runs per task (4 on
  tinyCIFAR) (section 5.1; appendix B). Table 1 reports max, mean and s.d.,
  but its caption says "across 5 independent runs (4 for tinyCIFAR)" for every
  arm, so the single-run sample behind Table 1 is unresolved.
- Run budget: matched in GitHub Copilot CLI credits per run, 6,000 to 100,000
  per task, including 10,000 for Borden-inv in the main study, about 100
  credits to US$1 (sections 2 and 5.1; table 4). The ablation runs Borden-inv
  at 6,000 (appendix A, table 3). A credit meters
  model tokens, not time. Table 4 reports, for single-run baselines only, the
  median working hours to reach the budget, excluding pauses (5 to 107 hours);
  these times do not establish a cross-arm time comparison.
- Total effort: development runs exist (appendix D, table 5) but their total
  cost is not reported; retries, discarded runs, human effort, accepted-result
  counts and cost per accepted result are unknown.
- Acceptance: each task's deterministic grader; the result is the best score
  over all lineages (section 2). No human review.
- Source quality: limited. Methods are described publicly and the comparison
  holds the credit budget fixed across 13 tasks. The authors are at
  Microsoft Research, with academic co-authors, and every arm uses the same
  Microsoft-owned Copilot CLI; the paper states no product claim, but the
  affiliation is noted. Limits: one harness, a fixed schedule, few runs per
  task. Peer-review status is unknown.
- Artifacts and reproduction: no code or data release found; artifact
  functionality and independent reproduction are unknown.

## Evidence

### Fork-and-flush beat single runs and best-of-4 at a matched budget

- Author's claim, source and locator: on the min–max normalized mean,
  fork-and-flush scored 0.78 against 0.47 for single runs and 0.54 for
  best-of-4, relative gains of 66% and 44%; it had the highest mean on 12 of
  13 tasks (section 5.2, table 1). The exception is LWE-rec, where single runs
  averaged 155.3 against 144.6 for fork-and-flush (table 1); in the ablation it
  also trailed flush only (148.4) and fork only (147.0) there (appendix A,
  table 3).
- Evidence and conditions: the main comparison in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: research and optimization tasks with an automatic grader;
  not software engineering judged by review or merge.
- Limitations and unknowns: the method combines forking, clearing context and
  selecting the best branch, so this result does not isolate the reset; see
  [the flush-only comparison](#clearing-context-alone-beat-single-runs-on-average-but-not-on-every-task).
  Normalization hides each task's own scale. The authors note few tasks and
  branches that do not coordinate (conclusion).
- Relations: none.

### Clearing context alone beat single runs on average, but not on every task

- Author's claim, source and locator: on 11 tasks, excluding the two longest,
  the min–max normalized mean was 0.45 for single runs, 0.55 for flush only,
  0.57 for fork only and 0.71 for fork-and-flush; "forking provides a
  slightly larger improvement than flushing" (section 5.3, table 2). Per task,
  flush only scored below single runs on five of 11 (polyomino 85.91 against
  88.56, AHC014 23.04 against 23.71, p171 79.73 against 84.26, sphere-pack
  43.74 against 43.87, LWE-rec 148.4 against 155.3) and above on six, most
  clearly p150 (160.80 against 123.47) and order-add (40.73 against 24.60)
  (appendix A, table 3).
- Evidence and conditions: the ablation arms in the
  [evaluation setup](#evaluation-setup), at the matched credit budget (6,000
  on Borden-inv rather than the main study's 10,000), five
  draws for each intervention except four flush-only draws on LLM-SQL; six to
  eight single-run baselines per task (appendix A, table 3).
- Source quality and rationale: limited; the most direct test of clearing
  context in the paper, but with few draws per cell and task-specific scales.
- Independent reproduction: unknown.
- Applicability: 11 automatically graded research and optimization tasks;
  software engineering judged by review or merge is not covered.
- Limitations and unknowns: the average gain hides task-level losses; the
  normalized average depends on which methods are normalized together.
- Relations: qualifies
  [fork-and-flush beat single runs and best-of-4](#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)
  — most of the combined method's gain is not attributable to clearing
  context alone.

### Fixed schedules beat single runs in development runs; a plateau trigger often never fired

- Author's claim, source and locator: across five tasks, 15 of 25
  plateau-triggered development runs exhausted their budget before the stall
  criteria were met. In table 5, one forced round at 50% and two at 33% and
  66% both beat the single-run mean on all six tested tasks, the two-round
  schedule best on four and the one-round on two; the plateau trigger did
  worse than single runs on AHC014 and p171 "primarily because it never
  fired" (appendix D, table 5).
- Evidence and conditions: development runs with four branches, one to 11
  runs per cell, before the main study (table 5).
- Source quality and rationale: limited; small, unsystematic samples, as the
  authors say ("we did not systematically sweep all schedule parameters").
- Independent reproduction: unknown.
- Applicability: six automatically graded research and optimization tasks in
  development runs; not a schedule test for reviewed software engineering.
- Limitations and unknowns: evidence about these schedules on these tasks,
  not a rule for when to reset; no schedule was tuned for software
  engineering work.
- Relations: none.

### After a flush, the winning branch jumped to a different idea basin on one task

- Author's claim, source and locator: using an LLM judge of artifact
  similarity embedded with t-STE (85% held-out agreement against 50% chance),
  the authors find runs settle into "idea basins" (sections 3 and 6.1;
  appendix F). Distances are displacement between consecutive submissions,
  in multiples of the median single-run step. On polyomino, after the first
  quarter of the credit budget, no single run moved more than 4.4 units,
  while the winning branch moved 43 units in its first submission after the
  flush. Refit with SOE, the same jump is 10 units against a single-run
  maximum of 4.1 (section 6.1; appendix E, figure 6).
- Evidence and conditions: one polyomino trajectory compared with that task's
  single-run baselines, using a similarity measure built for the paper.
- Source quality and rationale: limited; the measure is validated against
  held-out judgments, but the step analysis covers one trajectory.
- Independent reproduction: unknown.
- Applicability: polyomino only.
- Limitations and unknowns: the size of the jump depends on the embedding
  (43 against 10 times the median step); that it exceeds twice any single-run
  step holds under both. The paper does not claim that edits shrink over time.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures one run leaving its basin after a fresh context.

## Findings

Forking with fresh chat contexts while keeping the workspace beat single and
best-of-4 runs at a matched credit budget on 12 of 13 graded tasks; it lost on
LWE-rec. Clearing context alone raised the 11-task average (0.55 against
0.45) but lost on five of those tasks. Fixed schedules beat single runs in
small development runs, and a plateau trigger often never fired; this is
evidence about these schedules, not a general rule for when to reset.
