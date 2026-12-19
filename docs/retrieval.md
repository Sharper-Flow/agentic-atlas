# Manual retrieval checks

Use this lightweight check on an actual batch of curated notes, not on imagined
records. Markdown is the source of truth; Graphify is optional. This is a
manual method, not software or an automation requirement.

1. Select the batch and record its scope.
2. Choose applicable prompts, adapting their terms to the batch. Prompts are
   research questions that guide navigation, not inputs to Graphify or another
   tool:
   - What evidence argues against independent verification, or identifies its costs?
   - When does delegation cost more than its benefit per accepted result?
   - Which results depend on a tool or model version?
   - Where do sources disagree, and on what conditions?
3. Before navigating, list from the curated notes the expected source records
   and specific claims for each prompt, including contrary evidence and
   disagreement. Record when the notes contain no relevant evidence; do not
   invent an expected answer.
4. Navigate linked Markdown for each prompt. Record what was found, missed or
   returned without relevance, and the time or effort spent. Check claims in
   their source notes rather than treating a link as evidence by itself.
5. If using Graphify, update the graph after notes change as described in the
   [README](../README.md#navigate-with-graphify). For the same prompts, navigate
   with `graphify explain` and `graphify path` from the notes and headings each
   prompt points to. Compare expected and retrieved records and claims,
   misses, false positives, and time or effort with Markdown. Report a lack of
   relevant evidence separately from a retrieval miss.

## Fresh-reader exercise

Give the reader the prompts below with these directions: start at
[AGENTS.md](../AGENTS.md) and follow linked Markdown without opening
`docs/retrieval.md`, which contains the answers. For each prompt, record
the route, claim-level evidence and counterevidence, conditions and unknowns,
and the time or effort spent. State what conclusion the evidence permits.
Compare the response with the key only after the reader finishes.

1. Do repository context files such as AGENTS.md always help coding agents?
   Do they help only when other information is unavailable?
2. Does delegation improve quality enough to justify its cost?
3. Does a passing check establish that a change is independently accepted?
   What can independent verification miss or cost?

### Scorer's key

The links identify expected evidence, not the only valid routes or sources.
Check a reader's claims against their cited notes, not just their links.

1. **Context files:** In the
   [main comparison](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison),
   neither generated nor developer files significantly improved success
   against no file; [inference cost per instance rose](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance).
   Counterevidence: [generated files improved average success when other
   documentation was removed](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed),
   in a subset without a reported significance test. These are Python
   benchmarks, not human-accepted results. The
   [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md#interpretation-and-limits)
   infers that otherwise unavailable information may help; neither that
   inference nor the subset proves files help *only* under that condition.
2. **Delegation:** The most direct evidence is
   [equal-budget reasoning benchmarks](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
   where single agents matched or beat multi-agent systems. Qualifying it,
   [SAIGE](../library/yuan-2026-when-to-use-subagents.md#task-dependency-structure-conditions-the-delegation-comparison)
   conditionally delegates at predicted dependency boundaries. It beat a
   single agent on two of four benchmarks with GPT-5.6 Luna and three with
   DeepSeek; the Advance brief conflates the two model tables. Input and
   output token counts differ and do not establish equal monetary cost. The
   [dynamic-orchestration report](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
   compares per-query generated workflows with fixed ones: generated
   workflows won at higher cost, and a fixed workflow won with a small model.
   That compares workflow generation, not delegating to another agent; citing
   it as direct evidence of delegation is an overconfident interpretation. These
   reports do not measure accepted engineering changes, and both Advance
   records read their sources as summaries. The
   [accounting condition](../syntheses/advance-delegation-and-verification.md#best-supported-answer)
   compares all-attempt cost per accepted change with a baseline; it is not
   evidence that delegation saves cost. Quality gains alone do not settle it.
3. **Verification:** [Ahmed et al.](../library/ahmed-2026-test-overfitting.md#generated-test-passes-included-hidden-test-failures)
   report hidden-test failures among patches passing generated tests. The
   denominators are passing subsets of Python benchmark patches, not all
   tasks, and neither test pass is human acceptance. Counterevidence to a
   blanket claim that more checking is always beneficial: a
   [seeded-fault comparison](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)
   reports 85.1% detection by the builder's tests, 95.4% by a fresh-context
   verifier using the same model and 85.1% when another provider's model
   [replaced that verifier](../library/verification/sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier).
   The study did not isolate a provider effect. On raw evidence the same-model
   two-phase gate [blocked correct programs in 14 of 15 units](../library/verification/sion-2026-who-verifies-the-builder.md#raw-independent-evidence-blocked-correct-programs-mostly-through-invalid-tests),
   mostly because of a harness defect. The
   [two Advance accounts](../syntheses/advance-delegation-and-verification.md#best-supported-answer)
   describe this same study. The synthesis warns that a separate checker can
   share wrong requirements; the study did not observe that failure. The
   [feedback synthesis](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks)
   counts attempts, review and repair effort against independently accepted
   work, not passing checks alone.

Classify an expected claim present in the collection but not found as a
**navigation miss**; missing measurement or unsupported applicability in the
records as an **evidence gap**; and a conclusion stronger than the cited
evidence as an **overconfident interpretation**. These can coexist. Record
irrelevant results separately, and do not treat a gap as a negative result.

## Fresh-reader baseline

On 2026-12-15, one fresh agent answered the three prompts above against Atlas revision
`7323069c6a0c8fba022cb42b408031d32d5e1856`. The reader reports starting at
[AGENTS.md](../AGENTS.md), following Markdown without search or external
services, and not opening this guide or the key. The reader's model version
was not verified. This is one self-reported exercise, not a controlled
comparison; the report does not verify clicks, per-prompt routes or timing.

The reader reported opening 19 distinct files, in this order. The order is not
evidence that each file linked to the next:

1. [AGENTS.md](../AGENTS.md), [TOPICS.md](../TOPICS.md),
   [context-file synthesis](../syntheses/do-repository-context-files-help-coding-agents.md),
   [Gloaguen](../library/gloaguen-2026-evaluating-agents-md.md),
   [Ganeriwal](../library/ganeriwal-2026-meta-precomputed-context-files.md).
2. [Orchestration](../topics/orchestration.md),
   [cost and models](../topics/cost-and-models.md),
   [human supervision synthesis](../syntheses/human-supervision.md),
   [feedback synthesis](../syntheses/feedback-and-acceptance.md),
   [review placement synthesis](../syntheses/review-placement.md).
3. [Advance verification](../library/advance/execution/verification.md),
   [coordination scope](../experiences/concord-coordination-scope.md),
   [controller cost](../library/advance/briefs/controller-cost.md),
   [attention and handoff tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md),
   [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md).
4. [Questions](../questions/questions.md), [README](../README.md),
   [budgets and stopping](../library/advance/briefs/budgets-and-stopping.md),
   [delegation pattern](../patterns/delegation.md).

Scoring uses the [key](#scorers-key) and the reader's reported answer, not
assumptions about unreported claims:

1. **Context files — partial.** The reader reported no significant gain and
   higher cost on Python benchmarks with documentation, and said removing
   other documentation “flipped the result” despite noting the missing
   significance test and overlapping error bars. The direction of the
   average changed, but inferring a reliable reversal would be overconfident.
   Cost per accepted result remained unknown. The reader
   called the causal reading an inference but wrote “files help when they carry
   information the agent cannot otherwise get.” That wording risks a broader
   causal claim. The reader did not explicitly reject the prompt's *only* condition. The
   key's evidence does not establish that condition.
2. **Delegation — partial.** The reader kept the answer open, cited equal-budget
   single-agent matches or wins, SAIGE's Terminal Bench loss, greater token
   use alongside gains on a synthetic ledger, and controller cost without
   gains. The controller made bounded decisions; that cost comparison did
   not test handing a task to another coding agent. The reader distinguished
   all-attempt cost per independently accepted
   change from a demonstrated saving. The answer omitted SAIGE's wins and
   the dynamic-orchestration comparison: navigation or answer omissions, not
   evidence that those results do not exist. The latter compares workflow
   generation, not delegation directly. Accepted engineering outcomes and
   comparable all-attempt costs remain evidence gaps.
3. **Verification — partial.** The reader distinguished a passing check
   from acceptance and cited hidden or regression failures through the
   feedback synthesis. The reader described 95.4% versus 85.1% as a
   replacement comparison, not an addition, noted the confound and the 14 of
   15 false blocks affected by a harness defect, and identified shared
   mistaken specifications as a risk. The reader did not open the Ahmed or
   Sion source records, specify Ahmed's passing-subset denominator, or
   explicitly identify the two Advance accounts as the same study. The reader
   did not claim provider causation. A shared mistaken specification is a
   hypothesis here, not a failure observed in the seeded-fault study.

No irrelevant result or elapsed time was reported; neither can be scored as
zero. The [delegation pattern](../patterns/delegation.md) is a proposal, not a
measurement. This baseline scores the stated answer, not every claim the
reader may have seen, and does not establish reproducibility across readers.

## Graphify route example

This example illustrates step 5; it is not part of the scorer's key.
The [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
links directly to [Verification](../TOPICS.md#verification) in Markdown.
Graphify 0.9.130 with backend `none` traced six edges between those headings
through their files and parent headings. For a subject-specific route,
`graphify path 'verification.md' 'feedback-and-acceptance.md'` followed one
link from the [reading guide](../topics/verification.md) to the
[synthesis](../syntheses/feedback-and-acceptance.md). A file link does not
identify the relevant claim or establish what the evidence supports.
