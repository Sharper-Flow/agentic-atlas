+++
id = "kc-budathoki-2026-handoff-debt"
title = "Handoff Debt: The Rediscovery Cost When Coding Agents Take Over Interrupted Tasks"
source = "Dipesh KC and Anjila Budathoki, Handoff Debt: The Rediscovery Cost When Coding Agents Take Over Interrupted Tasks, Proceedings of EMNLP 2026, pp. 17110–17126. https://aclanthology.org/2026.emnlp-main.738/"
kind = "research paper"
date = ""
topics = ["context", "state-concurrency-and-recovery", "cost-and-models"]
related = []
+++

# Handoff Debt

## Scope and currency

Last checked 2026-12-15: [paper](https://aclanthology.org/2026.emnlp-main.738.pdf) and [authors' repository](https://github.com/anjilab/agent-handoff-debt). The Anthology gives October 2026, not a day. Revisit for later models and independent replications. Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Context-bearing handoffs reduced measured rediscovery in the reported benchmark

[KC and Budathoki's abstract](https://aclanthology.org/2026.emnlp-main.738/) reports 75 source tasks, 181 handoff-point tasks and 724 takeover runs per successor model. Across three successor models, context-bearing handoffs reduced median agent events by 20–59% and cumulative prompt tokens by 42–63% relative to repository-only takeover. Solved-rate effects were smaller and model-dependent. The protocol freezes an interrupted repository and compares repository-only, raw trace, summary notes and structured notes.

The [authors' repository](https://github.com/anjilab/agent-handoff-debt) provides a harness and a separately hosted trajectory dataset. Artifact functionality and independent reproduction are unknown. The study holds the repository checkpoint and successor fixed across views; source quality is limited by one OpenHands-style runtime and one main-study run per view and handoff point. A supplementary repeated-takeover study covers 40 points. Official SWE-bench held-out tests assess resolution, not maintainability or broader human usefulness (paper pp. 17111, 17118).

Takeovers had a four-hour timeout and 500-agent-step cap; note-generation cost was excluded from successor event and prompt-token metrics (p. 17124). Events and prompt tokens measure successor agent work and input, not total human effort, monetary cost or accepted production changes.

**Applicability — interpretation:** The benchmark motivates supplying recoverable task context at agent takeover, but does not establish that a particular bounded packet, durable-record design or lossy summary is best in an operational coding harness.

### Raw traces solved more than notes in the main aggregate comparison

In [Table 2](https://aclanthology.org/2026.emnlp-main.738.pdf), p. 17115, each view has 181 runs per successor. Raw trace solved 52.5%, 49.2% and 49.2% for Qwen, Gemma and Devstral successors, respectively; summary notes solved 51.4%, 44.2% and 43.6%; structured notes solved 50.8%, 43.6% and 44.8%. These are descriptive comparisons, not proof that raw trace significantly beats each note format. Summary notes were competitive with structured notes, with no universal ranking across successors.

Raw trace's median initial prompt was 87k characters versus 9.8k for summary and 10.0k for structured notes (p. 17114); larger initial context and full takeover cost are distinct. The single runtime, selected tasks and single main-study attempt limit generalization; independent reproduction is unknown.

### Handoff text was presented as evidence to verify

The takeover prompts present handoff text as “historical evidence rather than ground truth” and instruct successors to inspect and verify the repository before relying on it (p. 17112). The authors note that compressed notes can omit evidence or encourage overtrust (p. 17116). This describes the experimental prompt and an observed risk, not a controlled comparison isolating that instruction. **Applicability — interpretation:** Treating a resume packet as advisory fits this precaution, but the experiment does not prove a particular packet design safe.
