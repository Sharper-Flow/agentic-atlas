# The landscape

[Subject map](../TOPICS.md#the-landscape) — What can existing harnesses, methods and tools teach us?

Start with [Charcoal’s guide to agentic coding context](../library/charcoal/README.md) and its [source register and verification limits](../library/charcoal/sources.md).

## Choose and examine tooling

- [Agent tooling: selection, feedback and exposure cost](../library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- [OpenCode 2.4.1: what a before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md)
- Source reading: [OpenCode v2.5.1 placement, compaction and file edits](../library/opencode-v2-5-1-source.md).
- [What OpenCode learned while redesigning its harness](../syntheses/opencode-team-lessons.md) connects the team's stated reasons to the resulting design.
- Vendor sources: [OpenCode 2.0 announcement](../library/opencode-2-0-announcement.md), [OpenCode Reloaded](../library/opencode-reloaded.md), and [V1 migration guide](../library/opencode-v1-migration-guide.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).
- [Why we replaced our harnesses](../syntheses/why-we-replaced-our-harnesses.md) compares selected first-hand cases and their limits.

## Advance v2 (December 2026)

[Advance v2 batch entry point](../inbox/advance-v2.md).

These research reports and first-hand design history inform Advance v2 decisions, not Atlas decisions.

- Research: [OpenCode and omp comparison](../library/advance/harness/comparison.md); [Concord mechanisms and trade-offs](../library/advance/harness/concord-review.md); [omp hooks](../library/advance/harness/hooks.md); [package audit](../library/advance/harness/package-audit.md); [omp restricted-tool baseline](../library/advance/harness/baseline.md); [first-request captures across harnesses](../library/advance/harness/first-requests.md).
- First-hand: [restricted omp tool set](../experiences/advance-harness-baseline.md). The probe counted constructed request characters, not task outcomes.

## What do shipped harnesses share, and does it show what works?

Start with the [landscape synthesis](../syntheses/what-does-harness-convergence-show.md) and its [open question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work).

- Eleven harnesses read at source: [Barbaste et al.](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md) (no frameworks or code embeddings, on-demand skills, memory write paths, isolation).
- Many agents on one repository: [Cursor's scaling report](../library/the-landscape/lin-2026-cursor-scaling-agents.md), with outside checks of its browser by [Willison](../library/the-landscape/willison-2026-fastrender-build.md) and [SIG](../library/the-landscape/heijstek-2026-fastrender-maintainability.md).
- Documentation against wiring: [Gas Town's merge queue](../library/the-landscape/gastown-2026-source-reading.md).

## Adjacent guides

[Adoption](adoption.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Security and trust](security-and-trust.md)
