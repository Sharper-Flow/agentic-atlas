# Security and trust

[Subject map](../TOPICS.md#security-and-trust) — How do boundaries hold when outside content is untrusted?

Start with [what an OpenCode before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md) and the [Python SDK’s per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation). These describe specific tool boundaries, not a general safety guarantee.

## Instructions and context

- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Governance Decay](../library/chen-2026-governance-decay.md) evaluates synthetic policy retention and behavior, not production enforcement.
- [Context quality: judge what an agent receives](../library/charcoal/17-context-quality-cafes.md)
- [CAFE(S)](../library/houck-2026-cafes-context-quality.md)

## Do prohibitions hold after compaction or handoff?

- [Governance Decay](../library/chen-2026-governance-decay.md): an in-context "operator" notice defeated pinned rules in some runs, and an optimized injection aimed at the summarizer raised violation to 65% in one model.
- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md) and [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): handoffs leak or act once boundaries and blockers lose their force.
- [AI Guardrail Survival under Self-Summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md): after one compaction, rules kept only in category-level form usually failed to stop the prohibited action on replay.
- [Omission Constraints Decay](../library/intent/gamage-2026-omission-constraints-decay.md): prohibitions decayed while requirements held, so monitoring required outputs alone could miss the failure.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): agents obeyed in-environment requests that the governing policy forbade.

## Goals under adversarial pressure

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): every model drifted under adversarial messages to some degree; a reinforced system prompt reduced it.

## Advance v2 (December 2026)

Start the batch at [Advance v2 intake](../inbox/advance-v2.md).

These research reports and first-hand design histories are not Atlas decisions.
The walkthroughs are paper simulations, not observed production failures.

- Research: [hooks are not process isolation](../library/advance/harness/comparison.md); [hook coverage](../library/advance/harness/hooks.md); [package audit](../library/advance/harness/package-audit.md); [read-only checks and project-controlled execution](../library/advance/checks/advance-checks-threat-evidence.md); [folder is not authority](../library/advance/retrieval/folder-responsibility.md); [brownfield evidence](../library/advance/intent/advance-intent-brownfield-research.md).
- First-hand design history: [local gate trust boundary](../experiences/advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary); [check integrity walkthrough](../experiences/advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity); [brownfield start](../experiences/advance-intent-brownfield-start.md); [enforcement and shell-interpreter hypotheses (H02, H16)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers); [architecture contradictions and stale views](../experiences/advance-architecture-design.md#contradictions-and-stale-views).

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md)
