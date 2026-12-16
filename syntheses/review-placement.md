# Where should review sit in an agentic workflow, and what makes it independent?

Scope: review inside the development loop, after a step and before
integration, compared with separate pull-request review. The reviewer may be
a human, the authoring model, another instance of it, or a different model.

## Best-supported answer

Where review should sit is unresolved. No curated source compares review
inside the loop with pull-request review using the same reviewer, changes and
outcome measure. What the evidence does support is narrower. Each bold lead
line below is [Atlas inference](../concepts/glossary.md#atlas-inference) from the linked claims beneath it.

- **Independent feedback can help, but more information alone does not guarantee a better review.**
  - Prompted models that corrected their own reasoning without external
    feedback ended less accurate ([Huang et al.](../library/code-review/huang-2024-llms-cannot-self-correct.md#intrinsic-correction-lowered-final-accuracy-in-the-tested-reasoning-tasks)).
  - A survey abstract says correction works with reliable external feedback
    ([Kamoi et al.](../library/code-review/kamoi-2024-when-llms-self-correct.md#reliable-external-feedback-and-fine-tuning-can-enable-correction)).
  - Islam et al. report that MapCoder's debugging step, which runs code
    against sample cases, had the most significant impact in their ablation
    ([Islam et al.](../library/code-review/islam-2024-mapcoder.md#removing-debugging-reduced-humaneval-performance-in-a-mapcoder-ablation)).
  - Anthropic says a Claude Code subagent is by default the same model, or a
    smaller one, and gives a fresh perspective "but not a smarter answer"
    ([Claude Code](../library/code-review/claude-code-best-practices-review.md#a-fresh-subagent-is-not-necessarily-a-different-or-stronger-model)).
    Atlas inference: a separate context alone is therefore a weaker form of
    independence than external feedback.
  - A same-model verifier in a fresh context that wrote and ran its own
    tests, first from the specification and then with read-only access to
    the code, detected more seeded faults than the
    builder's tests in one small registered study
    ([Sion and April](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)).
    That verifier had both a separate context and executable checks, so it
    does not separate the two; see the
    [independent verification synthesis](independent-verification.md).
  - Richer prompts lowered one benchmark's composite score, while a map of
    implementation history raised another's reference recall; see
    [what information helps a reviewer](#what-information-helps-a-reviewer).
- **Model judges of their own output were not neutral in the tested settings,
  and swapping models did not reliably help.** In summarization, evaluators
  favoured their own generations
  ([Panickssery et al.](../library/code-review/panickssery-2024-self-preference.md#summarization-evaluators-favored-their-own-generations)).
  The only curated code-review comparison of same-model and cross-model
  reviewers is a preprint with no confirmed peer review. On 116 contest tasks, a reviewer that
  could not run tests raised one model's pass rate. Self-review also raised
  it, but by less. The same reviewer setup lowered the other model's pass
  rate when the reviewer was the other model, and left it unchanged under
  self-review. The direct comparison between the two cross-model orderings
  was not significant
  ([Xiang et al.](../library/code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench)).
  In test-based verification of small services, a verifier from another
  provider detected fewer seeded faults than the same-model verifier, with
  provider confounded by capability
  ([Sion and April](../library/verification/sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier)).
  Review also cost money and sometimes broke drafts that had passed
  ([Xiang et al.](../library/code-review/xiang-2026-cross-model-code-review.md#review-added-cost-and-sometimes-regressed-passing-drafts)).
- **Two common arguments for early, small human reviews, a fixed line limit
  and 100-fold late-fix cost, rest on contested evidence.**
  - The 200–400 line limit comes from a vendor report
    ([Cohen](../library/code-review/cohen-2006-cisco-largest-case-study.md#the-cisco-report-recommends-a-200-to-400-line-review-limit)).
    The analysis behind it assumes that true defect density is the same
    across change sizes
    ([chapter](../library/code-review/cohen-cisco-case-study-chapter.md#the-cisco-size-comparison-assumes-constant-underlying-defect-density)).
    An independent critique challenges how it reads its own plot
    ([Aptekar-Cassels](../library/code-review/aptekar-cassels-2017-bogus-code-review-study.md#the-recovered-plot-does-not-establish-the-400-line-limit)).
  - The claim that late fixes often cost 100 times more
    ([Boehm and Basili](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md#the-column-claims-post-delivery-fixes-often-cost-100-times-as-much))
    conflicts with Menzies et al.'s abstract. Across 171 projects, Menzies et
    al. found that issues resolved later did not consistently take more effort
    ([Menzies et al.](../library/code-review/menzies-2017-delayed-issue-effect.md#later-issue-resolution-did-not-consistently-require-more-effort)).
- **Human review does more than find defects, and its quality associations
  depend on who reviews and how.**
  - Defect comments were a minority of sampled Microsoft review comments
    ([Bacchelli and Bird](../library/code-review/bacchelli-bird-2013-modern-code-review.md#defect-comments-were-less-frequent-than-improvement-comments-in-sampled-discussions)).
  - Interviewed Google developers named education, maintaining norms,
    gatekeeping and accident prevention as expectations of review
    ([Sadowski et al.](../library/code-review/sadowski-2018-code-review-at-google.md#review-expectations-include-education-and-norms-as-well-as-defect-prevention)).
  - In regression models of post-release defects, review discussion metrics
    added explanatory power in all studied systems
    ([McIntosh et al.](../library/code-review/mcintosh-2016-review-practices-software-quality.md#discussion-metrics-contributed-explanatory-power-in-all-studied-systems)),
    whereas [review coverage](../concepts/glossary.md#review-coverage) did so in only two of four releases
    ([coverage](../library/code-review/mcintosh-2016-review-practices-software-quality.md#review-coverage-alone-did-not-consistently-explain-post-release-defects)).
- **Practitioners describe varying inspection with available oracles and
  criticality, not a measured replacement for review.**
  [Lesse](../library/verification/lesse-2026-how-anthropic-builds-software.md#anthropic-shadowed-its-rust-api-against-the-existing-python-api)
  estimates close inspection of roughly 20% of generated Rust in a migration
  shadowed against a Python service. That comparison checks observed traffic,
  not unseen cases or errors shared by both implementations.
  [Hashimoto](../library/verification/hashimoto-2026-great-engineer-ai-era.md#hashimoto-varies-code-review-by-specification-verification-and-criticality)
  reports reading little of bindings checkable against a reviewed reference,
  while reviewing all changes to the critical low-level implementation.
  [Wu and Shihipar](../library/verification/wu-shihipar-2026-claude-code-fireside.md#anthropic-reports-staged-removal-of-manual-review-for-outer-layer-changes)
  describe critical-area code owners, automated review of outer layers and
  incident-derived evaluations. These firsthand accounts suggest bounded
  outcome checks can inform inspection intensity, but do not compare missed
  defects or establish equivalence to line-by-line review.
- **When someone discovered a bug is not when the agent reviewed the code.**
  - [CRBugBench](../library/code-review/yang-2026-crbugbench.md#the-agent-recovered-fewer-bugs-first-found-after-merge)
    ran the agent on the introducing change in both groups. In its first
    five findings, Claude Opus 5 recovered 79.6% of targets found by people
    before merge and 64.2% of those traced back from later fixes. The
    difference describes two samples of bugs, not two placements of review.
  - Giving human reviewers ChatGPT comments before inspection produced
    [the same median detection of injected issues](../library/code-review/tufano-2024-assisted-review.md#median-detection-was-50-with-or-without-upfront-chatgpt-comments)
    as starting from scratch (50%). This tests assistance during review,
    not whether authors should receive comments while coding.
- **Faster pull requests and changed lines do not establish better defect detection.**
  - A randomized Google rollout of a best-practice commenter found no
    significant change in review time or iterations
    ([Vijayvergiya et al.](../library/code-review/vijayvergiya-2024-autocommenter.md#the-randomized-rollout-detected-no-significant-change-in-review-time-or-iterations)).
  - Developers rejected 56.3% of the CodeRabbit comments they replied to
    ([Lin et al.](../library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md#among-replied-to-comments-developers-rejected-more-than-half)).
  - At Atlassian, pull requests with RovoDev comments had a
    [shorter median cycle time](../library/code-review/tantithamthavorn-2026-rovodev.md#pull-requests-with-automated-comments-had-shorter-median-cycle-times).
    The groups were not randomized. A [change to a commented line](../library/code-review/tantithamthavorn-2026-rovodev.md#a-line-changed-after-3870-of-automated-comments)
    need not be a fix. None of these three comparisons measures defects
    caught or missed against a baseline.

## What information helps a reviewer?

The answer depends on what the reviewer receives and what counts as success.

- [Charoenwet et al.](../library/code-review/charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision)
  compared different systems on 362 historical changes. Two terminal
  reviewers exceeded the static reviewers' range for matching human
  comments, one fell within it and one below. Models, prompts and access
  varied together. This does not isolate the benefit of tools.
- [AACR-Bench](../library/code-review/zhang-2026-aacr-bench.md#agent-review-traded-recall-for-precision-with-claude-sonnet-45)
  shows why both denominators matter. With Sonnet 4.5, agent mode raised
  the share of comments matching the reference from 8.70% to 39.90% but
  reduced the share of reference issues covered from 42.86% to 10.10%.
- [SWE-PRBench](../library/code-review/kumar-2026-swe-prbench.md#the-richer-prompts-scored-lower-on-the-100-request-sample)
  reports lower composite scores with richer prompts. In contrast,
  [Luo et al.](../library/code-review/luo-2026-trajectory-informed-review.md#a-map-of-implementation-evidence-raised-mean-reference-recall-at-higher-cost)
  raised mean recall from 23.03% to 30.35% by mapping implementation
  evidence for the final reviewer, at higher estimated API cost. Giving
  access to raw history helped in only four of six configurations.

These are not opposing estimates of one effect. A composite against human
feedback, recall against synthetic comments and recovery of known bugs
answer different questions. None measures how authors act on earlier feedback.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: Defects caught before merge, missed defects and review
  effort judge review placement. Linked studies measure detection in scoped
  experiments and benchmark reference matches; none compares placements on
  the same changes and reviewer.
- Version and scope:
  - Human studies cover industry and open-source projects and a controlled
    experiment with professional developers reviewing small programs.
  - Model studies cover GPT-3.5 to GPT-4-era reasoning and summarization
    benchmarks and competitive-programming problems.
  - The cross-model preprint uses 2026 frontier models.
  - Pull-request evidence includes Google, CodeRabbit, Atlassian and
    benchmark replays of repository changes.
  - Practitioner accounts describe review in real repositories without
    controlled comparisons or measured missed-defect rates.
- Revisit triggers: a controlled comparison of [review placements](../concepts/glossary.md#review-placement); a study that
  varies reviewer model, context or tool access on real repository changes and
  measures missed defects; new model generations, which may change
  [self-correction](../concepts/glossary.md#self-correction) results.

## Sources and dependencies

The [original search](../inbox/review-placement.md) and
[placement follow-up](../inbox/2026-12-review-placement.md) document
queries and dispositions. Charoenwet and the RovoDev authors share
contributors and a product, but the benchmark and deployment measure
different outcomes. Overlap in individual changes is unknown.
Two Cisco records report [one study](../concepts/glossary.md#shared-study-or-run);
count it once. The Aptekar-Cassels post reanalyses that study's published
figure and is not an independent study. The McIntosh record extends an
MSR 2014 paper by the same authors. Kamoi et al. is a survey, so its
conclusions may rest partly on studies such as Huang et al.

## Agreement and conflict

- **Size.** Baum et al. found higher detection on small changes in an
  experiment
  ([record](../library/code-review/baum-2019-working-memory-change-ordering.md#small-changes-had-higher-defect-detection-in-the-experiment)).
  Splitting one change in di Biase et al. reduced false positives but did not
  change the defects found
  ([record](../library/code-review/di-biase-2019-change-decomposition.md#decomposing-one-change-reduced-false-positives-but-not-detected-defects)).
  The two experiments compare different things, distinct changes versus one
  change split up, so they qualify each other rather than conflict.
- **Cost of late fixes.** Boehm and Basili compare finding and fixing costs
  after delivery with requirements and design. Menzies et al. measure the
  effort to resolve issues by phase. The two results conflict for overlapping
  claims about escalation, but their measures differ, and this batch read
  Menzies et al. only at abstract level.
- **Reviewer count.** Rigby and Bird report a median of two reviewers across
  their projects
  ([record](../library/code-review/rigby-bird-2013-convergent-review-practices.md#median-participation-was-two-reviewers-across-studied-projects));
  Google's median was one
  ([record](../library/code-review/sadowski-2018-code-review-at-google.md#google-changes-had-a-median-of-one-reviewer)).
  Rigby and Bird call two reviewers optimal, citing earlier inspection
  studies; their own data count participants and do not test detection by
  reviewer count
  ([record](../library/code-review/rigby-bird-2013-convergent-review-practices.md#the-authors-call-two-reviewers-optimal-citing-earlier-inspection-studies)).
  Neither paper's measurements show an optimal count.
- **Feedback.** These results support the existing
  [feedback and acceptance](feedback-and-acceptance.md) synthesis: a check
  helps when it reaches the agent and can distinguish right behavior from
  wrong. In a related [multi-agent failure study](../library/charcoal/18-multi-agent-failures.md#prompts-and-review-cycles-had-mixed-effects),
  the authors call the effects of a ChatDev topology with a review-completion
  gate modest and variable; the topology bundled other changes.

## Interpretation and limits

This section is Atlas inference, not a source claim.

- For agent workflows, the evidence points to what a reviewer can see and run
  more than to where it sits. A reviewer inside the loop that executes tests
  or checks the change against an independent specification has external
  signal. A reviewer that only reads a diff in a fresh context with the same
  model has less, and may share the author's blind spots. A pull-request
  review by people adds what the human studies associate with review:
  discussion, expertise and shared knowledge. Those are partly different jobs.
- Do not justify early review mainly by a cost-escalation curve or a fixed
  line limit; both rest on contested evidence. Measured reasons are weaker but
  better grounded: higher detection on small changes in one experiment, which
  a decomposition experiment qualifies, and associations between discussion,
  expertise and defects.
- Human working-memory and fatigue findings may not transfer to model
  reviewers. The [context comparisons](#what-information-helps-a-reviewer)
  do not isolate length from content or how reviewers retrieve it.
- A [synthetic replay](../examples/verification/README.md#what-if-the-code-changes-after-review)
  shows how an earlier verdict can become stale. An early review followed
  by a fresh check is not the same as reusing the original approval.
- What would change this answer: a matched comparison of the same reviewer
  inside the loop and at the pull request, with missed defects measured; or
  evidence that a different reviewer model reliably beats the same model on
  real repository changes.

## Open questions

[Where should review sit in an agentic development workflow, and what makes it independent?](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent)
remains open. It sits under the broader question
[How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-14: created from the [review placement batch](../inbox/review-placement.md).
- 2026-12-15: added the fresh-context and other-provider verifier results from
  [verification batch 1](../inbox/2026-12-verification-batch-1.md).
- 2026-12-15: distinguished feedback timing, reviewer information and bug
  discovery in the [placement follow-up](../inbox/2026-12-review-placement.md).
