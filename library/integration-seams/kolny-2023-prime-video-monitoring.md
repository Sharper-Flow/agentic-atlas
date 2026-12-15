+++
id = "kolny-2023-prime-video-monitoring"
title = "Prime Video moves its stream-monitoring service into one process"
source = "Kolny, M. (Prime Video). Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%. 2023-03-22. Archived 2023-05-04: https://web.archive.org/web/20230504060528/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90"
kind = "case report"
date = "2023-03-22"
topics = ["cost-and-models"]
related = ["fowler-2015-microservice-trade-offs", "noonan-2018-goodbye-microservices"]
+++

# Prime Video moves its stream-monitoring service into one process

## Scope and currency

- Source date: 2023-03-22. The original URL now redirects elsewhere and the AWS mirror returns 404 (checked 2026-12-15); this record cites the 2023-05-04 Wayback capture.
- Adrian Cockcroft [argues](https://adrianco.medium.com/so-many-bad-takes-what-is-there-to-learn-from-the-prime-video-microservices-to-monolith-story-4bd0970423d4) the change was a refactor of one component inside a still-distributed Prime Video, not a move away from microservices; that reading is not curated here.
- Topics: [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Consolidating the distributed pipeline cut its infrastructure cost by over 90%

- Author's claim: the serverless design, with Step Functions orchestration and S3 hand-offs between components, hit "a hard scaling limit at around 5% of the expected load", and "the overall cost of all the building blocks was too high". The team "packed all of the components into a single process"; "Moving our service to a monolith reduced our infrastructure cost by over 90%" and the service now handles "thousands of streams".
- Author's caveat: microservices and serverless components "do work at high scale, but whether to use them over monolith has to be made on a case-by-case basis."
- Source quality: limited. One service's infrastructure bill as a percentage; no absolute baseline, migration cost, latency or developer-effort figures.
- Applicability: partial. The orchestrator performed "multiple state transitions for every second of the stream", and video frames passed between components through an S3 bucket; the author names orchestration and data passing between components as the two most expensive operations. The case shows a seam whose per-crossing cost grew with workload.
- Relations: supports [Fowler's distribution cost](fowler-2015-microservice-trade-offs.md#fowler-weighs-three-benefits-of-separate-services-against-three-costs) — a single case, consistent with the cost he names.
