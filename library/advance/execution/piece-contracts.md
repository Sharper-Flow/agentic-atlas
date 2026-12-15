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

Checked 2026-12-14 at the pinned revision. For the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md), the report is [theoretical](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/piece-contracts/01-prior-art-contracts-integration-consistency.md#L3-L5): it selects no technology, labels every transfer to Advance as untested inference, and read every web source as a fetch-tool summary, with no full-text paper reads. Revisit with direct sources and tests across Advance's pieces. Topics: [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Verification](../../../TOPICS.md#verification).

## Evidence

### A read set alone cannot detect a newly applicable rule

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/piece-contracts/01-prior-art-contracts-integration-consistency.md#L28-L33) transfers two distributed-systems ideas to agent briefs. From predicate reads, cited as background knowledge and not re-read: a rule added after a brief was built can match the brief's scope query yet be absent from its recorded reads, so a per-record version check misses it. From a practitioner blog on lost agent writes, graded L: a stalled worker whose lock was reclaimed can commit while every version check passes, so the blog proposes an ownership fence and the report a work-item epoch that rises on reassignment. Following Kleppmann's fencing argument, it also proposes checking the stamp atomically with the act. The scope-query stamp, epoch fence and atomic check are design inferences, untested in any agent harness. The report [found no](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/piece-contracts/01-prior-art-contracts-integration-consistency.md#L41) agentic engineering harness split into such pieces with measured consistency effects. Independent reproduction and artifact functionality are unknown.
