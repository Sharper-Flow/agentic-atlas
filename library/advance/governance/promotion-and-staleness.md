+++
id = "advance-governance-promotion-staleness"
title = "Advance: promotion, rollback and stale records"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md"
kind = "research note"
date = "2026-12-11"
topics = ["decision-governance", "state-concurrency-and-recovery"]
related = []
+++

# Promotion, rollback and stale records

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L10) dates this report series to 2026-12-11. The individual publication date is unknown.

Advance's research note distinguishes evidence, inference and
proposals; last checked 2026-12-14 at the source revision above. Revisit if
primary studies or the proposed mechanisms change. Topics:
[Decision governance](../../../TOPICS.md#decision-governance) and
[State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Stale instruction use did not necessarily change task success

The note [reports](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L48-L57)
stale-command use in 78 of 80 cases and stale-procedure use in 55 of 80, but
zero stale-location use in 84; task success was essentially unchanged across
conditions. Agents recovered by searching in 130 of 133 encounters, but none
of 732 runs edited the instruction file or proposed a fix. The source
attributes the findings to a summarized preprint covering 22 tasks, three
stale cases and two same-vendor models. Semantic
staleness was not tested. This is indirect, narrow evidence; independent
reproduction and functional status of the artifacts are unknown. The report
does not establish that all stale rules are followed or that success never
changes.

### Undoing authority differs from invalidating dependent work

The note [proposes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L81-L101)
superseding a promoted record while separately checking derived work.
Lazy stamps can over-flag, declared dependencies can miss links, eager
cascades depend on graph completeness, and merge-only checks discover issues
late. The supporting invalidation studies are synthetic and use supplied
edges, not human-judged dependencies from real engineering records. In the
[PACMI summary](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L87-L92),
removing cascading propagation was not significant (3 versus 11 errors,
p = 0.057), and premise checking contributed more; that weakens the case for
eager cascades. The
proposed combination has not been independently reproduced here.

### Promotion gates should reflect the kind of record

The author [infers](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md#L7-L15)
different candidate acceptance routes for facts, engineering decisions,
rules and intent amendments. This is a design analogy, not a comparative
evaluation; applicability to another authority system is unknown.
