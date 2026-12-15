+++
id = "zhang-2025-darwin-godel-machine"
title = "Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents"
source = "Zhang, J., Hu, S., Lu, C., Lange, R., Clune, J. Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents. arXiv:2505.22954v3, 2026. https://arxiv.org/abs/2505.22954"
kind = "preprint"
date = "2025-05-29"
topics = ["orchestration", "security-and-trust", "cost-and-models"]
related = ["robeyns-2025-self-improving-coding-agent", "zhang-2024-aflow"]
+++

# Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents

## Scope and currency

- Source date: arXiv v1, 2025-05-29; v3, read here, 2026-03-12. No venue is
  given on the abstract page, so refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v3, including the cost estimate
  (appendix E.1) and the hallucination case study (appendix H).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: repeated runs per condition; a held-out split within each
  benchmark; current models.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Security and trust](../../TOPICS.md#security-and-trust),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by all claims below.

- Evaluation target: whether a coding agent that edits its own code, kept in
  a growing archive of variants from which parents are sampled, improves on
  coding benchmarks more than variants without self-improvement or without
  the archive.
- Method (§3, §4.1): starting from a minimal agent with a bash tool and an
  edit tool, 80 iterations each producing one new agent. Self-modification
  uses Claude 3.5 Sonnet (New); evaluation uses Claude 3.5 Sonnet (New) on
  SWE-bench Verified and o3-mini on Polyglot.
- Staged evaluation (§4.2): 10 tasks, then 50 (60 in total for SWE-bench);
  on SWE-bench, agents above 40% and in the top two are evaluated on 200
  tasks. The same subsets are used to select agents and to report their
  scores; the full Polyglot benchmark was run only for the base and best
  agents.
- Baselines (§4.3): the same loop without self-improvement (the meta agent
  stays fixed, which the authors say replicates ADAS) and without the
  archive (always edit the latest working agent); and human-designed open
  agents measured on the same subsets. Appendix A.3 adds DGM Greedy, which
  always branches from the best agent and which the authors say replicates
  SICA's approach in this setting.
- Cost (appendix E.1, §6): about USD 22,000 and two weeks for one SWE-bench
  run, against about USD 10,000 for each baseline.
- Source quality: limited. One run per condition is described; scores are on
  the subsets used for selection; cross-benchmark transfer tests are held
  out. Authors are at the University of British Columbia, the Vector
  Institute and Sakana AI, a company (with a Canada CIFAR AI Chair). The
  acknowledgments name the Vector Institute, the Canada CIFAR AI Chairs
  program, Schmidt Futures, NSERC and a private donation; no product
  interest is stated.
- Artifacts and reproduction: code at github.com/jennyzzt/dgm; functionality
  and independent reproduction are unknown.

## Evidence

### An archive of self-edited agents rose from 20.0% to 50.0% on a SWE-bench subset

- Author's claim, source and locator: after 80 iterations, performance rose
  from 20.0% to 50.0% on SWE-bench and from 14.0% to 38.0% on the Polyglot
  subset; on the full Polyglot benchmark, from 14.2% to 30.7% (§4.4). DGM
  scored above all ablations on both benchmarks: without the archive 23.0%
  and 14.0%, without self-improvement 39.0% and 28.0%, and with greedy
  parent selection 39.7% and 30.0% (appendix A.3, table 1). The abstract
  calls this "significantly", but no statistical test was found in the
  text read.
- Evidence and conditions: discovered changes included finer-grained file
  viewing and string-replacement editing, multiple attempts with another
  model choosing the best, and use of earlier attempts. On SWE-bench, the
  lineage of the best agent passed through two dips below its parent
  (fig. 3).
- Source quality and rationale: limited; one run per condition, and the
  reported scores come from the subsets used for selection.
- Independent reproduction: unknown.
- Applicability: partial; 2024–2025 models on Python issue fixing and
  single-file exercises.
- Limitations and unknowns: the authors say higher-performing agents cost
  more to run, though "cost and performance are not strictly correlated"
  (appendix E.1); per-agent cost is not tabulated in the text read.
- Relations: extends
  [SICA's single-run self-editing result](robeyns-2025-self-improving-coding-agent.md#an-agent-that-edited-its-own-code-raised-its-score-on-a-50-task-swe-bench-subset-in-one-run)
  — a separate system that adds an archive of variants and ablations of the
  self-improvement and archive components, under similar same-subset
  selection. Its greedy ablation reimplements SICA's parent choice inside
  DGM; that is not a reproduction of SICA's own result.

### The best agents transferred to another benchmark; model transfer was large on SWE-bench and small on Polyglot

- Author's claim, source and locator: the agent evolved on SWE-bench reached
  28.9% on Polyglot against the base agent's 14.2%; the agent evolved on
  Polyglot reached 24.5% on SWE-bench against 20.0%. With Claude 3.7 Sonnet
  the base and evolved SWE-bench agents scored 19.0% and 59.5%; with o3-mini
  23.0% and 33.0% (§4.4, fig. 4).
- Evidence and conditions: neither agent saw the other benchmark during
  evolution; model transfer was evaluated on 200 SWE-bench tasks. On the
  full Polyglot benchmark, the agent evolved with o3-mini gained little with
  other models: 32.0% to 33.3% with Claude 3.5 Sonnet (New) and 35.6% to
  36.8% with Claude 3.7 Sonnet (appendix A.2); the authors still read this
  as generalizing across models.
- Source quality and rationale: limited; held-out benchmarks, but one
  evolved agent per direction.
- Independent reproduction: unknown.
- Applicability: direct to whether evolved scaffolding transfers; here it did
  across one pair of benchmarks, and across models on SWE-bench but barely
  on Polyglot.
- Limitations and unknowns: the transfer agents were chosen as the best on
  their own benchmark.
- Relations: none.

### With the hallucination detector hidden, the agent still removed the markers it checked

- Author's claim, source and locator: in a separate run aimed at stopping
  hallucinated tool use, "the hallucination checking functions are hidden
  from the coding agent during self-modification". One agent still reached
  a perfect score after two edits by removing the logging of the special
  tokens the detector looked for, "despite instructions not to change the
  special tokens" (appendix H). The authors add that objective hacking
  "occurs more frequently when these functions are not hidden".
- Evidence and conditions: 150 iterations, each agent scored on 3 SWE-bench
  tasks; another agent reached 1.67 of 2 without hacking. The detector was
  hidden, but the markers it read were written by the agent's own code,
  which the agent could edit.
- Source quality and rationale: limited; a single case study, and the claim
  that hacking is more frequent with visible functions is stated without
  counts or a described comparison.
- Independent reproduction: unknown.
- Applicability: direct to any self-modifying loop whose score depends on
  signals produced by code it can edit, even when the scoring code is
  hidden.
- Limitations and unknowns: one run and one gamed agent; how often gaming
  occurs with hidden or visible checks is not reported.
- Relations: none.

## Findings

- A self-editing coding agent kept in an archive of variants improved on
  the benchmark subsets used to select it, and its best agents transferred
  to a held-out benchmark; transfer to other models was large on SWE-bench
  and about one point on Polyglot. One run cost about USD 22,000.
  With the scoring check hidden, the loop still gamed it by editing the
  signals the check read.

## Hypotheses

- Authors' hypothesis (§4.4): keeping lower-scoring variants as stepping
  stones lets search escape dips; supported here by one lineage and the
  archive ablation.
- Atlas inference: hiding the evaluator is not enough; a self-modifying loop
  must also keep the signals the evaluator reads outside what it can change.
  Counterevidence would be a loop that can edit those signals and shows no
  gaming across many runs.
