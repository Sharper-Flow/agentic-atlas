# Subject map

These stable slugs organize research, not claims or citations. Link notes to
the relevant heading and add links to real records here as they arrive.
Browse [open questions](questions/questions.md), [syntheses](syntheses/syntheses.md),
and the [glossary](concepts/glossary.md) alongside this map.
Start the Advance v2 batch at its [intake](inbox/advance-v2.md). Its research
reports and first-hand design cases below are not Atlas decisions.

## Context

`context` — What should an agent know, and when is that context correct?

Research: [context files: runtime versus total tokens](library/advance/briefs/context-files.md);
[missed gold files](library/advance/briefs/retrieval-errors.md);
[graph search cost and edit outcomes](library/advance/briefs/decision-ready-evidence.md);
[unrun rule-delivery evaluation](library/advance/briefs/seeded-constraint-evaluation.md);
[rule-loading formats](library/advance/governance/schema-precedents.md);
[instruction count versus file size](library/advance/governance/transfer-screen.md);
[delivery, scope and obedience](library/advance/governance/constraint-delivery.md);
[Charcoal intent elicitation](library/advance/intent/advance-intent-charcoal.md).

Retrieval research: [one-repository code-map limits](library/advance/retrieval/code-map-measurement.md);
[context fitness beyond brevity](library/advance/retrieval/cafes-review.md);
[context reset hypothesis](library/advance/retrieval/context-inertia.md);
[static index paths](library/advance/retrieval/static-organization.md);
[sufficient and faithful context](library/advance/retrieval/context-quality.md);
[retrieval failure modes](library/advance/retrieval/graph-retrieval.md).

