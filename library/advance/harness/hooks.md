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

Last checked: 2026-12-14.

This documentation inventory covers omp 19.5.1, not a runtime test. Changes to event semantics or platform support can make it stale. Topics: [orchestration](../../../TOPICS.md#orchestration), [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Tool-call and stop hooks have different coverage

The inventory reports that `tool_call` can block, fails closed on error or timeout, and fires in subagents, but not for eval host-bridge calls. `session_stop` can prevent completion but never fires in task or subagent sessions. Shell actions after launch are not visible to the hook. [Hook table and exclusions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L9-L38).

These are documentation-derived claims, with event behavior under failure and several subagent cases explicitly unstated. No independent reproduction or functional verification is reported. The distinction applies to the documented release and **extends** the older [source comparison](comparison.md#tool-hooks-do-not-establish-process-isolation), not proof of a complete enforcement boundary.

### Windows support has documented exceptions

The report describes native Windows binaries and an embedded bash engine, while noting that Windows TUI-tool tests were local rather than CI and that Python eval serves tool requests only between cells. [Platform details](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L69-L81); [Python limitation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/omp-capability-inventory/03-hooks-orchestration-windows.md#L90-L95). The report did not test Windows; current support and independent reproduction are unknown.
