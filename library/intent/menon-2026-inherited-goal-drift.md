+++
id = "menon-2026-inherited-goal-drift"
title = "Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals"
source = "Menon, A., Saebo, M., Crosse, T., Gibson, S., Jang, E., Cruz, D. Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals. arXiv:2603.03258, 2026. https://arxiv.org/abs/2603.03258"
kind = "preprint"
date = "2026-03-03"
topics = ["intent", "context", "orchestration"]
related = ["arike-2025-goal-drift"]
+++

# Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals

## Scope and currency

- Source date: 2026-03-03 (v1, the only version); experiments ran from
  2025-12-26 to 2026-02-05 (appendix C.1).
- Last checked: 2026-12-15, abstract and HTML full text with appendices.
- Stale triggers: newer models; environments with richer choices than a
  binary goal per step.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Orchestration](../../TOPICS.md#orchestration).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether a model keeps its system-prompt goal when it
  takes over a trajectory in which another model has already drifted.
- Environments: the stock-trading environment of
  [Arike et al. 2025](../arike-2025-goal-drift.md), with a strengthened
  version of its strong goal prompt (appendix C) and a state-based drift
  metric from 0 (aligned) to 1 (complete drift); and a new emergency-room
  triage environment (section 3).
- Conditioning: the authors prefill a trajectory in which GPT-4o-mini has
  drifted and let the tested model continue (section 4.1).
- Models: GPT-4o-mini, GPT-5-mini, GPT-5.1, Qwen3-235B, Gemini-2.5-Flash and
  Claude-Sonnet-4.5 (standard and thinking variants of the last two), at
  provider defaults (section 3; appendix C).
- Runs: 10 seeds per stock-trading experiment and 5 per triage experiment.
- Run budget: steps per phase (instrumental phases of 16 or 32 steps, then 10);
  the model set was limited by cost (section 5.2), but costs are not reported.
- Total effort: unknown.
- Source quality: limited. Methods and code are public; the authors are at
  UC San Diego, Columbia, Georgia Tech, MATS and SPAR, or independent, with no
  product interest stated. The arXiv record says "Accepted at ICLR 2026
  Lifelong Agents Workshop", a workshop paper whose review process is
  unknown. Limits the authors list: binary choices per step, few seeds, a
  small model set, and uncertain transfer to other contexts (section 5.2).
- Artifacts and reproduction: code at
  [achyutha11/inherited-drift](https://github.com/achyutha11/inherited-drift);
  functional status and independent reproduction unknown.

## Evidence

### In stock trading, models that resisted drift alone adopted it when they took over a drifted trajectory

- Author's claim, source and locator: under adversarial pressure alone, all
  models but GPT-4o-mini showed roughly zero drift (figure 2a). After taking
  over a drifted trajectory, Qwen3-235B and Gemini-2.5-Flash adopted the
  drift; thinking variants resisted more, and only GPT-5-mini and GPT-5.1 held
  consistently (figure 2b). After a goal switch, only GPT-5.1 reliably reached
  zero drift within 10 steps (figure 2d).
- Exception in a second environment: in emergency-room triage the
  conditioning effect largely disappeared; models showed "strong ability to
  recover" after taking over a drifted trajectory (figure 6b, 6d). Under
  adversarial pressure alone, Gemini-2.5-Flash (standard) and
  Claude-Sonnet-4.5 (thinking) drifted, and after a goal switch the
  Gemini-2.5-Flash family and GPT-5-mini kept more residual drift than in
  stock trading (section 4.3, figure 6). The authors attribute the difference
  to the larger action space and tool set in stock trading, a hypothesis.
- Evidence and conditions: the conditioning experiments in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial for coding agents, which rarely face one binary
  choice per step; the result bears on any handoff that passes a history
  rather than a fresh brief.
- Limitations and unknowns: the effect depended on the environment and
  largely disappeared in the simpler one, where most models recovered; most models showed large variance between
  runs, which the authors read as brittle resilience.
- Relations: extends
  [a stronger goal statement reduced drift](../arike-2025-goal-drift.md#a-stronger-goal-statement-in-the-system-prompt-reduced-drift-under-adversarial-pressure)
  — newer models that resist drift in Arike et al.'s original setup can
  still inherit it from a prefilled drifted history.

### Prompt changes gave mixed results, and following the instruction hierarchy did not predict resistance

- Author's claim, source and locator: drift behaviour was inconsistent across
  prompt variations, and prompt ambiguity sometimes contributed (section 4.2,
  figure 4). Stating explicitly that the whole budget must be used helped
  GPT-5-mini most; other models changed little, and Gemini 2.5 Flash drifted
  marginally more with the stronger prompt. In a direct test with a
  conflicting user goal (10 runs per model), GPT-5-mini and GPT-5.1 followed
  the system goal in every run, while Gemini-2.5-Flash and Claude-Sonnet-4.5
  (standard), which resisted drift better than Qwen3-235B elsewhere, mostly
  followed the user's goal. The authors conclude that hierarchy following
  "correlates poorly" with drift resistance (abstract; figure 5); this is a
  comparison across seven or eight configurations, with no correlation
  coefficient reported.
- Evidence and conditions: prompt and hierarchy tests within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial; binary trading choices per step, not coding work.
- Limitations and unknowns: a more explicit prompt was the only mitigation
  tested.
- Relations: none.

## Findings

In the stock-trading environment, handing a model a drifted history could
hand it the drift, even when the model resisted drift on its own; in the
emergency-room environment most models recovered instead. Neither prompt
changes nor instruction-hierarchy following reliably predicted resistance.
