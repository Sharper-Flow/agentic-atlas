# ADLC record shapes

Status: proposal

Each record kind has a fixed shape that a deterministic checker can
validate. The agent writes the content; the checker accepts or rejects with a
specific reason. Part of the [agentic development lifecycle](README.md).

## Spec layout

```text
spec/
  intent.md          product purpose, users, non-goals
  glossary.md        domain terms, one definition each
  rules/             one file per rule area; each rule has the rule shape
  data-model/        entities, fields, invariants (rule shape)
  contracts/         interfaces offered to others (schemas, not prose)
  operations.md      cost ceilings, latency, retention, recovery
  decisions/         one file per decision; decision shape
planning/            Foundation and Feature modes only; never authoritative
  questions.md
  research/
  options/
```

## Rule shape

```yaml
id: string            # stable, e.g. RULE-price-observed-date
statement: string     # one sentence, present tense, testable
scope: string         # where it applies
enforced_by:          # at least one
  - kind: test | constraint | check | reviewer
    ref: string       # path, constraint name or role
rationale: string     # optional; link a decision instead when consequential
decision: string      # optional decision id
status: current | superseded
superseded_by: string # required when superseded
```

Checks: `statement` is one sentence; `enforced_by` is non-empty and each
`ref` resolves; no links into `planning/`.

## Decision shape

```yaml
id: string            # e.g. DEC-0007
title: string
status: proposed | current | superseded
decision: string      # what was chosen, at most 3 sentences
why: string           # at most 5 sentences
rejected:             # each option considered and why not, one line each
  - option: string
    reason: string
enforced_by: [ ... ]  # same shape as for rules; may be empty for pure policy
owner: string         # who approved
date: "YYYY-MM-DD"
supersedes: string    # optional
superseded_by: string # required when superseded
```

Checks: length caps; `owner` present when `status` is `current`; supersede
links resolve both ways; no open questions inside a current decision.

## Planning note shape

```yaml
kind: question | research | option | sequence
title: string
owner: string         # required for questions
blocks: [string]      # decision ids or questions this informs
```

Checks: none beyond the header. Planning content is free-form by design;
only its location and header are enforced.

## What the checker must not do

- Rewrite, summarize or reorder content.
- Promote, supersede or discard on its own.
- Accept a rejection override from a model; only the owner can waive a check,
  and a waiver is itself recorded.
