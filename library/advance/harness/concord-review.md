+++
id = "advance-harness-concord-review"
title = "Concord mechanisms and reported trade-offs"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-best-parts/concord-best-parts-ranked.md"
kind = "research report"
date = "2026-12-11"
topics = ["decision-governance", "verification", "the-landscape", "code-review"]
related = ["advance-harness-comparison"]
+++

# Concord mechanisms and reported trade-offs

## Scope and currency

Last checked: 2026-12-14, against the full pinned report.

For the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md), the author read a shallow clone of Concord at `2325197` and did not run it or trace its Go core. The report's ranked recommendations are the author's judgment, not validated outcomes. Its header states that Advance's owner later [approved them as written](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-best-parts/concord-best-parts-ranked.md#L3-L5); that approval is an Advance design decision, not an Atlas decision or evidence that the mechanisms improve outcomes. Later Concord revisions may differ. Topics: [decision governance](../../../TOPICS.md#decision-governance), [verification](../../../TOPICS.md#verification), [the landscape](../../../TOPICS.md#the-landscape), [code review](../../../TOPICS.md#code-review).

## Evidence

### A reported durable-state failure motivated a repository check

The author relays Concord's own account of a trial in which prose rules drifted into committing 49.9 MB of JSON state across 526 archived bundles. Concord responded with a CI check that rejects non-Markdown artifacts, oversized notes and oversized fenced JSON. The author attributes the figures to Concord, not to an independent measurement. [Reported trial and trade-off](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-best-parts/concord-best-parts-ranked.md#L51-L57); [explicit limitation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-best-parts/concord-best-parts-ranked.md#L130-L132).

The account gives a concrete failure and mechanism but not the trial's acceptance criteria, total cost or independent reproduction, nor whether the check improved outcomes. Applicability beyond Concord's repositories is unknown.

### Review records do not by themselves prove independent review

The author reports that Concord records reviewer identity and a clean pass as agent-written records it does not verify, and that its completion gate does not recheck evidence. [Caveat](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-best-parts/concord-best-parts-ranked.md#L59-L65). This assessment came from reading source at `2325197`, not a runtime test, and may not describe current Concord. Independent reproduction is unknown.

Advance's [harness comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L77), recorded in [this collection](comparison.md), repeats the completion-gate caveat and cites the same earlier Advance deep read of Concord; the two are not independent findings.
