+++
id = "thoughtworks-2026-harness-quality-evaluation"
title = "Harness quality evaluation"
source = "Thoughtworks. Harness quality evaluation. Technology Radar volume 35, 2026-11-04. https://www.thoughtworks.com/radar/techniques/harness-quality-evaluation"
kind = "practitioner guidance"
date = "2026-11-04"
topics = ["verification"]
related = []
+++

# Harness quality evaluation

## Scope and currency

- Last checked: 2026-12-15. Thoughtworks is a technology consultancy with a commercial interest in engineering services. Volume 35 places this technique in Assess.
- The blip discusses agent skills, plugins, repository instructions and deterministic guardrails; versions and evaluation datasets are unspecified. Revisit when harness components or evaluations change.
- Topics: [Verification](../../TOPICS.md#verification).

## Evidence

### Thoughtworks recommends evaluating both probabilistic and deterministic harness components

- In [Harness quality evaluation](https://www.thoughtworks.com/radar/techniques/harness-quality-evaluation), Thoughtworks reports using PluginEval for nondeterministic plugins or skills and a test suite for deterministic guardrails. The blip recommends scheduled runs, such as nightly, or runs alongside CI.
- This is practitioner guidance, not an effectiveness comparison. The blip supplies tool examples but no evaluation dataset, pass rate or baseline. Independent reproduction is unknown. Applicability depends on whether each evaluation exercises the actual behavior and failure boundary.

### Guardrails provide value only when they work

- The [Radar blip](https://www.thoughtworks.com/radar/techniques/harness-quality-evaluation) argues that guardrails and harnesses can help agents course-correct only when they actually work.
- This is a rationale for checking the controls, not evidence that any particular control prevents failures. No failure-rate or incident outcome is given; independent reproduction is unknown.
