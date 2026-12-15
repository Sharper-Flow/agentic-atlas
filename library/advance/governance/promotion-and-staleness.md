+++
id = "advance-governance-promotion-staleness"
title = "Advance: promotion, rollback and stale records"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md"
kind = "research note"
date = "2026-12-11"
topics = ["decision-governance", "state-concurrency-and-recovery"]
related = ["mehtiyev-2026-stale-instruction-files"]
+++

# Promotion, rollback and stale records

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L10) dates this report series to 2026-12-11. The individual publication date is unknown.

Advance's research note [labels](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L3)
agreed text, hypotheses, external evidence and inference, and makes no
decisions. Its external studies were read as tool summaries. Last checked
2026-12-14 at the source revision above. Revisit if primary studies or the
proposed mechanisms change. Topics:
[Decision governance](../../../TOPICS.md#decision-governance) and
[State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Stale instruction use did not necessarily change task success

The note [summarizes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L50-L55)
a preprint on stale agent instructions (arXiv 2611.09802). When an instruction
was stale, agents used the stale test command in 78 of 80 runs and the stale
procedure in 55 of 80, but a stale code location in 0 of 84. Task success was
essentially unchanged across stale, corrected and removed conditions
(p = 1.0). Agents recovered by searching in 130 of 133 encounters, yet only 21
of 133 final reports mentioned the mismatch, and none of 732 runs edited the
instruction file or proposed a fix. The study covers 22 tasks, three stale
cases and two same-vendor models; the authors name confounding among the
three cases and small seeded bugs as limits. Semantic staleness was not
tested. The note grades this M but narrow; independent reproduction and
artifact functionality are unknown. It does not establish that all stale
rules are followed or that success never changes.

Atlas reads the paper directly in
[Mehtiyev et al.](../../decision-governance/mehtiyev-2026-stale-instruction-files.md#agents-worked-around-stale-lines-but-none-repaired-the-file);
same study, not independent evidence. Two figures above differ from the
paper. Of the 133 encounters, 130 reached the current target, 98 after a
repository search and 32 directly (table III), so "recovered by searching"
covers 98, not 130. The paper codes suggested repairs only for the 133
encounters (0 of 133); "none of 732 runs" applies to edits of the
instruction file, not to proposed fixes.

### Undoing authority differs from invalidating dependent work

The note [proposes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L81-L101)
revoking a promoted record by superseding it, and checking derived work
separately. Each candidate check has a failure mode: lazy stamps can
over-flag, declared dependencies can miss links, eager cascades depend on
graph completeness, and merge-only checks find problems late. The supporting
invalidation studies are synthetic, use supplied dependency edges and are
graded L; none uses human-judged dependencies from real engineering records.
In [PACMI](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L89)
(arXiv 2610.05732), removing cascading propagation was not significant
(3 against 11 errors, p = 0.057), and premise checking contributed more; that
weakens the case for eager cascades. The note proposes testing its preferred
combination with replayed amendments; it is untested.

### Promotion gates should reflect the kind of record

The author [infers](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L7-L15)
different candidate acceptance routes for facts, engineering decisions,
rules and intent amendments. This is a design analogy, not a comparative
evaluation; applicability to another authority system is unknown.
