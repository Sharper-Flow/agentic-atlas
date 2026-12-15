+++
id = "advance-harness-hooks"
title = "omp hook and orchestration coverage"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md"
kind = "research report"
date = "2026-12-12"
topics = ["orchestration", "security-and-trust", "the-landscape"]
related = ["advance-harness-comparison"]
+++

# omp hook and orchestration coverage

## Scope and currency

Last checked: 2026-12-14, against the full pinned report.

This inventory summarizes omp 19.5.1 documentation and reports no runtime test. Changes to event semantics or platform support can make it stale. Topics: [orchestration](../../../TOPICS.md#orchestration), [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Tool-call and stop hooks have different coverage

The inventory reports, from omp's documentation, that a `tool_call` handler can block a call, fails closed on error or after its default 30-second timeout, and fires in subagent sessions, but not for eval host-bridge calls. A `session_stop` handler can prevent completion but never fires in task or subagent sessions. No hook sees what a shell process does after launch. [Hook table and exclusions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L9-L38).

These claims come from documentation; the documentation is silent on failure behavior for most other handlers and on several events inside subagents. No functional check or independent reproduction is reported. The inventory **extends** the older [source comparison](comparison.md#tool-hooks-do-not-establish-process-isolation) to omp 19.5.1; neither establishes a complete enforcement boundary.

### Windows support has documented exceptions

The report describes native Windows binaries and an embedded bash engine. It notes that Windows tests for the TUI debug tool run only locally, not in CI, that the Python eval kernel serves tool requests only between cells, and that no Windows-native command sandbox is described. [Platform details](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L69-L81); [Python limitation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L90-L95); [missing statements](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L114-L118). The report describes no Windows test; current support and independent reproduction are unknown.
