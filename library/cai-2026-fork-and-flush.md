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

- Method (abstract; section 4): the agent is periodically forked into
  parallel branches that keep the accumulated workspace but start with a fresh
  chat context; each branch runs for a fixed horizon and the highest-scoring
  one continues. Appendix I includes a diversity directive in branch prompts;
  the single-run baseline also uses periodic context compaction (section 7).
  The schedule is fixed, not triggered by a plateau.
- Baselines: single runs and best-of-4 runs splitting the budget four ways.
- Harness and models: GitHub Copilot CLI v1.0.73 for all conditions; the
  models are named GPT-5.6-terra (high reasoning) for 11 tasks and GPT-5.5
  (extra-high) for two (sections 2 and 5.1).
- Tasks: 13 — nine from Frontier-CS, two from EdgeBench, a VLIW kernel task
  and a custom tinyCIFAR task (section 2; appendix B, table 4).
- Runs: 8 single runs per task; 5 fork-and-flush runs per task (4 for
  tinyCIFAR). Table 1 reports max, mean and s.d.
- Budget: 6,000–100,000 compute credits per run, with 100 credits about US$1
  (sections 2 and 5.1). Appendix B table 4 also reports baseline median hours;
  these are elapsed time, not credits or total compute cost.
- Target and acceptance: the combined model and harness optimize deterministic
  grader scores, taking the best across lineages (section 2). Scores do not
  establish human acceptance; acceptance criteria, accepted-result count,
  retries, human effort and total cost including all attempts are unknown.
- Source quality: methods are public and budgets matched across 13 tasks. The
  work was done during internships at Microsoft Research; limits include one
  harness, small samples, fixed schedules and a preprint.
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
- Limitations and unknowns: the authors note few tasks, given long horizons,
  and branches that do not coordinate (conclusion). Normalization hides each
  task's own scale.
- Relations: none.

### Fork and flush ablations both improve the normalized average

- Cai et al. compare four methods across 11 tasks, excluding the two longest:
  single runs score 0.45, flush only 0.55, fork only 0.57 and both 0.71 in
  min–max normalized mean score (section 5.3, table 2). On LWE-rec, flush only
  scores 148.4 and fork only 147, below single-run 155.3 (appendix A, table 3).
- Conditions and limits: [evaluation setup](#evaluation-setup); the average
  does not imply each component improves each task. Independent reproduction
  is unknown.

### Fixed schedules and plateau triggers have mixed evidence

- Cai et al. report that 15 of 25 development runs exhausted their budgets
  before a plateau trigger fired ([appendix D, table 5](https://arxiv.org/html/2610.07447v1#A4.T5)). On six tasks, both a
  fixed 50% trigger and fixed 33%/66% triggers beat single runs, but neither
  schedule dominates. Small development samples limit inference; appendix G
  shows mixed trajectories across cadence choices.
- Conditions and limits: these are schedule experiments within the
  [evaluation setup](#evaluation-setup), not proof that a fixed schedule is
  best in other tasks or budgets. Independent reproduction is unknown.

### Runs settle into idea basins that a flush can escape

- Author's claim, source and locator: using an LLM judge of artifact
  similarity embedded with t-STE (85% held-out agreement against 50% chance),
  the authors find runs settle into "idea basins". On one task (polyomino),
  no single run moves more than 4.4 step units after its first quarter of
  budget, while the winning branch jumps 43 units after a flush. A step unit
  is the median displacement between consecutive submissions across single
  runs. The same jump is about 10.1 units using SOE rather than t-STE
  (sections 3 and 6.1, figure 3; appendix E, figure 6).
- Evidence and conditions: a similarity measure built for the paper, applied
  in detail to one task.
- Source quality and rationale: the measure is validated against held-out
  judgments, but the step analysis covers one task.
- Independent reproduction: unknown.
- Applicability: the measured jump concerns one polyomino optimization run
  under the paper's embedding and [evaluation setup](#evaluation-setup).
- Limitations and unknowns: embedding geometry and the diversity directive in
  branch prompts limit attribution of movement to clearing context alone.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures runs staying near one idea and moving after a fresh context, on
  one task.

## Findings

Forking with a fresh chat context while keeping the workspace achieved higher
normalized average scores than single and best-of-4 runs over 13 graded
research tasks; the single-run mean was higher on LWE-rec.
