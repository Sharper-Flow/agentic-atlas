+++
id = "lulla-2025-codeowners-review-assignments"
title = "Automated Code Review Assignments: An Alternative Perspective of Code Ownership on GitHub"
source = "Lulla, J. L., Kula, R. G., Treude, C. Automated Code Review Assignments: An Alternative Perspective of Code Ownership on GitHub. arXiv:2512.05551, v3 2026-11-11. https://arxiv.org/abs/2512.05551"
kind = "preprint"
date = "2025-12-05"
topics = ["adoption"]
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
- Topics: [Adoption](../../TOPICS.md#adoption).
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

- Author's claim, source and locator: across all pull requests, the strict
  adherence rate was 19.07%, and 20.31% when owner authorship also counts
  (section IV-B1).
- Evidence and conditions: in one sampled pull request per repository,
  adherence was 41.98% for high-coverage and 38.27% for low-coverage
  repositories. Once a pull request touched an owned file, owner
  involvement was similar across coverage levels (Cohen's h at most 0.13;
  section IV-B1, appendix C).
- Source quality and rationale: see [study setup](#study-setup).
- Independent reproduction: unknown.
- Applicability: popular public GitHub repositories with a CODEOWNERS file; see [study setup](#study-setup).
- Limitations and unknowns: rates understate participation through hidden
  team membership (section VI).
- Relations: none.

## Findings

- A declared owner file, where it existed, named governance roles more than
  core contributors, and those owners took part in a minority of the
  changes they were named for.

## Hypotheses

- Interpretation: an ownership file is a signal of who maintains or
  reviews, not a reliable record of who decides. A study showing high
  owner participation where branch protection requires it would narrow
  this.
