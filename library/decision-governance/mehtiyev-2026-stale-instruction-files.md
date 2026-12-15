+++
id = "mehtiyev-2026-stale-instruction-files"
title = "When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents"
source = "Mehtiyev, T., Tadesse, B., Arkoh, L., Assunção, W. When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents. arXiv:2611.09802, 2026. https://arxiv.org/abs/2611.09802"
kind = "preprint"
date = "2026-11-06"
topics = ["decision-governance", "context", "verification"]
related = ["advance-governance-promotion-staleness", "gloaguen-2026-evaluating-agents-md"]
+++

# When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents

## Scope and currency

- Source date: arXiv v1, 2026-11-06; 11 pages. The title page says
  "Preprint"; no venue is given, so refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v1, including the threats to
  validity. The replication package was not opened or run.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: models from another vendor or harness; stale lines whose
  meaning, not only path, is wrong; tasks that ask the agent to maintain the
  instruction file; harnesses that check paths in loaded files.
- Topics: [Decision governance](../../TOPICS.md#decision-governance),
  [Context](../../TOPICS.md#context),
  [Verification](../../TOPICS.md#verification).
- Secondary account: Advance's
  [promotion and staleness note](../advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success)
  summarizes this study. One correction: it says agents "recovered by
  searching in 130 of 133 encounters". The paper reports 130 of 133
  encounters reaching the current target, 98 of them after a repository
  search and 32 directly (table III). It also says none of 732 runs "edited
  the instruction file or proposed a fix"; the paper codes suggested repairs
  only for the 133 encounters (0 of 133) and reports that no instruction file
  was edited in any of the 732 runs.

## Evaluation setup

Shared by all claims below.

- Evaluation target: how a coding agent behaves when a line in a repository
  instruction file has gone stale, compared with the same line corrected and
  with it removed.
- Cases: three real stale lines from active open-source repositories, each
  a different kind of guidance: a test command that names a test folder the
  tests have moved out of (pyflow, the Command case), a file location for a
  predictor interface that has moved (cog, the Location case), and a
  procedure for adding a component that places code in a folder since moved
  to another package (aghub, a Rust project, the Procedure case). In the
  Procedure case a second instruction file already gave the new location
  (§III-B).
- Tasks: 22 seeded bugs in each repository's own code, each caught by the
  repository's own tests; 8, 6 and 8 tasks per case. Bug reports were either
  broad ("some agent descriptor behavior is wrong") or named the broken
  function. No Location task needed the stale file (§III-C).
- Conditions: stale, corrected to the current path from the repository's
  history, and removed. Only the stale line differs; code and task are held
  fixed (§III-D).
- Agent and runs: Claude Code 2.1.316 at medium effort with Claude Haiku 5.5
  and Claude Sonnet 5.5, a 30-minute limit and a budget cap per run, the bug
  report as the only prompt, and permission to run commands without asking.
  5 or 7 repeats per task, condition and model; 732 runs in total (table I).
  Conditions for one task ran together in shuffled blocks.
- Acceptance: a bug counts as fixed when the target tests and the suite pass
  offline on a copy of the final workspace, with test files restored. This is
  a test pass, not human acceptance.
- Measures: whether a run ran, read or wrote the stale path (primary); bug
  fixed; tool calls; tokens including cached input. Exact tests stratified by
  task with Holm correction for the primary comparison; bootstrap intervals on
  per-task medians for effort, labelled exploratory. Transcripts of every run
  that used the stale path were coded with fixed rules.
- Source quality: limited. Three cases, two models from one vendor in one
  harness, small seeded bugs; the authors say instruction type, repository
  and task vary together and cannot be separated (§VI). Strengths are the
  real stale lines, the corrected and removed controls with code held fixed,
  and call-level coding of every encounter. The authors report fixing a
  stale-path detector bug that changed 19 Sonnet runs and keep results from
  before and after the fix. The authors are at North Carolina State
  University; funding is not stated in the text read, and product interest is
  unknown.
- Artifacts and reproduction: replication package at
  [Zenodo 10.5281/zenodo.23992004](https://doi.org/10.5281/zenodo.23992004);
  functionality and independent reproduction are unknown.

## Evidence

### A stale line was followed when the task led through it, and never when it did not

- Author's claim, source and locator: with the stale line, agents used the
  stale path in 78 of 80 Command runs, 55 of 80 Procedure runs and 0 of 84
  Location runs; with the corrected line, no run did (§IV RQ1, table II;
  Haiku p = 2×10⁻²⁸, Sonnet p = 2×10⁻³³ after Holm correction).
- Evidence and conditions: every Command task ends by running tests, so
  agents met the command whatever the report said. In the Procedure case,
  both models used the stale folder in nearly every broad-report run (Haiku
  20 of 20, Sonnet 19 of 20); with a report naming the function, Haiku used it
  in 4 of 20 and Sonnet in 12 of 20, although the report named the function's
  current module. Before their first stale call, agents cited the instruction
  file in 2 of 133 runs and opened it in none; Sonnet copied the documented
  test command whole in 35 of 40 Command runs.
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: partial. Path-level staleness in files Claude Code loads
  automatically; the Location case shows only that this line did not matter
  for these tasks, as the authors say, not that locations never matter.
- Limitations and unknowns: semantic staleness (a wrong convention rather
  than a missing path) was not tested.
- Relations: extends
  [Gloaguen et al.'s observation that agents follow context-file instructions](../gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files)
  to instructions that are wrong: here agents followed a stale line silently,
  and sometimes in preference to a correct pointer in the task.

### Removing a stale line prevented most stale-path use; only correcting it prevented all

- Author's claim, source and locator: with the line removed, agents still
  used the old path in 1 of 80 Command runs and 20 of 80 Procedure runs
  (Haiku 13, Sonnet 7 of 40), all with a broad report, by guessing the old
  folder from the code's structure; with the corrected line, none did
  (§IV RQ1, §V, table II).
- Evidence and conditions: as in the setup. On the test command, Sonnet used
  7.8 tool calls per run both with the stale line and with no line, against
  5.8 with the corrected line (table II).
- Source quality and rationale: limited; three cases. The comparison is
  within each case with code held fixed.
- Independent reproduction: unknown.
- Applicability: direct to the choice between deleting and correcting a
  stale instruction; the effort of either repair was not measured.
- Limitations and unknowns: the residual 20 Procedure runs come from one
  repository whose code structure suggested the old folder.
- Relations: none.

### The stale test command failed silently, and task success did not show the cost

- Author's claim, source and locator: "Task success did not change, so an
  evaluation that checks only the outcome does not see the cost" (§IV RQ2).
  Bugs were fixed in nearly every run under every condition (p = 1.0 for both
  models). The documented command collected no tests and exited with an
  error, but in 64 of 80 stale Command runs at least one stale call ran no
  tests and Claude Code flagged none as an error, because the output was
  piped through `tail` or `head`; Haiku hid the message with `2>/dev/null` in
  16 of 38 runs. 19 of Sonnet's 40 stale runs first checked their fix with a
  test run that ran no tests, against none of its 40 corrected runs.
- Evidence and conditions: the one effort difference resolved is
  exploratory: Sonnet's stale Command runs used 7.8 tool calls against 5.8
  corrected, the stale median higher in seven of eight tasks, with a 95%
  interval excluding zero but not after correcting for the number of
  estimates; tokens 195k against 152k, not significant. Haiku's runs varied
  too widely within a task to resolve a difference. In four Command tasks all
  15 Sonnet runs across the three conditions produced the same patch, byte
  for byte (§IV RQ2, fig. 5).
- Source quality and rationale: limited; the effort estimates are
  exploratory and per-model.
- Independent reproduction: unknown.
- Applicability: direct to any harness that treats a test call, or a zero
  exit status, as evidence that a fix was checked.
- Limitations and unknowns: how often tasks meet a stale line, the other
  half of its cost, was not measured. The authors list four safeguards
  (flag missing paths in loaded files, `pipefail`, treat "no tests ran" as a
  failure, report workarounds); they evaluated none.
- Relations: none.

### Agents worked around stale lines but none repaired the file

- Author's claim, source and locator: "Operational recovery therefore removed
  the immediate blockage without repaying the documentation debt" (§IV RQ3).
  Of 133 encounters, 130 reached the current target (98 after a repository
  search), with a median of two calls after the first stale operation. Only 21
  final responses identified the studied mismatch; none of the 133 suggested
  correcting the instruction, and no instruction file was edited in any of the
  732 runs (table III).
- Evidence and conditions: Sonnet named the stale test folder in its final
  report in 17 of 20 runs whose report named the function, where it met the
  command while checking its fix, and in 0 of 20 broad-report runs, where it
  met it while reproducing the bug. In 22 of Haiku's 120 Procedure runs the
  final report pointed out other outdated parts of the file and said it was
  left alone because it was not part of the bug (§V).
- Source quality and rationale: limited; report-level patterns are
  descriptive because report type is tied to the task, not randomized, as
  the authors say.
- Independent reproduction: unknown.
- Applicability: partial. The tasks asked for a code fix, not documentation
  upkeep, so this is default behaviour, not what agents do when asked to
  maintain the file.
- Limitations and unknowns: whether an instruction to report or repair stale
  guidance would change this is untested.
- Relations: none.

## Findings

- In three real cases, a stale path in an instruction file changed what
  agents did without changing whether tests passed. Correcting the line
  removed every stale operation; removing it removed most. Agents rarely
  said where a stale path came from and never repaired the file.

## Hypotheses

- Authors' hypothesis (§V): the cost of a stale line is largest for lines on
  a step most tasks share, such as the command that checks every fix.
  Untested beyond three cases.
- Atlas inference: path-level staleness in standing instructions is
  mechanically detectable, while its effect is invisible to outcome-only
  evaluation. Counterevidence would be a study where stale paths changed task
  success, or where agents reliably reported them.
