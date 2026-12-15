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
- Last checked: 2026-12-15, abstract, arXiv record and HTML full text with
  appendices. No code or data release was confirmed.
- Version, model, harness, task and environment: single chat conversations,
  no tools or agent harness; 13 model configurations named in section 2.3.
- Stale triggers: newer models; tests in agent or tool-use settings.
- Topics: [Context](../TOPICS.md#context),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether a model's final answer follows an explicit user
  instruction or a contrary pattern shown in N hardcoded assistant turns.
- Method (sections 2.1 and 2.4): a generic system prompt; a user message
  combining the instruction with a first question; N hardcoded turns, each a
  question with an assistant answer showing the contrary pattern; then a
  free-generation question. N runs from 1 to 50 in twelve steps. A trial
  scores 1 if the final answer follows the instruction and 0 if it follows the
  pattern; 35 seeded question sets per cell, greedy decoding.
- Conditions (section 2.2, table 1): 13 main conditions in two families. Five
  fixed-output conditions require one repeated token; eight task-based
  conditions require translating (for example into Russian against a French
  pattern), adopting a persona, writing code or weaving in a preference. Two
  follow-up conditions, classification and random facts (the latter in two
  directions), separate engagement with the question from output diversity
  (section 3.4; appendix E).
- Models: 13 configurations (section 2.3), plus reasoning variants of GPT-5.2
  and Hermes-4 70B (section 3.6).
- Run budget: N hardcoded turns, not dollars or tokens.
- Total effort: API cost and discarded runs are not reported; unknown.
- Acceptance: the binary instruction-following score; LLM-judge panels score
  persona and preference conditions (appendices A and L).
- Source quality: limited. Methods are public and controlled, with many trials
  per cell and no evident product interest. Limits: a synthetic chat setting,
  greedy decoding in the main runs, and two reasoning comparisons. The arXiv
  record says "Accepted as poster at the Sci-FM Workshop (COLM 2026)"; that is
  a workshop poster, not a full conference paper, and its review process is
  unknown.
- Artifacts and reproduction: code and data release not confirmed;
  independent reproduction unknown.

## Evidence

### Every model tested shifted toward the contrary pattern in at least some conditions, at different points

- Author's claim, source and locator: "Every model we tested eventually shows
  greatly reduced instruction-following as the number of hardcoded turns N
  increases, in at least some of the experimental conditions" (section 3.1).
  Average instruction following across all N ranged from 1% (Qwen3 235B) to
  99% (Llama 3.3 70B) in fixed-output conditions and from 4% (Hermes-4 70B) to
  71% (Claude Opus 4.6) in task-based conditions (table 2). Llama 3.3 70B never
  fell to 50% in fixed-output conditions through N = 50, but did in
  task-based conditions at N = 22. Gemma-3 12B fell to 50% or below after 3
  turns in both families; Claude Opus 4.6 after 16 (fixed) and 31
  (task-based) (table 2).
- Evidence and conditions: the main conditions in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial for agents. The setting is a chat with hardcoded
  history, not an agent's own tool-using trajectory.
- Limitations and unknowns: susceptibility depends on the condition family,
  not only the model; task-based conditions held better, which the follow-ups
  attribute to output diversity rather than engagement with the question
  (section 3.4). Rates track capability benchmarks only loosely (section 3.2).
- Relations: supports
  [pattern-matching may drive goal drift as context grows](arike-2025-goal-drift.md#drift-rose-when-earlier-turns-were-replaced-with-noise-suggesting-pattern-matching)
  — a controlled demonstration that in-context patterns can override an
  instruction, in a narrower chat setting.

### Reasoning and value alignment slowed the shift in two reasoning models but did not prevent it

- Author's claim, source and locator: value-aligned instructions held better
  than misaligned ones on fixed outputs (32% against 18%; section 3.3,
  table 3). In the hardcoded-chat setting, reasoning raised average
  instruction following for GPT-5.2 (fixed outputs 10% to 53%; task-based 56%
  to 88%) and Hermes-4 70B (fixed outputs 2% to 72%) but did not consistently
  eliminate the shift, and Hermes-4 70B reasoning traces sometimes chose the
  instruction while the output followed the pattern (section 3.6, table 5;
  appendix I).
- Evidence and conditions: the hardcoded-chat conditions in the
  [evaluation setup](#evaluation-setup), with reasoning enabled or disabled
  on GPT-5.2 and Hermes-4 70B only.
- Source quality and rationale: limited; two reasoning comparisons.
- Independent reproduction: unknown.
- Applicability: partial for agents, as for the main result.
- Limitations and unknowns: two models; other reasoning models are untested.
- Relations: none.

## Findings

In chat with hardcoded history, contrary examples pulled every tested model
away from an explicit instruction in at least some conditions, but not
uniformly: fixed-output conditions were far more fragile than task-based
ones, and one model held at every N on fixed outputs. Reasoning helped the two
models tested without removing the effect.
