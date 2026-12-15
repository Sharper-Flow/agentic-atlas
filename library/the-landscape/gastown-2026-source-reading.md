+++
id = "gastown-2026-source-reading"
title = "Gas Town source: merge queue and agent roles"
source = "https://github.com/gastownhall/gastown/tree/94cc82289d2ead275a62e1db4ef1d4ada4a1f98e"
kind = "source code"
date = "2026-11-12"
topics = ["the-landscape", "state-concurrency-and-recovery"]
related = []
+++

# Gas Town source: merge queue and agent roles

## Scope and currency

- Source date: commit `94cc82289d2ead275a62e1db4ef1d4ada4a1f98e` on the
  default branch, committed 2026-11-12; the latest changelog release is
  1.2.1 (2026-06-06).
- Last checked: 2026-12-15, shallow clone read statically. Read: README,
  `docs/design/architecture.md`, `docs/concepts/propulsion-principle.md`,
  `internal/refinery/batch.go`, `internal/refinery/engineer.go`,
  `internal/formula/formulas/mol-refinery-patrol.formula.toml` and a search
  of `internal/` and `cmd/` for callers. Nothing was built or run.
- Publication status: an open-source multi-agent orchestrator started by
  Steve Yegge; the repository now sits under the `gastownhall` organization.
  No evaluation of outcomes is published in the repository; a model
  comparison suite (`gt-model-eval`, 94 cases) ships without results in
  the repository; its README points to GitHub Discussion #1542 for
  results, which was not checked.
- Stale triggers: any later commit touching `internal/refinery/` or the
  refinery patrol formula.
- Topics: [The landscape](../../TOPICS.md#the-landscape),
  [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

These are readings of shipped code and documentation, not measurements of
behavior.

### Gas Town gives agents fixed roles and persistent identities over a shared work ledger

- Author's claim, source and locator: a Mayor coordinates; polecats are
  workers whose "identity and sandbox survive across work assignments.
  Sessions are ephemeral; identity accumulates forever" (CHANGELOG 0.9.0);
  a Witness observes polecats "but does NOT gate completion"
  (`docs/design/architecture.md`); a Refinery merges completed work; agents
  must run whatever is placed on their hook ("If you find something on your
  hook, YOU RUN IT", `docs/concepts/propulsion-principle.md`). Work and
  attribution are kept in a git-backed beads database served by Dolt.
- Evidence and conditions: design documents and code at the pinned commit.
- Source quality and rationale: limited; describes a design, with no
  reported outcomes.
- Independent reproduction: not applicable.
- Applicability: one person running many agents across repositories.
- Limitations and unknowns: no data on completion, rework or cost.
- Relations: none.

### The batch-then-bisect merge queue is documented as active but has no caller outside tests

- Author's claim, source and locator: the README says the Refinery "batches
  pending MRs", tests the merged stack and "bisects to isolate the failing
  MR, merges the good ones"; CHANGELOG 0.9.0 lists the "Batch-then-bisect
  merge queue" as added. `docs/design/architecture.md` still lists that phase
  as "Blocked by Phase 1".
- Evidence and conditions: at the pinned commit, `ProcessBatch` and
  `AssembleBatch` in `internal/refinery/batch.go` have no caller outside
  test files; `engineer.go` says batching is disabled when its config is nil
  or the batch size is at most 1, and `DefaultMergeQueueConfig` sets no
  batch config and `MaxConcurrent: 1`; `LoadConfig` reads no batch field
  from a rig's `config.json`. The refinery patrol formula tells the
  agent to "Pick next branch from queue" and loop for more work.
- Source quality and rationale: limited; a static search for callers. Go
  has no dynamic import that would hide one, but a deployment could patch it
  in.
- Independent reproduction: not applicable; the reading can be repeated at
  the commit.
- Applicability: this commit; the README describes the intended design.
- Limitations and unknowns: whether batching ran in earlier releases was
  not checked; no configuration path that enables it was found.
- Relations: none.

## Findings

- At this commit Gas Town merges agent branches one at a time through an
  agent-run patrol, although its README describes a batch-then-bisect queue;
  documentation and wiring disagree.
- The project ships a suite for checking whether cheaper models can run its
  supervisory roles, but no results in the repository.
