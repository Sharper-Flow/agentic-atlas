# Concord law-lookup measurement

Topics: [Information organization](../TOPICS.md#information-organization), [Context](../TOPICS.md#context), [Cost and models](../TOPICS.md#cost-and-models)

## Context

In September 2026 Concord investigated whether to change the placement or
canonical format of its Product law. The baseline was Markdown plus authored
JSON metadata shards. The question was whether agents could find the correct
law, including historical and absent records, and at what cost. Concord's
planning and measurement reports are private; the figures here are cleared
summaries, not independently accessible evidence.

The coordinator froze 30 questions with expected law IDs before testing.
The set covered exact IDs, filters, body text, supersession, absent law and
linked laws. The initial plan compared deterministic routes and then three
free-choice agent runs per question, with freshness and index state relevant to
the comparison. The coordinator graded answers and accepted the reported
attempts. Acceptance of a research report is not proof that every planned
measurement was completed.

## Choices and rationale

Measuring the existing representation first was reasonable: a failed lookup
could arise from the query implementation or the agent's search scope rather
than the format. Concord compared its structured knowledge route, lexical and
semantic search, and ripgrep. A scratch conversion of five records tested the
proposed typed JSON shape without changing law. The free-choice follow-up
examined what an agent actually did, rather than assuming it would choose the
best deterministic route.

## Example: Correct files did not guarantee correct agent answers

### Situation

The initial deterministic evaluation searched a pinned worktree; the
knowledge index served a different revision that added one law. The report
did not establish a fully equivalent freshness baseline. The coordinator
reported that ripgrep over the files answered all 30 questions correctly.

### Action

The evaluation compared the routes on correctness, response size and latency.
It also tested five scratch JSON records against their Markdown originals.
The planned free-choice protocol did not run as designed: the initial agent
attempts instead used repeated deterministic CLI queries, one ripgrep pass
and a small number of agent-surface calls. Per-question token readback was
unavailable in those attempts.

### Observed consequence

The private report gives ripgrep median latency ranges of 8–27 ms, versus
330–912 ms for the structured store, over the recorded calls. The store
returned no results for a Domain filter with 46 expected laws, omitted
supersession information on some resolutions, and missed some body-text
matches. The coordinator reproduced the Domain-filter failure. lgrep searched
the whole repository and returned test-fixture or archive hits for absent
laws, falsely suggesting that they existed.

The scratch JSON test showed no retrieval gain in that sample. Text-search
output was 35 KB versus 491 bytes for the Markdown originals, and semantic
ranking was unchanged. Five records do not establish a general format
comparison. The report recommended fixing query and indexing defects before
repeating the measurement; it did not justify a canonical format change.

## Example: Free choice exposed incomplete search and its cost

### Situation

The follow-up ran two agents once each on the same 30 questions in different
random orders, without the answer key, using GLM-5.3-Flash. The coordinator
graded exact sets and reported precision and recall for partial sets. The
repository and index revisions differed, although the report says the change
between them affected only a generated tool-surface document. The coordinator
updated the answer key for one law added since the earlier baseline.

### Action

Each agent could choose the knowledge tool, CLI, lgrep, ripgrep or file reads.
The coordinator read token usage from the host message ledger. Because agents
batched questions, the per-question allocation divided each step's tokens
evenly among the questions served; those figures are estimates.

### Observed consequence

The two runs answered 20/30 and 18/30 questions exactly. Both got all five
exact-ID and all five absent-law questions right. Both missed the Domain
filter, which returned zero against 46 expected records. Body-text and
linked-law answers had incomplete recall: the agents searched only part of
the documentation and did not follow metadata paths to all bodies. One run
also transcribed two correct filter results against the wrong questions.

The runs used 312,383 and 244,758 input-plus-output tokens, including
reasoning, and 1,355,584 and 1,650,112 cache-read tokens, respectively.
Wall times were 13.1 and 16.3 minutes. Estimated median per-question
input-plus-output-and-reasoning costs were 3,397 and 1,902 tokens; fixed
overhead and unmapped calls make these unsuitable as complete per-question
costs. Invalid tool input caused retries; one retry step resent 103,007
uncached input tokens.

The report's conclusion qualified the initial recommendation: the Domain
failure and input refusals were query-surface defects, while dispersed law
bodies and metadata-only shards were candidates for a placement or format
change. It did not establish that a particular replacement would improve
outcomes.

## Outcome and cost

The coordinator accepted the two initial reported attempts, but the initial
free-choice protocol was not completed as specified. The subsequent
two-agent supplement filled part of that gap, not the originally planned
three runs per question. The initial lane sessions reported about 0.89 million
input, 0.03 million output, 0.08 million reasoning and 9.75 million cache-read
tokens. The approximately 3 million token cap was exceeded if cache reads
counted; concurrent sessions and an unbound lane contributed to the recorded
attempts. The follow-up budgeted input-plus-output tokens (about 1.5 million)
and cache reads (about 15 million) separately and stayed within both, at
557,141 and 3,005,696 tokens. Both reports recorded $0 billed on the model
plan; this does not establish the plan's underlying accounting or economic
cost. Human effort and total cost across all
attempts are unknown.

## Uncertainty and follow-up

Both follow-up agents inadvertently received earlier observations about
route failures, so their Domain-filter behavior may have been primed. The
reports describe the combined model, harness, tools and document layout,
not a controlled format-only effect. The evidence does not establish rebuild
cost, a complete freshness comparison or independent reproduction.

On 30 September 2026, Concord moved its law under `.concord/` with
the Markdown format unchanged ([PR 1475](https://github.com/Sharper-Flow/concord/pull/1475));
law bodies were still Markdown in October's
[folder relocation](https://github.com/Sharper-Flow/concord/pull/2188). The
public records do not say whether the measurement informed the placement move,
and no public record shows a canonical format change. Repeat against matched
revisions, with isolated contexts and an explicit token-meter definition,
before using the result to choose a new representation.

The incomplete search **extends** the survey's
[missed relevant-file observations](../library/advance/briefs/retrieval-errors.md#agents-sometimes-never-open-a-gold-file)
to a law-lookup task, not issue localization. The route-specific failures
also **support** the review's [task-dependent retrieval failure modes](../library/advance/retrieval/graph-retrieval.md#retrieval-families-have-different-failure-modes);
neither comparison proves a graph would fix Concord's lookup.

The case concerns retrieval of existing law, not an experiment on injected
repository instructions. It does not reproduce the
[context-file study](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison),
which measured coding-task success under different conditions.

## Derived lessons

The ambiguous initial cap **supports**
[judging token savings against the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md#insight-and-context):
cache reads and uncached tokens must be distinguished before judging a budget.
This case does not measure cache-write invalidation or establish the provider's
billing formula.

The difference between deterministic retrieval and complete agent answers
parallels [the registry case's measured-boundary limitation](concord-registry-cost.md#example-deferred-registries-reduce-initialization-but-not-every-workflow):
a fast component measurement does not by itself establish the cost or
correctness of the whole workflow. The cases measure different systems and
outcomes.
