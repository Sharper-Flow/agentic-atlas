# Organizing records

This is a public, Git-tracked collection. Put incoming public links and notes in
`inbox/` and curated Markdown records in `library/`. Never put secrets or
private material in either directory. Link to originals and preserve their
provenance; do not publish third-party full texts without the necessary rights.
Nothing in `inbox/` is a curated record.

## Create a record

Create one stable record per source. Check existing IDs and citations first;
update the existing record for the same source. If a possible duplicate is
ambiguous, do not overwrite either record: resolve or report the ambiguity.
Files and folders may be organized freely; moving a file must not change its
record ID. Repair relative links when moving files.

Copy the template below into a UTF-8 `.md` file in `library/`. The empty
required values make this template invalid until filled. `date` may remain
empty when unknown; otherwise use a quoted valid `YYYY-MM-DD`. Use empty arrays
when there are no topics or related records. Do not add a placeholder related
ID: every related ID must exist.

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

## Evidence

## Findings

## Hypotheses

## Proposals

## Decisions

## Scenarios and accepted results
```

Fill `id`, `title`, `source`, and `kind` with nonempty strings without
surrounding whitespace. IDs and source citations must each be unique across
the collection. Give `source` a canonical citation or provenance sufficient to
locate the original. The H1 is the human-readable title.

Choose `topics` from the canonical [subject map](../TOPICS.md). Link each note
to the appropriate map heading using a relative Markdown link; add links from
the map to real records as they arrive. Use `related` for existing record IDs
with supported relationships. Also link those records in the body using
meaningful relative Markdown links and explain the relationship; IDs alone do not provide navigable context.

Separate quotations and observations in **Evidence**, with page, section,
timestamp or other source locators, from interpretation. For each claim assess
the strength of its sources and explain the rationale, limitations and whether
it has been independently reproduced. Mark unknowns and evidence gaps rather
than assuming reproduction.

Keep findings, hypotheses, proposals and decisions distinct. A decision requires
evidence and approval by the owner of the relevant domain; identify both.
Where relevant, walk whole scenarios through a proposal and record cost and
quality against the accepted result, not merely an attempt. Omit inapplicable
body sections; these are not additional metadata fields. Do not invent sources,
claims, approvals or relationships.

## Check the collection

Run `python3 -m atlas init` if the directories do not exist, then
`python3 -m atlas check` after preparing records. The check validates metadata,
unique IDs and citations, and related IDs; it does not establish that a citation,
link, claim or relationship is correct. Review those manually. The helper does
not traverse symlinks. Use `python3 -m atlas list` to inspect metadata. If you
use Graphify, rerun its update after changing notes; see the
[README](../README.md) for navigation and optional tools.
