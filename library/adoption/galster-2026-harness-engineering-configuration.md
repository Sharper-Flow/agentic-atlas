+++
id = "galster-2026-harness-engineering-configuration"
title = "Harness Engineering for Agentic AI Coding Tools: An Exploratory Study"
source = "Galster, M., Mohsenimofidi, S., Lulla, J. L., Abubakar, M. A., Treude, C., Baltes, S. Harness Engineering for Agentic AI Coding Tools: An Exploratory Study. arXiv:2602.14690, v5 2026-06-30; extends 'Configuring Agentic AI Coding Tools: An Exploratory Study', AIware 2026. https://arxiv.org/abs/2602.14690"
kind = "preprint"
date = "2026-02-16"
topics = ["adoption"]
related = []
+++

# Harness Engineering for Agentic AI Coding Tools: configuration in 2,853 repositories

## Scope and currency

- Source date: v1 2026-02-16; this record uses v5, revised 2026-06-30. The
  arXiv comment says it is based on the AIware 2026 paper "Configuring
  Agentic AI Coding Tools: An Exploratory Study"; this extended version's own
  review status is unknown.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  threats to validity.
- Snapshot: February 2026 (section 6.4). Tools covered: Claude Code, GitHub
  Copilot, Cursor, Gemini and Codex.
- Stale triggers: later snapshots; new configuration mechanisms; tools
  adding AGENTS.md support.
- Topics: [Adoption](../../TOPICS.md#adoption).
- Earlier versions: v1 reported 2,926 repositories; v5 reports 2,853
  after removing vendored, empty and unmatched configuration files
  (section 6.4). Notes for this atlas first read an earlier version; this
  record uses v5 only.

## Study setup

Shared by the claims below (section 3, section 6.4).

- Sample: non-fork, licensed GitHub repositories with at least two
  contributors, created before 2024-01-01, active since 2025-06-01, in the
  ten most common languages, above median commits and watchers, with an
  English README classified as an "engineered" project by GPT-5.2; 32,564
  repositories were cloned and scanned (section 3).
- Detection: file-name and path heuristics for eight configuration
  mechanisms (table 1), designed by one author and cross-checked by two.
- Measure: presence of configuration artifacts, not their use. As a check,
  2,058 of the 2,853 repositories (72.1%) also had AI-attributed commits, a
  lower bound (section 6.4).
- Source quality: limited as evidence of practice, strong as a description
  of public files. Methods, scripts and results are in supplementary
  material; authors list the University of Bamberg, Heidelberg University
  and Singapore Management University, with no stated product interest.
  Presence is not use, and a single LLM labelling run excluded 2,204
  "unsure" READMEs (section 6.4).
- Artifacts and reproduction: supplementary material available; independent
  reproduction unknown.

## Evidence

### About 9% of sampled engineered repositories had any agent configuration

- Author's claim, source and locator: scanning 32,564 cloned repositories
  "resulted in 2,853 repositories that use one or more AI coding tools"
  (section 3).
- Evidence and conditions: [study setup](#study-setup). 2,853 of 32,564 is
  about 8.8%; this record computes the ratio, the paper does not state it.
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: established, active open-source projects on GitHub in
  February 2026; private and enterprise repositories may differ
  (section 6.4).
- Limitations and unknowns: projects that use agents without committing a
  configuration file are not counted.
- Relations: none.

### Context files were the dominant and often only mechanism

- Author's claim, source and locator: "Context Files dominate the
  configuration landscape and are often the sole mechanism in a repository,
  with AGENTS.md emerging as an interoperable standard across tools"
  (abstract).
- Evidence and conditions: 4,768 context files in 2,586 of the 2,853
  repositories (90.6%); CLAUDE.md 34.4% of files, AGENTS.md 31.6%,
  copilot-instructions.md 29.2% (section 6.1). 17.3% of repositories used
  AGENTS.md with no tool-specific artifact (section 5.1). Skills and
  subagents grew slowly. Apart from context files, only Cursor rules and
  Gemini settings exceeded 20% adoption among Claude, Copilot, Cursor or
  Gemini repositories; Codex, with 4 repositories, was too small to
  characterize (section 5.2).
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: established, active open-source GitHub projects that carry agent configuration; see [study setup](#study-setup).
- Limitations and unknowns: content and effect of the files are not
  measured here; the
  [context-file synthesis](../../syntheses/do-repository-context-files-help-coding-agents.md)
  covers evaluations of their effect.
- Relations: none.

### Context files often pointed to another context file

- Author's claim, source and locator: 497 reference pairs; CLAUDE.md had 344
  outgoing references, 301 of them to AGENTS.md; CLAUDE.md was typically
  created first and AGENTS.md added later (section 6.1, figures 6 and 7).
- Evidence and conditions: [study setup](#study-setup); reference types
  classified as direct pointer, short reference or brief summary.
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: repositories configured for several tools.
- Limitations and unknowns: the authors attribute the order to Claude Code
  not supporting AGENTS.md, an interpretation, not a measurement.
- Relations: none.

## Findings

- In this February 2026 sample of established open-source projects, fewer
  than one in ten carried any agent configuration, and those that did
  mostly relied on a single context file.
- Among configured repositories, context files were nearly universal and
  skills, hooks and subagents rare. This cross-sectional count of files
  does not show which mechanism teams adopt first.
