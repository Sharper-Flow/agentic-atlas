+++
id = "muku-2026-np-bench-coordination-planner"
title = "Verifying Coordination in Parallel Coding Agents: NP-Bench and a Scheduling Planner"
source = "Muku, S. Verifying Coordination in Parallel Coding Agents: NP-Bench and a Scheduling Planner. arXiv:2610.07261, 2026-10-05. https://arxiv.org/abs/2610.07261"
kind = "preprint"
date = "2026-10-05"
topics = ["state-concurrency-and-recovery", "orchestration"]
related = ["xia-2026-passes-alone-fails-together", "subramanian-2026-mergegym-lineage"]
+++

# Verifying Coordination in Parallel Coding Agents: NP-Bench and a Scheduling Planner

## Scope and currency

- Source date: 2026-10-05.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  "What did not work" and threats to validity.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue listed.
- Stale triggers: automatic scope inference, larger live samples, or a
  detailed-but-late warning ablation, all named by the author as future work.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration).

## Evaluation setup

Shared by the claims below (sections 3 to 5 and 9).

- Evaluation target: the author's coordination system (Nerveplane v0.17.0, a
  local daemon that watches each agent's git worktree) with agents, scored by
  a real git merge and an acceptance check.
- Arms: no coordination; reactive detection, which sends a deliberately vague
  warning ("a teammate may be editing X"); and the planner, which gives each
  agent an allowed scope or the exact contract change before work starts,
  plus a merge order. The planner arm changes timing, information
  specificity, scope and merge order together.
- Declared scopes are hand-seeded in the harness, not inferred from tasks.
- Tier A: a deterministic simulation with scripted agent edits over nine
  scenarios. Tier B: live agents (Claude Opus 4.8, Claude Haiku 4.5,
  GPT-5-Codex) in isolated worktrees, 3 to 15 seeds per cell, with Wilson 95%
  intervals.
- Measures: clean-tree success (merges without conflict and passes the
  acceptance check), merge conflicts, wasted lines, scope leakage, consumer
  adaptation and repeated-mistake rate.
- Not reported: cost per run, human effort.
- Source quality: limited. Single author, hand-built scenarios, hand-seeded
  scopes and small live samples; the author built and evaluates their own
  system. The author reports retracting an earlier positive result caused by a
  scoring error (section 7). Affiliation: Amira Learning.
- Artifacts and reproduction: the system and harness are said to be open
  source (not checked). Independent reproduction: unknown.

## Evidence

### Given exact contract changes up front, live agents integrated a breaking change that both baselines missed

- Author's claim, source and locator: when a producer renamed a money field
  and a consumer coded against the old shape, clean-tree success was 0 under
  no coordination and under the vague reactive warning for all three models;
  with the planner it was 15 of 15 for Opus 4.8 (Wilson interval 0.80 to
  1.00), 5 of 5 for GPT-5-Codex and 3 of 5 for Haiku 4.5 (section 6.2,
  table 3). In a fan-out version, consumer adaptation was 0 under both
  baselines and 1.0 under the planner for 2, 4 and 8 consumers (three seeds).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup). The frontier cell separates with
  Fisher's exact p < 10⁻⁴.
- Independent reproduction: unknown.
- Applicability: a combined intervention. The author says the live study
  does not separate timing from how specific the information is.
- Limitations and unknowns: one constructed scenario family; the vague
  warning is a design choice.
- Relations: supports
  [Xia et al.'s finding that a description of the completed change recovered most runs](xia-2026-passes-alone-fails-together.md#a-message-describing-the-completed-change-recovered-82-of-constructed-runs)
  — section 6.2, table 3; an independent run in which agents given the exact
  contract change adapted to it while agents without it did not. The planner
  also assigns scope and merge order, so it is a broader intervention than a
  message alone.

### In simulation, a disjoint-scope plan removed merge conflicts that late warnings did not

- Author's claim, source and locator: over nine scripted scenarios, clean
  integration rose from 1 of 9 (no coordination) to 4 of 9 (reactive) to
  9 of 9 (planner), and merge conflicts fell 13 to 12 to 0; under concurrent
  contention on one file, the reactive arm matched no coordination at every
  agent count, while the planner held at zero up to 32 agents (section 6.1,
  figure 2). The author's guarantee is conditional: zero structural conflicts
  if declared scopes are accurate and dependencies form a DAG (section 4).
- Evidence and conditions: Tier A; agent edits scripted.
- Source quality and rationale: limited; the simulation validates the
  mechanism and routing, not agent behaviour, as the author says.
- Independent reproduction: unknown.
- Applicability: scheduling with known scopes.
- Limitations and unknowns: scope inference is unbuilt.
- Relations: none.

### Live agents stayed inside assigned scopes in one simple case

- Author's claim, source and locator: in a shared-file scenario with the
  frontier model, none of 5 planner agents edited a file it was told not to
  (section 6.2).
- Evidence and conditions: five seeds.
- Source quality and rationale: limited; small sample, simplest scope.
- Independent reproduction: unknown.
- Applicability: advisory scopes; enforcement is future work.
- Limitations and unknowns: leakage may be higher on subtler scopes, as the
  author notes.
- Relations: none.

### A recorded decision stopped a later session repeating a mistake; routed facts did not improve accuracy

- Author's claim, source and locator: when the correct choice between two
  symmetric backends existed only as a recorded team decision, the
  repeated-mistake rate fell from 1.00 to 0.00 for both Opus 4.8 and Haiku 4.5
  with cross-session memory (five seeds; section 6.3). Separately, routing one
  needed fact of about 155 tokens instead of 10k to 280k tokens of code did
  not change retrieval accuracy at window-fitting sizes; its benefit was 68
  to 1,296 times less context, and the single-agent prompt of about 280k
  tokens overflowed the small model's 200k window in 5 of 5 runs while the
  routed prompt fit (section 7).
- Evidence and conditions: constructed repositories.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: state carried across sessions; a negative result on
  accuracy from routing.
- Limitations and unknowns: small samples.
- Relations: none.

## Findings

In the author's benchmark, giving agents disjoint scopes and the exact
contract change before work, with a merge order, turned integrations that
both no coordination and a vague late warning failed into clean ones, for
three models. The scopes were written by hand, the samples are small, and the
author built the system under test. A decision recorded in one session
prevented a repeated mistake in the next. Routing a fact cut context size but
did not improve accuracy.
