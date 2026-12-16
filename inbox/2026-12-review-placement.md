# Does earlier code review change the result?

Follow-up to the [review placement search](review-placement.md) on
2026-12-15. The target was a comparison of feedback during implementation
and at the pull request, with reviewer, tasks and budget held constant.
The second search looked for changes in what the reviewer could see or do.

## Search

Exa `web_search_exa` returned five results per public query. This bounded
pass prioritised primary comparisons and counterexamples, not exhaustive
coverage. Index coverage and ranking effects are unknown. We checked the
curated preprints directly on arXiv. Screening also used Exa's reader for
ACM, cspaper and SBC pages. No claim rests on a search snippet.

Timing (15 hits, including three paths to CRBugBench):

1. `controlled experiment comparing AI code review during implementation before commit versus reviewing pull request after completion, measuring defects caught and missed`
2. `empirical study when to run LLM code review feedback early during coding versus later after merge, same reviewer matched changes effort cost`
3. `null or contrary evidence that earlier AI code review timing does not improve defect detection or reduces effectiveness`

Reviewer information (10 hits, nine distinct URLs):

1. `controlled ablation study LLM code review agent with versus without repository context or tool access measuring precision recall true positives on real pull requests`
2. `controlled comparison reviewer model varied holding code fixed measuring detected real defects true positive rate precision recall false negatives on real commits`

We also revisited the five pull-request studies in the
[original deferrals](review-placement.md#deferred). Two ACM texts were
inaccessible. The arXiv API queries `ti:"SWR-Bench"` and
`all:"RovoDev Code Reviewer"` (start 0, maximum 10 each) each located one
preprint. We did not verify equivalence to the published texts.

## Dispositions

### Curated

- [Yang et al.](https://arxiv.org/abs/2610.13668v1) —
  [CRBugBench](../library/code-review/yang-2026-crbugbench.md) compares
  recovery of bugs discovered before and after merge, not feedback timing.
- [Luo et al.](https://arxiv.org/abs/2611.31316v1) —
  [implementation history](../library/code-review/luo-2026-trajectory-informed-review.md)
  raised reference recall at higher cost when presented as a map.
- [Tufano et al.](https://arxiv.org/abs/2411.11401v3) —
  [assisted inspection](../library/code-review/tufano-2024-assisted-review.md)
  gave the same median detection as manual review. The
  [conference report](https://doi.org/10.1109/icse55347.2025.00060)
  concerns the same study; its full text was unavailable.
- [Tantithamthavorn et al.](https://arxiv.org/abs/2601.01129v2) —
  [RovoDev](../library/code-review/tantithamthavorn-2026-rovodev.md)
  distinguishes changes to lines from confirmed fixes. The author text
  resolves the earlier reliance on a summary of the
  [ACM publication](https://doi.org/10.1145/3786583.3786851).
- [Kumar](https://arxiv.org/abs/2603.26130v1) —
  [SWE-PRBench](../library/code-review/kumar-2026-swe-prbench.md)
  resolves the earlier authorship question and shows lower composite
  scores with added context on a subset of the corpus.
- [Zhang et al.](https://arxiv.org/abs/2601.19494v3) —
  [AACR-Bench](../library/code-review/zhang-2026-aacr-bench.md)
  contrasts comment precision with coverage within one model.

### Timing search: duplicates and exclusions

- [Di Biase et al.](https://doi.org/10.7717/peerj-cs.193) — duplicate
  [decomposition experiment](../library/code-review/di-biase-2019-change-decomposition.md).
- [Proactive IDE assistance](https://doi.org/10.1145/3742413.3789148)
  and [automated fixes](https://doi.org/10.1145/3803437.3805217) — deferred;
  engagement and fixes after review are different interventions.
- [Pre- versus post-commit review](https://doi.org/10.1145/2904354.2904362)
  and [journal report](https://doi.org/10.1002/smr.1865) — excluded from
  the agent comparison: human process simulation, not a trial. The journal
  full text was inaccessible.
- [Adoption eras](https://cspaper.org/openprint/20260720.0010v1.pdf) and
  [interaction modes](https://doi.org/10.1109/esem64174.2025.00013) —
  deferred; neither isolates feedback timing on matched changes.
- [Olewicki et al.](https://doi.org/10.1109/tse.2026.3663093) — deferred;
  primary results not verified.

### Reviewer information and earlier deferrals

- [Beyond More Context](https://cbsoft.sbc.org.br/2026/data/papers/workshops/Beyond%20More%20Context%20Evaluating%20Static%20and%20Agent-Based%20Repository%20Context%20in%20LLM-Based%20Code%20Review.pdf)
  — excluded; predicts merge, not defect detection.
- [DREA](https://arxiv.org/abs/2607.13439v1) and
  [contextual bias](https://arxiv.org/abs/2603.18740v2) (two hits for
  the latter) — deferred; specialized security evaluations, not general
  review timing.
- [CR-Bench](https://arxiv.org/abs/2603.11078v1),
  [its successor](https://arxiv.org/abs/2611.02566v1) and
  [Bigger Isn't Always Better](https://arxiv.org/abs/2606.15689) —
  deferred; model and harness comparisons without a timing intervention.
- [MCR-Bench](https://doi.org/10.1145/3832219)
  ([preprint](https://arxiv.org/abs/2608.27442v1)) — deferred;
  tracking defects between rounds is distinct from moving the review.
- [SWR-Bench](https://doi.org/10.1145/3808144)
  ([preprint](https://arxiv.org/abs/2509.01494v2)) — deferred;
  review methods vary together and the false-positive analysis was not
  fully checked.
- [Ericsson](https://arxiv.org/abs/2507.19115v2) and
  [Meta RADAR](https://arxiv.org/abs/2605.30208v2) — deferred;
  developer ratings and selective automation do not compare the same
  reviewer at two checkpoints.

## Knowledge changes

The [placement comparison](../syntheses/review-placement.md) separates
bug discovery, reviewer information and feedback timing. The
[human judgment comparison](../syntheses/human-judgment-with-agents.md)
adds assisted inspection. The [placement question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent)
remains open: no matched timing trial surfaced. The
[worked example](../examples/verification/README.md#what-if-the-code-changes-after-review)
separates an outdated verdict from an untested timing hypothesis.
Existing glossary terms cover these distinctions.
