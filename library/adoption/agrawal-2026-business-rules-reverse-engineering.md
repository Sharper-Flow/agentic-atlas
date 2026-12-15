+++
id = "agrawal-2026-business-rules-reverse-engineering"
title = "From Code to Requirements: Agentic Reverse Engineering of Business Rules at Enterprise Scale"
source = "Agrawal, G., Das, P., L, P., N, M., Sarvade, A., Manivanan, H., Joshna, S., Kalyansundaram, P. From Code to Requirements: Agentic Reverse Engineering of Business Rules at Enterprise Scale. arXiv:2609.22719, v1 2026-09-19. https://arxiv.org/abs/2609.22719"
kind = "preprint"
date = "2026-09-19"
topics = ["adoption"]
related = ["advance-intent-brownfield-research", "xiao-2025-ucrbench-use-case-recovery"]
+++

# From Code to Requirements: business-rule recovery at one enterprise

## Scope and currency

- Source date: 2026-09-19 (v1, the only version on 2026-12-15). No venue
  is given; review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text, sections 4
  and 5.
- Version and environment: see [case setup](#case-setup).
- Stale triggers: later versions; a second deployment; a measured manual
  baseline.
- Topics: [Adoption](../../TOPICS.md#adoption).

## Case setup

Shared by the claims below (sections 3 and 4).

- Case: one anonymized enterprise Java programme, 18 services in 39
  repositories, plus one legacy pilot feature reported as feasibility only
  (section 4.2).
- System: seven LangGraph agents using static analysis, code, tests,
  configuration and documentation; the model is either GitHub Copilot
  Enterprise or the Claude API, set by configuration (section 4.1). Which
  model produced the reported runs is not stated in the sections read.
- Human role: reviewers at escalation points; one hour of review per
  service is assumed in the cost model (section 4.2).
- Target: the combined system and its human review, on artifact coverage,
  cost and faithfulness.
- Unknown: attempts and reruns, precision and recall of rules, reviewer
  effort actually spent, which model ran.
- Source quality: limited. A single-organization industry report by
  Cognizant authors, a services firm with a commercial interest in the
  framework; data and identifiers are withheld for confidentiality.
- Artifacts and reproduction: none available; independent reproduction
  unknown.

## Evidence

### The pipeline extracted 1,612 unverified rules from 14 services

- Author's claim, source and locator: across 14 traced services the
  pipeline "discovered 280 business journeys, extracted 1,612 business
  rules, and mapped 327 test cases", with 10 to 187 rules per service and
  8.78 minutes of automated time per service, excluding human review
  (section 4.2, RQ1, table 2).
- Evidence and conditions: [case setup](#case-setup). The test mapping is
  not independent, because the pipeline also reads the tests (section 4.2,
  RQ3).
- Source quality and rationale: see [case setup](#case-setup); counts, not
  correctness.
- Independent reproduction: unknown.
- Applicability: enterprise Java services with test suites.
- Limitations and unknowns: runtime-only behavior (dependency injection,
  reflection, dynamic proxies) and rules outside application code (stored
  procedures, triggers, message routing) are under-represented or out of
  scope; "coverage metrics do not verify completeness" (section 5).
- Relations: none.

### 115 extracted rules matched rules cited in production defect triage

- Author's claim, source and locator: across five sampled services and over
  100 defects, "115 distinct bRD rules were each corroborated by at least
  one defect triage that named the same rule", matched by an LLM judge with
  unmatched cases escalated to human review (section 4.2, RQ3).
- Evidence and conditions: triage notes were not pipeline inputs, so this
  is the only independent check reported.
- Source quality and rationale: limited; it shows some extracted rules are
  real, not what share are real or what share of real rules were found.
- Independent reproduction: unknown.
- Applicability: enterprise Java services with test suites and defect-triage records; see [case setup](#case-setup).
- Limitations and unknowns: no precision or recall; per-service counts
  withheld.
- Relations: supports
  [repository evidence needs evaluation before becoming intent](../advance/intent/advance-intent-brownfield-research.md#repository-evidence-needs-evaluation-before-becoming-intent)
  — this primary read confirms that the report gives no precision or recall,
  which Advance reports from a summary; same study, not independent evidence.

### The reported 98% cost reduction compares a measured run with a modeled baseline

- Author's claim, source and locator: "agentic requirements recovery reduces
  cost by more than 98% and generation time by 99.4% relative to the manual
  baseline" (section 4.2, RQ2).
- Evidence and conditions: the manual baseline of 34,981 hours is modeled
  from repository metrics of 19 of the 39 repositories, projected to the
  programme, with IFPUG weights, an assumed 100 lines per hour and a $58
  hourly rate, not observed (tables 3 and 5). The agentic side counts
  $1.18 of inference, computed from traced token counts at Claude Haiku
  benchmark prices, and about 18 review hours. It puts no cost on the
  one-time setup, given as about three months in table 5 and three weeks
  in the cost model, and excludes tool licences. The authors
  call the result "indicative of order of magnitude rather than ... a
  controlled measurement" and note the two sides are "not accounted
  symmetrically" (section 4.2).
- Source quality and rationale: limited; a model compared with a partial
  measurement.
- Independent reproduction: unknown.
- Applicability: none beyond this case.
- Limitations and unknowns: cost per accepted requirement, rework and
  downstream errors are not measured.
- Relations: none.

## Findings

- At one enterprise, a static-analysis-first pipeline extracted 1,612
  candidate rules across 14 services, each with source locations, and 115
  of them matched rules engineers cited when triaging defects.
- Completeness, precision and real cost were not measured.

## Hypotheses

- Interpretation: the shape of the process (deterministic extraction first,
  provenance on each rule, humans only at escalation) is the reusable part;
  the cost figure is not evidence. A measured manual comparison would test
  it.
