# Do repository context files help coding agents?

Scope: files such as AGENTS.md that give a coding agent standing,
repository-level context, judged by task success and cost.

## Best-supported answer

Repository [context files](../concepts/glossary.md#context-file) may help when they supply information that would
otherwise be missing. In the main Python benchmark comparisons, neither
generated nor developer-written files significantly improved benchmark test
success over no file, and inference cost per instance rose
([Gloaguen et al., success](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison);
[cost](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance)).
[Khatri's two-agent comparison](../library/khatri-2026-context-ablation.md#context-strategy-did-not-significantly-change-gold-test-pass-rates-in-a-small-sample)
also found no significant correctness difference, but was too small to establish
equivalence and changed both delivery and corpus in two selective conditions.
When Gloaguen et al. removed other documentation after generating the files,
the generated files improved average benchmark test success for three agents on
CTXbench, with Claude Code excluded and no significance test reported
([appendix B](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)).
Meta reports fewer tool calls and tokens on six tasks with targeted context,
but not how many of those tasks succeeded
([Ganeriwal et al.](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)).
Whether these approaches improve [accepted results](../concepts/glossary.md#accepted-result) per dollar remains unresolved.

## Scope and currency

- Last checked: 2026-12-17.
- Outcome measure: accepted results per unit cost. Gloaguen et al. measure
  benchmark test passes and inference dollars per instance; Khatri measures
  gold-test passes and process metrics; Meta reports tokens and tool calls.
  None measures cost per accepted result.
- Version and scope: Claude Code with Sonnet-4.5, Codex with GPT-5.2 and
  GPT-5.1 mini, and Qwen Code with Qwen3-30b-coder, on SWE-bench Lite and
  CTXbench (see the [evaluation setup](../library/gloaguen-2026-evaluating-agents-md.md#evaluation-setup));
  Khatri's Claude Sonnet 4.6 and GPT-5.5 on three Python repositories;
  Meta's internal data pipelines with an unnamed model.
- Revisit triggers: an evaluation on proprietary or non-Python code that
  reports success and cost; a test of opt-in versus always-loaded files; a
  measurement method for
  [CAFE(S)](../library/houck-2026-cafes-context-quality.md#cafes-defines-context-quality-and-is-not-a-measurement-system)
  that can distinguish the effects of context files. [AX](../library/fu-2026-agent-experience-context-health.md#ax-rates-observed-session-friction-in-four-dimensions-but-does-not-assess-security)
  rates friction across a session, not the contribution of a particular file.

## Sources and dependencies

- Independent studies: [Khatri's two-agent ablation](../library/khatri-2026-context-ablation.md#context-strategy-did-not-significantly-change-gold-test-pass-rates-in-a-small-sample),
  Gloaguen et al.'s benchmark evaluation
  ([evaluation setup](../library/gloaguen-2026-evaluating-agents-md.md#evaluation-setup);
  [success claim](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)),
  and Meta's six preliminary tasks
  ([cost claim](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)).
- Citation dependencies, not further measurements: Meta's post
  [interprets Gloaguen et al.](../library/ganeriwal-2026-meta-precomputed-context-files.md#metas-authors-argue-a-contrary-evaluation-reflects-models-already-knowing-public-code),
  and the CAFE(S) bibliography cites Meta. CAFE(S) offers a
  [placement recommendation](../library/houck-2026-cafes-context-quality.md#context-quality-depends-on-where-it-lives-and-when-it-is-loaded),
  not another measurement. Repeated interpretations should not be counted as
  corroboration. Advance and Charcoal also describe Khatri's same study,
  not separate runs.

## Agreement and conflict

- Cost is measured in different units. Gloaguen et al. report inference USD
  per benchmark instance: generated files raised it by about 20% on SWE-bench
  Lite and 23% on CTXbench on average, developer files by at most 19%. Meta
  reports about 40% fewer tool calls and tokens per task on six tasks, not
  lower spending. The files also differ: Meta's are about 1,000 tokens, opt-in
  and maintained; the benchmark files are always present. Neither establishes
  total [cost per accepted result](../concepts/glossary.md#cost-per-accepted-result), and the two are not a contradiction.
- On test success, [Khatri](../library/khatri-2026-context-ablation.md#context-strategy-did-not-significantly-change-gold-test-pass-rates-in-a-small-sample)
  reports gold-test pass rates of 53.3%/55.6%/55.6% for Claude
  and 58.8%/56.9%/52.9% for Codex across no context, always-on and selective,
  respectively. The small, screened Python sample and confounded selective
  corpus limit inference. In Gloaguen et al.'s main
  experiment developer files beat generated files (p = 0.038), but neither beat no file
  significantly. With other documentation removed, generated files improved
  success by 2.7% on average for three agents on CTXbench, with no
  significance test reported. The unit is not stated; figure 12 suggests a
  mean relative change, about 1.7 percentage points, so it is not comparable
  with the point differences above
  ([appendix B](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)).
  Meta's success on its six tasks is unknown.
- Explanations differ. Meta's authors propose that the benchmark result
  reflects models already knowing public repositories; that hypothesis is
  theirs and untested. Gloaguen et al. report a
  [cutoff-split check](../library/gloaguen-2026-evaluating-agents-md.md#success-did-not-differ-consistently-before-and-after-model-knowledge-cutoffs)
  with no significant or consistent difference between pull requests before
  and after each model's knowledge cutoff (appendix B, figure 14); issue
  timing is a proxy and does not measure repository familiarity. The
  documentation-removal experiment, which was tested, supports a
  different explanation: whether a file adds otherwise unavailable
  information. Gloaguen et al. also raise prior knowledge of Python as a
  hypothesis (section 5).

## Interpretation and limits

Inference, not a source claim: the evidence is most consistent with files
helping when they carry information the agent cannot otherwise get. It does
not show that opt-in loading or private repositories cause better results. A
content-matched comparison of no file, always-loaded and opt-in files, varying
documentation availability and counting accepted results and all-attempt
cost, would test this.

## Open questions

[When do repository context files improve accepted results per unit cost?](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)

## Revisions

- 2026-12-15: created from the first Context curation batch.
- 2026-12-15: revised after review to add the documentation-removal result,
  keep cost units, and separate citation dependencies from independent runs.
- 2026-12-15: revised after the second review to record the cutoff-split
  contamination check, the conditions and apparent unit of the 2.7% result,
  and links to the two runs.
- 2026-12-15: named the outcome measure and qualified proxy results.
