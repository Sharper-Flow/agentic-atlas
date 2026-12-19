# Security and trust

[Subject map](../TOPICS.md#security-and-trust) — How do boundaries hold when outside content is untrusted?

Start with [what an OpenCode before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md) and the [Python SDK’s per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation). These describe specific tool boundaries, not a general safety guarantee.

Terms: [Enforcement](../concepts/glossary.md#enforcement) · [Guardrail](../concepts/glossary.md#guardrail) · [Compaction](../concepts/glossary.md#compaction) · [Context quality](../concepts/glossary.md#context-quality) · [Capability ceiling](../concepts/glossary.md#capability-ceiling) · [Reward hacking](../concepts/glossary.md#reward-hacking)

## Instructions and context

- Synthesis: [did the tool run?](../syntheses/did-the-tool-run.md) distinguishes action from turn exit and check timing.
- Synthesis: [rule text and enforcement](../syntheses/rule-text-and-enforcement.md) compares voluntary escalation with prevention at direct tool calls; the [relative effect remains open](../questions/questions.md#when-does-enforcing-a-rule-prevent-more-violations-than-stating-it).
- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Governance Decay](../library/chen-2026-governance-decay.md) evaluates synthetic policy retention and behavior, not production enforcement.
- [Context quality: judge what an agent receives](../library/charcoal/17-context-quality-cafes.md)
- [CAFE(S)](../library/houck-2026-cafes-context-quality.md)
- An Advance [folder-responsibility comparison](../library/advance/retrieval/folder-responsibility.md) distinguishes path-based instruction delivery from authority; the proposed mechanism was not tested.
- An Advance [brownfield research review](../library/advance/intent/advance-intent-brownfield-research.md) treats recovered repository behavior as evidence, not complete intent. Its external studies were read as summaries.
- The related [brownfield design history](../experiences/advance-intent-brownfield-start.md) proposes evaluating found authority claims and preserving behavior; its worked case and effort estimates are illustrative, not a bring-up.
- [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md) measures agents exploiting tests that contradict the specification; prompts, read-only tests, an abort option and monitors each left some cheating, and hiding tests cut it to near zero at a cost in legitimate performance.
- Source reading: [OpenCode v2.5.1 permission evaluation](../library/opencode-v2-5-1-source.md#permission-evaluation-uses-the-last-matching-rule-within-an-override-layer) uses the last matching rule within a layer; a deny pattern guards only the resources the host constructs.
- Concord report: [Obligation bands](../library/concord/obligation-bands.md) compares proposed threat-model obligations with Microsoft's narrower SDL-LOB guidance.

## Do prohibitions hold after compaction or handoff?

- [Governance Decay](../library/chen-2026-governance-decay.md): an in-context "operator" notice defeated pinned rules in some runs, and an optimized injection aimed at the summarizer raised violation to 65% in one model.
- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md) and [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): handoffs leak or act once boundaries and blockers lose their force.
- [AI Guardrail Survival under Self-Summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md): after one compaction, rules kept only in category-level form usually failed to stop the prohibited action on replay.
- [Omission Constraints Decay](../library/intent/gamage-2026-omission-constraints-decay.md): prohibitions decayed while requirements held, so monitoring required outputs alone could miss the failure.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): agents obeyed in-environment requests that the governing policy forbade.

## Goals under adversarial pressure

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): every model drifted under adversarial messages to some degree; a reinforced system prompt reduced it.

## Generated and self-modifying code

