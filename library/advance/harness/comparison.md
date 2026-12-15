+++
id = "advance-harness-comparison"
title = "Source comparison of OpenCode and omp"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md"
kind = "research report"
date = "2026-12-11"
topics = ["security-and-trust", "the-landscape"]
related = ["advance-harness-baseline", "advance-harness-hooks", "advance-harness-first-requests"]
+++

# Source comparison of OpenCode and omp

## Scope and currency

Last checked: 2026-12-14.

The author compared OpenCode source at `a45602fb` and omp source at `05c04a3d`, including coding-agent 19.4.11. This report was checked at the pinned revision; changed versions or configuration may invalidate the comparison. Topics: [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Static source reading did not measure a live request

The author reports that an attempted mock-server capture was denied and not retried. Hook and permission behavior was not exercised. The OpenCode system template measured 1,093 bytes, excluding the model-family prompt and variable tool schemas; the omp template was 17,591 bytes, excluding selected tool schemas and context. [Versions and refusal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L7-L16); [static sizes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L60-L68).

The figures are not comparable live token totals. The report identifies code and versions but does not establish functional behavior or independent reproduction. The later [OpenCode stub capture](first-requests.md#four-single-stub-captures-measured-main-request-characters) and [omp construction measurement](baseline.md#restricting-tools-reduced-constructed-first-request-characters) used different methods. Comparing token costs would require matching configurations and a tokenizer.

### Tool hooks do not establish process isolation

The author found tool-call blocking mechanisms in source or documentation, but no OS sandbox in either inspected tree; OpenCode workspace-driver isolation was unverified. The author also notes that tool argument hooks cannot see what a shell process does after launch. [Evidence and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/concord-and-base-harness/02-base-harness-capability-vs-requirement.md#L70-L84).

This is a bounded source-and-docs survey, not an adversarial runtime test or proof that no isolation exists in all deployments. Independent reproduction is unknown. The later [omp hook inventory](hooks.md#tool-call-and-stop-hooks-have-different-coverage) **extends** the documented coverage for a newer version.
