+++
id = "xiao-2025-ucrbench-use-case-recovery"
title = "UCRBench: Benchmarking LLMs on Use Case Recovery"
source = "Xiao, S., Zhang, Y., Sun, W., Chen, X., Liu, Y., Jin, Z. UCRBench: Benchmarking LLMs on Use Case Recovery. arXiv:2512.13360, v1 2025-12-15. https://arxiv.org/abs/2512.13360"
kind = "preprint"
date = "2025-12-15"
topics = ["adoption"]
related = ["advance-intent-brownfield-research", "agrawal-2026-business-rules-reverse-engineering"]
+++

# UCRBench: recovering use cases from code

## Scope and currency

- Source date: 2025-12-15 (v1, the only version on 2026-12-15). Review
  status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: later versions; other languages; newer models.
- Topics: [Adoption](../../TOPICS.md#adoption).

## Evaluation setup

Shared by the claims below (sections 3 and 4).

- Benchmark: nine Java projects chosen from 200 reviewed GitHub
  repositories for clear READMEs, functional documentation or UML use-case
  diagrams, and modular structure; 232 user-goal and 324 subfunction use
  cases annotated by hand from documentation and code (sections 3.1 to 3.3).
- Models: GPT-5, GPT-5 mini, DeepSeek-V3.2 in chat and reasoning modes
  (section 4.2.1).
- Target: the model's recovery of actor, name and code path for each use
  case, and the share of reference use cases left unmatched ("omission
  rate").
- Scoring: automated, staged matching by path, then name, then actor;
  paths by directory overlap (Jaccard), names by embedding similarity,
  actors mostly by role category with some embedding similarity
  (sections 4.2.2 and 4.3).
- Unknown: attempts per project, cost, annotator count and agreement.
- Source quality: limited. Methods are described, but no artifact link was
  found in the text; the projects were selected for good documentation and
  structure, which the authors say makes recovery easier (section 5);
  authors list Nanyang Technological University, Wuhan University and East
  China Normal University, with no stated product interest.
- Artifacts and reproduction: not found; independent reproduction unknown.

## Evidence

### Models left 44% to 65% of user-goal use cases unmatched

- Author's claim, source and locator: "The omission rate is notably high,
  with average values ranging from 49% to 64%" for user-goal use cases
  (section 4.4.2). The per-model averages in table 3 differ from that
  text: 65% (GPT-5), 63% (GPT-5 mini), 44% (DeepSeek-V3.2 chat) and 53%
  (DeepSeek-V3.2 reasoning), each over 232 reference use cases in nine
  projects.
- Evidence and conditions: [evaluation setup](#evaluation-setup). On one
  project, Ruoyi, DeepSeek-V3.2 reasoning omitted only 9%, while GPT-5
  merged 19 subfunction use cases into one (section 4.4.2).
  Subfunction omission averaged 26% to 43% per model (table 2); the text
  gives family averages of 34% and 34.5% (section 4.4.1).
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  matching thresholds affect what counts as an omission.
- Independent reproduction: unknown.
- Applicability: Java projects with good documentation; deep, multi-module
  and domain-specific systems did worse (section 5).
- Limitations and unknowns: per-project variation is large.
- Relations: supports
  [repository evidence needs evaluation before becoming intent](../advance/intent/advance-intent-brownfield-research.md#repository-evidence-needs-evaluation-before-becoming-intent)
  — this primary read confirms the 49–64% omission range that Advance
  reports from a summary, and adds that table 3 gives 44–65%; it is the
  same study, not independent evidence. Also qualifies
  [115 extracted rules matched rules cited in production defect triage](agrawal-2026-business-rules-reverse-engineering.md#115-extracted-rules-matched-rules-cited-in-production-defect-triage)
  — corroborated rules show that some recovered behavior is real; this
  benchmark measures how much reference behavior goes unrecovered, which
  that report does not. Units (use cases, rules) and settings differ.

### Models produced the wrong granularity and confused actors

- Author's claim, source and locator: models over-generated low-level
  subfunctions (GPT-5 produced 2,103 subfunction use cases for Xpipe) and
  user-goal name accuracy stayed between 35.5 and 43.4; models confused user
  and developer actors and rarely identified specific roles such as student
  or passenger (sections 4.4.1, 4.4.2 and 5).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: well-documented Java projects; see [evaluation setup](#evaluation-setup).
- Limitations and unknowns: name accuracy is a similarity score, not a
  human judgment of usefulness.
- Relations: none.

## Findings

- Recovering what a system does for its users from code alone left, on
  average per model, a quarter to two fifths of reference subfunction use
  cases and two fifths to two thirds of user-goal use cases unmatched,
  with unstable granularity, even on well-documented Java projects.

## Hypotheses

- Interpretation: recovered use cases are a draft for an owner to correct,
  not an inventory to confirm item by item. Lower omission on less
  documented or larger systems would weaken this; the authors expect the
  opposite (section 5).
