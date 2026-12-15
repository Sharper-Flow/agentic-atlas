# Security and trust

[Subject map](../TOPICS.md#security-and-trust) — How do boundaries hold when outside content is untrusted?

Start with [what an OpenCode before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md) and the [Python SDK’s per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation). These describe specific tool boundaries, not a general safety guarantee.

## Instructions and context

- Synthesis: [did the tool run?](../syntheses/did-the-tool-run.md) distinguishes action from turn exit and check timing.
- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Governance Decay](../library/chen-2026-governance-decay.md) evaluates synthetic policy retention and behavior, not production enforcement.
- [Context quality: judge what an agent receives](../library/charcoal/17-context-quality-cafes.md)
- [CAFE(S)](../library/houck-2026-cafes-context-quality.md)
- [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md) measures agents exploiting tests that contradict the specification; prompts, read-only tests, an abort option and monitors each left some cheating, and hiding tests cut it to near zero at a cost in legitimate performance.
- Source reading: [OpenCode v2.5.1 permission evaluation](../library/opencode-v2-5-1-source.md#permission-evaluation-uses-the-last-matching-rule-within-an-override-layer) uses the last matching rule within a layer; a deny pattern guards only the resources the host constructs.

## Goals under adversarial pressure

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): every model drifted under adversarial messages to some degree; a reinforced system prompt reduced it.

## Advance v2 (December 2026)

Start the batch at [Advance v2 intake](../inbox/advance-v2.md).

These research reports and first-hand design histories are not Atlas decisions.
The walkthroughs are paper simulations, not observed production failures.

- Research: [hooks are not process isolation](../library/advance/harness/comparison.md); [hook coverage](../library/advance/harness/hooks.md); [package audit](../library/advance/harness/package-audit.md); [read-only checks and project-controlled execution](../library/advance/checks/advance-checks-threat-evidence.md); [folder is not authority](../library/advance/retrieval/folder-responsibility.md); [brownfield evidence](../library/advance/intent/advance-intent-brownfield-research.md).
- First-hand design history: [local gate trust boundary](../experiences/advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary); [check integrity walkthrough](../experiences/advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity); [brownfield start](../experiences/advance-intent-brownfield-start.md); [enforcement and shell-interpreter hypotheses (H02, H16)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers); [architecture contradictions and stale views](../experiences/advance-architecture-design.md#contradictions-and-stale-views).

## Does a boundary hold when content is untrusted?

Start with the [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) and its [open question](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost).

- Recognition-based defenses under adaptive attack: [Nasr et al.](../library/security-and-trust/nasr-2025-attacker-moves-second.md)
- Plan-first isolation: [CaMeL](../library/security-and-trust/debenedetti-2025-camel.md), [multi-agent CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md) and [computer-use agents](../library/security-and-trust/foerster-2026-camel-computer-use.md). Tested against fixed attacks only.

## Does an agent game the checks it can edit?

- [EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md) measures hardcoding and test edits by three coding agents.
- [Escalation channels](../library/security-and-trust/gomez-2026-escalation-channels.md) test a reporting tool and policy on defective problems.


## Concord research reports (August–November 2026)

Start the batch at [Concord research intake](../inbox/concord-research.md).

These public reports record research Concord used for its own decisions. Acceptance into Concord law is Concord's decision, not evidence that a mechanism works.

- [Obligation bands](../library/concord/obligation-bands.md) compares proposed threat-model obligations with Microsoft's narrower SDL-LOB guidance.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md)
