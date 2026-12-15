+++
id = "anthropic-2025-code-execution-with-mcp"
title = "Code execution with MCP: Building more efficient agents"
source = "Jones, A., Kelly, C. Code execution with MCP: Building more efficient agents. Anthropic Engineering, 2025. https://www.anthropic.com/engineering/code-execution-with-mcp"
kind = "vendor guidance"
date = "2025-11-04"
topics = ["orchestration", "context", "security-and-trust"]
related = ["charcoal-agent-tooling"]
+++

# Code execution with MCP: Building more efficient agents

## Scope and currency

- Source date: 2025-11-04, Anthropic Engineering; written by Adam Jones and
  Conor Kelly (acknowledgments).
- Last checked: 2026-12-15, direct fetch of the page.
- Version, model, harness, task and environment: Model Context Protocol
  (MCP) clients and servers in general; no model, harness or task set is
  named for the figures.
- Stale triggers: changes to MCP clients' tool loading; measured comparisons
  of code execution against direct tool calls.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust).
- Secondary account: [Charcoal's tooling chapter](../charcoal/10-agent-tooling.md#expose-a-small-task-shaped-surface)
  reports the 150,000-to-2,000-token example; same source.

## Evidence

### Anthropic proposes that agents call tools by writing code, so intermediate data stays out of the model's context

- Author's claim, source and locator: presenting MCP servers as code APIs on
  a filesystem lets the agent load only the tool definitions it needs and
  process data in the execution environment, so "the agent only sees what
  you explicitly log or return". In one example, loading definitions on
  demand "reduces the token usage from 150,000 tokens to 2,000 tokens"
  ("Code execution with MCP improves context efficiency"). Loops,
  conditionals and retries run in code rather than through repeated model
  turns ("More powerful and context-efficient control flow"), and the client
  can replace personal data with tokens before it reaches the model
  ("Privacy-preserving operations").
- Evidence and conditions: an illustrative example (a meeting transcript
  copied from Google Drive to Salesforce); the token figures are not a
  measured evaluation, and no task-success comparison is reported.
- Source quality and rationale: limited; vendor guidance from the company
  that created MCP and sells the models, based on examples.
- Independent reproduction: unknown. The post says Cloudflare published
  similar findings ("Code Mode"); that report was not checked.
- Applicability: partial; relevant where tool definitions or tool results
  are large. The authors warn that running agent-generated code "requires a
  secure execution environment with appropriate sandboxing, resource limits,
  and monitoring", an operational and security cost that direct tool calls
  avoid ("State persistence and skills").
- Limitations and unknowns: effect on task success, error rates and total
  cost including sandbox operation is unknown.
- Relations: none.
