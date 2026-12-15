+++
id = "jain-2026-harness-cost"
title = "Are Harnesses Worth the Cost?"
source = "Naresh Jain, Are Harnesses Worth the Cost?, 2026-10-13. https://martinfowler.com/articles/are-harnesses-worth-the-cost.html"
kind = "practitioner experiment"
date = "2026-10-13"
topics = ["intent", "verification", "cost-and-models"]
related = ["charcoal-task-briefs"]
+++

# Are Harnesses Worth the Cost?

## Scope and currency

Naresh Jain's [report](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html) was checked on 2026-12-15. Recheck for revisions or evaluations on different tasks, models, briefs or harnesses. Jain founded Specmatic, the company whose tool was used in the experiment; the described method supports the reported comparison but the author's product interest and small sample limit its strength. Artifact availability and independent reproduction are unknown.

Topics: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification), [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### A bundled harness improved observed Luna acceptance but not Sol acceptance

In [experiment setup](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html#ExperimentSetup) and [testing a cost-optimized model](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html#TestingACost-optimizedModel), Jain reports 10 fresh, isolated attempts per condition on one greenfield Java backend-for-frontend with an unusually detailed brief. Codex used low reasoning effort. GPT-6 Luna passed 3/10 without the harness and 10/10 with it; GPT-6 Sol passed 10/10 in both conditions. The external evaluator required successful startup and all 178 tests to pass; this is test acceptance, not human review or merge. The harness combined contracts, examples, guidance and executable feedback, so the comparison cannot isolate a component. Retries within attempts, human effort and total costs are unknown; applicability to existing codebases and less detailed briefs is untested.

qualifies: [Charcoal's account of the same experiment](charcoal/01-task-briefs.md#a-bundled-harness-helped-one-model-but-not-both) — the primary report's setup and model sections specify the acceptance criterion; the two records are not independent studies.

### Per-attempt estimates rose with the harness

In [the economics of consistent outcomes](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html#TheEconomicsOfConsistentOutcomes), Jain reports mean estimated API-equivalent cost per attempt of $0.086 without versus $0.273 with the harness for Luna, and $0.406 versus $2.679 for Sol. These are token-based estimates, not bills, and exclude human effort, harness creation and maintenance, and repair of failures. Although harnessed Luna and unharnessed Sol each passed 10/10 in this sample, these per-attempt estimates do not establish total cost per accepted result or long-run reliability.
