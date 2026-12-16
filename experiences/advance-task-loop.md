# Advance task continuation loop

Topics: [Orchestration](../TOPICS.md#orchestration)

## Context

In February and March 2026, [Advance](../concepts/glossary.md#goost-advance-and-concord) changed how `/adv-apply` continued through
ready tasks. The model, environment, acceptance criteria and who applied them
are unknown.

## Choices and rationale

The [February 23 consolidation](https://github.com/Sharper-Flow/Advance/commit/19fd14fd1586dc8cd2f74621c9b4240f9a47e182)
folded `/adv-ralph` into `/adv-apply`. The commit claimed to carry autonomous
behaviors across, including retry, no skipping and loop detection. The rationale
for consolidation beyond the change itself is unknown.

## Example: Softened continuation followed by explicit loop restoration

### Situation

The [March 14 (UTC) change](https://github.com/Sharper-Flow/Advance/commit/3a5f473a3200e0c49dc8c93c1eeb33707c58d9bc)
reported agents stopping after one or two tasks. Its title attributes the loss
to the consolidation above: the old loop semantics had been diluted to “continue
with next ready task.” The commit does not say whether the consolidation aimed
to shorten the instructions.

### Action

The change restored explicit REPEAT/GOTO instructions, valid and invalid exits,
and a mandatory branch.

### Observed consequence

The reported early stops meant ready work could remain after an agent stopped.
The source reports the problem and a replacement, not a measured improvement
after replacement.

## Outcome and cost

The March change reports the failure and restoration, but acceptance, number of
attempts, accepted results, human effort and total cost are unknown.

## Uncertainty and follow-up

The project-authored commits support the sequence and reported problem, not an
independently reproduced cause or success rate. The evidence does not establish
whether the loop design or its implementation caused the stops. Revisit with
comparable runs after further instruction, harness or model changes.

## Derived lessons

The reported early stops after softened continuation support [preserving executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation) and illustrate [compressed-away control flow](../anti-patterns/compressing-away-control-flow.md#cases-and-evidence). The restoration's success was not measured.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
counts the restored loop instructions under the pressure away from loops that
run away or stop early.
