+++
id = "concord-typed-workers-and-model-routing"
title = "Concord: typed workers and model routing"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R6-typed-workers-and-model-routing.md"
kind = "research report"
date = "2026-08-11"
topics = ["orchestration", "cost-and-models", "verification"]
related = ["charcoal-multi-agent-failures"]
+++

# Concord: typed workers and model routing

## Scope and currency

Report dated 2026-08-11; last checked 2026-12-15. The report proposes a worker contract and host boundary, not an evaluated orchestration system. OpenCode behavior and Concord decisions can change with versions. Topics: [Orchestration](../../TOPICS.md#orchestration), [Cost and models](../../TOPICS.md#cost-and-models), [Verification](../../TOPICS.md#verification).

## Evidence

### Worker contracts and host processes have different owners

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R6-typed-workers-and-model-routing.md#L94-L116) proposes versioned lane contracts, schemas and evidence owned by Concord, while the host starts workers. Workers perform bounded labor without owning workflow transitions. This is an architectural argument, not evidence that boundary failures are prevented in production. The report provides no measured cost comparison or independent reproduction. It **extends** [multi-agent failure analysis](../charcoal/18-multi-agent-failures.md#define-acceptance-before-delegation) with a proposed authority boundary.

### Cross-model review benefits remain unmeasured in the report

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R6-typed-workers-and-model-routing.md#L165-L183) proposes paired seeded-defect comparisons and reports no Concord comparison at the time. Different model identities alone do not prove independent errors or improved review. Artifact functionality and independent reproduction are unknown; application to other systems and models is uncertain.

## Decisions

The [accepted decision](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0017-typed-workers-and-model-routing.md#L20-L47) differs materially from the report: lane definitions are model-neutral and the host resolves the model; the adapter does not pin it. [Readback](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0017-typed-workers-and-model-routing.md#L68-L86) records the executing identity but does not detect substitution against an intended model. Current [OpenCode documentation](https://opencode.ai/docs/agents/) says an unconfigured subagent inherits the parent model; this does not establish historical behavior. Acceptance is not evidence of effect.
