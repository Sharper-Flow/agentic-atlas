+++
id = "fan-2025-swe-effi"
title = "SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints"
source = "Fan, Z., Vasilevski, K., Lin, D., Chen, B., Chen, Y., Zhong, Z., Zhang, J. M., He, P., Hassan, A. E. SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints. arXiv:2509.09853, v2 2025-09-18. https://arxiv.org/abs/2509.09853"
kind = "preprint"
date = "2025-09-11"
topics = ["cost-and-models"]
related = ["advance-briefs-budgets-and-stopping"]
+++

# SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints

## Scope and currency

- Source date: v1 2025-09-11; this record uses v2, revised 2025-09-18.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendix 7 (prices and additional figures).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue or comment on the arXiv record.
- Stale triggers: newer models and scaffolds (all tested here date from 2025
  or earlier), the full 500-issue set, or the public leaderboard changing.
- Topics: [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 3 to 5).

- Evaluation target: 15 combinations of five scaffolds (AutoCodeRover,
  OpenHands, SWE-agent, Agentless, Agentless-Mini) with three models
  (GPT-4o-mini, Llama-3.3-70B quantized to FP8, Qwen3-32B), each run with
  its default limits except SWE-agent, capped at $1 per issue.
- Tasks: 50 issues sampled from SWE-bench Verified, stratified by project.
- Measures: resolve rate; calls, input and output tokens; CPU time; and
  "normalized inference time" predicted from token counts by a regression
  fitted to GPT-4o-mini latencies (R² 0.79), so time is a modelled quantity,
  not measured wall time. Four effectiveness scores are normalized areas
  under resolve-rate curves as a budget grows, capped at 2M tokens, $1 per
  issue, and 30 minutes each of CPU and inference time.
- Dollar cost: computed from OpenRouter's cheapest listed per-token prices on
  2025-07-11 (appendix 7.1), not billed.
- Not reported: runs per combination, uncertainty, significance tests.
- Source quality: limited. Many combinations on one subset, but 50 issues,
  no repeated runs reported, priced rather than billed cost and modelled
  time. The authors say the findings are "not intended to be a final,
  definitive verdict" on the scaffolds. Authors are at Huawei Canada,
  Huawei, the Chinese University of Hong Kong (Shenzhen), King's College
  London and Queen's University; no product interest in the scaffolds is
  stated.
- Artifacts and reproduction: leaderboard, data and code are said to be at
  centre-for-software-excellence.github.io/SWE-Effi (not checked).
  Independent reproduction: unknown.

## Evidence

### The same scaffold's efficiency changed severalfold with the model

- Author's claim, source and locator: SWE-agent resolved 28% with Qwen3-32B
  using 35.5 calls and 440k input tokens, but 10% with GPT-4o-mini using 181
  calls and over 8.1M input tokens; its token-budget score fell from 21.8% to
  5.1%. AutoCodeRover with Qwen3-32B resolved 38% with 14.7 calls and 55.5k
  input tokens. Agentless resolved most (48% with Qwen3-32B) at the highest
  CPU time (section 5.1, tables 1 and 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: scaffold rankings by efficiency do not carry across models
  in this sample.
- Limitations and unknowns: the authors explain SWE-agent's many calls with
  GPT-4o-mini by its low price, which allowed more attempts before the $1
  cap (appendix 7.2, figure 4), so part of the gap reflects the cap
  interacting with price.
- Relations: none.

### Unresolved attempts usually cost more than resolved ones, with exceptions

- Author's claim, source and locator: unresolved attempts generally used
  more time, tokens and steps; for SWE-agent with GPT-4o-mini a failure used
  about 8.8M tokens and 658 s against 1.8M tokens and 167.2 s for a success
  (section 5.4, table 3). The authors call this "expensive failures" and
  attribute it to missing detection of futile trajectories.
- Evidence and conditions: means per outcome; no uncertainty.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: stopping rules and budgets for agents that loop when
  stuck.
- Limitations and unknowns: not universal in table 3. For Agentless-Mini
  with GPT-4o-mini, resolved attempts used more tokens (44k against 33.5k),
  and for Agentless with GPT-4o-mini more time (1,120.7 s against
  998.4 s); OpenHands with GPT-4o-mini used similar calls either way. The
  largest gap is the configuration that ran up to the $1 cap.
- Relations: none.

### Input tokens grew roughly linearly with each call because history is resent

- Author's claim, source and locator: input tokens grew roughly linearly
  with calls in the shown trajectories, because each call appends to and
  resends the conversation; the authors name this the "token snowball"
  (section 5.3, figure 1).
- Evidence and conditions: one illustrated task per scaffold.
- Source quality and rationale: limited; an illustration of a known
  mechanism, not a measured rate across tasks.
- Independent reproduction: unknown.
- Applicability: per-call input cost depends on how much history is
  resent and, with caching, on how it is billed; this study does not model
  cache pricing.
- Limitations and unknowns: one task per scaffold shown.
- Relations: none.

### Token efficiency and time efficiency ranked systems differently

- Author's claim, source and locator: the authors report a trade-off
  between effectiveness under token or cost budgets and under time budgets
  (sections 5 and 6, table 1); Qwen3-32B used more tokens per call but fewer
  calls, and the authors conclude the number of interactions drives total
  cost more than per-call intensity (section 5.2).
- Evidence and conditions: modelled inference time and priced cost.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: a reminder to name which resource binds.
- Limitations and unknowns: the time measure is a regression on token
  counts calibrated to one provider.
- Relations: none.

## Findings

On 50 SWE-bench Verified issues, the efficiency of a scaffold depended
heavily on the model it ran with, and unresolved attempts usually cost more
than resolved ones, though not for every configuration. Costs are priced
rather than billed, time is modelled, and repeated runs are not reported, so
the results describe one sample rather than a ranking.
