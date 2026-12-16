# What changes for users between omp and OpenCode V2?

## Best-supported answer

Both harnesses offer integrated coding tools and delegation, but expose different
trade-offs. omp emphasizes built-in coding capabilities; OpenCode V2 places
eligible tools in a scriptable catalog. Users should check their model, enabled
tools and trust boundary rather than choose a winner from feature counts.
Existing evidence does not establish which produces accepted changes more
cheaply.

## Scope and currency

Checked 2026-12-15 against existing Atlas records, not new runs. OpenCode source
claims apply to v2.5.1; omp claims span 19.4.11, 19.5.1, 19.6.1 and an earlier
documentation commit whose release is unknown, as specified below. Revisit
after a harness release changes tool placement, editing, compaction, delegation
or enforcement; also revisit after a model, provider pricing or matched outcome
study changes the trade-offs. Topics: [the landscape](../TOPICS.md#the-landscape)
and [cost and models](../TOPICS.md#cost-and-models).

## Tools and edits

The [omp 19.6.1 README](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release)
describes built-in search, editing, language-server and debugging capabilities,
with some tools disabled by default. Those are vendor descriptions and counts,
not an evaluation. OpenCode 2.5.1's
[source](../library/opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode)
places tools in Code Mode according to registration and per-request selection,
not simply whether they are MCP or built-in. Code Mode is
[available unless permissions deny `execute`](../library/opencode-v2-5-1-source.md#code-mode-is-on-unless-permissions-deny-execute).
Users can compose calls without loading every full schema directly, but discovery
and scripted execution remain work; lower total cost is not established.

omp's earlier hashline edit format uses content-hash anchors; its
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
its retention paths were not fully audited. omp 19.6.1 lists provider remote
compaction first and Snapcompact, which carries text as images, second.
The maintainer's [extractive question-answering experiment](../library/boluk-2026-snapcompact.md#summary-based-compaction-scored-far-below-a-text-bitmap-for-three-of-four-models-in-an-extractive-qa-test)
reports different recall across carriers and models, including a strong remote
compaction result. It is not a coding or constraint-compliance test; independent
reproduction is unknown. Image input savings can be offset by
[decoding output](../library/boluk-2026-snapcompact.md#image-carriers-cut-input-tokens-while-decoding-output-rose-for-some-models).
Users should test what survives a long task, not treat compaction as lossless.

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
different coverage to stop hooks. It is not a runtime test.
[Neither tool hook sees what an already launched shell does](../library/advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation):
protecting an edit call alone does not protect against a shell redirect. Use an
independently verified OS boundary when the threat model requires isolation;
the survey did not audit every deployment or OpenCode workspace driver.

## Size, cost and outcomes

Advance's [OpenCode 2.5.1 stub capture](../library/advance/harness/first-requests.md#four-single-stub-captures-measured-main-request-characters)
and [omp 19.4.11 library construction](../library/advance/harness/first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture)
used different methods and cannot rank live requests. Restricting omp tools
[reduced constructed characters](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters),
not measured provider tokens or accepted outcomes; its repeated default is the
same authors' baseline, not independent reproduction. Static templates omit
variable content, and a [local memory summary](../library/oh-my-pi.md#local-memory-is-model-curated-and-injected-per-project)
can add context when enabled.

Composio reports [17 of 30 tasks for omp and 14 for OpenCode](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork)
on one model, with harness versions and attempts unknown; its Pi comparison
also used unequal reasoning and routing. That whole-harness benchmark cannot
attribute a component effect or establish current engineering outcomes.
Characters are not billed tokens; first requests omit later calls, retries,
human review and acceptance. Smaller initial context may still cost more per
accepted change.

The registered [convergence question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work)
remains open. Matched first requests would narrow only the initial-load
question; accepted outcomes require separately judged tasks, all attempts,
provider charges and human effort under comparable conditions.
