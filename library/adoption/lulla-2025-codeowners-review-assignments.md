+++
id = "lulla-2025-codeowners-review-assignments"
title = "Automated Code Review Assignments: An Alternative Perspective of Code Ownership on GitHub"
source = "Lulla, J. L., Kula, R. G., Treude, C. Automated Code Review Assignments: An Alternative Perspective of Code Ownership on GitHub. arXiv:2512.05551, v3 2026-11-11. https://arxiv.org/abs/2512.05551"
kind = "preprint"
date = "2025-12-05"
topics = ["adoption", "code-review"]
related = []
+++

# Automated Code Review Assignments: CODEOWNERS on GitHub

## Scope and currency

- Source date: v1 2025-12-05; this record uses v3, revised 2026-11-11.
  Review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  threats to validity.
- Data cutoff: 2024-10-09 (section II-B).
- Stale triggers: later versions; GitHub changes to rulesets or review
  routing.
- Topics: [Adoption](../../TOPICS.md#adoption), [Code review](../../TOPICS.md#code-review).
- Earlier versions: notes for this atlas first read v1, whose adherence
  figures differ from v3. This record uses v3 only.

## Study setup

Shared by the claims below (sections II and III).

- Sample: the 10,000 most-starred GitHub repositories; 675 had a CODEOWNERS
  file, 645 of them valid. Pull-request analysis uses a random sample of
  222 of 562 active software repositories (section II).
- Data: over 840,000 pull requests and about 2.1 million reviews
  (section II-D).
- Measures: "adherence" means a designated owner reviewed, approved or
  merged the pull request; it records participation, not a requirement
  set by branch protection (section IV-B1). Contribution-based owners are
  developers with at least 5% of a file's lines by git blame (section
  IV-B2).
- Source quality: limited. Large public data with a Zenodo package; authors
  list academic affiliations with no stated product interest; team
  membership is invisible, and two thirds of eligible pull requests touch
  only team-owned files, so adherence is understated (section VI).
- Artifacts and reproduction: replication package referenced; independent
  reproduction unknown.

## Evidence

### Few popular repositories used CODEOWNERS, and most files were minimal

- Author's claim, source and locator: 675 of the 10,000 most-starred
  repositories (6.75%) had a CODEOWNERS file; the median file had two rules
  and 40% had a single rule; coverage was bimodal, at most 10% or at least
  90% of files (section III).
- Evidence and conditions: [study setup](#study-setup). Low-coverage files
  mostly protect build, CI, dependency, licence and documentation files
  (table II).
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: popular public repositories.
- Limitations and unknowns: private and smaller repositories may differ
  (section VI).
- Relations: none.

### Most designated owners were not top committers

- Author's claim, source and locator: "79% of individual code owners (8,114
  out of 10,287) were not among the top 100 most frequent committers"
  (section IV-B2).
- Evidence and conditions: when they did take part, designated and
  contribution-based owners behaved alike per pull request (negligible
  effect sizes, table VI).
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: popular public GitHub repositories with a CODEOWNERS file; see [study setup](#study-setup).
- Limitations and unknowns: teams are excluded from the comparison.
- Relations: none.

### Designated owners took part in a minority of pull requests

- Author's claim, source and locator: on the most recent merged pull
  request that touched an owned file, sampled in 81 high-coverage and 81
  low-coverage repositories, adherence was 41.98% and 38.27% of
  repositories. Across all pull requests in the full dataset, the strict
  adherence rate was 19.07%, and 20.31% when owner authorship also counts
  (section IV-B1). Unlike the sampled rates, these are computed "over all
  PRs in all analyzed repositories" (section IV-B1).
- Evidence and conditions: once a pull request touched an owned file,
  owner involvement was similar across coverage levels (Cohen's h at most
  0.13; section IV-B1, appendix C). Of 120 repositories with at least ten
  eligible pull requests naming an individual owner, the median showed an
  owner's approval on 41% of them, and 15 on at least 90% (section VI).
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: popular public GitHub repositories with a CODEOWNERS file; see [study setup](#study-setup).
- Limitations and unknowns: rates understate participation through hidden
  team membership (section VI). Participation is observed, not required:
  branch-protection history is not public.
- Relations: none.

### Designated owners did more review and decision work after adoption

- Author's claim, source and locator: at adoption, designated owners'
  review, decision (approval and merge) and authoring activity jumped
  (p = 0.017, 0.001 and 0.011); over the following year they did 26% more
  review work and 36% more decision work per pull request than before,
  while contribution-based owners did 20% less review work per pull
  request (section IV-B4, table VIII).
- Evidence and conditions: [study setup](#study-setup); pooled activity
  of designated owners in the 139 of 222 sampled repositories that name
  individual owners, 12 months either side of adoption.
- Source quality and rationale: see [study setup](#study-setup); a
  regression discontinuity design without a comparison group of
  non-adopting repositories.
- Independent reproduction: unknown.
- Applicability: popular public GitHub repositories that adopted
  CODEOWNERS; see [study setup](#study-setup).
- Limitations and unknowns: no pre- or post-adoption slope was
  significant; the per-pull-request ratios are descriptive and weight
  active repositories more; the authors cannot separate review routing
  from other activity that accompanied adoption (section VI).
- Relations: none.

## Findings

- A declared owner file, where it existed, named governance roles more than
  core contributors, and those owners took part in a minority of the
  changes they were named for.
- After adoption, designated owners did more review and decision work per
  pull request than before.

## Hypotheses

- Interpretation: an ownership file is a signal of who maintains or
  reviews, not a reliable record of who decides. The post-adoption rise in
  owners' decision work is counterevidence; a study showing high owner
  participation where branch protection requires it would narrow this.
