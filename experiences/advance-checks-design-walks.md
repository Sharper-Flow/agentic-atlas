# Advance verification and trust design walks

Topics: [verification](../TOPICS.md#verification), [security and trust](../TOPICS.md#security-and-trust), [state, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [cost and models](../TOPICS.md#cost-and-models).

The [individual walkthrough cases](advance-checks-walkthrough-cases.md) trace each simulated scenario and compare the two passes.

## Context

These design walks belong to the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

In December 2026, Advance explored an agentic engineering harness through paper simulations and a threat model. The authors sought independent acceptance, bounded context, current evidence and enforceable authority. The simulations were not executions, and their proposed fixes were not approvals. [First-pass status](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/end-to-end-walkthrough-findings-2026-12-11.md#L1-L6); [second-pass status](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/second-pass-walkthrough-findings-2026-12-11.md#L1-L6).

## Choices and rationale

The first pass examined eight scenarios and reconciled findings against concurrent schema and piece-contract proposals. It proposed scoped areas, declared effects, independent acceptance, version-bound evidence and escalation of disputed interpretations. It also identified work-item fields, stale restatements, budgets, retention and capability approval as gaps. The convergence on detecting newly applicable clauses was a comparison of design reasoning, not a live validation. [Ranked findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/end-to-end-walkthrough-findings-2026-12-11.md#L17-L44). The [first-pass report](../library/advance/checks/advance-checks-first-walks.md#simulations-expose-joins-between-intent-and-enforcement) names all eight scenarios.

## Example: combining proposals exposes conflicts

The second pass assumed the proposals and their recommended answers together. It found tensions between recovery and amendment, hidden tests and repository history, checkpointing and trusted execution, and editable area mappings and protected clauses. Its proposals included separate acceptance storage, base tests against candidates, bounded retries and re-gating adopted work. Those proposals were not approved by the pass itself. The owner later chose the builder-visibility answer (D-86): builders see clauses and confirmed examples, while executable tests sit in a protected store outside the product repository with a hidden case per critical clause. The owner also later approved self-governance (D-95) and the deferral and cut list (D-96) as provisional [working proposals](advance-agreements.md#later-answers-and-working-proposals), not proof that they work. [Contradictions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/second-pass-walkthrough-findings-2026-12-11.md#L15-L42). The [second-pass report](../library/advance/checks/advance-checks-second-walks.md#combined-proposals-introduce-new-contradictions) covers all six added scenarios and the shared evidence.

The authors classified ten first-pass joins as closed in the combined design, eight mostly closed, four open, and amendment mechanics partly contradicted. These labels describe proposed design joins, not verified behavior. They also recommended reducing duplicated mechanisms and deferring features until named triggers. [Ledger and simplicity audit](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/second-pass-walkthrough-findings-2026-12-11.md#L44-L61).

## Example: a local gate changes the trust boundary

The threat-model proposal separated trusted enforcement from agent-controlled code and highlighted credential access, execution isolation, protected check dependencies and untrusted content. Its host-CI and gateway placement was later explicitly superseded in part. [Threat model and supersession](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/threat-model-and-enforcement-perimeter-2026-12-11.md#L1-L19). The [research report](../library/advance/checks/advance-checks-threat-evidence.md#project-controlled-execution-and-same-account-access-weaken-boundaries) qualifies the evidence behind those risks.

The later document records a choice of hooks on the developer machine and a scripted local gate before merge; it proposes a separate gate account and file permissions to protect hidden tests and the merge route. That mechanism is a proposal, not evidence of implemented isolation. Same-account agents can still reach what that account can access; privileged access and the safety of running candidate code remain material conditions. [Local choice and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/hooks-only-on-the-dev-machine-2026-12-11.md#L68-L93). The proposed hidden-test mechanism does not establish semantic correctness; see [read-only checks](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness).

## Outcome and cost

The first pass estimated no working context above about 25k tokens; the second estimated no peak above about 12k, with tool input and output dominating. The second pass explicitly identified a mixed-version, incompletely measured baseline. These estimates are not measured productivity or accepted-result cost. [First pass](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/end-to-end-walkthrough-findings-2026-12-11.md#L8-L15); [second-pass estimate](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/second-pass-walkthrough-findings-2026-12-11.md#L8-L9) and [caveat](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/second-pass-walkthrough-findings-2026-12-11.md#L15-L22). Actual attempts, acceptance criteria applied to a real result, accepted results, human effort, total cost and independent reproduction are unknown.

## Uncertainty and follow-up

Paper walks can reveal design seams but cannot establish that a repair works. Revisit against a pinned implementation, actual trust-boundary tests and accepted-result costs. The local-gate proposal also needs evidence that candidate execution cannot reach privileged gate assets, not merely that the test files have separate ownership.

## Derived lessons

No new lesson is derived from this single design case without further cases or implementation evidence.
