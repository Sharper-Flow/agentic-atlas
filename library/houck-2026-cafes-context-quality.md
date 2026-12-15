+++
id = "houck-2026-cafes-context-quality"
title = "CAFE(S): Your Agent Is Only As Good As Its Context"
source = "Houck, B., Kanat-Alexander, M., Kalliamvakou, E., Storey, M.-A., Forsgren, N. CAFE(S): Your Agent Is Only As Good As Its Context. ACM Queue 24(5), 2026. DOI 10.1145/3847288. https://queue.acm.org/doi/10.1145/3847288"
kind = "position article"
date = "2026-09-24"
topics = ["context", "security-and-trust", "intent"]
related = ["liu-2024-lost-in-the-middle", "hong-2025-context-rot", "ganeriwal-2026-meta-precomputed-context-files", "fu-2026-agent-experience-context-health"]
+++

# CAFE(S): Your Agent Is Only As Good As Its Context

## Scope and currency

- Source date: 2026-09-24 (ACM Queue 24(5)).
- Last checked: full text read 2026-12-13 in a browser, including all three
  tables and the reference list. On 2026-12-15 the ACM page refused automated
  fetches, so only the abstract was re-checked, through the
  [Google Research listing](https://research.google/pubs/cafes-your-agent-is-only-as-good-as-its-context/).
  Locators below name tables or describe the passage; page numbers are unknown.
- Version, model, harness, task and environment: none; the article is
  model- and harness-neutral by design.
- Stale triggers: a validated CAFE(S) measurement method. [Fu et al.'s AX instrument](fu-2026-agent-experience-context-health.md#ax-rates-observed-session-friction-in-four-dimensions-but-does-not-assess-security), which shares Houck as an author, proposes an exploratory score for four of the five properties; its validity is not established, so this record's claims stand.
- Topics: [Context](../TOPICS.md#context),
  [Security and trust](../TOPICS.md#security-and-trust),
  [Intent](../TOPICS.md#intent).
- Shared study or run: none; the article reports no new data. DX also
  publishes it as a gated whitepaper.
- Citation dependencies: the bibliography
  ([Crossref record](https://api.crossref.org/works/10.1145/3847288)) cites
  [Lost in the Middle](liu-2024-lost-in-the-middle.md),
  [Context Rot](hong-2025-context-rot.md) and
  [Meta's context-files post](ganeriwal-2026-meta-precomputed-context-files.md).
  Agreement with those sources is therefore not independent corroboration.

## Evidence

### CAFE(S) defines context quality and is not a measurement system

- Author's claim, source and locator: "CAFE(S) is deliberately a definition
  for high quality context; it is not a measurement system" (abstract). The
  authors name measurement as future work.
- Evidence and conditions: a definition and position paper. Its support is
  cited cases, incidents and prior literature (32 references), not a new study.
- Source quality and rationale: not graded as evidence for the definition,
  which is the authors' own; limited as evidence that using the framework
  improves outcomes, because no method or data is reported. The authors'
  reputation does not supply that evidence.
- Independent reproduction: not applicable; there is no result to reproduce.
- Applicability: any harness or team that assembles context for an agent.
- Limitations and unknowns: it does not say how to score the properties, so it
  cannot by itself show that one context is better than another.
- Relations: extended by [AX's scoring proposal](fu-2026-agent-experience-context-health.md#ax-rates-observed-session-friction-in-four-dimensions-but-does-not-assess-security) — Fu et al. sections 1 and 3.1; it adds a rubric-guided score for clarity, actionability, fidelity and efficiency, excluding security. Shared authorship and framework make it the authors' own extension, not independent validation.

### Five properties judge assembled context: clarity, actionability, fidelity, efficiency and security

- Author's claim, source and locator: the assembled context for a task is
  judged on five properties (table 1): **clarity** (can the agent read the
  request as intended), **actionability** (can it proceed and know when it is
  done), **fidelity** (can it trust that the context is true, including gaps
  that turn into guesses), **efficiency** (can it focus on what matters) and
  **security** (should it have this content at all, covering untrusted and
  overshared content). A property gets its own pillar only if it cannot be
  derived from the others, can be acted on independently and names a failure
  the others miss.
- Evidence and conditions: conceptual argument; each property is illustrated
  with cited failures.
- Source quality and rationale: not graded as evidence for the taxonomy,
  which is the authors' own definition; limited as evidence that using it
  improves outcomes, because the taxonomy is argued, not tested.
- Independent reproduction: unknown; no study of the taxonomy's validity was found.
- Applicability: the "translation from intent into context" layer; the
  authors exclude model evaluation and harness design.
- Limitations and unknowns: written for organizations sharing context files;
  whether a harness can check the properties automatically is unaddressed.
- Relations: none.

### Efficiency means signal-to-noise, not the smallest context

- Author's claim, source and locator: efficiency is not brevity; the aim is
  the highest signal-to-noise ratio. A slightly verbose context usually beats
  one that is missing critical information, so missing, wrong and stale
  content should be removed before optimizing for length (efficiency
  definition and "good enough" discussion).
- Evidence and conditions: argument, citing length-degradation studies.
- Source quality and rationale: limited; a prescription. The authors cite
  length and position studies, including
  [Lost in the Middle](liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input)
  and [Context Rot](hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks),
  as background; the prescription adds no evidence for those effects.
- Independent reproduction: not applicable.
- Applicability: any context assembly that trades completeness against size.
- Limitations and unknowns: no threshold or measure is given.
- Relations: none.

### Many context failures come from information that is present but unfit

- Author's claim, source and locator: across 18 "context smells" (table 2), in
  many failures the needed information was present but stale, ambiguous,
  contradictory, buried or mixed with untrusted content; the question is
  fitness for the task, not presence.
- Evidence and conditions: catalogue of named failure patterns, each mapped to
  the properties it mainly violates, drawn from cited incidents and literature.
- Source quality and rationale: limited; the smells are illustrated, not
  counted, so their frequency is unknown.
- Independent reproduction: unknown.
- Applicability: shared context files, retrieval, tool output and memory.
- Limitations and unknowns: no base rates; the cited quantitative examples are
  mostly vendor-reported and should be graded on their own sources.
- Relations: none.

### Context quality depends on where it lives and when it is loaded

- Author's claim, source and locator: an instruction about one rarely touched
  file is noise in a root AGENTS.md loaded into every session and high quality
  as a comment in that file; context must be judged in place. Review effort
  should be proportional to reuse, so a root file shaping thousands of
  sessions deserves more review than a two-person note (placement and team
  practice sections).
- Evidence and conditions: worked example and recommendation; no data.
- Source quality and rationale: limited; a reasoned recommendation.
- Independent reproduction: not applicable.
- Applicability: repository context files and other shared, reused context.
- Limitations and unknowns: untested. A controlled evaluation found that
  always-loaded repository context files did not significantly improve task
  success ([Gloaguen et al.](gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)),
  which bears on how much always-loaded content is worth.
- Relations: none. The recommendation agrees with
  [Meta's opt-in design](ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-opt-in-compact-context-files-loaded-only-when-relevant),
  which the authors cite; agreement is not validation, and neither measures
  the placement effect.

## Findings

The article supplies a vocabulary for what "correct context" means, not a
measure. Its quantitative support is second-hand.

## Hypotheses

If the properties are valid, contexts that score better on them should yield
more accepted results per unit cost. No study testing that was found; a
validated scoring method that showed no relation would challenge the framework's
usefulness.
