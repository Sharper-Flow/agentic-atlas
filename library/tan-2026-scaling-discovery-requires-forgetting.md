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
- Conditions: table 1 compares a single agent, four parallel agents and a
  communicating team with forgetting. A communicating team without forgetting
  appears only before the team's first forget (section 4.1) and as the
  continue arm of the [same-state comparison](#from-the-same-plateaued-ahc014-state-forgetting-gained-more-than-continuing-at-lower-spend);
  communication uses candidate commits (section 3.2).
- Harness and model: the Pi agent harness with its default system prompt
  (appendix B; Pi version not reported) and DeepSeek V4.1 Flash (section 4).
- Tasks (table 4, appendix A): AHC014 (heuristic programming, C++; each score
  is the mean over 30 official test cases), a VLIW kernel optimization task,
  Frontier-CS Q171 and nanochat-autoresearch (model training).
- Runs: three replicates per configuration per task. Figure 1 shows the best
  replicate; table 1 reports best and mean ± s.d.; headline percentages use
  the means.
- Budget: $20 per replicate per configuration, except $40 for VLIW (table 4);
  table 1 describes the comparison as the same total token cost. Token counts
  and wall-clock time per configuration are not reported.
- Target and acceptance: the combined model and harness optimize automatic
  task scores; scores are not human acceptance. Accepted-result count,
  acceptance criteria, retries, human effort and total cost including all
  attempts are unknown.
- Source quality: methods and prompts are public (appendix B) and the design
  compares conditions at a matched budget. Limits: one model, one harness,
  four tasks, three replicates, fixed schedule and a preprint.
- Artifacts and reproduction: prompts are available; code and data availability,
  artifact functionality and independent reproduction are unknown.

## Evidence

### A communicating team with forgetting had the best mean and best-run scores on all four tasks

- Author's claim, source and locator: forgetting improves on parallel agents
  by up to 15% and on a single agent by up to 39% (abstract). Per task, using
  table 1 means, the forgetting team against parallel and single agents:
  AHC014 +14% and +39%; VLIW −10% and −23% cycles (lower is better);
  Frontier-CS Q171 +15% and +26%; nanochat 0.961 against 0.980 validation
  bits per byte for both, about −2% (lower is better). The team has the best
  mean and best run on all four tasks; averaged over tasks it improves on
  parallel agents by 10% and on a single agent by 22% (section 4.2, table 1).
  Separately, parallel agents beat the single agent on three tasks, with no
  gain on nanochat (section 4.1).
- Evidence and conditions: [evaluation setup](#evaluation-setup); scores are
  observed values over three replicates, without significance tests.
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  three replicates leave wide uncertainty on individual tasks.
- Independent reproduction: unknown.
- Applicability: optimization tasks with an automatic score. Software
  engineering tasks judged by tests, review or merge are not covered.
- Limitations and unknowns: table 1 has no matched full-budget communicating
  team without forgetting, so it cannot separate communication from forgetting;
  only the [same-state comparison](#from-the-same-plateaued-ahc014-state-forgetting-gained-more-than-continuing-at-lower-spend)
  isolates forgetting, on AHC014. Gains generally, but not always, shrink
  across resets: on Q171 the second forget gained more than the first
  (table 2). Parallel agents kept improving on Q171 (section 4.1). Cost per
  accepted result is unknown without acceptance counts and total cost.
- Relations: supports
  [fork-and-flush beat single runs and best-of-4 at a matched budget](cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)
  — a concurrent study by different authors, cited by Tan et al. (section 2),
  with a different harness, model and task set; both headline methods combine
  a reset with another mechanism (communication here, branch selection there),
  and Tan's reset also discards the workspace except the best candidate. Not a
  reproduction.

### Edits and reasoning shrink as an agent's history grows, and recover after a reset

- Author's claim, source and locator: in the AHC014 runs of table 1, pooled
  over three replicates per configuration and binned by dollar of spend, all
  three configurations began with edits of about 100 lines that shrank within
  the first few dollars, and reasoning tokens per proposal fell to a third or
  less. By the fourth dollar the single agent edited only a few lines. Before
  its first forget the team's edits fell from about 150 to 30 lines; after a
  forget they returned to about 50 lines and reasoning at least doubled
  (section 5, figure 5). The authors interpret this as anchoring on past
  attempts.
- A separate measurement uses the same-state runs behind figure 4 and table 3,
  not figure 5: over the first ten proposals per agent, median edits were 40
  lines after forgetting versus 6 under continuation, and median reasoning
  tokens 9.4k versus 2.9k; both increases appeared in all three fresh-team
  replicates (section 5). Edits and reasoning declined again within each fresh
  round.
- Evidence and conditions: trajectory measurements within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: the measurements are direct; the anchoring
  explanation is the authors' interpretation, not a tested mechanism.
- Independent reproduction: unknown.
- Applicability: AHC014 optimization trajectories under the stated model and
  harness; generalization to human-reviewed engineering work is unknown.
- Limitations and unknowns: smaller edits could also reflect convergence on a
  good solution; the paper does not separate the two.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures the narrowing of edits that the hypothesis describes, on one
  task. Supports
  [runs settle into idea basins that a flush can escape](cai-2026-fork-and-flush.md#runs-settle-into-idea-basins-that-a-flush-can-escape)
  — a different measure (edit size and reasoning tokens rather than embedding
  displacement) on a different task, both showing narrowing under a continued
  context and broader change after a fresh one.

### From the same plateaued AHC014 state, forgetting gained more than continuing at lower spend

- Author's claim, source and locator: from one plateaued AHC014 state per
  configuration, each arm ran 30 more proposals per agent. Mean gains over the
  starting best, with spend per replicate (section 4.3, table 3):
  - single agent: +1.6% continuing at $6.66; +4.5% after forgetting at $3.44;
  - four parallel agents: +1.9% at $27.51; +7.0% at $13.97;
  - team of four: +1.4% at $24.67; +9.2% ± 6.9% at $15.32.
- Evidence and conditions: a same-state comparison within the
  [evaluation setup](#evaluation-setup), three replicates per arm. Proposal
  count, not spend, is fixed; forgetting spent less because turns carried
  shorter contexts (figure 4).
- Source quality and rationale: the strongest design in the paper for
  isolating forgetting, because the starting state and proposal count are held
  fixed; limited to one task, one starting state per configuration and three
  replicates.
- Independent reproduction: unknown.
- Applicability: AHC014; generalization to other tasks is untested here.
- Limitations and unknowns: high variance (team s.d. 6.9 points); whether the
  gap holds with more replicates or starting states is unknown. The reset was
  applied at a chosen plateau, so the result does not establish when to reset.
- Relations: supports
  [flush only and fork only each raised the 11-task normalized average, but not on every task](cai-2026-fork-and-flush.md#flush-only-and-fork-only-each-raised-the-11-task-normalized-average-but-not-on-every-task)
  — both test a reset without the headline's other mechanism; Tan's reset
  discards the workspace except the best candidate and fixes proposal count on
  one task, while Cai's flush keeps the workspace and compares normalized
  scores at a credit budget on 11 tasks.

## Findings

On four optimization tasks with one model, a communicating team with periodic
resets that keep only the best candidate had the best mean and best run against
single and parallel agents on all four tasks. That comparison confounds
communication with forgetting. Holding the AHC014 starting state and proposal
count fixed, forgetting gained more than continuing at lower spend; AHC014
trajectories show edits narrowing as history grows.

## Hypotheses

Resets help because accumulated history anchors the agent. Equal-budget
comparisons on more tasks and models, and on tasks with human acceptance,
would test this; no gain from resets there would weaken it.
