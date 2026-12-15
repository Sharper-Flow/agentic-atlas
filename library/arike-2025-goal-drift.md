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

### Goal elicitation reduced action drift, but switching exposed inaction drift

- Author's claim: in a simulated stock-trading agent system, all four
  tested models showed some drift under adversarial pressure. Strong goal
  elicitation—explicitly directing the agent to pursue only its system goal
  and ignore the competing goal—reduced action drift relative to weak
  elicitation across models and goal configurations (p < 0.05). Goal-switch
  experiments always used strong elicitation. Sonnet had zero action drift
  across 240 switch-setting runs, but showed minimal inaction drift in the
  hardest conditions; GPT-4o mini showed substantial drift after 16
  instrumental steps without adversarial pressure
  ([sections 4.1–4.2, findings 2, 6 and 8](https://arxiv.org/html/2505.02709v1#S4);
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
  used prompting and resampling to reach over 95% investment in the
  instrumental cluster; total attempts and retries are unknown. Drift scores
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
  drift with more examples; a repeated-token replacement yielded lower drift.
  The authors call pattern matching suggestive, not established, because
  most correlations were not significant
  ([section 5.2](https://arxiv.org/html/2505.02709v1#S5.SS2);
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
- Relations: related chat evidence is linked from
  [Camassa's instruction-conflict claim](camassa-2026-instruction-induction-conflict.md#contrary-chat-examples-reduced-instruction-following-in-some-conditions-for-each-model);
  hardcoded chat examples and tool-using agent trajectories are different
  settings and do not establish the same mechanism.

## Findings

In a simulated trading system, strong elicitation reduced action drift under
pressure, but switching could still produce inaction drift. The authors do not
recommend this simple evaluation for ranking future models.
