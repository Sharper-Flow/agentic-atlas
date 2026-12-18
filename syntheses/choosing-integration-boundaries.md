# When should agent capabilities ship together or separately?

## Best-supported answer

The cost per accepted result of an integration seam in an agent system is
unknown. As a proposal, separate capabilities when independent release,
execution or trust is valuable; consider shipping jointly tuned capabilities
together when coordinated changes dominate. This is a design hypothesis, not
an experimentally established rule. See [ship together or separate](../patterns/capability-design.md#ship-together-or-separate).

## Scope and currency

- Atlas notes checked: 2026-12-17; the linked source notes report their own
  original-source check dates. This synthesis does not recheck originals.
- Outcome: total cost per independently accepted result, including failures,
  maintenance and human effort. None of the comparisons below measures it.
- Scope: conventional service cases and one vendor comparison of whole agent
  harnesses; not a controlled comparison of agent-system seams.
- Revisit when seam-specific comparisons, models, harnesses or protocols change.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration), [The landscape](../TOPICS.md#the-landscape).

## Sources and dependencies

[Fowler's trade-offs](../library/integration-seams/fowler-2015-microservice-trade-offs.md#fowler-weighs-three-benefits-of-separate-services-against-three-costs)
are practitioner judgment. [Segment](../library/integration-seams/noonan-2018-goodbye-microservices.md#per-destination-services-raised-operating-cost-with-each-one-added)
and [Prime Video](../library/integration-seams/kolny-2023-prime-video-monitoring.md#consolidating-the-distributed-pipeline-cut-its-infrastructure-cost-by-over-90)
are separate, uncontrolled team reports. The
[Composio benchmark](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork)
compares whole harnesses under unequal settings. Independent reproduction is
unknown for the benchmark.

## Agreement and conflict

Fowler weighs independent deployment, boundaries and technology choice against
distribution and operational complexity. Coordinated releases lose the
independent-deployment benefit, though other benefits might remain
([deployment caveat](../library/integration-seams/fowler-2015-microservice-trade-offs.md#services-that-must-release-together-lose-the-main-benefit)).
Segment reported increasing operating overhead across more than 140 destination
services. Its test-speed improvement also involved an outbound-traffic recorder,
so it cannot be credited to consolidation alone. Prime Video reported over 90%
lower infrastructure cost for its monitoring service, not the whole company;
the report omits migration cost and a control.

Composio reported Pi passing 20 of 30 tool-use tasks at $0.028 per success
versus omp's 17 of 30 at $0.103, on DeepSeek V4 Flash. Reasoning and API routing
differed, and the comparison did not isolate a component. These figures are not
total cost per accepted change. The reports concern different outcomes and
conditions; they neither contradict one another nor provide a matched seam
ablation.

## Interpretation and limits

The service cases illustrate possible coordination and crossing costs; they
are analogies, not evidence that consolidating agent tools improves outcomes.
A separately enforced trust boundary may matter even when independent release
does not. Measure the boundary's benefit as well as its overhead rather than
assuming that either integration or separation wins.

## Open questions

The [seam-cost question](../questions/questions.md#when-does-a-seam-in-an-agent-system-cost-more-than-it-returns)
calls for matched runs with and without one seam, the same acceptance criteria,
all attempts, latency, failures and maintenance through an upgrade. Such a
comparison, including security effects when relevant, could change this answer.

## Revisions

- 2026-12-17: created from the integration-seam service notes and the Pi and omp
  benchmark.
