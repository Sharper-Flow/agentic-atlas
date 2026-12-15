+++
id = "anthropic-2025-claude-code-sandboxing"
title = "Claude Code sandboxing: filesystem, network and credential boundaries"
source = "Dworken, D., Weller-Davies, O. (Anthropic). Beyond permission prompts: making Claude Code more secure and autonomous. 2025-10-20. https://www.anthropic.com/engineering/claude-code-sandboxing"
kind = "vendor engineering report"
date = "2025-10-20"
topics = ["security-and-trust"]
related = ["claude-code-sandboxing-docs"]
+++

# Claude Code sandboxing: filesystem, network and credential boundaries

## Scope and currency

- Source date: 2025-10-20. Last checked 2026-12-15.
- Anthropic's later [sandboxing documentation](claude-code-sandboxing-docs.md#bash-sandboxing-is-documented-as-not-a-security-boundary) states a narrower guarantee for the local Bash sandbox; read the two together.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust).

## Evidence

### Sandboxing reduced permission prompts by 84% in internal use

- Authors' claim: "In our internal usage, we've found that sandboxing safely reduces permission prompts by 84%." Filesystem and network isolation are both required: without filesystem isolation a compromised agent could escape and gain network access.
- Source quality: limited. Internal usage; no method, population or baseline period is given, and no measured security outcome such as blocked attacks.
- Applicability: Claude Code's sandbox as of the post.
- Relations: qualified by [the later documentation](claude-code-sandboxing-docs.md#bash-sandboxing-is-documented-as-not-a-security-boundary) — the post says sandboxing isolates "even a successful prompt injection"; the documentation says a chosen command can get around the local Bash sandbox.

### Credentials stay outside the sandbox behind a checking proxy

- Authors' claim: in Claude Code on the web, the sandbox is designed so that "sensitive credentials (such as git credentials or signing keys) are never inside the sandbox with Claude Code." A proxy checks each git interaction, for example that a push targets the configured branch, and then attaches the real token.
- Interpretation (Atlas): this is a separate component whose value comes from being outside the agent's reach; merging it into the agent's process would remove the protection.
- Source quality: design description; no adversarial test reported.
