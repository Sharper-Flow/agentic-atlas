+++
id = "advance-harness-comparison"
title = "Source comparison of OpenCode and omp"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md"
kind = "research report"
date = "2026-12-11"
topics = ["security-and-trust", "the-landscape"]
related = ["advance-harness-baseline", "advance-harness-hooks", "advance-harness-first-requests", "opencode-v2-5-1-source"]
+++

# Source comparison of OpenCode and omp

## Scope and currency

Last checked: 2026-12-14, against the full pinned report.

The author compared OpenCode source at `a45602fb` (package 2.5.1) and omp source at `05c04a3d` (coding-agent 19.4.11) by reading code and documentation, without running either harness. Changed versions or configuration may invalidate the comparison. Topics: [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Static source reading did not measure a live request

The author reports that the permission classifier of the author's own agent environment denied an attempt to capture OpenCode's first request against a mock server, and the author did not retry; no hook, permission or subagent behavior was exercised. From source, the OpenCode system template measured 1,093 bytes, excluding model-family prompt files of 300 to 8,112 bytes and the tool schemas, which vary with Code Mode and model. The omp template measured 17,591 bytes, excluding enabled tool schemas, context files, rules and memory. [Versions and refusal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L7-L16); [static sizes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L60-L68).

The figures are file sizes, not comparable live request or token totals. The report identifies code and versions but does not establish functional behavior or independent reproduction. The later [OpenCode stub capture](first-requests.md#four-single-stub-captures-measured-main-request-characters) and [omp construction measurement](baseline.md#restricting-tools-reduced-constructed-first-request-characters) used different methods. Comparing token costs would require matching configurations and the target model's tokenizer.

The comparison **extends** the [v2.5.1 source reading on tool registration](../../opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode): [Advance's static sizes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L60-L68) exclude tool schemas, which vary with Code Mode and model; the other reading explains how registration and per-request selection affect placement. Advance inspected `a45602fb`, whereas the other source record inspected `d98c6c183c72d0f9aa66108721b2a27c04936df2`. Both are source readings, not a measurement of a live request.

### Tool hooks do not establish process isolation

The author found pre-execution tool-call blocking in both harnesses' source or documentation, but no operating-system sandbox in either inspected tree; whether OpenCode's workspace drivers isolate processes was not examined. Both harnesses' block hooks see tool-call arguments, not what a shell process does after launch, so a protected-path rule on `edit` does not cover a `bash` redirect. [Evidence and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L70-L84).

This is a bounded source-and-documentation survey, not an adversarial runtime test or proof that no deployment provides isolation. Independent reproduction is unknown. The later [omp hook inventory](hooks.md#tool-call-and-stop-hooks-have-different-coverage) **extends** the documented coverage to omp 19.5.1.

supports: [A veto stopped the action but not the turn](../../charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn) — [Advance, line 49](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L49); Advance read OpenCode 2.5.1 source and found that `tool.execute.before` can reject a call, while Charcoal ran OpenCode 2.4.1 and observed a veto stop the action. The accounts are independent but use different methods and versions, so neither reproduces the other.
