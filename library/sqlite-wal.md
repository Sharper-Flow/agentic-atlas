+++
id = "sqlite-wal"
title = "SQLite write-ahead logging and checkpoints"
source = "https://sqlite.org/wal.html"
kind = "product documentation"
date = "2026-08-25"
topics = ["state-concurrency-and-recovery"]
related = []
+++

# SQLite write-ahead logging and checkpoints

## Scope and currency

SQLite's WAL documentation, updated 2026-08-25; checked 2026-12-15. Applies to SQLite databases in WAL mode, subject to version and configuration. Recheck after SQLite changes its checkpoint implementation or documentation. Topic: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### A reader can prevent WAL checkpoint completion and reset

SQLite describes each read transaction as holding a fixed WAL end mark. A checkpoint stops before overwriting database pages needed by a reader; a long-running reader can prevent progress. Reset also requires that no readers use the WAL. Continuously overlapping readers can thus prevent reset and, as writes continue, allow unbounded WAL growth ([concurrency](https://sqlite.org/wal.html#concurrency), [checkpoint starvation](https://sqlite.org/wal.html#avoiding_excessively_large_wal_files)). A reader gap allows a checkpoint opportunity; merely waiting or setting a size limit does not guarantee one.

This authoritative implementation documentation explains the mechanism, but does not independently reproduce a particular deployment. SQLite version, active readers and workload matter. It supports [the Concord reader blocking a post-commit checkpoint](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint): SQLite documents the general reader constraint; the experience reports the application-specific error and test.

### Automatic checkpoints normally recycle rather than shrink the WAL

SQLite says the default automatic checkpoint threshold is 1,000 pages and automatic checkpoints use PASSIVE mode. A normal checkpoint recycles the WAL by overwriting from its beginning rather than truncating the file; the documented `journal_size_limit` exception applies when the WAL resets ([automatic checkpoint](https://sqlite.org/wal.html#automatic_checkpoint), [WAL size](https://sqlite.org/wal.html#avoiding_excessively_large_wal_files), [journal size limit](https://sqlite.org/pragma.html#pragma_journal_size_limit)). The size limit is not a hard cap on a WAL that cannot reset; `-1` means no limit and `0` retains the minimum size after reset.

Documentation is authoritative for the stated behavior, not evidence of a particular build's configuration or disk usage. Independent reproduction is unknown.

### Checkpoint modes make different waiting and truncation requests

The [checkpoint pragma](https://sqlite.org/pragma.html#pragma_wal_checkpoint) documents PASSIVE as doing what it can without waiting for readers or writers. FULL waits using the busy handler for writers and relevant readers; RESTART additionally waits until readers no longer need the WAL; TRUNCATE adds truncation to zero on successful completion. Busy conditions can prevent completion: inspect the pragma's returned busy and frame counts rather than assuming a requested mode succeeded.

These are documented SQLite contracts, not an independent runtime evaluation. Busy-handler settings, concurrency and SQLite version affect observed results. The modes explain the constraint in [Concord's example](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint), but do not establish the cause of every checkpoint failure.
