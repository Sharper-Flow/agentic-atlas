+++
id = "foxabbott-2026-ast-edits"
title = "Benchmarking AST-targeted code edits"
source = "Foxabbott, J. (Geometric AGI). Benchmarking AST-targeted code edits. 2026-04-02. https://www.geometric.so/research/ast-edits"
kind = "practitioner benchmark"
date = "2026-04-02"
topics = ["the-landscape", "cost-and-models"]
related = ["boluk-2026-harness-problem"]
+++

# Benchmarking AST-targeted code edits

## Scope and currency

- Source date: 2026-04-02. Last checked 2026-12-15. Code is linked from the post at [GeometricAGI/blog](https://github.com/GeometricAGI/blog); Atlas did not run it.
- Author interest: Geometric AGI proposes the AST-targeted format that scored best.
- Conditions: 29 Python editing tasks, each checked by a test suite, from one-line fixes in 100-line files to multi-site rewrites in 4,200-line files; seven edit formats; four models (Claude Haiku 4.5, OpenAI o4-mini, GPT-5.4, Claude Opus 4.6). Run counts per task are not stated in the checked text.
- Topics: [The landscape](../../TOPICS.md#the-landscape), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Hashline variants gave no consistent improvement over their plain formats

- Author's claim: "There's no consistent improvement. Hashline search/replace helps slightly on Haiku, hurts on GPT-5.4 and Opus, and makes no difference on o4-mini." Hashline unified diff gained 48.3 points on o4-mini and lost 20.7 points on Haiku.
- Evidence and conditions: the author re-implemented three hashline variants and compared each with its plain equivalent on the same 29 tasks and four models. A hashline JSON variant scored 82.8–100%; the author attributes that to its standard JSON structure.
- Source quality: limited to moderate. The method and code are public; the sample is small and the author promotes a competing format.
- Independent reproduction: unknown.
- Applicability: partial. Unlike the [original benchmark](../boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks)'s mechanical React mutations, these tasks include multi-site edits in Python files up to 4,200 lines, with different models and independent implementations.
- Relations: challenges [Bölük's hashline gain](../boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks) — the general gain did not transfer to these tasks and models; differences in tasks and implementation prevent calling the results contradictory on the same outcome.

### The best edit format differed by model

- Author's claim: "Picking the right format can matter more than picking the right model." o4-mini ranged from 100% with AST edits to 20.7% with unified diff; Haiku ranged from 37.9% to 96.6%. Unified diff scored 93.1% on Opus.
- Interpretation (Atlas): both this benchmark and Bölük's report large format effects; they disagree on which format wins. Together they support testing the edit format with the specific model rather than assuming one format suits all models.
