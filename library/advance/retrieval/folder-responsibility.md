+++
id = "advance-retrieval-folder-responsibility"
title = "Advance comparison of folder, role and task responsibility"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md"
kind = "research report"
date = "2026-12-11"
topics = ["information-organization", "security-and-trust"]
related = []
+++

# Advance comparison of folder, role and task responsibility

## Scope and currency

Theoretical comparison for the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md), dated 2026-12-11 and checked 2026-12-14. Product changes to tool permissions and path-triggered loading could stale specific claims. Topics: [Information organization](../../../TOPICS.md#information-organization), [Security and trust](../../../TOPICS.md#security-and-trust).

## Evidence

### Folder is a predicate, not an authority

The Advance author distinguishes path-triggered instruction delivery from capability grants and proposes a hybrid: folders request capabilities, protected roles bound privileges, and tasks declare paths for mandatory-rule delivery. The report warns that shell or generator effects may escape tool-argument triggers. [Comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md#L55-L84), [risks](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md#L102-L112).

The mechanism is a proposed design, not a demonstrated security guarantee. The author read vendor documentation through a summarizing fetch tool and reports no measured comparison of folder, role and task delivery; the proposed experiment did not run. Independent reproduction and artifact status are unknown. Applicability depends on the actual harness and enforcement boundary.

Advance later approved this shape as [principle P10](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L99): a folder is a scope predicate and a home for records, never an authority; roles set capability ceilings; the task declares its working set. Its mechanisms remain provisional, and who owns folder manifests and whether task declaration is strict remain open. P10 is an Advance decision, not evidence that the mechanism works.
