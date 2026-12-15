+++
id = "cheng-2026-oopmas"
title = "OOPMAS: Object-Oriented Multi-Agent Systems for Query-Level Workflow Generation"
source = "Cheng, Q., Chen, S., Cheng, W., Xie, Y., Jia, X., Wang, H., Chen, H. OOPMAS: Object-Oriented Multi-Agent Systems for Query-Level Workflow Generation. arXiv:2610.07787, 2026. https://arxiv.org/abs/2610.07787"
kind = "preprint"
date = "2026-10-06"
topics = ["orchestration", "cost-and-models"]
related = ["advance-execution-dynamic-orchestration", "zhang-2024-aflow"]
+++

# OOPMAS: Object-Oriented Multi-Agent Systems for Query-Level Workflow Generation

## Scope and currency

- Source date: arXiv v1, 2026-10-06. No venue is given, so refereeing is
  unknown.
- Last checked: 2026-12-15, HTML full text of v1 with appendices A to C.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: a held-out evaluation; baselines run under their own
  per-benchmark design; agentic or repository tasks.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Cost and models](../../TOPICS.md#cost-and-models).
- Secondary account: Advance's
  [dynamic orchestration report](../advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
  summarizes this study from its abstract and headline numbers. The primary
  read adds the evaluation concerns below. Same study, not independent
  evidence.

## Evaluation setup

- Evaluation target: a meta-agent that writes, for each query, a set of
  agent classes and a Python workflow over them, runs it, and repairs it over
  several rounds using a library of lessons from failures (§3).
- Optimisation signal: each round's workflow is "scored by a task-specific
  function Score", and outcomes are classified as crash, wrong output or
  success; crashes and wrong outputs are diagnosed and the workflow
  regenerated (§3.3). Classifying a wrong output needs the answer key.
- Benchmarks: a mixed set of 120 queries (40 code, 40 math, 40 QA) drawn
  from the validation splits of HumanEval, MBPP, MATH, GSM8K, HotpotQA and
  DROP; and a hard mixed set of 180 queries from AIME 2025/2026,
  LiveCodeBench, CodeContests and GPQA Diamond (§4.1).
- Held-out data: the text read describes optimisation on the same queries it
  reports and no separate test split. If the reported score reflects
  rounds repaired against the answer key, it measures search with feedback
  from the grader, not what a deployed system would score. The paper does
  not discuss this.
- Reporting: "We report the highest score across the two configurations of
  OOPMAS (with the dynamic skill library on or off)" (§4.1).
- Baselines: AFlow, ADAS, MaAS and MetaAgent, each given the same mixed
  batch and required to produce workflows for every query type, a setting
  AFlow and ADAS were not designed for (§4.1).
- Models: GPT-5 as meta-agent and worker unless stated; 5 rounds on the
  mixed set and 3 on the hard set (§4.1).
- Source quality: limited. Small query sets, best-of-two reporting, no
  held-out split described, baselines outside their design, and baseline
  costs estimated rather than measured (§4.6). Authors are at Rutgers,
  Pittsburgh, Maryland and NEC Labs America among others; no product
  interest is stated.
- Artifacts and reproduction: the appendix refers to a codebase producing
  per-run cost summaries; no public link was found in the text read.
  Independent reproduction is unknown.

## Evidence

### Per-query generated workflows scored higher than fixed per-benchmark workflows on mixed queries, at higher cost

- Author's claim, source and locator: on the mixed set OOPMAS scored 89.6%
  overall against 71.5% for ADAS; on the hard set 90.8% against 72.3%
  (§4.2–4.3, table 1). AFlow's single workflow scored 90.0 on code but 0.0
  on math and QA, 30.0 overall, and 8.9 on the hard set. Cost: about $35
  against $15 for ADAS on the mixed set and $271 against $25 on the hard set
  (§4.6).
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
  Removing any one component (memory, skill creation, update or selection,
  all skills, or coverage checks) left overall accuracy within ±3.5 points
  of the full system on the mixed set (§4.4, figure 3).
- Source quality and rationale: limited; the evaluation concerns in the
  setup apply to the headline comparison.
- Independent reproduction: unknown.
- Applicability: partial. Short single-answer queries with an answer key,
  not repository engineering.
- Limitations and unknowns: AFlow's collapse to 0.0 on math and QA reflects
  forcing one per-benchmark workflow onto mixed task types, not AFlow's
  published setting.
- Relations: none.

### With a weak model, a fixed searched workflow beat per-query generation

- Author's claim, source and locator: with GPT-5-nano as the worker, AFlow's
  fixed workflow scored 65.4% against OOPMAS's 51.0%; with GPT-4.1, GPT-5 and
  GPT-5.2, OOPMAS scored higher, by about 27 points at GPT-5.2 (§4.5,
  figure 4). "With a weak meta-agent, the per-query agent code is too
  unreliable."
- Evidence and conditions: the mixed set, agents and workflows regenerated
  from scratch for each worker model.
- Source quality and rationale: limited; the number of runs per model is not stated, and
  the setup concerns apply.
- Independent reproduction: unknown.
- Applicability: partial; suggests that letting a model write its own
  orchestration depends on the model's ability to write reliable code.
- Limitations and unknowns: the meta-agent and worker are the same model in
  this study, so meta-agent and worker strength are not separated. AFlow's
  65.4% with GPT-5-nano here is far above its 30.0% with GPT-5 in table 1;
  the model-swap study reran AFlow from scratch, and the paper does not
  reconcile the two results. The authors list dependence on a strong
  meta-agent, a skill library that does not persist across runs, higher
  inference cost and benchmark-only evaluation as limitations (§6,
  "Limitation").
- Relations: none.

## Findings

- Generating a workflow per query scored higher than fixed workflows on
  mixed short tasks with strong models, at two to eleven times the cost, and
  lost to a fixed workflow with a weak model. The evaluation does not
  describe a held-out split.
