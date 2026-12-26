+++
id = "liao-2026-agents-need-documentation"
title = "Agents Don't Need Memory. They Need Documentation."
source = "Liao, K. Agents Don't Need Memory. They Need Documentation. 2026-10-03, updated 2026-10-05. https://liao.gg/blog/agents-dont-need-memory"
kind = "practitioner commentary"
date = "2026-10-03"
topics = ["context", "information-organization"]
related = ["fan-2026-vibemembench", "zhang-2026-memosync", "mehtiyev-2026-stale-instruction-files", "cochran-2026-progressive-disclosure-wiki", "gloaguen-2026-evaluating-agents-md"]
+++

# Agents Don't Need Memory. They Need Documentation.

## Scope and currency

- Source date: published 2026-10-03, updated 2026-10-05. Last checked:
  2026-12-25, full article.
- Interests: Liao makes Operator Memory, the open-source plugin the article
  recommends over competing memory plugins.
- Implementation checked: selected files of
  [Operator Memory at commit `6724b78`](https://github.com/aerovato/operator-memory/tree/6724b78a6960ca17692f073237298a2910d15504)
  (2026-12-14), more than two months newer than the article. The code was read,
  not run.
- Model and task: not stated in the article.
- Stale triggers: a published Operator evaluation, or a release that checks
  whether the agent read or updated its documents.
- Topics: [Context](../../TOPICS.md#context),
  [Information organization](../../TOPICS.md#information-organization).

## Evidence

### Liao argues that maintained documents should replace recalled snippets

- Author's claim, source and locator: memory plugins extract snippets from
  transcripts and inject the most similar few into each prompt. Liao says
  similarity does not show which snippet is correct or current, snippets lose
  their context, the past is treated as truth, an agent cannot search for what
  it does not know is missing, and the store cannot be audited ("The Problem
  with Recall"). He proposes Markdown documents that the agent reads before
  work and maintains afterwards ("Documentation Over Recall"). He adds that
  such documents can be reviewed and reverted like code, shared through Git,
  used from any harness with a basic plugin system, and kept without a
  database or background process ("More Than Database Entries").
- Evidence and conditions: argument and the author's own use since August
  2025. The article gives no measurement, comparison or failure example.
- Source quality and rationale: limited; an unsupported assertion by the maker
  of a competing product. "Every memory plugin on the market works the same
  way" comes with no survey.
- Independent reproduction: not applicable to the argument; no attempt to test
  the product was found in the sources read.
- Applicability: coding agents on long-lived projects, by the author's account.
- Limitations and unknowns: whether documents beat snippets on accepted work,
  and at what maintenance cost.
- Relations: none; the article adds no evidence for or against these records.
  - [VibeMemBench](../fan-2026-vibemembench.md#four-memory-systems-did-not-show-a-gain-over-no-memory-in-twelve-comparisons)
    found no reliable gain from four memory systems, but had no documentation
    arm. Its [failure labels](../fan-2026-vibemembench.md#losing-pairings-were-traced-mostly-to-the-form-of-the-retrieved-record)
    point to lost or buried content far more than to ranking, which fits
    Liao's lost-context objection better than his similarity objection. Raters
    agreed only weakly on those labels.
  - In [MemoSync](../decision-governance/zhang-2026-memosync.md#reviewed-scoped-memory-scored-higher-than-automatic-memory-or-a-shared-file),
    a shared Markdown file scored above automatic memory (51.1% against 47.7%)
    but below memory that developers reviewed and scoped (59.8%). Its automatic
    memory injected every entry rather than retrieving by similarity, so not
    all agent memory fits Liao's description.
  - Liao says a single `AGENTS.md` file "works" but is no longer enough beyond
    a prototype. [Gloaguen et al.](../gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)
    found no significant gain in task success from such files. They did not
    test a larger set of documents that the agent maintains.

### Operator has no published outcome evaluation

- Author's claim, source and locator: in
  [issue 48](https://github.com/aerovato/operator-memory/issues/48#issuecomment-5979061413)
  (2026-10-04), the maintainer of Operator Memory (Operator), the documentation
  plugin Liao's article recommends, says existing memory benchmarks test recall
  from a fixed conversation, so they cannot test Operator. He names a long-running
  agent-task benchmark as the best evaluation and says he lacks the resources
  to run one.
- Evidence and conditions: the project README links this comment as its answer
  on benchmarks.
- Source quality and rationale: strong for the maintainer's own statement that
  the evaluation has not been run; limited for his account of the benchmarks.
- Independent reproduction: not applicable.
- Applicability: the article's effectiveness claims. The maintainer cites no
  test comparing Operator with the recall plugins that the article says do not
  "reliably work".
- Limitations and unknowns: "every" memory benchmark is too broad.
  [VibeMemBench](../fan-2026-vibemembench.md#evaluation-setup), posted two weeks
  earlier, scores repository tasks by their tests. It supplies ready-made task
  histories, so testing Operator would still mean letting the agent write
  documents while doing the earlier tasks.
- Relations: none.

### Operator asks the agent to consult and update documents but does not check that it did

- Author's claim, source and locator: Liao says his plugin, Operator Memory
  (Operator), makes consulting and maintaining documents "structural phases of
  every task", and the agent updates knowledge "without prompt or reminders"
  ("Documentation Over Recall").
- Evidence and conditions: observation from source at the pinned commit. The
  adapters for
  [Claude Code](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/claude-code/src/register.ts),
  [Codex](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/codex/hooks/hooks.json)
  (which runs [`hook.ts`](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/codex/src/hook.ts)),
  [OpenCode V2](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/opencode-v2/src/index.ts)
  and [Kiro](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/helper/src/templates/kiro.ts)
  add instructions and maps to the agent's context. None of these files
  contains a step that checks for a read or an update. The
  [README roadmap](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/README.md#roadmap)
  lists "Reliable Brain Updates" as future work: keeping documents current
  "during long conversations, instead of relying only on the agent to remember".
- Source quality and rationale: strong for what the files contain; the code was
  not run.
- Independent reproduction: unknown.
- Applicability: these four adapters at this commit. The Pi, DeepSeek and
  OpenCode V1 adapters were not read.
- Limitations and unknowns: how often agents follow the instructions is not
  reported.
- Relations: none. Compare
  [rule text and enforcement](../../syntheses/rule-text-and-enforcement.md).

### Operator loads maps at session start and leaves document bodies on disk

- Author's claim, source and locator: Liao says his plugin, Operator Memory
  (Operator), injects only a "lean catalog" at session start,
  describing each document and when to open it, plus paths to code indexes;
  the agent opens the rest when relevant ("Discovery").
- Evidence and conditions: the
  [architecture page](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/docs/architecture.md#what-loads-and-what-doesnt)
  lists more than a catalog: fixed guidance, standing instructions, catalogs,
  the main code index and warnings. By our count the
  [fixed guidance](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/core/src/prompts/preamble-v2.ts)
  (version 2.0, the default) is about 13,200 characters before its templates are
  filled in. In Operator's own repository, the shared
  [instructions](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/.operator-shared/operator.md),
  [catalog](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/.operator-shared/catalog.md)
  and [main index](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/.operator-shared/index/index.md)
  add about 18,100. A
  [trial version 2.1](https://github.com/aerovato/operator-memory/blob/6724b78a6960ca17692f073237298a2910d15504/packages/core/src/preamble-rollout.ts)
  of the guidance goes to 20% of machines; its source file is about the same
  length.
- Source quality and rationale: strong for file contents and sizes; no source
  reports the effect on cost or results.
- Independent reproduction: unknown.
- Applicability: sizes are characters, not billed tokens. The guidance is the
  same in every project; the other files vary, and 18,100 describes one
  repository.
- Limitations and unknowns: whether agents open the right document from the
  catalog.
- Relations: none.
  - In [Cochran's wiki test](../cochran-2026-progressive-disclosure-wiki.md#the-saving-came-from-summaries-and-the-tool-not-from-moving-state-out-of-the-index),
    one-line page summaries began to lower answer cost and a retrieval tool
    helped most. Operator uses descriptions but no retrieval tool.
  - [Gloaguen et al.](../gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files)
    found that repository overviews did not speed up finding the files a fix
    touched, which gives reason to test the code index separately.

### Liao claims agents keep documents fresh but reports steering them by hand

- Author's claim, source and locator: documentation goes stale because people
  treat it as a chore, and agents "do not have this same problem"
  ("Freshness"). Two rules support this: the working agent writes while it
  still holds the full picture, and it rewrites changed facts instead of
  appending. Liao also says that most agents "will not split or consolidate
  documents" ("Discipline") and that he often has to ask for documents to be
  created, rewritten or trimmed ("A Year in the Making").
- Evidence and conditions: the author's experience, without counts.
- Source quality and rationale: limited; the reported manual work narrows the
  freshness claim.
- Independent reproduction: unknown.
- Applicability: agents instructed to maintain documents.
- Limitations and unknowns: drift rate, wrong updates and human review time.
- Relations: none. In
  [Mehtiyev et al.](../decision-governance/mehtiyev-2026-stale-instruction-files.md#agents-worked-around-stale-lines-but-none-repaired-the-file),
  no run repaired a stale instruction file, but those agents were asked only to
  fix code. Whether an upkeep instruction changes that is untested there.

### Liao limits documents to what the code cannot say

- Author's claim, source and locator: record requirements, decisions,
  constraints, standards and reusable research, not summaries of code
  ("Contents"). He also keeps "mappings", including code indexes that help an
  agent find files ("Contents", "Discovery"). Liao
  calls bloat the biggest failure of agent-written documentation and relies on
  instructions and human review of the Markdown diff to control it
  ("Discipline").
- Evidence and conditions: advice with one example. Liao says a recorded
  decision to keep logic in the command-line tool kept its harness adapters
  small; he shows no case without the record.
- Source quality and rationale: limited; practitioner advice.
- Independent reproduction: unknown.
- Applicability: projects whose reasons are not visible in code.
- Limitations and unknowns: the claim that sessions without such documents
  start with "80k tokens worth of exploration" has no source.
- Relations: none. Osmani gives
  [similar advice](osmani-2026-audit-your-agent-files.md#repository-guidance-should-supply-otherwise-unavailable-information);
  two practitioners agreeing is not a measurement.

## Hypotheses

- Documents that an agent maintains while working improve later accepted
  results more than recalled snippets do. A test would run the same sequence of
  repository tasks with no memory, a snippet memory and agent-maintained
  documents, and count upkeep cost and human steering. Equal results, or gains
  smaller than the upkeep, would count against it.
