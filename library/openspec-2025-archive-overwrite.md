+++
id = "openspec-2025-archive-overwrite"
title = "OpenSpec: concurrent changes overwrote scenarios during archive"
source = "OpenSpec commit fef961f6e3e21fadc20074b2042d47d578936821, https://github.com/Fission-AI/OpenSpec/commit/fef961f6e3e21fadc20074b2042d47d578936821"
kind = "repository incident report"
date = "2025-10-22"
topics = ["state-concurrency-and-recovery", "verification", "the-landscape"]
related = ["charcoal-plans-versus-durable-docs"]
+++

# OpenSpec: concurrent changes overwrote scenarios during archive

## Scope and currency

The [pinned commit](https://github.com/Fission-AI/OpenSpec/commit/fef961f6e3e21fadc20074b2042d47d578936821) reports an October 2025 archive incident in OpenSpec's own repository. The commit and report were checked 2026-12-15. The historical report does not establish current behavior; later code or merge handling can change the risk. Topics: [state, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [verification](../TOPICS.md#verification), [the landscape](../TOPICS.md#the-landscape).

## Evidence

### Archiving concurrent changes replaced earlier scenarios

The [commit author](https://github.com/Fission-AI/OpenSpec/commit/fef961f6e3e21fadc20074b2042d47d578936821) reports four concurrent changes modifying the same specs. During archiving, requirement-level replacement initially overwrote scenarios from earlier changes; the author reports manual restoration of missing content and successful archiving of all four changes. The commit supplies first-hand provenance and a resulting diff, but the report alone does not reconstruct every intermediate state or measure incident frequency.

The pinned repository artifacts are available; their functionality has not been checked here, and independent reproduction is unknown. No upstream code was run. The case applies to concurrent updates that replace shared requirement content, not necessarily to other versions or merge algorithms. An earlier [parallel merge plan](https://github.com/Fission-AI/OpenSpec/blob/fe83be5d61602dbd61b903a5d838b96f53caf5bb/openspec-parallel-merge-plan.md), added October 14, records an earlier dropped Windsurf scenario and proposes guards and richer merging. The proposal predates the October 22 incident and is not evidence of current behavior.

A separate [June 24, 2026 user report](https://github.com/Fission-AI/OpenSpec/issues/1246) describes scenario loss when archiving changes against the same requirement. On July 22 a [maintainer closed the report as fixed](https://github.com/Fission-AI/OpenSpec/issues/1246#issuecomment-5049852581) after checking the reporter's case on main. [The merged guard](https://github.com/Fission-AI/OpenSpec/pull/1391) aborts before writing if the incoming block would drop scenarios. On November 30 [maintainers put deterministic merging into maintenance mode](https://github.com/Fission-AI/OpenSpec/issues/2033#issuecomment-7292531329), with correctness fixes still supported. Atlas did not reproduce either incident or independently verify the fix or the latest release.

This **extends** [Charcoal's plan-versus-durable-document distinction](charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics): even when teams retain durable specification content, concurrent promotion or archiving can lose earlier material. Charcoal discusses knowledge classification, not this archive mechanism.
