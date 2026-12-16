+++
id = "pocock-2026-skills-repo-h2"
title = "Matt Pocock's skills repository changes, July–December 2026"
source = "Pocock, M. mattpocock/skills, selected commits, 2026-07-02 to 2026-12-14. https://github.com/mattpocock/skills"
kind = "repository history"
date = "2026-12-14"
topics = ["intent", "orchestration"]
related = ["charcoal-elicitation-methods"]
+++

# Matt Pocock's skills repository changes, July–December 2026

## Scope and currency

Selected repository commits, not a complete history; the date is the latest selected commit. Checked 2026-12-15. Pocock maintains the skills and sells AI training through AI Hero. Commit messages credit Claude and, in some cases, a bot identity. These are instructions and change records, not evidence that agents followed them. Recheck after skill, harness or model revisions. Independent reproduction and runtime adherence are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Planning artifacts became a spec and dependency-linked tickets

The [2026-07-02 commit](https://github.com/mattpocock/skills/commit/386d4ff719a7c420ad1454232d0436b01f1b8c17) renamed `/to-prd` to `/to-spec` and combined `/to-plan` and `/to-issues` into `/to-tickets`. Tickets declare blocking edges, whether represented in a file or a tracker. This is a design change, not a measured comparison of planning methods.

### Grilling batches the decision frontier but does not act before confirmation

The [2026-07-03 commit](https://github.com/mattpocock/skills/commit/0e9a0727924c39cc2a0c7e04d04526a73bef7ac4) added a shared-understanding confirmation gate. The [2026-07-16 commit](https://github.com/mattpocock/skills/commit/a4b2009a1a3ac9575506c10b4c84f08f9bba7a38) changed single questions to rounds of independent frontier questions. The [2026-10-07 commit](https://github.com/mattpocock/skills/commit/95249b0b49782349740fd9b8c6ce32b4e59e497a) calls for wording questions so yes accepts the recommendation. The [2026-12-04 commit](https://github.com/mattpocock/skills/commit/72188b29f453b07d5759c56e303e1542cb1cea92) removed instructions to ask remaining questions while research runs; the [2026-12-09 commit](https://github.com/mattpocock/skills/commit/1fffdf0c54d934d4cde43044cdf7477ec5284dfd) requires facts to be looked up before completion. Commit patches establish the instructions, not effective compliance.

This **extends** [Charcoal's earlier description](../charcoal/11-elicitation-methods.md#separate-interviewing-from-specification-writing): it supplies dated later changes and retains the earlier report's warning about currency.

### The repository renamed its domain files and changed its skill catalog

The [2026-08-15 commit](https://github.com/mattpocock/skills/commit/d80fa0f4ebe0c5714af0adf8670336065233ecc6) changed consumer conventions from `CONTEXT.md` and `CONTEXT-MAP.md` to `GLOSSARY.md` and `GLOSSARY-MAP.md`. On 2026-09-24, the repository [graduated implement-spec](https://github.com/mattpocock/skills/commit/24f41cc26d34ffd688e9105b43798a4b446e267d) and [removed resolving-merge-conflicts](https://github.com/mattpocock/skills/commit/daa01d8aa68ad5c61b68970ec2018d0ce9567be6). The [2026-10-31 software-factory commit](https://github.com/mattpocock/skills/commit/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d) added a factory-design glossary skill; the [2026-11-30 commit](https://github.com/mattpocock/skills/commit/4bf7591fb2a5645c31b01f8035037f02d2631acb) added in-progress `perfect-docs`. These catalog changes do not demonstrate adoption or effectiveness.

### A removed setup skill could commit unrelated work

The [2026-12-14 removal](https://github.com/mattpocock/skills/commit/1320975ca8826bf14b81e57e8368199f49b639f0) deleted `setup-pre-commit`. Its deleted instructions told an agent to stage and commit all changed files; the changeset says that could sweep unrelated work into the commit. This is a source-level hazard, not a measured frequency of accidental commits. Installed copies may persist.
