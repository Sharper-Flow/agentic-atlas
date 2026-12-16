+++
id = "edwards-alexander-2026-accidental-blackboard"
title = "An Accidental Blackboard"
source = "Edwards-Alexander, G. An Accidental Blackboard. Exploring Gen AI, martinfowler.com, 2026-09-02. https://martinfowler.com/articles/exploring-gen-ai/an-accidental-blackboard.html"
kind = "practitioner report"
date = "2026-09-02"
topics = ["orchestration"]
related = []
+++

# An Accidental Blackboard

## Scope and currency

- Last checked: 2026-12-15. Giles Edwards-Alexander is Thoughtworks CTO for Europe, Middle East and India; Thoughtworks sells engineering services.
- One four-day exercise by ten engineers on a simulated airline disruption system; models and harness versions are not specified. New tooling, replications and changes in agent behavior could change applicability.
- Topics: [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Shared repository plans became an accidental coordination channel

- In [Emergent behaviour from tuning our approach](https://martinfowler.com/articles/exploring-gen-ai/an-accidental-blackboard.html), Edwards-Alexander reports that agents linked plans to sections of a shared specification and recorded progress in the repository. Frequent commits and rebases made progress visible to other agents, which reportedly avoided active work and integrated completed dependencies. The team subsequently instructed an agent to monitor and integrate another agent's work.
- This is a first-hand account of one practice exercise, without transcripts, a controlled baseline or measured coordination rate. Independent reproduction and artifact availability are unknown. The account applies to this shared-repository setup, not a demonstrated general multi-agent coordination method.

### Reducing pushes to protect CI removed timely progress signals

- In [The repo as an accidental blackboard for agents](https://martinfowler.com/articles/exploring-gen-ai/an-accidental-blackboard.html), Edwards-Alexander reports frequent commits overloaded CI; the team switched to pushing coherent chunks, depriving agents of continuous progress updates.
- The reported trade-off is observational; CI load, delay and consequences are not quantified. The author doubts the emergent behavior can be reliably recreated by prompting and proposes a separate coordination channel. Independent reproduction is unknown; whether that proposal solves the trade-off is untested here.
