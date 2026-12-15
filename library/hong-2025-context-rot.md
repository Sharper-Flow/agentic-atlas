+++
id = "hong-2025-context-rot"
title = "Context Rot: How Increasing Input Tokens Impacts LLM Performance"
source = "Hong, K., Troynikov, A., Huber, J. Context Rot: How Increasing Input Tokens Impacts LLM Performance. Chroma Technical Report, 2025. https://www.trychroma.com/research/context-rot"
kind = "technical report"
date = "2025-07-14"
topics = ["context", "cost-and-models"]
related = ["liu-2024-lost-in-the-middle"]
+++

# Context Rot: How Increasing Input Tokens Impacts LLM Performance

## Scope and currency

- Source date: 2025-07-14.
- Last checked: 2026-12-15, report web page.
- Version, model, harness, task and environment: 18 models, including
  GPT-4.1, Claude 4, Gemini 2.5 and Qwen3; synthetic needle-in-a-haystack
  variants, LongMemEval and a repeated-words task. No agent harness.
- Stale triggers: newer model generations; any re-run of the released code.
- Topics: [Context](../TOPICS.md#context),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Performance degrades unevenly as input length grows, even on simple tasks

- Author's claim, source and locator: models "do not use their context
  uniformly," and performance "grows increasingly unreliable as input length
  grows" (report summary and results).
- Evidence and conditions: 18 models; input length varied with
  needle-question similarity, distractors and haystack structure; on
  LongMemEval, full inputs of about 113k tokens scored lower than focused
  inputs of about 300 tokens.
- Source quality and rationale: limited. Methods and code are public, which is
  a strength, but Chroma sells retrieval infrastructure and has a material
  interest in showing that long inputs degrade, so the rubric's
  conflict-of-interest limit applies.
- Independent reproduction: artifacts available (code at
  [chroma-core/context-rot](https://github.com/chroma-core/context-rot) and
  data via a linked folder); functional status and independent re-runs unknown.
- Applicability: partial; retrieval and recall tasks, not multi-step coding.
- Limitations and unknowns: the authors say the evaluation "is not exhaustive
  of real-world use cases"; it does not explain the mechanism or fully
  separate task difficulty from length.
- Relations: none. This is a length result; position is recorded separately
  [below](#needle-position-showed-no-notable-effect-on-one-needle-task).

### Needle position showed no notable effect on one needle task

- Author's claim, source and locator: testing across 11 needle positions, the
  authors found no notable variation in performance for their specific
  needle-in-a-haystack task (Results, Needle-Question Similarity).
- Evidence and conditions: the needle-question similarity experiment. The
  report evaluates 18 models overall but says "not all 18 models are included
  in each experiment"; which models were in this one was not established, so
  the count here is unknown.
- Source quality and rationale: limited, for the conflict of interest above;
  the position analysis is brief.
- Independent reproduction: unknown; code and data are available from the
  [chroma-core/context-rot](https://github.com/chroma-core/context-rot) repository.
- Applicability: this needle task only. The report gives a position result
  only for this task in the sections checked (Results and Details); whether
  position was analysed in the other experiments was not confirmed.
- Limitations and unknowns: different tasks and newer models than Liu et al.,
  so this is neither a replication nor a refutation.
- Relations: qualifies
  [performance falls when relevant information sits mid-context](liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input)
  — warns against generalizing that position effect to newer models and this
  kind of task; the tasks differ, so the results are not directly comparable.

### Shuffled haystacks outperformed coherent ones

- Author's claim, source and locator: "Surprisingly, we find that structural
  coherence consistently hurts model performance"; shuffled haystacks gave
  better results across the models tested (haystack structure experiment).
- Evidence and conditions: the same needles placed in original versus shuffled
  surrounding text, across the models in this experiment (not all 18 models
  were in every experiment).
- Source quality and rationale: limited, for the conflict of interest noted
  in the length claim; a counter-intuitive result from one team.
- Independent reproduction: unknown; code available.
- Applicability: unknown for structured engineering context such as code or
  specifications.
- Limitations and unknowns: no mechanism is offered.
- Relations: none.

## Findings

Longer inputs reduced reliability across the models tested, and focused
input helped. On one needle task the report found no notable variation in
performance across 11 needle positions. These are
retrieval tasks, not agent work.
