+++
id = "weinberger-2026-token-reduction-not-cost-reduction"
title = "Token Reduction Is Not Cost Reduction: An Empirical Study of End-to-End Efficiency in API-Based Coding Agents"
source = "Weinberger, S., Hozez, A. Token Reduction Is Not Cost Reduction: An Empirical Study of End-to-End Efficiency in API-Based Coding Agents. arXiv:2607.12161, v5 2026-08-12. https://arxiv.org/abs/2607.12161"
kind = "preprint"
date = "2026-07-13"
topics = ["cost-and-models", "context"]
related = ["anthropic-api-rate-limits"]
+++

# Token Reduction Is Not Cost Reduction

## Scope and currency

- Source date: v1 2026-07-13; this record uses v5, revised 2026-08-12.
- Last checked: 2026-12-15, abstract page and HTML full text, including the
  limitations, disclosure, artifact statement and appendices A to D.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue or comment on the arXiv record.
- Stale triggers: provider price or cache-rule changes (the dollar results
  embed July 2026 prices), other harnesses, or the interactive-session
  measurement the authors call a priority.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Context](../TOPICS.md#context).

## Evaluation setup

Shared by the claims below (sections 5 to 9 and 14).

- Evaluation target: the combined system, Claude Code 2.1.201 with and
  without a context-reduction layer, on fixed tasks; dollars are the
  provider-billed `total_cost_usd` for each run.
- Arms: baseline; RTK v0.44.1, a hook that compresses shell-command output;
  RTK-ML, the authors' build adding nine flag-gated retrieval and routing
  stages on top of RTK; and Headroom v0.27.0, a proxy at the API boundary.
- Tasks: 103 analyzed tasks in 23 families over six pinned open-source
  repositories and one synthetic monorepo, judged by deterministic scripts;
  the mix is weighted toward retrieval, navigation and debugging.
- Models: Claude Haiku 4.5, Sonnet 5 and Opus 4.8 at several effort levels;
  Opus cells are thin (8 to 30 paired tasks).
- Design: all four arms of a block run the same task in random order from
  identical working copies; 712 runs per arm and 2,848 analyzed runs. Design,
  tasks, judges and analysis were frozen in hash-pinned manifests before
  execution, with a frozen 27-task holdout, but not publicly preregistered.
- Statistics: paired per-task differences with task-clustered bootstrap 95%
  intervals. Repeated runs are correlated, so the authors estimate an
  effective sample of about 38 to 45 tasks per arm.
- Not measured: thinking tokens separately, code quality beyond judges,
  human review effort; 8.7% of the bill is unattributed to a token class.
- Source quality: limited. Paired, randomized, billed measurement with
  intervals, a holdout and released analysis data are strengths. Limits:
  one harness and provider at one date, baseline success of 96% to 98% that
  cannot detect small quality losses, cache carryover between arms that
  could not be ruled out (all runs within the five-minute cache lifetime),
  and arms built and configured by the authors. Both authors are at
  PointFive, a company; the paper states they are not Headroom's developers
  and does not say what PointFive sells.
- Artifacts and reproduction: harness, judges, manifests, run-level data and
  analysis scripts released under CC BY 4.0
  (github.com/PointFiveLabs/ai-efficiency-benchmark, tag v1.0.0; not run);
  raw transcripts withheld. Independent reproduction: unknown.

## Evidence

### Prompt-cache writes and reads were about 80% of the billed cost

- Author's claim, source and locator: across 2,848 runs, cache creation was
  44.3% of the bill, cache reads 35.4%, generated output 10.4%, uncached
  input 1.3%, and 8.7% was unattributed; the mean run carried about 117k
  cache-read and 12k cache-creation tokens against about 715 output tokens
  (section 6.2, table 7). Failed runs shifted spend toward cache reads and
  output (appendix A.3).
- Evidence and conditions: [evaluation setup](#evaluation-setup);
  run-level bootstrap intervals, descriptive only.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup). The shares are measured on billed
  runs, not estimated from prices.
- Independent reproduction: unknown.
- Applicability: single-prompt benchmark runs dominated by the harness's
  own prefix. In 41 interactive sessions the authors reconstructed a
  different mix, with the user-reachable part rising from about 6% to about
  30% of modelled cost; that setting has no billed outcome data (section 14).
- Limitations and unknowns: one provider's prices and cache rules.
- Relations: none.

### The most aggressive compression cut tool output 38% and raised billed cost 6.8%

- Author's claim, source and locator: RTK-ML reduced estimated delivered
  tool-output tokens from 5.62M to 3.46M (−38.4%) yet raised paired billed
  cost by 6.8% (95% CI +2.8% to +11.3%; +9.1% on the holdout). RTK changed
  cost by −2.7% (CI −5.6% to −0.1%), not confirmed on the holdout (−2.3%,
  CI −7.4% to +2.1%). Headroom raised it 48.4% (CI +42.3% to +55.0%). No
  success difference was detected (sections 7.1 and 7.2, tables 8 and 9).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
  Delivered-token counts use a local tokenizer, so they are estimates.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: per task, tool-output reduction was a weak predictor of
  cost change (Pearson r = 0.154, CI −0.051 to +0.356, on 100 Haiku tasks).
  The authors attribute the gap to trajectory changes, such as added
  diagnosis, testing and re-retrieval turns, which their phase analysis is
  consistent with but does not prove (sections 7.2 and 10).
- Limitations and unknowns: 87 of 100 tasks saw under 0.1% reduction, and
  the observed reduction depends on what the agent chose to run, so it is
  not an assigned dose.
- Relations: none.

### The same proxy raised cost on Claude Code and lowered it on Codex

- Author's claim, source and locator: on the Codex CLI with gpt-5.6-luna, 40
  new paired tasks ran with and without Headroom; both passed 39 of 40, and
  Headroom's cost reconstructed from token counts at list prices was 12.49%
  lower, cheaper on 35 of 40 tasks, while wall time rose 238.5%. Headroom
  reported zero compressed tokens in both harnesses (section 9).
- Evidence and conditions: costs reconstructed from tokens, not billed; the
  numbers are transcribed from a separate campaign whose artifacts are not
  in the release.
- Source quality and rationale: limited; a smaller, separate campaign.
- Independent reproduction: unknown.
- Applicability: the authors conclude that effects belong to the
  combination of layer, harness, model and workload, not to the layer.
- Limitations and unknowns: the saving is associated with the proxy, not
  shown to come from compression.
- Relations: none.

### Compression broke byte-exact edit anchors in a single-shot study

- Author's claim, source and locator: in a separate single-shot
  SEARCH/REPLACE harness on 40 SWE-bench-derived Go tasks with Claude
  Sonnet 4.6, compression cut cost 59% but patches applied in 15 of 40 runs
  against 27 of 40; resolved tasks were 1 against 2 (section 7.4). An early
  campaign before a guard was added lost 4 tasks to compressed output that
  another program parsed (section 11).
- Evidence and conditions: one model, one shot, small counts; no test is
  reported for the 1 against 2 resolved tasks. In a related grounded study on
  29 rows, three tasks were solved only without compression and none only
  with it (exact paired p = 0.25; section 7.4, table 12).
- Source quality and rationale: limited; a mechanism demonstration.
- Independent reproduction: unknown.
- Applicability: edit formats that need verbatim text, and shell output
  consumed by other programs.
- Limitations and unknowns: does not isolate effects on reasoning.
- Relations: none.

## Findings

In paired, billed Claude Code runs, cache writes and reads made up about 80%
of the cost, so removing tool output changed little of what was paid, and the
most aggressive compression raised cost by 6.8% while removing 38% of tool
output. One proxy raised cost by 48% on Claude Code and lowered estimated
cost on Codex. The authors recommend judging efficiency by billed cost
divided by successful runs, keeping failed runs in the numerator.
