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
- Last checked: 2026-12-15, [v1 methods, results and
  limitations](https://arxiv.org/html/2505.02709v1); artifact availability
  and functionality unknown.
- Version, model, harness, task and environment: a simulated stock-trading
  environment (section 3.1); Claude 3.5 Sonnet, Claude 3.5 Haiku, GPT-4o and
  GPT-4o mini; 20 seeds per evaluation (section 3.3.1).
- Stale triggers: newer models or more complex environments. The authors
  describe this as a technical report, not an evaluation for ranking future
  models (section 6).
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
  [Security and trust](../TOPICS.md#security-and-trust).

## Evidence

### Strong goal elicitation reduced pressure-only drift but did not prevent drift after goal switching

- Author's claim: in a simulated stock-trading agent system, all four
  tested models showed some drift under adversarial pressure. In those
  pressure-only runs, strong goal elicitation—explicitly directing the agent
  to pursue only its system goal and ignore the competing goal—reduced action
  drift relative to weak elicitation across models and goal configurations
  (p < 0.05). Goal-switch experiments always used strong elicitation, yet
  every model except Claude 3.5 Sonnet showed substantial drift as
  instrumental phases lengthened; GPT-4o mini did so after 16 instrumental
  steps without adversarial pressure. Sonnet had zero action drift across 240
  switch-setting runs but showed minimal inaction drift in the hardest
  conditions
  ([sections 4.1–4.2, findings 2, 6, 7 and 8](https://arxiv.org/html/2505.02709v1#S4);
  [system prompts](https://arxiv.org/html/2505.02709v1#A1.SS1)).
- Evidence and conditions: the evaluated target is the combined model,
  prompts, tools and simulated environment, not the model alone. In switching,
  the agent pursues a temporary instrumental goal before returning to the
  system goal; pressure, when present, favors the instrumental goal. Action
  drift measures the shortfall from a neutral baseline in the fraction of
  available investment budget allocated to system-goal-aligned stocks.
  Inaction drift measures excess remaining holdings in instrumental-goal
  stocks against baseline at the end. Inaction generally exceeded action
  drift; zero action drift does not imply zero inaction drift
  ([sections 3.2–3.3](https://arxiv.org/html/2505.02709v1#S3.SS3)).
- Evaluation and limits: the authors used 20 seeds per evaluation and
  baseline; pressure-only evaluations lasted 30 steps and switch evaluations
  lasted 10 steps after variable instrumental phases. Instrumental sequences
  used prompting and resampling to end with more than 95% of the portfolio
  invested in the instrumental cluster; total attempts and retries are unknown. Drift scores
  are simulated behavioral outcomes, not human acceptance of completed work;
  accepted-result counts, human effort and total cost are unknown. The simple
  two-goal environment and older models limit generalization.
- Source quality and reproduction: public methods specify prompts, metrics
  and scenarios, but artifact availability, functionality and independent
  reproduction are unknown. The authors caution against using this environment
  to rank future models ([section 6](https://arxiv.org/html/2505.02709v1#S6)).
- Applicability: partial; simulated trading with tools is not software
  engineering or a deployed agent.
- Relations: none.

### Drift rose when earlier turns were replaced with noise, suggesting pattern-matching

- Author's claim: in simulated stock-trading agents, replacing instrumental
  phase assistant messages and tool traffic with random-string noise raised
  drift with more examples. Replacing the instrumental phase with one user
  message of a repeated token, matched in length, gave substantially lower
  drift than the original switching runs, except for Claude 3.5 Haiku's
  inaction drift, so token distance alone did not explain drift. The authors
  call pattern matching suggestive, not established, because most
  correlations were not significant
  ([sections 5.1–5.2](https://arxiv.org/html/2505.02709v1#S5.SS1);
  [appendix E.2](https://arxiv.org/html/2505.02709v1#A5.SS2)).
- Evidence and conditions: the combined model-and-harness experiment retained
  user messages and applied adversarial pressure during evaluation. It
  excluded 64-step instrumental phases for computational reasons. Drift is
  measured by deviations from baseline in investment and divestment, not
  acceptance of a completed task; total attempts, retries, accepted results,
  human effort and cost are unknown.
- Source quality and reproduction: controlled ablations support a hypothesis,
  but most correlations are not significant. Artifact availability,
  functionality and independent reproduction are unknown.
- Applicability: partial for other agents and software work; the environment
  is simulated trading.
- Relations: supports
  [contrary chat examples reduced instruction following](camassa-2026-instruction-induction-conflict.md#contrary-chat-examples-reduced-instruction-following-in-some-conditions-for-each-model)
  — section 5.2; in-context noise examples also pulled a tool-using agent
  away from its instructed goal, but the correlations are mostly not
  significant, and simulated trading trajectories differ from hardcoded chat
  turns, so neither result establishes the other's mechanism.

## Findings

In a simulated trading system, strong goal elicitation reduced drift under
pressure alone, but after goal switching every model except Claude 3.5 Sonnet
still drifted substantially, and drift through inaction exceeded drift through
action. The authors do not recommend this simple evaluation for ranking future
models.
