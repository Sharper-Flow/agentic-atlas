+++
id = "orosz-2026-ramp-ai-transformation"
title = "Inside Ramp's AI Transformation"
source = "Orosz, G., Salmon, J., Klaric, I. Inside Ramp's AI Transformation. The Pragmatic Engineer, 2026-12-01. https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation"
kind = "industry report"
date = "2026-12-01"
topics = ["adoption", "verification"]
related = []
+++

# Inside Ramp's AI Transformation

## Scope and currency

- Last checked: 2026-12-15, using the publicly accessible portion of a paid article. The authors report interviews at Ramp; Ramp sells its Inspect coding agent and other AI infrastructure.
- The company-specific figures and practices may change with adoption, tooling or release processes.
- Topics: [Adoption](../../TOPICS.md#adoption), [Verification](../../TOPICS.md#verification).

## Evidence

### Ramp reports wide agent adoption while product releases stayed flat

- In the [article introduction](https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation), the authors report 99% engineering adoption of Inspect and six times as many Inspect coding sessions as in June, mostly from automations. They also report six times as much committed code while product releases stayed flat and AI spending rose.
- These are company-reported operational figures, not an independent productivity comparison. The article excerpt does not define the code or release baselines or establish causation. Independent reproduction is unknown; the observations concern one company.

### Ramp layers agent work over pre-existing checks

- In [Decision 2](https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation), the authors report that Ramp built static analysis, unit tests and an end-to-end suite before adding agent workflows. They describe an additional nondeterministic agent that tests proposed changes in staging and discards its generated tests.
- This is an interview-based description, not a controlled estimate of the checks' effect. The mix and reliability of checks, and whether the reported approach transfers elsewhere, remain context-dependent. Independent reproduction is unknown.
