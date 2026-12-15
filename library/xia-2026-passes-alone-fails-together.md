+++
id = "xia-2026-passes-alone-fails-together"
title = "Passes Alone, Fails Together: Benchmarking Semantic Coordination in Parallel LLM-Agent Development"
source = "Xia, H., Wu, E., Park, Y. Passes Alone, Fails Together: Benchmarking Semantic Coordination in Parallel LLM-Agent Development. arXiv:2609.25396, 2026-09-21. https://arxiv.org/abs/2609.25396"
kind = "preprint"
date = "2026-09-21"
topics = ["state-concurrency-and-recovery", "verification"]
related = ["muku-2026-np-bench-coordination-planner", "advance-execution-parallel-merging"]
+++

# Passes Alone, Fails Together: Benchmarking Semantic Coordination in Parallel LLM-Agent Development

## Scope and currency

- Source date: 2026-09-21.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices B and C.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: the arXiv comment says it was accepted to the 2nd
  Workshop on Explainable and Reliable Software Systems (EXPRESS 2026), as a
  six-page paper, and the HTML full text gives proceedings DOI
  10.1145/3842650.3843171; the review process is not described.
- Stale triggers: the authors' planned study of parallel work before review,
  or messages generated during work rather than after it.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Verification](../TOPICS.md#verification).
- Secondary account: the Advance
  [parallel-merging record](advance/execution/parallel-merging.md#semantic-interference-rates-cannot-be-transferred-between-samples)
  summarizes this paper's tier results; it is a second-hand read of this
  study, not independent evidence, and its figures match the full text.

## Evaluation setup

Shared by the claims below (sections 2 to 4).

- Evaluation target: the combined system (model and harness) producing two
  patches from a shared base commit, then the merge of those patches.
- Interference measure: the count of tests that pass with each patch alone
  but fail with both merged, using the same combined test set in every
  condition and discarding agents' test edits. A pair counts only if each
  patch passes its own task's tests.
- Tiers: synthetic tasks on four added helpers (8 trials per setting);
  417 pairs of merged Django pull requests that merge cleanly from a
  validated shared base (834 runs); and 36 constructed tasks applying a
  scripted rename, required argument or return-type change to 12 real Django
  helpers (3 trials each, 108 runs per condition).
- Models and harnesses: a GPT-5-class model with mini-swe-agent and with
  OpenHands on mined pairs; GPT-5.5 on the constructed tier and a synthetic
  check.
- Communication condition: a template message of about 130 tokens describing
  the other worker's completed change. The authors call it an oracle; it is
  generated from the known transformation.
- Not reported: cost, human effort, confidence intervals.
- Source quality: limited. The grading procedure is careful and was
  corrected when it produced false interference (section 4), but samples per
  helper are small and the constructed tier is designed to break. Authors are
  at the University of Illinois Urbana-Champaign and Columbia University;
  acknowledged support includes compute or funding from Microsoft, Amazon and
  others; no product interest is stated.
- Artifacts and reproduction: benchmark code at
  github.com/illinoisdata/STALE-bench (not run). Independent reproduction:
  unknown.

## Evidence

### Mined, reviewed pull-request pairs showed almost no interference

- Author's claim, source and locator: after the grading correction, 1 of 834
  runs on 417 validated Django pairs showed interference, with one newly
  failing test; the human patches also merged without gold-test failures
  (section 4, "Mined PR Tier"). On the most strongly coupled pairs, GPT-5.5
  showed none in 72 runs.
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: reviewed history. The authors suggest development and review
  had already made these patches compatible, so mined history is a poor source
  of unresolved interference; this is their interpretation.
- Limitations and unknowns: missing evidence of interference in reviewed
  history is not evidence that parallel agents rarely interfere before review.
- Relations: none.

### Constructed interface changes on real Django helpers caused interference in 97% of runs

- Author's claim, source and locator: when one patch renamed a helper, added
  a required argument or changed its return type, and the agent wrote a
  caller without seeing that change, 105 of 108 runs merged cleanly as text
  but failed the hidden tests, on all 12 helpers (section 4; appendix C,
  table 2). In the synthetic tier, blind wrappers failed on every changed
  helper for renames and required arguments.
- Evidence and conditions: GPT-5.5; three trials per helper and mechanism.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: demonstrates the failure mechanism. The authors state the
  rate "does not estimate how often these problems occur in practice".
- Limitations and unknowns: scripted breaking changes; the agent is told to
  call the selected helper.
- Relations: none.

### A message describing the completed change recovered 82% of constructed runs

- Author's claim, source and locator: with the oracle message, 89 of 108
  constructed runs passed after merging (82%), 93% among those that merged
  cleanly; recovery was lowest for required-argument changes, where the agent
  sometimes edited the helper and created a textual conflict, and per helper
  ranged from 3 of 9 to 9 of 9 (appendix C, table 2). In the synthetic tier,
  mean interference fell from 2.50 to 0.04.
- Evidence and conditions: messages describe the finished change, not plans
  or partial work.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: an upper bound on what complete, timely information can do;
  messages produced during parallel work are untested.
- Limitations and unknowns: the message is generated from the known
  transformation, so it is complete and accurate by construction; three
  trials per helper and mechanism.
- Relations: none.

### Grading patches on different test sets produced false interference

- Author's claim, source and locator: an initial grading procedure ran each
  patch on its own task's tests but the merge on both tasks' tests, and let
  agents' test edits through; both inflated interference, and nearly all of
  it disappeared after correction (section 4, figure 4).
- Evidence and conditions: the mined tier.
- Source quality and rationale: limited; a methods observation.
- Independent reproduction: unknown.
- Applicability: any check that compares a merged result with its parts.
- Limitations and unknowns: none further.
- Relations: none.

## Findings

Patches that each pass can fail together after a clean textual merge when
one changes an interface the other uses: this happened in 105 of 108
constructed runs on real helpers. Reviewed pull-request history showed almost
none, which says little about unreviewed parallel agent work. A complete
description of the finished change recovered most constructed runs. How
often this happens among parallel agents in practice is unknown.
