+++
id = "liu-2024-lost-in-the-middle"
title = "Lost in the Middle: How Language Models Use Long Contexts"
source = "Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., Liang, P. Lost in the Middle: How Language Models Use Long Contexts. Transactions of the Association for Computational Linguistics 12:157–173, 2024. DOI 10.1162/tacl_a_00638. https://aclanthology.org/2024.tacl-1.9/"
kind = "peer-reviewed paper"
date = ""
topics = ["context", "cost-and-models"]
related = ["hong-2025-context-rot"]
+++

# Lost in the Middle: How Language Models Use Long Contexts

## Scope and currency

- Source date: TACL volume 12, 2024; exact day unknown, so `date` is empty.
- Last checked: 2026-12-15, abstract and bibliographic record on the ACL
  Anthology. The full text was not re-read for this record.
- Version, model, harness, task and environment: language models available
  when the study ran (2023); multi-document question answering and key-value
  retrieval. Results for current models are unknown from this source.
- Stale triggers: evaluations of newer long-context models that find no
  position effect.
- Topics: [Context](../TOPICS.md#context),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Performance falls when relevant information sits in the middle of a long input

- Author's claim, source and locator: "performance is often highest when
  relevant information occurs at the beginning or end of the input context,"
  and degrades when it sits in the middle (abstract).
- Evidence and conditions: controlled experiments that move the position of
  the relevant document or key within the input, on multi-document question
  answering and key-value retrieval.
- Source quality and rationale: strong for the tested models and tasks;
  peer-reviewed with a controlled design.
- Independent reproduction: the broader length and position effect is widely
  reported since, for example by
  [Chroma's context rot report](hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks),
  but that report tests length and distractors rather than repeating this
  design; no direct replication was checked for this record.
- Applicability: partial for coding agents; the tasks are retrieval and
  question answering, not software engineering, and the models are older.
- Limitations and unknowns: model-dependent; whether the U-shaped pattern holds
  for current models in agent harnesses is unknown here.
- Relations: none.

## Findings

Position within a long input mattered for the models tested; how much it
matters for current agents is an open question.
