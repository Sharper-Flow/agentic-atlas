# Choosing agent capabilities

Status: proposal

## Problem and context

When designing work for an agent, choose which decisions require model judgment
and which behavior belongs in instructions or code. This proposal covers agents,
skills, command-line interface (CLI) tools and Model Context Protocol (MCP)
tools. Here *agent* means a model-directed loop in Anthropic's sense, narrower
than the [glossary term](../concepts/glossary.md#agent). These shapes can be
combined; none automatically justifies the others.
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

## Alternatives

For a bounded task compare a program, one model call, a fixed workflow and an
agent under the same acceptance conditions. Add a skill, CLI or MCP server only
where the actual consumer needs its interface; these are not competing layers
that must all be present.

## Trade-offs and cost per accepted result

An agent may add model calls, latency, failures and review effort; a server or
skill adds maintenance and discovery work. Define acceptance and record all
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
comparable evaluation changes the cost or acceptance trade-off.
