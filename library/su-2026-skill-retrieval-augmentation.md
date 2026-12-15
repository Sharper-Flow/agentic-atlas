+++
id = "su-2026-skill-retrieval-augmentation"
title = "Skill Retrieval Augmentation for Agentic AI"
source = "https://aclanthology.org/2026.findings-emnlp.1955/"
kind = "conference paper"
date = ""
topics = ["context", "information-organization"]
related = ["agent-skills-specification", "charcoal-agent-tooling"]
+++

# Skill Retrieval Augmentation for Agentic AI

## Scope and currency

Su et al., Findings of EMNLP 2026, October 2026; exact publication day
unknown. Last checked: 2026-12-15. This record uses the
[abstract](https://aclanthology.org/2026.findings-emnlp.1955/); the PDF could
not be extracted and the HTML full text was unavailable. New evaluations or
full-text details could change the interpretation.

Topics: [Context](../TOPICS.md#context),
[Information organization](../TOPICS.md#information-organization).

## Evidence

### SRA-Bench separates retrieval, incorporation and application

Su et al.'s [abstract](https://aclanthology.org/2026.findings-emnlp.1955/)
defines skill retrieval augmentation as retrieving, incorporating and applying
reusable skills on demand. The authors report 5,400 capability-intensive
instances across six domains, 636 manually constructed gold skills and a
26,262-skill corpus. The benchmark separates retrieval, incorporation and
application.

The conference abstract is a primary author report, but its methods and
metrics cannot be assessed from the abstract alone. Models, harnesses,
baselines, budgets, retries, acceptance criteria, accepted counts, human effort
and costs are unknown. Artifact availability, functionality and independent
reproduction are unknown. Applicability beyond the evaluated combined systems
and tasks is uncertain.

Extends [skill metadata preceding body instructions](agent-skills-specification.md#skill-metadata-precedes-body-instructions):
the abstract adds a large-corpus retrieval and application evaluation to a
format and loading recommendation, not an evaluation of that specification.

### Agents can miss useful skills or fail to apply them correctly

In the [abstract](https://aclanthology.org/2026.findings-emnlp.1955/),
Su et al. report improved performance across multiple models and skill-use
strategies, but also sensitivity to distractor skills, insufficient need-aware
loading and failures to turn relevant skills into correct execution. The
abstract supplies no effect sizes, baselines or individual model results.
The authors do not establish that every retrieved skill is applied, nor that
retrieval alone causes success.

The source is a primary study report, but only its abstract was accessible.
The exact tasks, conditions and quantitative outcomes remain unknown;
artifact functionality and independent reproduction are unknown. Applicability
to production coding agents and to always-loaded repository files is partial
at best.

Extends [tool selection and valid output as different failure points](charcoal/10-agent-tooling.md#tool-selection-and-valid-output-are-different-failure-points):
the study reports a further distinction between skill retrieval and correct
application. Skills and tools are different surfaces, so the findings are not
a matched comparison. The
[repository context synthesis](../syntheses/do-repository-context-files-help-coding-agents.md#interpretation-and-limits)
addresses standing repository files and cost; this abstract does not resolve
whether opt-in repository files improve accepted results per dollar.
