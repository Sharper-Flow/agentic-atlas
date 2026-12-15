# Subject map

These stable slugs organize research, not claims or citations. Link notes to
the relevant heading and add links to real records here as they arrive.
Browse [open questions](questions/questions.md), [syntheses](syntheses/syntheses.md),
and the [glossary](concepts/glossary.md) alongside this map.

## Context

`context` — What should an agent know, and when is that context correct?

## Intent

`intent` — How do goals and constraints survive discovery and handoffs?

## Decision governance

`decision-governance` — Who decides, and how do rules and knowledge change?

## Orchestration

`orchestration` — How is work split, coordinated and adapted?

- [Python SDK parallel input checks](library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
- [Agent pitfall and recovery proposal](patterns/agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call)

## Human supervision

`human-supervision` — When can one person follow several agents, spot trouble
and intervene in time?
See [ParallelPilot](library/human-supervision/long-parallelpilot.md),
[action approval](library/human-supervision/wu-action-approval.md), and the
[comparison](syntheses/human-supervision.md).

## Verification

`verification` — How are results independently checked and escalated?

- [GNU grep exit status](library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception)
- [MCP error channels](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
- [CLI pitfall proposal](patterns/agent-pitfalls.md#cli-a-nonzero-exit-is-treated-as-a-failed-operation)

## Information organization

`information-organization` — How do naming and hierarchy support navigation?

- [Skill metadata](library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
- [Skill discovery pitfall proposal](patterns/agent-pitfalls.md#skill-the-relevant-instruction-is-never-loaded)

## State, concurrency and recovery

`state-concurrency-and-recovery` — How does work persist, run in parallel and resume?

- [MCP error channels](library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
- [MCP recovery proposal](patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry)

## Cost and models

`cost-and-models` — How do budgets, model choice and system design interact?

## Security and trust

`security-and-trust` — How do boundaries hold when outside content is untrusted?

- [Python SDK per-tool checks](library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)

## Adoption

`adoption` — How does introducing agentic work differ across projects?

## The landscape

`the-landscape` — What can existing harnesses, methods and tools teach us?
