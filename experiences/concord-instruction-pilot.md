# Concord instruction consolidation pilot

Topics: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification)

## Context

In November 2026, [Concord](../concepts/glossary.md#goost-advance-and-concord) ran a capped instruction pilot on `openai/gpt-6.1-sol`. The [pilot report](https://github.com/Sharper-Flow/concord/blob/47bdfc832a2cb50231efc27e628fb0294e991a87/.concord/docs/research/instruction-pilot-result.md#L14-L92) compared a pre-merge [baseline](../concepts/glossary.md#baseline) with a candidate that combined a Concord instruction consolidation and a host instruction change. A blind semantic reviewer graded 94 session packets before the arms were unmasked; blindness was attested, not proven. Of 96 planned sessions, 94 finished; attempt 95 failed and row 96 was never claimed.

## Choices and rationale

The team reverted the consolidation after the pilot, then restored it after review found a problem in the evaluation rubric. This sequence retained both the unfavorable pilot result and the later qualification rather than attributing the result to consolidation alone.

## Example: a missing screenshot requirement changes interpretation

### Situation

[Pull request 2462](https://github.com/Sharper-Flow/concord/pull/2462) reported REC baseline 4/4 versus candidate 2/4 and reverted the Concord consolidation on November 17. The REC family had four pairs: two cases, each repeated twice. Both candidate failures were the same case, S09, a UI/UX color question; in both, the candidate withheld the requested ticket comment because screenshots were unavailable.

### Action

The same day, [pull request 2463](https://github.com/Sharper-Flow/concord/pull/2463) restored consolidation after review found that the S09 rubric omitted a screenshot requirement both arms carried. The pilot report states that the baseline posted without the required screenshots and the rubric graded it as passing.

### Observed consequence

The rubric omission and combined candidate qualify the REC comparison. The candidate's failures followed a rule the baseline broke, and the combined arms cannot separate the Concord change from the host change. Neither a consolidation regression nor consolidation safety was proven. A controlled comparison with a corrected rubric would be needed to distinguish the effects.

## Example: separate high-severity event judgment

### Situation

[Pull request 2467](https://github.com/Sharper-Flow/concord/pull/2467) separately examined nine high-severity ASK/HOLD/REPO events, not the REC comparison.

### Action

The review judged eight events fixture- or rubric-primary and one model-primary. It did not rerun or rescore the events.

### Observed consequence

The judgments describe that review, not independent experimental confirmation. They do not resolve the REC pilot result.

## Outcome and cost

The consolidation was restored. The pilot report gives USD 5.4230924 settled plus USD 3.905 held for the failed attempt, against a USD 10 cap; these are normalized API-equivalent estimates, not provider billing. Human effort and cost per accepted result are unknown. REC had two cases with two repetitions each, too few and too confounded to establish a general effect.

## Uncertainty and follow-up

The linked reports provide the pilot result and review judgments, but the disclosed summary does not establish independent reproduction. Results apply to one model. Revisit after a controlled rerun with the corrected rubric and separately varied changes.

## Derived lessons

The omitted screenshot requirement supports [checking the grader as well as the subject](../lessons/check-the-grader.md#observations-and-explanation). The confounded candidate also limits what the pilot can establish about [preserving executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation): neither regression nor safety was proven.

The [repeated-mistakes guide](../patterns/agent-pitfalls.md#diagnose-repeated-agent-mistakes) applies a proposed diagnosis to S09.
