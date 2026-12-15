+++
id = "advance-execution-recovery"
title = "Advance research on recovery and safe concurrency"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md"
kind = "research report"
date = "2026-12-11"
topics = ["state-concurrency-and-recovery", "orchestration"]
related = []
+++

# Advance research on recovery and safe concurrency

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L30) dates this report series to 2026-12-11. The individual publication date is unknown.

Checked 2026-12-14 at the pinned revision. External evidence was extracted through a tool, with some sources paraphrased or summarized. Revisit when the recovery design is tested or the source changes. Topics: [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../../../TOPICS.md#orchestration).

## Evidence

### Retry safety depends on the receiver and key lifetime

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L5-L29) explains that a worker can complete an external effect before crashing without recording completion. Retrying may execute the effect again; exactly-once effects require receiver deduplication and a key stable across restarts. This is a transfer from durable-execution documentation and patterns, not a demonstrated Advance guarantee. Receiver retention and implementation details matter; independent reproduction is unknown.

### Lease expiry alone cannot fence an old writer

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L42-L46) summarizes the fencing-token argument: a paused holder can resume after expiry, so the receiving store must reject older tokens. The argument applies to a store that enforces tokens, not automatically to every effect surface. The source was extracted rather than independently tested; reproduction is unknown.
