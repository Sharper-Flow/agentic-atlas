+++
id = "lesse-2026-how-anthropic-builds-software"
title = "How Anthropic builds software in 2026 with Katelyn Lesse"
source = "Orosz, G. How Anthropic builds software in 2026 with Katelyn Lesse. The Pragmatic Engineer, 2026-11-25. https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in"
kind = "vendor interview"
date = "2026-11-25"
topics = ["verification", "human-supervision"]
related = []
+++

# How Anthropic builds software in 2026 with Katelyn Lesse

## Scope and currency

- Last checked: 2026-12-15. Gergely Orosz interviews Katelyn Lesse, Anthropic's platform engineering lead, on The Pragmatic Engineer. Anthropic sells Claude; the publisher's written takeaways are the source here.
- The Claude Messages API migration and Anthropic's reported practices are time-specific. New models, review rules or migration evidence could change applicability.
- Topics: [Verification](../../TOPICS.md#verification), [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Anthropic shadowed its Rust API against the existing Python API

- In [takeaway 3](https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in), the publisher reports that Anthropic shadowed the Python API with the Rust implementation and iterated until responses matched. Lesse estimates engineers closely inspected roughly 20% of generated code. The publisher presents the existing Python service as a useful comparison oracle.
- The publisher quotes Lesse: “As long as you can really boil something down to make it verifiable in some way, then you don’t have to look at every single line of Rust code that’s getting written.”
- This is a vendor employee's retrospective estimate, not an independently audited inspection rate or proof of correctness. The oracle checks parity on observed traffic, not correctness of shared behavior or unseen cases. Exact traffic coverage, failure rates and independent reproduction are unknown. This migration had an existing service to compare; new systems may not.

### Lesse reports continuing planning and team ownership

- In [takeaways 7 and 8](https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in), the publisher reports Lesse's account that project planning and alignment time changed little, and teams of about five to eight people still own systems and on-call.
- This is a vendor employee's qualitative account, not a controlled measurement across companies. Planning time definitions, sample and independent reproduction are unknown; organizational practices may change.
