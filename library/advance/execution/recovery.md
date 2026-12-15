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

Checked 2026-12-14 at the pinned revision. The report [states](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L3) that it is research, not decisions, and that every source was extracted through a tool with requested quotes; some extractions were paraphrases. Its "bearing" lines are Advance's inference. Revisit when the recovery design is tested or the source changes. Topics: [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../../../TOPICS.md#orchestration).

## Evidence

### Retry safety depends on the receiver and key lifetime

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L5-L29) draws on Temporal documentation, paraphrased and graded H for the mechanism, plus a Temporal blog, a Stripe-style idempotency-key article and the transactional-outbox pattern, each graded M. A worker can complete an external effect and crash before recording completion, so a retry may execute the effect again. A durable engine records completion once but may execute more than once. An outside effect happens once only if the receiver deduplicates with a key that survives restarts. A key made per run vanishes with that run, and receivers may keep keys for as little as 24 hours. Applying this to Advance is the report's inference, not a demonstrated guarantee; independent reproduction is unknown.

### Lease expiry alone cannot fence an old writer

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L42-L46) summarizes Kleppmann's 2016 fencing-token argument, graded H. A lease holder can pause past expiry and keep writing, so the receiving store must refuse a write whose token is lower than one it has already seen. The argument protects only a store that checks tokens; a run merely told it is dead is not fenced. The source was extracted, not tested; reproduction is unknown.
