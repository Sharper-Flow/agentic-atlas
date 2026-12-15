+++
id = "subramanian-2026-mergegym-lineage"
title = "Asymmetric Repository Lineage Modeling and Verifier-Guided Coordination in Concurrent AI Coding Agents"
source = "Subramanian, A., Xu, G., Karthik, N. Asymmetric Repository Lineage Modeling and Verifier-Guided Coordination in Concurrent AI Coding Agents. arXiv:2610.04779, 2026-10-03. https://arxiv.org/abs/2610.04779"
kind = "preprint"
date = "2026-10-03"
topics = ["state-concurrency-and-recovery", "verification"]
related = ["muku-2026-np-bench-coordination-planner", "advance-execution-parallel-merging"]
+++

# Asymmetric Repository Lineage Modeling and Verifier-Guided Coordination in Concurrent AI Coding Agents (MergeGym)

## Scope and currency

- Source date: 2026-10-03.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  limitations and appendices A to C.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue listed.
- Stale triggers: build, test or semantic checkers added to the benchmark;
  population-representative samples.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Verification](../TOPICS.md#verification).
- Secondary account: the Advance
  [parallel-merging record](advance/execution/parallel-merging.md#semantic-interference-rates-cannot-be-transferred-between-samples)
  reports the 47.3% figure from the abstract only; it is a second-hand read
  of this study, not independent evidence.

## Evaluation setup

Shared by the claims below (sections 2 to 6 and 9).

- Evaluation target: coordination signals and checkers over real pull
  requests opened by coding agents (drawn from the AIDev data set), not an
  agent run by the authors.
- Checker: `git merge-tree` on the two heads from their common merge base,
  which decides only textual mergeability. A clean result says nothing about
  build, tests or semantics, as the authors stress.
- Lineage set: 715 replay-labelled pull-request pairs with 167 textual
  conflicts, stratified to over-sample pairs from different agents, so rates
  are not population estimates; held-out test of 497 pairs (117 conflicts),
  split by repository.
- Other tracks: a 577,045-pair scope corpus; 5,936 replayed integrations
  with 1,252 conflicts; 97 repository streams for scheduling replay with
  frozen labels.
- Source quality: limited. Large real data, held-out splits, intervals and
  many robustness checks are strengths; the lineage set is small and
  stratified, and the scheduling results are replay under fixed labels.
  Authors are at MIT CSAIL, Harvard Medical School and Managent, a company;
  any product interest is not stated.
- Artifacts and reproduction: a supplement with derived labels and scripts is
  described; raw hunk text is withheld pending licensing (section 9).
  Independent reproduction: unknown.

## Evidence

### Nearly half of textual conflicts occurred between pull requests with disjoint authored files

- Author's claim, source and locator: of 167 conflicts in the lineage set, 79
  (47.3%) had no authored file in common, so a detector that requires shared
  files could recall at most 52.7% (section 5.1). The authors explain this as
  expected from three-way merge: each pull request's diff is measured against
  its own base, while the merge compares both heads from their common base.
  Rebuilding 48 of the 79 on a common base made all 48 merge cleanly; the
  other 31 were inconclusive (section 5.3).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: parallel branches that start from different bases.
- Limitations and unknowns: the authors could not test whether each pull
  request already conflicted with the main branch of its time, so some cases
  may reflect branch staleness rather than the pair (section 5.3).
- Relations: qualifies
  [NP-Bench's conditional guarantee that disjoint scopes give zero structural conflicts](muku-2026-np-bench-coordination-planner.md#in-simulation-a-disjoint-scope-plan-removed-merge-conflicts-that-late-warnings-did-not)
  — sections 5.1 and 5.3; disjoint authored files still conflicted when
  branches diverged from different bases, so that guarantee depends on
  scopes being measured against a common base, not only on declared files.

### Branch-history features ranked conflict risk well, but running the merge check was already cheap

- Author's claim, source and locator: a rule asking whether the two branches'
  histories since their common base touch a common path reached held-out
  AUROC 0.877; a 12-feature logistic model 0.882 and a random forest 0.902,
  against 0.694 for file overlap and 0.732 for a Claude Haiku 4.5 baseline
  given file lists only (table 2). Checking the top third of pairs found
  81.2% of conflicts (section 6). Local `git merge-tree` took a median of
  0.02 seconds (90th percentile 0.38 seconds), so the authors conclude:
  "when exact replay is cheap, verify everything" (abstract, section 6;
  appendix A, "Verifier timing"). They make no claim of net savings from
  lineage triage over the local check, because the time to fetch branch
  history was not recorded.
- Evidence and conditions: held-out repositories; 30 alternative splits gave
  median AUROC 0.876 (section 9).
- Source quality and rationale: limited; intervals reported, small test set.
- Independent reproduction: unknown.
- Applicability: prediction matters only where the authoritative check is
  costly, remote or queued, such as build and test.
- Limitations and unknowns: the value is in ranking, not a fixed cut-off: at
  the threshold chosen on development data, the logistic model's recall was
  49.6%, below file overlap's 53.8% (appendix A, "Replay-budget utility").
  Zeroing missing branch-history features dropped AUROC to 0.791; the
  authors advise falling back to the exact check when history is incomplete
  (appendix A, "Missing/truncated lineage").
- Relations: none.

### Shared files and duplicated intent were different signals

- Author's claim, source and locator: only 7.38% of 577,045 concurrent pairs
  shared an authored file, a third of those only through configuration or
  documentation files; among 6,945 pairs with near-duplicate titles, 79.6%
  shared no file (section 3.2).
- Evidence and conditions: the scope corpus.
- Source quality and rationale: limited; observational.
- Independent reproduction: unknown.
- Applicability: file overlap does not detect two agents doing the same task
  in different places. In the filtered replay pool, pairs from different
  agents conflicted more often than pairs from the same agent (31.8% against
  20.9%), and conflict yield rose with pull-request size and shared source
  files (appendix B, "T2 replay composition").
- Limitations and unknowns: title similarity is a rough proxy for intent.
- Relations: none.

### Holding back likely-colliding work cut collisions at a large delay cost in replay

- Author's claim, source and locator: over 97 replayed repository streams,
  serializing everything removed all observed scope collisions at a median
  167.3% longer makespan; a gate using open-time features removed a median
  91.7% at 65.0%; a gate with perfect foresight removed all at 33.4%
  (section 4.3). Bootstrap 95% intervals: 114.2% to 195.7% for serializing,
  35.7% to 99.2% delay and 81.2% to 97.5% removal for the gate (appendix A,
  "T3 episode uncertainty").
- Evidence and conditions: frozen labels and durations; agents assumed not to
  react to delay.
- Source quality and rationale: limited; a feasibility analysis, not a
  deployment trial, as the authors say.
- Independent reproduction: unknown.
- Applicability: scheduling trade-offs, measured in file collisions rather
  than failures.
- Limitations and unknowns: collisions are not conflicts or defects.
- Relations: none.

## Findings

Among agent-opened pull requests, nearly half of textual conflicts in a
stratified sample came from branches with no authored file in common, an
expected effect of branches diverging from different bases. Branch history
predicted conflicts far better than file overlap, but a local merge check
took about 0.02 seconds, so the authors recommend running it on every pair.
None of this covers build, test or semantic conflicts.
