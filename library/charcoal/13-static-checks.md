+++
id = "charcoal-static-checks"
title = "Static checks: when diagnostic feedback helps"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md"
kind = "research synthesis"
date = ""
topics = ["verification", "adoption"]
related = ["charcoal-agent-tooling", "charcoal-architecture-documentation", "krishnamurthi-2026-type-error-ablation", "nilsen-2026-pyrefly-feedback", "mundler-sasahara-2026-generative-compilation"]
+++

# Static checks: when diagnostic feedback helps

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md). Last checked: 2026-12-14.

Atlas checked the Charcoal report and the specific original studies and vendor
report linked through Atlas records below. Other studies remain at their
stated check depth. Atlas did not rerun the studies.

Topics: [Verification](../../TOPICS.md#verification), [Adoption](../../TOPICS.md#adoption).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Separate edit feedback from completion checks

Charcoal proposes silent formatting and safe fixes, fast advisory diagnostics while editing, then an authoritative check covering the affected package before handoff. It would run graph-wide architecture and compatibility checks in CI, where their full inputs are available, because a changed file can break callers elsewhere. Charcoal labels this timing judgment, not an evaluated bundle.

[Charcoal, lines 9–17](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L9-L17).

### Diagnostics depend on repository quality and actual use

[Krishnamurthi and Flatt](../krishnamurthi-2026-type-error-ablation.md#richer-diagnostics-improved-aggregate-repair-in-a-seeded-corpus)
found better aggregate repair with richer diagnostics for one 14B model
on seeded errors in one language. The untyped comparison changes both
checker availability and feedback kind. [Pyrefly’s vendor report](../nilsen-2026-pyrefly-feedback.md#type-coverage-and-feedback-delivery-affected-the-reported-agent-behavior)
describes distraction in low-coverage repositories and agents not revisiting
fixes after an end-only check; it does not isolate type coverage across its
two setups. Charcoal also cites a TypeScript/JavaScript comparison secondhand,
noting unverified attribution and confounding by task labels and checker use.
Charcoal’s conclusion is that strictness can define a correctness boundary
without showing that strictness alone raises agent success.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L3); [line 23](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L23); [Charcoal, line 73](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L73); [Krishnamurthi and Flatt](https://arxiv.org/abs/2606.01522); [Pyrefly](https://pyrefly.org/blog/type-checking-agentic-workflows/); [TypeScript/JavaScript benchmark](https://www.worldprogramming.org/posts/type-errors-cost-our-coding-agents-under-1-of-their-time-xe5han).

qualifies: [A required check differed from unsolicited diagnostics](10-agent-tooling.md#a-required-check-differed-from-unsolicited-diagnostics) — Charcoal, line 23. The seeded-defect gate result does not predict how useful noisy diagnostics will be elsewhere.

### Ratcheting existing debt needs exception review

Charcoal suggests strict checks on new work and an owned, shrinking baseline for legacy code. Report path, location, rule, remedy and omitted diagnostic counts. Review new suppressions and exceptions separately. Tool documentation shows mechanisms for tracking baselines, not which exceptions are warranted or how many diagnostics an agent should see.

[Charcoal, lines 25–37](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L25-L37).

### Check architectural boundaries against real dependencies

Charcoal recommends testing relevant dependency graphs and comparing public contracts against a baseline. Static tools cover configured invariants, not intended design, runtime behavior or integration quality. A rule can already be broken when written. Verify the actual boundary before treating the rule as evidence.

[Charcoal, lines 41–51](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L41-L51); [dependency-cruiser](https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md); [import-linter](https://import-linter.readthedocs.io/en/stable/contract_types/layers/); [ArchUnit](https://www.archunit.org/userguide); [buf breaking](https://buf.build/docs/breaking/rules/); [oasdiff](https://github.com/oasdiff/oasdiff/blob/main/docs/BREAKING-CHANGES.md).

extends: [Some documented dependency rules were already broken](06-architecture-documentation.md#some-documented-dependency-rules-were-already-broken) — Charcoal, lines 41–51. The proposal adds a way to detect divergence; it does not retest the reported prevalence.

### More compiler feedback did not always help

[Generative Compilation](../mundler-sasahara-2026-generative-compilation.md#earlier-compiler-feedback-did-not-improve-every-model-task-result)
reported fewer compiler errors on average with live feedback, but the
9B model’s functional score fell on the UpdatedAPI task without a change in
compiler-error rate. The functional difference was not statistically
significant. Charcoal also cites opposing results for type-constrained
generation secondhand. Neither comparison establishes a general diagnostic
cap or check timing for small agents.

[Charcoal, lines 69–73](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md#L69-L73); [Generative Compilation](https://arxiv.org/abs/2607.13921); [PLDI 2025](https://arxiv.org/abs/2504.09246); [2026 analysis](https://arxiv.org/abs/2606.21619).
