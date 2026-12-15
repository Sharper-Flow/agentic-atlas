+++
id = "claude-code-sandboxing-docs"
title = "Claude Code Bash sandboxing documentation"
source = "https://code.claude.com/docs/en/sandboxing"
kind = "vendor documentation"
date = ""
topics = ["security-and-trust"]
related = ["anthropic-2025-claude-code-sandboxing"]
+++

# Claude Code Bash sandboxing documentation

## Scope and currency

Live documentation with no publication date; last checked 2026-12-15. Recheck when the sandbox design changes. Topics: [Security and trust](../../TOPICS.md#security-and-trust).

## Evidence

### Bash sandboxing is documented as not a security boundary

- Vendor statement: "Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it. One way is to have Claude rerun a command outside the sandbox. To limit what Claude Code itself can reach, run it in a container or virtual machine" ([overview](https://code.claude.com/docs/en/sandboxing)). The page also lists programs, including command hooks and local MCP servers, that run outside the sandbox with the user's access.
- Interpretation (Atlas): a boundary inside the process the agent controls limits ordinary commands; a boundary the agent cannot route around, such as a container or virtual machine, is what the vendor recommends for containment.
- Source quality: direct evidence of the vendor's stated guarantee; no measurement.
- Relations: qualifies [the 2025 sandboxing post](anthropic-2025-claude-code-sandboxing.md#sandboxing-reduced-permission-prompts-by-84-in-internal-use) — the same vendor now limits the local Bash sandbox's guarantee. Supports [tool hooks do not establish process isolation](../advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation) — both find that an in-harness control does not contain what a launched process does.
