+++
id = "jaroslawicz-2025-ifscale"
title = "How Many Instructions Can LLMs Follow at Once?"
source = "Jaroslawicz et al., How Many Instructions Can LLMs Follow at Once? arXiv:2507.11538v1, 2025-07-15. https://arxiv.org/html/2507.11538v1"
kind = "preprint"
date = "2025-07-15"
topics = ["context"]
related = ["advance-governance-transfer-screen", "concord-instruction-effectiveness", "zhang-2026-agent-rules", "charcoal-communicating-with-agents", "charcoal-agent-rules"]
+++

# How Many Instructions Can LLMs Follow at Once?

## Scope and currency

The [v1 paper](https://arxiv.org/html/2507.11538v1) was checked 2026-12-17.
Revisit for later versions, models, tasks and independent replication.
Topic: [Context](../TOPICS.md#context).
[Advance](advance/governance/transfer-screen.md#instruction-count-effects-do-not-establish-a-universal-file-size-effect)
and [Concord](concord/instruction-effectiveness.md#instruction-volume-and-position-have-task-specific-evidence),
as well as Charcoal's [communication](charcoal/02-communicating-with-agents.md#tone-and-reasoning-rituals-do-not-reliably-transfer)
and [agent rules](charcoal/09-agent-rules.md#keep-weaker-models-focused-on-local-constraints)
reports, describe this same study, not separate replications.

## Evidence

### Keyword inclusion declined at high instruction counts in report generation

In [sections 3–4](https://arxiv.org/html/2507.11538v1#S3), Jaroslawicz et al.
asked models to write business reports while including exact business terms.
They sampled 10–500 terms at increments of 10 over five seeds, used OpenRouter
defaults and high reasoning effort where applicable, and retried refusals,
keyword lists and reports failing a model coherence check. A deterministic
pattern match scored individual included terms; it did not require every term
for a report to count as a success.

At 500 instructions, [Appendix A](https://arxiv.org/html/2507.11538v1#A1)
reports mean term-inclusion accuracy of 68.9% for gemini-2.5-pro-preview and
6.7% for llama-4-scout. The paper describes 20 models; its table also lists
reasoning configurations separately. These are shares of terms, not shares of
perfect reports. The benchmark does not test coding agents, file length or
complex project rules. The narrow synthetic task and five seeds limit transfer;
the authors report the method and offer [artifacts](https://distylai.github.io/IFScale),
but artifact functionality and independent reproduction are unknown. Human
acceptance, effort and total cost per accepted report are not established.

This **qualifies** [Zhang et al.'s coding-rule count result](zhang-2026-agent-rules.md#no-decline-appeared-across-tested-rule-counts):
the tasks, instructions and metrics differ, so the findings do not contradict
one another or establish a universal safe count.
