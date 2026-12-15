+++
id = "geng-2026-caid-asynchronous-swe-agents"
title = "Effective Strategies for Asynchronous Software Engineering Agents"
source = "Geng, J., Neubig, G. Effective Strategies for Asynchronous Software Engineering Agents. arXiv:2603.21489, v2 2026-07-08. https://arxiv.org/abs/2603.21489"
kind = "preprint"
date = "2026-03-23"
topics = ["state-concurrency-and-recovery", "orchestration", "cost-and-models"]
related = ["advance-briefs-source-verification", "advance-governance-transfer-screen"]
+++

# Effective Strategies for Asynchronous Software Engineering Agents (CAID)

## Scope and currency

- Source date: v1 2026-03-23; this record uses v2, revised 2026-07-08.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendix C (t-tests) and appendix D (scaling failure).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue listed.
- Stale triggers: a later version, other harnesses, or a matched-cost
  comparison.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration),
  [Cost and models](../TOPICS.md#cost-and-models).
- Secondary accounts of this paper: the Advance
  [writer-strategy comparison](advance/briefs/source-verification.md#a-matched-writer-strategy-comparison-remains-missing)
  gives the Claude Sonnet 4.5 rows, and the Advance
  [transfer screen](advance/governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence)
  attributes the headline gains to MiniMax 2.5. Both are second-hand reads
  of this one study, not independent evidence; their figures match table 2.

## Evaluation setup

Shared by the claims below (sections 2 and 3).

- Evaluation target: the combined system. CAID is a manager agent that builds
  a dependency plan and assigns subtasks to engineer agents, each in its own
  git worktree; engineers test and commit, and the manager merges to main
  and reassigns work. Built on the OpenHands agent SDK v1.11.0.
- Models: Claude Sonnet 4.5, GLM 4.7 and MiniMax 2.5, each compared with a
  single agent on the same SDK and model.
- Benchmarks: Commit0-Lite (implement Python libraries from a skeleton; 16
  repositories; success is the share of unit tests passing) and PaperBench
  Code-Dev (reproduce a paper; scored by gpt-5-mini as judge).
- Budgets: iteration caps, not matched spend. Single agent 100 iterations;
  CAID manager 50 and each engineer 80, over two rounds, with 2 engineers on
  PaperBench and 4 on Commit0. Runtime and API cost, in an unstated unit,
  are reported per configuration.
- Not reported in the text read: the number of runs per task, retries,
  human effort, and how failed integrations were counted.
- Source quality: limited. Same-SDK baselines and paired t-tests across tasks
  are strengths, but budgets are not matched, configurations were fixed by
  the authors, and one task set is judged by a model. Authors are at
  Carnegie Mellon University. Graham Neubig is also a co-founder of All Hands
  AI, which develops OpenHands, the open-source SDK used
  ([All Hands AI announcement](https://openhands.dev/blog/introducing-all-hands-ai);
  not stated in the paper). Both arms use the same SDK, so the interest bears
  on the choice of platform rather than on the comparison.
- Artifacts and reproduction: code linked at github.com/JiayiGeng/CAID (not
  checked). Independent reproduction: unknown.

## Evidence

### CAID raised scores over a single agent on every model, at higher cost and runtime

- Author's claim, source and locator: CAID scored higher than the single
  agent for all three models on both benchmarks (table 2): PaperBench 57.2 to
  63.3 (Claude), 38.0 to 45.4 (GLM), 10.5 to 36.1 (MiniMax); Commit0-Lite 53.1
  to 59.1, 42.9 to 46.5, 42.3 to 57.0. The abstract's "25.6% absolute" and
  "14.7%" are the MiniMax gains, the largest. Paired one-sided t-tests are
  significant at p < 0.05 for five of six model-benchmark pairs; GLM on
  Commit0 is not (p = 0.095), with gains on some repositories and losses on
  others, such as −10.5 on tinydb (appendix C, table 10). Cost per task rose
  in every case, for example from 1.9 to 8.1 (Claude, Commit0) and 3.3 to 6.5
  (Claude, PaperBench), and runtime rose too. The paper calls this API cost
  but does not state its unit.
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: long tasks with test suites or a judge; the authors
  say wall-clock time "is not substantially reduced despite parallel
  execution" because integration stays sequential (section 6).
- Limitations and unknowns: the comparison gives CAID more total iterations
  and spend than the single agent; doubling the single agent's iterations to
  200 gave small or negative changes (section 3.5, figure 2), which the
  authors offer as the budget control. Accepted results and cost per accepted
  result are not reported.
- Relations: none.

### Separate worktrees beat a shared workspace with the same manager

- Author's claim, source and locator: with the manager's delegation held,
  "soft isolation" (one shared workspace, non-overlapping assignments by
  instruction) scored 56.1 on Commit0-Lite and 55.5 on PaperBench, against
  59.1 and 63.3 with worktrees and 53.1 and 57.2 for a single agent; on
  PaperBench the shared workspace fell below the single agent (section 4.1,
  table 3).
- Evidence and conditions: the table does not name the model; its
  single-agent and CAID scores match Claude Sonnet 4.5 in table 2. Iterations
  used are reported but costs are not: the shared workspace used more
  iterations than worktrees on both benchmarks (PaperBench 190.0 against
  168.3; Commit0-Lite 335.9 against 313.3), so the comparison does not hold
  effort fixed.
- Source quality and rationale: limited; the one comparison in the paper
  that isolates the workspace mechanism, without uncertainty reported.
- Independent reproduction: unknown.
- Applicability: concurrent edits to one repository by several agents.
- Limitations and unknowns: one model; runs per cell not stated.
- Relations: none.

### More engineers did not monotonically help, and a weak delegation hurt more than parallelism

- Author's claim, source and locator: on Commit0-Lite, scores rose from 2 to
  4 engineers and fell at 8; on PaperBench more than 2 engineers added little
  score at rising cost (section 4.2, figure 3). In one repository, 4 engineers
  on distinct files reached 92.1% while 8 engineers given functions in the
  same file reached 44.3% (appendix D). Two CAID runs on one repository
  scored 8.7% and 34.3% depending on whether the manager assigned the key
  dependency file (section 4.3).
- Evidence and conditions: single examples and a figure.
- Source quality and rationale: limited; case studies.
- Independent reproduction: unknown.
- Applicability: delegation quality, not isolation alone, bounds the gain.
- Limitations and unknowns: no repeated runs shown for the cases.
- Relations: none.

### Manager review every round scored highest and ran longest in development runs

- Author's claim, source and locator: on eight Commit0-Lite repositories,
  the manager reviewing each engineer's code every round reached 60.2% in
  3689.1 s; engineer self-verification, closest to the main results, 55.1%
  in 2243.9 s; and prompting both roles to prioritize speed, 54.0% in
  1908.6 s (section 4.4, figure 5).
- Evidence and conditions: a development-stage exploration on a subset; the
  number of runs and the model are not stated in the text read.
- Source quality and rationale: limited; exploratory, no uncertainty
  reported.
- Independent reproduction: unknown.
- Applicability: how much review to place inside a parallel loop; the
  authors read it as a trade-off between verification and runtime.
- Limitations and unknowns: cost is not reported for these strategies.
- Relations: none.

### Running a single agent first and CAID as a fallback added cost for little gain

- Author's claim, source and locator: the sequential strategy reached 66.8
  against 63.3 for CAID alone (Claude, PaperBench) at nearly additive runtime
  and cost (3883.9 s and 9.7 against 2080.4 s and 6.5), and no gain for
  MiniMax on Commit0 (section 3.4, table 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: escalation strategies for long tasks.
- Limitations and unknowns: the authors' recommendation to start with
  multi-agent execution rests on these averages.
- Relations: none.

## Findings

On two long-horizon benchmarks, a manager with engineers in separate
worktrees and test-gated merges scored higher than a single agent on the
same SDK for three models, significantly in five of six comparisons, at
higher cost and longer runtime in every comparison. Separate worktrees beat a
shared workspace under the same manager. Budgets were not matched, so the
gain is not shown per unit of spend, and delegation quality and the number of
engineers changed results as much as isolation did.
