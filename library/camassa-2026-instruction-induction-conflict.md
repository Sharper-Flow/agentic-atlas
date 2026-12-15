+++
id = "camassa-2026-instruction-induction-conflict"
title = "Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs"
source = "Camassa, C., Shiller, D. Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs. arXiv:2605.20382, v3 2026-09-01. https://arxiv.org/abs/2605.20382"
kind = "preprint"
date = "2026-05-19"
topics = ["context", "cost-and-models"]
related = ["arike-2025-goal-drift"]
+++

# Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs

## Scope and currency

- Source date: v1 2026-05-19; this record uses v3, revised 2026-09-01.
- Last checked: 2026-12-15, abstract and HTML full text up to the discussion.
  The limitations paragraph, later appendices and any code release were cut
  off and are unknown.
- Version, model, harness, task and environment: single chat conversations,
  no tools or agent harness; 13 model configurations named in section 2.3.
- Stale triggers: newer models; tests in agent or tool-use settings.
- Topics: [Context](../TOPICS.md#context),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Repeated contrary examples in history erode instruction following in every model tested

- Author's claim, source and locator: a user instruction is followed by N
  hardcoded assistant turns showing a different pattern (N from 1 to 50,
  greedy decoding, 35 question sets per cell). Average instruction following
  ranged from 1% to 99% across models, and all models shift toward copying
  the pattern, at different points (abstract; section 2; table 2). For
  example, Gemma-3 12B fell to 50% or below after 3 examples, Claude Opus 4.6
  after 16 on fixed outputs and 31 on task outputs, and Llama 3.3 70B averaged
  99% on fixed outputs (table 2).
- Evidence and conditions: 13 main conditions and three follow-ups,
  including the Russian-versus-French condition; a trial scores 1 if the final
  answer follows the instruction and 0 if it follows the pattern.
- Source quality and rationale: methods are public and controlled, with many
  trials per cell; no evident product interest. Limits: synthetic chat
  setting, greedy decoding in the main runs (T = 1 in appendix K), and no
  peer review yet.
- Independent reproduction: unknown; code and data release not confirmed.
- Applicability: partial for agents. The setting is a chat with hardcoded
  history, not an agent's own tool-using trajectory.
- Limitations and unknowns: rates track capability benchmarks only loosely
  (section 3.2), so the effect cannot be predicted from benchmark scores.
- Relations: supports
  [pattern-matching may drive goal drift as context grows](arike-2025-goal-drift.md#drift-rose-when-earlier-turns-were-replaced-with-noise-suggesting-pattern-matching)
  — a controlled demonstration that in-context patterns can override an
  instruction, in a narrower chat setting.

### Reasoning and value alignment slow the erosion but do not prevent it

- Author's claim, source and locator: value-aligned instructions held better
  than misaligned ones on fixed outputs (32% against 18%; section 3.3,
  table 3). Reasoning raised averages (GPT-5.2 from 10% to 53% fixed; Hermes-4
  70B from 2% to 72%) but did not prevent the failure, and reasoning traces
  sometimes diverged from the output (section 3.6, table 5; appendix I).
- Evidence and conditions: as above; reasoning tested on two models only.
- Source quality and rationale: as above, with a narrower sample for reasoning.
- Independent reproduction: unknown.
- Applicability: partial, as above.
- Limitations and unknowns: two reasoning models.
- Relations: none.

## Findings

In chat, contrary examples accumulating in history pull every tested model
away from an explicit instruction, at model-specific rates.