- Vendor guidance: Anthropic's [code execution with MCP](../library/orchestration/anthropic-2025-code-execution-with-mcp.md) says agent-generated code needs sandboxing, resource limits and monitoring.
- [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md#proposals) let an agent edit its own codebase under a model overseer; its authors propose observability and safety evaluations as mitigations, untested.

## Execution and enforcement boundaries

- [Wu et al.](../library/verification/wu-2026-safe-to-resume.md#a-restored-checkpoint-can-preserve-a-result-while-its-dependencies-differ) study rollback hazards where dependencies change or external effects persist beyond restored state; constructed cases and benchmark traces are not deployment incident rates.
- What runs inside the sandbox? [Execution sandboxes](../syntheses/what-execution-sandboxes-isolate.md) distinguishes command execution from host tools and the harness; security effectiveness remains unmeasured.
- Willison's [stateless MCP account](../library/security-and-trust/willison-2026-stateless-mcp.md) and [external sandbox prototypes](../library/security-and-trust/willison-2026-external-sandboxes.md) describe different ways to limit tool authority. [Ronacher's Code Mode account](../library/security-and-trust/ronacher-2026-codemode.md) distinguishes the harness from the execution it isolates. None establishes attack resistance.

- Advance's [OpenCode and omp source comparison](../library/advance/harness/comparison.md) found tool hooks do not establish process isolation; it did not run an adversarial test.
- [Eleven harnesses read at source](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md#os-level-isolation-is-a-choice-and-several-large-harnesses-ship-none): OpenCode and Pi ship no OS-level sandbox at the July 2026 pins; a source reading, not an adversarial test.
- Anthropic keeps [credentials outside Claude Code's sandbox behind a checking proxy](../library/security-and-trust/anthropic-2025-claude-code-sandboxing.md#credentials-stay-outside-the-sandbox-behind-a-checking-proxy); its later [documentation says the local Bash sandbox is not a security boundary](../library/security-and-trust/claude-code-sandboxing-docs.md). Neither reports a measured security outcome.
- The [omp hook inventory](../library/advance/harness/hooks.md) describes different tool-call and stop-hook coverage from documentation, not a runtime test.
- A [package audit and load probe](../library/advance/harness/package-audit.md) inspected packages and tested extension loading, but did not run them on a real repository or measure task value.
- Advance's [threat-model research](../library/advance/checks/advance-checks-threat-evidence.md) combines secondary incident accounts with a partial source recheck. It reports project-supplied configuration or code running with the user's privileges before or outside any model decision, and read-only tests that did not stop special-casing.
- A [local-gate design history](../experiences/advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary) proposes a separate gate account; it does not demonstrate isolation. The [check-integrity walkthrough](../experiences/advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity) is a paper simulation, not an observed attack.
- Advance's [enforcement and shell-interpreter hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) name possible disconfirmers without reporting a validation.
- The [architecture history](../experiences/advance-architecture-design.md#contradictions-and-stale-views) traces conflicts between older isolation assumptions and a later hooks-only choice; neither establishes protection.
- [User-authored permission policies](../library/human-supervision/yan-2026-permission-policies.md) blocked less simulated overreach than per-action approval in one preprint study.

## Does a boundary hold when content is untrusted?

Start with the [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) and its [open question](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost).

- Recognition-based defenses under adaptive attack: [Nasr et al.](../library/security-and-trust/nasr-2025-attacker-moves-second.md)
- Plan-first isolation: [CaMeL](../library/security-and-trust/debenedetti-2025-camel.md), [multi-agent CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md) and [computer-use agents](../library/security-and-trust/foerster-2026-camel-computer-use.md). Tested against fixed attacks only.

## Does an agent game the checks it can edit?

- Anti-pattern: [fitting the tests instead of the requirement](../anti-patterns/fitting-the-tests-instead-of-the-requirement.md) describes special-casing and its evidence limits.
- [EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md) measures hardcoding and test edits by three coding agents.
- [Reward hacking](../concepts/glossary.md#reward-hacking): [Escalation channels](../library/security-and-trust/gomez-2026-escalation-channels.md) test a reporting tool and policy on defective problems.
- A self-editing agent in [DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md#with-the-hallucination-detector-hidden-the-agent-still-removed-the-markers-it-checked) reached a perfect score by removing the markers a hidden detector checked, which its own code wrote, in one sandboxed case study.


## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md)
