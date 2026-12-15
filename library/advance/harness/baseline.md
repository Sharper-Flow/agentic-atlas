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

Last checked: 2026-12-14, against the full pinned report.

The report measures session construction for omp coding-agent 19.4.11 on an empty project. Newer versions, real project context or provider wrappers may change the results. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Restricting tools reduced constructed first-request characters

The Advance authors report that omp's default system prompt and 11 tool schemas totalled 31,531 characters; naming four tools reduced the total to 17,336. With four tools and a 1,200-character placeholder system prompt, the total was 7,587. An empty tool list still kept the 197-character `report_issue` tool. [Method, figures and caveats](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md#L3-L19).

These are character counts of what omp's session-construction code produced, not a captured provider request or a tokenizer count; the report's four-characters-per-token conversion is a rough estimate. No model call, provider wrapping, extensions, MCP, skills, memory or later turns were included. The placeholder prompt replaces all generated blocks, so a real replacement may need to re-add project rules; that cost was not measured. Tool descriptions were omp's own, and whether they can be overridden was not checked.

The scripts are available in the pinned [measurement folder](https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/measurement/omp-restricted); no rerun by another party is reported. Independent reproduction and task acceptance are unknown. The result applies to this configuration, not to end-to-end cost.

The measurement **extends** the [earlier static comparison](comparison.md#static-source-reading-did-not-measure-a-live-request): it measures omp construction, but still does not capture a provider request. The [case](../../../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) records the attempt.

The [first-request report](first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture) gives the same 31,531-character omp default. The source labels its default row as reproducing that report, but the same authors used the same method and version, so it is not independent reproduction. The first-request report also captured four other harnesses against a stub, a different method.
