+++
id = "zhao-2026-continual-harness-evolution"
title = "Can Coding Agents Sustain Continual Evolution without Forgetting?"
source = "Zhao, S., Zhang, Y., Li, J. Can Coding Agents Sustain Continual Evolution without Forgetting? arXiv:2611.03219, 2026. https://arxiv.org/abs/2611.03219"
kind = "preprint"
date = "2026-11-02"
topics = ["orchestration", "verification", "decision-governance"]
related = ["robeyns-2025-self-improving-coding-agent"]
+++

# Can Coding Agents Sustain Continual Evolution without Forgetting?

## Scope and currency

- Source date: arXiv v1, 2026-11-02. No venue is given, so refereeing is
  unknown.
- Last checked: 2026-12-15, HTML full text of v1 with appendices A and B.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: evaluation on tasks not used for evolution; the original
  implementations of the two methods; methods that protect earlier
  capabilities.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification),
  [Decision governance](../../TOPICS.md#decision-governance).

## Evaluation setup

- Evaluation target: whether a coding-agent harness that evolves itself on
  one kind of task keeps its performance on an earlier kind. Two published
  harness-evolution methods are applied in sequence across pairs of task
  types (§2–3).
- Methods: AHE, a closed loop in which a debugger agent reads trajectories
  and an evolve agent edits the harness, run for 9 rounds; and Meta-Harness,
  which keeps a Pareto frontier of harnesses, run for 5 rounds. Neither
  public implementation supported the base harness, so the authors
  reimplemented both, "aligning our implementations with the original
  experimental settings as closely as possible" (§3.3–3.4).
- Base harness and scope of change: Mini-SWE-Agent; the evolver may change
  the system prompt, the agent's execution logic and its tools, but not the
  interface or environment (§3.2).
- Tasks: random samples of 50 SWE-bench Verified, 50 SWT-Bench (with
  paraphrased prompts) and 30 FeatureBench instances (§3.1). The same
  sampled tasks are used for evolution and for measuring performance; no
  held-out set is described, so scores measure fit to these tasks.
- Model: DeepSeek-V4-Flash-0731 for both task execution and evolution,
  temperature 0, E2B sandboxes, one-hour limit per task; each round runs the
  batch twice (§3.4).
- Source quality: limited. Small samples, no held-out evaluation, one model,
  and the authors' own reimplementations of both methods. Strengths are six
  transfer directions and a component test. The authors are at Tsinghua
  University; no product interest is stated.
- Artifacts and reproduction: github.com/THU-Agent/continual-harness-evolution;
  functionality and independent reproduction are unknown.

## Evidence

### Evolving a harness on a new task type erased much of its earlier performance

- Author's claim, source and locator: evolving on one dataset raised scores
  on it (AHE 82.0% to 96.0% on SWE-bench; both methods 82.0% to 100.0% on
  SWT-Bench; more than 10 points on FeatureBench) (§4.1, figure 2). Further
  evolution on another dataset then cut performance on the first: SWE-bench
  to SWT-Bench reduced SWE-bench performance by 100% (AHE) and 98%
  (Meta-Harness) after five rounds; SWE-bench to FeatureBench by 29% and 66%.
  Meta-Harness fell from 94.0% to 32.0% on SWE-bench (abstract; §4.1,
  figure 3). Forgetting was smaller between the two code-modifying tasks and
  larger when test generation was involved.
- Evidence and conditions: the [evaluation setup](#evaluation-setup);
  percentages are relative drops.
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: partial. A harness that changes itself for one task type
  may break another; this concerns any self-evolving harness that serves
  more than one kind of work.
- Limitations and unknowns: the starting harness for each transfer is the
  best one found on 30 or 50 tasks that were also its evaluation set.
- Relations: qualifies
  [Robeyns et al.'s self-improvement result](robeyns-2025-self-improving-coding-agent.md#an-agent-that-edited-its-own-code-raised-its-score-on-a-50-task-swe-bench-subset-in-one-run)
  — §4.1; that study measured gains on the task mix used for selection; this
  one shows gains on one task type can be lost when evolution moves to
  another. Different methods and models.

### Most of the loss came from task-specific checks the harness added for submissions

- Author's claim, source and locator: among tasks that passed before and
  failed after continual evolution, 87.1% were associated with "verification
  conflicts", 8.2% with workflow conflicts and 0.6% with budget strategy
  (§4.2.1). Verification conflicts are checks, constraints or reminders
  tailored to one dataset, such as rejecting any solution that changes files
  other than tests.
- Evidence and conditions: manual review of code diffs and 520 execution
  trajectories across the six directions.
- Source quality and rationale: limited; manual attribution by the authors,
  no inter-rater agreement reported.
- Independent reproduction: unknown.
- Applicability: partial; the conflicts are the kind of rule a harness
  promotes from one task family into a general gate.
- Limitations and unknowns: the remaining pass-to-fail cases were not
  attributed to a type.
- Relations: none.

### Adding one evolved submission check to the best harness dropped its score from 96% to 0%

- Author's claim, source and locator: starting from the best AHE harness on
  SWE-bench (96.0%), adding a verification conflict taken from the SWE-bench
  to SWT-Bench evolution reduced SWE-bench performance to 0.0% and raised
  agent time by 69%; adding a workflow conflict reduced it to 66.0% and raised
  time by 235%; adding a budget strategy left it at 96.0% and raised time by
  79% (§4.2.2, table 1). The workflow change included intercepting network
  commands such as pip, curl and git.
- Evidence and conditions: one representative modification of each type,
  inserted into one harness and evaluated on the 50 SWE-bench tasks.
- Source quality and rationale: limited; one modification per type and one
  harness, but the change is isolated.
- Independent reproduction: unknown.
- Applicability: partial; illustrates that a single promoted gate can
  disable a whole task type.
- Limitations and unknowns: number of repeated runs for table 1 is not
  stated.
- Relations: none.

## Hypotheses

- Atlas inference: rules a self-evolving harness promotes from one task
  family need a scope, a check against other task families before they
  become general, and a way to retire them. Counterevidence would be a
  method that evolves across task types without forgetting and without such
  scoping.
