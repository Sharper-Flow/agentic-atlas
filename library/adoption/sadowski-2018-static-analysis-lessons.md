+++
id = "sadowski-2018-static-analysis-lessons"
title = "Lessons from Building Static Analysis Tools at Google"
source = "Sadowski, C., Aftandilian, E., Eagle, A., Miller-Cushon, L., Jaspan, C. Lessons from Building Static Analysis Tools at Google. Communications of the ACM 61(4), 58–66, 2018. https://doi.org/10.1145/3188720"
kind = "magazine article"
date = "2018-04-01"
topics = ["adoption"]
related = ["advance-intent-brownfield-research", "charcoal-static-checks", "vijayvergiya-2024-autocommenter"]
+++

# Lessons from Building Static Analysis Tools at Google

## Scope and currency

- Source date: April 2018 (CACM 61(4)); the day of month is not given, so
  `date` uses the first of the month.
- Last checked: 2026-12-15, through a fetch tool's summaries of the
  [CACM page](https://cacm.acm.org/?p=95791) and a
  [course copy of the PDF](https://6826.csail.mit.edu/2020/papers/google-analysis-cacm.pdf);
  numbers below were confirmed in both, and the quoted phrases were
  rechecked against the CACM page text on 2026-12-15.
- Environment: Google's monolithic repository, Tricorder code-review
  analysis, Error Prone and Clang compile-time checks.
- Stale triggers: later reports from Google; agent-generated changes, which
  this predates.
- Topics: [Adoption](../../TOPICS.md#adoption).

## Report setup

- Kind: an experience report by Google engineers, with internal usage data
  and a survey; methods are summarized, not fully described.
- Source quality: limited. Large-scale practice from the tool builders
  themselves; survey size is not given in the text read; the authors say
  the practices rely on Google-specific conditions such as a monorepo and a
  culture of improving legacy code.
- Independent reproduction: not applicable to a practice report; no
  replication known.

## Evidence

### A bulk review of existing warnings led to few fixes

- Author's claim, source and locator: in a FindBugs fixit, engineers
  reviewed 3,954 of 9,473 warnings (42%); 640 of the reviewed warnings (16%)
  were fixed, and 1,746 (44%) led to bug reports; the authors conclude that
  manually triaging and filing bugs does not scale (FindBugs section).
- Evidence and conditions: [report setup](#report-setup).
- Source quality and rationale: limited; one internal event.
- Independent reproduction: unknown.
- Applicability: warnings on code already checked in.
- Limitations and unknowns: earlier notes for this atlas read the 16% as a
  share of all 9,473 warnings; it is a share of the 3,954 reviewed.
- Relations: none.

### Findings at compile time were judged real far more often than on checked-in code

- Author's claim, source and locator: survey participants rated 74% of
  issues flagged at compile time as "real problems", against 21% of issues
  found in checked-in code; 6% against 0% were "critical". The authors
  attribute the gap to a survivor effect: testing and review remove easier
  errors before code is checked in.
- Evidence and conditions: [report setup](#report-setup); survey size not
  given.
- Source quality and rationale: limited; perception survey.
- Independent reproduction: unknown.
- Applicability: findings on new or changing code versus a backlog.
- Limitations and unknowns: the survivor effect is the authors'
  explanation, not tested.
- Relations: none.

### Google shows findings only on code being changed and enforces a check only after cleanup

- Author's claim, source and locator: Tricorder "presents issues only when a
  developer is changing the code in question, before the change is
  committed"; a check becomes a compiler error only after existing instances
  are fixed across the codebase; analyzers whose "not useful" ratio exceeds
  10% are disabled until improved; code-review checks may carry up to 10%
  effective false positives, compiler checks none.
- Evidence and conditions: [report setup](#report-setup). Reviewers
  clicked "Please Fix" more than 5,000 times a day against 250 "Not useful"
  clicks.
- Source quality and rationale: limited; a description of practice, not a
  comparison with alternatives.
- Independent reproduction: not applicable.
- Applicability: a large organization with the ability to fix a whole
  monorepo; specialized domains may need other workflows (authors).
- Limitations and unknowns: no controlled comparison with baseline files or
  inventory-first adoption.
- Relations:
  - extends
    [ratcheting existing debt needs exception review](../charcoal/13-static-checks.md#ratcheting-existing-debt-needs-exception-review)
    — a large-scale practice of enforcing on new or changed code and only
    after cleanup, where the Charcoal chapter proposes baselines without
    reported outcomes.
  - supports
    [existing checks can guide incremental adoption](../advance/intent/advance-intent-brownfield-research.md#existing-checks-can-guide-incremental-adoption)
    — this primary read confirms the changed-code and cleanup-first practice
    that Advance cites from its review; same report, not independent evidence.
  - extends
    [filtering unchanged lines suppressed most greedy-decoding comments](../code-review/vijayvergiya-2024-autocommenter.md#filtering-unchanged-lines-suppressed-most-greedy-decoding-comments)
    — the same changed-code-only rule, applied earlier to Google's static
    analyzers; AutoCommenter measures how many learned-model comments it
    removes, which this report does not. Same organization and review
    workflow, not independent evidence.

## Findings

- Google's static-analysis practice adopts checks per change: findings on
  the code being changed, hard enforcement only after existing instances
  are removed, and noisy checks switched off by a usefulness threshold.
- Findings on existing code were rated real far less often, and bulk review
  of a backlog produced few fixes.
