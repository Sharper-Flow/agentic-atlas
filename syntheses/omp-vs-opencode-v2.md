# What changes for users between omp and OpenCode V2?

## Best-supported answer

omp [bundles a language server and debugger](#tools-and-edits). OpenCode V2
lets a model script calls to eligible tools through Code Mode while keeping
others directly callable. In both, [blocking a tool call](#permissions-are-not-isolation)
is different from isolating the process it starts.

In [Atlas's local test](../examples/first-request/README.md#method-and-results),
OpenCode advertised 12 tools to omp's 11, yet its system message and tool
definitions were smaller: 4,328 versus 8,815 `o200k_base` proxy tokens.
That compares the first main request, not all startup traffic.
It does not tell us which harness produces accepted changes more cheaply.

## Scope and currency

**Outcome measure:** independently accepted changes and total cost per accepted
change on comparable tasks. None of the linked studies measures that outcome.
[Request size and benchmark passes](#size-cost-and-outcomes) are proxies;
the design sources describe capabilities.

Checked 2026-12-16 UTC. Atlas tested OpenCode 2.5.1 and omp 19.4.11.
Charcoal tested hooks in OpenCode 2.4.1. Other sources cover omp 19.5.1,
19.6.1 and an earlier documentation commit whose release is unknown.
Composio did not report harness versions in the text reviewed. Revisit
after a harness release changes tool placement, editing, compaction, delegation
or enforcement; also revisit after a model, provider pricing or matched outcome
study changes the trade-offs. Topics: [the landscape](../TOPICS.md#the-landscape)
and [cost and models](../TOPICS.md#cost-and-models).

## Sources and dependencies

The omp README, the hashline benchmark and the Snapcompact experiment all come
from omp's maintainer, who has a product interest in each result. The four
Advance reports share authors; the restricted-tool baseline repeats the
first-request report's omp default, so that figure counts once. Charcoal's hook
run and Advance's source survey are separate works with different methods and
OpenCode versions; neither reproduces the other. The Atlas synthetic probe
uses a matched greeting and stub, but does not reproduce either Advance method.

## Tools and edits

The [omp 19.6.1 README](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release)
describes built-in search, editing, language-server and debugging capabilities,
with some tools disabled by default. Those are vendor descriptions and counts,
not an evaluation. OpenCode 2.5.1's
[source](../library/opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode)
places tools in Code Mode according to registration and per-request selection,
not simply whether they are MCP or built-in. Code Mode is
[available unless permissions deny `execute`](../library/opencode-v2-5-1-source.md#code-mode-is-on-unless-permissions-deny-execute).
The team argues that models can
[compose calls without loading every schema](../library/opencode-2-0-announcement.md#let-models-compose-tools-without-loading-every-schema),
but reports no measurement; discovery and scripted execution remain work, and
lower total cost is not established.

In Atlas's [captured definitions](../examples/first-request/README.md#method-and-results),
omp 19.4.11 advertised Hashline and OpenCode 2.5.1 advertised exact text
replacement. The stub executed no edit, so this does not compare edit behavior.
Hashline uses content-hash anchors; omp's later
[19.6.1 settings instead name `sloppy` as the default](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release),
another anchor-based mode. Do not assume the earlier benchmark measures that
later default. The maintainer reports
[hashline beat patch for 14 of 16 models](../library/boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks)
on mechanical single-file fixes. In a different author's
[29 Python tasks](../library/the-landscape/foxabbott-2026-ast-edits.md#hashline-variants-gave-no-consistent-improvement-over-their-plain-formats),
reimplemented hashline variants showed no consistent gain; models and tasks
differ, so this challenges generalization rather than reproducing the test.
Both authors promote their own formats, and independent reproduction is unknown.
OpenCode 2.5.1 [reports the post-formatter diff](../library/opencode-v2-5-1-source.md#file-edits-report-the-diff-after-formatting-and-the-lsp-runtime-is-absent)
when a formatter is configured; its source has no LSP runtime. Check the actual
edit mode, model and formatter before relying on either workflow.

## Compaction and delegation

OpenCode 2.5.1 [drops the legacy `prune` setting](../library/opencode-v2-5-1-source.md#compaction-has-no-prune-setting);
its retention paths were not fully audited. omp 19.6.1
[lists provider remote compaction first and Snapcompact, which carries text as images, second](../library/boluk-2026-snapcompact.md#scope-and-currency).
The maintainer's [extractive question-answering experiment](../library/boluk-2026-snapcompact.md#summary-based-compaction-scored-far-below-a-text-bitmap-for-three-of-four-models-in-an-extractive-qa-test)
reports answer F1 that varied by carrier and model. Remote compaction was tested
only on GPT-5.5, where it scored near the text ceiling; model-written summaries
scored far lower on the other three models. It is not a coding or
constraint-compliance test; independent reproduction is unknown. Image input
savings can be offset by
[decoding output](../library/boluk-2026-snapcompact.md#image-carriers-cut-input-tokens-while-decoding-output-rose-for-some-models).
Users should test what survives a long task, not treat compaction as lossless;
[constraint loss after compaction](do-constraints-survive-compaction-and-handoff.md)
is compared separately.

OpenCode's V2 announcement describes [asynchronous subagents](../library/opencode-2-0-announcement.md#let-the-primary-agent-keep-working-during-delegation),
letting the parent continue before results arrive. omp's
[earlier pinned templates](../library/oh-my-pi.md#subagent-templates-combine-role-supplied-context-and-assignment)
combine role, optional context and plan with the assignment; whether the whole
parent conversation is passed was not established. These sources do not give a
matched comparison of execution, inherited context or coordination cost. A
user must supply the child's necessary constraints and check its result.

## Permissions are not isolation

OpenCode 2.5.1 [evaluates the last matching permission rule](../library/opencode-v2-5-1-source.md#permission-evaluation-uses-the-last-matching-rule-within-an-override-layer)
within an override layer; shell resource construction and all configuration
merges were not fully traced. Charcoal's separate
[OpenCode 2.4.1 mock test](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn)
observed a hook stop direct write, edit and shell calls while each CLI turn
still exited zero. Advance's [omp 19.5.1 documentation inventory](../library/advance/harness/hooks.md#tool-call-and-stop-hooks-have-different-coverage)
describes tool-call blocking, but excludes eval host-bridge calls and gives
different coverage to stop hooks. It is not a runtime test. The
[omp 19.6.1 README](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release)
says opening a repository loads its extensions, hooks, tools and MCP
configuration by design; `--no-extensions` and `--trusted-extension` narrow
that without changing the repository-trust model. A denied tool call is also
not a failed turn: see [did the tool run?](did-the-tool-run.md#a-veto-stopped-tested-calls-not-the-turn).
[Neither tool hook sees what an already launched shell does](../library/advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation):
protecting an edit call alone does not protect against a shell redirect. Use an
independently verified OS boundary when the threat model requires isolation;
the survey did not audit every deployment or OpenCode workspace driver.

## Size, cost and outcomes

Atlas's [2026-12-16 matched probe](../examples/first-request/README.md#method-and-results)
used two fresh sessions per harness, the same local stub and greeting, blank
projects and default tools. OpenCode sent two POSTs. Atlas counted the second,
which matched the probe's criteria, and did not identify the first.
Within each harness, both trials gave
identical messages and tools. The table sums separately encoded system text
and compact tool JSON, excluding user messages and other request fields:

| Measure | OpenCode 2.5.1 | omp 19.4.11 |
| --- | ---: | ---: |
| Advertised tool definitions | 12 | 11 |
| System text, proxy tokens | 1,507 | 3,414 |
| Tool definitions, proxy tokens | 2,821 | 5,401 |
| System + tools, proxy tokens | 4,328 | 8,815 |

The gap in system text plus tool definitions was 4,487 proxy tokens:
2,580 from tool definitions and 1,907 from system text.
The `tiktoken` 0.14.0 `o200k_base` counts are a common proxy, not
provider usage or billing. The stub requested no tool calls; two matching
captures do not establish results across projects, models or configurations.
Independent reproduction is unknown.

Advance's [OpenCode 2.5.1 stub capture](../library/advance/harness/first-requests.md#four-single-stub-captures-measured-main-request-characters)
and [omp 19.4.11 library construction](../library/advance/harness/first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture)
used different methods and cannot rank live requests. Advance captured five
OpenCode tools; Atlas captured 12. The probe does not isolate why those surfaces
differ. Restricting omp tools
[reduced constructed characters](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters),
not measured provider tokens or accepted outcomes; its default figure repeats
the first-request report by the same authors, so it is not an independent
reproduction. [Static template sizes](../library/advance/harness/comparison.md#static-source-reading-did-not-measure-a-live-request)
omit tool schemas, context files and memory, and a [local memory summary](../library/oh-my-pi.md#local-memory-is-model-curated-and-injected-per-project)
can add context when enabled.

Composio reports [17 of 30 tasks for omp and 14 for OpenCode](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork)
on one model, with harness versions and attempts unknown; its Pi comparison
also used unequal reasoning and routing. That whole-harness benchmark cannot
attribute a component effect or establish current engineering outcomes.
Characters are not billed tokens; first requests omit later calls, retries,
human review and acceptance. Smaller initial context may still cost more per
accepted change.

The registered [convergence question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work)
remains open; see also
[what harness convergence does not show](what-does-harness-convergence-show.md).
The matched probe narrows only the initial-load question; accepted outcomes
require separately judged tasks, all attempts, provider charges and human effort
under comparable conditions.
