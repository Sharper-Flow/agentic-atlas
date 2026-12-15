+++
id = "advance-execution-piece-contracts"
title = "Advance research on piece contracts and consistency"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/piece-contracts/01-prior-art-contracts-integration-consistency.md"
kind = "research report"
date = "2026-12-11"
topics = ["state-concurrency-and-recovery", "verification"]
related = []
+++

# Advance research on piece contracts and consistency

## Scope and currency

Checked 2026-12-14 at the pinned revision. Theoretical transfer from distributed-systems material summarized by a fetch tool; not a demonstrated Advance implementation. Revisit with direct sources and cross-piece implementation tests. Topics: [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Verification](../../../TOPICS.md#verification).

## Evidence

### A read set alone cannot detect a newly applicable rule

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/piece-contracts/01-prior-art-contracts-integration-consistency.md#L22-L33) transfers predicate-read and fencing concepts to agent briefs: a new rule matching a prior scope query may be absent from the recorded individual reads, and a stale worker may need an epoch fence even when record versions match. The proposed scope-query basis and atomic check are design inferences; their correctness in an agent harness is untested. Independent reproduction and artifact functionality are unknown.
