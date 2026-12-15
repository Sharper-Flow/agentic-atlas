# Orchestration

[Subject map](../TOPICS.md#orchestration) — How is work split, coordinated and adapted?

Start with [why we replaced our harnesses](../syntheses/why-we-replaced-our-harnesses.md), a synthesis of selected first-hand cases, and [multi-agent failures](../library/charcoal/18-multi-agent-failures.md) for handoff loss, stopping and verification.

Also start with the [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md), which separates findings from open questions.

## When does work need an agent?

- Anthropic's vendor guidance distinguishes [fixed workflows from model-directed agents](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents) and cautions that [framework abstraction can hide prompts and invite complexity](../library/anthropic-building-effective-agents.md#anthropic-cautions-that-framework-abstraction-can-hide-prompts-and-invite-complexity).
- Proposal: [choosing an agent](../patterns/capability-design.md#agent).

## How should work and checks be ordered?

- Proposal: [check the combined change](../patterns/check-the-combined-change.md) on the prospective landing state.
- [Operator attention scheduling](../library/human-supervision/chien-operator-attention-scheduling.md) compares queue designs in simulated robot rescue; missed victims and false positives differed in opposite directions.
- [Foundation order](../library/charcoal/04-foundation-order.md)
- [Research and elicitation loops](../library/charcoal/08-research-and-elicitation-loops.md)
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) distinguishes deciding when to ask from resolving a task after a prompted interaction.
- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Implementation feedback and acceptance](../library/charcoal/15-test-strategy.md)
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md)

## Where should review sit, and who should review?

The [review placement and independence synthesis](../syntheses/review-placement.md) compares human and model review; the [research question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent) remains open.

- Human review roles and reviewer selection: [Microsoft review](../library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google review](../library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](../library/code-review/rigby-bird-2013-convergent-review-practices.md), and [review expertise](../library/code-review/mcintosh-2016-review-practices-software-quality.md).
- Model review: [MapCoder](../library/code-review/islam-2024-mapcoder.md), [cross-model review](../library/code-review/xiang-2026-cross-model-code-review.md), and [Claude Code reviewer subagent](../library/code-review/claude-code-best-practices-review.md).

## Should structure be held in code, written by the model, or evolved?

The [orchestration structure synthesis](../syntheses/orchestration-structure.md) compares these; the [research question](../questions/questions.md#should-the-structure-of-agent-work-be-held-in-code-written-by-the-model-or-evolved) remains open.

- Held in code: [Planning-as-Routing](../library/orchestration/oota-2026-planning-as-routing.md) found plans given as context were often not followed, while executors that held them were; [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md) ran a manager and workers through files on disk.
- Written by the model: [OOPMAS](../library/orchestration/cheng-2026-oopmas.md) generated a workflow per query and lost to a fixed one with a weak model; Anthropic's [dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) and [code execution with MCP](../library/orchestration/anthropic-2025-code-execution-with-mcp.md) are vendor guidance without measurements.
- Evolved: [AFlow](../library/orchestration/zhang-2024-aflow.md) searched workflows with a held-out test split; [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md) edited its own code; [continual harness evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md) lost earlier task types when evolution moved on.
- Harness search: [Meta-Harness](../library/orchestration/lee-2026-meta-harness.md) searched harness code from raw traces; [AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md) evolved tools, middleware and memory and could not foresee its regressions; [DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md) kept an archive of self-edited agents and gamed a visible check; [Shah and Kathrotia](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md) gated edits one module at a time.
- Whether to split: [Attention Tax, Handoff Tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md) measured when fresh agents with notes beat one long context; Cognition's [2025](../library/orchestration/cognition-2025-dont-build-multi-agents.md) and [2026](../library/orchestration/cognition-2026-multi-agents-working.md) positions moved to a single writer with advisory agents.

## Do parallel teams and periodic restarts beat a single run?

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) compares a single agent, parallel agents and a communicating team with resets at a matched dollar budget; the team led on all four tasks, but no full-budget matched team without resets was run.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) forks fresh-context branches and continues the best; forking alone helped slightly more than clearing context alone.
- Vendor guidance: [Anthropic on sub-agents with clean contexts](../library/rajasekaran-2025-effective-context-engineering.md).

## What happens when guards and control flow interact?

- [Python SDK parallel input checks](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
- [Python SDK per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- Proposal: [a rejected request still caused a tool call](../patterns/agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call).
- Anti-pattern: [compressing away control flow](../anti-patterns/compressing-away-control-flow.md).
- Agent handoffs as a security boundary: [multi-agent CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md#individually-secured-agents-were-still-hijacked-at-an-agent-boundary) found that securing each agent did not secure the tree. The [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) compares it with single-agent designs; its [open question](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost) remains open.
- First-hand cases: [repetition guard and strict loop instructions](../experiences/goost-loop-guard.md), [task loop](../experiences/advance-task-loop.md), [research templates](../experiences/advance-research-templates.md), and [worker report identity](../experiences/concord-report-identity.md).

## What does delegation cost?

The first-hand [coordination scope case](../experiences/concord-coordination-scope.md) includes a [delegation cutoff](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). The case does not measure universal time savings or cost per accepted result. The [human-supervision comparison](../syntheses/human-supervision.md) likewise leaves the accepted-change cost threshold unknown; its [open question](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) describes the missing measurement.

- Vendor rationale: [why OpenCode made delegation asynchronous](../library/opencode-2-0-announcement.md#let-the-primary-agent-keep-working-during-delegation). The announcement reports no cost or outcome measurement.

## Advance v2 (December 2026)

[Advance v2 batch entry point](../inbox/advance-v2.md).

Advance v2 decisions and proposals are first-hand design history, not Atlas decisions or evidence of an implemented system.

- Research: [hooks and stop coverage](../library/advance/harness/hooks.md); [model slots and compliance](../library/advance/execution/model-slots.md); [fresh verification context](../library/advance/execution/verification.md); [parallel integration](../library/advance/execution/parallel-merging.md); [plan execution versus plan choice](../library/advance/execution/dynamic-orchestration.md); [retry safety and fencing](../library/advance/execution/recovery.md).
- Research: [controller cost](../library/advance/briefs/controller-cost.md); [partial-result synthesis](../library/advance/briefs/result-synthesis.md); [equal-budget agent comparisons](../library/advance/briefs/budgets-and-stopping.md); [trace replay and process criteria](../library/advance/briefs/observability-and-evaluation.md); [missing writer-strategy comparison](../library/advance/briefs/source-verification.md); [bounded parallelism evidence](../library/advance/governance/transfer-screen.md); [question presentation](../library/advance/intent/advance-intent-question-research.md).
- First-hand: [dynamic route and protected fence](../experiences/advance-execution-design.md#dynamic-route-and-protected-fence); [question flow](../experiences/advance-intent-question-flow.md); [coordination hypotheses (H01, H03, H15)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers); [orchestration working proposals](../experiences/advance-agreements.md#later-answers-and-working-proposals); [dynamic orchestration options](../experiences/advance-questions.md#options-and-changing-design); [architecture enforcement and parallel integration](../experiences/advance-architecture-design.md#enforcement-and-parallel-integration).

## Adjacent guides

[Human supervision](human-supervision.md) · [Cost and models](cost-and-models.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Verification](verification.md)
