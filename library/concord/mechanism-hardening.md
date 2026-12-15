+++
id = "concord-mechanism-hardening"
title = "Concord competitive mechanism hardening research"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R4-competitive-mechanism-hardening.md"
kind = "research report"
date = "2026-08-06"
topics = ["state-concurrency-and-recovery", "orchestration", "the-landscape"]
related = ["anthropic-building-effective-agents", "beads", "advance-execution-recovery"]
+++

# Concord competitive mechanism hardening research

## Scope and currency

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R4-competitive-mechanism-hardening.md#L1-L7) is dated 2026-08-06. Last checked: 2026-12-15. The operator accepted its recommendations in [CD-0008](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0008-concord-mechanism-hardening.md#L1-L17); acceptance is not evidence of implementation or effect. The decision records later amendments and a subsequent SQLite review. Product documentation below is current at checking, not necessarily at the report date. Topics: [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../../TOPICS.md#orchestration), [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### One authority and isolated worktrees solve different problems from federation

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R4-competitive-mechanism-hardening.md#L29-L52) recommends one local product-state authority, Git worktrees for code, expected-version checks and fenced attempts. It contrasts that design with [Beads federation](https://beads.gascity.com/multi-agent/federation), which documents independent Dolt replicas and sync; leases are local to the granting replica and remote visibility can lag. [Beads gates](https://beads.gascity.com/core-concepts/dependencies) represent external PR, CI, timer and human conditions in its dependency graph. These are documented capabilities, not comparative evidence that either topology is better for every workload. The report's semantic-fit judgment applies to its stated single-authority design; independent reproduction and production outcome are unknown.

The federation lease boundary **extends** [the Beads record's concurrency claim](../beads.md#dolt-storage-and-atomic-claims-serve-different-concurrency-boundaries): that record covers server mode and push/pull, while the federation guide adds that claim leases never replicate and other replicas see claim status only after sync. The gate guide **extends** [the Beads dependency-graph claim](../beads.md#beads-represents-agent-work-as-a-dependency-graph) by bridging those external conditions into the graph that record describes. Both are unpinned vendor documentation, not tested behavior.

The report **extends** [Anthropic's framework-abstraction caution](../anthropic-building-effective-agents.md#anthropic-cautions-that-framework-abstraction-can-hide-prompts-and-invite-complexity): it proposes borrowing mechanisms without adopting an entire runtime, based on authority and operational fit rather than prompt visibility alone.

### SQLite and Dolt have different concurrency and merge boundaries

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R4-competitive-mechanism-hardening.md#L64-L96) reports fewer than 0.1 predecessor writes per second in a sampled window and proposes a ten-process conformance test, with alternatives considered after a named falsifier. Sample duration and representativeness are unknown; the proposed test is not a result. [SQLite WAL documentation](https://www.sqlite.org/wal.html#concurrency) permits concurrent readers and one writer, and notes `SQLITE_BUSY` exceptions and checkpoint costs. [Dolt's concurrency account](https://www.dolthub.com/blog/2026-02-17-dolt-concurrency/) describes cell-level three-way merges, rollback for different same-cell values, possible lost updates under repeatable read and serialized commit-graph writes. Both are first-party descriptions, not an independent head-to-head benchmark. Cross-row invariants still require application-specific verification; independent reproduction and the actual test outcome are unknown.

### Checkpoint recovery does not restore every external effect

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R4-competitive-mechanism-hardening.md#L33-L49) recommends a durable step journal, stale-attempt fencing and distinct transcript, filesystem and external-effect state. [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence) distinguishes thread checkpoints from cross-thread stores; its in-memory checkpointer loses state on restart. [DBOS](https://docs.dbos.dev/architecture#how-workflow-recovery-works) describes replaying saved step outputs and requires deterministic workflows and retry-safe steps. [Restate](https://www.restate.dev/blog/building-a-modern-durable-execution-engine-from-first-principles#event-log-and-processor) describes a log-first processor in which a new partition leader takes a higher epoch and the log ignores appends carrying a lower epoch from a superseded leader; its architecture is not DBOS's Postgres-backed checkpoint model. These vendor descriptions are not independent demonstrations of Concord's implementation or exactly-once external effects. Functional status and independent reproduction here are unknown.

The DBOS requirement **supports** [Advance's retry-safety claim](../advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime): DBOS retries an interrupted step during recovery, so the step itself must be safe to repeat. Both are secondary or vendor accounts; neither tests Concord's journal. Restate's epoch filter **supports** [Advance's fencing claim](../advance/execution/recovery.md#lease-expiry-alone-cannot-fence-an-old-writer): the receiving log, not the superseded leader, discards the stale append. Restate fences partition leaders, not Concord's proposed per-operation attempt epochs, so the analogy does not show that the report's fencing works.

[Claude Agent SDK sessions](https://code.claude.com/docs/en/agent-sdk/sessions) persist conversation rather than filesystem state. Its separate [file checkpointing](https://code.claude.com/docs/en/agent-sdk/file-checkpointing#limitations) excludes most shell changes, subagent edits and remote files. [Letta MemFS](https://docs.letta.com/concepts/memfs#versioning-and-synchronization) documents Git-backed memory and worktrees for concurrent maintenance. These boundaries support the report's state distinction but do not establish that a resume restores external authorities or that concurrent edits always merge successfully. Vendor behavior and version may change; no independent run was performed.
