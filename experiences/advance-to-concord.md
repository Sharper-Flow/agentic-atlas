# From Advance to Concord

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification), [Orchestration](../TOPICS.md#orchestration)

## Context

[Concord](../concepts/glossary.md#goost-advance-and-concord)'s [provenance](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/provenance.md#L32-L36) dates its initial design to July 25, 2026. It records the public bootstrap contract as accepted on August 6 and its execution as authorized on August 7. The bootstrap [postmortem](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/advance-postmortem.md#L27-L34) cites Advance reports dated from July 5 to August 1 as design input. The archive and acknowledgement reports postdate the initial design, so they cannot have triggered it alone. The full alternatives and acceptance criteria for replacing Advance are unknown.

## Choices and rationale

Concord's [agent tool-surface decision](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/decisions/CD-0005-concord-agent-tool-surface.md#L11-L14) sought to avoid command sprawl, target paths, repair internals, false success and unbounded context. Its [bootstrap decision](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/decisions/CD-0007-concord-repository-bootstrap.md#L24-L36) describes a standalone product. The initial [README](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/README.md#L3-L14) describes a minimal CLI without a runtime and prohibits early self-hosting.

## Example: conflicting archive views informed a new authority

### Situation

An Advance archive operation reported success while other views disagreed, blocking cleanup. The specific reports and limits are recorded in [Advance archive state and terminal proof](advance-archive-state.md#example-archive-success-conflicted-with-show-and-list).

### Action

The Concord bootstrap [postmortem](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/advance-postmortem.md#L14-L50) attributed the disagreement to competing writers and unverified reads. It did not rule out any storage technology or workflow engine, including [Advance's use of Temporal](advance-workflow-store.md#context). Concord chose one SQLite authority and rebuildable views. It treated durable acknowledgement as a separate rule: a successful reply must follow durable persistence, and a partial result must stay visible as partial.

### Observed consequence

The postmortem records a design interpretation of reports, not independent reproduction or proof that Concord fixed the reported sessions. These reports date from July 31 and August 1, after the July 25 design start; they cannot alone explain that start.

## Example: an unresolvable test ID informed proof attribution

### Situation

In Advance, a report consumer could not resolve an identifier returned by a test producer, blocking acceptance and release in the reported case. [Advance test evidence handoff](advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report) records the July 25 report and recurring workaround failure.

### Action

The Concord bootstrap [postmortem](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/advance-postmortem.md#L14-L50) interpreted the attribution problem as input for proof tied to a subject and producer. It also considered cross-project burdens, discussed with recovery in [Advance workflow state and recovery](advance-workflow-store.md#example-recovery-queried-the-workflow-it-needed-to-recover).

### Observed consequence

The linked cases show why proof attribution and project identity became design concerns. They do not independently establish the effectiveness of the resulting Concord design or distinguish every implementation failure from a broader architectural limitation.

## Outcome and cost

### Thirteen days elapsed from design capture to public bootstrap

Thirteen calendar days elapsed between the recorded July 25 design start and the [August 7 public bootstrap commit](https://github.com/Sharper-Flow/concord/commit/4a4f7cf2a19637e298492e655795946d03ddbfd9). The commit was a minimal CLI and a design record, not a usable successor. The [original rollout plan](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/rollout-plan.md#L35-L83) set no delivery date. It required evidence for versioned workflows, durable state and recovery, agent tools, and release and installation before Concord could manage its own development. Products would then migrate one at a time. The plan required SQLite authority and separately addressed what evidence could bind to, which attempt could act, and how the schema could evolve. Choosing a store resolved only one part of the design.

On August 30, a [decision change](https://github.com/Sharper-Flow/concord/pull/621) permitted self-hosting after bootstrap proof, but still listed executable coverage as outstanding. The linked [bootstrap work item](https://github.com/Sharper-Flow/concord/issues/611) describes a circular dependency: a worktree claim needed an existing work item, but capturing that item itself required a worktree. Operators had to create one and start another session. The [first fix](https://github.com/Sharper-Flow/concord/pull/629) automated capture, claim and child launch. Two days later, Concord [moved the calling session instead](https://github.com/Sharper-Flow/concord/pull/707) because the operator was left in the original session. A [third change](https://github.com/Sharper-Flow/concord/pull/760) removed two stored copies of host placement after tracing four issues to them. These records show how the start path was reworked, not the first successful self-hosted run.

In September, the [parallel migration work item](https://github.com/Sharper-Flow/concord/issues/667) challenged the freeze-first plan: Advance needed to remain writable. Concord [built replay and conflict handling](concord-parallel-migration.md#example-replay-and-ownership-conflict) for active work, then [retired the importer](https://github.com/Sharper-Flow/concord/pull/2195) on October 31, citing maintenance and no current demand. An October 8 [Advance commit](https://github.com/Sharper-Flow/Advance/commit/c10573e6d3ad771159ea1872f5b477f3c06934a2) had recommended Concord, not recorded a blanket migration. On November 3, Concord [dropped predecessor parity from its alpha floor](https://github.com/Sharper-Flow/concord/pull/2279) without claiming it had achieved parity.

### What made the architecture harder

**Recovery rules were fixed one at a time instead of as one system.** Concord's [October 1 retrospective](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/lessons/2026-10-01-a-recurring-defect-shape-needs-root-cause-analys.md#L3-L22) counted about 17 reports in four days where unfinished work could neither advance nor recover. About 12 of 23 commits touching five relevant files added or widened a guard. After the operator asked whether the reports shared a cause, the authors attributed the failures to admission rules maintained in four or more places and a test that could skip an inconclusive result. The retrospective also flags a flaw in that diagnosis: the coordinator adopted an investigator's inference instead of doing its own analysis. In a [separate stale-registry case](concord-refusal-replay.md#example-a-stale-registry-blocked-its-own-recovery), even an admitted recovery action was missing from the list of next actions.

**A single database didn't settle what a caller could safely conclude.** In the [durability repair](concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint), a reader could block a checkpoint after a write had committed. The earlier decision had rejected per-transaction durability on a concurrency assumption the actual connection pool did not satisfy. The original test did not catch the failure. Concord moved durability into the transaction, but the repair still reported a possible-effect gap for an `fsync` error. Unlike Advance's conflicting state views, this failure did not need a second writer.

**Concord built controls on both sides of boundaries it later moved.** The agent copied dispatch IDs until [three substantive worker reports were rejected](concord-report-identity.md#example-copied-identity-rejected-substantive-results). Concord made the adapter attach the IDs, then [retired its launcher](https://github.com/Sharper-Flow/concord/pull/2168) because failed readback could still strand finished work. Native host delegation replaced launching, not independent review or verification; mechanical producer attestation went away. The retirement's own inventory lists 104 law sources affected and 172 deleted suite files. This is one concrete cost of changing an ownership boundary after code, rules and tests depend on it.

**Simplification was engineering work, not just deletion.** The [October integration record](https://github.com/Sharper-Flow/concord/pull/1672) describes 54 pull requests that retired the planning mirror, terminal launcher UI and four workflow families, among other changes. Its comparison reports that the published request schema fell from 379,059 to 107,488 bytes. In November, the [store cutover work record](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/work/2026-11-03-con-1574-store-cutover-spec-8f3a91c2.md#L8-L23) records six review rounds to settle step insertion, retries, reviewed attempts and completion. The [merged change](https://github.com/Sharper-Flow/concord/pull/2286) replaced fixed workflow chains with per-item plans. Later that month, the [OpenCode 2 port](https://github.com/Sharper-Flow/concord/pull/2478) changed the adapter, installer and generated agents together and required a coordinated host cutover. That was platform work, not another iteration on how to store a work item.

### What the dates can and cannot explain

At the [December 15 snapshot](https://github.com/Sharper-Flow/concord/commit/e18e7b6be0693652dbc08c572fcf4161bd92e61c), 143 calendar days had elapsed since the recorded design start. The reachable Git history contains 1,901 commits: 351 in August, 587 in September, 618 in October, 294 in November and 51 through December 15, by author date. Of these, 962 subjects use the `fix` prefix and 351 use `feat`. Counts are reproducible from `git log --format='%as %s' e18e7b6be0693652dbc08c572fcf4161bd92e61c`, grouping dates by month and matching the prefix before the first `(`, `:` or `!`. Integration-branch commits are included. These labels show sustained repair activity alongside new development; they do not count distinct defects or measure time spent.

The public records explain specific rework: operators found dead ends that component tests missed; local fixes multiplied before the team looked for a shared cause; and the team later moved or removed whole responsibilities. A smaller first release that delegated to the host, used one admission rule, and tested one work item across refusal, resume and acceptance could have exposed some of these seams earlier. That is a design alternative, not a measured speedup: the host handoff gave up a proof property, and the original plan required more than one workflow. The history does not identify a missed deadline, a single development finish date, or how much time went to design, implementation, review, outages or waiting.

Acceptance of the original replacement floor, total attempts, human effort, total cost and cost per accepted result are unknown.

## Uncertainty and follow-up

The reports and postmortem are project-authored and share underlying incidents; they are not independent reproductions. The public history omits [pre-public design and issue history](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/provenance.md#L5-L16). The timing account uses public Git and selected public work records, not a complete work-item or effort census. The definitive transition trigger remains unknown. The linked sources were checked on December 15, 2026 UTC. Revisit with dated acceptance evidence or comparable end-to-end effort for a smaller design.

## Derived lessons

- [Replace the boundary when local repair cannot protect the result](../lessons/replace-the-boundary.md#observations-and-explanation). Advance's conflicting archive views prompted a different ownership model in the postmortem; neither the original trigger nor a successful cutover follows from that interpretation.
- [Separate authority, durability and known effect](../lessons/one-writer-per-fact.md#observations-and-explanation). One writer addresses the competing views. It does not prevent a failure after commit, as Concord's checkpoint repair illustrates.
- [Carry evidence identity to its consumer](../lessons/transport-evidence-identity.md#observations-and-explanation). Advance's recorded run ID could not be resolved; Concord's worker report could lose exact identity in transit. These are different failures at the same handoff boundary, not proof that one mechanism caused both.
- [Keep the next ordinary action usable](../lessons/recover-after-refusal.md#applying-the-lesson). Advance recovery called the workflow it needed to recover; Concord had recovery routes that could refuse or remain invisible. Test refusal and the next action together, not just the guard.
- [Trace what each control protects before removing it](../lessons/retire-duplicate-controls.md#applying-the-lesson). Advance narrowed overlapping repair tools. Concord handed launch back to the host and explicitly stopped attesting which subagent produced a result. Removing the machinery is not the same as preserving every assurance.
- [Count the human work behind a tidy result](../lessons/count-operator-work.md#applying-the-lesson). Advance's [manual cleanup](advance-manual-cleanup.md#example-a-tidy-view-depended-on-repeated-human-cleanup) hid work from a measurement; Concord's commit and merge counts likewise omit intervention, rejected attempts and maintenance. Compare designs on accepted work and total effort, not visible activity alone.
