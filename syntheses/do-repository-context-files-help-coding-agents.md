# Do repository context files help coding agents?

Scope: files such as AGENTS.md that give a coding agent standing,
repository-level context, judged by task success and cost.

## Best-supported answer

Unresolved, with the strongest evidence leaning against always-loaded files on
familiar public code. A controlled evaluation on Python repositories found no
significant gain in task success and higher cost
([Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success),
section 4.2). A practitioner report from Meta found about 40% lower tool-call
and token cost with small, opt-in files on proprietary code, but measured six
tasks and reported no success rates
([Ganeriwal et al.](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-in-preliminary-tests)).
The two differ in code familiarity, file design, loading policy and outcome
measured, so they cannot yet be compared directly.

## Scope and currency

- Last checked: 2026-12-15.
- Version and scope: Claude Code, Codex and Qwen Code with 2026 models on
  Python benchmarks; Meta's internal pipeline with an unnamed model.
- Revisit triggers: an evaluation on proprietary or non-Python code that
  reports success; a test of opt-in versus always-loaded files; a measurement
  method for [CAFE(S)](../library/houck-2026-cafes-context-quality.md#cafes-defines-context-quality-and-is-not-a-measurement-system).

## Sources and dependencies

- [Gloaguen et al., success](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success)
  and [cost](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-cost).
- [Ganeriwal et al., design](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-opt-in-compact-context-files-loaded-only-when-relevant),
  [cost](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-in-preliminary-tests)
  and [scope argument](../library/ganeriwal-2026-meta-precomputed-context-files.md#metas-authors-limit-a-contrary-evaluation-to-codebases-models-already-know).
- [Houck et al. on placement](../library/houck-2026-cafes-context-quality.md#context-quality-depends-on-where-it-lives-and-when-it-is-loaded),
  a recommendation without data.
- The three are independent; none shares a study or run.

## Agreement and conflict

- On cost the sources point opposite ways: Gloaguen et al. report cost rising
  more than 20% on average; Meta reports tokens falling about 40%. Their files
  differ: Meta's are about 1,000 tokens, opt-in and maintained; the
  benchmark files are always present. This is not a contradiction, because the
  conditions do not overlap.
- On success only Gloaguen et al. report a measure; Meta's success is unknown.
- Meta's authors argue the benchmark result reflects models already knowing
  public repositories. The benchmark also included repositories with
  developer-written files and still found no significant gain, which the Meta
  post does not address.
- Houck et al. and Meta agree that narrow context should load only where it is
  relevant; neither measures the effect of placement.

## Interpretation and limits

Inference, not a source claim: the evidence is consistent with context files
paying off mainly when they carry what a model cannot infer (non-standard
practices, proprietary structure) and load only when relevant. Gloaguen et al.
draw a similar conclusion about non-standard practices. A controlled test
showing gains from always-loaded overviews on unfamiliar code would change this.

## Open questions

[When do repository context files improve accepted results per unit cost?](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)

## Revisions

- 2026-12-15: created from the first Context curation batch.
