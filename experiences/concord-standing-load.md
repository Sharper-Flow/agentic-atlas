# Concord reduced helper standing context

Topics: [Context](../TOPICS.md#context), [Cost and models](../TOPICS.md#cost-and-models)

## Context

In December 2026 Concord reduced the instructions automatically loaded by
helpers. The inferred pressure was to avoid paying every helper for primary-only
conduct while preserving the rules needed for helper work. The change's
measurements cover prompt size, not accepted task outcomes.

## Choices and rationale

Concord moved primary-only conduct to primary profiles and set per-agent
budgets for Concord-owned material. A generator refusal prevents growth past
those budgets; the budget does not count all possible host context.

## Example: Helper loads shrink and profile growth is bounded

### Situation

Concord shipped conduct rules in an always-on corpus under
[CD-0063](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0063-shipped-operator-conduct-rules.md).

### Action

On December 15, [the change author](https://github.com/Sharper-Flow/concord/commit/e18e7b6be0693652dbc08c572fcf4161bd92e61c)
reported moving primary-only conduct to primary profiles, limiting helper
skills to their uses and making profile generation refuse over-budget
Concord-owned load. The author reports review restored five weakened obligations.

### Observed consequence

The reported sandbox measurement for the implement helper fell from 28,726 to
19,068 **tokens**, using the o200k tokenizer with the first message subtracted;
the reported live provider count was 19,182. These are token counts, not bytes.
The measurements were captured at an earlier commit within the change, not
the final merge commit. The author also reported higher provider counts for
Opus helpers than the sandbox estimates. No task-outcome measurement establishes
that shorter prompts preserved effectiveness.

## Example: Host instructions removed duplicated obligations

### Situation

The owner's host carried an always-on rule file whose obligations Concord's
corpus had restated.

### Action

In October 2026 the owner retired that numbered host rule file.

### Observed consequence

The cleared private host summary reports always-on host load falling from
80,353 to 37,740 bytes. The summary has no public locator, and no task-outcome
measurement exists for this cut. This host change and the December helper
change have different scopes and units; their reductions cannot be combined.

## Outcome and cost

Prompt-size measurements are not acceptance rates. Human effort, accepted task
counts, total cost and independent reproduction are unknown.

## Uncertainty and follow-up

Revisit with matched task outcomes and coverage of obligations for each role.
Provider token counts are model-dependent; the project report notes that its
Concord-owned budget excludes some descriptions presented by the host.
Concord's earlier [instruction effectiveness review](../library/concord/instruction-effectiveness.md#proposed-edits-require-outcome-and-safety-evaluation)
designed paired outcome experiments for instruction edits but reported none
completed; this change likewise reports prompt size rather than outcomes.

## Derived lessons

The measurements illustrate the limitation described in
[counting work beyond a single boundary](../lessons/count-operator-work.md#observations-and-explanation):
prompt load does not measure operator work. The restored obligations also
support [preserving executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places the bounded helper loads under the pressure away from the standing cost
of instructions, and the restated host rules under the pressure away from
duplicate truth.
