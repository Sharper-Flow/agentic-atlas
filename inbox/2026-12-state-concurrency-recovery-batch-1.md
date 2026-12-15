# State, concurrency and recovery batch 1

- Origin: supplied. Primary sources cited in earlier public research notes on
  [recovery and safe concurrency](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md)
  and [parallel agents and merging](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md),
  in the Advance v2 research collection, plus three papers handed over from
  the [intent batch](https://github.com/Sharper-Flow/agentic-atlas/pull/30)
  as better placed here. Not a search.
- Selection: the agent studies that measure what happens when parallel work
  is merged or when work passes between sessions, and the one practitioner
  report on session hand-over the notes rely on, chosen because they bear
  most directly on keeping parallel and resumed agent work correct. Each was
  read in full on 2026-12-15 from the arXiv HTML or the publisher's page,
  with Claude's page fetch and direct download of public URLs; only public
  URLs were sent.
- Lookups: one Claude web search on 2026-12-15 to check an author's
  affiliation for a source-quality statement. Exact query: `Graham Neubig
  All Hands AI OpenHands co-founder`. No limits or exclusions. The result
  was confirmed by fetching the public
  [All Hands announcement](https://openhands.dev/blog/introducing-all-hands-ai).
- Overlap check: no record on main or on the other open topic branches
  curates these sources. The secondary records
  [advance-execution-parallel-merging](../library/advance/execution/parallel-merging.md)
  and [advance-execution-recovery](../library/advance/execution/recovery.md)
  summarize the same research notes; the new records are the primary
  sources behind them and are linked as related.

## Dispositions

- [Geng and Neubig, CAID, arXiv 2603.21489](https://arxiv.org/abs/2603.21489):
  curated as [geng-2026-caid-asynchronous-swe-agents](../library/geng-2026-caid-asynchronous-swe-agents.md).
  Introduces a matched isolation test (worktrees against a shared workspace)
  and resolves a discrepancy in the earlier notes: the abstract's +25.6 and
  +14.7 are the gains for MiniMax 2.5, while Claude Sonnet 4.5 went from 57.2
  to 63.3 on PaperBench.
- [Xia et al., Passes Alone, Fails Together, arXiv 2609.25396](https://arxiv.org/abs/2609.25396):
  curated as [xia-2026-passes-alone-fails-together](../library/xia-2026-passes-alone-fails-together.md).
  Confirms the notes' figures from the full text; adds the grading
  correction that removed false interference.
- [Muku, NP-Bench, arXiv 2610.07261](https://arxiv.org/abs/2610.07261):
  curated as [muku-2026-np-bench-coordination-planner](../library/muku-2026-np-bench-coordination-planner.md).
  Qualifies the notes, which read the abstract only: scopes were written by
  hand, the live test used one constructed scenario family with 5 to 15
  runs per model, and routing facts did not improve accuracy.
- [Subramanian et al., MergeGym, arXiv 2610.04779](https://arxiv.org/abs/2610.04779):
  curated as [subramanian-2026-mergegym-lineage](../library/subramanian-2026-mergegym-lineage.md).
  Confirms the notes' abstract figures and adds the scope-corpus and
  scheduling-replay results.
- [Young, Effective harnesses for long-running agents, Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents):
  curated as [young-2025-anthropic-long-running-agent-harnesses](../library/young-2025-anthropic-long-running-agent-harnesses.md).
  Practitioner report without measurements.
- [Liu, Agents Cannot Hand Over What They Have Not Yet Understood, arXiv 2611.18642](https://arxiv.org/abs/2611.18642):
  curated as [liu-2026-agents-cannot-hand-over](../library/liu-2026-agents-cannot-hand-over.md).
  Handed over from the intent batch. Introduces the only controlled
  comparison of hand-over forms in this batch.
- [Self-compacting agents, arXiv 2606.23525](https://arxiv.org/abs/2606.23525):
  deferred; handed over from the intent batch, but its subject is when to
  compact a single agent's context, better curated with context management.
  Abstract read only.
- [Governed shared memory, arXiv 2606.24535](https://arxiv.org/abs/2606.24535):
  deferred; handed over from the intent batch. A measurement of one
  production memory service without a baseline; abstract read only.
- [Brun et al., early detection of collaboration conflicts, TSE 2013](https://homes.cs.washington.edu/~mernst/pubs/vc-conflicts-tse2013.pdf):
  deferred; the host was unreachable from this environment. Human
  developers, 2013. The Advance secondary record notes an unclear
  denominator in the earlier summary.
- [Uber, Keeping master green at scale, EuroSys 2019](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L83-L87):
  deferred; the notes read a summary only. Link is to the citation.
- [Temporal, Activity definition](https://docs.temporal.io/activity-definition),
  [Temporal blog on idempotent workflows](https://temporal.io/blog/idempotent-workflows-temporal),
  [Brandur Leach, idempotency keys](https://brandur.org/idempotency-keys)
  and [transactional outbox](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L26-L29):
  deferred; durable-execution mechanisms already summarized in
  [advance-execution-recovery](../library/advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime);
  to curate together as operator documentation.
- [Sagas, via Temporal's summary](https://dev.to/temporalio/paper-summary-sagas):
  deferred; the original 1987 paper was not read.
- [Candea and Fox, Crash-Only Software, HotOS 2003](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L36-L40):
  deferred; a position paper, not agent evidence. Link is to the citation.
- [Kleppmann, How to do distributed locking, 2016](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L42-L46):
  deferred; already summarized in
  [advance-execution-recovery](../library/advance/execution/recovery.md#lease-expiry-alone-cannot-fence-an-old-writer).
  Link is to the citation.
- [OpenHands SDK, conversation persistence](https://docs.openhands.dev/sdk/guides/convo-persistence):
  deferred; operator documentation of one harness.
- [GitHub merge queue documentation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L64-L73),
  [Trunk merge queue](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L75-L76)
  and [Zuul project gating](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L78-L81):
  deferred; mechanism documentation with no outcome data. Links are to the
  citations.
- [Micco, flaky tests at Google, 2016](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L89-L92):
  deferred; a 2016 operator report about human test suites. Link is to the
  citation.
- [Spanner concurrency control](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L96-L99)
  and [Google CRE releases and rollbacks](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/recovery-and-safe-concurrency/01-external-evidence.md#L105-L108):
  deferred; database and release practice, not agent evidence. Links are to
  the citations.
- [DORA, trunk-based development](https://dora.dev/capabilities/trunk-based-development/):
  deferred; human-team practice without reported methods.
- [MCP Agent Mail](https://github.com/Dicklesworthstone/mcp_agent_mail):
  deferred; a tool README with no measurements.
- [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams):
  deferred; vendor documentation of stated behaviour, to curate with
  orchestration mechanisms.
- [Cursor, scaling long-running agents](https://cursor.com/blog/scaling-agents)
  and [Gas Town architecture](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L37):
  left to the landscape batch, which owns them.
  Update: the [landscape batch](2026-12-the-landscape-batch-1.md) curated
  [lin-2026-cursor-scaling-agents](../library/the-landscape/lin-2026-cursor-scaling-agents.md)
  and [gastown-2026-source-reading](../library/the-landscape/gastown-2026-source-reading.md).
- LangGraph durable execution and database optimistic-concurrency papers:
  rejected; the notes report no usable content or did not open them.

## Knowledge changes

- New synthesis:
  [What keeps parallel agent work correct when it is merged?](../syntheses/what-keeps-parallel-agent-work-correct-when-merged.md)
- New question:
  [How often do parallel coding agents produce changes that pass alone but fail together before review, and what information prevents it?](../questions/questions.md#how-often-do-parallel-coding-agents-produce-changes-that-pass-alone-but-fail-together-before-review-and-what-information-prevents-it)
- Corrections to the earlier notes: the CAID headline gains belong to a
  different model than the one the notes compared, and NP-Bench's scopes
  were hand-written. Both are recorded in the dispositions above.
- New relations: MergeGym qualifies NP-Bench's disjoint-scope result; NP-Bench
  supports Xia et al.'s message-recovery result; Liu extends Salle et al. on
  repeated compaction and qualifies Young's progress-file proposal; Young
  supports Charcoal's second-hand account of the same post. The CAID, Passes
  Alone and MergeGym records link the Advance records that summarize them.
- Existing question
  [When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over):
  Liu added to its evidence, as a result on what a carried-over note is
  written from.
- Glossary: no change needed.
- Remaining gaps: no source measures pass-alone, fail-together rates among
  parallel agents before review, or compares resuming software work from a
  transcript, a rewritten progress note and the repository record.
