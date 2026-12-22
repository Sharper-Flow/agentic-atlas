# Subject map

Choose a question below or follow a subject to its reading guide. Each
backticked slug is a stable `topics` value; link notes to its heading, and list
new notes in the subject's reading guide, not here. Browse
[open questions](questions/questions.md), [syntheses](syntheses/syntheses.md),
and the [glossary](concepts/glossary.md) alongside the map.

## Fast paths

- When to clarify: [intent](topics/intent.md) and the
  [clarification synthesis](syntheses/when-to-clarify.md).
- What a recovery handoff carries: [state, concurrency and recovery](topics/state-concurrency-and-recovery.md),
  [restore working state](lessons/restore-working-state.md), and
  [constraint survival across compaction and handoff](syntheses/do-constraints-survive-compaction-and-handoff.md).
- Decisions reserved for the operator: [decision governance](topics/decision-governance.md)
  and [operator checkpoints](lessons/keep-autonomy-between-checkpoints.md).
- Delegation cost: [orchestration](topics/orchestration.md),
  [cost and models](topics/cost-and-models.md), and the
  [human supervision comparison](syntheses/human-supervision.md).
- Adding context or instructions: [context](topics/context.md),
  [information organization](topics/information-organization.md), and the
  [repository context synthesis](syntheses/do-repository-context-files-help-coding-agents.md).
- Trusting a check: [verification](topics/verification.md),
  [security and trust](topics/security-and-trust.md), and the
  [feedback and acceptance synthesis](syntheses/feedback-and-acceptance.md).
- Choosing where and how to review: [code review](topics/code-review.md) and [review placement and reviewer independence](syntheses/review-placement.md).
- Interface direction and visual checks: [interface design](topics/interface-design.md).
- Combining parallel changes: [merge evidence](syntheses/what-keeps-parallel-agent-work-correct-when-merged.md)
  and [how to check the result](patterns/check-the-combined-change.md).
- Retrying a write or resuming: [state, concurrency and recovery](topics/state-concurrency-and-recovery.md),
  the [MCP 2026-07-28 error contract](library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings)
  ([2025-11-25 for older deployments](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)),
  and the [retry proposal](patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry).

## Understanding the work

### Context

`context` — [What should an agent know, and when is that context correct?](topics/context.md)
Related: [intent](#intent) and [information organization](#information-organization).

### Intent

`intent` — [How do goals and constraints survive discovery and handoffs?](topics/intent.md)
Related: [context](#context) and [decision governance](#decision-governance).

### Information organization

`information-organization` — [How do naming and hierarchy support navigation?](topics/information-organization.md)
Related: [context](#context) and [the landscape](#the-landscape).

## Directing the work

### Interface design

`interface-design` — [How can agents develop a fitting interface direction and check what they render?](topics/interface-design.md)
Related: [human supervision](#human-supervision) and [verification](#verification).

### Decision governance

`decision-governance` — [Who decides, and how do rules and knowledge change?](topics/decision-governance.md)
Related: [intent](#intent) and [human supervision](#human-supervision).

### Orchestration

`orchestration` — [How is work split, coordinated and adapted?](topics/orchestration.md)
Related: [human supervision](#human-supervision) and [cost and models](#cost-and-models).

### Human supervision

`human-supervision` — [When can one person follow several agents, spot trouble and intervene in time?](topics/human-supervision.md)
Related: [orchestration](#orchestration) and [verification](#verification).

## Controlling the work

### Verification

`verification` — [How are results independently checked and escalated?](topics/verification.md)
Related: [code review](#code-review), [security and trust](#security-and-trust) and [human supervision](#human-supervision).

### Code review

`code-review` — [Who reviews a change, when, and with what information?](topics/code-review.md)
Related: [verification](#verification), [human supervision](#human-supervision) and [adoption](#adoption).

### Security and trust

`security-and-trust` — [How do boundaries hold when outside content is untrusted?](topics/security-and-trust.md)
Related: [verification](#verification) and [context](#context).

### State, concurrency and recovery

`state-concurrency-and-recovery` — [How does work persist, run in parallel and resume?](topics/state-concurrency-and-recovery.md)
Related: [orchestration](#orchestration) and [verification](#verification).

## Evaluating the approach

### Cost and models

`cost-and-models` — [How do budgets, model choice and system design interact?](topics/cost-and-models.md)
Related: [orchestration](#orchestration) and [adoption](#adoption).

### Adoption

`adoption` — [How does introducing agentic work differ across projects?](topics/adoption.md)
Related: [cost and models](#cost-and-models) and [decision governance](#decision-governance).

### The landscape

`the-landscape` — [What can existing harnesses, methods and tools teach us?](topics/the-landscape.md)
Related: [adoption](#adoption) and [information organization](#information-organization).
