+++
id = "cai-2026-fork-and-flush"
title = "Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents"
source = "Cai, Z., Ziakas, C., Kontonis, V., Pearce, T., Sen, S., Krishnamurthy, A., Garg, S., Papailiopoulos, D. Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents. arXiv:2610.07447, 2026. https://arxiv.org/abs/2610.07447"
kind = "preprint"
date = "2026-10-05"
topics = ["context", "state-concurrency-and-recovery", "orchestration"]
related = ["tan-2026-scaling-discovery-requires-forgetting", "breunig-2026-state-of-context-engineering"]
+++

# Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents

## Scope and currency

- Source date: submitted 2026-10-05.
- Last checked: 2026-12-15, abstract and HTML full text through the
  conclusion. Appendix D (schedule sensitivity) and any code or data release
  statement could not be read; both are unknown.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: other harnesses or models; a plateau-triggered schedule.
- Topics: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration).

## Evaluation setup

Shared by every claim below.

- Method (abstract; section 4): the agent is periodically forked into
  parallel branches that keep the accumulated workspace but start with a fresh
  chat context; each branch runs for a fixed horizon and the highest-scoring
  one continues. The schedule is fixed, not triggered by a plateau.
- Baselines: single runs and best-of-4 runs splitting the budget four ways.
- Harness and models: GitHub Copilot CLI v1.0.73 for all conditions; the
  models are named GPT-5.6-terra (high reasoning) for 11 tasks and GPT-5.5
  (extra-high) for two (sections 2 and 5.1).
- Tasks: 13 — nine from Frontier-CS, two from EdgeBench, a VLIW kernel task
  and a custom tinyCIFAR task (section 2; appendix B, table 4).
- Runs: 8 single runs per task; 5 fork-and-flush runs per task (4 for
  tinyCIFAR). Table 1 reports max, mean and s.d.
- Budget: "strictly matched global budgets" in compute credits, with 100
  credits about US$1 (sections 2 and 5.1). Tokens and wall-clock time are not
  reported separately.
- Acceptance: each task's deterministic grader; the result is the best score
  over all lineages (section 2). No human review.
- Source quality: methods are described publicly, the comparison is at a
  matched budget across 13 tasks, and the authors work in research rather
  than selling a product that depends on the result. Limits: one harness, a
  fixed schedule, unread sensitivity appendix, and no peer review yet.
- Artifacts and reproduction: unknown.

## Evidence

### Fork-and-flush beat single runs and best-of-4 at a matched budget

- Author's claim, source and locator: on the min–max normalized mean,
  fork-and-flush scored 0.78 against 0.47 for single runs and 0.54 for
  best-of-4, gains of 66% and 44%; it had the highest mean on 12 of 13 tasks
  (section 5.2, table 1). In an ablation on 11 tasks, single runs scored 0.45,
  flush only 0.55, fork only 0.57 and both 0.71 (section 5.3, table 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup); the
  ablation excludes the two longest tasks.
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: research and optimization tasks with an automatic grader;
  not software engineering judged by review or merge.
- Limitations and unknowns: the authors note few tasks, given long horizons,
  and branches that do not coordinate (conclusion). Normalization hides each
  task's own scale.
- Relations: none.

### Runs settle into idea basins that a flush can escape

- Author's claim, source and locator: using an LLM judge of artifact
  similarity embedded with t-STE (85% held-out agreement against 50% chance),
  the authors find runs settle into "idea basins". On one task (polyomino),
  no single run moves more than 4.4 step units after its first quarter, while
  the winning branch jumps 43 units after a flush (sections 3 and 6.1,
  figures 1 and 3; appendices E and F).
- Evidence and conditions: a similarity measure built for the paper, applied
  in detail to one task.
- Source quality and rationale: the measure is validated against held-out
  judgments, but the step analysis covers one task.
- Independent reproduction: unknown.
- Applicability: as above.
- Limitations and unknowns: the paper does not claim that edits shrink over
  time; it measures movement in idea space.
- Relations: supports
  [Breunig's context-inertia hypothesis](breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  — measures runs staying near one idea and moving after a fresh context, on
  one task.

## Findings

Forking with a fresh chat context while keeping the workspace beat single and
best-of-4 runs at a matched budget across 13 graded research tasks.
