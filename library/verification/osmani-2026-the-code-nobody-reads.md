+++
id = "osmani-2026-the-code-nobody-reads"
title = "The Code Nobody Reads"
source = "Osmani, A. The Code Nobody Reads. Elevate, 2026-09-28. https://addyo.substack.com/p/the-code-nobody-reads"
kind = "practitioner commentary"
date = "2026-09-28"
topics = ["verification", "human-supervision"]
related = ["bacchelli-bird-2013-modern-code-review"]
+++

# The Code Nobody Reads

## Scope and currency

- Source date: 2026-09-28. Last checked: 2026-12-15; quotations are from the published article.
- [Osmani's biography](https://addyosmani.com/bio) says he left Google for Anthropic in 2026 to work on Claude Code. The article reports working inside Anthropic and says he recently joined a new role. The biography does not give the transition date. He identifies his agent-vendor conflict; this issue also contains a Teleport sponsorship.
- The article discusses review practices and predictions, not a controlled trial. Revisit after model, harness or source revisions.
- Topics: [Verification](../../TOPICS.md#verification), [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Review may be selective but a person must own the decision

In [The Code Nobody Reads, introduction](https://addyo.substack.com/p/the-code-nobody-reads), Osmani revises his earlier advice to read every generated line: “Every change still needs some review and every change still needs a person who owns the decision to ship it.” He proposes agent review for some changes, closer human attention for sensitive changes and human approval throughout. He reports that Anthropic does not carefully read every line, but does not provide an independently audited comparison of defects. The vendor's internal practice may not transfer to organizations with weaker checks; independent reproduction is unknown.

### Review also teaches and shares context

In [What review was actually for](https://addyo.substack.com/p/the-code-nobody-reads), Osmani interprets Microsoft research to argue that replacement review must preserve learning and norms as well as defect detection: “It was how junior engineers learned how senior engineers think.” This secondary account supports [Bacchelli and Bird's sampled review-comment result](../code-review/bacchelli-bird-2013-modern-code-review.md#defect-comments-were-less-frequent-than-improvement-comments-in-sampled-discussions), but cites the same study and is not an independent replication. Comment categories do not measure all review value.

### Faster vulnerability discovery can create a human triage queue

The article's disclosed Teleport advertisement reports faster discovery of security bugs and Osmani argues that triage remains costly. This is sponsored vendor evidence and a practitioner interpretation, not a controlled cost comparison; exploitation confirmation and remediation effort are not quantified. Independent reproduction and transfer to other codebases are unknown.
