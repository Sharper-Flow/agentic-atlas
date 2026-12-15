# Security and trust

[Subject map](../TOPICS.md#security-and-trust) — How do boundaries hold when outside content is untrusted?

Start with [what an OpenCode before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md) and the [Python SDK’s per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation). These describe specific tool boundaries, not a general safety guarantee.

## Instructions and context

- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Context quality: judge what an agent receives](../library/charcoal/17-context-quality-cafes.md)
- [CAFE(S)](../library/houck-2026-cafes-context-quality.md)

## Do prohibitions hold after compaction or handoff?

- [Governance Decay](../library/intent/chen-2026-governance-decay.md): an in-context "operator" notice defeated pinned rules in some runs, and an optimized injection aimed at the summarizer raised violation to 65% in one model.
- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md) and [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): handoffs leak or act once boundaries and blockers lose their force.
- [Omission Constraints Decay](../library/intent/gamage-2026-omission-constraints-decay.md): prohibitions decayed while requirements held, so monitoring required outputs alone could miss the failure.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): agents obeyed in-environment requests that the governing policy forbade.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md)
