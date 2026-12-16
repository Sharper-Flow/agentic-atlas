# Organizing records

This is a public, Git-tracked collection. Put incoming public links and notes in
[`inbox/`](../inbox/intake.md) and curated Markdown records in `library/`. Never put secrets or
private material in either directory. Link to originals and preserve their
provenance; do not publish third-party full texts without the necessary rights.
Nothing in `inbox/` is a curated record.

Separate research from [product records](../README.md#research-and-product-decisions)
before writing even an inbox note. For example, if a team compares two retrieval
methods and picks one for a release, record the comparison, conditions and limits
here. Leave the release plan, architecture spec and progress reports in the
product's repository; if it has none yet, return them to the product owner
rather than storing them here. A design document alone shows what a team
proposed, not what it implemented.

For first-hand experience from our own prior work, use the
[retrospective ingestion method](retrospectives.md); public research, including
a third-party repository, follows [source intake](../inbox/intake.md).
[Experiences](../experiences/experiences.md) record individual cases;
[lessons](../lessons/lessons.md) and
[anti-patterns](../anti-patterns/anti-patterns.md) derive insights from linked
examples. These notes use descriptive stable filenames and heading links, not
source metadata or source-record IDs. Link each note to its subject map
headings, and list it in its index and the matching reading guides in `topics/`.
Cautions belong in lessons or patterns.

## Create a record

Use the [writing guide](writing.md) for clear, linkable records.
Create one stable record per source. Check existing IDs and citations first;
update the existing record for the same source. If a possible duplicate is
ambiguous, do not overwrite either record: resolve or report the ambiguity.
Separate publications about the same study or run are distinct sources, not
independent studies. Crosslink their records and identify the shared study or
run and any differences in methods, results or interpretation.
Files and folders may be organized freely; moving a file must not change its
record ID. Repair relative links when moving files.

Copy the fenced record in the [source template](../library/record-template.md)
into a new UTF-8 `.md` file in `library/`. The template is guidance, not a
source record or evidence. Fill the empty required values. `date` may remain
empty when unknown; otherwise use a quoted valid `YYYY-MM-DD`. Use empty arrays
when there are no topics or related records. Do not add a placeholder related
ID: every related ID must exist.

Fill `id`, `title`, `source`, and `kind` with nonempty strings without
surrounding whitespace. IDs and source citations must each be unique across
the collection. Give `source` a canonical citation or provenance sufficient to
locate the original. The H1 is the human-readable title.

Choose `topics` from the canonical [subject map](../TOPICS.md). Link each note
to the appropriate map heading using a relative Markdown link. List each new
record in the matching reading guides in `topics/`, not in the root map. Use
`related` for existing record IDs with supported source-to-source relationships.
In the body use directed [claim relations](evidence.md#claim-relations) with
links and reasons; IDs alone do not provide navigable context.

Group links by the question each record helps answer. Reuse the matching
subject heading in guides and indexes. If none fits, add a subject heading,
not a project name or batch date. Name projects when attributing evidence.
Keep a batch's links and dispositions in its `inbox/` note rather than copying
them under a new heading.

Separate quotations and observations in **Evidence**, with page, section,
timestamp or other source locators, from interpretation. For each claim assess
the strength of its sources and explain the rationale, limitations and whether
it has been independently reproduced. Mark unknowns and evidence gaps rather
than assuming reproduction. Use the [claim rubric](evidence.md#claim-rubric)
and record temporal scope and stale triggers as described in
[time and scope](evidence.md#time-and-scope).

Keep [findings](../concepts/glossary.md#finding), hypotheses, proposals and attributed decisions distinct. When
recording a decision from prior work, identify its evidence and approval by the
owner of the relevant domain.
Where relevant, walk whole scenarios through a proposal and record cost and
quality against the accepted result, not merely an attempt. Omit inapplicable
body sections; these are not additional metadata fields. Do not invent sources,
claims, approvals or relationships.

When warranted, update a [synthesis](../syntheses/syntheses.md), an
[open question](../questions/questions.md), or the
[glossary](../concepts/glossary.md), and list a new synthesis in the matching
reading guides. After adding, renaming or removing a glossary term, update
the `Terms:` line of each reading guide that should list it. If the new
source changes none, say so in the intake disposition rather than making a
token edit.

See also: [transferable proposals](../patterns/patterns.md) and
[manual retrieval checks](retrieval.md).

## Check the collection

After adding or moving records, stage them with `git add`, because the script
counts only tracked files, then run `python3 scripts/collection_stats.py`; use
`python3 scripts/collection_stats.py --check` to confirm the README counts and
graphics are current. CI runs the same `--check` on pull requests and on pushes
to `main`.

The script rewrites `assets/collection-map.svg`, `assets/topic-breadth.svg`
and the blocks between the `BEGIN GENERATED` and `END GENERATED` markers in
`README.md`, so two branches that each change the counts conflict there even
when their records do not. Resolve such a conflict by taking `main`'s copy of
each chart and of each conflicted generated block, keeping both sides' other
`README.md` changes, then rerunning the stats script and committing its output;
do not edit the counts by hand. Committing no generated output, or generating it
only after merge, would remove the conflict; that change has not been made.

Install `Markdown==3.10.2` and run `python3 -B scripts/collection_integrity.py`
to check duplicate IDs and exact source citations, related IDs, and topic slugs.
The script also reports missing direct links from assigned topic guides as
advisories; inspect these manually, including links through intermediate pages.
Run `python3 -B -m unittest discover -s tests` to exercise the collection checks.
CI runs both commands. The checks do not assess evidence or citation quality.

Also check the [generated topic chart](../README.md#topics). Split the largest
topic into at least two narrower topics when its source record count reaches
roughly 1.5 times the next largest topic's count. Add the new topics to the
[subject map](../TOPICS.md), give each a reading guide in `topics/`, and retag
the original topic's records.

Review source records manually: check required metadata, dates and [topic](../concepts/glossary.md#topic) slugs;
compare IDs and citations across records for duplicates; and confirm every
`related` ID names an existing source record. Check links and topic headings,
and verify that citations, claims and relationships are supported by the
sources. Report unresolved ambiguity. If you use Graphify, rerun its update
after changing notes; see the
[README](../README.md) for navigation and optional tools.
For each changed reading guide, check that a reader can reach the curated
evidence through a subject question without knowing a project or batch name.
Read changed sections in isolation using the
[writing checklist](writing.md#section-isolation-check).
