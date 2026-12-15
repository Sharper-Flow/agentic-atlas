+++
id = "advance-harness-first-requests"
title = "First-request baseline captures across harnesses"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md"
kind = "research report"
date = "2026-12-11"
topics = ["cost-and-models", "the-landscape"]
related = ["advance-harness-baseline", "advance-harness-comparison", "opencode-v2-5-1-source"]
+++

# First-request baseline captures across harnesses

## Scope and currency

Last checked: 2026-12-14, against the full pinned report.

The Advance researchers measured harness defaults on 2026-12-11. Harness versions, model families, project context and configuration may change these results. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Four single stub captures measured main-request characters

The researchers report running each of four harnesses once against a local OpenAI-compatible stub, using the model id `mock-model`. They counted the characters of the system or developer message and of the tool array in the main request, excluding title-generation side requests. [Method and results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L17-L26).

| Harness | Version and configuration | System or developer chars | Tool count and chars | Total chars |
|---|---|---:|---:|---:|
| OpenCode | 2.5.1, source build, Code Mode | 14,663 | 5; 7,950 | 22,613 |
| Cline CLI | 3.0.76, npm, yolo | 4,508 | 4; 8,548 | 13,056 |
| Goose | 1.63.0, release binary, default built-in extensions | 4,262 | 17; 13,506 | 17,768 |
| CodeWhale | 0.10.5, release binary | 4,592 | 12; 26,423 | 31,015 |

OpenCode's captured system message was much larger than its 1.1 KB template; the researchers attribute the difference to a catalog or other injected text, which they did not itemize. CodeWhale also sent 3,940 characters in non-system messages, excluded from its total. Cline looped about 1,470 requests because the stub never called its exit tool; the researchers stopped the run and kept the first request. The mock model id does not trigger model-family prompt variants. [Results and failures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L19-L30).

These counts measure request characters for each harness and default configuration, not model use, token cost or task outcomes. One capture per harness does not establish variability, acceptance, human effort, retries or total cost. The four captured request bodies are in the pinned [measurement folder](https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/measurement), but the stub script the report mentions is not, so the capture cannot be rerun from the pinned artifacts alone. Independent reproduction is unknown. Project context, MCP, rules, memory and added extensions were not measured, and real model families may differ. Four characters per token is the authors' rough estimate. [Limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L34-L45).

The capture **extends** the [v2.5.1 source reading on Code Mode availability](../../opencode-v2-5-1-source.md#code-mode-is-on-unless-permissions-deny-execute): the [capture](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L17-L23) observed a request in Code Mode, whereas source at `d98c6c183c72d0f9aa66108721b2a27c04936df2` describes availability unless permissions deny `execute`. The capture's source commit and permission policy are not established here, so the source reading does not prove its configuration. The [registration rule](../../opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode) also qualifies the report's generalization that built-ins are reached through `execute`: placement depends on registration and per-request direct-tool selection. A stub capture and a source reading use different methods and neither reproduces the other.

This capture **qualifies** the [earlier source-only comparison](comparison.md#static-source-reading-did-not-measure-a-live-request): OpenCode's 14,663-character captured system message held far more than the 1,093-byte template that comparison measured. Bytes and characters are different units, so the two figures give no exact ratio. A later section of the same report still calls OpenCode's baseline only partly known. Atlas reads that passage as written before the capture; the report does not date it ([Part B](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L66-L69)).

qualifies: [Choosing a transport left a second question open](../../charcoal/concern-and-evidence-linkage.md#choosing-a-transport-left-a-second-question-open) — [Advance, line 23](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L23); one stub capture measured 22,613 request characters for OpenCode 2.5.1 in Code Mode. It does not measure model use or cost, so it narrows Charcoal's statement that Code Mode's context cost is unmeasured rather than closing it. The OpenCode version behind Charcoal's install recommendation is not stated, and the two are separate works.

### Pi and omp counts used library construction instead of capture

The researchers report 4,956 characters for Pi 1.9.1 and 31,531 for omp 19.4.11, obtained by calling each harness's prompt-building and tool-definition code rather than capturing a provider request. Pi's CLI hung in one stub attempt, and the cause was not investigated. The researchers did not verify that either library total matches a captured request. [Method and counts](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L5-L15); [capture caveat](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L27-L30).

The omp run used an empty project, an isolated home directory, disabled extension discovery and no configured model. The counts exclude provider wrapping and model-family variants. [Conditions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/base-harness-field-comparison/03-baseline-cost-and-omp-reasons-tested.md#L71-L75). Independent reproduction and task outcomes are unknown. Because the methods differ, ranking these counts against the stub captures is not a controlled comparison.

The [restricted-tool report](baseline.md#restricting-tools-reduced-constructed-first-request-characters) repeats this omp default as its baseline, by the same authors and method; it is not an independent reproduction. The linked [experience](../../../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) records the follow-on attempt.
