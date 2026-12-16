+++
id = "osmani-2026-agentic-verification"
title = "Agentic Verification"
source = "Osmani, A. Agentic Verification. Elevate, 2026-10-14. https://addyo.substack.com/p/agentic-verification"
kind = "practitioner commentary"
date = "2026-10-14"
topics = ["verification"]
related = []
+++

# Agentic Verification

## Scope and currency

- Source date: 2026-10-14. Last checked: 2026-12-15; quotations are from the published article.
- [Osmani's biography](https://addyosmani.com/bio) says he left Google for Anthropic in 2026 to work on Claude Code, but does not date the transition; his September article [describes working inside Anthropic](https://addyo.substack.com/p/the-code-nobody-reads). He has a vendor and book interest.
- Guidance concerns coding-agent verification loops; specific models and harness versions are not given. Revisit after model, harness or source revisions.
- Topics: [Verification](../../TOPICS.md#verification).

## Evidence

### Agent-runnable checks can provide iterative feedback

In [Verification is the bottleneck](https://addyo.substack.com/p/agentic-verification), Osmani argues that agents need checks they can run and interpret before human review: “it’ll write a change, run the check, read the output, and try again over and over until it can pass the check.” This is practitioner advice, not a controlled comparison of feedback loops. The article reports no accepted-result rate or complete cost. Independent reproduction is unknown, and a passing check need not cover the requirement.

### Properties and old-new comparisons check different risks

In [There's a whole spectrum of tests](https://addyo.substack.com/p/agentic-verification), Osmani recommends end-to-end user flows, generated inputs against stated properties, and differential comparison with an old implementation. He notes end-to-end checks can be slow and flaky. These are design recommendations, not proof of complete coverage; an old system can preserve wrong behavior and properties can omit requirements. Independent reproduction of the proposed combination is unknown.

### Slow or flaky checks can encourage retries

In [Make the loop fast and deterministic](https://addyo.substack.com/p/agentic-verification), Osmani hypothesizes that agents will rerun unreliable tests and run slow checks less often: “it’ll pick retrying as its preferred strategy.” He recommends quick deterministic feedback and heavier checks before integration. The article provides no controlled test of the proposed mechanism; independent reproduction is unknown. Isolating flaky checks must not silently remove necessary coverage.
