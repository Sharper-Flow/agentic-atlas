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

## Decision governance

`decision-governance` — Who decides, and how do rules and knowledge change?

- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Planning decisions: who owns the unanswered questions](library/charcoal/07-planning-decisions.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Plans versus durable docs: keep knowledge with a continuing use](library/charcoal/14-plans-versus-durable-docs.md)
- [How a cited finding can miss the decision it should inform](library/charcoal/concern-and-evidence-linkage.md)

## Orchestration

`orchestration` — How is work split, coordinated and adapted?

- [Foundation order: settle constraints before they invalidate work](library/charcoal/04-foundation-order.md)
- [Research and elicitation: carry answers into the specification](library/charcoal/08-research-and-elicitation-loops.md)
- [Constraints by role: design choices and local obligations](library/charcoal/12-constraints-by-role.md)
- [Test strategy: separate implementation feedback from acceptance](library/charcoal/15-test-strategy.md)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](library/charcoal/18-multi-agent-failures.md)
- [Python SDK parallel input checks](library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- [Agent pitfall and recovery proposal](patterns/agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call)
- [The State of Context Engineering](library/breunig-2026-state-of-context-engineering.md)
- [Scheduling Operator Attention for Multi-Robot Control](library/human-supervision/chien-operator-attention-scheduling.md)

## Human supervision

`human-supervision` — When can one person follow several agents, spot trouble
and intervene in time?

- Coding observation and experiments: [ParallelPilot](library/human-supervision/long-parallelpilot.md), [Wu](library/human-supervision/wu-action-approval.md), [UNAGI](library/human-supervision/savelieva-unagi.md), [Chou](library/human-supervision/chou-developers-as-managers.md), [He](library/human-supervision/he-review-mandate.md).
- Supervisory control: [Crandall and Cummings journal](library/human-supervision/crandall-cummings-fan-out.md), [conference](library/human-supervision/crandall-cummings-hri-2007.md), [Perkins](library/human-supervision/perkins-fan-out-revisited.md), [Chien](library/human-supervision/chien-operator-attention-scheduling.md), [Bailey and Iqbal](library/human-supervision/bailey-iqbal-interruption-timing.md).
- Judgment and collaboration: [Buçinca](library/human-supervision/bucinca-cognitive-forcing.md), [Zi](library/human-supervision/zi-beginners-llm-code.md), [Vaccaro 2024](library/human-supervision/vaccaro-human-ai-combinations.md), [Vaccaro 2026](library/human-supervision/vaccaro-autoanalysis.md), [Dell'Acqua](library/human-supervision/dellacqua-jagged-frontier.md).
- Syntheses: [concurrent supervision](syntheses/human-supervision.md), [human judgment](syntheses/human-judgment-with-agents.md); proposal: [supervising concurrent agents](patterns/supervising-concurrent-agents.md).

## Verification

`verification` — How are results independently checked and escalated?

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
- [Developers as Managers of AI Agents](library/human-supervision/chou-developers-as-managers.md)
- [AI Writes Faster Than Humans Can Review](library/human-supervision/he-review-mandate.md)
- [To Trust or to Think](library/human-supervision/bucinca-cognitive-forcing.md)
- [Beginners Struggle to Understand LLM-Generated Code](library/human-supervision/zi-beginners-llm-code.md)
- [AutoAnalysis](library/human-supervision/vaccaro-autoanalysis.md)
- [Navigating the Jagged Technological Frontier](library/human-supervision/dellacqua-jagged-frontier.md)

## Information organization

`information-organization` — How do naming and hierarchy support navigation?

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

## State, concurrency and recovery

`state-concurrency-and-recovery` — How does work persist, run in parallel and resume?

- [Session compaction: preserve decisions that cannot be recovered](library/charcoal/16-session-compaction.md)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](library/charcoal/18-multi-agent-failures.md)
- [MCP error channels](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
- [MCP recovery proposal](patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry)
- [The State of Context Engineering](library/breunig-2026-state-of-context-engineering.md)
- [Leveraging Changes in Mental Workload to Mitigate Interruption](library/human-supervision/bailey-iqbal-interruption-timing.md)

## Cost and models

`cost-and-models` — How do budgets, model choice and system design interact?

- [Task briefs: name the outcome and its proof](library/charcoal/01-task-briefs.md)
- [Greenfield context: what to specify before the first slice](library/charcoal/03-greenfield-context.md)
- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [Lost in the Middle](library/liu-2024-lost-in-the-middle.md)
- [Context Rot](library/hong-2025-context-rot.md)
- [Evaluating AGENTS.md](library/gloaguen-2026-evaluating-agents-md.md)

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

## The landscape

`the-landscape` — What can existing harnesses, methods and tools teach us?

- [Agent tooling: selection, feedback and the cost of exposure](library/charcoal/10-agent-tooling.md)
- [Charcoal’s guide to agentic coding context](library/charcoal/README.md)
- [Charcoal’s tool surface: server payload versus loaded context](library/charcoal/charcoal-tool-surface.md)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](library/charcoal/sources.md)
