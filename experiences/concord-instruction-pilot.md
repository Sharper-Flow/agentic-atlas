# Concord instruction consolidation pilot

Topics: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification)

## Context

In November 2026, Concord evaluated an instruction consolidation alongside other changes. The REC pilot compared a baseline with a candidate. The full task environment, model, budget and acceptance process are unknown.

## Choices and rationale

The team reverted the consolidation after the pilot, then restored it after review found a problem in the evaluation rubric. This sequence retained both the unfavorable pilot result and the later qualification rather than attributing the result to consolidation alone.

## Example: a missing screenshot requirement changes interpretation

### Situation

[Pull request 2462](https://github.com/Sharper-Flow/concord/pull/2462) reported REC baseline 4/4 versus candidate 2/4 and reverted consolidation on November 17. Ticket comments were withheld pending screenshots.

### Action

The same day, [pull request 2463](https://github.com/Sharper-Flow/concord/pull/2463) restored consolidation after review found that the S09 rubric omitted a shared screenshot requirement. The candidate combined changes, so the result could not attribute the loss to consolidation alone.

### Observed consequence

The rubric omission and combined candidate qualify the REC comparison. Neither a consolidation regression nor consolidation safety was proven. A controlled comparison with a corrected rubric would be needed to distinguish the effects.

## Example: separate high-severity event judgment

### Situation

[Pull request 2467](https://github.com/Sharper-Flow/concord/pull/2467) separately examined nine high-severity ASK/HOLD/REPO events, not the REC comparison.

### Action

The review judged eight events fixture- or rubric-primary and one model-primary. It did not rerun or rescore the events.

### Observed consequence

The judgments describe that review, not independent experimental confirmation. They do not resolve the REC pilot result.

## Outcome and cost

The consolidation was restored. The REC comparison had four cases per arm; effort, total cost and accepted-result cost are unknown. The reported comparison is too small and confounded to establish a general effect.

## Uncertainty and follow-up

The linked reports provide the pilot result and review judgments, but the disclosed summary does not establish independent reproduction. Revisit after a controlled rerun with the corrected rubric and separately varied changes.

## Derived lessons

None linked yet; cross-case assessment remains for the derived lessons.
