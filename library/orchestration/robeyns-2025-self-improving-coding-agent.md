+++
id = "robeyns-2025-self-improving-coding-agent"
title = "A Self-Improving Coding Agent"
source = "Robeyns, M., Szummer, M., Aitchison, L. A Self-Improving Coding Agent. arXiv:2504.15228, 2025. https://arxiv.org/abs/2504.15228"
kind = "preprint"
date = "2025-05-16"
topics = ["orchestration", "cost-and-models", "security-and-trust"]
related = ["zhao-2026-continual-harness-evolution"]
+++

# A Self-Improving Coding Agent

## Scope and currency

- Source date: arXiv v2, 2025-05-16 (v1 2025-04-21). The arXiv comment reads
  "Submitted as a preprint to NeurIPS 2025"; acceptance is not stated.
- Last checked: 2026-12-15, HTML full text of v2, main text; appendix D
  skimmed.
- Version, model, harness, task and environment: Claude Sonnet 3.5 (v2) for
  most agents and o3-mini for a reasoning sub-agent; a 300-second timeout and
  $10 cost cap per problem (§3, §4). Models of early 2025.
- Stale triggers: a held-out evaluation; repeated runs; current models.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Cost and models](../../TOPICS.md#cost-and-models),
  [Security and trust](../../TOPICS.md#security-and-trust).

## Evaluation setup

- Evaluation target: a coding agent that edits its own code. Each
  iteration, the best agent so far in an archive becomes the meta-agent,
  reviews the archive, implements one improvement to its own codebase
  (prompts, tools, sub-agents, control flow), and the new version is
  benchmarked and added to the archive (§3, algorithm 1).
- Selection: a utility of 0.5 × normalized score + 0.25 × cost term + 0.25 ×
  time term, halved on timeout (§3, equations 1–2).
- Benchmarks: a fixed random 50 of SWE-bench Verified, 50 LiveCodeBench
  questions, and two synthetic tasks built from repositories, file editing
  and symbol location (§4). The same benchmarks select the next meta-agent
  and report progress; no held-out set is described.
- Run budget: one 15-iteration run, "approximately $7,000" in API cost (§4).
  A second run on AIME 2024 and GPQA Diamond tested reasoning tasks (§4.1).
- Oversight: an asynchronous model overseer checks the running agent every
  30 seconds and can cancel it (§3.1; §6). The agent "can edit its entire
  codebase" (§2).
- Source quality: limited. One run, benchmark subsets used both to select
  and to report, and no variance estimate. Authors are at the University of
  Bristol and iGent AI, a company; product interest is possible.
- Artifacts and reproduction: github.com/MaximeRobeyns/self_improving_coding_agent;
  functionality and independent reproduction are unknown.

## Evidence

### An agent that edited its own code raised its score on a 50-task SWE-bench subset in one run

- Author's claim, source and locator: "performance gains from 17% to 53% on
  a random subset of SWE Bench Verified" (abstract). Table 1 shows 0.17 at
  iteration 0, a peak of 0.53 at iteration 14 and 0.51 at iteration 15; the
  path is not monotone (0.47 at iteration 9, 0.27 at iteration 13). Average
  cost per problem fell from $1.91 to $1.70 and time from 130.2 s to 114.5 s
  (§4, table 1). LiveCodeBench moved from 0.65 to 0.71.
- Evidence and conditions: the [evaluation setup](#evaluation-setup). The
  improvements the agent made included diff-based editing tools and an
  AST-based symbol locator (§4).
- Source quality and rationale: limited. The reported subset also selected
  each next agent, so the gain may partly fit those 50 tasks; the authors
  note that short timeouts depressed the starting score and that "much of
  the initial improvement" came from faster editing and lower cost (§5.1).
- Independent reproduction: unknown.
- Applicability: partial; self-editing of a scaffold under a fixed benchmark
  suite, not open-ended engineering work.
- Limitations and unknowns: one run; no comparison with a human-tuned
  scaffold at the same cost.
- Relations: none.

### Self-editing added little where the base model already did the work

- Author's claim, source and locator: on AIME 2024 and GPQA Diamond, o3-mini
  alone with high reasoning scored 87% and 79%, while the agent system
  averaged 76% across the two; in many runs the main agent "merely
  delegated the problem" to the o3-mini sub-agent. The authors suspect that
  components added to induce reasoning "may in fact interrupt" a reasoning
  model's chain of thought (§4.1, figure 4).
- Evidence and conditions: a separate run; the comparison with o3-mini alone
  is from the authors' figure and text.
- Source quality and rationale: limited; one run, mechanism conjectured.
- Independent reproduction: unknown.
- Applicability: partial; a negative result for scaffold evolution on tasks
  the model already handles.
- Limitations and unknowns: per-iteration numbers for this run are only in
  the figure.
- Relations: none.

### Early ideas steered later self-edits

- Author's claim, source and locator: the agent struggled to propose novel,
  feasible improvements, and "initial feature ideas would often heavily
  influence later feature ideas"; poor early ideas such as "fixating on
  caching open files" lowered later suggestions (§5.1).
- Evidence and conditions: the authors' observation across runs; no
  measurement.
- Source quality and rationale: limited; observational.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: number of runs observed is not stated.
- Relations: none.

## Proposals

- The authors propose observability (a web interface and the overseer) and
  adding safety evaluations to the benchmark set that gates each new agent
  as mitigations; they judge observability inadequate if model weights were
  also updated (§6). Atlas inference: since the agent "can edit its entire
  codebase" (§2), an overseer inside that codebase would be editable too;
  the text read does not say whether the overseer was protected.
