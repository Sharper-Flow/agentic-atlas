+++
id = "advance-harness-first-requests"
title = "First-request baseline captures across harnesses"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md"
kind = "research report"
date = "2026-12-11"
topics = ["cost-and-models", "the-landscape"]
related = ["advance-harness-baseline", "advance-harness-comparison"]
+++

# First-request baseline captures across harnesses

## Scope and currency

Last checked: 2026-12-14.

The Advance researchers measured defaults on 2026-12-11. Harness versions, model families, project context and configuration may change these results. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Four single stub captures measured main-request characters

The researchers report running each harness once against a local OpenAI-compatible stub using `mock-model`. They counted system or developer message characters and tool-array characters in the main request, excluding title-generation side requests. [Method and results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L17-L26).

| Harness | Version and configuration | System or developer chars | Tool count and chars | Total chars |
|---|---|---:|---:|---:|
| OpenCode | 2.5.1, source build, Code Mode | 14,663 | 5; 7,950 | 22,613 |
| Cline CLI | 3.0.76, npm, yolo | 4,508 | 4; 8,548 | 13,056 |
| Goose | 1.63.0, release binary, default built-in extensions | 4,262 | 17; 13,506 | 17,768 |
| CodeWhale | 0.10.5, release binary | 4,592 | 12; 26,423 | 31,015 |

OpenCode's captured system message was much larger than the 1.1 KB template; the researchers attribute the difference to a catalog or other injected text, which they did not itemize. CodeWhale also sent 3,940 characters in non-system messages, excluded from its total. Cline looped approximately 1,470 requests because the stub did not call the exit tool; the researchers stopped the run and retained its first request. The mock model does not exercise model-family prompt variants. [Results and failures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L19-L30).

These are combined harness request-surface counts, not task outcomes or actual token costs. One capture per harness does not establish variability, acceptance, human effort, retries or total cost. The report identifies versions and method. The four captured request bodies are available in the pinned repository's [measurement folder](https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/measurement), but the stub-server script the report mentions is not present there, so the capture cannot be rerun from the pinned artifacts alone. Independent reproduction is unknown. Project context, MCP, rules, memory and additional extensions were not measured; provider-specific behavior and real model families may differ. Four characters per token is only the authors' rough estimate. [Limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L34-L45).

This capture **qualifies** the [earlier source-only comparison](comparison.md#static-source-reading-did-not-measure-a-live-request): the 1,093-byte OpenCode template omitted material in the 14,663-character system message. The units differ, so these figures do not give an exact size ratio. The report's own later section still describes OpenCode's baseline as only partly known; that passage appears to predate the capture ([Part B](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L66-L69)).

### Pi and omp counts used library construction instead of capture

The researchers report 4,956 characters for Pi 1.9.1 and 31,531 for omp 19.4.11 by calling their prompt-building and tool-definition code, not by capturing a provider request. Pi's CLI hung in one stub attempt; the cause was not investigated. The researchers did not verify whether either library total matches a captured request. [Method and counts](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L5-L15); [capture caveat](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L27-L30).

The omp run used an empty project, isolated home, disabled extension discovery and no configured model. The reported counts exclude provider wrapping and model-family variants. [Conditions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L71-L75). Independent reproduction and functional task outcomes are unknown; cross-method rankings do not establish a controlled comparison.

The [restricted-tool report](baseline.md#restricting-tools-reduced-constructed-first-request-characters) repeats this omp default as its baseline; it is not an independent reproduction. The linked [experience](../../../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) records the follow-on attempt.
