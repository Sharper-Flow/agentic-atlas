+++
id = "concord-impact-propagation"
title = "Concord research on cross-workflow impact propagation"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R3-impact-propagation.md"
kind = "research report"
date = "2026-08-06"
topics = ["orchestration", "state-concurrency-and-recovery", "information-organization"]
related = ["advance-retrieval-graph-retrieval"]
+++

# Concord research on cross-workflow impact propagation

## Scope and currency

The report records acceptance on 2026-08-06; a separate publication date is unknown. Last checked: 2026-12-15. The operator accepted the proposal in [CD-0006 R3](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0006-concord-root-product-policy.md#L165-L177). Acceptance is not evidence of implementation or effect. Later decisions or source revisions may change applicability. Topics: [Orchestration](../../TOPICS.md#orchestration), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery), [Information organization](../../TOPICS.md#information-organization).

## Evidence

### Declared edges bound the downstream impact query

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R3-impact-propagation.md#L17-L36) proposes that workflows declare changed entities and hard or soft dependencies, then compute affected downstream workflows by reverse-edge query at completion. [Bazel's query guide](https://bazel.build/query/guide#reverse-dependencies) describes `rdeps(u, x)` within a specified universe. The guide also describes implicit rule dependencies, contrary to the [report's claim](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R3-impact-propagation.md#L70-L73) that precision comes entirely from explicit BUILD-file edges. Neither a declared edge nor a reverse query proves that all real dependencies have been declared or that every returned dependency breaks. The report is a design synthesis and the guide is primary documentation, not a test of Concord. Independent reproduction, declaration completeness and end-to-end effectiveness are unknown.

This proposal **extends** [Advance's comparison of retrieval families](../advance/retrieval/graph-retrieval.md#retrieval-families-have-different-failure-modes) from finding code or text to change-impact propagation over declared workflow edges. The Advance review reports that structural tools can surface hidden multi-hop dependencies but carry query cost, and agents can skip them when they are optional; the report instead makes the reverse query mandatory at boundaries and confines inferred overlap to suggestions. Neither source measures how many real dependencies declared edges miss.

### Breaking verdicts and boundary checks limit blocking

The [proposal](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R3-impact-propagation.md#L41-L66) classifies downstream impact at consequential boundaries, blocks on a breaking change with a hard declared dependency or failed conformance, and permits heuristics to suggest but not create blocking edges. Stamped entity hashes detect changes when notice delivery is uncertain. [Pact's documentation](https://docs.pact.io/pact_broker/can_i_deploy) describes verification results between consumer and provider versions and a deployment gate; it depends on published contract results and recorded deployments. [Optimistic Offline Lock](https://martinfowler.com/eaaCatalog/optimisticOfflineLock.html) validates conflict and applies updates within one system transaction. These examples inform distinct mechanisms, not proof that a hash comparison alone enforces a safe distributed gate. No workflow-impact evaluation or independent reproduction was reported.

### Keyed notices need explicit delivery and retention semantics

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R3-impact-propagation.md#L28-L39) proposes durable, idempotent notices atomically written with completion and keyed so the latest per entity wins. The [Kafka compaction documentation](https://docs.confluent.io/kafka/design/log_compaction.html) supports the latest-value analogy but says compaction is asynchronous, duplicates can remain, and delete tombstones expire. It does not provide atomic cross-authority completion or acknowledgment. The report's keying by entity also needs careful interpretation where several downstream workflows need distinct acknowledgments. Whether the proposal prevents missed notices or preserves every consumer's required history is untested; implementation, artifact functionality and independent reproduction are unknown.
