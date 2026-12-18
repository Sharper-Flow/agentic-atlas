# Choosing agent capabilities

Status: proposal

## Problem and context

When designing work for an agent, choose which decisions require model judgment
and which behavior belongs in instructions or code. This proposal covers agents,
skills, command-line interface (CLI) tools and Model Context Protocol (MCP)
tools. Here *agent* means a model-directed loop in Anthropic's sense, narrower
than the [glossary term](../concepts/glossary.md#agent). These shapes can be
combined; none automatically justifies the others. A further section asks
which parts to [ship together or separate](#ship-together-or-separate).
The checks below are proposed probes, not measured results or prevalence claims.

## Mechanism

Start with a fixed sequence or one model call. Add model-directed steps only
when a representative task needs choices that the fixed sequence cannot make
well enough. Anthropic's [2024 guidance](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents)
recommends the simplest sufficient solution; its page warns that much of the
tooling landscape has changed since publication.

Compression can move decisions to the model without anyone choosing to. A
shortened instruction that drops a loop, branch or [handoff](../concepts/glossary.md#handoff) leaves the model to
infer it; Atlas records that mechanism as an interpretation of two cases, not an
established cause
([compressing away control flow](../anti-patterns/compressing-away-control-flow.md#temptation-and-mechanism)).

### When none of them is the right shape

A single model call, a fixed program or plain documentation can often suffice.
Anthropic's [simplest-solution guidance](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents)
supports testing simpler options before adding an agent.

### Compare the shapes

The table proposes the cheapest initial check, not a complete acceptance test.
Behavior can live in more than one place; the entries name its primary home.

| Surface | Agent decides versus code decides | Where behavior lives | Cheapest check |
| --- | --- | --- | --- |
| Agent | Model chooses the next action; the host or selected tool executes it | Instructions, model loop and host | Walk a variable task against a fixed baseline |
| Skill | Agent chooses the next action using the guidance; the agent or its selected tool executes it | Loadable instructions and optional resources | Try a relevant and an irrelevant request |
| CLI tool | Caller chooses the command and arguments; the program executes them | Executable command | Run a valid and invalid invocation |
| MCP tool | Client chooses the tool and arguments; the server executes the operation | Protocol-facing server and underlying operation | Call with valid and invalid input and inspect the result |

### Agent

- **For:** A model-directed loop selects steps and tools in response to the
  task and feedback; this follows Anthropic's
  [distinction](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents).
- **Reach for it:** Propose an agent when step count or next action varies with
  findings, a fixed path cannot meet the acceptance criteria, and the model's
  decisions can be trusted within [enforced](../concepts/glossary.md#enforcement) boundaries.
- **Choose another shape:** Use a fixed program, workflow or single model call
  when that simpler baseline meets the same criteria.
- **Shape:** Give the agent a goal, observable feedback, stopping limits and
  [escalation](../concepts/glossary.md#escalation) conditions; put permission enforcement at the actual effect
  boundary. Anthropic discusses [feedback and stopping](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents);
  the OpenAI Python SDK documents [limits of parallel input checks](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
  and [per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation).
  Before adopting a framework, weigh Anthropic's
  [abstraction caution](../library/anthropic-building-effective-agents.md#anthropic-cautions-that-framework-abstraction-can-hide-prompts-and-invite-complexity).
- **Working:** Compare accepted outcomes, failures, human effort and total cost
  against the fixed baseline on varied tasks; verify boundary enforcement.
- **Way it goes wrong:** A rejected request still causes a write. Probe the
  [guardrail boundary](agent-pitfalls.md#agent-a-rejected-request-still-caused-a-tool-call).

### Skill

- **For:** A skill packages reusable guidance that a client can load for a
  relevant task. The Agent Skills specification describes
  [metadata before body instructions](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions);
  client behavior may differ.
- **Reach for it:** Propose a skill when a repeatable method requires context or
  judgment but should not occupy every task's instructions.
- **Choose another shape:** Use ordinary documentation for human reference, code
  for deterministic enforcement, or an agent when the missing capability is
  model-directed execution rather than reusable guidance. [Charcoal](../concepts/glossary.md#charcoal)'s
  [tool-surface analysis](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks)
  argues that the engine must enforce its rules in every route, because skills
  alone cannot.
- **Shape:** Name the job and activation conditions in the description, then
  put the method and limits in the body. Keep the loops, branches, handoffs
  and failure responses the method needs explicit: [Advance](../concepts/glossary.md#goost-advance-and-concord)'s project-authored
  accounts report early stops in task continuation and failed research
  delegation after instructions were consolidated or compressed
  ([preserve executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation)).
  Do not treat experimental
  [`allowed-tools`](../library/agent-skills-specification.md#skill-allowed-tools-support-is-experimental)
  as a universal permission boundary.
- **Working:** In the target client, try relevant and near-miss requests, observe
  loading and the resulting work, and check actual permissions separately.
  When refining a skill, run comparable tasks before and after the change and
  check the resulting actions, not just the presence of words
  ([applying the lesson](../lessons/preserve-executable-instructions.md#applying-the-lesson)).
- **Way it goes wrong:** Guidance is never loaded, or compression removes the
  steps that made it executable; use the
  [discovery probe](agent-pitfalls.md#skill-the-relevant-instruction-is-never-loaded)
  for loading, and a before-and-after comparison for compression.

### CLI tool

- **For:** A [CLI tool](../concepts/glossary.md#cli-tool) gives a caller an executable interface to an operation
  through arguments, output and status.
- **Reach for it:** Propose a command when people, scripts or agents need the
  same bounded operation in a shell-accessible environment.
- **Choose another shape:** Use a skill for judgment guidance, or an MCP tool
  when a supported client needs protocol discovery and structured calls rather
  than shell access. A library function may suffice inside one program.
- **Shape:** The [CLI guidelines](../library/cli-interface-guidelines.md#cli-guidelines-recommend-a-parser-and-separated-output-streams)
  recommend a parser, data on stdout and messages on stderr. Their
  [noninteractive guidance](../library/cli-interface-guidelines.md#cli-guidelines-recommend-noninteractive-input-behavior)
  covers TTY prompts and missing input. Their [exit-code recommendation](../library/cli-interface-guidelines.md#cli-guidelines-recommend-success-and-failure-exit-codes)
  is general; document each command's actual statuses.
  [GNU grep](../library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception)
  shows why nonzero does not always mean an error. The CLI guidelines address
  human users and scripts; when a model forms the invocation, also apply
  Anthropic's [tool-interface guidance](../library/anthropic-building-effective-agents.md#anthropic-recommends-understandable-tool-interfaces).
  If the command changes state, document its effect and safe re-run as for an
  [MCP write](#mcp-tool).
- **Working:** Exercise valid input, invalid input and noninteractive use;
  inspect streams and distinguish each documented outcome.
- **Way it goes wrong:** A caller treats every nonzero status as failure; use the
  [exit-status probe](agent-pitfalls.md#cli-a-nonzero-exit-is-treated-as-a-failed-operation).

### MCP tool

- **For:** An MCP server exposes operations to compatible clients as tools;
  the client chooses calls and the server executes them.
- **Reach for it:** Propose an MCP server when multiple compatible clients need
  discoverable, structured access to a shared operation or service.
- **Choose another shape:** Use a CLI or library when the actual caller already
  has suitable local access and a protocol server adds no needed capability;
  use a skill when only instructions are missing. In Charcoal's
  [design analysis](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks)
  of typed MCP, a command line and a hybrid over one engine, a CLI avoids
  loading MCP definitions but needs argument checks and shell access, and a
  hybrid adds another surface to maintain.
- **Shape:** Describe input, output, effects and boundaries clearly, and choose
  arguments that are hard to misuse; Anthropic recommends this for
  [agent tool interfaces](../library/anthropic-building-effective-agents.md#anthropic-recommends-understandable-tool-interfaces).
  Keep the exposed surface small: reviewer-reported studies
  [report worse tool selection as the number of functions grew](../library/charcoal/10-agent-tooling.md#tool-selection-and-valid-output-are-different-failure-points),
  especially for smaller models, without establishing a tool-count ceiling.
  Charcoal
  [proposes](../library/charcoal/10-agent-tooling.md#expose-a-small-task-shaped-surface)
  deferring rarely used definitions, separating reads from writes and treating
  MCP annotations as untrusted hints. How many definitions reach the model
  depends on [host configuration](../library/charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads).
  For MCP 2025-11-25, distinguish [protocol and execution errors](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
  and apply its [output-schema contract](../library/mcp-tools-2025-11-25.md#mcp-clients-should-validate-structured-results-against-an-output-schema).
  Document reconciliation and idempotency for writes instead of assuming an
  error means no [effect](../concepts/glossary.md#effect).
- **Working:** Call through the target client with valid and invalid inputs;
  check structured output, both error channels and uncertain write recovery.
- **Way it goes wrong:** A caller retries an uncertain write blindly; use the
  [recovery probe](agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry).

### Worked example: repair a failing repository check

This hypothetical proposal assumes a repository link checker exists and reports
broken links, and that repair is limited to assigned files and requires a
passing check and human review. These are premises, not observed results.

1. **Report only:** Run the existing checker and report its result; no new
   agent or wrapper is needed. If repair is required, reporting alone cannot
   satisfy acceptance.
2. **Authoritative repair:** If a supplied, authoritative rename map identifies
   exactly one valid target for a broken link, a reusable CLI fix can apply
   that mapping deterministically and rerun the checker. Refuse missing,
   conflicting or invalid mappings. A unique basename is not evidence of
   intended identity: do not guess a repair from it. If reliable mappings are
   unavailable, this automatic path no longer applies.
3. **Recurring judgment:** If diagnosis repeatedly needs contextual judgment,
   a loadable skill can guide that method; it is not a permission boundary.
   One-off work or an entirely deterministic method does not warrant a skill.
   The [skill specification](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
   describes loading guidance, not client selection or enforcement; the
   [instruction lesson](../lessons/preserve-executable-instructions.md#observations-and-explanation)
   cautions against losing needed branches when compressing guidance.
4. **Ambiguous repair:** If what you learn determines where to look next,
   consider a model-directed loop. Require useful feedback, limits on edits and
   attempts, and a way to escalate. Anthropic's
   [feedback and stopping guidance](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents)
   supports feedback and stopping limits, not the success of this case.
   A passing link check alone cannot establish intended identity. Without
   evidence identifying the target, leave the link unresolved for a human.
   If a fixed path meets the same acceptance standard, prefer it.
5. **Access:** Add an MCP adapter only when real protocol clients need shared
   access to the operation and lack a suitable path. Both CLI and adapter
   should call one operation with one enforcement boundary; a skill grants no
   permissions. Charcoal's [transport analysis](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks)
   argues for engine-level enforcement and notes the cost of another surface,
   but does not measure this case. Remove an unused adapter when all consumers
   have a suitable path; a new protocol-only consumer could reverse that choice.

These branches are reasoning, not evidence that a proposed tool will work.
Use the [reasoned design case guide](../docs/evidence.md#reasoned-design-cases)
for material uncertainty and verify any implementation, including effects,
the named check and review. Compare accepted outcomes and costs where a
consequential choice depends on them.

### Contrasting case: routine documentation validation

Assume a fixed release checklist already runs the needed documentation checker,
reports failures and requires review. If those steps meet acceptance, neither a
new agent nor a wrapper adds a needed capability. If failures instead require
variable investigation with useful feedback and bounded actions, consider an
agent; if multiple callers need a shared operation the checker does not expose,
consider an interface. These are conditional design judgments, not measured
results. Anthropic's [simplest-solution guidance](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents)
is vendor advice, not proof that this checklist is sufficient.

### Worked decision: deterministic code or model judgment

**Synthetic scenario, not evidence:** A service must validate incoming dates
against a published format and classify free-text incident descriptions for
human triage. A fixed parser can reject invalid dates against an explicit
contract; a model could interpret them but might silently accept an invalid
date. Choose code for the date boundary and test valid dates, invalid dates and
ambiguous inputs. Do not let a model override a rejection. Revisit the date
boundary only if the published format itself admits interpretation.

For incident classification, compare a fixed keyword baseline with model
judgment against the same labeled, independently reviewed cases. Choose the
simpler baseline if it meets the required coverage and error costs; otherwise
consider a model with abstention and human review. A misleading confident label
or a missed urgent case is a failure, not evidence that judgment is working.
If you chose the model, switch to rules when a stable, tested rule set meets
the same standard or model errors exceed the agreed risk. If you chose rules,
revisit model judgment when new ambiguous descriptions break them. Check
held-out cases, error categories and actual routing effects, not just output format.
The [feedback comparison](../syntheses/feedback-and-acceptance.md#best-supported-answer)
explains why a passing check need not establish the requirement.

### Worked decision: does a tool or skill earn its complexity?

**Synthetic scenario, not evidence:** A team repeats incident triage. A
repository checklist already describes how to classify each report; a local
function already records the decision. Compare that baseline with a skill that packages
the judgment method, and a tool that exposes the existing recording function
to a client that cannot call it directly. These solve different problems.

Add the skill only if representative relevant requests fail to find or apply
the checklist and the loaded method improves accepted triage enough to cover
maintenance. Add the tool only if a real client needs the operation and the
existing route cannot serve it. A near-miss request loading the skill, an
unused tool, or a new route bypassing the recording function's permissions
counts against the addition. Reverse either choice if the need disappears or a
simpler route meets the same criteria; reconsider if a new client or recurring
judgment need appears.

Check relevant and near-miss skill activation, accepted results and human
effort; for the tool, exercise valid and invalid calls and verify permissions at
the effect boundary. Compare maintenance and all attempt costs against the
baseline using the [cost guide](cost-per-accepted-result.md#worked-decision-compare-two-repair-workflows).
Charcoal's [transport analysis](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks)
is a design analysis, not a measurement of this hypothetical case.

### Worked decision: which customization surface earns its cost

**Synthetic scenario, not evidence:** A team wants agents to leave generated
files alone. Choose by what must happen, not by how many features an option
offers. These are alternatives as needs change, not a sequence to build.

1. **Defaults.** If the host already refuses overwrites on every relevant path,
   keep the defaults. There is no plugin to maintain, but the team still needs
   to test the behavior after upgrades.
2. **Instructions or settings.** If avoiding edits is a preference, an
   instruction can explain when to run the generator instead. A model can
   ignore that advice. For a required refusal, rely on a setting only if the
   host enforces it on every write route, including the shell. Test it after
   upgrades: even
   [accepted settings can become inactive](../library/opencode-v1-migration-guide.md#accepted-but-ignored-settings-warn-instead-of-looking-active).
3. **Extension or external tool.** When no setting expresses the rule, a plugin
   with a blocking pre-write hook can reject an edit before the editor writes.
   When several clients need the same rule, have their hooks call a shared
   checker rather than duplicating the logic. The checker only covers clients
   that call it. Test each integration: [OpenCode V1 plugins do not run in
   V2](../library/opencode-2-0-announcement.md#make-the-product-depend-on-its-own-extension-api).
   Using the same plugin API internally is a maintenance strategy, not proof
   of compatibility.
4. **Embedding.** If an application must control when an editing session starts
   and which tools it receives, a software development kit (SDK) exposing those
   choices lets it [reuse the runtime](../library/opencode-2-0-announcement.md#embed-the-same-runtime-behind-different-clients)
   rather than modify internals. The team owns the integration across upgrades.
   Return to a ready-made host if it meets those lifecycle needs; sharing a file
   check alone does not justify embedding.
5. **Fork, not install patch.** Consider a fork only when a required change
   cannot be made through supported interfaces or outside the runtime.
   A fork tracks the change; an update can erase edits to the installed copy.
   The team must select upstream fixes and retest. One
   [fork ported selected changes](../library/oh-my-pi.md#omp-merged-early-pi-history-and-later-ported-selected-changes);
   that history does not measure the cost. Reconsider when upstream adds the
   missing control or the need no longer justifies maintenance.

**Preventing a write differs from blocking a merge.** A shell command can bypass
a setting or hook that controls only the editor. If
agents must never overwrite local files, deny writes where all their routes
meet, for example through filesystem permissions the agent cannot change. If
only the merged result must match the generator, require regeneration and a
clean diff before merge instead. This allows local edits.

**Testing upgrades.** Record host and plugin versions separately. On disposable
copies, compare the working and candidate versions. Try an allowed source edit
and a forbidden generated-file edit via the editor and shell. Inspect the actual
files, not just a refusal message. [One updater checks the installed version
and upgrades plugins separately](../library/oh-my-pi.md#omps-updater-verifies-installed-version-not-behavior-and-routes-plugin-upgrades-separately).
Check for [removed settings and changed defaults](../library/oh-my-pi.md#omp-retired-a-setting-when-its-behavior-became-the-default)
before switching. These are proposed checks, not measured results.

### Ship together or separate

For an agent stack, decide which parts to build, test and release together
and which need to run or be trusted apart. Here, *vertical integration* means
testing parts against each other and shipping them in one release. As an
example of joint shipping, omp's README describes
[shipping its tools, language server, debugger and edit tools together](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release).
A *seam* is a boundary where parts are released, run or trusted separately and
meet through a contract: a separate process, service, protocol server,
package, agent or credential holder. Integration and modularity are different
choices. A stack shipped as one release can still keep firm internal
boundaries, as Fowler notes a monolith can
[with discipline](../library/integration-seams/fowler-2015-microservice-trade-offs.md#fowler-weighs-three-benefits-of-separate-services-against-three-costs).
A single release can also contain parts that run or are trusted separately.

Proposed rule: put a seam where one side must change, run, be trusted or keep
its own context independently, or where independent clients need the same
operation. The contract must be clear and checkable. Keep parts in one
release where they are tuned against each other or nearly every change
crosses the boundary, unless the seam requires independent releases. This
rule is an inference, not a measured result.

| Keep together when | Separate when |
| --- | --- |
| The parts are tuned against each other, such as a model and its trained tool format | One side needs a separate runtime or trust boundary, for example to contain failures or protect credentials |
| Nearly every change touches both sides, so they would usually release together anyway | Each side has its own owner or release cadence |
| Decisions on both sides need the same context | Work splits into independent parts that need little shared context |
| A model would have to copy identifiers or results across the boundary | Many independent clients call one operation through a stable contract |

Apply each column to the kind of separation at stake. Runtime isolation
alone does not call for a separate release.

#### Keep coupled parts together

- **A model and its tool formats.** OpenAI says its Codex model
  [performs best with the tools it was trained on](../library/the-landscape/openai-2026-codex-prompting-guide.md#openai-says-the-model-performs-best-with-the-tools-it-was-trained-on),
  and Anthropic builds the
  [bash tool's schema into the model](../library/the-landscape/anthropic-bash-tool.md#claudes-bash-tool-schema-is-built-into-the-model).
  Both are vendor statements without measured comparisons. Two edit-format
  benchmarks report large effects from the format alone, and each favored a
  different format under its own tasks and models: Bölük reports that his
  hashline format
  [beat patch for 14 of 16 models on mutation-reversal tasks](../library/boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks),
  and the weakest models gained most, while Foxabbott found
  [no consistent gain](../library/the-landscape/foxabbott-2026-ast-edits.md#hashline-variants-gave-no-consistent-improvement-over-their-plain-formats)
  and [a different best format per model](../library/the-landscape/foxabbott-2026-ast-edits.md#the-best-edit-format-differed-by-model).
  Together they argue for testing each edit tool with each supported model
  inside the release, not for any one format.
- **A harness and its settings or extensions.** In one OpenCode host,
  settings chosen for one harness version
  [silently stopped mattering after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md#observations-and-explanation),
  and four of nine packages written for Pi
  [failed to load in its fork omp](../library/advance/harness/package-audit.md#loading-an-extension-did-not-demonstrate-its-task-value).
  If you version settings or extensions separately, check them against each
  harness version you intend to support.
- **Decisions that share context.** Anthropic judges
  [most coding tasks a poor fit for multiple agents](../library/orchestration/anthropic-2025-multi-agent-research-system.md#the-authors-judge-most-coding-tasks-a-poor-fit-for-multiple-agents),
  and in a study Charcoal summarizes, the best automated method
  [named the decisive failing step in multi-agent logs only 14.2% of the time](../library/charcoal/18-multi-agent-failures.md#finding-the-decisive-step-was-harder-than-finding-the-agent).
  Cognition argued that
  [parallel subagents make conflicting implicit decisions](../library/orchestration/cognition-2025-dont-build-multi-agents.md#cognition-argued-that-parallel-subagents-make-conflicting-implicit-decisions-and-recommended-a-single-threaded-agent)
  and later
  [reported multi-agent setups working when writes stay single-threaded](../library/orchestration/cognition-2026-multi-agents-working.md#cognition-now-reports-multi-agent-setups-working-when-writes-stay-single-threaded);
  both are vendor positions without measurements.
  None of eleven studied harnesses
  [imported an agent framework](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md#no-studied-harness-imports-an-agent-framework-or-retrieves-code-by-embeddings);
  each owns its loop, which is an observation, not evidence that owning it
  works better.
- **Identity and enforcement.** When a model carried identifiers across a
  boundary,
  [copied IDs lost characters and results were rejected](../lessons/transport-evidence-identity.md#observations-and-explanation);
  the lesson binds identity in the layer that owns it. Charcoal argues the
  engine behind every route must
  [enforce its rules](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks),
  because skills alone cannot, and that a hybrid adds a route rather than
  closing one.

#### Separate what must be trusted, released or run apart

- **Credentials and containment.** Anthropic describes keeping
  [git credentials outside the Claude Code web sandbox](../library/security-and-trust/anthropic-2025-claude-code-sandboxing.md#credentials-stay-outside-the-sandbox-behind-a-checking-proxy);
  the proxy checks Git requests before attaching the token.
  The seam must sit where the agent cannot route around it: Anthropic's
  documentation says the local
  [Bash sandbox is not a security boundary](../library/security-and-trust/claude-code-sandboxing-docs.md#bash-sandboxing-is-documented-as-not-a-security-boundary)
  and points to a container or virtual machine, and a source reading found
  [tool hooks do not isolate processes](../library/advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation).
  Security seams can introduce costs. On benign tasks, the full CaMeL design,
  not just its separated planner,
  [lowered scores from 3.1 points for o4-mini to 32.0 points for Gemini 2.5 Pro](../library/security-and-trust/debenedetti-2025-camel.md#overall-utility-cost-under-camel-ranged-from-3-to-32-points-by-model)
  and, in a separate comparison with Claude 3.5 Sonnet under attack,
  [used about 2.8 times the tokens of native tool calling](../library/security-and-trust/debenedetti-2025-camel.md#camel-used-about-28-times-the-tokens-of-native-tool-calling).
- **Independent, breadth-first work.** Anthropic reports that subagents with
  their own context windows
  [helped breadth-first research](../library/orchestration/anthropic-2025-multi-agent-research-system.md#research-gains-and-typical-token-costs-for-multi-agent-systems)
  on an unpublished internal eval. The comparison also changed the model mix
  and token budget, so the gain is not attributable to separation alone.
  Anthropic separately reports that multi-agent systems typically use about
  fifteen times as many tokens as chat.
- **One operation, many clients.** An [MCP server](#mcp-tool) or CLI earns
  its place when several real clients need the same operation; both should
  call one engine with one enforcement point.
- **Independent owners or release cadence.** Fowler names strong
  boundaries, independent deployment and technology choice as the benefits
  of separate services, and warns that the boundary benefit
  [becomes a handicap if the boundaries are wrong](../library/integration-seams/fowler-2015-microservice-trade-offs.md#fowler-weighs-three-benefits-of-separate-services-against-three-costs).

#### What a seam costs

- **Coordinated release.** Services that must release together
  [cannot deploy independently](../library/integration-seams/fowler-2015-microservice-trade-offs.md#services-that-must-release-together-lose-the-main-benefit).
  Segment merged more than 140 per-destination services because
  [operating overhead grew with each one added](../library/integration-seams/noonan-2018-goodbye-microservices.md#per-destination-services-raised-operating-cost-with-each-one-added).
- **Cost per crossing.** Prime Video's per-second orchestration and hand-offs
  made one service so costly that
  [moving it into one process cut infrastructure cost by over 90%](../library/integration-seams/kolny-2023-prime-video-monitoring.md#consolidating-the-distributed-pipeline-cut-its-infrastructure-cost-by-over-90).
  In an agent system the crossing is often paid in context: subagents'
  tokens, a security layer's tokens, or tool definitions. One 23-tool
  server's definitions
  [measured 11,670 serialized characters](../library/charcoal/charcoal-tool-surface.md#the-server-returned-11670-serialized-characters),
  and [host configuration decides](../library/charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads)
  whether all of them reach the model. Anthropic proposes
  [calling tools by writing code](../library/orchestration/anthropic-2025-code-execution-with-mcp.md#anthropic-proposes-that-agents-call-tools-by-writing-code-so-intermediate-data-stays-out-of-the-models-context)
  so that intermediate data stays out of the model's context; its
  150,000-to-2,000-token example is an illustration, not a measurement.
- **Integration is not free either.** On one model, the minimal Pi
  [passed more tasks at lower cost than its integrated fork omp](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork),
  under unequal settings. A larger integrated surface is a cost to measure,
  not a benefit to assume.

#### Test a proposed seam

1. Must either side change, run, be trusted or keep its own context
   independently, or do independent clients need the same operation? If not,
   use a firm internal boundary. If so, name the kind of separation needed.
2. Can the contract be stated and checked on its own, for example by a
   schema or a contract test? If the real contract is whatever the model was
   trained on, ship and test the tool with that model.
3. What crosses on each use, and what does each crossing cost in tokens,
   latency or identifiers a model must copy?
4. If the operation enforces rules, do all routes use the same enforcement
   point, with no way for the agent to bypass it?
5. When something fails, can you tell which side failed?

Separate only what the first test identifies when the remaining tests show
that the seam is workable and worth its cost. Remove the separation when the
need it serves goes away. Fowler's advice to start with one application is
[disputed](../library/integration-seams/fowler-2015-microservice-trade-offs.md#scope-and-currency),
so treat the starting point as a judgment and record why.

## Evidence and counterevidence

Anthropic's [agent choice](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents)
and [tool-interface guidance](../library/anthropic-building-effective-agents.md#anthropic-recommends-understandable-tool-interfaces)
are vendor recommendations first published in 2024, not controlled
comparisons. The
[CLI guidance](../library/cli-interface-guidelines.md#cli-guidelines-recommend-a-parser-and-separated-output-streams)
is practitioner advice. The skill, MCP, SDK and GNU grep records linked above
describe particular contracts, not observed universal behavior. The
[instruction-compression lesson](../lessons/preserve-executable-instructions.md#evidence-and-confidence)
rests on project-authored snapshots and reports, not independent replication.
Among linked
sources, the closest comparison of shapes is Charcoal's
[design analysis](../library/charcoal/charcoal-tool-surface.md#changing-transport-moves-costs-and-checks)
of typed MCP, a command line and a hybrid over one engine. It is not a
measured comparison of acceptance rates and mentions skills only as unable to
enforce rules alone. The reach-for-it criteria for skills, CLI tools and MCP
servers, and the CLI choose-another-shape criteria, are this proposal's
reasoning; the skill and MCP choose-another-shape criteria add Charcoal's
analysis to that reasoning.
Comparative counterevidence and independent reproduction for this proposal
are unknown.

For [shipping together or separately](#ship-together-or-separate), the
model-and-tool evidence is vendor statements plus two small practitioner
benchmarks by authors with product interests; the hashline gain
[did not transfer](../library/the-landscape/foxabbott-2026-ast-edits.md#hashline-variants-gave-no-consistent-improvement-over-their-plain-formats)
to the second benchmark's different tasks, models and implementations.
The service evidence is practitioner advice and two single-team case reports
without controls. The one whole-harness comparison of an integrated fork and
its minimal parent
[favored the minimal parent](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork)
under unequal settings. No source measures the same agent system with and
without a given seam, so the seam tests are reasoning, not findings.

## Alternatives

For a bounded task compare a program, one model call, a fixed workflow and an
agent under the same acceptance conditions. Add a skill, CLI or MCP server only
where the actual consumer needs its interface; these are not competing layers
that must all be present.

## Trade-offs and cost per accepted result

An agent may add model calls, latency, failures and review effort; a server or
skill adds maintenance and discovery work. A seam adds a contract to
maintain and a cost on every crossing; one release couples the release of
everything in it and can grow a surface every task pays for. Define acceptance and record all
attempts, failures, human effort and total cost, then divide by accepted results
only when at least one is accepted. This proposal has no measured attempts,
acceptance or cost per accepted result.

## Failure modes and boundaries

The [agent](#agent), [skill](#skill), [CLI](#cli-tool) and [MCP](#mcp-tool)
sections propose probes for specific failures, not a safety guarantee. A passing
probe does not establish behavior in another client, version or environment.
Permissions and side effects need [independent verification](../concepts/glossary.md#independent-verification) at their actual
boundary.

## Revisit triggers

Revisit when a linked contract, client, tool or model changes, or when a
comparable evaluation changes the cost or acceptance trade-off. For the
seam tests, revisit when a vendor publishes a measured comparison of trained
and untrained tool formats, when a study runs one agent system with and
without a seam under the same acceptance criteria, or when multi-agent
coding reports contradict Anthropic's poor-fit judgment.
