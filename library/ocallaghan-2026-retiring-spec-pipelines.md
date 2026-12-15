+++
id = "ocallaghan-2026-retiring-spec-pipelines"
title = "We brought in spec-driven development. Then we took it out."
source = "Donal O Callaghan, We brought in spec-driven development. Then we took it out., https://donalocallaghan.com/work/spec-driven/"
kind = "practitioner report"
date = ""
topics = ["intent", "verification", "the-landscape"]
related = ["charcoal-plans-versus-durable-docs", "sacouto-2026-spec-driven-coding"]
+++

# We brought in spec-driven development. Then we took it out.

## Scope and currency

Donal O Callaghan describes one Alludium platform team's process from October 2025 to October 2026. The exact publication date is unknown; the page was checked 2026-12-15. The monorepo, specific tasks and models limit transfer; changing models, skills or team practice could make the account stale. Topics: [intent](../TOPICS.md#intent), [verification](../TOPICS.md#verification), [the landscape](../TOPICS.md#the-landscape).

This first-person account reports the author's own decisions and observations, not an independent evaluation. The underlying PR dataset, internal skills and workflow artifacts are not established as publicly available or functional. Independent reproduction is unknown.

## Evidence

### The first pipeline was mostly used in fragments

In [Why we needed it and What the first version taught us](https://donalocallaghan.com/work/spec-driven/), O Callaghan reports customizing Spec Kit with nine principles and about 26 specialized agents. He says the rules surfaced some issues before review. Team feedback included excessive commands, verbose specs, rigidity and time cost. Most team members used pieces rather than the whole pipeline. This is a qualitative account from one team; adoption denominators and systematic cost or quality measurements are unknown.

### A lighter replacement also lost its full pipeline

In [Specflow](https://donalocallaghan.com/work/spec-driven/), O Callaghan says the March 2026 replacement retained written intent, rules and consequential planning, moved expertise into layer skills and offered tiny, lite and full lanes. He reports that the team used Specflow to ship for about six months. In [The models moved](https://donalocallaghan.com/work/spec-driven/), he reports reviewing roughly 100 merged PRs in early August: none used the full pipeline and about three quarters declared lite. Lite involved a structured issue, layer skills, independent review and PR evidence. Counts and classification detail are limited; merge is not independent proof of quality, and attempts, accepted-result criteria, effort and total cost are unknown.

The August observation preceded later model changes. O Callaghan interprets the later models as reducing the need for durable plans on well-described features. He explicitly describes an observation and decision, not a controlled experiment: the counts do not establish that model improvements caused the decline or that removing stages improved outcomes. Applicability to other teams or risk levels is unknown.

This **qualifies** [the staged exercise comparison](sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost): a team may stop using a full pipeline even where a different staged approach improved benchmark scores; the tasks, measures and baselines differ.

### Retiring the pipeline retained intent and evidence

In [What we kept](https://donalocallaghan.com/work/spec-driven/), the author reports that the team agreed to retire Specflow for new work in October 2026. Layer skills remained, along with an agreed outcome, proportionate proof, supporting changes, ownership of remaining work and a truthful handoff. His account also describes independent review in the lite lane. The report does not establish the outcome after retirement or prescribe a universal process.

This **supports** [Charcoal's distinction between execution mechanics and lasting knowledge](charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics): this team retained reusable layer guidance while removing its pipeline. Charcoal's classification is a proposal, and the account does not compare retention strategies.
