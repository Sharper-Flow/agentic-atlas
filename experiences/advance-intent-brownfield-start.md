# Advance: brownfield and cold-start intent

Topics: [Intent](../TOPICS.md#intent), [Adoption](../TOPICS.md#adoption), [Security and trust](../TOPICS.md#security-and-trust)

## Context and choices

This proposal belongs to the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

The December 2026 [bring-up proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L8-L35) treats an empty project as an entry point to the same proposed stages as an existing repository. Existing material becomes evidence or candidate records rather than authority merely because it was found; already-enforced checks continue. The author proposes classifying facts, enforced rules, engineering conventions, product intent and authority claims separately.

The distinction addresses two risks: existing behavior may be accidental, but removing it may harm users. The author suggests a [preservation clause and protected-invariant questions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L71-L77), plus first-touch elicitation and baseline ratchets for new violations. The proposed [cold-start and migration approach](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L97-L128) omits preservation where nothing exists and treats prior governance artifacts as candidates, not automatically accepted intent.

The proposed [bring-up](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L22-L35) starts with a safety floor and pinned inventory, sorts found statements, maps areas and ownership, drafts the first contract, then checks readiness. The proposed [adoption rules](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L97-L105) defer untouched areas until first use rather than freezing the repository, while keeping existing gates active. The separate [carry-over analysis](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/02-concord-carry-over.md#L3-L20) warns that actual product-repository contents were not verified, limiting the migration proposal.

## Outcome and uncertainty

The [backing research](../library/advance/intent/advance-intent-brownfield-research.md#evidence) is mostly secondary and supports investigation, not a proven migration. The proposal's worked repository is illustrative; its context and effort estimates are not measured results. The claim that first-touch adoption causes no extra misses is [explicitly untested](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/brownfield-and-cold-start-2026-12-11.md#L166-L185). The proposal's bring-up experiment, E12, cites an earlier clearance to run; Advance decision [D-18, "No pilot yet"](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L140) later superseded it, and nothing ran. Acceptance, costs and independent reproduction are unknown.

## Uncertainty and follow-up

Whether first-touch adoption misses obligations, and what a bring-up costs on a real repository, is unknown; the carry-over analysis did not verify actual repository contents. Revisit when a bring-up runs on a pinned repository or a later revision changes the adoption rules.

## Derived lessons

None yet. The case bears on the [scope-change lesson](../lessons/advance-scope-changes.md#applying-the-lesson) without testing it: first-touch adoption adds clauses to an area over time, the kind of addition the lesson warns an earlier recorded set can miss. Because the proposal's claim of no extra misses is untested, the case neither supports nor contradicts the lesson.
