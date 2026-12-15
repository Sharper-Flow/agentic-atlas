# OpenCode 2.0: the lessons the team says shaped the redesign

- Origin: targeted public-source lookup on 2026-12-15, followed by source
  links from Anomaly's notes index and OpenCode's docs. Discovery also
  checked GitHub releases and issues for rationale, including the V2 LSP
  port. The delegate's exact public search queries and result limits were
  not retained. This was not a systematic search.

## Dispositions

- [OpenCode 2.0 announcement](https://anoma.ly/notes/opencode-2-0/): curated as
  [opencode-2-0-announcement](../library/opencode-2-0-announcement.md).
  Introduces the team's stated reasons for the shared service, the API
  rebuild, Code Mode, background work, internal plugins, hot reload and the
  SDK. Supports the v2.5.1 source reading's Code Mode default.
- [OpenCode Reloaded](https://anoma.ly/notes/opencode-reloaded/): curated as
  [opencode-reloaded](../library/opencode-reloaded.md). Introduces the
  register-and-replay design for registries, configuration and MCP reloads.
- [Migrate from V1](https://opencode.ai/docs/migrate-v1/): curated as
  [opencode-v1-migration-guide](../library/opencode-v1-migration-guide.md).
  Introduces stated design reasons and separates them from unexplained changes.
- [V2 documentation](https://opencode.ai/docs/llms.txt) (CLI, tools,
  permissions, policies, plugins, plugin migration, SDK, compaction) and the
  V1 [permissions](https://opencode.ai/v1/docs/permissions/) and
  [CLI](https://opencode.ai/v1/docs/cli/) pages: deferred as standalone
  records. They corroborate specific details in the source notes.
- [V2: port LSP and formatter services](https://github.com/anomalyco/opencode/issues/38528)
  and its duplicate [#50916](https://github.com/anomalyco/opencode/issues/50916):
  deferred. The tracker identifies a missing port, not a lesson or a
  decision to remove language servers permanently.
- GitHub Release lookup for `v2.0.0` returned 404; no release body was used.
- [Cache post linked by OpenCode Reloaded](https://x.com/kitlangton/status/2075749116760457346):
  deferred; not read.

## Knowledge changes

Three source records, listed in six reading guides: The landscape,
Orchestration, Context, State, concurrency and recovery, Cost and models, and
Decision governance.

[What OpenCode learned while redesigning its harness](../syntheses/opencode-team-lessons.md)
connects the sources by design problem. No separate Atlas lesson, question or
glossary change was needed: the batch documents the team's reasoning, not
comparative outcome evidence.

Remaining public gaps: measured outcomes for the announced changes, and stated
reasons for the outside-directory default, todos off by default, the absent
language-server runtime and the retirement of V1 pruning.
