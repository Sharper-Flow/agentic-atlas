+++
id = "fan-2026-vibemembench"
title = "VibeMemBench: Evaluating Memory Systems for Coding Agents on Real Repository Coding Tasks"
source = "Fan, L., Shi, Y., Li, Y., Sun, C., Chen, X., Xu, X., Wei, H., Ni, S., Yang, M., Ye, J. VibeMemBench: Evaluating Memory Systems for Coding Agents on Real Repository Coding Tasks. arXiv:2609.23570, v1 2026-09-20. https://arxiv.org/abs/2609.23570"
kind = "preprint"
date = "2026-09-20"
topics = ["context"]
related = ["zhou-2026-tellonce", "kc-budathoki-2026-handoff-debt"]
+++

# VibeMemBench

## Scope and currency

- Source date: v1, 2026-09-20.
- Last checked: 2026-12-24, abstract page and HTML full text of v1, including
  appendices A to T.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue is stated on the arXiv record.
- Stale triggers: a later version, other memory systems or configurations,
  retrieval during the task, or solvers outside the five tested.
- Topics: [Context](../TOPICS.md#context).

## Evaluation setup

Shared by the claims below (sections 3 and 4, appendices B, E, F and J).

- Evaluation target: the combined system, MiniSWEAgent with one solver model,
  with and without injected experience from earlier tasks in the same
  repository. The outcome is whether the target's declared tests pass, not
  human acceptance or merge.
- Tasks: 111 targets from 90 SWE-rebench V2 repositories, with 3,634 earlier
  task trajectories as history. Python supplies 56 targets. Bug fixes are 33.
- Selection: a target was kept only if some candidate experience raised its
  pass rate over memory-off for a reference solver (deepseek-v4-flash, four
  seeds). Every target therefore has a prior experience that helped at least
  once. The set does not estimate how often such an experience exists.
- Two layers: **frozen verified experience**, a short four-field record
  injected unchanged into five other solvers; and
  **existing memory systems** (Mem0, SimpleMem, MemoryOS and A-MEM), which
  ingest the same history and inject their one top-ranked record before the
  task starts. The second layer ran on three solvers.
- Unequal information: the frozen records came from history screened against
  each target's reference patch, and the model that wrote them saw the
  target's problem statement. The memory systems stored the eligible history
  first and saw the target only as a retrieval query, so the first layer is
  not a level a deployed system is known to reach (sections 3.2 to 3.5).
- Comparison: memory-off under the same agent, prompt, tools and budget; four
  seeds per target, so 444 runs per solver and condition. A control injects
  one fixed passage unrelated to software on three solvers.
- Statistics: percentile bootstrap 95% intervals over the 111 targets.
- Not measured: tokens used by the memory systems themselves, dollar cost and
  elapsed time. No Claude or GPT solver was run.
- Interests: six of the ten authors are at Alibaba Group, whose Qwen model is
  one of the five solvers. The paper states no interest in a tested memory
  system.
- Source quality: limited. Matched conditions, executable outcomes, an
  irrelevant-text control and reported intervals are strengths. Limits:
  outcome-selected targets, memory systems configured by the benchmark's
  authors, one injected record per task and one agent.
- Artifacts and reproduction: the paper links code at
  github.com/AlibabaResearch/DAMO-ConvAI (directory `VibeMemBench`); not
  retrieved or run here. Independent reproduction: unknown.

## Evidence

### Four memory systems did not show a gain over no memory in twelve comparisons

- Author's claim, source and locator: "eleven of twelve solver and system
  pairings fail to exceed the matched memory-off baseline" (abstract; table 2).
- Evidence and conditions: the eleven changes ranged from −0.2 to −5.5
  percentage points. The exception, MemoryOS on glm-5, gained 2.0 points (95%
  CI −3.38 to +7.43). Only one of the twelve intervals excludes zero, and it
  is a loss: Mem0 on glm-5, −5.5 points (CI −10.59 to −0.45). See
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: partial. The systems retrieved once, before the task, and
  each injected a single record. The authors say this is "not online
  closed-loop memory".
- Limitations and unknowns: the count of eleven describes point estimates.
  Eleven intervals include zero, so the table establishes no gain and, except
  for one pairing, no loss either. Pooled over 5,328 runs, the twelve pairings
  resolved a net 127 fewer, or 2.4 points; the paper gives no interval for that
  total (section 4.2). It does not show that memory is useless.
- If a negative result: injecting more records did not repair it. For Mem0 on
  deepseek-v4-pro, one to five records all scored below memory-off, and all
  five intervals include zero (appendix O).
- Relations: extends
  [TellOnce's coding result](decision-governance/zhou-2026-tellonce.md#reusing-earlier-feedback-raised-first-delivery-quality-slightly-on-new-coding-tasks)
  — table 2 adds four other memory systems and a test-based outcome. That
  study found a small first-delivery gain from reused user feedback, with a
  different system, tasks and score, so the two do not contradict each other.

### Selected experience gave small gains whose intervals all include zero

- Author's claim, source and locator: the frozen verified experience raised
  resolution on four of five solvers by 1.1 to 4.5 points and left
  deepseek-v4-pro unchanged; agent steps fell on all five (table 1).
- Evidence and conditions: the largest gain was kimi-k2.7-code, 69.8% to
  74.3% (CI −0.23 to +9.46). The authors call the gains "directional evidence
  rather than effects separable from zero". Mean input tokens fell for four
  of five solvers. The irrelevant-text control scored 0.7 to 3.4 points below
  memory-off, with intervals that include zero.
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: a favourable case. The targets were chosen because the
  injected experience had helped another model, and each record was written
  with the target's problem statement in view.
- Limitations and unknowns: the control passage was not matched to the
  experience in length. The 43.2% to 78.6% rise in the reference setting is
  part of target selection, not a result (appendix E).
- Relations: none.

### Losing pairings were traced mostly to the form of the retrieved record

- Author's claim, source and locator: of 231 pairings that scored below
  memory-off on two solvers, a script assigned 160 (69.3%) to "form
  degradation", where relevant history was reached but the fix was dropped or
  buried, and 3 (1.3%) to ranking (table 4).
- Evidence and conditions: two model judges relabelled the pairings. They
  agreed with the script on the primary stage in 56.3% and 44.2% of cases
  (Cohen's kappa 0.32 and 0.24). The combined ranking and form share stayed
  between 61.9% and 81.4% for every rater (appendix H.1).
- Source quality and rationale: limited; the combined share is better
  supported than the split between ranking and form.
- Independent reproduction: unknown.
- Applicability: the four systems as configured, on losing pairings only.
- Limitations and unknowns: the labels locate a difference from a known useful
  record; they do not establish what caused each failure.
- Relations: none.

### Shortened records passed more often than the losing originals, whichever lines were removed

- Author's claim, source and locator: on 62 losing pairings, deleting lines
  flagged as instructions gained 0.60 resolved seeds of four per pairing;
  deleting as many random unflagged lines gained 0.48 (table 18). The authors
  conclude that the harm "operates through transcript volume rather than
  instruction semantics".
- Evidence and conditions: target-level permutation tests gave p < 0.0001 and
  p = 0.0006 against the original arm.
- Source quality and rationale: limited; see the limitation below.
- Independent reproduction: unknown.
- Applicability: long transcript records from MemoryOS and A-MEM.
- Limitations and unknowns: Atlas interpretation: the original arm reused the
  results that had selected these pairings as losses, while both edited arms
  were new runs. Some recovery would be expected from rerunning alone. The
  paper reports no rerun of the unedited records, so the size of the length
  effect is unknown. The authors do say that their planned test for an effect
  of instruction content failed, because random deletion also recovered passes.
- Relations: extends
  [Handoff Debt's comparison](kc-budathoki-2026-handoff-debt.md#raw-traces-solved-more-than-notes-in-the-main-aggregate-comparison)
  — appendix N; there, raw traces of the *same* interrupted task solved
  slightly more than notes. Here the transcripts came from *other* tasks.

### Gains fell on tasks the solver failed without memory and losses on tasks it already passed

- Author's claim, source and locator: across the 1,332 memory-system pairings
  the mean change ran from +0.66 seeds where memory-off passed none of four
  to −0.46 where it passed all four (table 14). The authors propose injecting
  only when the solver has room to improve (section 5).
- Evidence and conditions: the same record moved two solvers in opposite
  directions in 64 of the 118 pairs where both moved; in 61 of those the
  solver with fewer memory-off passes gained (table 3 and section 4.3).
- Source quality and rationale: limited; see the limitation below.
- Independent reproduction: unknown.
- Applicability: a deployed agent does not know its pass rate on a new task,
  so the proposed gate needs an estimate the paper does not supply.
- Limitations and unknowns: the authors note that a task with no memory-off
  passes can only gain and one with four can only lose. Atlas interpretation:
  the memory-off runs define both the groups and the baseline, so chance alone
  would produce gains in the lowest group and losses in the highest, and would
  favour the solver with fewer passes in the paired comparison. How much of
  the pattern this explains is unknown. The unrelated control passage
  shows the same signs, with 6 to 10 net seeds gained below the ceiling and 9
  to 22 lost at it (table 13). A rule using memory-off passes predicted the
  sign in 56.5% of changed pairings, against 52.4% for one using record
  content (appendix K).
- Relations: none.

## Findings

On 111 tasks chosen because a useful earlier experience existed, four memory
systems showed no reliable gain in passing tests over no memory, and one
pairing showed a loss. A short, preselected record written with the target
task in view did somewhat better, but its gains were not separable from zero.

## Hypotheses

- Whether stored experience helps depends on extracting a short, specific
  record more than on finding the right history. A comparison that reruns the
  unedited records alongside shortened ones, on tasks not selected for
  failure, would test this.
