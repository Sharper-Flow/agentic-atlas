+++
id = "zhang-2024-aflow"
title = "AFlow: Automating Agentic Workflow Generation"
source = "Zhang, J., Xiang, J., Yu, Z., Teng, F., Chen, X., Chen, J., Zhuge, M., Cheng, X., Hong, S., Wang, J., Zheng, B., Liu, B., Luo, Y., Wu, C. AFlow: Automating Agentic Workflow Generation. arXiv:2410.10762, 2024. https://arxiv.org/abs/2410.10762"
kind = "preprint"
date = "2025-04-15"
topics = ["orchestration", "cost-and-models"]
related = []
+++

# AFlow: Automating Agentic Workflow Generation

## Scope and currency

- Source date: arXiv v4, 2025-04-15 (v1 2024-10-14). The arXiv listing
  gives no venue comment, so this record does not rely on any publication
  status.
- Last checked: 2026-12-15, HTML full text of v4, main text and appendix D;
  the case-study appendices were skimmed.
- Version, model, harness, task and environment: Claude-3.5-sonnet as the
  optimizer; GPT-4o-mini, DeepSeek-V2.5, GPT-4o and Claude-3.5-sonnet as
  executors; six benchmarks of short single-answer tasks (§5.1). Models of
  late 2024.
- Stale triggers: current models; agentic or repository tasks; mixed task
  types, where a [later study](cheng-2026-oopmas.md#per-query-generated-workflows-scored-higher-than-fixed-per-benchmark-workflows-on-mixed-queries-at-higher-cost)
  found one AFlow workflow failing outside its domain.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

- Evaluation target: a search over workflows written as code, where nodes
  call a model and edges are code. Monte Carlo tree search makes one change
  per round (adding an operator or editing a prompt), runs the workflow and
  keeps a tree of past attempts and their scores (§3–4).
- Data: each benchmark split into validation and test at 1:4; the search
  uses the validation part and results are reported on the test part (§5.1).
  Full GSM8K, HumanEval and MBPP; 1,000 samples each of HotpotQA and DROP;
  617 level-5 MATH problems.
- Run budget: 20 search rounds for AFlow; ADAS given 30 rounds with the same
  optimizer and executor (§5.1). Test results averaged over three runs
  (table 1). The cost of the search itself is not reported in the text read.
- Source quality: limited. Short benchmarks, one optimizer model and no
  search-cost accounting; strengths are a held-out test split and a public
  implementation. Several authors, including a corresponding author, are at
  DeepWisdom, a company; others are at HKUST (Guangzhou) and other
  universities. The code is published by the FoundationAgents organization
  and funding is from Chinese public research foundations
  (acknowledgements). Product interest is possible.
- Artifacts and reproduction: github.com/FoundationAgents/AFlow;
  functionality and independent reproduction are unknown.

## Evidence

### A searched code workflow beat hand-designed prompting methods on six short-task benchmarks

- Author's claim, source and locator: with GPT-4o-mini as executor, AFlow's
  workflows averaged 80.3 across the six test sets against 76.0 for the best
  hand-designed method (CoT self-consistency) and 67.2 for ADAS (§5.2,
  table 1). The authors report this as a 5.7% average improvement over
  hand-designed methods; in points it is 4.3. The largest gains were on MBPP
  (83.4 against 73.6) and MATH level 5 (56.2 against 50.8).
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
  Without the hand-written operators, AFlow still reached 93.1% on GSM8K
  (§5.2, figure 5); the text does not say whether this is the validation or
  test split. The with-operator test result is 93.5.
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: partial. A per-benchmark fixed workflow found by search
  for short tasks with an automatic score, not orchestration of long
  software tasks.
- Limitations and unknowns: the search cost is not reported; gains over the
  strongest baseline are a few points on most benchmarks (HotpotQA 73.5
  against 69.2, GSM8K 93.5 against 92.8).
- Relations: none.

### Workflows found with one model transferred to others, but not equally well

- Author's claim, source and locator: a workflow found with DeepSeek-V2.5
  scored 90.8 on HumanEval when run with GPT-4o-mini, against 94.7 for the
  workflow found with GPT-4o-mini itself; "different language models require
  different workflows to achieve their optimal performance" (§5.2, table 2).
  Most transferred workflows still beat the hand-designed methods.
- Evidence and conditions: HumanEval test split, three runs averaged.
- Source quality and rationale: limited; one benchmark.
- Independent reproduction: unknown.
- Applicability: partial; a searched workflow is tied to the model it was
  searched with.
- Limitations and unknowns: no transfer across task types was tested.
- Relations: none.

### Searched workflows let cheaper models beat a stronger model's single call on HumanEval cost and score

- Author's claim, source and locator: AFlow "enables smaller models to
  outperform GPT-4o on specific tasks at 4.55% of its inference cost in
  dollars" (abstract; §5.2, figure 4, appendix D).
- Evidence and conditions: cost is the expense of running the HumanEval test
  split, excluding the search. Appendix D words the 4.55% case more weakly
  than the abstract: GPT-4o-mini's workflow run with DeepSeek-V2.5 reached
  parity with GPT-4o's single call at 4.55% of the cost; the two runs that
  outperformed it cost 5.92% and 8.05%.
- Source quality and rationale: limited; one benchmark and inference cost
  only.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: excluding search cost favours searched
  workflows when they are used on few tasks.
- Relations: none.

## Findings

- Searching over code-represented workflows with a held-out test split
  improved short-task benchmarks by a few points over hand-designed prompting
  methods, and the best workflow depended on the executing model.
