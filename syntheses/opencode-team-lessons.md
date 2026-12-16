# What OpenCode learned while redesigning its harness

Two themes run through OpenCode's stated reasons for V2: put useful
architecture on the normal path, and give capable models more room to
orchestrate. The shared service and extension API became central to the
product; models gained ways to compose tools and delegate without blocking.
The sources explain those choices, not whether they paid off.

Topics: [The landscape](../TOPICS.md#the-landscape).

## Scope and currency

- Outcome measure: Accepted results and operator effort judge whether the
  redesign paid off. The linked vendor accounts describe design choices and
  mechanisms, not comparative outcomes.

## Put the architecture on the path people already use

- **Make the useful path the default.** V1 already had a client/server
  design, but the team says it mostly served power users. V2 starts a shared
  service so clients and scripts can attach to the same runtime.
  [Source](../library/opencode-2-0-announcement.md#make-the-shared-service-the-default)
- **Design the API from actual workflows.** The old API accumulated as the
  team learned what users needed. The redesign revisited those uses; the
  agent itself became a caller, for example when moving a session to a
  worktree. The team also packaged the same runtime for custom hosts.
  [API](../library/opencode-2-0-announcement.md#rebuild-the-api-around-real-workflows) ·
  [SDK](../library/opencode-2-0-announcement.md#embed-the-same-runtime-behind-different-clients)

## Give the model room to orchestrate

- **Discover tools when needed, then compose calls.** The team judged that
  models could write scripts for related calls. Code Mode avoids presenting
  the full catalog on every request and lets the model work on intermediate
  results in one round trip. Smaller prompts and fewer round trips do not
  establish lower provider costs or better results.
  [Source](../library/opencode-2-0-announcement.md#let-models-compose-tools-without-loading-every-schema)
- **Let independent work overlap.** The team judged that newer models could
  orchestrate work. Background subagents and shell jobs let the primary
  agent continue on other work. That removes a wait in the interface; it
  does not establish that more concurrent jobs improve accepted results.
  [Source](../library/opencode-2-0-announcement.md#let-the-primary-agent-keep-working-during-delegation)

## Make the harness extensible without restarting the work

- **Use your own extension API.** The team says it neglected V1's plugin
  API. Implementing most V2 features as internal plugins made the product
  depend on keeping the API usable.
  [Source](../library/opencode-2-0-announcement.md#make-the-product-depend-on-its-own-extension-api)
- **Register changes instead of editing shared registries in place.** The
  team illustrates how refresh can erase another plugin's restriction and
  how repeated edits can compound. Rebuilding from fresh state and replaying
  changes once, in order, prevents results from depending on how often
  individual plugins have already run. An agent can then create and use a
  tool mid-session. The examples explain the mechanism; they do not
  establish production failure rates or cache savings.
  [Failure examples](../library/opencode-reloaded.md#in-place-changes-can-erase-or-compound-other-plugins-work) ·
  [Replay design](../library/opencode-reloaded.md#rebuild-registries-by-replaying-registered-changes) ·
  [Hot reload](../library/opencode-2-0-announcement.md#reload-tools-while-the-agent-is-still-working)

## Keep compatibility, precedence and scale explicit

- **Separate compatibility from conversion.** Keep supported V1 definitions
  working without a rewrite. Let the agent help convert configuration if
  desired, but port incompatible extensions and API clients deliberately.
  The guide says V2 warns about ignored legacy fields so they are not
  mistaken for active configuration.
  [Compatibility](../library/opencode-v1-migration-guide.md#supported-v1-behavior-should-keep-working-and-a-failure-is-a-compatibility-bug) ·
  [Warnings](../library/opencode-v1-migration-guide.md#accepted-but-ignored-settings-warn-instead-of-looking-active)
- **Separate ordinary permissions from administrator restrictions.** Ordered
  rules make exceptions visible. Settings alone cannot prevent users from
  adding capabilities, so administrative policy sits above them. Policy
  does not sandbox plugin code.
  [Rule order](../library/opencode-v1-migration-guide.md#ordered-permission-rules-make-precedence-and-exceptions-explicit) ·
  [Policy boundary](../library/opencode-v1-migration-guide.md#administered-restrictions-belong-in-policies-because-settings-cannot-stop-users-adding-things)
- **Scale the context reserve with the model.** A percentage buffer can
  reserve a comparable share across models with different context windows.
  The docs explain this choice, not why V1 pruning was dropped.
  [Source](../library/opencode-v1-migration-guide.md#a-compaction-buffer-set-as-a-share-of-the-model-window-fits-models-with-different-window-sizes)

## Evidence limits

The launch announcement, hot-reload explanation and migration guide are
accounts from the same vendor, checked on 2026-12-15. They explain design
intent and some mechanisms, not independent outcomes. The
[v2.5.1 source reading](../library/opencode-v2-5-1-source.md) checks specific
shipped behavior. The [Atlas host case](../experiences/opencode-host-tuning-across-a-major-upgrade.md)
addresses a different question: whether one operator's tuning still applied.
Neither source reveals more of the OpenCode team's reasoning. Revisit if the
team publishes additional design history or comparative results.

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
