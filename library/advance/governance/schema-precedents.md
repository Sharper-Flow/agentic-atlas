+++
id = "advance-governance-schema-precedents"
title = "Advance: precedents for governance record schemas"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/record-schema-precedents/01-precedents.md"
kind = "research note"
date = "2026-12-11"
topics = ["information-organization", "decision-governance", "context"]
related = ["advance-governance-constraint-delivery"]
+++

# Precedents for governance record schemas

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L24) dates this report series to 2026-12-11. The individual publication date is unknown.

Advance's research note [read every web source](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/record-schema-precedents/01-precedents.md#L3)
as a fetch-tool summary with short quotes on 2026-12-11, and makes no
technology choice. Checked 2026-12-14 at the pinned revision above. Revisit
when the named formats or standards change. Topics:
[Information organization](../../../TOPICS.md#information-organization),
[Decision governance](../../../TOPICS.md#decision-governance) and
[Context](../../../TOPICS.md#context).

## Evidence

### Loading formats do not prove effective rule delivery

The note [compares](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/record-schema-precedents/01-precedents.md#L5-L13)
vendor and specification descriptions of rule loading in Kiro steering files,
Cursor rules and Agent Skills, graded M. The author reports four shared load
classes: always loaded, loaded by file match, loaded by description match,
and manual. In each format the author sets the class as a stored field, and
none delivers a rule only when it is violated. The author infers load classes
Advance could derive instead. The comparison describes formats, not measured
correctness or compliance; no independent reproduction or functional test is
established.

### Provenance and verification links are precedents, not an integrated schema

The note [reports](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/record-schema-precedents/01-precedents.md#L15-L46)
policy metadata (OPA), requirement-to-check links (OSLC, S-CORE) and
provenance formats (SLSA, W3C PROV). From these it infers a derived
enforcement category and an origin stamp set by the platform rather than the
writer. Its taint precedent, CaMeL, reports 77% of AgentDojo tasks solved
with provable security against 84% undefended, a task-success cost; the note
grades the mechanism M from a partial read and its transfer to a record
store L. The note says no source combines all the proposed authority, scope,
status, provenance and taint fields, and none measures how much metadata a
model should see. The standards evidence concerns format; transfer to a new
record store is unvalidated, and reproduction is unknown.

## Relations

Is qualified by [the delivery analysis](constraint-delivery.md#delivery-scope-correctness-and-obedience-are-different-questions):
a load route does not establish the correct mandatory set or agent obedience.
