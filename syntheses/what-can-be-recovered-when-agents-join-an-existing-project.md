# What can be recovered when agents join an existing project?

Scope: bringing agents into a repository that already has code, owners and
conventions: what can be read from the repository itself, and whether to
adopt per change or start with an inventory. Judged by recovery accuracy,
participation and reported practice, not by accepted agent changes.

## Best-supported answer

Little can be taken from an existing repository as settled. Most
established open-source projects in one February 2026 sample carried no
agent configuration, and those that did mostly had a single context file
([Galster et al.](../library/adoption/galster-2026-harness-engineering-configuration.md#about-9-of-sampled-engineered-repositories-had-any-agent-configuration)).
Models recovering user-goal use cases from code left 44% to 65% of them
unmatched on average per model, on well-documented Java projects
([UCRBench](../library/adoption/xiao-2025-ucrbench-use-case-recovery.md#models-left-44-to-65-of-user-goal-use-cases-unmatched)),
and an enterprise pipeline that extracted 1,612 business rules reported no
precision or recall
([Agrawal et al.](../library/adoption/agrawal-2026-business-rules-reverse-engineering.md#115-extracted-rules-matched-rules-cited-in-production-defect-triage)).
Declared owner files existed in 6.75% of popular repositories. On a
sampled pull request touching an owned file, a designated owner reviewed,
approved or merged it in 38% to 42% of repositories
([Lulla et al.](../library/adoption/lulla-2025-codeowners-review-assignments.md#designated-owners-took-part-in-a-minority-of-pull-requests)),
although owners did more review and decision work per pull request after
adoption than before
([Lulla et al.](../library/adoption/lulla-2025-codeowners-review-assignments.md#designated-owners-did-more-review-and-decision-work-after-adoption)).
The one large-scale practice report adopts checks per change, not by
inventory
([Sadowski et al.](../library/adoption/sadowski-2018-static-analysis-lessons.md#google-shows-findings-only-on-code-being-changed-and-enforces-a-check-only-after-cleanup)).
No curated source compares per-change adoption with an up-front inventory
for agents.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: Accurate, complete recovery and accepted changes per owner
  effort judge adoption. UCRBench measures use-case matches against a reference;
  extracted rule counts and owner-file presence are proxies, and no source
  compares accepted changes or owner effort across adoption orders.
- Version and scope: public GitHub repositories (two samples, Feb 2026 and
  Oct 2024 cutoffs); nine Java projects with GPT-5, GPT-5 mini and DeepSeek-V3.2; one
  anonymized enterprise Java programme; Google's internal static analysis
  up to 2018.
- Revisit triggers: a study of agent adoption on existing repositories that
  measures accepted changes; a measured comparison of inventory-first and
  per-change adoption; recovery studies reporting precision and recall.

## Sources and dependencies

- Four independent studies and one practice report; none measures agent
  changes accepted on an existing project.
- Lulla is an author of both the Galster and CODEOWNERS studies, and
  Treude of both; they are different datasets and questions.
- The [Advance brownfield research](../library/advance/intent/advance-intent-brownfield-research.md)
  is a secondary account of UCRBench, Agrawal et al. and Sadowski et al.,
  read through summaries; the primary records here confirm its figures and
  are not independent of it.
- The context-file
  [synthesis](do-repository-context-files-help-coding-agents.md) covers
  whether such files help; this one covers what exists and what can be
  recovered.

## Agreement and conflict

- Recovery: UCRBench reports unmatched use cases against a hand-built
  reference; Agrawal et al. report rules corroborated by defect triage.
  The settings and units differ, and Agrawal et al. report no omission rate.
- Ownership: CODEOWNERS presence, coverage and participation point to a
  weak signal of decision rights. The same study qualifies this: after
  adoption, designated owners did more decision work per pull request, a
  descriptive ratio without a comparison group. No other source covers
  declared owners.
- Adoption order: Google's per-change practice is a report, not a
  controlled comparison, and predates coding agents.

## Interpretation and limits

- Inference: recovered requirements, conventions and owners are drafts for
  an owner to correct, not inventories to confirm item by item; at 10 to 187
  rules per service and about half of user-goal use cases missing, item-by-item
  confirmation would cost owner time without covering the gaps.
- Inference: the reported practice that worked at scale shows findings on
  changed code and enforces only after cleanup, which favors adopting per
  change.
- What would change this: recovery with high measured recall on
  undocumented systems; an inventory-first adoption shown to reduce owner
  effort or rejected changes against per-change adoption.

## Open questions

- [Should agent adoption on an existing project start with an inventory or per change?](../questions/questions.md#should-agent-adoption-on-an-existing-project-start-with-an-inventory-or-per-change)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: created from [adoption batch 1](../inbox/2026-12-adoption-batch-1.md).
