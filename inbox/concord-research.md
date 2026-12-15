# Concord research: sources the atlas lacked

- Origin: supplied. An audit of the research behind Concord's August–December
  2026 changes asked, for each, whether an agent reading only this collection
  would have found the knowledge it needed. This note curates the public
  sources and public Concord research reports that filled the gaps. It was not
  a search.
- Concord reports are pinned in the public
  [Sharper-Flow/concord](https://github.com/Sharper-Flow/concord) repository:
  R1–R8 and the worker-assignment proposal at
  [`b495a3b`](https://github.com/Sharper-Flow/concord/tree/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research)
  (later deleted), the others at
  [`e18e7b6`](https://github.com/Sharper-Flow/concord/tree/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research).
- Limits: Concord accepted several reports into its own law. That acceptance
  is Concord's decision, not evidence that a mechanism works. Each record
  marks which cited sources were fetched for it and which remain unverified.

## Dispositions

### Primary sources

- [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog):
  curated, [record](../library/mcp-2026-07-28.md). Supersedes the
  [2025-11-25 record](../library/mcp-tools-2025-11-25.md) for the newer
  revision's tool schemas, ordering and caching.
- [Skill Retrieval Augmentation for Agentic AI](https://aclanthology.org/2026.findings-emnlp.1955/):
  curated from the abstract, [record](../library/su-2026-skill-retrieval-augmentation.md).
  Extends the [Agent Skills specification](../library/agent-skills-specification.md)
  with evidence that retrieving a skill differs from applying it.
- [SQLite write-ahead logging](https://sqlite.org/wal.html): curated,
  [record](../library/sqlite-wal.md). Explains the mechanism behind the
  [post-commit checkpoint case](../experiences/concord-durable-acknowledgement.md).
- [OpenCode v2.5.1 permission source](https://github.com/anomalyco/opencode/tree/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/permission):
  curated as a new section of the existing
  [OpenCode v2.5.1 record](../library/opencode-v2-5-1-source.md#permission-evaluation-uses-the-last-matching-rule-within-an-override-layer).
  Introduces last-match evaluation and the limits of shell deny patterns.
- [Beads](https://github.com/steveyegge/beads): curated,
  [record](../library/beads.md). Introduces a documented agent issue graph;
  product documentation, not an evaluation.
- [Oh My Pi](https://github.com/can1357/oh-my-pi): curated,
  [record](../library/oh-my-pi.md). Introduces documented model-curated memory
  whose cited pipeline describes no human approval step; product
  documentation, not an evaluation.

### Concord research reports

- R1 workflow composition: curated, [record](../library/concord/workflow-composition.md).
- R2 obligation bands: curated, [record](../library/concord/obligation-bands.md).
- R3 impact propagation: curated, [record](../library/concord/impact-propagation.md).
- R4 mechanism hardening: curated, [record](../library/concord/mechanism-hardening.md).
- R5 goal-to-outcome binding: curated, [record](../library/concord/goal-to-outcome-binding.md).
- R6 typed workers and model routing: curated, [record](../library/concord/typed-workers-and-model-routing.md).
- R7 expedited parallel work: curated, [record](../library/concord/expedited-parallel-work.md).
- Architecture documentation model: curated, [record](../library/concord/architecture-docs-model.md).
  Relates to Charcoal's secondhand C4, arc42 and Diátaxis coverage rather
  than duplicating it.
- Instruction effectiveness (with its rules and skills companions): curated,
  [record](../library/concord/instruction-effectiveness.md). The pilot that
  followed is already the [instruction pilot experience](../experiences/concord-instruction-pilot.md).
- OpenCode Code Mode benchmark: curated, [record](../library/concord/code-mode-benchmark.md).
- R8 mid-execution discovery and the worker-assignment proposal: rejected.
  Both survey Concord's own mechanisms and cite no external evidence beyond
  Concord law.
- Store audit, SQLite write-load sample, store package split and legacy
  relation recovery: rejected. They measure Concord's own schema, workload and
  history; the transferable SQLite mechanism is in the WAL record.
- Instruction pilot result, safety events and harness calibration: duplicate
  of the [instruction pilot experience](../experiences/concord-instruction-pilot.md).
- OpenCode 2 upgrade plan: rejected as a version-pinned migration plan; the
  [OpenCode v2.5.1 record](../library/opencode-v2-5-1-source.md) and the
  [host upgrade experience](../experiences/opencode-host-tuning-across-a-major-upgrade.md)
  hold the transferable parts.

## Knowledge changes

Topic reading guides list the primary sources and the Concord reports in
their thematic sections; each Concord entry is labelled "Concord report". No
synthesis, question or glossary entry changed: the new records add mechanisms
and proposals, not results that alter an existing answer.

Remaining public gaps:

- The Skill Retrieval Augmentation record rests on the abstract; the full text
  could not be retrieved.
- Several sources cited by R2, R5 and the architecture report are marked
  unverified in their records, including Cox (2008), whose publisher page
  refused access.
- OpenCode's global-to-agent configuration merge and shell resource
  construction remain untraced.
