# Agentic Atlas

A local research hub for organizing and searching evidence about agentic
software development. Records are Markdown files you prepare yourself; Atlas
does not fetch or ingest research.

## Quickstart

Install [uv](https://docs.astral.sh/uv/) and use Python 3.11 or later. From
the repository root:

```sh
uv sync --locked
uv run --locked python -m atlas init
uv run --locked python -m atlas check
uv run --locked python -m atlas index
uv run --locked python -m atlas list
uv run --locked python -m atlas search "your query"
```

The empty library returns JSON arrays with no results. `init` creates `inbox/`,
`library/`, and `.atlas/` without replacing existing files.

## Workflow

Place material for manual triage in `inbox/`. Prepare records in `library/`
using the intake structure, metadata and linking rules in [Organizing records](docs/organization.md).
Run `check` to validate the whole collection, then `index` after changes. Indexing
validates before writing; search reads the last built index, not live files.
`list` reads the library directly, newest dated records first, then undated,
with IDs breaking ties. List and search return JSON; both accept `--topic`
for a case-insensitive exact topic and `--limit` for a positive result count.
Search defaults to 10 results; list has no default limit. Paths are relative
to `library/`.

Agents organizing research should also follow [AGENTS.md](AGENTS.md).

Search ranks the best matching body chunk per record using a combination of
embedding similarity and exact case-insensitive word overlap with the title
and chunk. It returns ranked results even when there is no exact word match;
it is not an exhaustive keyword search. Chunks are 120 words with 20-word
overlap, and the result snippet is the selected chunk. The embedding model is
downloaded on first use for a nonempty index or search and cached locally;
subsequent use needs the model in that cache. A missing or incompatible index
must be rebuilt.

`inbox/`, `library/`, `.atlas/`, and `graphify-out/` are Git-ignored, not
encrypted or backed up. Keep private originals elsewhere, back up records
separately, and check citations and publication rights before sharing. The
index is a rebuildable local cache containing record metadata and snippets;
protect it as you would the records.

## Optional Graphify CLI

[Graphify](https://github.com/Graphify-Labs/graphify) is separate from Atlas
and is not required for indexing or search:

```sh
uv tool install 'graphifyy==0.9.130'
graphify --version
```

`graphify extract` on documents can send their content to a configured remote
backend. Review that configuration and your privacy obligations before use.
Atlas does not run Graphify extraction or install hooks.

## Tests

```sh
uv run --locked python -m unittest discover -s tests
```

## License

[MIT](LICENSE).
