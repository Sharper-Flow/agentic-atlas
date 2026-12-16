+++
id = "ronacher-2026-codemode"
title = "What is Codemode"
source = "Ronacher, A. What is Codemode. Armin Ronacher's Thoughts and Writings, 2026-10-06. https://lucumr.pocoo.org/2026/10/6/codemode/"
kind = "practitioner guidance"
date = "2026-10-06"
topics = ["security-and-trust", "orchestration"]
related = ["anthropic-2025-code-execution-with-mcp", "concord-code-mode-benchmark"]
+++

# What is Codemode

## Scope and currency

[Armin Ronacher](https://lucumr.pocoo.org/2026/10/6/codemode/) describes Pi 1.0's Codemode, a harness feature he helps build. He has a direct interest in Pi and its Earendil ecosystem. Last checked 2026-12-15. Recheck for changed Pi, execution environment, or model versions. Topics: [Security and trust](../../TOPICS.md#security-and-trust) and [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Sandboxing tool execution does not sandbox the harness

In “Brains vs Hands”, Ronacher distinguishes the trusted harness from the environment where tools execute. They can have different filesystems and trust levels; sandboxing Bash in the latter does not sandbox the harness. This is an architectural explanation, not a measured security assessment. It applies where an agent separates those environments; deployment-specific permissions, escape resistance and independent reproduction are unknown.

### Pi composes harness tools in a separate restricted runtime

In “What Are Tools” and “Orchestrating The Harness”, Ronacher argues that CLI programs compose naturally, but native tools such as image input and subagent orchestration still need harness integration. He describes Pi Codemode as JavaScript running on the harness side in QuickJS and WASM, with no network, filesystem or timers, limited RAM, and access to tools. This is a maintainer's implementation report; no independent security audit or effectiveness comparison is supplied.

This **extends** [Anthropic's code-execution proposal](../orchestration/anthropic-2025-code-execution-with-mcp.md#anthropic-proposes-that-agents-call-tools-by-writing-code-so-intermediate-data-stays-out-of-the-models-context) — “Orchestrating The Harness” specifies a harness-side trust boundary and describes Pi's runtime rather than measuring the proposal's token claims.

### Progressive discovery is not itself evidence of lower total cost

In “Calling MCP Servers”, Ronacher describes progressive tool discovery and code composition in Pi. He presents examples, not comparative cost measurements. This **extends** [Concord's scripted discovery comparison](../concord/code-mode-benchmark.md#scripted-discovery-saved-initial-bytes-but-increased-total-request-bytes) to a different implementation, while Concord measured request bytes in scripted OpenCode runs, not Pi or real-model reliability. Whether Pi lowers total cost is unknown.
