+++
id = "willison-2026-stateless-mcp"
title = "Stateless MCP has recaptured my interest"
source = "Willison, S. Stateless MCP has recaptured my interest (and inspired mcp-explorer and datasette-mcp). Simon Willison's Weblog, 2026-07-31. https://simonwillison.net/2026/Jul/31/stateless-mcp/"
kind = "practitioner report"
date = "2026-07-31"
topics = ["security-and-trust", "the-landscape"]
related = ["mcp-2026-07-28"]
+++

# Stateless MCP has recaptured my interest

## Scope and currency

[Simon Willison](https://simonwillison.net/2026/Jul/31/stateless-mcp/) is the independent developer of the tools described and has an interest in their adoption. Last checked 2026-12-15. Scope is the 2026-07-28 MCP revision and his own prototypes; later specifications, implementations or model changes could change applicability. Topics: [Security and trust](../../TOPICS.md#security-and-trust) and [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### Stateless MCP removes session affinity from the illustrated request flow

In “What's easier with stateless MCP”, Willison illustrates a tool call without the previous session initialization and says servers need not keep session state or route requests back to the same backend. In “mcp-explorer”, “datasette-mcp” and “llm-mcp-client” he reports building three tools around the revision; he finds building a CLI useful for exploring a specification. This is an implementation account, not a scalability benchmark; independent reproduction is unknown.

This **extends** [the MCP revision's tool contract](../mcp-2026-07-28.md#tool-definitions-permit-expressive-schemas-but-do-not-prove-correct-use) — Willison describes practical client and server exploration, whereas the existing record covers tool schemas and conformance limits.

### Willison argues bounded MCP tools can be easier to audit than open shell access

In “MCP is a safer way to build with agents”, Willison argues that named MCP capabilities are easier to reason about than arbitrary shell commands with open network access; the introduction also suggests smaller local models can use simpler tools. These are practitioner judgments, not a measured security or model comparison. Tool permissions, server behavior and reachable external services determine actual exposure; independent reproduction and comparative attack rates are unknown.
