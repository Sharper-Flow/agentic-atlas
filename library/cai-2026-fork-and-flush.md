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
- Last checked: 2026-12-15, arXiv v1 full text and appendices.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: other harnesses, models or schedules.
- Topics: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by every claim below.

- Method (abstract; sections 4 and 5.1): the agent is periodically forked into
  parallel branches that keep the accumulated workspace but start with a fresh
  chat context; each branch runs for a fixed horizon and the highest-scoring
  one continues. Main schedule: an opening round of four branches from empty
  workspaces, then four flushed branches at 33% and 66% of the budget, each
  branch receiving about 6% of the budget. Some kernel and tinyCIFAR runs
  instead used one round at 50% (appendix G). Plateau triggers appear only in
  development runs (see
  [schedule experiments](#in-development-runs-plateau-triggers-often-never-fired-and-neither-fixed-schedule-dominated)).
- Branch directive (appendix I): in each round two of the four branches get an
  instruction to pick a different approach; the others get none. A directed
  branch won 81 of 178 mid-run rounds (46%, p = 0.26 against 50%).
- Baselines: single runs and best-of-4 runs splitting the budget four ways.
  All agents, including single runs, periodically compact their chat histories
  (section 7).
- Harness and models: GitHub Copilot CLI v1.0.73 with the same tools, prompt
  and workspace in every condition; the models are named GPT-5.6-terra (high
  reasoning) for 11 tasks and GPT-5.5 (extra-high) for two (sections 2
  and 5.1).
- Tasks: 13 — nine from Frontier-CS, two from EdgeBench, a VLIW kernel task
  and a custom tinyCIFAR task (section 2; appendix B, table 4).
- Runs: 8 single runs per task and 5 fork-and-flush runs (4 for tinyCIFAR)
  (appendix B); table 3 counts seven single runs on AHC014, p171 and LWE-rec
  and six on p150, and the table 1 caption says five runs. Table 1 reports
  max, mean and s.d.
- Budget: 6,000–100,000 credits per run, set per task where single runs
  plateau (table 4). Credits are a fixed function of model input and output
  tokens, 100 credits about US$1 (section 2). Solvers and training jobs the
  agent runs consume no credits, so non-model compute is outside the matched
  budget. Table 4 hours are the median active time of single-run baselines
  only, excluding pauses between resumed legs; no time is reported for other
  conditions.
- Target and acceptance: the combined model and harness optimize deterministic
  grader scores, taking the best across lineages (section 2). Scores do not
  establish human acceptance; acceptance criteria, accepted-result count,
  retries, human effort and total cost including all attempts are unknown.
- Source quality: methods are public and credit budgets matched across 13
  tasks. The work was done during internships at Microsoft Research; limits
  include one harness, small samples, fixed schedules and a preprint.
- Artifacts and reproduction: prompts are available in appendix I; code and
  data availability, artifact functionality and independent reproduction are
  unknown.

## Evidence

### Fork-and-flush beat single runs and best-of-4 at a matched budget

- Author's claim, source and locator: on the min–max normalized mean,
  fork-and-flush scored 0.78 against 0.47 for single runs and 0.54 for
  best-of-4, gains of 66% and 44%; it had the highest mean on 12 of 13 tasks
  (section 5.2, table 1). The exception is LWE-rec: fork-and-flush mean 144.6
  versus single-run 155.3. Normalization combines task-specific scales.
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: research and optimization tasks with an automatic grader;
  not software engineering judged by review or merge.
- Limitations and unknowns: the headline combines forking, flushing and branch
  selection, so it does not isolate clearing context; see the
  [ablation](#flush-only-and-fork-only-each-raised-the-11-task-normalized-average-but-not-on-every-task).
  The authors note few tasks, given long horizons, and branches that do not
  coordinate (conclusion). Normalization hides each task's own scale.
- Relations: supports
  [a communicating team with forgetting had the best mean and best-run scores on all four tasks](tan-2026-scaling-discovery-requires-forgetting.md#a-communicating-team-with-forgetting-had-the-best-mean-and-best-run-scores-on-all-four-tasks)
  — a concurrent study by different authors with a different harness, model
  and task set; both headline methods combine a reset with another mechanism
  (branch selection here, communication there), and this flush keeps the
  workspace. Not a reproduction.

### Flush only and fork only each raised the 11-task normalized average, but not on every task

- Author's claim, source and locator: across 11 tasks, excluding kernel and
  tinyCIFAR, the min–max normalized mean score was 0.45 for single runs, 0.55
  for flush only, 0.57 for fork only and 0.71 for both (section 5.3, table 2).
  Flush only is one branch with a flush at each forced round, keeping the
  workspace; fork only uses four branches that keep the trunk's context
  (appendix A, table 3).
- Evidence and conditions: per-task means in table 3, from five draws per
  variant and six to eight single runs. Flush only trailed the single-run mean
  on 5 of 11 tasks (polyomino, AHC014, p171, sphere-pack, LWE-rec); its
  average is lifted by p150 (160.8 versus 123.5). Fork only trailed only on
  LWE-rec, where every variant trailed single runs (155.3): flush only 148.4,
  fork only 147.0, fork-and-flush 144.6. Borden-inv was read at 6,000 credits
  rather than its 10,000-credit main budget.
- Source quality and rationale: a controlled ablation within the
  [evaluation setup](#evaluation-setup); table 3 reports means without spread,
  and this normalization spans the four methods per task, so it is not
  comparable with table 1's normalized scores.
- Independent reproduction: unknown.
- Applicability: graded optimization tasks. Flush only is the paper's closest
  test of clearing context alone, but it keeps the workspace, runs on the forced
  schedule and is compared with single runs that already compact context.
- Limitations and unknowns: an average gain does not show that clearing
  context helps on a given task; small samples per cell.
- Relations: supports
  [from the same plateaued AHC014 state, forgetting gained more than continuing at lower spend](tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-ahc014-state-forgetting-gained-more-than-continuing-at-lower-spend)
  — both test a reset without the headline's other mechanism; this flush keeps
  the workspace and compares normalized scores at a credit budget on 11 tasks,
  while Tan's reset discards the workspace except the best candidate and fixes
  proposal count on one task.

### In development runs, plateau triggers often never fired and neither fixed schedule dominated

- Author's claim, source and locator: in development runs, 15 of 25
  plateau-triggered runs across five tasks exhausted their budgets before the
  stall criterion fired. The authors cite variable credit cost per step,
  micro-improvements that restart the stall clock, and the long stall window
  needed to ignore noise, which delays the first intervention
  ([appendix D](https://arxiv.org/html/2610.07447v1#A4)). In table 5, with
  four branches per round, both one forced round at 50% and rounds at 33% and
  66% beat the single-run mean on all six tasks; the two-round schedule had
  the higher mean on four tasks, the one-round on two. The plateau trigger
  trailed single runs on AHC014 and p171, where it never fired.
- Evidence and conditions: development runs within the
  [evaluation setup](#evaluation-setup), 1–11 runs per cell; the single-run
  column is the mean of eight baselines from the same period. Table 5's
  plateau-trigger cells total 13 runs, not 25, and kernel has none.
- Source quality and rationale: small, unsystematic samples; the authors say
  they did not sweep schedule parameters.
- Independent reproduction: unknown.
- Applicability: these tasks and budgets. The main results use the fixed
  33%/66% schedule, with the 50% exception noted in the setup.
- Limitations and unknowns: the runs do not establish an optimal or general
  reset schedule, or that a plateau trigger cannot work with other criteria.
- Relations: none.

### Runs settle into idea basins that a flush can escape

- Author's claim, source and locator: using an LLM judge of artifact
  similarity embedded with t-STE (85% held-out agreement against 50% chance),
  the authors find runs settle into "idea basins". On one task (polyomino),
  no single run moves more than 4.4 step units after its first quarter of
  budget, while at a flush fan-out at 71% of the budget the winning branch
  jumps 43 units in its first submission; the three rejected branches move at
  most one unit. A step unit is the median displacement between consecutive
  submissions across single runs. The same jump is about 10.1 units using SOE
  rather than t-STE (sections 3 and 6.1, figure 3; appendix E, figure 6).
- Evidence and conditions: a similarity measure built for the paper, applied
  in detail to one task.
- Source quality and rationale: the measure is validated against held-out
  judgments, but the step analysis covers one task.
- Independent reproduction: unknown.
- Applicability: the measured jump concerns one polyomino optimization run
  under the paper's embedding and [evaluation setup](#evaluation-setup).
- Limitations and unknowns: three of four flushed branches stayed in place, so
  the escape depends on selecting one branch, not on the flush alone. Embedding
  geometry and the directive given to two of four branches also limit
  attribution of movement to clearing context. The 71% fan-out does not match
  the main 33%/66% schedule; the text does not say which schedule produced it.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures runs staying near one idea and moving after a fresh context, on
  one task. Supports
  [edits and reasoning shrink as an agent's history grows, and recover after a reset](tan-2026-scaling-discovery-requires-forgetting.md#edits-and-reasoning-shrink-as-an-agents-history-grows-and-recover-after-a-reset)
  — a different measure (embedding displacement rather than edit size and
  reasoning tokens) on a different task, both showing narrowing under a
  continued context and broader change after a fresh one.

## Findings

Forking with a fresh chat context while keeping the workspace achieved higher
normalized average scores than single and best-of-4 runs over 13 graded
research tasks; the single-run mean was higher on LWE-rec. Flushing alone
raised the 11-task normalized average but trailed single runs on 5 of 11
tasks. Development runs do not establish when to reset.
