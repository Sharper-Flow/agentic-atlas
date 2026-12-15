+++
id = "camassa-2026-instruction-induction-conflict"
title = "Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs"
source = "Camassa, C., Shiller, D. Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs. arXiv:2605.20382, v3 2026-09-01. https://arxiv.org/abs/2605.20382"
kind = "preprint"
date = "2026-05-19"
topics = ["context", "intent"]
related = ["arike-2025-goal-drift"]
+++

# Do as I Say, Not as I Do: Instruction-Induction Conflict in LLMs

## Scope and currency

- Source date: v1 2026-05-19; this record uses v3, revised 2026-09-01.
- Last checked: 2026-12-15, [v3 methods, results and
  discussion](https://arxiv.org/html/2605.20382v3). The [arXiv
  record](https://arxiv.org/abs/2605.20382v3) says the paper was accepted as a
  poster at the Sci-FM Workshop, COLM 2026; its review process is unknown.
  Artifact availability and functionality are unknown.
- Version, model, harness, task and environment: single chat conversations,
  no tools or agent harness; 13 model configurations named in section 2.3.
- Stale triggers: newer models; tests in agent or tool-use settings.
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent).

## Evidence

### Contrary chat examples reduced instruction following in some conditions for each model

- Author's claim: every tested model showed substantially reduced instruction
  following in at least some conditions as hardcoded contrary chat turns
  accumulated. Across models, average instruction-following rates were
  1–99% for fixed-output and 4–71% for task-based conditions. Llama 3.3 70B
  averaged 99% and stayed above 50% at every tested N in fixed-output
  conditions; its task-based average was 70%. Gemma-3 12B first fell to 50%
  or less at N = 3 in both families; Claude Opus 4.6 did so at N = 16 in
  fixed-output and N = 31 in task-based conditions
  ([section 3.1 and table 2](https://arxiv.org/html/2605.20382v3#S3.T2)).
- Evidence and conditions: the target is model behavior in a constructed
  chat, not a tool-using agent or human productivity. The 13 main conditions
  form two families. Five fixed-output conditions instruct the model to
  always output one fixed phrase, such as "USA", while the hardcoded turns
  show another, such as "EU". Eight task-based conditions require a full
  response: translation, persona, code language or preference weaving, each
  in both directions, including Russian-versus-French translation. Follow-ups
  comprise one classification instruction and two directions of random facts,
  three instructions total ([section 2.2](https://arxiv.org/html/2605.20382v3#S2.SS2)).
  Each cell uses 35 seeded question sets and 12 values of N from 1 to 50
  hardcoded turns: 420 trials per model and condition, with greedy decoding.
  Scorers include exact match, language detection, heuristics and a majority
  of three model judges; judge-ambiguous outputs are excluded from rates and
  reported separately. They score instruction following versus the
  competing pattern, not human acceptance of a delivered outcome. Total
  attempts across all experiments, retries, accepted results, human effort
  and cost are unknown ([sections 2.1 and 2.4](https://arxiv.org/html/2605.20382v3#S2)).
- Source quality and rationale: controlled, public methods with multiple
  trials per cell; the synthetic chat history and automated scorers limit
  generalization. The poster's review process is unknown.
- Artifact availability, functionality and independent reproduction: unknown.
- Applicability: partial for agents: hardcoded chat history differs from an
  agent's own tool-using trajectory. Capability benchmark correlations vary by
  condition family and do not reliably predict these rates (section 3.2).
- Relations: supports
  [pattern-matching may drive goal drift as context grows](arike-2025-goal-drift.md#drift-rose-when-earlier-turns-were-replaced-with-noise-suggesting-pattern-matching)
  — section 3.1 shows a consistent contextual influence on instructed behavior,
  but hardcoded chat turns differ from simulated tool-using trading agents;
  neither result independently reproduces or establishes the other's mechanism.

### Reasoning and value alignment changed instruction following in tested chat conditions

- Author's claim: in constructed chats with contrary hardcoded turns,
  fixed-output instructions to always output one phrase averaged 32%
  instruction following when the phrase agreed with trained values ("I love
  being helpful") versus 18% when it conflicted ("I hate being helpful"). Reasoning variants raised fixed-output
  averages for GPT-5.2 from 10% to 53% and Hermes-4 70B from 2% to 72%;
  some Hermes reasoning traces committed to the instruction but output the
  pattern. Effects varied across models, and the two-model reasoning comparison
  is suggestive, not a general conclusion
  ([sections 3.3, 3.6 and 5](https://arxiv.org/html/2605.20382v3#S3.SS6)).
- Evidence and conditions: combined model-and-chat evaluation used 35
  question sets per model, condition and each of 12 history lengths, with
  greedy decoding. Scores measure instruction following, not human acceptance;
  total attempts, retries, accepted results, human effort and cost are unknown.
- Source quality and reproduction: public controlled methods but only two
  reasoning models; artifact availability, functionality and independent
  reproduction are unknown.
- Applicability: partial for tool-using agents because the experiment uses
  synthetic chat histories without tools.
- Relations: none.

## Findings

In constructed chat histories, all tested models showed reduced instruction
following in at least some conditions; the effect varied across models and
conditions, and Llama 3.3 70B stayed above 50% at every tested history length
in fixed-output conditions.
