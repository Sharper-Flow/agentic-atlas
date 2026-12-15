+++
id = "zhou-2026-timeout-cascades"
title = "Reducing Inference Cost of Coding Agents with Timeout Cascades"
source = "Zhou, B., Sviridov, G., Ustiugov, D., Javaid, H. Reducing Inference Cost of Coding Agents with Timeout Cascades. arXiv:2611.24324, 2026-11-18. https://arxiv.org/abs/2611.24324"
kind = "preprint"
date = "2026-11-18"
topics = ["cost-and-models", "orchestration"]
related = ["son-2026-swe-router", "advance-execution-model-slots"]
+++

# Reducing Inference Cost of Coding Agents with Timeout Cascades

## Scope and currency

- Source date: 2026-11-18 (version 1).
- Last checked: 2026-12-15, abstract page and HTML full text through the
  conclusion; the HTML has no appendix.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue or comment on the arXiv record.
- Stale triggers: repeated runs, other model pairs, a real (not simulated)
  cascade, or a workload harder than SWE-bench Verified.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration).

## Evaluation setup

Shared by the claims below (section IV).

- Evaluation target: open-weight models served with vLLM on AMD MI300X
  GPUs, each run once per task in mini-swe-agent (250 steps, 2 hours per
  task) on all 500 SWE-bench Verified tasks.
- Cascade: a simulation over recorded single-model traces, not a live
  system. GLM-4.7-Flash runs first under a timeout swept from 0 to 120
  minutes; on timeout, empty patch, syntax error or failing tests, GLM-4.7
  restarts from the original task state. The simulation covers the 466
  tasks with complete traces for both models.
- Router comparison: an "oracle-style" router dispatching by the human
  difficulty labels in the SWE-bench metadata, with accuracy swept from 0%
  to 100%.
- Cost: GPU-hours, wall time multiplied by allocated GPUs, charged per task
  without sharing across up to 30 concurrent tasks; not dollars or tokens.
- Escalation signal: the paper escalates when the small model's patch
  "fails the tests" and does not say that these differ from the SWE-bench
  tests used to grade it. Read that way, the simulated cascade escalates on
  information a deployment would not have before acceptance; this is a
  reading of the method, not a statement in the paper.
- Not reported: repeated runs, uncertainty for the main comparison, dollar
  cost.
- Source quality: limited. Thirty-six models on one scaffold and a clear
  cost definition are strengths; one run per model and task, one model
  pair, a simulated policy and the escalation signal above are limits.
  Three authors are at AMD Singapore, which makes the GPUs used, and one at
  NTU Singapore; no product interest is stated.
- Artifacts and reproduction: no code or trace release stated in the text
  read. Independent reproduction: unknown.

## Evidence

### A small-model-first cascade cut GPU-hours by 16.4% at the large model's resolve rate

- Author's claim, source and locator: at a 120-minute small-model timeout,
  total cost fell from 2,585 to 2,160 GPU-hours (16.4%) across tasks and
  from 821 to 546 (33.5%) on easy tasks, with a resolve rate of 73.4%
  against the large model's 71.2% (section V-C, figure 4; table I).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: workloads where 91% of tasks are easy or medium, as in
  SWE-bench Verified; the authors say a hard-task-heavy mix would approach
  large-model-only cost plus wasted small-model runs (section VI-D).
- Limitations and unknowns: the best point is the largest timeout swept,
  equal to the whole task time limit, so at that point the policy amounts to
  running the small model fully and escalating on failure. GPU-hours charged
  per task exceed the hardware hours actually used.
- Relations: none.

### The cascade came within 1.5 points of an oracle difficulty router

- Author's claim, source and locator: a router that always knew the human
  difficulty label cut cost to 2,122 GPU-hours (17.9%), against 16.4% for
  the cascade; at 0% routing accuracy it cost 2,623 GPU-hours (section V-D,
  table I).
- Evidence and conditions: simulated routing from ground-truth labels.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: the authors infer that a timeout acts as an implicit
  difficulty signal, so a learned router adds little on this workload.
- Limitations and unknowns: both policies escalate on the same test signal.
- Relations: none.

### The cascade roughly doubled time per task

- Author's claim, source and locator: average sequential time per task
  rose from 41.6 minutes for the large model alone to 65.5 minutes at a
  30-minute timeout and 84.5 minutes at 120 minutes (section V-E, figure 7).
- Evidence and conditions: tool execution was under 5% of time.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: the authors recommend the cascade for asynchronous,
  delegated work rather than interactive use.
- Limitations and unknowns: none further.
- Relations: none.

### The combined resolve rate slightly exceeded the large model's, possibly by chance

- Author's claim, source and locator: a few tasks the large model failed
  were solved by the small one; manual inspection suggested the large model
  sometimes over-engineered fixes, but with one run per pair the authors say
  this may be run-to-run variance (sections V-C and VI-C).
- Evidence and conditions: single runs.
- Source quality and rationale: limited; the authors treat it as tentative.
- Independent reproduction: unknown.
- Applicability: complementarity between models of different size.
- Limitations and unknowns: no repeated runs.
- Relations: supports
  [SWE-Router's observation that routing curves passed the strong model's resolved rate](son-2026-swe-router.md#routing-after-a-few-cheap-turns-beat-prompt-only-routers-on-held-out-swe-bench-verified)
  — sections V-C and VI-C; an independent run with a different model pair
  in which a weak model solved some tasks the strong model failed. Both
  rest on single runs per task.

## Findings

In a simulation over single runs on SWE-bench Verified, running a small
open-weight model first and restarting on a large one after failure cut
GPU-hours by 16.4% at the large model's resolve rate, close to a router that
knew each task's difficulty, at roughly double the time per task. The
savings depend on an easy-heavy task mix, one model pair, and an escalation
signal that appears to be the grading tests.
