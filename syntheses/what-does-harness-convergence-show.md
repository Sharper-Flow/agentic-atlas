# What do existing harnesses converge on, and what does that not show?

Scope: what shipped coding harnesses and multi-agent systems build, and
what vendors report from running them, as a guide to which designs to
examine. Judged by what was built and what was measured, not by
popularity.

## Best-supported answer

Existing harnesses agree on several designs, but no curated source shows
that the shared designs produce better accepted changes. At July 2026 pins,
none of eleven harnesses imported an agent framework or retrieved code by
embeddings, most loaded skill bodies only on demand, and several large ones
shipped no OS-level isolation
([Barbaste et al.](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md#no-studied-harness-imports-an-agent-framework-or-retrieves-code-by-embeddings)).
That study read code and ran nothing. The one vendor report of large
multi-agent runs reported output size and passing CI, and one merged change
with no stated acceptance criteria
([Cursor](../library/the-landscape/lin-2026-cursor-scaling-agents.md#cursor-reports-week-long-runs-producing-large-codebases-only-one-result-is-reported-as-merged)),
and outside checks found the browser ran with glitches
([Willison](../library/the-landscape/willison-2026-fastrender-build.md#the-browser-built-and-rendered-pages-with-visible-glitches-after-build-instructions-were-added))
and rated its maintainability in the bottom 5% of one vendor's benchmark
([SIG](../library/the-landscape/heijstek-2026-fastrender-maintainability.md#static-analysis-rated-fastrender-13-of-5-stars-for-maintainability)).
A tool's documentation can also differ from what it runs: Gas Town's README
describes a batch-then-bisect merge queue whose code has no caller outside
tests at the commit read
([Gas Town](../library/the-landscape/gastown-2026-source-reading.md#the-batch-then-bisect-merge-queue-is-documented-as-active-but-has-no-caller-outside-tests)).

## Scope and currency

- Last checked: 2026-12-15.
- Version and scope: eleven harnesses at July 2026 pins; Cursor's January
  2026 internal runs and two outside checks of their browser; Gas Town at a
  November 2026 commit.
- Revisit triggers: a head-to-head study of harness designs on a shared
  task set with accepted outcomes; a later edition of the source study; a
  measured comparison of merge-queue strategies for agent branches.

## Sources and dependencies

- One source-code study, one vendor blog post, two outside checks of the
  vendor's output and one source reading. Only Cursor's post comes from a
  studied system's maker; both outside checks concern one artifact, and
  SIG sells the analysis product it used.
- The source study was itself written with Claude Code's help and read
  Claude Code from a circulated snapshot, not a release.
- Main's [Advance harness comparison](../library/advance/harness/comparison.md)
  and [OpenCode v2.5.1 reading](../library/opencode-v2-5-1-source.md) read
  later OpenCode releases than the study's v1.17.18.

## Agreement and conflict

- Isolation: the source study and the Advance comparison independently
  found no OS-level sandbox in OpenCode, on different releases.
- Output versus acceptance: Cursor reports size, CI and one merge; the
  outside checks report that the browser ran with glitches and was hard to
  maintain. They
  measure different things and do not contradict each other.
- Documentation versus code: Gas Town's README, changelog and design notes
  disagree with each other and with the wiring about its merge queue.

## Interpretation and limits

- Inference: convergence shows what builders chose under their own
  constraints; it is weak evidence of what works, because the studied
  systems also imitate each other (the source study traces Codex and
  OpenHands adopting Claude Code formats within one quarter).
- Inference: absence of embedding retrieval in shipped harnesses is not a
  measured result against graph or embedding retrieval; it leaves that
  question to studies that measure retrieval outcomes.
- Inference: claims about a tool's behavior should be checked against its
  code at a pinned commit, since Gas Town's documentation drifted from its
  wiring; that is one case, not a measured rate.
- What would change this: a shared-task comparison of harness designs that
  measures accepted changes and total cost.

## Open questions

- [Does convergence among production harnesses indicate which designs work?](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work)

## Revisions

- 2026-12-15: created from [the landscape batch 1](../inbox/2026-12-the-landscape-batch-1.md).
