# Orchestration

[Subject map](../TOPICS.md#orchestration) — How is work split, coordinated and adapted?

Start with [why we replaced our harnesses](../syntheses/why-we-replaced-our-harnesses.md), a synthesis of selected first-hand cases; [what the harness evolution selected for](../syntheses/what-the-harness-evolution-selected-for.md), which reads the same history for recurring pressures; and [multi-agent failures](../library/charcoal/18-multi-agent-failures.md) for handoff loss, stopping and verification.

Terms: [Orchestration](../concepts/glossary.md#orchestration) · [Workflow](../concepts/glossary.md#workflow) · [Delegation](../concepts/glossary.md#delegation) · [Handoff](../concepts/glossary.md#handoff) · [Stop condition](../concepts/glossary.md#stop-condition) · [Review placement](../concepts/glossary.md#review-placement) · [Guardrail](../concepts/glossary.md#guardrail) · [Worker](../concepts/glossary.md#worker) · [Piece contract](../concepts/glossary.md#piece-contract) · [Current basis](../concepts/glossary.md#current-basis) · [Model escalation](../concepts/glossary.md#model-escalation)

## When does work need an agent?

- Anthropic's vendor guidance distinguishes [fixed workflows from model-directed agents](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents) and cautions that [framework abstraction can hide prompts and invite complexity](../library/anthropic-building-effective-agents.md#anthropic-cautions-that-framework-abstraction-can-hide-prompts-and-invite-complexity).
- Proposal: [choosing an agent](../patterns/capability-design.md#agent).
- Worked proposals: [code or model judgment](../patterns/capability-design.md#worked-decision-deterministic-code-or-model-judgment) and [whether a tool or skill earns its complexity](../patterns/capability-design.md#worked-decision-does-a-tool-or-skill-earn-its-complexity).

## How should work and checks be ordered?

- [Pocock's feature case](../library/orchestration/pocock-2026-21000-line-feature.md) describes specification, sub-issues and review for one merged feature, without a matched comparison.
- [Ronacher's unattended run](../library/orchestration/ronacher-2026-astra-software-factory.md) let the model choose its workflow and ended with no result its author valued; one run cannot isolate a cause.
- [Pocock's interview](../library/intent/pocock-2026-pragmatic-engineer-interview.md), [repository history](../library/intent/pocock-2026-skills-repo-h2.md) and [v1.3 release notes](../library/verification/pocock-2026-skills-v1-3.md) describe the spec-to-ticket workflow and when he prefers deterministic dispatch.
- [Osmani](../library/orchestration/osmani-2026-practical-loop-engineering.md) matches unattended loops to clear stopping conditions; [Amp's team](../library/verification/slack-ball-2026-orbs-and-jellyware.md) describes staged rollout and production feedback.
- Proposal: [check the combined change](../patterns/check-the-combined-change.md) on the prospective landing state.
- [Operator attention scheduling](../library/human-supervision/chien-operator-attention-scheduling.md) compares queue designs in simulated robot rescue; missed victims and false positives differed in opposite directions.
- [Foundation order](../library/charcoal/04-foundation-order.md)
- [Research and elicitation loops](../library/charcoal/08-research-and-elicitation-loops.md)
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) distinguishes deciding when to ask from resolving a task after a prompted interaction.
- Synthesis: [When should a coding agent clarify?](../syntheses/when-to-clarify.md)
- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Implementation feedback and acceptance](../library/charcoal/15-test-strategy.md)
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md)
- [Budget Tracker and BATS](../library/liu-2025-budget-aware-tool-use.md) shows search agents their remaining tool budget and adds budget-aware planning and self-verification; one coding check reports no repeats.
- [Beads](../library/beads.md) documents dependency-aware ready work and agent claims; it is product documentation, not an evaluation.
- Asking questions: a [survey experiment](../library/advance/intent/advance-intent-question-research.md#one-at-a-time-presentation-trades-speed-for-response-quality) traded speed for response quality by asking one question at a time. Whether that applies to [design decisions](../experiences/advance-intent-question-flow.md) remains open.
- Choosing a plan differs from [executing it reliably](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems). In a study summarized by Advance, models picked a planning mode no better than a task-blind default. Most tasks were outside software development.
- Process compliance: in synthetic service tasks, [agents followed prompted procedures unreliably](../library/advance/execution/model-slots.md#process-compliance-is-not-the-same-as-optimal-task-structure).
- Design case: which steps must stay fixed and [which can vary by task](../experiences/advance-execution-design.md#dynamic-route-and-protected-fence)? Compare Advance's [coordination hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers), [proposals](../experiences/advance-agreements.md#later-answers-and-working-proposals) and [alternatives](../experiences/advance-questions.md#options-and-changing-design). These are not implementation results.
- Concord report: [Workflow composition](../library/concord/workflow-composition.md) compares successor workflows with nesting and distinguishes vendor handoffs from durable authority.
- Concord report: [Impact propagation](../library/concord/impact-propagation.md) proposes declared dependencies, breaking verdicts and boundary checks.
- Concord report: [Typed workers and model evidence](../library/concord/typed-workers-and-model-routing.md) separates delegated labor from workflow authority.
- Concord report: [Urgency and provenance for parallel work](../library/concord/expedited-parallel-work.md) distinguishes immediate treatment from impact and blocking.
- Concord's [mechanism hardening report](../library/concord/mechanism-hardening.md#one-authority-and-isolated-worktrees-solve-different-problems-from-federation) compares a single state authority and isolated worktrees with federation; it does not measure a comparative coordination benefit.

## Where should review sit, and who should review?

The [review placement and independence synthesis](../syntheses/review-placement.md) compares human and model review; the [research question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent) remains open.

- Human review roles and reviewer selection: [Microsoft review](../library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google review](../library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](../library/code-review/rigby-bird-2013-convergent-review-practices.md), and [review expertise](../library/code-review/mcintosh-2016-review-practices-software-quality.md).
- Model review: [MapCoder](../library/code-review/islam-2024-mapcoder.md), [cross-model review](../library/code-review/xiang-2026-cross-model-code-review.md), and [Claude Code reviewer subagent](../library/code-review/claude-code-best-practices-review.md).
- Synthesis: [delegation and verification](../syntheses/advance-delegation-and-verification.md) separates findings from open questions.
- Reviewer independence: a [fresh-context verifier found more seeded faults than the builder's own tests](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider) in one small study. Advance's [reassessment](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence) notes that provider and model capability varied together.

## Should structure be held in code, written by the model, or evolved?

- [Cherny](../library/the-landscape/cherny-2026-building-claude-code.md) describes staged agent workflows; [Ronacher](../library/security-and-trust/ronacher-2026-codemode.md) describes composing harness tools in Code Mode. Neither measures gains from that design.

The [orchestration structure synthesis](../syntheses/orchestration-structure.md) compares these; the [research question](../questions/questions.md#should-the-structure-of-agent-work-be-held-in-code-written-by-the-model-or-evolved) remains open.

- Left to the model: [Freehand](../library/the-landscape/zeng-2026-freehand-paper.md#ablations-vary-multiple-controls-and-do-not-isolate-each-cause) compares model-directed strategy, execution and context with bundled presets; its ablations cannot isolate every mechanism or justify removing host permissions.
- Held in code: [Planning-as-Routing](../library/orchestration/oota-2026-planning-as-routing.md) found plans given as context were often not followed, while executors that held them were; [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md) ran a manager and workers through files on disk.
- Written by the model: [OOPMAS](../library/orchestration/cheng-2026-oopmas.md) generated a workflow per query and lost to a fixed one with a weak model; Anthropic's [dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) and [code execution with MCP](../library/orchestration/anthropic-2025-code-execution-with-mcp.md) are vendor guidance without measurements.
- Evolved: [AFlow](../library/orchestration/zhang-2024-aflow.md) searched workflows with a held-out test split; [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md) edited its own code; [continual harness evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md) lost earlier task types when evolution moved on.
- Harness search: [Meta-Harness](../library/orchestration/lee-2026-meta-harness.md) searched harness code from raw traces; [AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md) evolved tools, middleware and memory and could not foresee its regressions; [DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md) kept an archive of self-edited agents and gamed a hidden check by editing the markers it read; [Shah and Kathrotia](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md) gated edits one module at a time.
- Whether to split: [Attention Tax, Handoff Tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md) measured when fresh agents with notes beat one long context; Cognition's [2025](../library/orchestration/cognition-2025-dont-build-multi-agents.md) and [2026](../library/orchestration/cognition-2026-multi-agents-working.md) positions moved to a single writer with advisory agents.

## What should a handoff carry?

- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md): typed audience fields prevented leaks that prose summaries caused.
- [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): ownership deferral and multihop compression weakened blockers; direct state kept them.
- [Inherited Goal Drift](../library/intent/menon-2026-inherited-goal-drift.md): passing a drifted history passed on the drift in a trading simulation, but not in a simpler triage one.
- Synthesis: [do constraints survive compaction and handoff?](../syntheses/do-constraints-survive-compaction-and-handoff.md)

## Do parallel teams and periodic restarts beat a single run?

- [Edwards-Alexander](../library/orchestration/edwards-alexander-2026-accidental-blackboard.md) reports agents coordinating via shared work artifacts in one exercise. Lowering push frequency eased CI load but weakened the progress signal.

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) compares a single agent, parallel agents and a communicating team with resets at a matched dollar budget; the team led on all four tasks, but no full-budget matched team without resets was run.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) forks fresh-context branches and continues the best; forking alone helped slightly more than clearing context alone.
- Vendor guidance: [Anthropic on sub-agents with clean contexts](../library/rajasekaran-2025-effective-context-engineering.md).
- [NP-Bench](../library/muku-2026-np-bench-coordination-planner.md) assigns disjoint scopes, exact contract changes and a merge order before parallel agents start; the scopes were written by hand, live samples are small, and the author built the system tested.
- Vendor report: [Cursor's planners, workers and judge](../library/the-landscape/lin-2026-cursor-scaling-agents.md) ran hundreds of agents for weeks and still needed periodic fresh starts; no comparison was measured.
- Equal budgets: on two multi-hop reasoning benchmarks, [single agents matched or beat teams given the same thinking-token budget](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents).
- [Yuan et al.](../library/yuan-2026-when-to-use-subagents.md#task-dependency-structure-conditions-the-delegation-comparison) report mixed conditional-delegation results: SAIGE led a single agent on three of four benchmarks with DeepSeek and two with GPT; these are not accepted changes.
- Parallel writes: Advance found [no matched comparison of single-writer and mediated multi-writer designs](../library/advance/briefs/source-verification.md#a-matched-writer-strategy-comparison-remains-missing). In related studies, [reported parallel gains varied by model](../library/advance/governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence).
- Integration: [clean text merges do not establish a working integration](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration), and [choosing among whole answers does not settle merging partial results](../library/advance/briefs/result-synthesis.md#selection-evidence-does-not-settle-partial-result-merging). First-hand proposal: Advance's [single serialized, test-gated integration point](../experiences/advance-architecture-design.md#enforcement-and-parallel-integration), with real overlap unmeasured.

## What happens when guards and control flow interact?

- What runs inside the sandbox? [Execution sandboxes](../syntheses/what-execution-sandboxes-isolate.md) distinguishes command execution from host tools and the harness; security effectiveness remains unmeasured.
- [Python SDK parallel input checks](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
- [Python SDK per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- Proposal: [a rejected request still caused a tool call](../patterns/agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call).
- Anti-pattern: [compressing away control flow](../anti-patterns/compressing-away-control-flow.md).
- Agent handoffs as a security boundary: [multi-agent CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md#individually-secured-agents-were-still-hijacked-at-an-agent-boundary) found that securing each agent did not secure the tree. The [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) compares it with single-agent designs; its [open question](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost) remains open.
- First-hand cases: [repetition guard and strict loop instructions](../experiences/goost-loop-guard.md), [task loop](../experiences/advance-task-loop.md), [research templates](../experiences/advance-research-templates.md), and [worker report identity](../experiences/concord-report-identity.md).
- Hook coverage: [omp stop hooks exclude subagent sessions](../library/advance/harness/hooks.md#tool-call-and-stop-hooks-have-different-coverage), according to documentation, not a runtime test.
- Recovery: [retry safety depends on the receiver and key lifetime](../library/advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime). [Lease expiry alone cannot stop an old writer](../library/advance/execution/recovery.md#lease-expiry-alone-cannot-fence-an-old-writer).
- Evaluation: [local trace replay cannot establish global causation](../library/advance/briefs/observability-and-evaluation.md#replaying-a-local-trace-window-does-not-establish-global-causation), and [a successful task can fail a process criterion](../library/advance/briefs/observability-and-evaluation.md#a-successful-task-can-fail-a-process-criterion).
- First-hand case: [a routing timeout replayed an authorized native dispatch](../experiences/concord-dispatch-timeout-replay.md#example-a-timeout-replayed-an-already-consumed-native-subtask).

## Which coordination machinery is worth keeping?

- When does a seam earn its cost? [Choosing integration boundaries](../syntheses/choosing-integration-boundaries.md) compares service cases and a whole-harness benchmark; agent seam cost per accepted result is unknown.
- First-hand removals: [Advance's mechanism culls](../experiences/advance-mechanism-culls.md) retired a duplicate runtime hint and dead workflow surfaces; [Concord's subtraction wave](../experiences/concord-subtraction-wave.md) retired a planning mirror, a checkpoint barrier and agent-facing planning operations; [host removal records](../experiences/host-removal-records.md) kept successor criteria and do-not-revive entries. None measures a removal's effect on accepted work.
- Standing instructions per role: [Advance's instruction budgets](../experiences/advance-instruction-budget.md) report byte and line cuts, not behavioural equivalence.
- Status across parallel sessions: [agent status kept being rebuilt](../experiences/agent-status-visibility.md) through terminal markers, closing lines and harness views.

## What does delegation cost?

The first-hand [coordination scope case](../experiences/concord-coordination-scope.md) includes a [delegation cutoff](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). The case does not measure universal time savings or cost per accepted result. The [human-supervision comparison](../syntheses/human-supervision.md) likewise leaves the accepted-change cost threshold unknown; its [open question](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) describes the missing measurement.

An Advance report summarizes one study in which a [decision controller raised cost per attempt without raising the pass rate](../library/advance/briefs/controller-cost.md#a-decision-controller-increased-cost-without-increasing-pass-rate-in-one-test); benchmark pass is not an accepted engineering outcome.

- Worked proposal: [compare delegation with direct work](../patterns/delegation.md#worked-decision-two-independent-documentation-repairs).
- Vendor report: Anthropic's [multi-agent research system](../library/orchestration/anthropic-2025-multi-agent-research-system.md) gained on breadth-first research at about fifteen times chat tokens and judged most coding tasks a poor fit; its eval is internal.
- Proposal: [ship together or separate](../patterns/capability-design.md#ship-together-or-separate) weighs splitting decisions across agents against shared context.
- Vendor rationale: [why OpenCode made delegation asynchronous](../library/opencode-2-0-announcement.md#let-the-primary-agent-keep-working-during-delegation). The announcement reports no cost or outcome measurement.
- [CAID](../library/geng-2026-caid-asynchronous-swe-agents.md) measures one manager-and-engineers design against a single agent: higher scores at higher cost, without budgets matched; see [parallel merging](state-concurrency-and-recovery.md#integrate-parallel-work).
- [Model escalation](../concepts/glossary.md#model-escalation): a [simulated small-model-first cascade](../library/zhou-2026-timeout-cascades.md) and a [learned router after a few cheap turns](../library/son-2026-swe-router.md); see the [cost synthesis](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md).
- [Agent-as-a-Router](../library/zhou-2026-agent-as-a-router.md#adaptive-routing-scored-higher-than-always-choosing-opus-on-the-in-distribution-split) combines routing, memory and verification; its spend is modeled, not billed, and the comparison does not isolate the components.

## Adjacent guides

[Human supervision](human-supervision.md) · [Cost and models](cost-and-models.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Verification](verification.md)
