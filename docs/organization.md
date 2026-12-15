# Organizing records

Keep private originals in a private location, not in this repository. Put local
working records in `library/`, which Git ignores; use `inbox/` for unprocessed
material. Check citations and publication rights before sharing any record.
Do not commit raw data.

Each UTF-8 Markdown record, with or without a byte order mark, has TOML
frontmatter and a Markdown body. Use this placeholder template outside the
collection; replace every placeholder before saving it inside the collection
with a `.md` extension in any letter case:

```toml
+++
id = "<stable-id>"
title = "<title>"
source = "<publishable citation or provenance>"
kind = "<record-kind>"
date = "<YYYY-MM-DD or empty string>"
topics = ["<topic>"]
related = ["<existing-record-id>"]
+++
```

Put the Markdown body after the closing delimiter. Quote the date even when
known. Use empty arrays for no topics or links, and `date = ""` when unknown.
IDs and citations must each be unique within the collection; related IDs must
exist. Keep IDs stable when moving or renaming files. Directories may organize
records freely; paths are relative to the collection root and use `/`.
Browsing orders dated records newest first, then undated records; ties sort by ID.
Symlinks are not traversed.

Starter topics include `agent-workflows`, `handoffs`, `evaluation`, `tool-use`,
`coordination`, `software-design`, and `development-theory`. Add terms as
needed rather than forcing new material into an ill-fitting category.

## Batch convention

Only `library/` is checked and indexed; nothing in `inbox/` becomes a record.
Create one stable record per source.
Optionally use a date or ID in the filename, or group files in kind folders;
neither filenames nor folders replace the record ID. Use one canonical citation
or provenance in `source`, sufficient to locate the original. Check existing IDs
and citations before adding records. Update the existing record for the same
source; create a new record for a distinct source. If a possible duplicate is
ambiguous, do not overwrite either record: resolve or report the ambiguity.

Use `topics` for reusable subject labels, and `related` for existing record IDs
with supported relationships, not for citations or speculative connections.
Separate source evidence and direct quotations from your own synthesis and
conclusions. For a short body, use an **Evidence** section for quotations and observations
with page, section, timestamp or other source locators, and a **Synthesis**
section for your interpretation and conclusions. Preserve originals separately.
