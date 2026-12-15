# Source record template

This is a template, not a source record or evidence. Copy the fenced content
into a new Markdown file in this directory and fill the required values using
[Organizing records](../docs/organization.md). Omit inapplicable sections.

```markdown
+++
id = ""
title = ""
source = ""
kind = ""
date = ""
topics = []
related = []
+++

# Title

## Scope and currency

- Source date: use `date` above, or unknown.
- Last checked: date or unknown.
- Version, model, harness, task and environment: as applicable, or unknown.
- Stale triggers and supersession links: as applicable, or unknown.
- Topics: link relevant headings in [the subject map](../TOPICS.md).
- Shared study or run: link other reports and note material differences, if any.

## Evidence

Give each material claim an atomic, scoped heading that makes sense as a link.
Preserve the author's terms; attribute the claim and put its evidence and
conditions beside it. Separate quotation, observation and interpretation.

### [Specific claim under stated conditions]

- Author's claim, source and locator:
- Evidence and conditions: population, task, method and result; include units,
  baseline and comparison conditions where applicable.
- Source quality and rationale:
- Independent reproduction: artifacts available or functional (who ran them);
  independent attempts with original artifacts or replications without them,
  including failed or mixed results and conditions.
- Applicability:
- Limitations and unknowns:
- If relevant: failure or negative result, scope, known cause or conjecture,
  trade-offs and conditions for reconsideration.
- If an evaluation: target (model, harness, combined system, human-assisted
  productivity or engineering outcome); baseline, task, version, budget and
  retries; measured outcome or perception; acceptance criteria and who applied
  them; attempts, accepted results, human effort and total cost including
  failures, with cost per accepted result only if any was accepted; validity
  and attribution limits. Mark unknowns.
- Relations: directed [claim relations](../docs/evidence.md#claim-relations)
  with links and reasons, or none.

## Findings

## Hypotheses

Seek counterevidence and say what would change the conclusion.

## Proposals

## Decisions

Identify evidence and the approving domain owner; keep approval distinct from
findings. Omit this section if there is no approved decision.

## Scenarios and accepted results
```
