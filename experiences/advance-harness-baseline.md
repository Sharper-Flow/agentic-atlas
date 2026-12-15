# Measuring a restricted omp tool set

Topics: [cost and models](../TOPICS.md#cost-and-models), [the landscape](../TOPICS.md#the-landscape)

## Context

This measurement was part of the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

On 2026-12-11 the Advance researchers examined first-request overhead for omp coding-agent 19.4.11. The empty-project setup excluded extensions, provider calls and project context. A production acceptance criterion was not reported.

## Choices and rationale

The researchers used session construction to count prompt and schema characters while varying the tool set. This made the cost of tool exposure observable without a model call; it could not measure actual provider tokens or task quality.

## Example: Restricting the omp tool set

### Situation

The default configuration included a generated system prompt and tool schemas. The team wanted to know how much of the constructed prompt could be removed by restricting tools.

### Action

The team compared the default with four named tools and a separate placeholder-prompt configuration. The [source record](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters) preserves the measured counts and [original locator](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md#L3-L19).

The earlier [first-request report](../library/advance/harness/first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture) contains the same omp default construction count, not an independent reproduction. Its four other harness counts came from stub captures rather than omp's library method.

### Observed consequence

The researchers recorded fewer constructed characters with four tools. This observation does not show that the restricted tools or placeholder prompt were sufficient for an accepted task.

## Outcome and cost

The comparison produced character counts, not a production acceptance result. Attempts, accepted task results, human effort and total cost are unknown. No cost per accepted result can be calculated.

## Uncertainty and follow-up

Provider wrapping, actual tokenization, extensions and multi-turn growth remain unmeasured. Revisit when the harness version or actual task configuration changes.

## Derived lessons

No lesson is linked: the limited construction probe alone does not establish an end-to-end improvement.
