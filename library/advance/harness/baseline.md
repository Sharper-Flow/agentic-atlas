+++
id = "advance-harness-baseline"
title = "Restricted-tool baseline for omp"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md"
kind = "research report"
date = "2026-12-11"
topics = ["cost-and-models", "the-landscape"]
related = ["advance-harness-comparison", "advance-harness-first-requests"]
+++

# Restricted-tool baseline for omp

## Scope and currency

Last checked: 2026-12-14.

The report measures session construction for omp coding-agent 19.4.11 on an empty project. It was checked against the pinned report; newer versions, real project context or provider wrappers may change the results. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Restricting tools reduced constructed first-request characters

The authors report 31,531 characters for the default system prompt and 11 tool schemas, versus 17,336 with four named tools. With a 1,200-character placeholder system prompt and four tools the total was 7,587; even an empty tool list retained `report_issue`. [Method, figures and caveats](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md#L3-L19).

This is a character count from session construction, not a provider request or tokenizer measurement; the source's four-characters-per-token conversion is approximate. No model call, provider, project extensions, MCP, memory or later turns were included. The replacement prompt was a placeholder and may omit required project rules. The measurement scripts are available in the pinned repository; no functional rerun by another party is reported, and the default row repeats the same authors' earlier measurement rather than reproducing it independently. Independent reproduction and acceptance outcomes are unknown. This directly applies to this configuration, not real end-to-end costs.

The measurement **extends** the [earlier static comparison](comparison.md#static-source-reading-did-not-measure-a-live-request): it measures omp construction, but still does not capture a provider request. The [case](../../../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) records the attempt.

The [first-request report](first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture) reports the same omp default construction measurement; this default is not an independent reproduction. That report also captures four other harnesses against a stub, using a different method.
