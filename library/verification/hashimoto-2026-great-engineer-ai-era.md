+++
id = "hashimoto-2026-great-engineer-ai-era"
title = "How To Be A Great Engineer In The AI Era"
source = "Peterman, R. How To Be A Great Engineer In The AI Era: Mitchell Hashimoto. The Peterman Pod, 2026-12-14. https://www.youtube.com/watch?v=qHrXR1KYVjg"
kind = "practitioner interview"
date = "2026-12-14"
topics = ["verification", "human-supervision"]
related = []
+++

# How To Be A Great Engineer In The AI Era

## Scope and currency

Ryan Peterman hosts Mitchell Hashimoto, HashiCorp co-founder and creator of Ghostty and Rex, on [The Peterman Pod](https://www.developing.dev/p/e079-mitchell-hashimoto). Hashimoto has a commercial interest in Rex. This record uses Peterman's publisher transcript, last checked 2026-12-15. Recheck after model, verification suite, or product revisions. Topics: [Verification](../../TOPICS.md#verification) and [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Hashimoto varies code review by specification, verification and criticality

At [01:52–03:20](https://www.youtube.com/watch?v=qHrXR1KYVjg&t=112), Hashimoto says he reads little of Rex's Swift bindings because the agent can check behavior against the reviewed libghostty implementation and other terminals. He says he reviews all changes to libghostty itself because it is a low-level building block. At [10:57](https://www.youtube.com/watch?v=qHrXR1KYVjg&t=657) he asks: “Do we have tests? Do we have fuzzing? Do we have human auditors? Is this going directly into production?” These factors inform review intensity. This is his account of practice and risk judgment, not a measured comparison of review strategies; independent reproduction is unknown.

### Hashimoto reports finding problems in nearly every libghostty review

At [03:20–04:09](https://www.youtube.com/watch?v=qHrXR1KYVjg&t=200), Hashimoto says “it’s almost 100% hit rate that I find a problem” when he reviews AI-written changes in libghostty. He also describes AI review alongside human review. At 06:40–07:09 he gives examples including duplicate work, missed platform considerations and special cases. This is an informal self-report, not a calculated defect rate: sample size, selection and denominator are unknown, as are independent reproduction and applicability beyond his projects.
