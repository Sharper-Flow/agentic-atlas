+++
id = "finley-2026-llm-ui-smells"
title = "LLM UI smells and motivated design"
source = "Finley, T. LLM UI Smells & How to Avoid Them. GitHub Gist. https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb"
kind = "practitioner guide"
date = "2026-10-18"
topics = ["interface-design"]
related = ["hacker-news-2026-llm-ui-smells"]
+++

# LLM UI smells and motivated design

## Scope and currency

- Last checked: 2026-12-22. Source date: 2026-10-18, when the gist was created. This record uses the [revision history's](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb/revisions) latest version, dated 2026-12-12.
- Provenance: the gist names only the account `birep`. In the linked discussion, Hacker News user taylorfinley [claims authorship](https://news.ycombinator.com/item?id=50785416) and says the text is "nearly 100% ai generated" from their notes and feedback, lightly edited and meant for agents rather than human readers.
- Task, model, harness and environment: not specified for a controlled evaluation.
- Stale triggers: source revision, changes to models, design practices or standards, as applicable.
- Topics: [Interface design](../../TOPICS.md#interface-design).

## Evidence

### Repeated decoration can obscure a tool's purpose

In [sections 1, 3 and 4](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb), Finley argues that status badges, nested cards and copied implementation details can distract from users' tasks. The guide asks whether a visual element communicates state or hierarchy. Its prescriptions include absolute bans; the [discussion qualifies that criterion](hacker-news-2026-llm-ui-smells.md#commenters-disagree-about-checklists-and-decoration), since decoration can contribute to how a product feels.

This is a largely AI-generated checklist, not a controlled study. The asserted causes in training and feedback are not demonstrated. Source quality is limited for claims about frequency or causes. Independent reproduction and applicability across products are unknown.

### Avoiding one default can yield another

The guide's section 3, smell 8, describes a predictable cream-and-serif counter-style and advises matching the visual language to the medium and problem. This is an illustrative observation and recommendation, not a measured trend. Independent reproduction is unknown; a model or guide revision could change the examples.
