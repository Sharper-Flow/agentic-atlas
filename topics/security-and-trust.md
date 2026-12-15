# Security and trust

[Subject map](../TOPICS.md#security-and-trust) — How do boundaries hold when outside content is untrusted?

Start with [what an OpenCode before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md) and the [Python SDK’s per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation). These describe specific tool boundaries, not a general safety guarantee.

## Instructions and context

- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Governance Decay](../library/chen-2026-governance-decay.md) evaluates synthetic policy retention and behavior, not production enforcement.
- [Context quality: judge what an agent receives](../library/charcoal/17-context-quality-cafes.md)
- [CAFE(S)](../library/houck-2026-cafes-context-quality.md)
- An Advance [folder-responsibility comparison](../library/advance/retrieval/folder-responsibility.md) distinguishes path-based instruction delivery from authority; the proposed mechanism was not tested.
- An Advance [brownfield research review](../library/advance/intent/advance-intent-brownfield-research.md) treats recovered repository behavior as evidence, not complete intent. Its external studies were read as summaries.
- The related [brownfield design history](../experiences/advance-intent-brownfield-start.md) proposes evaluating found authority claims and preserving behavior; its worked case and effort estimates are illustrative, not a bring-up.

## Goals under adversarial pressure

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): every model drifted under adversarial messages to some degree; a reinforced system prompt reduced it.

## Execution and enforcement boundaries

- Advance's [OpenCode and omp source comparison](../library/advance/harness/comparison.md) found tool hooks do not establish process isolation; it did not run an adversarial test.
- The [omp hook inventory](../library/advance/harness/hooks.md) describes different tool-call and stop-hook coverage from documentation, not a runtime test.
- A [package audit and load probe](../library/advance/harness/package-audit.md) inspected packages and tested extension loading, but did not run them on a real repository or measure task value.
- Advance's [threat-model research](../library/advance/checks/advance-checks-threat-evidence.md) combines secondary incident accounts with a partial source recheck. It reports project-supplied configuration or code running with the user's privileges before or outside any model decision, and read-only tests that did not stop special-casing.
- A [local-gate design history](../experiences/advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary) proposes a separate gate account; it does not demonstrate isolation. The [check-integrity walkthrough](../experiences/advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity) is a paper simulation, not an observed attack.
- Advance's [enforcement and shell-interpreter hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) name possible disconfirmers without reporting a validation.
- The [architecture history](../experiences/advance-architecture-design.md#contradictions-and-stale-views) traces conflicts between older isolation assumptions and a later hooks-only choice; neither establishes protection.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md)
