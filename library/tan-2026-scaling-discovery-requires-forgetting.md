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

Shared by every claim below.

- Method (section 3.1, figure 2): at the end of each round the agent discards
  its session and search state (candidate commits, scores and feedback),
  keeping only the best candidate and its score; a new agent starts with an
  empty context and the first-round instructions. Forgetting runs on a fixed
  schedule: three resets, four rounds (section 4).
- Conditions: a single agent, parallel agents, a communicating team, and the
  team with forgetting. Team agents communicate only through candidate commits
  (section 3.2).
- Harness and model: the Pi agent harness with DeepSeek V4.1 Flash (section 4).
- Tasks (table 4, appendix A): AHC014 (heuristic programming, C++; each score
  is the mean over 30 official test cases), a VLIW kernel optimization task,
  Frontier-CS Q171 and nanochat-autoresearch (model training).
- Runs: three replicates per configuration per task. Figure 1 shows the best
  replicate; table 1 reports best and mean ± s.d.; headline percentages use
  the means.
- Budget: the same total budget per configuration, set in dollars per
  replicate (table 4; table 1 says "same total token cost"). Token counts and
  wall-clock time per configuration are not reported.
- Acceptance: each task's automatic score. No human review.
- Source quality: methods and prompts are public (appendix B) and the design
  compares conditions at a matched budget. Limits: one model, one harness,
  four tasks, three replicates, fixed schedule, no code release stated, and
  not yet peer-reviewed.
- Artifacts and reproduction: no code release stated; independent
  reproduction unknown.

## Evidence

### Forgetting teams beat parallel agents on three of four tasks at a matched budget

- Author's claim, source and locator: forgetting improves on parallel agents
  by up to 15% and on a single agent by up to 39% (abstract). Per task, using
  table 1 means, the forgetting team against parallel and single agents:
  AHC014 +14% and +39%; VLIW −10% and −23% cycles (lower is better);
  Frontier-CS Q171 +15% and +26%; nanochat −2% bits per byte against both, a
  small gain. The average gain over parallel agents is 10% (section 4.2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  three replicates leave wide uncertainty on individual tasks.
- Independent reproduction: unknown.
- Applicability: optimization tasks with an automatic score. Software
  engineering tasks judged by tests, review or merge are not covered.
- Limitations and unknowns: gains shrink with each reset (table 2); parallel
  agents kept improving on Frontier-CS (section 4.1). Cost per accepted result
  does not apply, since no result is accepted or rejected.
- Relations: supports
  [fork-and-flush beat single and best-of-4 runs at a matched budget](cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)
  — an independent run with a different harness, model and reset design
  (restart from the best candidate rather than forking), pointing the same
  way; not a reproduction.

### Edits and reasoning shrink as an agent's history grows, and recover after a reset

- Author's claim, source and locator: pooled over replicates and binned by
  spend, edit size fell from about 100 lines to a few lines by the fourth
  dollar, and reasoning tokens per proposal fell to about a third. After
  forgetting, median edits over the first ten proposals were 40 lines against
  6 under continuation, and reasoning tokens 9.4k against 2.9k (section 5,
  figure 5). The authors interpret this as anchoring on past attempts.
- Evidence and conditions: trajectory measurements from the runs in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: the measurements are direct; the anchoring
  explanation is the authors' interpretation, not a tested mechanism.
- Independent reproduction: unknown.
- Applicability: as for the main result.
- Limitations and unknowns: smaller edits could also reflect convergence on a
  good solution; the paper does not separate the two.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures the narrowing of edits that the hypothesis describes, on these
  tasks.

### From the same plateaued state, forgetting gained more than continuing

- Author's claim, source and locator: on AHC014 only, from the same plateaued
  state, 30 more proposals per agent gained 1.4–1.9% when continuing and
  4.5–9.2% after forgetting, with high variance (team 9.2 ± 6.9%, n = 3), at
  about half the spend for the single agent and about 60% for the team
  (section 4.3, table 3).
- Evidence and conditions: a controlled same-state comparison within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: the strongest design in the paper, because the
  starting state is held fixed; limited to one task and three replicates.
- Independent reproduction: unknown.
- Applicability: AHC014; generalization to other tasks is untested here.
- Limitations and unknowns: three replicates with high variance; whether
  the gap holds with more replicates is unknown.
- Relations: none.

## Findings

On four optimization tasks with one model, periodic resets that keep only the
best candidate beat continuing and parallel agents at a matched budget on
three tasks, and edits narrow as history grows.

## Hypotheses

Resets help because accumulated history anchors the agent. Equal-budget
comparisons on more tasks and models, and on tasks with human acceptance,
would test this; no gain from resets there would weaken it.
