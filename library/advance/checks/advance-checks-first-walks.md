+++
id = "advance-checks-first-walks"
title = "Advance first end-to-end walkthroughs"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/README.md"
kind = "research report"
date = "2026-12-11"
topics = ["verification", "state-concurrency-and-recovery", "cost-and-models"]
related = []
+++

# Advance first end-to-end walkthroughs

## Scope and currency

The Advance authors describe eight paper simulations of the proposed harness design for the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md), plus notes on event-log retention and act-point mismatches. They wrote no code, ran no experiments and selected no technology. [Report index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/README.md#L1-L20). Last checked: 2026-12-14, against the pinned index. New implementation or pilot evidence would change applicability. Topics: [verification](../../../TOPICS.md#verification), [state, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### Simulations expose joins between intent and enforcement

The walks cover a small fix, feature elicitation, unclear ownership, amendment, queue overlap, verifier rejection and tampering, stale rules and promotion, and budget exhaustion. The authors' labelled inference is that the deterministic steps held in every walk, while joins failed where meaning must become a checkable predicate. Their examples are what a work item is, which areas a path belongs to, what a plan will do before a diff exists, which clause a test checks and which reading of a clause the owner holds. [Scenario inventory and headline](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/README.md#L7-L26).

This is design reasoning; a simulated walk that holds is not evidence that a system works. The result applies to the design as assumed, not to deployed engineering, and its context sizes are estimates. The text is available, but no implementation exists to run. Independent reproduction, accepted results, human effort and total cost are unknown, so no cost per accepted result can be inferred.
