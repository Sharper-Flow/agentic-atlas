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
- Evidence and conditions: controlled variations of input length with
  needle-question similarity, distractors and haystack structure held or
  varied; on LongMemEval, full inputs of about 113k tokens scored lower than
  focused inputs of about 300 tokens.
- Source quality and rationale: moderate; methods and code are public, but
  the authors are a retrieval vendor with an interest in the result.
- Independent reproduction: artifacts available (code at
  [chroma-core/context-rot](https://github.com/chroma-core/context-rot) and
  data via a linked folder); functional status and independent re-runs unknown.
- Applicability: partial; retrieval and recall tasks, not multi-step coding.
- Limitations and unknowns: the authors say the evaluation "is not exhaustive
  of real-world use cases"; it does not explain the mechanism or fully
  separate task difficulty from length.
- Relations: supports
  [performance falls when relevant information sits mid-context](liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input)
  — both find degradation with longer inputs; this report varies length and
  distractors rather than position, with newer models.

### Shuffled haystacks outperformed coherent ones

- Author's claim, source and locator: "Surprisingly, we find that structural
  coherence consistently hurts model performance"; shuffled haystacks gave
  better results across the models tested (haystack structure experiment).
- Evidence and conditions: the same needles placed in original versus shuffled
  surrounding text.
- Source quality and rationale: moderate, as above; a counter-intuitive result
  from one team.
- Independent reproduction: unknown.
- Applicability: unknown for structured engineering context such as code or
  specifications.
- Limitations and unknowns: no mechanism is offered.
- Relations: none.

## Findings

Longer inputs reduced reliability across all 18 models tested, and more
relevant, focused input helped. These are retrieval tasks, not agent work.
