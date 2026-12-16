+++
id = "karpathy-2026-hackertube"
title = "HackerTube"
source = "Karpathy, A. HackerTube. 2026-10-31. https://karpathy.bearblog.dev/hacker-tube/"
kind = "practitioner case study"
date = "2026-10-31"
topics = ["adoption", "verification"]
related = []
+++

# HackerTube

## Scope and currency

Andrej Karpathy describes his personal HackerTube project in a blog post. Last checked 2026-12-15 against the post, quoted below. His current commercial interests are not stated in the post. The setup was Claude Code desktop on Mac with Opus 5.5 at medium effort and Sonnet for filtering. A model, harness or deployment change could stale the account. Independent reproduction is unknown.

Topics: [Adoption](../../TOPICS.md#adoption), [Verification](../../TOPICS.md#verification).

## Evidence

### Karpathy reports a two-hour build and a 6,454-video catalog

In [HackerTube](https://karpathy.bearblog.dev/hacker-tube/), Karpathy reports that the agent processed Hacker News comments, filtered recommendations and produced a catalog of 6,454 videos. He says, “This takes ~2 hours now.” This is one creator's self-report without a baseline, independently measured duration, total cost or acceptance criteria; the number of videos is not a quality measure.

### The human provided infrastructure while Claude was asked to deploy and harden

In the post's edit, Karpathy says he manually created a Google Cloud API key, booted a VPS and bought a domain, then told Claude to “update, deploy, secure, harden and optimize the code.” This documents a claimed division of work, not proof of security. The post reports no independent review or security validation; operational cost and later incidents are unknown.