First-hand: [stale permission in the instruction mirror](experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror);
[code-map pilot design, not result](experiences/advance-retrieval-organization-and-code-map.md#example-a-pilot-design-not-a-pilot-result);
[Intent Contract elicitation](experiences/advance-intent-contract-elicitation.md);
[leading context measure and elicitation](experiences/advance-agreements.md#example-context-cost-and-elicitation);
[architecture context budget](experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness);
[context-selection hypotheses (H06, H07)](experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[foundational questions](experiences/advance-questions.md#foundational-questions-crosswalk).
See the [delegation and verification synthesis](syntheses/advance-delegation-and-verification.md)
and the glossary's [context](concepts/glossary.md#context) and [peak request context](concepts/glossary.md#peak-request-context).

- [Communicating with agents: outcomes, proof and what agents may not ask](library/charcoal/02-communicating-with-agents.md)
- [Repository structure: make the root a map, not a manual](library/charcoal/05-repository-structure.md)
- [Architecture documentation: explain where to change and what must remain true](library/charcoal/06-architecture-documentation.md)
- [Agent rules: what deserves standing attention](library/charcoal/09-agent-rules.md)
- [Plans versus durable docs: keep knowledge with a continuing use](library/charcoal/14-plans-versus-durable-docs.md)
- [Session compaction: preserve decisions that cannot be recovered](library/charcoal/16-session-compaction.md)
- [Context quality: judge what an agent receives](library/charcoal/17-context-quality-cafes.md)
- [Charcoal’s guide to agentic coding context](library/charcoal/README.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [How a cited finding can miss the decision it should inform](library/charcoal/concern-and-evidence-linkage.md)
- [CAFE(S)](library/houck-2026-cafes-context-quality.md)
- [Lost in the Middle](library/liu-2024-lost-in-the-middle.md)
- [Context Rot](library/hong-2025-context-rot.md)
- [Meta precomputed context files](library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](library/gloaguen-2026-evaluating-agents-md.md)
- [The State of Context Engineering](library/breunig-2026-state-of-context-engineering.md)
- [Do repository context files help coding agents?](syntheses/do-repository-context-files-help-coding-agents.md)
- [OpenCode v2.5.1 source: Code Mode placement, compaction and file edits](library/opencode-v2-5-1-source.md)
- Cases: [instruction budget](experiences/goost-instruction-budget.md),
  [truncated report](experiences/advance-report-truncation.md),
  [resume context](experiences/concord-resume-context.md),
  [missing screenshot requirement](experiences/concord-instruction-pilot.md).
- Lessons: [preserve executable instructions](lessons/preserve-executable-instructions.md),
  [restore working state](lessons/restore-working-state.md),
  [judge prompt-cache savings by the binding meter](lessons/judge-prompt-cache-savings-by-the-binding-meter.md).

## Intent

`intent` — How do goals and constraints survive discovery and handoffs?

Research: [similarity and seeded omissions](library/advance/intent/advance-intent-gap-analysis.md);
[brownfield evidence before intent](library/advance/intent/advance-intent-brownfield-research.md);
[question coverage and owner judgment](library/advance/intent/advance-intent-question-research.md);
[dispositions and question ordering](library/advance/intent/advance-intent-charcoal.md).

First-hand: [Intent Contract elicitation](experiences/advance-intent-contract-elicitation.md);
[gap finding](experiences/advance-intent-gap-finding.md);
[brownfield start](experiences/advance-intent-brownfield-start.md);
[ownership and silence](experiences/advance-intent-ownership-and-silence.md);
[question flow](experiences/advance-intent-question-flow.md);
[Intent Contract versus Engineering Plan](experiences/advance-foundation.md#choices-and-rationale);
[foundational questions](experiences/advance-questions.md#foundational-questions-crosswalk);
[intent through proposed act points](experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points).

- [Task briefs: name the outcome and its proof](library/charcoal/01-task-briefs.md)
- [Communicating with agents: outcomes, proof and what agents may not ask](library/charcoal/02-communicating-with-agents.md)
- [Greenfield context: what to specify before the first slice](library/charcoal/03-greenfield-context.md)
- [Planning decisions: who owns the unanswered questions](library/charcoal/07-planning-decisions.md)
- [Research and elicitation: carry answers into the specification](library/charcoal/08-research-and-elicitation-loops.md)
- [Elicitation methods: turn an interview into checkable obligations](library/charcoal/11-elicitation-methods.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Charcoal’s guide to agentic coding context](library/charcoal/README.md)
- [CAFE(S)](library/houck-2026-cafes-context-quality.md)
- Cases: [inferred check results](experiences/goost-contract-checks.md),
  [Goost to structured work](experiences/goost-to-advance.md).
- Lesson: [replace the boundary](lessons/replace-the-boundary.md).

## Decision governance

`decision-governance` — Who decides, and how do rules and knowledge change?

Research: [review records versus independent review](library/advance/harness/concord-review.md);
[provenance-link precedents](library/advance/governance/schema-precedents.md);
[promotion and stale instructions](library/advance/governance/promotion-and-staleness.md);
[constraint delivery and checking](library/advance/governance/constraint-delivery.md).

First-hand: [authority and schema inconsistency](experiences/advance-governance-design.md);
[bounded authority and promotion](experiences/advance-agreements.md#example-bounded-authority-and-promotion);
[ownership and silence](experiences/advance-intent-ownership-and-silence.md);
[decision rounds and status](experiences/advance-questions.md#decision-rounds-and-status);
[stale permission in the instruction mirror](experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror);
[architecture contradictions and stale views](experiences/advance-architecture-design.md#contradictions-and-stale-views).

- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Planning decisions: who owns the unanswered questions](library/charcoal/07-planning-decisions.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Plans versus durable docs: keep knowledge with a continuing use](library/charcoal/14-plans-versus-durable-docs.md)
- [How a cited finding can miss the decision it should inform](library/charcoal/concern-and-evidence-linkage.md)
- Lesson: [retire duplicate controls](lessons/retire-duplicate-controls.md).

## Orchestration

`orchestration` — How is work split, coordinated and adapted?

Research: [hooks and stop coverage](library/advance/harness/hooks.md);
[model slots and compliance](library/advance/execution/model-slots.md);
[fresh verification context](library/advance/execution/verification.md);
[parallel integration](library/advance/execution/parallel-merging.md);
[plan execution versus plan choice](library/advance/execution/dynamic-orchestration.md);
[retry safety and fencing](library/advance/execution/recovery.md);
[controller cost](library/advance/briefs/controller-cost.md);
[partial-result synthesis](library/advance/briefs/result-synthesis.md);
[equal-budget agent comparisons](library/advance/briefs/budgets-and-stopping.md);
[trace replay and process criteria](library/advance/briefs/observability-and-evaluation.md);
[missing writer-strategy comparison](library/advance/briefs/source-verification.md);
[bounded parallelism evidence](library/advance/governance/transfer-screen.md);
[question presentation](library/advance/intent/advance-intent-question-research.md).

First-hand: [dynamic route and protected fence](experiences/advance-execution-design.md#dynamic-route-and-protected-fence);
[question flow](experiences/advance-intent-question-flow.md);
[coordination hypotheses (H01, H03, H15)](experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[orchestration working proposals](experiences/advance-agreements.md#later-answers-and-working-proposals);
[dynamic orchestration options](experiences/advance-questions.md#options-and-changing-design);
[architecture enforcement and parallel integration](experiences/advance-architecture-design.md#enforcement-and-parallel-integration).
The [delegation and verification synthesis](syntheses/advance-delegation-and-verification.md) separates findings from open questions.

- [Anthropic on workflows and agents](library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents)
- [Anthropic on framework abstraction](library/anthropic-building-effective-agents.md#anthropic-cautions-that-framework-abstraction-can-hide-prompts-and-invite-complexity)
- [Choosing an agent](patterns/capability-design.md#agent)
- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Research and elicitation: carry answers into the specification](library/charcoal/08-research-and-elicitation-loops.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Test strategy: separate implementation feedback from acceptance](library/charcoal/15-test-strategy.md)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](library/charcoal/18-multi-agent-failures.md)
- [Python SDK parallel input checks](library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- [Agent pitfall and recovery proposal](patterns/agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call)
- [The State of Context Engineering](library/breunig-2026-state-of-context-engineering.md)
- Cases: [repetition guard and strict loop instructions](experiences/goost-loop-guard.md),
  [task loop](experiences/advance-task-loop.md),
  [research templates](experiences/advance-research-templates.md),
  [worker report identity](experiences/concord-report-identity.md),
  [coordination scope](experiences/concord-coordination-scope.md).
- Anti-pattern: [compressing away control flow](anti-patterns/compressing-away-control-flow.md).
- Synthesis: [why we replaced our harnesses](syntheses/why-we-replaced-our-harnesses.md).
- Review roles and reviewer selection: [Microsoft review](library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google review](library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](library/code-review/rigby-bird-2013-convergent-review-practices.md), [review expertise](library/code-review/mcintosh-2016-review-practices-software-quality.md), [MapCoder](library/code-review/islam-2024-mapcoder.md), [cross-model review](library/code-review/xiang-2026-cross-model-code-review.md), [Claude Code reviewer subagent](library/code-review/claude-code-best-practices-review.md)

## Human supervision

`human-supervision` — When can one person follow several agents, spot trouble
and intervene in time?
See [ParallelPilot](library/human-supervision/long-parallelpilot.md),
[action approval](library/human-supervision/wu-action-approval.md), and the
[comparison](syntheses/human-supervision.md).

## Verification

`verification` — How are results independently checked and escalated?
See the [feedback and acceptance synthesis](syntheses/feedback-and-acceptance.md)
and the [open question](questions/questions.md#how-are-results-independently-checked-and-escalated).

Research: [review records versus independent review](library/advance/harness/concord-review.md);
[fresh verification context and buggy oracles](library/advance/execution/verification.md);
[clean merges that break integration](library/advance/execution/parallel-merging.md);
[newly applicable rules](library/advance/execution/piece-contracts.md);
[controller cost without a pass-rate gain](library/advance/briefs/controller-cost.md);
[underpowered correctness tests](library/advance/briefs/context-files.md);
[retrieval recall versus correctness](library/advance/briefs/retrieval-errors.md);
[similar text versus independent evidence](library/advance/briefs/result-synthesis.md);
[model-judge false rejection](library/advance/briefs/decision-ready-evidence.md);
[budget thresholds and stopping](library/advance/briefs/budgets-and-stopping.md);
[unrun rule-delivery evaluation](library/advance/briefs/seeded-constraint-evaluation.md);
[trace replay and process criteria](library/advance/briefs/observability-and-evaluation.md);
[incompatible evidence grades](library/advance/briefs/source-verification.md);
[read-only checks and semantic correctness](library/advance/checks/advance-checks-threat-evidence.md);
[protected tests and verifier independence](library/advance/governance/transfer-screen.md);
[testing a constraint checker](library/advance/governance/constraint-delivery.md);
[seeded omissions](library/advance/intent/advance-intent-gap-analysis.md).

Paper walkthroughs: [first-pass joins between intent and enforcement](library/advance/checks/advance-checks-first-walks.md);
[second-pass combined-proposal contradictions](library/advance/checks/advance-checks-second-walks.md).

First-hand: [design walks and a local gate](experiences/advance-checks-design-walks.md);
[fourteen walkthrough cases](experiences/advance-checks-walkthrough-cases.md);
[gap finding](experiences/advance-intent-gap-finding.md);
[piece contracts and current basis](experiences/advance-execution-design.md#piece-contracts-and-current-basis);
[governance joins remained proposals](experiences/advance-governance-design.md#example-joins-and-invalidation-remained-proposals);
[independent-acceptance hypothesis (H09)](experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[hidden-test protection question](experiences/advance-agreements.md#later-answers-and-working-proposals);
[independent-validation questions](experiences/advance-questions.md#foundational-questions-crosswalk);
[architecture joins exposed by composition](experiences/advance-architecture-design.md#joins-exposed-by-composition).
See the [open verification question](questions/questions.md#how-are-results-independently-checked-and-escalated),
[independent verification](concepts/glossary.md#independent-verification), the
[delegation and verification synthesis](syntheses/advance-delegation-and-verification.md)
and the [scope-change lesson](lessons/advance-scope-changes.md).

- [CLI output guidance](library/cli-interface-guidelines.md#cli-guidelines-recommend-a-parser-and-separated-output-streams)
- [CLI exit-code guidance](library/cli-interface-guidelines.md#cli-guidelines-recommend-success-and-failure-exit-codes)
- [CLI interactivity guidance](library/cli-interface-guidelines.md#cli-guidelines-recommend-noninteractive-input-behavior)
- [Choosing a CLI tool](patterns/capability-design.md#cli-tool)
- [Choosing an MCP tool](patterns/capability-design.md#mcp-tool)
- [Task briefs: name the outcome and its proof](library/charcoal/01-task-briefs.md)
- [Architecture documentation: explain where to change and what must remain true](library/charcoal/06-architecture-documentation.md)
- [Research and elicitation: carry answers into the specification](library/charcoal/08-research-and-elicitation-loops.md)
- [Agent rules: what deserves standing attention](library/charcoal/09-agent-rules.md)
- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Elicitation methods: turn an interview into checkable obligations](library/charcoal/11-elicitation-methods.md)
- [Static checks: when diagnostic feedback helps](library/charcoal/13-static-checks.md)
- [Test strategy: separate implementation feedback from acceptance](library/charcoal/15-test-strategy.md)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](library/charcoal/18-multi-agent-failures.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](library/charcoal/sources.md)
- [GNU grep exit status](library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception)
- [MCP error channels](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
- [CLI pitfall proposal](patterns/agent-pitfalls.md#cli-a-nonzero-exit-is-treated-as-a-failed-operation)
- Cases: [unresolvable test ID](experiences/advance-evidence-handoff.md),
  [review baseline digest](experiences/concord-review-baseline.md),
  [inferred check results](experiences/goost-contract-checks.md),
  [missing screenshot requirement](experiences/concord-instruction-pilot.md).
- Lessons: [check the grader](lessons/check-the-grader.md),
  [transport evidence identity](lessons/transport-evidence-identity.md).
- Question: [independent checking and escalation](questions/questions.md#how-are-results-independently-checked-and-escalated).
- [Review placement and reviewer independence](syntheses/review-placement.md): synthesis of the records below.
  - Human review size, rate and cost: [Cisco report](library/code-review/cohen-2006-cisco-largest-case-study.md), [Cisco chapter](library/code-review/cohen-cisco-case-study-chapter.md), [Cisco critique](library/code-review/aptekar-cassels-2017-bogus-code-review-study.md), [small-change experiment](library/code-review/baum-2019-working-memory-change-ordering.md), [change decomposition](library/code-review/di-biase-2019-change-decomposition.md), [defect reduction list](library/code-review/boehm-basili-2001-defect-reduction-top-10.md), [delayed issue effect](library/code-review/menzies-2017-delayed-issue-effect.md)
  - What human review achieves: [Microsoft](library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google](library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](library/code-review/rigby-bird-2013-convergent-review-practices.md), [coverage, discussion and expertise](library/code-review/mcintosh-2016-review-practices-software-quality.md)
  - Model self-review and independence: [intrinsic self-correction](library/code-review/huang-2024-llms-cannot-self-correct.md), [self-correction survey](library/code-review/kamoi-2024-when-llms-self-correct.md), [self-preference](library/code-review/panickssery-2024-self-preference.md), [cross-model review](library/code-review/xiang-2026-cross-model-code-review.md), [MapCoder debugging](library/code-review/islam-2024-mapcoder.md)
  - AI review at the pull request: [AutoCommenter](library/code-review/vijayvergiya-2024-autocommenter.md), [CodeRabbit feedback](library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md), [Claude Code reviewer placement](library/code-review/claude-code-best-practices-review.md)

## Information organization

`information-organization` — How do naming and hierarchy support navigation?

Research: [missed gold files](library/advance/briefs/retrieval-errors.md);
[similar text versus independent evidence](library/advance/briefs/result-synthesis.md);
[graph search cost and edit outcomes](library/advance/briefs/decision-ready-evidence.md);
[provenance-link precedents](library/advance/governance/schema-precedents.md);
[one-repository code-map limits](library/advance/retrieval/code-map-measurement.md);
[folder predicates and authority](library/advance/retrieval/folder-responsibility.md);
[context fitness beyond brevity](library/advance/retrieval/cafes-review.md);
[names and navigation aids](library/advance/retrieval/naming.md);
[static index paths](library/advance/retrieval/static-organization.md);
[sufficient and faithful context](library/advance/retrieval/context-quality.md);
[retrieval failure modes](library/advance/retrieval/graph-retrieval.md).

First-hand: [code-map selection and unrun pilot](experiences/advance-retrieval-organization-and-code-map.md);
[separating agreements from proposals](experiences/advance-foundation.md#context);
[naming, graph and static-measure hypotheses (H08, H12–H14)](experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[governance schema inconsistency](experiences/advance-governance-design.md#example-a-schema-developed-an-internal-inconsistency);
[architecture components and stores](experiences/advance-architecture-design.md#components-stores-and-boundaries).

- [Choosing a skill](patterns/capability-design.md#skill)
- [Repository structure: make the root a map, not a manual](library/charcoal/05-repository-structure.md)
- [Architecture documentation: explain where to change and what must remain true](library/charcoal/06-architecture-documentation.md)
- [Plans versus durable docs: keep knowledge with a continuing use](library/charcoal/14-plans-versus-durable-docs.md)
- [Context quality: judge what an agent receives](library/charcoal/17-context-quality-cafes.md)
- [How a cited finding can miss the decision it should inform](library/charcoal/concern-and-evidence-linkage.md)
- [Charcoal’s source register and verification limits](library/charcoal/sources.md)
- [Skill metadata](library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
- [Skill discovery pitfall proposal](patterns/agent-pitfalls.md#skill-the-relevant-instruction-is-never-loaded)
- [Meta precomputed context files](library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](library/gloaguen-2026-evaluating-agents-md.md)
- Case: [manual cleanup](experiences/advance-manual-cleanup.md).

## State, concurrency and recovery

`state-concurrency-and-recovery` — How does work persist, run in parallel and resume?

Research: [clean merges that break integration](library/advance/execution/parallel-merging.md);
[retry safety and fencing](library/advance/execution/recovery.md);
[newly applicable rules](library/advance/execution/piece-contracts.md);
[undoing authority versus invalidating work](library/advance/governance/promotion-and-staleness.md).

Paper walkthroughs: [first-pass joins between intent and enforcement](library/advance/checks/advance-checks-first-walks.md);
[second-pass combined-proposal contradictions](library/advance/checks/advance-checks-second-walks.md).

First-hand: [recovery and uncertain effects](experiences/advance-execution-design.md#recovery-and-effect-uncertainty);
[crash and resume walkthrough](experiences/advance-checks-walkthrough-cases.md#13-crash-and-resume-during-an-increment);
[recovery and amendment conflicts](experiences/advance-checks-design-walks.md#example-combining-proposals-exposes-conflicts);
[serialized merging of verified increments](experiences/advance-agreements.md#example-bounded-authority-and-promotion);
[recovery and merge decisions](experiences/advance-questions.md#decision-id-retrieval-crosswalk);
[architecture enforcement and parallel integration](experiences/advance-architecture-design.md#enforcement-and-parallel-integration).
The [scope-change lesson](lessons/advance-scope-changes.md) draws a design-review caution from paper walkthroughs, not a measured failure rate.

- [Session compaction: preserve decisions that cannot be recovered](library/charcoal/16-session-compaction.md)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](library/charcoal/18-multi-agent-failures.md)
- [MCP error channels](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
- [MCP recovery proposal](patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry)
- [The State of Context Engineering](library/breunig-2026-state-of-context-engineering.md)
- Cases: [workflow store](experiences/advance-workflow-store.md),
  [archive state disagreement](experiences/advance-archive-state.md),
  [overlapping recovery tools](experiences/advance-recovery-tools.md),
  [Advance to Concord](experiences/advance-to-concord.md),
  [parallel migration](experiences/concord-parallel-migration.md),
  [refusals that blocked recovery](experiences/concord-refusal-replay.md),
  [post-commit checkpoint](experiences/concord-durable-acknowledgement.md),
  [OpenCode host tuning across a major upgrade](experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [one writer per fact](lessons/one-writer-per-fact.md),
  [recover after refusal](lessons/recover-after-refusal.md).

## Cost and models

`cost-and-models` — How do budgets, model choice and system design interact?
See [accepted outcomes versus passing checks](syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks).

Research: [extension load and vendor graph-cost claims](library/advance/harness/package-audit.md);
[omp restricted-tool baseline](library/advance/harness/baseline.md);
[stub-captured first requests, not actual model use](library/advance/harness/first-requests.md);
[promoting model steps to rules](library/advance/execution/model-slots.md);
[generated-workflow cost](library/advance/execution/dynamic-orchestration.md);
[controller cost without a pass-rate gain](library/advance/briefs/controller-cost.md);
[context files: runtime versus total tokens](library/advance/briefs/context-files.md);
[forced review and specialist cost](library/advance/briefs/decision-ready-evidence.md);
[stopping savings and the serving regime](library/advance/briefs/budgets-and-stopping.md);
[proposed cost per accepted result](library/advance/briefs/seeded-constraint-evaluation.md);
[missing writer-strategy comparison](library/advance/briefs/source-verification.md).

Paper walkthroughs, with estimated context peaks only: [first pass](library/advance/checks/advance-checks-first-walks.md);
[second pass](library/advance/checks/advance-checks-second-walks.md).

First-hand: [restricted omp tool set](experiences/advance-harness-baseline.md);
[model tiers per slot](experiences/advance-execution-design.md#dynamic-route-and-protected-fence);
[walkthrough budget exhaustion](experiences/advance-checks-walkthrough-cases.md#8-search-investigation-exhausts-its-budget);
[estimated peak context in design walks](experiences/advance-checks-design-walks.md#outcome-and-cost);
[architecture context budget](experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness).
See the [cost question](questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change),
[accepted result](concepts/glossary.md#accepted-result), the
[delegation and verification synthesis](syntheses/advance-delegation-and-verification.md)
and the [scope-change lesson](lessons/advance-scope-changes.md).

- [Task briefs: name the outcome and its proof](library/charcoal/01-task-briefs.md)
- [Greenfield context: what to specify before the first slice](library/charcoal/03-greenfield-context.md)
- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [Lost in the Middle](library/liu-2024-lost-in-the-middle.md)
- [Context Rot](library/hong-2025-context-rot.md)
- [Evaluating AGENTS.md](library/gloaguen-2026-evaluating-agents-md.md)
- [Anthropic on agent cost and stopping](library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents)
- [Capability design costs](patterns/capability-design.md#trade-offs-and-cost-per-accepted-result)
- [Cross-model review cost and regressions](library/code-review/xiang-2026-cross-model-code-review.md)
- [Anthropic API rate limits: cache-aware input token limits](library/anthropic-api-rate-limits.md)
- [Anthropic help: usage limit best practices](library/anthropic-usage-limit-best-practices.md)
- [OpenCode v2.5.1 source: Code Mode placement, compaction and file edits](library/opencode-v2-5-1-source.md)
- Cases: [registry cost](experiences/concord-registry-cost.md),
  [delegation cutoff and coordination cost](experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope),
  [OpenCode host tuning across a major upgrade](experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [count operator work](lessons/count-operator-work.md),
  [judge prompt-cache savings by the binding meter](lessons/judge-prompt-cache-savings-by-the-binding-meter.md),
  [recheck harness tuning after a major upgrade](lessons/recheck-harness-tuning-after-a-major-upgrade.md).

## Security and trust

`security-and-trust` — How do boundaries hold when outside content is untrusted?

Research: [hooks are not process isolation](library/advance/harness/comparison.md);
[hook coverage](library/advance/harness/hooks.md);
[package audit](library/advance/harness/package-audit.md);
[read-only checks and project-controlled execution](library/advance/checks/advance-checks-threat-evidence.md);
[folder is not authority](library/advance/retrieval/folder-responsibility.md);
[brownfield evidence](library/advance/intent/advance-intent-brownfield-research.md).

First-hand: [local gate trust boundary](experiences/advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary);
[check integrity walkthrough](experiences/advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity);
[brownfield start](experiences/advance-intent-brownfield-start.md);
[enforcement and shell-interpreter hypotheses (H02, H16)](experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[architecture contradictions and stale views](experiences/advance-architecture-design.md#contradictions-and-stale-views).

- [Agent rules: what deserves standing attention](library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](library/charcoal/16-session-compaction.md)
- [Context quality: judge what an agent receives](library/charcoal/17-context-quality-cafes.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- [CAFE(S)](library/houck-2026-cafes-context-quality.md)

## Adoption

`adoption` — How does introducing agentic work differ across projects?

Research: [brownfield adoption and existing checks](library/advance/intent/advance-intent-brownfield-research.md).
First-hand: [brownfield start](experiences/advance-intent-brownfield-start.md);
[base-harness needs inventory](experiences/advance-architecture-design.md#needs-before-selecting-a-base).

- [Greenfield context: what to specify before the first slice](library/charcoal/03-greenfield-context.md)
- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Static checks: when diagnostic feedback helps](library/charcoal/13-static-checks.md)
- [Meta precomputed context files](library/ganeriwal-2026-meta-precomputed-context-files.md)
- [AutoCommenter randomized rollout](library/code-review/vijayvergiya-2024-autocommenter.md)

## The landscape

`the-landscape` — What can existing harnesses, methods and tools teach us?

Research: [OpenCode and omp comparison](library/advance/harness/comparison.md);
[Concord mechanisms and trade-offs](library/advance/harness/concord-review.md);
[omp hooks](library/advance/harness/hooks.md);
[package audit](library/advance/harness/package-audit.md);
[omp restricted-tool baseline](library/advance/harness/baseline.md);
[first-request captures across harnesses](library/advance/harness/first-requests.md).
First-hand: [restricted omp tool set](experiences/advance-harness-baseline.md).
See the glossary's [agent](concepts/glossary.md#agent), [harness](concepts/glossary.md#harness), and [evidence](concepts/glossary.md#evidence).

- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Charcoal’s guide to agentic coding context](library/charcoal/README.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](library/charcoal/sources.md)
- [OpenCode v2.5.1 source: Code Mode placement, compaction and file edits](library/opencode-v2-5-1-source.md)
- Case: [OpenCode host tuning across a major upgrade](experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [recheck harness tuning after a major upgrade](lessons/recheck-harness-tuning-after-a-major-upgrade.md).
