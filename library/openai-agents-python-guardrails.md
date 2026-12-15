+++
id = "openai-agents-python-guardrails"
title = "OpenAI Agents Python SDK guardrails"
source = "https://openai.github.io/openai-agents-python/guardrails/"
kind = "documentation"
date = ""
topics = ["orchestration", "security-and-trust"]
related = []
+++

# OpenAI Agents Python SDK guardrails

## Scope and currency

Source date and SDK version unknown; checked 2026-12-14. A documentation or SDK
revision may make these claims stale. Topics: [orchestration](../TOPICS.md#orchestration),
[security and trust](../TOPICS.md#security-and-trust).

## Evidence

### Python SDK parallel input checks can finish after tool calls

OpenAI's [Execution modes](https://openai.github.io/openai-agents-python/guardrails/#execution-modes)
states that the default initial input check runs in parallel and tools may
already have run when it trips; `run_in_parallel=False` completes the check
before the agent starts.

This is vendor documentation for the OpenAI Agents SDK for Python, not an
observed run. Applicability elsewhere, functional status and independent
reproduction are unknown. Code is available via the documentation; SDK version,
runtime conditions and prevalence are unknown.

### Python SDK tool checks run per guarded function invocation

OpenAI's [Workflow boundaries](https://openai.github.io/openai-agents-python/guardrails/#workflow-boundaries)
states that guarded function-tool calls receive per-invocation checks, while
agent-level input and output checks have different boundaries. Tool output
checks occur after execution. The
[Tool guardrails](https://openai.github.io/openai-agents-python/guardrails/#tool-guardrails)
section excludes hosted and built-in execution tools from that pipeline.

This is vendor documentation for the OpenAI Agents SDK for Python, not an
observed run. Applicability elsewhere, functional status and independent
reproduction are unknown. Code is available via the documentation; SDK version,
runtime conditions and prevalence are unknown.
