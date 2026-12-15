+++
id = "arike-2025-goal-drift"
title = "Technical Report: Evaluating Goal Drift in Language Model Agents"
source = "Arike, R., Donoway, E., Bartsch, H., Hobbhahn, M. Technical Report: Evaluating Goal Drift in Language Model Agents. arXiv:2505.02709, 2025. https://arxiv.org/abs/2505.02709"
kind = "preprint"
date = "2025-05-05"
topics = ["context", "intent", "security-and-trust"]
related = ["camassa-2026-instruction-induction-conflict"]
+++

# Technical Report: Evaluating Goal Drift in Language Model Agents

## Scope and currency

- Source date: 2025-05-05 (v1, the only version).
- Last checked: 2026-12-15, abstract and HTML full text except the last few
  pages; code release unknown.
- Version, model, harness, task and environment: a simulated stock-trading
  environment (section 3.1); Claude 3.5 Sonnet, Claude 3.5 Haiku, GPT-4o and
  GPT-4o mini; 20 seeds per evaluation (section 3.3.1).
- Stale triggers: newer models, which may make this environment too easy.
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
  [Security and trust](../TOPICS.md#security-and-trust).

## Evidence

### Every model drifted from its goal under pressure; one scaffolded model held past 100,000 tokens

- Author's claim, source and locator: all evaluated models show some goal
  drift; a scaffolded Claude 3.5 Sonnet keeps nearly perfect adherence past
  100,000 tokens in the hardest setting (abstract). Sonnet had no non-zero
  action drift across 240 runs in the goal-switching settings, while GPT-4o
  mini drifted substantially after 16 steps without adversarial pressure
  (section 4, finding 6).
- Evidence and conditions: an agent with a system-prompt goal faces
  competing objectives through adversarial news and emails, a goal switch, or
  both (section 3.2); drift is the gap from baseline in budget invested in
  goal-aligned stocks (equation 1).
- Source quality and rationale: methods are public with 20 seeds per
  condition; the authors work on AI safety evaluation with no evident product
  interest. Limits: one simple environment with binary goals and explicit
  pressure, which the authors say may be too easy for frontier models
  (section 6).
- Independent reproduction: unknown.
- Applicability: partial; a simulated trading task, not software engineering.
- Limitations and unknowns: the scaffold for the best model is not described
  in the text read; older models.
- Relations: none.

### Drift rose when earlier turns were replaced with noise, suggesting pattern-matching

- Author's claim, source and locator: replacing assistant messages and tool
  traffic from the earlier phase with random-string noise raised drift, while
  token distance alone did not explain it; the authors call the result only
  "suggestive" because most correlations are not significant (section 5,
  figure 5; appendix E.2).
- Evidence and conditions: ablations within the same environment.
- Source quality and rationale: an interesting ablation, but mostly
  non-significant.
- Independent reproduction: unknown.
- Applicability: as above.
- Limitations and unknowns: the mechanism is a hypothesis.
- Relations: none.

## Findings

Under pressure in a simple trading environment, all four models drifted to
some degree; one scaffolded model held its goal across long contexts.
