+++
id = "anchan-2026-attention-tax-handoff-tax"
title = "Attention Tax, Handoff Tax: A Stylised Model of When Multi-Agent LLM Systems Help"
source = "Anchan, A. P., Sen, N. Attention Tax, Handoff Tax: A Stylised Model of When Multi-Agent LLM Systems Help. arXiv:2610.06069, 2026. https://arxiv.org/abs/2610.06069"
kind = "preprint"
date = "2026-10-05"
topics = ["orchestration", "context", "cost-and-models"]
related = ["advance-briefs-budgets-and-stopping"]
+++

# Attention Tax, Handoff Tax: A Stylised Model of When Multi-Agent LLM Systems Help

## Scope and currency

- Source date: arXiv v1, 2026-10-05; 23 pages. No venue is given, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v1, including appendix A
  proofs at headline level; appendix B numerical checks were not re-run.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: curves measured for other models; tasks where each step
  adds more or less context; a test at depths either side of the predicted
  crossover.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Context](../../TOPICS.md#context),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the two measured claims below.

- Evaluation target: whether one agent working in a growing context or a
  chain of fresh agents passing handoff notes completes a long sequential
  task more often, and whether two measured quantities predict the winner.
  The paper's own reading guide separates what is proved inside the model,
  what is assumed, what is measured and what is interpreted (§1, table 1).
- Task: a ledger of L transactions with an exact running balance and six
  transaction kinds, two of which (a release of an earlier hold and a
  reversal of an earlier transaction, 3 to 12 steps back, named by id only)
  need information from earlier context or from a handoff note. Each
  transaction is padded to about 400 tokens; measured growth was 398 tokens
  per step. The same 100 ledgers are used at each depth for both systems
  (§10, "Task").
- Systems: a single agent in one growing conversation, one call per
  transaction; and a decomposed system in which each agent handles five
  transactions in a fresh conversation and hands over a note of about 300
  tokens carrying the balance, open holds and the last twelve transactions.
  Five steps per agent was chosen before any measurement (§10, "Systems and
  protocol").
- Model: gpt-oss-20b on a hosted endpoint, reasoning level low,
  temperature 0.7, 512 tokens per step call including reasoning, the same
  for every step call in both systems. Notes were separate calls with a
  600-token allowance, so note tokens are extra (§10).
- What is held fixed and what is not: the per-step budget is matched, not
  the total. At depths 20 and 50 the decomposed system generated more tokens
  (1,611 and 4,797 per ledger against 806 and 2,873), almost all in notes; at
  depth 100 the two generated about the same (10,195 against 10,046). The
  single agent processed about 2.0M prompt tokens per ledger at depth 100
  against 0.2M (§10).
- Run budget: 40,600 calls, 309M prompt tokens, "about ten dollars" and 27
  minutes of wall-clock time (§10). A separate padded-context pilot used
  1,000 calls to a self-hosted copy of the same model (§9).
- Acceptance: a ledger passes the "stationary" grading if every non-fee
  increment is right and every note carries the balance forward; it is also
  graded on the exact final balance. Fee steps are left out of the curve and
  prediction because a wrong inherited balance makes every later fee wrong
  (§10, "The curve").
- Analysis choices: the authors say the interpolation, fee exclusion and
  prediction method "were fixed once all runs were complete", and keep an
  earlier hinge-based analysis in the repository (§10, "Analysis").
- Source quality: limited. One model, one synthetic task, analysis choices
  fixed after the runs, and all tested depths lie past the predicted
  crossover. Strengths are paired ledgers, exact McNemar tests, a stated
  split of proved, assumed and measured claims, and kept call-level logs.
  The authors list the University of Amsterdam and Northeastern University;
  funding is not stated, and no product interest is stated.
- Artifacts and reproduction: code and data at
  github.com/akshitanchan/attention-handoff-tax; functionality and
  independent reproduction are unknown.

## Evidence

### A chain of fresh agents beat one long-context agent on a 20- to 100-step ledger task

- Author's claim, source and locator: "Decomposition won at every tested
  depth on both gradings" (§10, "Prediction and result", table 6). Observed
  stationary success, single against decomposed: 0.50 against 0.69 at depth
  20, 0.06 against 0.24 at 50, 0.00 against 0.11 at 100 (exact McNemar
  p = 0.014, 0.001, below 0.001). On the final balance: 0.49 against 0.64,
  0.04 against 0.18, 0.00 against 0.10 (p = 0.049, 0.003, 0.002).
- Evidence and conditions: the [evaluation setup](#evaluation-setup). The
  single agent's per-step failure on this task rose from 2.7% below 2k
  tokens of context to 71% above 36k (table 5); the decomposed agents'
  steps, at 1.2k and 2.2k tokens, failed 3.3% and 3.4% of the time. 5.1% of
  single-agent calls hit the 512-token budget against 0.13% of decomposed
  calls; removing ledgers with a truncated call kept the direction at every
  depth but left only 98, 62 and 12 pairs (§10).
- Source quality and rationale: limited; see the setup. The task is
  synthetic and built so that every step depends on accumulated state.
- Independent reproduction: unknown.
- Applicability: partial. A long sequential task with exact state and a
  small model at a low reasoning setting; not a software repository, not a
  frontier model, and not a task whose steps are independent.
- Limitations and unknowns: the decomposed system spent more generated
  tokens at depths 20 and 50, so the comparison is not at equal total
  budget; success rates are low at depth 50 and above for both systems.
- Relations: qualifies
  [Advance's account of equal-budget comparisons](../advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
  — §2 and §10; the authors argue that single-agent dominance results assume
  a model whose per-step accuracy does not fall as context grows, and on
  this task it fell steeply. The budgets are matched per step here, not in
  total, so this does not contradict an equal-total-budget result.

### A measured context curve and handoff cost predicted which design won

- Author's claim, source and locator: from the single-agent curve and a
  separately measured handoff cost alone, the model placed the crossover at
  depth 10 (bootstrap quantiles 6 and 27) and predicted the decomposed
  system's success to within 9 percentage points at all three depths
  (§10, table 6). The prediction never saw the decomposed runs.
- Evidence and conditions: the handoff cost was measured on a separate pool
  of 100 ledgers by running five steps twice, once continuing the
  conversation and once from a note, at three note lengths (137, 183 and 255
  tokens produced); the estimated tax was 0.077, 0.026 and 0.015 nats, with a
  95% bootstrap interval of −0.11 to 0.16 nats for the increment tax (§10,
  "The handoff tax").
- Source quality and rationale: limited. The handoff tax interval includes
  zero and negative values, and all tested depths (20, 50, 100) lie past the
  predicted crossover, so the test confirms the winner past the crossover,
  not the crossover itself, as the authors say (§10, "Scope").
- Independent reproduction: unknown.
- Applicability: partial; a proposed way to decide when to split long
  sequential work, tested once.
- Limitations and unknowns: the model is first order; it assumes steps fail
  independently given their context load and treats the handoff cost as one
  number per boundary (§11).
- Relations: none.

### Whether a long context hurts depended on what counted as a failure

- Author's claim, source and locator: in the padded-context pilot, wrong
  arithmetic stayed flat at 5.5%, 5.0%, 5.5%, 3.5% and 6.0% across loads of
  about 0.1k to 63k tokens, but the share of answers missing the required
  answer line rose from 0% to 25.5%; in 47 of the 51 misses at 63k the
  number was still right (§9, table 4). The authors read this as decay of
  compliance with an instruction far from the point of use, not reasoning
  collapse, and call that mechanism a proposal (§1, table 1; §9).
- Evidence and conditions: 100 generated arithmetic problems, each sampled
  twice at each of five loads, with digit-free filler prose prepended; only
  the last 200 characters of each response were stored.
- Source quality and rationale: limited; one model, one task family,
  synthetic filler, and an untested mechanism.
- Independent reproduction: unknown.
- Applicability: partial; relevant to any harness that parses model output
  against a format given at the start of a long context.
- Limitations and unknowns: the authors predict that repeating the format
  instruction next to the question would flatten the strict curve; they did
  not test it (§9).
- Relations: none.

## Findings

- On one long sequential task with one small model, fresh agents passing
  short notes completed more ledgers than one agent in a growing context,
  and a two-quantity model predicted this from separate measurements.

## Hypotheses

- Authors' hypotheses (§8.4): the crossover depth moves with how fast a
  model degrades with context; a best chunk size exists; the same verifier
  prompt catches more at a handoff boundary than as a self-check inside one
  long trajectory. All are untested.
- Atlas inference: whether to split sequential work is a measurable property
  of model, task and failure definition, not of the number of agents.
  Counterevidence would be a task where measured curve and handoff cost
  predict the wrong winner.
