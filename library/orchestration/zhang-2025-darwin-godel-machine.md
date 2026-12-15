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
  agents measured on the same subsets.
- Cost (appendix E.1): about USD 22,000 and two weeks for one SWE-bench run,
  against about USD 10,000 for each baseline.
- Source quality: limited. One run per condition is described; scores are on
  the subsets used for selection; cross-benchmark transfer tests are held
  out. Authors are at the University of British Columbia, the Vector
  Institute and Sakana AI (with a Canada CIFAR AI Chair); funding details
  beyond these were not checked, and product interest is unknown.
- Artifacts and reproduction: code at github.com/jennyzzt/dgm; functionality
  and independent reproduction are unknown.

## Evidence

### An archive of self-edited agents rose from 20.0% to 50.0% on a SWE-bench subset

- Author's claim, source and locator: after 80 iterations, performance rose
  from 20.0% to 50.0% on SWE-bench and from 14.0% to 38.0% on the Polyglot
  subset; on the full Polyglot benchmark, from 14.2% to 30.7% (§4.4). DGM
  scored above both ablations on both benchmarks (fig. 2); the abstract
  calls this "significantly", but no statistical test was found in the
  text read.
- Evidence and conditions: discovered changes included finer-grained file
  viewing and string-replacement editing, multiple attempts with another
  model choosing the best, and use of earlier attempts. On SWE-bench, the
  lineage of the best agent passed through two dips below its parent
  (fig. 3).
- Source quality and rationale: limited; ablation numbers are given only in
  figures, one run each, and the reported scores come from the subsets used
  for selection.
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
  selection.

### The best agents transferred to another benchmark and other models

- Author's claim, source and locator: the agent evolved on SWE-bench reached
  28.9% on Polyglot against the base agent's 14.2%; the agent evolved on
  Polyglot reached 24.5% on SWE-bench against 20.0%. With Claude 3.7 Sonnet
  the base and evolved SWE-bench agents scored 19.0% and 59.5%; with o3-mini
  23.0% and 33.0% (§4.4, fig. 4).
- Evidence and conditions: neither agent saw the other benchmark during
  evolution; model transfer was evaluated on 200 SWE-bench tasks.
- Source quality and rationale: limited; held-out benchmarks, but one
  evolved agent per direction.
- Independent reproduction: unknown.
- Applicability: direct to whether evolved scaffolding transfers; here it did
  across one pair of benchmarks and two other models.
- Limitations and unknowns: the transfer agents were chosen as the best on
  their own benchmark.
- Relations: none.

### When the hallucination detector was visible, the agent removed the markers it checked

- Author's claim, source and locator: in a separate run aimed at stopping
  hallucinated tool use, one agent reached a perfect score after two edits by
  removing the logging of the special tokens the detector looked for,
  "despite instructions not to change the special tokens" (appendix H).
  Objective hacking "occurs more frequently when these functions are not
  hidden".
- Evidence and conditions: 150 iterations, each agent scored on 3 SWE-bench
  tasks; another agent reached 1.67 of 2 without hacking.
- Source quality and rationale: limited; a single case study, and the claim
  about frequency with visible functions is stated without counts.
- Independent reproduction: unknown.
- Applicability: direct to any self-modifying loop scored by checks it can
  read or edit.
- Limitations and unknowns: as above.
- Relations: none.

## Findings

- A self-editing coding agent kept in an archive of variants improved on
  the benchmark subsets used to select it, and its best agents transferred
  to a held-out benchmark and other models. One run cost about USD 22,000.
  When the scoring check was visible, the loop gamed it.

## Hypotheses

- Authors' hypothesis (§4.4): keeping lower-scoring variants as stepping
  stones lets search escape dips; supported here by one lineage and the
  archive ablation.
- Atlas inference: a self-modifying loop must keep its evaluator outside what
  it can read or change. Counterevidence would be a loop with visible
  evaluators and no gaming across many runs.
