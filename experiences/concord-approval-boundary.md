# Concord narrowed operator approval boundaries

Topics: [Decision governance](../TOPICS.md#decision-governance), [Human supervision](../TOPICS.md#human-supervision)

## Context

In September and October 2026 Concord changed which decisions needed the
operator or a separate coordinating session. The author of
[CD-0243](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0243-four-roles-and-six-operator-approval-classes.md#L72-L77)
records the operator's aim as self-sufficient agents and a defined set of
operator-reserved decisions. This is the decision author's account of that aim.

## Choices and rationale

The design distinguished investigation agents could do from decisions reserved
to the operator. It retained other admission and review requirements; changing
an approval boundary did not itself establish that runtime surfaces aligned.

## Example: Investigation and coordination do not substitute for approval

### Situation

[CD-0129](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0129-investigation-gates-the-operator-question-open-questions-gate-approval.md#L28-L32)
states: “A coordinator can spend an operator decision on a question its own
investigation should settle.”

### Action

The author of [the October 19 change](https://github.com/Sharper-Flow/concord/commit/390798651e82a8d9e326cd0945c68d8774863185)
reported that an item primary previously needed another coordinator session to
approve, accept or publish. The change made the release-train role optional;
that role never approves, accepts or publishes for another session.

[CD-0243](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0243-four-roles-and-six-operator-approval-classes.md#L107-L136)
defined six reserved classes: product direction, UI/UX, production application
data, security, increased spending and legal obligations.

### Observed consequence

The change report describes a new role boundary and fixture-based host
compatibility, not measured decision quality. CD-0243 itself notes that
runtime and generated-surface alignment need separate verification.

## Example: A host imposed a narrower session-specific boundary

### Situation

In December 2026, the owner reported that a request to fix something was treated
as approval to write code and that agents merged on their own.

### Action

The owner added rules for one named coordinator session: agents there need
explicit approval before writing code and never merge on their own initiative.
A day later, the session's operator was allowed to approve merges.

### Observed consequence

These are cleared summaries of private host configuration, with no public
locator; no subsequent compliance or outcome measure is available. They
describe a session-specific counter-move, not a reversal of Concord's general law.
The earlier [Goost confirmation case](goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation)
shows the opposite risk: strict continuation removed a final human confirmation.

## Outcome and cost

Acceptance counts, human effort, costs and the frequency of unnecessary
questions or unauthorized actions are unknown.

## Uncertainty and follow-up

Decision records and change reports describe rules and reported problems, not
independent reproduction. Revisit with observed decisions and their context.

## Derived lessons

Together with the [Goost confirmation case](goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation),
these examples support [naming the operator's checkpoints and letting agents work between them](../lessons/keep-autonomy-between-checkpoints.md#observations-and-explanation).
They bound different approval failures but do not measure their trade-off.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places these boundaries under the pressure away from approving everything,
without losing the checkpoint: the reserved classes were kept, and per-item
coordinator approval was reversed.
