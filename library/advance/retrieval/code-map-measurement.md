+++
id = "advance-retrieval-code-map-measurement"
title = "Advance code-map comparison on one repository"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md"
kind = "research report"
date = "2026-12-12"
topics = ["information-organization", "context"]
related = []
+++

# Advance code-map comparison on one repository

## Scope and currency

The authors report a model-free comparison on one Go-heavy repository on 2026-12-12. Checked 2026-12-14. Tool versions, repository revision and workloads matter; later versions could change the results. Topics: [Information organization](../../../TOPICS.md#information-organization), [Context](../../../TOPICS.md#context).

## Evidence

### One repository exposed output and resolution limits

The authors report that graphify 0.9.129 returned about 29,000 estimated tokens for one uncapped hub callers query and omitted some call sites subsequently identified by its grep cross-check. A Go-only prototype capped output but matched references by name; it matched gopls on the two unique names (817 and 34 references), but on the ambiguous `Open` example it returned 313 references versus 134 from gopls. [Graph results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md#L21-L35), [prototype and language server](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md#L45-L71).

This first-party measurement documents conditions and a prototype, but covers one repository, three symbols and no agent tasks or repetitions. The graph and prototype did not index identical language sets. Functional status beyond the author's report and independent reproduction are unknown. It cannot establish agent productivity or general tool rankings.
