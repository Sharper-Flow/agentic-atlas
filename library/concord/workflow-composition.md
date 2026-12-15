+++
id = "concord-workflow-composition"
title = "Concord research on workflow composition"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R1-workflow-composition.md"
kind = "research report"
date = "2026-08-06"
topics = ["orchestration", "state-concurrency-and-recovery"]
related = ["anthropic-building-effective-agents", "openai-agents-python-guardrails"]
+++

# Concord research on workflow composition

## Scope and currency

The report records acceptance on 2026-08-06, not a separate publication date. Last checked: 2026-12-15. The operator accepted the recommendation in [CD-0006 R1](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0006-concord-root-product-policy.md#L138-L148). Acceptance is a decision, not evidence of implementation or effect. The report and decision are historical; later decisions or product versions may differ. Vendor documentation checked below may have changed since the report. Topics: [Orchestration](../../TOPICS.md#orchestration), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Successor workflows trade nested recovery for explicit handoff

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R1-workflow-composition.md#L10-L22) compares independent forward-linked successors, parent/child execution with waiting and aggregation, and arbitrary graphs or recursion. Concord proposes completing one workflow before independently starting its successor, deferring parent/child until a measured scenario warrants it ([recommendation](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R1-workflow-composition.md#L53-L64)). This is design reasoning, not a measured comparison of recovery costs or accepted results. Artifact functionality and independent reproduction are unknown. Applicability depends on whether a task needs live child control or aggregation.

The [Temporal documentation](https://docs.temporal.io/design-patterns/continue-as-new) describes an atomic new execution with the same workflow ID and explicitly passed state. That is continuity of one logical workflow, not proof of independently governed successor work. The [OpenAI handoff documentation](https://openai.github.io/openai-agents-python/handoffs/) describes agent transfer within one run, with conversation history forwarded by default; it does not establish independent workflow authority. The [LangGraph handoff guide](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs) describes state-driven transitions and subgraphs using `Command.PARENT`; its example shares parent graph history. These mechanisms are analogies, not equivalent implementations. Vendor documentation specifies intended behavior, not observed Concord behavior; version and independent reproduction are unknown.

This proposal **extends** [Anthropic's fixed-workflow versus model-directed-agent distinction](../anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents) by comparing lifecycle and recovery boundaries, rather than how the next action is selected. It **qualifies** [OpenAI's per-tool guardrail boundary](../openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation): transfer is not itself an independently durable workflow boundary, and the current handoff guide says function-tool guardrails do not apply to handoffs.

### Recursion incidents do not establish a universal ban on nesting

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R1-workflow-composition.md#L44-L52) cites recursion failures. An [Argo issue](https://github.com/argoproj/argo-workflows/issues/11499) reports a deliberately nonterminating recursive workflow; a [Conductor user](https://github.com/Netflix/conductor/issues/2110) reports stack overflows and queue growth from deep recursive subworkflows. These are user reports, not independent replications. The cited [Flyte pull request](https://github.com/flyteorg/flytekit/pull/3441) proposes a depth-50 guard for recursive execution synchronization; it was open when checked, not evidence of a shipped workflow-nesting limit. These examples establish concrete failure modes, not that all production systems reject arbitrary graphs. Versions and prevalence are unknown; no tests were rerun. The report's token-cost figure was not independently checked and does not establish a universal multiplier.
