+++
id = "anthropic-usage-limit-best-practices"
title = "Anthropic help: usage limit best practices"
source = "https://support.claude.com/en/articles/9797557-usage-limit-best-practices"
kind = "vendor help article"
date = ""
topics = ["cost-and-models"]
related = ["anthropic-api-rate-limits"]
+++

# Anthropic help: usage limit best practices

## Scope and currency

- Source date: unknown.
- Last checked: 2026-12-14, together with the related article
  [How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work).
- Version and environment: Claude subscription plans (Pro, Max and others).
  Per-minute API limits are a different meter; see
  [Anthropic API rate limits](anthropic-api-rate-limits.md).
- Stale triggers: Anthropic publishing a token-level formula for plan usage
  limits, or rewording either article.
- Topics: [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Claude plan usage limits count cached project content less, not zero

- Author's claim, source and locator: under "Use project knowledge bases
  effectively", Anthropic writes that when project content is referenced
  "while it's still cached, cached portions count less against your limits
  than new content"; the article's list of caching features says the same.
- Evidence and conditions: vendor help text. It gives no ratio, no
  token classes and no formula.
- Source quality and rationale: authoritative for the vendor's intent, but
  qualitative.
- Independent reproduction: unknown.
- Applicability: the passage describes project documents in Claude's own apps.
  It does not say how prompt-cache reads and writes from Claude Code or another
  coding harness count against the same plan.
- Limitations and unknowns: "counts less" does not mean "does not count". The
  related article lists the factors that affect usage: "the length and complexity
  of your conversations, the features you use, which Claude model you're
  chatting with, and the effort level you've selected". It also states that
  usage across "claude.ai, Claude Code, Claude Desktop" counts toward "the same
  usage limit". Neither article publishes token accounting.
- Relations: qualifies
  [default API input limits exclude cache reads](anthropic-api-rate-limits.md#default-api-input-limits-count-cache-writes-but-not-cache-reads)
  — the API rule cannot be assumed to describe plan limits, and this article
  implies cached content still counts for some amount.
