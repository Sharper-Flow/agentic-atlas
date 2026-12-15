+++
id = "advance-checks-second-walks"
title = "Advance combined-design second walkthroughs"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/README.md"
kind = "research report"
date = "2026-12-11"
topics = ["verification", "state-concurrency-and-recovery", "cost-and-models"]
related = ["advance-checks-first-walks", "advance-harness-baseline"]
+++

# Advance combined-design second walkthroughs

## Scope and currency

For the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md), the authors describe fourteen paper simulations: the eight first-pass scenarios re-walked and six new ones. [Index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/README.md#L3). The walks assume every then-current proposal approved together, with the recommended answer to every open item; that assumption is not evidence of approval. [Method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/00-method-and-combined-design.md#L3-L7). Last checked: 2026-12-14, against the pinned index and method. New decisions, profile revisions or pilot results can change applicability. Topics: [verification](../../../TOPICS.md#verification), [state, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### Combined proposals introduce new contradictions

The added walks cover a full elicitation round, an away digest, crystallization, brownfield adoption, crash recovery and gaming of an acceptance check. The authors' labelled inference is that failures sit between proposals written in parallel: checkpointing against Git hardening, revert-first recovery against keeping work on the main branch, preservation against bug fixes, plan-owned areas against owner-held clauses, and flaky-test re-runs against gaming. They also judge that the harness itself, not model context, has grown complex. [Scenario inventory and headline](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/README.md#L7-L29).

This **extends** [the first walkthrough report](advance-checks-first-walks.md#simulations-expose-joins-between-intent-and-enforcement). It is not an independent replication: the first eight scenarios are deliberately reused.

The report is design reasoning, not an operational evaluation. The authors state that paper walks can find missing or contradictory joins but cannot show that a filled join works. Their estimate that no context exceeded about 12k tokens rests on a floor they themselves call understated and version-mixed. [Yardstick and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/00-method-and-combined-design.md#L25-L37). The text is available, but implementation and independent reproduction are unknown, as are attempts, human acceptance, human effort and total cost.

That floor of about 1.9k tokens for four tools and a replaced prompt reuses the [restricted-tool measurement](../harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters) of 7,587 characters on omp 19.4.11; it is the same measurement, not separate evidence.
