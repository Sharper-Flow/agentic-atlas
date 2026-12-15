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

Give the reader only the prompts below, not the scorer's key. Start at
[AGENTS.md](../AGENTS.md) and follow linked Markdown. For each prompt, record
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
2. **Delegation:** The
   [planning survey](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
   reports generated workflows sometimes outperforming fixed ones at higher
   cost, and a small-model case favoring a fixed workflow. Counterevidence
   includes [equal-budget reasoning benchmarks](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
   where single agents matched or beat multi-agent systems; another reported
   system had mixed results. These reports do not measure accepted engineering
   changes, and the survey did not read all primary methods. The
   [accounting condition](../syntheses/advance-delegation-and-verification.md#best-supported-answer)
   compares all-attempt cost per accepted change with a baseline; it is not
   evidence that delegation saves cost. Quality gains alone do not settle it.
3. **Verification:** [Ahmed et al.](../library/ahmed-2026-test-overfitting.md#generated-test-passes-included-hidden-test-failures)
   report hidden-test failures among patches passing generated tests. The
   denominators are passing subsets of Python benchmark patches, not all
   tasks, and neither test pass is human acceptance. Counterevidence to a
   blanket claim that more checking is always beneficial: a
   [seeded-fault comparison](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
   reports more faults found by a fresh-context verifier, but also frequent
   false blocks; [two accounts](../syntheses/advance-delegation-and-verification.md#best-supported-answer)
   describe one small study, not independent replications. The
   [feedback synthesis](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks)
   distinguishes test acceptance from human review and counts costs beyond
   passing checks. A separate checker can share wrong requirements.

Classify an expected claim present in the collection but not found as a
**navigation miss**; missing measurement or unsupported applicability in the
records as an **evidence gap**; and a conclusion stronger than the cited
evidence as an **overconfident interpretation**. These can coexist. Record
irrelevant results separately, and do not treat a gap as a negative result.

The [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
links directly to [Verification](../TOPICS.md#verification) in Markdown.
Graphify 0.9.130 with backend `none` traced six edges between those headings
through their files and parent headings. For a subject-specific route,
`graphify path 'verification.md' 'feedback-and-acceptance.md'` followed one
link from the [reading guide](../topics/verification.md) to the
[synthesis](../syntheses/feedback-and-acceptance.md). A file link does not
identify the relevant claim or establish what the evidence supports.
