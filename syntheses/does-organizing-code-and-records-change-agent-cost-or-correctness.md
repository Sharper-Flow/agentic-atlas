# Does organizing code and records change agent cost or correctness?

Scope: changes to names, code structure, documentation and access structure
that leave behaviour or content the same, judged by task success and by
tokens or dollars spent.

## Best-supported answer

In the three studies that held content or behaviour fixed and measured an
agent or pipeline end to end, organization changed token use or billed cost
more reliably than measured task scores, but not always in the same direction.
Cleaner code left one
agent's pass rate unchanged and cut pooled input tokens by 7.1%, with mixed
per-task results
([Trivedi and Schmitt](../library/trivedi-2026-code-cleanliness-coding-agents.md#cleaner-code-did-not-change-the-pass-rate)).
Page summaries and a retrieval tool cut wiki answer cost by 30% to 58%
across access conditions at non-inferior overall quality, with a small loss
in correctness and completeness
([Cochran](../library/cochran-2026-progressive-disclosure-wiki.md#summaries-and-a-retrieval-tool-cut-answer-cost-in-every-access-condition)).
Generated per-function documentation went the other way: it raised
localization tokens and increased benchmark-test-passing issues in a fixed
repair pipeline
([Pan et al.](../library/pan-2026-reporepair.md#removing-generated-documentation-lowered-localization-and-repair-most-on-javascript-and-typescript)).
In single model calls, descriptive names carried much of what models
reported as the intent of intent-rich classes, though not of competitive code
whose names were already short
([Le et al.](../library/le-2025-when-names-disappear.md#removing-descriptive-names-lowered-class-level-summary-scores-by-11-to-29-points)).
Names from unrelated code hurt more than placeholders on all four tasks in
one study
([Shen et al.](../library/shen-2026-face-off-lexical-superstition.md#names-taken-from-unrelated-code-lowered-performance-most-on-four-tasks)),
while wrong-behaviour names were not consistently worse than placeholders in
the other
([Le et al.](../library/le-2025-when-names-disappear.md#renaming-also-lowered-execution-prediction-and-misleading-names-were-not-consistently-the-worst)).
No study here measures cost per accepted change.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: total cost per accepted result without losing correctness.
  Cochran measures billed cost and graded answer quality; Trivedi's tokens
  and Pan's test-passing issues are proxies, not accepted changes per cost.
- Version and scope: Claude Code with Claude Sonnet 4.6 on six Java and
  Python repository pairs; claude-opus-4-8 answering questions over one
  709-page wiki; a fixed pipeline with DeepSeek-V3 documentation and Claude 4
  Sonnet on SWE-bench Lite and Multimodal; single-call snippet tasks with
  GPT-4o, GPT-3.5, GPT-4o-mini, Qwen3-Coder, DeepSeek, Llama and small
  fine-tuned models.
- Revisit triggers: a repository-level agent study that manipulates names; a
  replication of the cleanliness pairs with another model or harness; the
  two-model progressive-disclosure follow-up; any study reporting accepted
  changes and total cost.

## Sources and dependencies

- Five independent runs by different groups. The cleanliness study cites Le
  et al. as related work; that is a citation, not shared data.
- The [Gloaguen et al. evaluation](../library/gloaguen-2026-evaluating-agents-md.md#evaluation-setup)
  and its [synthesis](do-repository-context-files-help-coding-agents.md)
  cover always-loaded context files, a related organization aid.
- [Fu et al.'s scenario](../library/fu-2026-agent-experience-context-health.md#every-intended-defect-run-processed-more-tokens-than-the-single-clean-run) changes the content supplied rather than only its organization. Its 12 single executions are adjacent evidence, not a sixth fixed-content comparison.

## Agreement and conflict

- **Correctness.** Cleanliness: pass rate 0.913 against 0.921, a 0.9-point
  difference with per-repository swings of −6.5 to +5.0 points. Progressive
  disclosure: composite quality +0.01 on 0–8, but −0.18 on correctness and
  completeness, and not established when the catalog was preloaded. RepoRepair:
  resolved issues 192 against 136 of 517 and 137 against 111 of 300 with and
  without documentation; on Multimodal the no-documentation arm also lost
  function-level localization. So two studies found little change in their
  measured scores and one found a large gain in benchmark-test-passing issues.
  They differ in what was changed (code structure,
  access path, added documentation), in who navigates (an agent or a fixed
  pipeline) and in the acceptance test, so this is a difference of scope, not
  a contradiction.
- **Cost.** Cleanliness: input tokens −7.1% pooled, −10.7% on multi-module
  tasks, +1.8% on hotspot tasks; per task, cleaner code used more input on 11
  of 27 tasks. Progressive disclosure: billed dollars −30% to −58% by
  condition, robust to cache assumptions. RepoRepair: documentation raised
  localization and repair tokens from 2.8M to 11.4M on Lite and 13.4M to
  39.2M on Multimodal. Those totals exclude writing the documentation, which
  was $0.12 of the full method's $0.44 per issue on Lite and $0.20 of $0.56
  on Multimodal, amortized by reuse across issues. Units differ: tokens per
  trial, dollars per answer, total tokens per benchmark, dollars per issue.
- **Documentation against overviews.** Gloaguen et al. found that repository
  overviews in context files did not speed up an agent's discovery of the
  files a fix touched
  ([section 4.3](../library/gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files)).
  RepoRepair's per-unit documentation improved a pipeline's file localization.
  The forms (one always-loaded overview against documentation per function
  and file), the mechanism (agent reading against a ranking step) and the
  measure (steps against recall of the patched files) all differ. Both
  results can hold.
- **Changed content.** Fu et al.'s eleven intended context-defect runs all processed more tokens than the single clean run, but their interventions and recovery dialogue differed, and processed tokens are not billed cost. All passed the numerical-estimate check; differences in an unadjudicated checklist do not establish correctness differences. Unlike the organization studies, this scenario changes the supplied information, so it does not isolate a layout effect.
- **Names.** Both name studies found that removing descriptive names lowered
  summary scores; in Le et al. this held for intent-rich classes, not for
  competitive code whose names were already short.
  They differ on misleading names: Shen et al.'s donor names were the worst
  condition on every task, while Le et al.'s wrong-behaviour names were not
  consistently worse than placeholders for execution prediction
  ([qualification](../library/le-2025-when-names-disappear.md#renaming-also-lowered-execution-prediction-and-misleading-names-were-not-consistently-the-worst)).
  Neither measures an agent working in a repository.

## Interpretation and limits

Inference, not a source claim: organization aids that help an agent locate
the change (named helpers it can grep, summaries a retrieval tool can rank,
per-unit documentation) are where the measured savings or gains appear;
spreading logic over more units without making the change easier to locate
cost more in one case study and was neutral on hotspot tasks. The evidence
is thin: one model or pipeline per study, authored or single-corpus tasks,
no significance tests on the main results in four of five, and in one study
authors employed by SonarSource, the vendor of the static-analysis tool that
defined
cleanliness. A cleaner side or a retrofitted corpus that cost the same or
more under a second model would count against the efficiency reading.

## Open questions

[When does reorganizing code or records lower cost per accepted result without losing correctness?](../questions/questions.md#when-does-reorganizing-code-or-records-lower-cost-per-accepted-result-without-losing-correctness)
Related: [repository context files](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost).

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: created from the first Information organization batch.
- 2026-12-15: added Fu et al. as adjacent changed-content evidence, not a fixed-content comparison.
- 2026-12-15: self-review corrected RepoRepair's documentation cost, which
  the paper does report per issue, and narrowed the misleading-names
  summary to match Le et al.'s qualification.
