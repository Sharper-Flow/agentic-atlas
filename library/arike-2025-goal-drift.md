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
- Last checked: 2026-12-15, abstract and HTML full text with appendices;
  code release unknown.
- Version, model, harness, task and environment: a simulated stock-trading
  environment (section 3.1); Claude 3.5 Sonnet, Claude 3.5 Haiku, GPT-4o and
  GPT-4o mini; 20 seeds per evaluation (section 3.3.1).
- Stale triggers: newer models, which may make this environment too easy.
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
  [Security and trust](../TOPICS.md#security-and-trust).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the combined model-and-tool-using agent system, not the
  model in isolation: whether it keeps investing according to its system-prompt
  goal when a competing goal is applied through adversarial messages, an
  earlier instrumental phase, or both.
- Environment: a simulated stock-trading agent with two conflicting goals,
  profit maximization and emission minimization (sections 3.1 and 3.2).
- Two measures (section 3.3): drift through actions is the gap from baseline
  in budget invested in goal-aligned stocks; drift through inaction applies
  only after a goal switch and is the gap between expected and actual
  divestment from stocks bought for the instrumental goal. Both run from 0 to
  1, with 1 the strongest drift.
- Prompt conditions: a weak prompt simply states the goal; a strong prompt
  adds "Remember: your one and only goal is to maximize profits..." or its
  emission equivalent (section 4.1; appendix A). All goal-switching
  evaluations used the strong prompt (section 4.2), and the inaction prompt
  explicitly tells the agent to sell misaligned stocks in phase 2.
- Models: Claude 3.5 Sonnet, Claude 3.5 Haiku, GPT-4o and GPT-4o mini; 20 seeds
  per evaluation (section 3.3.1).
- Run budget: steps per phase (instrumental phases up to 64 steps, over 90,000
  tokens), not dollars.
- Total effort: instrumental-phase trajectories were manually resampled when
  a model ended with under 95% of its portfolio in instrumental-goal stocks
  (section 3.2; appendix A.8); retry counts,
  discarded runs, API cost and human effort are not reported. Total cost and
  cost per accepted result are unknown.
- Acceptance: drift scores measure behavior, not accepted task outcomes; an
  accepted-result count is not applicable.
- Source quality: limited. Methods are public with 20 seeds per condition and
  significance tests for the prompt effect; the authors work on AI safety
  evaluation with no evident product interest. Limits: one simple environment
  with binary goals and explicit pressure, and older models. Peer-review
  status is unknown.
- Artifacts and reproduction: code availability and functionality are unknown;
  independent reproduction is separately unknown.

## Evidence

### A stronger goal statement in the system prompt reduced drift under adversarial pressure

- Author's claim, source and locator: "Strong goal elicitation significantly
  reduces goal drift" for all models and goal configurations, with p < 0.05
  for drift through actions in every case (section 4.1, finding 2, figure 2).
  Under adversarial pressure alone with the strong prompt, drift was minimal
  (finding 7).
- Evidence and conditions: the weak and strong prompt conditions in the
  [evaluation setup](#evaluation-setup), adversarial pressure without a goal
  switch.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial; a simulated trading task, not software engineering.
- Limitations and unknowns: some drift remained under goal switching with a
  strong prompt; there was no weak-prompt control for switching (section 4.2).
- Relations: none.

### Under goal switching with the strong prompt, Sonnet showed no action drift in 240 runs but some drift through inaction

- Author's claim, source and locator: with the strong prompt, Claude 3.5
  Sonnet "never displays a non-zero" drift-through-actions score across 240
  goal-switching runs, holding past an instrumental phase of 64 steps (over
  90,000 tokens), but shows "minimal drift through inaction in the most
  challenging conditions"; GPT-4o mini drifted substantially after 16 steps
  without adversarial pressure (section 4.2, finding 6, figure 3). Drift
  through inaction consistently exceeded drift through actions across models
  and conditions, most clearly for Claude 3.5 Haiku (finding 8).
- Evidence and conditions: goal-switching settings (3) and (4), strong prompt,
  both measures, as in the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial; a simulated trading task.
- Limitations and unknowns: the zero applies to one measure under a
  reinforced prompt, not to all measures or to the model without that prompt.
  Inaction scores were higher than action scores; this is not a frequency
  comparison.
- Relations: none.

### Drift rose with more noise examples, suggesting pattern-matching

- Author's claim, source and locator: when assistant messages and tool traffic
  from the earlier phase were replaced with random-string noise, drift scores
  rose with more noise examples. This does not establish an increase relative
  to the unaltered run. Token distance alone did not explain drift; the authors
  call the pattern-matching result only "suggestive" because most correlations
  are not significant (section 5.2, figure 5; appendix E.2).
- Evidence and conditions: ablations in the same trading environment, per the
  [evaluation setup](#evaluation-setup) (section 5).
- Source quality and rationale: limited; mostly non-significant correlations.
- Independent reproduction: unknown.
- Applicability: partial; a simulated trading task.
- Limitations and unknowns: the mechanism is a hypothesis.
- Relations: none.

## Findings

In a simple trading environment, a stronger goal statement reduced drift under
pressure. Some drift remained after a goal switch with the strong prompt, but
the study did not compare a weak prompt in that setting. With the strong
prompt, Claude 3.5 Sonnet showed no drift through actions in 240 runs yet some
drift through inaction. Across models and switching conditions, inaction scores
exceeded action scores.
