+++
id = "lee-2026-meta-harness"
title = "Meta-Harness: End-to-End Optimization of Model Harnesses"
source = "Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., Finn, C. Meta-Harness: End-to-End Optimization of Model Harnesses. arXiv:2603.28052, 2026. https://arxiv.org/abs/2603.28052"
kind = "preprint"
date = "2026-03-30"
topics = ["orchestration", "context", "cost-and-models"]
related = ["zhao-2026-continual-harness-evolution", "lin-2026-agentic-harness-engineering"]
+++

# Meta-Harness: End-to-End Optimization of Model Harnesses

## Scope and currency

- Source date: arXiv v1, 2026-03-30. No venue is given, so refereeing is
  unknown.
- Last checked: 2026-12-15, HTML full text of v1, including appendix A
  (proposer behaviour) and the discovered-harness descriptions in appendix B
  at section level.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: a held-out split for the coding result; other proposer
  agents than Claude Code; a reimplementation (one exists: see
  [Zhao et al.](zhao-2026-continual-harness-evolution.md), which ran
  Meta-Harness on other coding benchmarks).
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Context](../../TOPICS.md#context),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by all claims below.

- Evaluation target: whether a coding agent that can read the code, scores
  and raw execution traces of every earlier candidate harness through a
  filesystem can search for better harness code than hand-designed harnesses
  and existing text optimizers.
- Method: Claude Code with Opus 4.6 as proposer, guided by a short skill
  file; each harness is a single Python file; a typical run evaluates about
  60 harnesses over 20 iterations. The proposer chooses what to read and
  edit; there is no parent-selection rule. Candidates are selected on a
  search set; the proposer never sees test results (§3).
- Domains (§4): online text classification with GPT-OSS-120B as the
  classifier (three datasets, held-out test sets, and nine further datasets
  unseen during search); retrieval-augmented olympiad maths, searched on 250
  problems with GPT-OSS-20B and tested on 200 unseen IMO-level problems with
  that model and four others; and TerminalBench-2 (89 tasks) with Claude
  Opus 4.6 and Haiku 4.5, where search and final evaluation use the same 89
  tasks.
- Source quality: limited. Strengths are held-out test sets in two domains,
  a compute-matched best-of-N control and an ablation of what the proposer
  can see. Weaknesses: the coding result is selected and reported on the
  same tasks; one proposer; runs per condition are not stated for the coding
  result. Authors list Stanford, MIT and KRAFTON affiliations; the work was
  supported by OpenAI, KFAS and Schmidt Sciences, with API credits from
  KRAFTON AI. KRAFTON AI's repository hosts Terminus-KIRA, one of the two
  starting harnesses and a reported baseline.
- Artifacts and reproduction: the optimized TerminalBench-2 harness is at
  github.com/stanford-iris-lab/meta-harness-tbench2-artifact; functionality
  is unknown. Zhao et al. reimplemented the method on SWE-bench, SWT-Bench
  and FeatureBench samples to study evolution across task types,
  a different question from the results below.

## Evidence

### Raw execution traces mattered more than scores or summaries for the proposer

- Author's claim, source and locator: "Access to raw execution traces is the
  key ingredient" (§4.1, table 3). On text classification, a proposer given
  scores only reached a median of 34.6 and best of 41.3 accuracy; scores plus
  model-written summaries 34.9 and 38.7; full access including traces 50.0
  and 56.7. Even the full condition's median candidate scored above the best
  candidate of either ablation.
- Evidence and conditions: search-set accuracies; 26, 23 and 39 runs scored
  above zero-shot in the three conditions. Against other optimizers given the same
  proposer and number of evaluations, the full interface reached the best
  prior optimizers' accuracy in a tenth of the evaluations and finished more
  than 10 points higher (§4.1, table 4).
- Source quality and rationale: limited; one domain, the smallest-context one
  in the paper, and search-set rather than test-set numbers.
- Independent reproduction: unknown.
- Applicability: direct to what a harness-improvement loop should keep:
  summaries of failures lost information the proposer needed.
- Limitations and unknowns: the ablation was not repeated for the coding
  domain.
- Relations: none.

### A searched harness ranked second among Opus 4.6 agents on TerminalBench-2, searched and tested on the same tasks

- Author's claim, source and locator: the discovered harness reached 76.4%
  with Claude Opus 4.6 against 74.7% for Terminus-KIRA, and 37.6% with
  Claude Haiku 4.5 against 35.5% for the next-best reported agent (§4.3,
  table 7). The authors say they "perform search and final evaluation on the
  same 89-task benchmark", treat it as a discovery problem, and checked for
  overfitting by manual inspection and regex audits for task-specific
  strings.
- Evidence and conditions: other harnesses' scores are from the official
  leaderboard. ForgeCode's 81.8% was higher; the authors could not reproduce
  it from public code. In the search log, the Terminus-KIRA starting point is
  given as 64.4% (appendix A.2), not the 74.7% leaderboard figure; the
  difference is not explained in the text read. The search run read a median
  of 82 files per iteration, about equally source code and traces
  (appendix A.1).
- Source quality and rationale: limited; no held-out split, comparison
  against leaderboard entries run by others, and run counts not stated.
- Independent reproduction: Zhao et al.'s reimplementation addresses
  continual evolution across task types, not this result.
- Applicability: partial; a terminal-task benchmark with frontier models.
- Limitations and unknowns: search cost for the coding run is not reported
  in the text read; how much the gain is specific to these 89 tasks is
  unknown.
- Relations: none.

### On held-out maths problems, one searched retrieval harness helped all five models

- Author's claim, source and locator: the harness selected with GPT-OSS-20B
  raised accuracy on 200 unseen IMO-level problems by 4.7 points on average
  across five models (38.8 against 34.1 without retrieval), and by 1.3 points
  over BM25 retrieval; it avoided the regressions that dense retrieval and
  random few-shot prompting showed on some models (§4.2, table 6).
- Evidence and conditions: corpus deduplicated and decontaminated against
  the test problems; three samples per problem. Four of the five models were
  not used during search.
- Source quality and rationale: limited; a held-out test, but gains over
  dense retrieval with k = 5 (38.1) are small.
- Independent reproduction: unknown.
- Applicability: indirect to coding; shows a searched harness transferring
  across models on held-out problems.
- Limitations and unknowns: single selected harness; variance across search
  runs not reported.
- Relations: none.

## Findings

- Giving a coding-agent proposer the raw traces of earlier attempts made
  harness search work far better than scores or summaries in one domain. In
  coding, the searched harness was competitive on a public leaderboard, but
  selected and reported on the same tasks.

## Hypotheses

- Authors' hypothesis (§3, §5): representing harnesses as code biases search
  towards reusable procedures, and overfitting in code is easier to inspect
  than in weights. Not tested directly.
- Atlas inference: the most useful input to a harness-improvement loop is
  the unsummarized record of what happened. Counterevidence would be a
  coding-domain ablation where summaries do as well as traces.
