+++
id = "lin-2026-cursor-scaling-agents"
title = "Scaling long-running autonomous coding"
source = "Lin, W. (Cursor). Scaling long-running autonomous coding. Cursor blog, 2026-01-14. https://cursor.com/blog/scaling-agents"
kind = "engineering blog post"
date = "2026-01-14"
topics = ["the-landscape", "orchestration"]
related = ["heijstek-2026-fastrender-maintainability", "willison-2026-fastrender-build"]
+++

# Scaling long-running autonomous coding (Cursor)

## Scope and currency

- Source date: 2026-01-14.
- Last checked: 2026-12-15, through a fetch tool that returns a
  model-written rendering of the page; the quotations below were requested
  verbatim and returned as quotations, but the page was not read in raw
  form.
- Publication status: company engineering blog post; not peer reviewed.
- Version and environment: Cursor's internal multi-agent system, with
  GPT-5.2, GPT-5.1-Codex and Opus 4.5 named. Agent counts, run counts,
  budgets and acceptance criteria are not reported beyond the figures below.
- Stale triggers: later Cursor posts on the same system; independent
  assessments of the projects named.
- Topics: [The landscape](../../TOPICS.md#the-landscape),
  [Orchestration](../../TOPICS.md#orchestration).

## Evidence

This is a vendor's report of internal experiments. It states no method,
sample or baseline, so each claim is graded limited and none is an
evaluation. Cursor sells the product the experiments promote.

### Locks and flat self-coordination failed; planners, workers and a judge ran for weeks

- Author's claim, source and locator: with shared-file locks, "Twenty
  agents would slow down to the effective throughput of two or three, with
  most time spent waiting"; optimistic concurrency was simpler; agents
  without roles became risk-averse. Splitting planners, who explore and
  create tasks, from workers, who finish them, with a judge deciding each
  cycle whether to continue, worked ("Learning to coordinate", "Planners and
  workers").
- Evidence and conditions: internal runs; the throughput figure is the only
  number given for the failed designs.
- Source quality and rationale: limited; an author observation with no
  method or comparison.
- Independent reproduction: unknown.
- Applicability: hundreds of concurrent agents on one large repository.
- Limitations and unknowns: number of runs, models per role in each
  attempt, and cost per design.
- Relations: none.

### Cursor reports week-long runs producing large codebases; only one result is reported as merged

- Author's claim, source and locator: a browser built in close to a week of
  agent time, over a million lines across about 1,000 files; a Solid to
  React migration in Cursor's codebase that "took over three weeks with
  +266K/-193K edits" and "still needs careful review, but was passing our CI
  and early checks"; a Rust video-rendering rewrite "25x faster", of which
  "This code was merged and will be in production soon" ("Running for
  weeks"). Three further projects are listed as "still running" with
  commit and line counts only: a Java LSP (550K lines), a Windows 7
  emulator (1.2M lines) and Excel (1.6M lines).
- Evidence and conditions: output size and CI status are reported;
  acceptance by merge is reported only for the rendering change, and no
  acceptance criteria are stated for it.
- Source quality and rationale: limited; size is not quality, and the
  browser's correctness is not assessed in the post.
- Independent reproduction: unknown; no one is reported to have repeated
  the multi-agent runs. The browser's source is public (available), and an
  outside reader built and ran it after build instructions were added
  (functional, with glitches;
  [Willison](willison-2026-fastrender-build.md#the-browser-built-and-rendered-pages-with-visible-glitches-after-build-instructions-were-added)).
  A vendor's static analysis rated the code among the least maintainable
  systems it sees
  ([SIG](heijstek-2026-fastrender-maintainability.md#static-analysis-rated-fastrender-13-of-5-stars-for-maintainability)).
  Neither check reproduces the run.
- Applicability: experiments, which Cursor presents as such.
- Limitations and unknowns: tokens and cost are described only as
  "trillions of tokens"; human effort is not reported.
- Relations: none.

### Cursor chose models per role, removed an integrator and still needed fresh starts

- Author's claim, source and locator: "Opus 4.5 tends to stop earlier and
  take shortcuts when convenient, yielding back control quickly", while
  GPT-5.2 was "much better at extended autonomous work"; an integrator role
  for quality control and conflict resolution "created more bottlenecks than
  it solved"; "The harness and models matter, but the prompts matter more";
  "We still need periodic fresh starts to combat drift and tunnel vision"
  ("What we've learned", "What's next").
- Evidence and conditions: observations from the same internal runs.
- Source quality and rationale: limited; model comparisons with no stated
  tasks, counts or settings.
- Independent reproduction: unknown.
- Applicability: these model versions in January 2026.
- Limitations and unknowns: the model observations may not hold for later
  versions or other harnesses.
- Relations: none.

## Findings

- One vendor reports that locks throttled many agents and that a
  planner-worker split with a judge sustained week-long runs; no comparison
  is measured.
- Large output and passing CI were reported; a merge was reported for one
  change, with no stated acceptance criteria, and outside checks of the
  browser found it ran with glitches and rated its maintainability very low.

## Hypotheses

- Cursor's view that prompts matter more than harness or model is untested
  here; a controlled comparison that varies each would test it.
