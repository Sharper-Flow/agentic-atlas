+++
id = "liu-2025-budget-aware-tool-use"
title = "Budget-Aware Tool Use Enables Effective Agent Scaling"
source = "Liu, T., Wang, Z., Miao, J., Hsu, I., Yan, J., Chen, J., Han, R., Xu, F., Chen, Y., Jiang, K., Daruki, S., Liang, Y., Wang, W. Y., Pfister, T., Lee, C. Budget-Aware Tool Use Enables Effective Agent Scaling. arXiv:2511.17006, v2 2026-08-17. https://arxiv.org/abs/2511.17006"
kind = "preprint"
date = "2025-11-21"
topics = ["cost-and-models", "orchestration"]
related = ["advance-briefs-budgets-and-stopping"]
+++

# Budget-Aware Tool Use Enables Effective Agent Scaling (Budget Tracker and BATS)

## Scope and currency

- Source date: v1 2025-11-21; this record uses v2, revised 2026-08-17.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices A to G (costs, coding and conversational generalization,
  early stopping, prompts and limitations).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: the arXiv comment says "Accepted to COLM 2026".
- Stale triggers: tests with multiple resource limits at once (tokens,
  latency and tool calls), which the authors name as a limitation, or
  replication on coding agents with repeated runs.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration).

## Evaluation setup

Shared by the claims below (sections 2 to 5 and appendix A).

- Evaluation target: the combined system, a ReAct-style search agent with
  search and browse tools, with and without budget signals in its context.
  Budget Tracker appends used and remaining calls per tool after each tool
  response, plus a short guideline at the start. BATS adds budget-aware
  planning and a self-verification step that answers, continues or pivots.
- Models: Gemini-2.5-Pro, Gemini-2.5-Flash and Claude Sonnet 4; one coding
  check with Gemini-3-Flash-Preview.
- Benchmarks: BrowseComp (1,266 questions), BrowseComp-ZH (289) and
  HLE-Search (200), answers graded by Gemini-2.5-Flash as judge; tau-squared
  bench retail (114 tasks); and all 500 SWE-bench Verified tasks in
  mini-swe-agent for the coding check (appendix C.3).
- Cost: a "unified cost" of tokens at provider prices plus $0.001 per
  search or browse call, a flat rate the authors set from post hoc averages
  (appendix A.1).
- Context handling: only the latest tool output is kept, and BATS replaces
  older reasoning with a summary every 10 iterations, so context growth is
  controlled in both arms.
- Runs: table 1 averages three independent runs; the number of runs for
  other tables, including the coding check, is not stated.
- Source quality: limited. Several models and benchmarks and a code
  release are strengths; a model judge, a flat tool price, and small or
  unreported run counts for the cost comparisons are limits. Authors are
  at Google Cloud AI Research and Google DeepMind, with others from New
  York University and UC Santa Barbara; Gemini models are the main
  backbones. No product interest is stated.
- Artifacts and reproduction: code at github.com/google-research/budget-aware-agent
  (not run). Independent reproduction: unknown.

## Evidence

### A bigger tool budget alone stopped helping, because the agent stopped early

- Author's claim, source and locator: plain ReAct with Gemini-2.5-Pro
  saturated around 100 tool calls on BrowseComp, ending runs because it
  believed it had an answer or was stuck, with budget and context left
  (section 3.3, figure 3). On BrowseComp-ZH with early stopping, ReAct used
  fewer than 0.1 browse calls on average and stayed at 30.7% for every
  budget of 30 or more (appendix C.6).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: open-ended search; early stopping is the failure here,
  not overspending.
- Limitations and unknowns: one model for the scaling curve.
- Relations: none.

### Showing the remaining budget matched a tenfold larger budget at 31% lower cost

- Author's claim, source and locator: with Gemini-2.5-Pro on BrowseComp,
  ReAct with Budget Tracker at a budget of 10 per tool scored 12.8% with
  8.48 searches, 1.09 browses and 6.8¢ per question, against 12.6%, 14.24,
  1.36 and 9.9¢ for plain ReAct at 100: 40.4% fewer searches, 19.9% fewer
  browses and 31.3% lower cost (section 3.3, table 2). At equal budgets the
  tracker raised accuracy for all three models on all three benchmarks,
  averaged over three runs (table 1).
- Evidence and conditions: unified cost with the flat tool price; model
  judge.
- Source quality and rationale: limited; the headline comparison is
  12.8% against 12.6%, with run count not stated for table 2.
- Independent reproduction: unknown.
- Applicability: a budget signal in context is a cheap way to change how an
  agent spends calls; it is advice to the model, not enforcement of a cap.
- Limitations and unknowns: at the same budget of 10, the tracker cost more
  than plain ReAct (6.8¢ against 5.2¢) while scoring higher (12.8% against
  10.3%).
- Relations: none.

### In one coding check, the budget signal raised resolved tasks at similar cost

- Author's claim, source and locator: on SWE-bench Verified with
  Gemini-3-Flash-Preview in mini-swe-agent and a global tool-call budget of
  50, adding the tracker raised the resolve rate from 36.8% to 55.4% with
  similar tool calls (45.7 against 46.0) and token cost (18.88¢ against
  18.50¢); at 70, 70.0% against 63.0% at 23.31¢ against 21.59¢
  (appendix C.3, table 7).
- Evidence and conditions: one model; runs per setting not stated.
- Source quality and rationale: limited; an appendix generalization check
  without uncertainty.
- Independent reproduction: unknown.
- Applicability: coding agents under a tool-call cap. The baseline's
  resolve rate rose steeply with budget (36.8%, 53.2%, 63.0% at 50, 60,
  70) while using nearly all of it (46 of 50 calls), so part of the gain at
  50 may be the agent finishing within the cap rather than reasoning
  better; this is a reading of the table, not the authors' claim.
- Limitations and unknowns: resolve rate only; no review or acceptance.
- Relations: none.

### Verification with early stopping reached higher accuracy at lower cost than majority voting

- Author's claim, source and locator: on BrowseComp-ZH with Gemini-2.5-Pro,
  BATS stopping at its first verified answer reached over 37% for about
  $0.23 per question, where parallel majority voting needed over $0.50 for
  a similar result (appendix C.6, figure 10). Under a budget of 100 per
  tool, BATS scored 24.6% on BrowseComp, 46.0% on BrowseComp-ZH and 27.0%
  on HLE-Search (section 5.2, table 3); removing verification lowered
  BrowseComp from 18.7% to 15.4% in the early-stopping ablation (section
  5.3, table 4).
- Evidence and conditions: values read from figures for the cost
  comparison.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: the verifier is a model judging its own candidate answer
  for search questions; it is not independent verification of code.
- Limitations and unknowns: some competitor results are cited from other
  papers rather than rerun.
- Relations: none.

## Findings

On web-search benchmarks, agents given more tool budget stopped improving
because they quit early, and showing the remaining budget in context let one
model match a tenfold budget at about a third less cost. A single coding
check found a large resolve-rate gain at similar cost under a tight tool
cap, without reported repeats. The budget signal changes behaviour; it does
not enforce a limit.
