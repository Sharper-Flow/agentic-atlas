+++
id = "fowler-2015-microservice-trade-offs"
title = "Microservice trade-offs"
source = "Fowler, M. Microservice Trade-Offs. 2015-07-01. https://martinfowler.com/articles/microservice-trade-offs.html"
kind = "practitioner advice"
date = "2015-07-01"
topics = ["cost-and-models"]
related = ["noonan-2018-goodbye-microservices", "kolny-2023-prime-video-monitoring"]
+++

# Microservice trade-offs

## Scope and currency

- Source date: 2015-07-01. Last checked 2026-12-15.
- The article weighs experience, not measurements. Fowler writes that "our experience of microservice architectures is relatively limited" and that "We don't have many anecdotes yet about long-lived microservice architectures" ([summary](https://martinfowler.com/articles/microservice-trade-offs.html#summary)).
- Related advice by the same author: [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html) and [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html), disputed by Stefan Tilkov's [Don't start with a monolith](https://martinfowler.com/articles/dont-start-monolith.html). These are separate sources not curated here.
- Topics: [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Fowler weighs three benefits of separate services against three costs

- Author's claim: separate services offer strong module boundaries, independent deployment and technology diversity, at the cost of distribution, eventual consistency and operational complexity ([summary list](https://martinfowler.com/articles/microservice-trade-offs.html)).
- Conditions the author attaches: boundaries help only when they are right — "This advantage becomes a handicap if you don't get your boundaries right" ([boundaries](https://martinfowler.com/articles/microservice-trade-offs.html#boundaries)) — and firm module boundaries are possible in a monolith with discipline.
- Source quality: limited; experienced practitioner judgment without a measured comparison.
- Applicability: partial for agent harnesses. The trade-offs describe services owned by teams; they transfer as reasoning, not evidence, to tools, servers and agents in an agent system.

### Services that must release together lose the main benefit

- Author's claim: "There are also plenty of cases where attempted microservices architectures fail at independent deployment, where multiple services need their releases to be carefully coordinated" ([deployment](https://martinfowler.com/articles/microservice-trade-offs.html#deployment)). The footnote adds that a suite of services whose deployments must be coordinated "is not a microservice architecture."
- Interpretation (Atlas): a seam pays for itself through independent release. Where two parts must be tested and shipped together, the seam adds distribution cost without that benefit.
- Limitations: no data on how often coordination is required.
