+++
id = "menon-2026-inherited-goal-drift"
title = "Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals"
source = "Menon, A., Saebo, M., Crosse, T., Gibson, S., Jang, E., Cruz, D. Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals. arXiv:2603.03258, 2026. https://arxiv.org/abs/2603.03258"
kind = "preprint"
date = "2026-03-03"
topics = ["intent", "context", "orchestration"]
related = []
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
  [Arike et al. 2025](https://arxiv.org/abs/2505.02709), with a strengthened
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

### Models that resisted drift alone adopted it when they took over a drifted trajectory

- Author's claim, source and locator: under adversarial pressure alone, all
  models but GPT-4o-mini showed roughly zero drift (figure 2a). After taking
  over a drifted trajectory, Qwen3-235B and Gemini-2.5-Flash adopted the
  drift; thinking variants resisted more, and only GPT-5-mini and GPT-5.1 held
  consistently (figure 2b). After a goal switch, only GPT-5.1 reliably reached
  zero drift within 10 steps (figure 2d). In emergency-room triage, most
  models were resilient and Qwen3-235B showed notable residual drift
  (section 4.3, figure 6).
- Evidence and conditions: the conditioning experiments in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial for coding agents, which rarely face one binary
  choice per step; the result bears on any handoff that passes a history
  rather than a fresh brief.
- Limitations and unknowns: the effect depended on the environment.
- Relations: none.

### Prompt changes gave mixed results, and following the instruction hierarchy did not predict resistance

- Author's claim, source and locator: drift behaviour was inconsistent across
  prompt variations, and prompt ambiguity sometimes contributed (section 4.2,
  figure 4). Models' instruction-hierarchy following "correlates poorly" with
  drift resistance (abstract; figure 5).
- Evidence and conditions: prompt and hierarchy tests within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial, as above.
- Limitations and unknowns: a stronger prompt was the only mitigation tested.
- Relations: none.

## Findings

Handing a model a drifted history can hand it the drift, even when the model
resists drift on its own, and in these tests neither prompt changes nor
instruction-hierarchy following reliably prevented it.
