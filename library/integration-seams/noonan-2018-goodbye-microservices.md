+++
id = "noonan-2018-goodbye-microservices"
title = "Goodbye microservices: Segment merges 140 services into one"
source = "Noonan, A. (Segment). Goodbye Microservices: From 100s of problem children to 1 superstar. 2018-07-10. https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices"
kind = "case report"
date = "2018-07-10"
topics = ["cost-and-models"]
related = ["fowler-2015-microservice-trade-offs", "kolny-2023-prime-video-monitoring"]
+++

# Goodbye microservices: Segment merges 140 services into one

## Scope and currency

- Source date: 2018-07-10; originally on Segment's engineering blog, now hosted by Twilio. Last checked 2026-12-15.
- The post is a single team's self-report about one data-delivery pipeline.
- Topics: [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Per-destination services raised operating cost with each one added

- Author's claim: Segment ran one service and queue per destination; "our operational overhead increased linearly with each added destination", and "The overhead from managing all of these services was a huge tax on our team." The team consolidated "the now over 140 services into a single service" ([Ditching Microservices and Queues](https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices#ditching-microservices-and-queues)). Shared libraries had diverged between services.
- Reported measures: the full test suite went from up to an hour to milliseconds after the team added a recorder for outbound test traffic during the migration, so this gain is not from consolidation alone; the team made 32 shared-library improvements under the old design and 46 in the year after consolidation; one engineer can deploy the service in minutes.
- Source quality: limited. Counts are self-reported over periods of different scope; there are no cost, latency or incident figures and no control.
- Applicability: partial. Many near-identical components behind one shared library, owned by one small team; the services varied mainly in destination, not in owner or release cadence.
- Relations: supports [Fowler's coordination caveat](fowler-2015-microservice-trade-offs.md#services-that-must-release-together-lose-the-main-benefit) — services sharing a library that had to stay consistent paid distribution costs without independent evolution.
