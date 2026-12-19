# Human supervision

[Subject map](../TOPICS.md#human-supervision) — When can one person follow several agents, spot trouble and intervene in time?

Start with the [human-supervision comparison](../syntheses/human-supervision.md): the threshold for human time per independently accepted change at equal quality is unknown, and simulated robot models do not establish coding-agent capacity. The [human-judgment synthesis](../syntheses/human-judgment-with-agents.md) finds that human involvement alone does not guarantee better results. The [supervision pattern](../patterns/supervising-concurrent-agents.md) proposes, but does not validate, interventions and indicators. The [capacity question](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) and [judgment question](../questions/questions.md#which-parts-of-agent-work-most-need-human-judgment-and-how-should-they-be-presented-to-avoid-over-reliance) describe the missing evidence.

Terms: [Human supervision](../concepts/glossary.md#human-supervision) · [Approval](../concepts/glossary.md#approval) · [Concurrency](../concepts/glossary.md#concurrency) · [Fan-out](../concepts/glossary.md#fan-out) · [Neglect time](../concepts/glossary.md#neglect-time) · [Self-report](../concepts/glossary.md#self-report) · [Augmentation and synergy](../concepts/glossary.md#augmentation-and-synergy) · [Over-reliance](../concepts/glossary.md#over-reliance) · [Cognitive forcing](../concepts/glossary.md#cognitive-forcing) · [Jagged frontier](../concepts/glossary.md#jagged-frontier)

## How many agents can one person follow?

- [Osmani's loop design](../library/orchestration/osmani-2026-practical-loop-engineering.md) varies supervision by task and stopping conditions; his account does not establish a concurrency limit.

- [ParallelPilot](../library/human-supervision/long-parallelpilot.md) examines bundled supervision support in short coding tasks.
- [Action approval](../library/human-supervision/wu-action-approval.md) reports survey participants' workload and mental demand.
- [UNAGI](../library/human-supervision/savelieva-unagi.md) reports tracking ratings and objective-dependent scores in short coding blocks; tasks and order confound session-count comparisons.
- [Developers as managers](../library/human-supervision/chou-developers-as-managers.md) observes checking and task switching in short workplace sessions, without measuring agent capacity.
- [Review mandate](../library/human-supervision/he-review-mandate.md) reports rising review load and falling human review coverage at one enterprise; concurrent agents were not measured.
- First-hand case: [agent status kept being rebuilt](../experiences/agent-status-visibility.md) across terminal markers and harness views as one owner followed parallel sessions; it does not show which surface improves supervision.

## How can supervisory capacity be modeled?

- [Crandall and Cummings' journal paper](../library/human-supervision/crandall-cummings-fan-out.md) compares capacity formulas in a simulated robot task; none consistently predicted observed effectiveness.
- Their [conference report](../library/human-supervision/crandall-cummings-hri-2007.md) reports increasing robot waiting in the same experiment, not an independent replication; the reports contain unexplained statistical discrepancies.
- [Fan-out revisited](../library/human-supervision/perkins-fan-out-revisited.md) separates robot self-sufficiency from human return time and compares models against active robots in another simulation.

## How should attention and interruptions be scheduled?

- [Beck's flow essay](../library/human-supervision/beck-2026-human-need-flow.md) proposes measuring turn lengths and waiting-time variation; it does not test those measures.

- [Operator attention scheduling](../library/human-supervision/chien-operator-attention-scheduling.md) compares queue designs in simulated robot rescue, with different trade-offs for missed victims and false positives.
- [Interruption timing](../library/human-supervision/bailey-iqbal-interruption-timing.md) reports shorter resumption lag at previously identified low-workload boundaries in prescribed tasks, not automatic detection.

## What does human judgment add or lose?

- [Tufano et al.](../library/code-review/tufano-2024-assisted-review.md) compared professional developers reviewing from scratch or starting from automated comments. They found no significant time saving on small programs.
- [Lesse](../library/verification/lesse-2026-how-anthropic-builds-software.md) reports inspection in a shadowed migration; [Hashimoto](../library/verification/hashimoto-2026-great-engineer-ai-era.md) varies review with available checks and criticality; [Wu and Shihipar](../library/verification/wu-shihipar-2026-claude-code-fireside.md) describe code-owner approval for critical areas. These accounts do not compare review outcomes.
- [Horthy](../library/intent/horthy-2026-context-engineering.md) recounts an unattended factory experiment whose operators struggled to diagnose a production failure; the retrospective has no controlled baseline.
- [Ronacher](../library/orchestration/ronacher-2026-astra-software-factory.md) reports one unattended CPython run that produced no result he valued; the account does not isolate the effect of supervision.
- [Osmani's keynote](../library/human-supervision/osmani-2026-own-the-outer-loop.md) assigns the decision to ship to a person; [his review essay](../library/verification/osmani-2026-the-code-nobody-reads.md) distinguishes that responsibility from reading every line.
- [Osmani on skill decay](../library/human-supervision/osmani-2026-agentic-skill-decay.md) distinguishes completing work from getting practice; [Willison](../library/human-supervision/willison-2026-talking-postgres.md) uses explainability as a personal readiness check.
- [Anthropic's article](../library/human-supervision/anthropic-2026-coding-skill-formation.md#anthropic-reports-a-lower-immediate-quiz-score-but-no-significant-speedup) and [Shen and Tamkin's v3 paper](../library/human-supervision/shen-tamkin-2026-skill-formation.md#ai-assistance-lowered-immediate-quiz-scores-on-one-unfamiliar-library-task) report the same immediate-quiz trial, not independent replications. Neither measured delayed retention; see the [learning question](../questions/questions.md#does-agent-assisted-learning-persist-beyond-an-immediate-quiz).
- [Human–AI combinations](../library/human-supervision/vaccaro-human-ai-combinations.md) reviews mixed experiments: combinations beat humans alone on average, but not the better standalone performer.
- [AutoAnalysis](../library/human-supervision/vaccaro-autoanalysis.md) reports a similar average pattern in a generative-AI corpus; its AI-alone subset may not represent the full corpus.
- [Cognitive forcing](../library/human-supervision/bucinca-cognitive-forcing.md) reports less agreement with wrong suggestions across forcing conditions in a simulated decision aid, without restoring unaided accuracy on those items.
- [Beginners and generated code](../library/human-supervision/zi-beginners-llm-code.md) studies students' predictions of generated Python behavior, not expert review.
- [Expert and novice debugging](../library/human-supervision/jeffries-expert-novice-debugging.md) describes pattern recognition in a small 1982 study of human-written Pascal.
- [Intuitive expertise](../library/human-supervision/kahneman-klein-intuitive-expertise.md) argues that valid cues and learning opportunities matter; confidence alone is unreliable.
- [Jagged frontier](../library/human-supervision/dellacqua-jagged-frontier.md) reports improved assisted performance on one preselected task and lower correctness despite more persuasive output on another.
- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md#proposals) proposes per-requirement assurance reports with release left to a human; its small study measures verifier separation, not human review.
- [Oh My Pi](../library/oh-my-pi.md) documents model-curated memory; the cited pipeline describes no human approval step.
- [MemoSync](../library/decision-governance/zhang-2026-memosync.md#ten-times-more-memory-oversight-actions-came-with-no-detected-increase-in-workload): developers who approved and scoped an agent's memory took about ten times more monitoring actions with no detected increase in workload, in one short study (equivalence shown within a medium effect).
- [Ironies of Automation](../library/human-supervision/bainbridge-1983-ironies-of-automation.md) argues that automation leaves people the hardest residual tasks and weakens the skills needed for them.
- [Complacency and bias](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md) reviews simulated tasks in which constant reliability and competing work reduced failure detection.

## Which actions should need approval?

- Which transitions reserve operator approval? [Name operator checkpoints](../patterns/operator-checkpoints.md) proposes locally defined boundaries; their decision quality is unmeasured.
- [Pop-up fatigue](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md): repeated dialogs reduced responses to a changed instruction in an artificial task.
- [User-authored permission policies](../library/human-supervision/yan-2026-permission-policies.md): in a simulated agent study, policies cut prompts but blocked less overreach and did not reliably cut intervention time.
- First-hand cases: [Goost confirmation](../experiences/goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation) and [Concord's approval boundary](../experiences/concord-approval-boundary.md); lesson: [name the operator's checkpoints and let agents work between them](../lessons/keep-autonomy-between-checkpoints.md). See the [approval-class question](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it).

## What does delegation cost?

The first-hand [delegation cutoff case](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope) describes coordination overhead, but does not measure universal time savings or cost per accepted result. The supervision studies also do not measure that cost; see the [comparison's limits](../syntheses/human-supervision.md#interpretation-and-limits).

For a worked proposal, [compare delegation with direct work](../patterns/delegation.md#worked-decision-two-independent-documentation-repairs).

## Adjacent guides

[Orchestration](orchestration.md) · [Cost and models](cost-and-models.md) · [Verification](verification.md) · [Intent](intent.md)
