+++
id = "beads"
title = "Beads: dependency-aware work for coding agents"
source = "https://github.com/steveyegge/beads/tree/864ab625312b60e3308df2fdece41b1e1db616cb"
kind = "product documentation"
date = ""
topics = ["the-landscape", "orchestration", "state-concurrency-and-recovery"]
related = []
+++

# Beads: dependency-aware work for coding agents

## Scope and currency

Repository README pinned to commit `864ab625312b60e3308df2fdece41b1e1db616cb`; the separately hosted documentation is unversioned and may change independently. Source date unknown; last checked 2026-12-15. Recheck after changes to storage, synchronization or dependency semantics. Topics: [The landscape](../TOPICS.md#the-landscape), [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

These are product descriptions, not an evaluation. Source artifacts are available; functionality and independent reproduction were not tested. Vendor claims do not establish reliability, adoption or outcomes.

## Evidence

### Beads represents agent work as a dependency graph

The [pinned README](https://github.com/steveyegge/beads/blob/864ab625312b60e3308df2fdece41b1e1db616cb/README.md#L1-L25) describes a distributed issue tracker for coding agents, intended to preserve structured task memory across long work. The [dependency guide](https://beads.gascity.com/core-concepts/dependencies) describes issues and blocking edges (`blocks`, `parent-child`, `conditional-blocks`, `waits-for`), alongside non-blocking annotations such as `related` and `discovered-from`. It says `bd ready` selects work without open blocking dependencies. Readiness is not itself proof that an agent has claimed an issue or that a result is accepted.

The vendor documentation is suitable for intended semantics, but the guide is unpinned and runtime behavior was not independently checked. Applicability is Beads as documented, not task trackers generally. No independent outcome comparison or claim relation is established.

### Dolt storage and atomic claims serve different concurrency boundaries

The [README](https://github.com/steveyegge/beads/blob/864ab625312b60e3308df2fdece41b1e1db616cb/README.md#L60-L75) describes Dolt-backed versioned SQL, sync through Dolt remotes, hash IDs and atomic `bd update --claim`. The [FAQ](https://beads.gascity.com/reference/faq) says the default embedded database is for single-agent use; concurrent processes writing one database should use server mode. Separate machines synchronize using Dolt push/pull; JSONL is an export, not the primary database. The FAQ says cell-level merge resolves most concurrent changes, not every conflict.

The documentation is a product claim rather than proof of concurrency safety. Exact behavior depends on deployment, version and conflict conditions; independent testing and reproduction are unknown. The separately hosted FAQ may not describe precisely the pinned commit.
