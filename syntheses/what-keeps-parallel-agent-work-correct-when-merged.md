# What keeps parallel agent work correct when it is merged?

Scope: several coding agents changing one repository at the same time, and
how their separate results are integrated; plus how a fresh session picks up
work left by an earlier one.

## Best-supported answer

A clean textual merge does not establish that combined work is correct, and
disjoint file sets do not establish that it will merge cleanly. In
constructed tasks on real Django helpers, patches that each passed their own
tests failed hidden tests together in 105 of 108 runs after merging without
textual conflict
([Xia et al.](../library/xia-2026-passes-alone-fails-together.md#constructed-interface-changes-on-real-django-helpers-caused-interference-in-97-of-runs)).
Among agent pull requests, 47.3% of textual conflicts in a stratified sample
came from pairs with no authored file in common
([Subramanian et al.](../library/subramanian-2026-mergegym-lineage.md#nearly-half-of-textual-conflicts-occurred-between-pull-requests-with-disjoint-authored-files)).
What helped in the studies that tested it: separate worktrees with
test-gated merges, which scored higher than a shared workspace under the same
manager for one model on unit tests and a model-judged benchmark, without
reported uncertainty
([Geng and Neubig](../library/geng-2026-caid-asynchronous-swe-agents.md#separate-worktrees-beat-a-shared-workspace-with-the-same-manager)),
and exact information about the concurrent change, given after it was
finished or before work began
([Xia et al.](../library/xia-2026-passes-alone-fails-together.md#a-message-describing-the-completed-change-recovered-82-of-constructed-runs);
[Muku](../library/muku-2026-np-bench-coordination-planner.md#given-exact-contract-changes-up-front-live-agents-integrated-a-breaking-change-that-both-baselines-missed)).
How often interference happens among parallel agents before review is
unknown.
For hand-over between sessions, one controlled study in synthetic worlds
found that a chain of short notes lost 19% to 48% of the gain one agent
with its own history had over an agent with no hand-over, that for two of three
models most of this loss came
from writing each note from the previous note, and that giving the note's writer the full record
regained most of it
([Liu](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none));
the study does not test this on software work.

## Scope and currency

- Last checked: 2026-12-17 against the linked Atlas notes.
- Outcome measure: correctly integrated, accepted changes after parallel work.
  No linked study measures accepted changes; merge conflicts, test and
  model-judged scores, and synthetic hand-over retention are proxies.
- Version and scope: a GPT-5-class model with mini-swe-agent and OpenHands,
  and GPT-5.5, on Django; Claude Opus 4.8, Claude Haiku 4.5 and GPT-5-Codex in
  the NP-Bench harness; Claude Sonnet 4.5, GLM 4.7 and MiniMax 2.5 on the
  OpenHands SDK (CAID); agent pull requests from the AIDev data set; Claude
  Opus 4.5 on the Claude Agent SDK for session hand-over; six GPT and
   DeepSeek models in synthetic text worlds for hand-over notes; and an
   Advance summary of human-team merge research.
- Revisit triggers: execution records of parallel agents before review;
  messages generated during work rather than after it; build or test
  checkers in place of text-only merge checks; a measured comparison of
  resuming from a transcript against resuming from repository state.

## Sources and dependencies

- Four independent runs on parallel work: Xia et al., Muku, Subramanian et
  al. and Geng and Neubig. Xia et al. cite earlier conflict-detection work
  (Brun et al.); none shares data with another.
- One practitioner report on session hand-over (Young, Anthropic), with no
  measurements, and one controlled study of hand-over notes in synthetic
  worlds (Liu), with no released code.
- Advance's Brun et al. account is a secondary summary of human-team work,
  not an independent agent study.
- The [context resets synthesis](do-context-resets-help-long-running-agents.md)
  covers when to clear an agent's context and what is carried over; Liu
  bears on both.
- Muku built and evaluates the system under test; Geng and Neubig evaluate on
  an SDK one of them co-founded a company around, with both arms on it.

## Agreement and conflict

- **Clean text is not correct code.** Xia et al. show the mechanism with
  scripted breaking changes (105 of 108 runs) and almost none in 834 runs on
  reviewed pull-request pairs; the authors say neither figure estimates the
  real rate. Subramanian et al. measure only textual conflicts and say a
  clean merge "does not imply build success, passing tests, semantic
  compatibility".
- **Human-team evidence has an unclear denominator.** [Advance](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
  summarizes Brun et al. as reporting that one third of textually clean
  merges broke a build or tests. Its breakdown of 5,355 merges across three
  systems does not establish that denominator. The methods and data were not
  independently checked, and this human-team report supplies no agent rate.
- **Disjoint scopes are a conditional guarantee.** Muku's planner removes
  structural conflicts in simulation when declared scopes are accurate and
  ordered, with scopes written by hand. Subramanian et al. show disjoint
  authored files still conflict when branches start from different bases
  ([qualification](../library/subramanian-2026-mergegym-lineage.md#nearly-half-of-textual-conflicts-occurred-between-pull-requests-with-disjoint-authored-files)).
  Both can hold: the guarantee needs a common base as well as disjoint files.
- **Information about the other change.** A complete message after the
  change brought 82% of constructed runs to a passing merged test result
  (Xia et al.); an exact contract change given up front took clean-tree success
  (conflict-free merge and passing acceptance check) from 0 to 15 of 15, 5 of 5
  and 3 of 5 for three models, while a vague warning did nothing (Muku).
  These are independent runs that agree in direction; both supply complete,
  accurate information, and neither tests messages agents write mid-work.
- **Isolation and cost.** CAID's worktrees scored higher than a shared workspace
  on unit tests and a model-judged benchmark for one model
  (59.1 against 56.1, 63.3 against 55.5; the
  shared workspace used more iterations, and costs were not reported for this
  comparison), and CAID's
  gains over a single agent were significant in five of six comparisons, at
  higher cost and longer runtime in all six. Subramanian et al. find the exact merge
  check costs a median 0.02 seconds, so predicting conflicts only pays when
  the check is expensive.
- **Hand-over between sessions.** Young reports resuming from git history, a
  progress file and a feature list after compaction alone failed; Muku
  reports a recorded decision stopped a later session repeating a mistake
  (five seeds per model). Neither compares this with resuming from a
  transcript. Liu's controlled study in synthetic worlds does compare
  hand-over forms: a fresh agent given the full record did about as well as
  the agent that lived the history, while
  writing each note from the previous note caused most of the hand-over
  loss for two of three models (40% for the third), and a note written from the record regained 70% to 82% of the loss
  for two models on their ten highest-loss worlds
  ([Liu](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none)).
  That qualifies a progress file rewritten each session from itself, but
  does not test Young's design or software work.

## Interpretation and limits

Inference, not a source claim: the evidence points to three separate checks,
each covering a property the others miss. A textual merge check is cheap and
exact for mergeability; tests on the combined result catch interface breaks
the merge misses; and specific, complete information about concurrent
changes prevents many of those breaks before they happen. The samples are
small, two studies construct their failures deliberately, none reports
accepted changes, and only CAID reports model spend, in an unstated unit. A measured rate of interference
in unreviewed parallel work that is near zero would weaken the case for the
second and third checks.

## Open questions

[How often do parallel coding agents produce changes that pass alone but fail together before review, and what information prevents it?](../questions/questions.md#how-often-do-parallel-coding-agents-produce-changes-that-pass-alone-but-fail-together-before-review-and-what-information-prevents-it)

## Revisions

- 2026-12-15: created from the first State, concurrency and recovery batch.
- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-17: added the qualified human-team merge summary.
