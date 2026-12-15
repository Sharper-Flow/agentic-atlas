# Subject map

These stable slugs organize research, not claims or citations. Link notes to
the relevant heading and add links to real records here as they arrive.
Browse [open questions](questions/questions.md), [syntheses](syntheses/syntheses.md),
and the [glossary](concepts/glossary.md) alongside this map.

## Context

`context` — What should an agent know, and when is that context correct?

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

- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Planning decisions: who owns the unanswered questions](library/charcoal/07-planning-decisions.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Plans versus durable docs: keep knowledge with a continuing use](library/charcoal/14-plans-versus-durable-docs.md)
- [How a cited finding can miss the decision it should inform](library/charcoal/concern-and-evidence-linkage.md)
- Lesson: [retire duplicate controls](lessons/retire-duplicate-controls.md).

## Orchestration

`orchestration` — How is work split, coordinated and adapted?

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
- Operator attention: [scheduling attention across simulated robots](library/human-supervision/chien-operator-attention-scheduling.md).

## Human supervision

`human-supervision` — When can one person follow several agents, spot trouble
and intervene in time?

- Coding observation and experiments: [ParallelPilot](library/human-supervision/long-parallelpilot.md), [Wu](library/human-supervision/wu-action-approval.md), [UNAGI](library/human-supervision/savelieva-unagi.md), [Chou](library/human-supervision/chou-developers-as-managers.md), [He](library/human-supervision/he-review-mandate.md).
- Supervisory control: [Crandall and Cummings journal](library/human-supervision/crandall-cummings-fan-out.md), [conference](library/human-supervision/crandall-cummings-hri-2007.md), [Perkins](library/human-supervision/perkins-fan-out-revisited.md), [Chien](library/human-supervision/chien-operator-attention-scheduling.md), [Bailey and Iqbal](library/human-supervision/bailey-iqbal-interruption-timing.md).
- Judgment and collaboration: [Buçinca](library/human-supervision/bucinca-cognitive-forcing.md), [Zi](library/human-supervision/zi-beginners-llm-code.md), [Vaccaro 2024](library/human-supervision/vaccaro-human-ai-combinations.md), [Vaccaro 2026](library/human-supervision/vaccaro-autoanalysis.md), [Dell'Acqua](library/human-supervision/dellacqua-jagged-frontier.md).
- Syntheses: [concurrent supervision](syntheses/human-supervision.md), [human judgment](syntheses/human-judgment-with-agents.md); proposal: [supervising concurrent agents](patterns/supervising-concurrent-agents.md).

## Verification

`verification` — How are results independently checked and escalated?
See the [feedback and acceptance synthesis](syntheses/feedback-and-acceptance.md)
and the [open question](questions/questions.md#how-are-results-independently-checked-and-escalated).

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
- Human checking of agent output: [checking prompts in workplace use](library/human-supervision/chou-developers-as-managers.md), [review load under an AI mandate](library/human-supervision/he-review-mandate.md), [cognitive forcing](library/human-supervision/bucinca-cognitive-forcing.md), [beginners reading generated code](library/human-supervision/zi-beginners-llm-code.md), [human–AI combinations 2026](library/human-supervision/vaccaro-autoanalysis.md), [jagged frontier](library/human-supervision/dellacqua-jagged-frontier.md); synthesis: [human judgment with agents](syntheses/human-judgment-with-agents.md).

## Information organization

`information-organization` — How do naming and hierarchy support navigation?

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
- Interruption and resumption: [interruption timing and resumption lag](library/human-supervision/bailey-iqbal-interruption-timing.md).

## Cost and models

`cost-and-models` — How do budgets, model choice and system design interact?
See [accepted outcomes versus passing checks](syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks).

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

- [Agent rules: what deserves standing attention](library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](library/charcoal/16-session-compaction.md)
- [Context quality: judge what an agent receives](library/charcoal/17-context-quality-cafes.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- [CAFE(S)](library/houck-2026-cafes-context-quality.md)

## Adoption

`adoption` — How does introducing agentic work differ across projects?

- [Greenfield context: what to specify before the first slice](library/charcoal/03-greenfield-context.md)
- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Static checks: when diagnostic feedback helps](library/charcoal/13-static-checks.md)
- [Meta precomputed context files](library/ganeriwal-2026-meta-precomputed-context-files.md)
- [AutoCommenter randomized rollout](library/code-review/vijayvergiya-2024-autocommenter.md)

## The landscape

`the-landscape` — What can existing harnesses, methods and tools teach us?

- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Charcoal’s guide to agentic coding context](library/charcoal/README.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](library/charcoal/sources.md)
- [OpenCode v2.5.1 source: Code Mode placement, compaction and file edits](library/opencode-v2-5-1-source.md)
- Case: [OpenCode host tuning across a major upgrade](experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [recheck harness tuning after a major upgrade](lessons/recheck-harness-tuning-after-a-major-upgrade.md).
