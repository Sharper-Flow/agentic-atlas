# Cost and models

[Subject map](../TOPICS.md#cost-and-models) — How do budgets, model choice and system design interact?

Start with [accepted outcomes versus passing checks](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks) and the [human-supervision synthesis](../syntheses/human-supervision.md). The latter does not establish a delegation threshold: the [question of human time per independently accepted change](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) remains open.

Terms: [Accepted result](../concepts/glossary.md#accepted-result) · [Cost per accepted result](../concepts/glossary.md#cost-per-accepted-result) · [Binding meter](../concepts/glossary.md#binding-meter) · [Harness](../concepts/glossary.md#harness) · [Baseline](../concepts/glossary.md#baseline) · [Peak request context](../concepts/glossary.md#peak-request-context) · [Context reset](../concepts/glossary.md#context-reset) · [Billed cost](../concepts/glossary.md#billed-cost) · [Budget signal](../concepts/glossary.md#budget-signal) · [Model escalation](../concepts/glossary.md#model-escalation)

## Delegation and operator effort

- [Yuan et al.](../library/yuan-2026-when-to-use-subagents.md#task-dependency-structure-conditions-the-delegation-comparison) report mixed conditional-delegation results across models and benchmarks; input and output token counts do not establish billed savings.
- [Ronacher's unattended run](../library/orchestration/ronacher-2026-astra-software-factory.md) estimates API spend but yielded no result its author valued, so cost per accepted result is undefined.
- [Karpathy's map](../library/the-landscape/karpathy-2026-civilization-map.md) reports runtime and remaining subscription quota, not spend attributable to the run.
- [Böckeler's TDD comparison](../library/verification/bockeler-2026-tdd-in-the-agent-loop.md) reports higher counted tokens with TDD; dollar cost and accepted results are unknown.
- [Horthy](../library/intent/horthy-2026-context-engineering.md) advises starting with the strongest model, but reports no cost-per-accepted-result comparison.
- First-hand case: [delegation cutoff and coordination cost](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). One workflow replaced a line-count rule with a scope test. The report does not say how much time, if any, that saved.
- Lesson: [count operator work](../lessons/count-operator-work.md).
- Worked proposals: [delegate or work directly](../patterns/delegation.md#worked-decision-two-independent-documentation-repairs) and [compare cost per accepted result](../patterns/cost-per-accepted-result.md#worked-decision-compare-two-repair-workflows).
- First-hand case: [registry cost](../experiences/concord-registry-cost.md).
- Research: [cross-model review cost and regressions](../library/code-review/xiang-2026-cross-model-code-review.md).
- [CRBugBench](../library/code-review/yang-2026-crbugbench.md) reports cost per bug-detection task; [trajectory-informed review](../library/code-review/luo-2026-trajectory-informed-review.md) estimates API cost per review. Neither measures cost per accepted repair.
- [Terminal agent review](../library/code-review/charoenwet-2026-terminal-agent-review.md#estimated-token-costs-and-phase-allocations-differed-by-reviewer): estimated per-phase token costs differed across reviewers on selected historical tasks; trajectories for CodeRabbit were unavailable, and full cost per accepted change is unknown.
- Synthesis: [delegation and verification](../syntheses/advance-delegation-and-verification.md) separates findings from open questions.
- Research: an Advance report summarizes a study in which a [decision controller raised cost per attempt by 19% without raising the pass rate](../library/advance/briefs/controller-cost.md#a-decision-controller-increased-cost-without-increasing-pass-rate-in-one-test) on 21 Terminal-Bench tasks.
- Research: an Advance survey relays a press account of a support-desk audit in which [forcing review or a specialist subagent raised cost](../library/advance/briefs/decision-ready-evidence.md#forcing-review-or-a-specialist-subagent-raised-cost-in-a-planted-pattern-audit); the task was not coding, and Anthropic called the results illustrative.
- Research: an Advance source check found [no matched comparison of single-writer and multi-writer strategies](../library/advance/briefs/source-verification.md#a-matched-writer-strategy-comparison-remains-missing).
- Proposal: Advance's [unrun evaluation design](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts) counts failed attempts, rework and escalation in cost per accepted result.
- Model choice for checks: [Correlated errors](../library/verification/kim-2025-correlated-errors.md) found that different models often chose the same wrong answer on multiple-choice questions; [TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md#higher-reasoning-effort-raised-mutation-score-at-higher-cost) reports one model's mutation score rising with reasoning effort, from $0.45 to $2.40 per instance.
- Research: [CAID](../library/geng-2026-caid-asynchronous-swe-agents.md) reports higher scores, higher model spend and longer runtime for a manager with parallel engineers than for one agent, under iteration caps rather than matched spend.
- Concord report: [Typed workers and model evidence](../library/concord/typed-workers-and-model-routing.md) distinguishes an accepted worker decision from its model-pinning proposal.
- First-hand case: [parallel sessions moved cost onto one machine](../experiences/host-parallel-load.md), including maintenance that delayed startup.

## Context, tools and task setup

- [omp and OpenCode V2](../syntheses/omp-vs-opencode-v2.md#size-cost-and-outcomes): a matched synthetic first-request proxy and a limited whole-harness benchmark do not establish cost per accepted change.
- [Freehand](../library/the-landscape/zeng-2026-freehand-paper.md#the-45-percent-cost-claim-is-a-ratio-of-setting-means) reports lower list-price benchmark cost against first-party harnesses. Incomplete baseline telemetry, which the authors say understates baseline cost, and the choice of aggregation leave the exact reduction uncertain.
- [One SWE-bench submission](../library/swe-bench-2026-mini-gemini-run.md#call-averages-depend-on-the-denominator-and-missing-attempts): 39.03 recorded calls per suite item or 44.25 per listed attempt. Neither is a price.
- [TokenEconomizer](../library/li-2026-tokeneconomizer.md#early-tasks-could-cost-more-than-the-default): savings over a sequence can hide higher initial costs. [Isolated savings did not add up](../library/li-2026-tokeneconomizer.md#the-combined-saving-was-smaller-than-the-sum-of-isolated-savings) to the measured combined saving.
- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Greenfield context: the first slice](../library/charcoal/03-greenfield-context.md)
- [Jain’s Java experiment](../library/jain-2026-harness-cost.md) reports API-equivalent estimates, not billed cost; [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) compares tokens and elapsed time with a single-call baseline.
- [Vals AI's harness benchmark](../library/vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model) compares stock harness scores and cost per test for fixed models on selected tasks; cost per human-accepted result is unknown.
- [Agent tooling: selection, feedback and exposure cost](../library/charcoal/10-agent-tooling.md)
- OpenAI's [Codex prompting guide](../library/the-landscape/openai-2026-codex-prompting-guide.md#openai-says-the-model-performs-best-with-the-tools-it-was-trained-on) recommends tool formats used in model training; the vendor supplies no measured format comparison.
- The omp maintainer reports that [changing only the edit format](../library/boluk-2026-harness-problem.md) from patch-style diffs to hash-anchored lines moved one model's pass rate from 6.7% to 68.3% on single-file fixes, and that [text images cut compaction input tokens](../library/boluk-2026-snapcompact.md#image-carriers-cut-input-tokens-while-decoding-output-rose-for-some-models), while output tokens rose for one model and fell slightly for another; both are unreproduced author experiments.
- [Charcoal’s tool surface: server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md)
- [Context Rot](../library/hong-2025-context-rot.md)
- Synthesis: [length, position and surrounding material](../syntheses/long-input-position-and-length.md) proposes comparing interventions through accepted outcomes and total cost.
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- [Khatri's small context ablation](../library/khatri-2026-context-ablation.md#context-strategy-did-not-significantly-change-gold-test-pass-rates-in-a-small-sample) did not establish equivalent correctness or cost per accepted result.
- [Dillon and Varanasi](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task) report API cost per reviewer-rated merge-ready task, not actual merges or full acceptance cost, in a confounded eight-task comparison.
- [AX scenario](../library/fu-2026-agent-experience-context-health.md#every-intended-defect-run-processed-more-tokens-than-the-single-clean-run): on one data-analysis task with one run per condition, eleven intended defect runs processed more tokens than the clean run, but processed tokens include cache reads and are not bills or time.
- [Decision Context](../library/decision-governance/vahdat-2026-decision-context.md#the-compiled-rules-used-about-a-tenth-of-the-injected-tokens): compiled rules used about a tenth of the injected tokens of naive retrieval, and capture cost was repaid after about four queries, on the authors' non-coding benchmark.
- Vendor guidance: [Anthropic on feedback, agent cost and stopping](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents).
- Proposal: [capability design costs per accepted result](../patterns/capability-design.md#trade-offs-and-cost-per-accepted-result).
- Worked proposal: [does a tool or skill earn its complexity?](../patterns/capability-design.md#worked-decision-does-a-tool-or-skill-earn-its-complexity)
- Do token-saving add-ons lower the bill? The [cost synthesis](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md#agreement-and-conflict) compares three teams. Source tests: [Zandl on five add-ons](../library/zandl-2026-claude-code-add-ons.md), and JetBrains on [Ponytail](../library/shiryaev-2026-ponytail-claude-code.md), [RTK](../library/shiryaev-2026-rtk-claude-code.md) and [Caveman](../library/shiryaev-2026-caveman-claude-code.md). Only the add-on that made agents write less code showed a repeated saving.
- For context-file cost, see the [scoped research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) and its [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md).
- Research: Advance's context-file recheck summarizes a paired study in which [a root `AGENTS.md` cut runtime but not total tokens](../library/advance/briefs/context-files.md#lower-runtime-did-not-mean-lower-total-tokens-or-proven-correctness); correctness was not measured.
- Measurements: the Advance authors report that [restricting omp's tools cut constructed first-request characters](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters) ([case](../experiences/advance-harness-baseline.md)), and compared four harnesses with [single stub captures](../library/advance/harness/first-requests.md#four-single-stub-captures-measured-main-request-characters). These are character counts, not token cost, model use or task quality.
- Research: Advance's package audit found that [loading an extension added prompt characters without showing task value](../library/advance/harness/package-audit.md#loading-an-extension-did-not-demonstrate-its-task-value), and relays [vendor-reported graph-retrieval savings alongside more retained context](../library/advance/harness/package-audit.md#graph-retrieval-can-trade-lower-reported-cost-for-retained-context).
- Estimated context peaks: Advance's [first](../library/advance/checks/advance-checks-first-walks.md#simulations-expose-joins-between-intent-and-enforcement) and [second](../library/advance/checks/advance-checks-second-walks.md#combined-proposals-introduce-new-contradictions) paper walkthroughs, which share scenarios, and the [design-walk case](../experiences/advance-checks-design-walks.md#outcome-and-cost) estimate context without running a system. Lesson drawn from them: [narrow dependency checks save work but can miss changes in scope](../lessons/advance-scope-changes.md).
- First-hand proposal: Advance's [context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness) defined request measures with illustrative caps, not accepted thresholds.
- Organization and cost: [code cleanliness](../library/trivedi-2026-code-cleanliness-coding-agents.md), [progressive disclosure](../library/cochran-2026-progressive-disclosure-wiki.md) and [RepoRepair](../library/pan-2026-reporepair.md), compared in the [organization synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md).
- Concord report: [Code Mode discovery benchmark](../library/concord/code-mode-benchmark.md) compares scripted request bytes, not model reliability or billing.
- First-hand cases: [Advance's instruction budgets](../experiences/advance-instruction-budget.md) and [Concord's helper standing context](../experiences/concord-standing-load.md) report bytes, lines or tokens, not task outcomes. [Advance's mechanism culls](../experiences/advance-mechanism-culls.md#example-a-duplicate-runtime-hint-was-reverted) include an author's estimate that a duplicate runtime hint cost about 80 tokens per turn.
- [Handoff Debt](../library/kc-budathoki-2026-handoff-debt.md) compares the tokens a successor agent spends under different handoffs.

## Resets and spend

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend): over the same 30 proposals on one task, forgetting gained more and spent less than continuing; matched on proposals, not spend.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) matches budgets in credits, which meter model tokens, not time.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): susceptibility to contrary history varies by model and tracks capability benchmarks only loosely.
- Research: an Advance brief reports that [learned stopping saved tokens with KV-cache forking but cost more under repeated prefilling](../library/advance/briefs/budgets-and-stopping.md#stopping-savings-depend-on-the-serving-regime), on math and science benchmarks.
- Research: Advance reports summarize a preprint in which [per-query generated workflows beat fixed ones at higher cost](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems), and one network-operations team's preprint in which [promoting repeated model steps to rules cut per-incident agent cost](../library/advance/execution/model-slots.md#crystallization-has-an-uncontrolled-operational-precedent) without a controlled comparison.
- First-hand proposal: Advance recommended [strong models by default and cheaper tiers tested per slot](../experiences/advance-execution-design.md#dynamic-route-and-protected-fence); its paper [budget-exhaustion walkthrough](../experiences/advance-checks-walkthrough-cases.md#8-search-investigation-exhausts-its-budget) proposes stopping and recording exhaustion instead of silently downgrading.

## Orchestration structure and cost

See the [orchestration structure synthesis](../syntheses/orchestration-structure.md#agreement-and-conflict). Most measured gains below came with more spend; two harness-search studies are exceptions at run time. None is cost per accepted change.

- [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#the-scaffold-roughly-tripled-cost-but-some-scaffolded-cheaper-models-matched-a-frontier-single-call-at-lower-cost) roughly tripled cost with its scaffold; [OOPMAS](../library/orchestration/cheng-2026-oopmas.md) cost two to eleven times its baseline; [AFlow](../library/orchestration/zhang-2024-aflow.md) reports inference cost without the search; [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md) scored on a utility that includes cost and spent about $7,000 on one run.
- [Attention Tax, Handoff Tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md) matched per-step budgets, not totals.
- Vendor guidance: Anthropic's [dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) warns that workflows often use more tokens and recommends explicit budgets.
- Harness search can cut run-time cost but is costly to search. [AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md#the-frozen-harness-held-its-success-rate-on-swe-bench-verified-with-12-fewer-tokens) held SWE-bench Verified success with 12% fewer tokens than its seed, and [Shah and Kathrotia](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md#gated-module-by-module-evolution-matched-an-unconstrained-rewrite-at-about-a-tenth-of-the-tokens) report a gated harness matching a full rewrite at about a tenth of the tokens on 40 tasks. One [DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md#an-archive-of-self-edited-agents-rose-from-200-to-500-on-a-swe-bench-subset) run cost about USD 22,000, and its authors say higher-performing agents cost more to run; [Meta-Harness](../library/orchestration/lee-2026-meta-harness.md#on-held-out-maths-problems-one-searched-retrieval-harness-helped-all-five-models) does not report the cost of its coding search, and one harness it found helped five models, four of them unused in search, on held-out maths problems.

## Cache accounting and harness upgrades

- Vendor sources: [Anthropic API rate limits](../library/anthropic-api-rate-limits.md) and [subscription usage guidance](../library/anthropic-usage-limit-best-practices.md) describe different meters.
- Source reading: [OpenCode v2.5.1 placement and compaction](../library/opencode-v2-5-1-source.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md) and [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).
- Vendor rationale: [OpenCode Reloaded](../library/opencode-reloaded.md#the-author-names-hot-reload-without-cache-busting-as-the-goal) names avoiding cache invalidation as a goal of hot reload. The post reports no measurement.
- First-hand case: in Concord's [law-lookup measurement](../experiences/concord-law-lookup-measurement.md#outcome-and-cost), an approximate token cap was exceeded only if cache reads counted, and the cap did not say which meter applied.

## What drives the cost of an agent run, and which levers lower it?

Start with the [synthesis](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md) and the [batch intake](../inbox/2026-12-cost-and-models-batch-1.md).

- [Token Reduction Is Not Cost Reduction](../library/weinberger-2026-token-reduction-not-cost-reduction.md): in [billed](../concepts/glossary.md#billed-cost) Claude Code runs, cache traffic was about 80% of cost and 38% less tool output cost 6.8% more.
- [SWE-Effi](../library/fan-2025-swe-effi.md): a scaffold's efficiency changed severalfold with the model; failures usually, not always, cost more.
- [Timeout cascades](../library/zhou-2026-timeout-cascades.md): small model first cut GPU-hours 16.4% in simulation, at about double the time.
- [SWE-Router](../library/son-2026-swe-router.md), a [model-escalation](../concepts/glossary.md#model-escalation) router: escalating after a few cheap turns beat issue-only routing, but not on unseen repositories for one pair.
- [Agent-as-a-Router](../library/zhou-2026-agent-as-a-router.md#adaptive-routing-scored-higher-than-always-choosing-opus-on-the-in-distribution-split) reports modeled routing spend, including overhead, not billed end-to-end costs; the routing policy combines several components.
- [Budget Tracker and BATS](../library/liu-2025-budget-aware-tool-use.md): a [budget signal](../concepts/glossary.md#budget-signal) fixed early stopping in search agents; one coding check.

## What does a seam cost?

- When does a seam earn its cost? [Choosing integration boundaries](../syntheses/choosing-integration-boundaries.md) compares service cases and a whole-harness benchmark; agent seam cost per accepted result is unknown.
- Proposal: [ship together or separate](../patterns/capability-design.md#ship-together-or-separate), with its [open question](../questions/questions.md#when-does-a-seam-in-an-agent-system-cost-more-than-it-returns).
- Service seams: [Fowler's trade-offs](../library/integration-seams/fowler-2015-microservice-trade-offs.md) are practitioner advice; [Segment](../library/integration-seams/noonan-2018-goodbye-microservices.md) and [Prime Video](../library/integration-seams/kolny-2023-prime-video-monitoring.md) are single-team consolidation reports without controls.
- Harness seams: [Bölük](../library/boluk-2026-harness-problem.md) and [Foxabbott](../library/the-landscape/foxabbott-2026-ast-edits.md) report large edit-format effects and each favored a different format; [Pi against omp](../library/the-landscape/composio-2026-pi-vs-omp.md) compares cost per success on one model.
- Agent seams: Anthropic's [multi-agent research system](../library/orchestration/anthropic-2025-multi-agent-research-system.md) reports about fifteen times chat tokens.

## What does plan-first isolation cost?

- Utility and token cost of plan-first isolation: [CaMeL](../library/security-and-trust/debenedetti-2025-camel.md) and [computer-use agents](../library/security-and-trust/foerster-2026-camel-computer-use.md).


## Adjacent guides

[Human supervision](human-supervision.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Verification](verification.md)
