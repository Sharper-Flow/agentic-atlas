+++
id = "charcoal-elicitation-methods"
title = "Elicitation methods: turn an interview into checkable obligations"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md"
kind = "research synthesis"
date = ""
topics = ["intent", "verification"]
related = ["charcoal-constraints-by-role", "charcoal-research-and-elicitation-loops"]
+++

# Elicitation methods: turn an interview into checkable obligations

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Separate interviewing from specification writing

Charcoal describes Pocock’s interview skills as working through decisions whose prerequisites are settled, with numbered questions and suggested answers. Independent questions can share a round; the specification step consolidates answers rather than repeating the interview. These practitioner methods illustrate a process, not a controlled comparison of interview formats.

[Charcoal, lines 7–11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L7-L11); [grill-me](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grill-me/SKILL.md); [grilling](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md); [changelog](https://raw.githubusercontent.com/mattpocock/skills/main/CHANGELOG.md); [workflow](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md); [to-spec skill](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-spec/SKILL.md).

### Behavioral obligations mattered more than formatting

In Onagh and Nayebi’s experiment with 72 participants implementing Python tasks with an LLM, explicit invariants, negative requirements, edge cases and exception handling cut hidden-test failures by 47.2%. Lightweight structure alone cut failures by 8.7%. Charcoal checked the study. This supports reviewing the content of a specification, not requiring one syntax.

[Charcoal, lines 24–24](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L24-L24); [Onagh and Nayebi's](https://arxiv.org/pdf/2611.20195).

supports: [Implementers need the contract at the edit](12-constraints-by-role.md#implementers-need-the-contract-at-the-edit) — This quantifies the same experiment on explicit obligations, not an independent test of where to put them.

### Batch only independent questions

A reviewer report on CLARITI describes an 8B model matching GPT-5’s resolution rate with 41% fewer questions. Prism favored grouping independent questions and deferring dependent ones, but studied web intent. Charcoal recommends one question at a time when an answer changes the next options. No direct software comparison settles the batching choice.

[Charcoal, lines 26–26](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L26-L26); [CLARITI](https://arxiv.org/abs/2604.14624); [Prism](https://arxiv.org/abs/2601.08653).

### Pair an obligation with a counterexample

The same Onagh and Nayebi study reports 66.1% fewer invariant violations. Charcoal suggests concise system obligations in EARS form plus concrete Given/When/Then scenarios to surface disagreements. Example Mapping and Kiro illustrate formats. Neither a template nor one passing example proves a complete requirement set.

[Charcoal, lines 30–30](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L30-L30); [Onagh and Nayebi](https://arxiv.org/pdf/2611.20195); [Example Mapping](https://medium.com/@mattwynne/introducing-example-mapping-42ccd15f8adf); [EARS](https://ieeexplore.ieee.org/document/5328509); [Kiro](https://kiro.dev/docs/specs/feature-specs/requirements-first/).

### A narrower interview still needs review

Charcoal suggests a small question budget, explicit separation of facts from decisions and a tighter scaffold for weaker models. ClarifyCodeBench and CLARITI are reviewer reports, not evidence that coding strength predicts elicitation skill. Inspect the resulting specification rather than inferring understanding from orderly turns.

[Charcoal, lines 81–85](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L81-L85); [CLARITI](https://arxiv.org/abs/2604.14624); [ClarifyCodeBench](https://arxiv.org/abs/2607.00711).

extends: [Better questions did not guarantee better documents](08-research-and-elicitation-loops.md#better-questions-did-not-guarantee-better-documents) — The proposed review addresses answer loss but has not been tested as a remedy in that comparison.
