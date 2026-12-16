# Which parts of specification workflows are worth keeping?

## Best-supported answer

An agreed outcome and evidence that the change meets it are worth testing
separately from the steps used to write a specification. One team kept both
when it [retired its pipeline](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence).
Another reported [easier handoffs with persistent project state](../library/li-batra-2026-asana-spec-driven.md#asana-used-persistent-state-and-scripts-for-handoffs).
Neither compared a short brief and a full pipeline on matched production
work. The evidence supports neither requiring every stage nor removing them all.

## Scope and currency

- Outcome measure: accepted changes that meet agreed requirements, including
  review effort and cost. No linked source measures that trade-off; exercise
  test passes and workflow uptake are proxies.

Checked 2026-12-15 for [intent](../TOPICS.md#intent),
[verification](../TOPICS.md#verification), and [the landscape](../TOPICS.md#the-landscape).
The sources cover Python exercises with Spec Kit-style stages, internal
workflows at Asana (about three months of use, dates unknown) and Alludium
(October 2025 to October 2026), and one October 2025 OpenSpec archive
incident. Models and tool versions differ or are unstated. Revisit after a
production comparison, a change in the archive mechanism, or evidence about
quality after a team retires its workflow.

## Sources and dependencies

Asana and Alludium describe different internal workflows, not independent
trials of the same tool. A matched exercise study tests staging against a
single call. OpenSpec's historical incident concerns archive merging, not the value
of writing a spec. A later fix report is not a reproduction of the incident.

## Agreement and conflict

**Stages can help on a narrow task.** On 296 matched Python exercise pairs,
[Sacouto et al.](../library/sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost)
report 173 full passes with staging versus 156 with a single call, at 28 times
the tokens and 14.9 times the elapsed time. For one model on hard exercises,
[weighted score rose while full passes fell](../library/sacouto-2026-spec-driven-coding.md#weighted-score-and-full-passes-diverged-for-one-model-and-difficulty).

**Teams can value the record without using every stage.** At Asana,
[review delayed one team's implementation](../library/li-batra-2026-asana-spec-driven.md#review-and-retention-impose-costs).
At Alludium, [none of roughly 100 merged changes used the full workflow](../library/ocallaghan-2026-retiring-spec-pipelines.md#a-lighter-replacement-also-lost-its-full-pipeline).
That measures uptake, not whether those changes would have been better with
more planning. It does not contradict the exercise results.

**Two failures call for different checks.** At Asana,
[the spec, code, and tests shared the same mistaken premise](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design):
two jobs could race and create duplicates. In [OpenSpec's archive incident](../library/openspec-2025-archive-overwrite.md#archiving-concurrent-changes-replaced-earlier-scenarios),
archiving concurrent changes overwrote earlier scenarios. Proposed checks,
untested by these sources: challenge the premise apart from the spec, for
example by asking whether concurrent jobs could duplicate work; and compare
the combined result with every input. Preserving every scenario would not
correct a faulty premise.

## Interpretation and limits

Proposed comparison: give matched changes the same model, tools, written
outcome, and independent acceptance criteria. Vary only the required planning
stages. Include a handoff and concurrent edits. Count missed requirements,
rework, and reviewer time alongside all attempts' costs per accepted change.
If extra stages prevent costly misses, lower uptake alone is a poor reason
to remove them. None of these sources measures that trade-off.

## Open questions

[How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated)

## Revisions

- 2026-12-15: Compared the [public workflow reports](../inbox/2026-12-public-repository-landscape.md#adjacent-workflow-repositories-and-experience)
  with the existing matched exercise study.
- 2026-12-15: named the outcome measure and qualified proxy results.
