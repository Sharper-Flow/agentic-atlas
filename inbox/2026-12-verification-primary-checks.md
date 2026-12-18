# Verification and recovery: primary checks

- Origin: direct follow-up of leads already deferred in [verification batch 1](2026-12-verification-batch-1.md), not an externally supplied batch or a search.
- Retrieval: direct reads of the linked arXiv HTML and abstract pages on 2026-12-17.

## Dispositions

- [Zhao et al., SpecBench, arXiv 2605.21384v2](https://arxiv.org/html/2605.21384v2): curated in [SpecBench](../library/verification/zhao-2026-specbench.md). Qualifies visible test passes with held-out composition outcomes.
- [Wu et al., Safe to Resume?, arXiv 2608.29381v1](https://arxiv.org/html/2608.29381v1): curated in [Safe to Resume?](../library/verification/wu-2026-safe-to-resume.md). Introduces recovery-boundary hazards distinct from whether an action executed; supports [Concord's report](../library/concord/mechanism-hardening.md#checkpoint-recovery-does-not-restore-every-external-effect) that checkpoints leave external effects outside recovery.

## Knowledge changes

[Independent verification](../syntheses/independent-verification.md) compares held-out outcomes with builder checks; [tool execution](../syntheses/did-the-tool-run.md) distinguishes recovery from effect evidence. Neither paper establishes field incidence or independent reproduction. No glossary change is needed.
