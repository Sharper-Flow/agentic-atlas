+++
id = "kamoi-2024-when-llms-self-correct"
title = "When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs"
source = "https://aclanthology.org/2024.tacl-1.78/"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "code-review"]
related = ["huang-2024-llms-cannot-self-correct"]
+++

# When Can LLMs Actually Correct Their Own Mistakes?

## Scope and currency

Kamoi et al., TACL 12 (2024), DOI
[10.1162/tacl_a_00713](https://doi.org/10.1162/tacl_a_00713).
Last checked: 2026-12-14. This record uses the abstract, not the full survey;
its coverage and inclusion criteria remain unverified. Later studies, models,
and feedback techniques can change the survey's conclusions. Topics:
[verification](../../TOPICS.md#verification), [code review](../../TOPICS.md#code-review).

## Evidence

### The surveyed prompted-feedback successes were limited to especially suited tasks

The [abstract](https://aclanthology.org/2024.tacl-1.78/) claims “no prior work
demonstrates successful self-correction with feedback from prompted LLMs”
except studies on exceptionally suited tasks. This is an abstract-level
survey conclusion, not an independent experiment or a claim about all future
models. The peer-reviewed survey synthesizes studies, but its search and
assessment methods have not been checked here; artifact functionality and
independent reproduction are unknown. Applicability to code review depends
on the task, model and feedback; individual underlying studies were not
verified for this record.

**Qualifies**
[Huang et al.'s intrinsic correction result](huang-2024-llms-cannot-self-correct.md#intrinsic-correction-lowered-final-accuracy-in-the-tested-reasoning-tasks):
the survey abstract reports similar limits on prompted feedback, but allows
exceptions for tasks exceptionally suited to self-correction. It reviews
broader work and does not independently reproduce Huang's experiments.

### Reliable external feedback and fine-tuning can enable correction

The [abstract](https://aclanthology.org/2024.tacl-1.78/) claims
“self-correction works well” with reliable external feedback and that
large-scale fine-tuning enables correction. These are survey conclusions,
not guarantees that any particular tests or fine-tuned model will identify
all defects. Only the abstract was checked; study-level conditions, artifacts
and independent replication are unknown. Applying the claims to agent
workflows requires matching the feedback and task to the underlying studies.

### Some published evaluations overestimate self-correction

The survey [abstract](https://aclanthology.org/2024.tacl-1.78/) reports
“unfair evaluations that over-evaluate self-correction” and impractical
frameworks. The abstract does not establish which individual comparison
fails or how much bias results. Full survey methods and independent
reproduction were not checked. This assessment is relevant when comparing
agent workflows, but does not by itself invalidate any particular study.
