# Organizing records

Keep private originals in a private location, not in this repository. Put local
working records in `library/`, which Git ignores; use `inbox/` for unprocessed
material. Check citations and publication rights before sharing any record.
Do not commit raw data.

Each UTF-8 Markdown record has TOML frontmatter and a Markdown body. Use this
placeholder template outside the collection; replace every placeholder before
saving it as a `.md` file inside the collection:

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
Separate source evidence and direct quotations from your own synthesis and
conclusions; preserve a citation that lets a reader locate the original.
