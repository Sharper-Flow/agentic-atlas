# Human supervision capacity and judgment

- Origin: searches on 2026-12-14 and 2026-12-15; citation details checked with
  Crossref and authors' publication pages.
- Search: Exa web, exact queries:
  - "empirical study measuring how running multiple AI coding agents in parallel affects developer productivity, time spent, and code quality"
  - "controlled experiment where developers were assigned varying numbers of concurrent coding agent sessions (one vs several) and outcome measured"
  - "research on developer attention and task switching cost when many coding agents run in parallel"
  - "openly readable paper PDF modeling one human supervising multiple robots: neglect tolerance, fan-out, supervision latency, human-robot interaction theory by Yin, Sarter, Crandall (HRI 2019) \"Multiple Robot Supervision\""
  - "Olsen Goodrich \"Metrics for evaluating human-robot interactions\" PDF neglect tolerance fan-out definition NASA technical report"
  - "controlled experiment manipulating interruption timing: interrupt at subtask boundary versus mid-task, effect on task performance and resumption timing, CHI human-computer interaction study"
  - "When combinations of humans and AI are useful: A systematic review and meta-analysis"
  - "AutoAnalysis automated self-updating meta-analysis human-AI collaboration Vaccaro Almaatouq Malone 2026"
  - "Navigating the Jagged Technological Frontier field experiment consultants AI outside frontier 19% performance decrease 43% quality increase"
- arXiv API, exact queries: `abs:"concurrent" AND abs:"agents" AND abs:"software engineering"`;
  `abs:"coding agent" AND abs:"parallel"`; `ti:"To Trust or to Think"`;
  `abs:"automation bias" AND cat:cs.HC`.
- Limits: open web and arXiv only, no paid indexes; arXiv searches titles and
  abstracts only, semantic ranking is not exhaustive, and at most about two
  sources were selected per sub-question. This is not a systematic review.
  Civilian applications only.

## Dispositions

Each curated record links the public source and its specific claim locators:

- [UNAGI](../library/human-supervision/savelieva-unagi.md#score-maximizing-session-counts-depended-on-the-scoring-objective): qualifies throughput with objective-dependent descriptive optima.
- [Chou](../library/human-supervision/chou-developers-as-managers.md#response-checking-alone-followed-40-of-retained-prompts-on-average): introduces observed checking practices, not correctness.
- [He](../library/human-supervision/he-review-mandate.md#review-load-rose-as-the-company-increased-pull-request-throughput): extends checking to enterprise review load without measuring concurrency.
- [Crandall and Cummings journal](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness): introduces fan-out comparisons and their predictive limits.
- [Crandall and Cummings conference](../library/human-supervision/crandall-cummings-hri-2007.md#robot-waiting-grew-as-team-size-increased): qualifies capacity with waiting measures; same experiment, not replication.
- [Perkins](../library/human-supervision/perkins-fan-out-revisited.md#human-and-robot-model-had-the-lowest-error-against-active-robots-in-one-simulation): extends the model; different accuracy measures favor different models.
- [Chien](../library/human-supervision/chien-operator-attention-scheduling.md#queue-discipline-changed-missed-victims-and-false-positives-in-opposite-directions): introduces queue trade-offs in simulated rescue.
- [Bailey and Iqbal](../library/human-supervision/bailey-iqbal-interruption-timing.md#lower-workload-boundaries-reduced-resumption-lag-in-three-prescribed-tasks): introduces interruption-timing evidence for prescribed tasks.
- [Buçinca](../library/human-supervision/bucinca-cognitive-forcing.md#forcing-conditions-reduced-agreement-with-wrong-suggestions-but-did-not-restore-unaided-accuracy): introduces over-reliance evidence: forcing reduced agreement with wrong suggestions without restoring unaided accuracy.
- [Zi](../library/human-supervision/zi-beginners-llm-code.md#beginners-often-predicted-intended-rather-than-actual-code-behavior): introduces novice generated-code comprehension difficulties.
- [Vaccaro 2024](../library/human-supervision/vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average): introduces pooled evidence that combinations beat humans alone but not, on average, the better standalone performer.
- [Vaccaro 2026](../library/human-supervision/vaccaro-autoanalysis.md#augmentation-was-positive-while-synergy-was-negative-in-the-ai-alone-subset): extends the average pattern to a mostly different generative-AI corpus, not independent reproduction.
- [Dell'Acqua](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output): qualifies average augmentation with a specific task where assistance lowered correctness.
- Existing [ParallelPilot](../library/human-supervision/long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks) and [Wu](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand): reused, not new independent studies.

Deferred:

- [Cybernetic Teammate](https://doi.org/10.1287/orsc.2025.20702): publisher returned 403 and NBER PDF was not served.
- [Supermind Ideator](https://doi.org/10.1177/26339137241305117): over per-question cap.
- [Campero et al.](https://arxiv.org/abs/2206.12390): snippet only.
- [When the Mythical Man-Month Meets Agentic Web Systems](https://arxiv.org/abs/2611.19140): abstract only, agent-side.
- [Crandall et al., TSMC-A 35(4):438–449, 2005](https://faculty.cs.byu.edu/~mike/mikeg/papers/SMCSIHRI.pdf): read, over cap.
- [Monk and Boehm-Davis 2002](https://interruptions.net/literature/Monk-HFES02.pdf),
  [Powers and Scerbo 2021](https://doi.org/10.1177/00187208211009010) and
  [Hirsch et al. 2025](https://doi.org/10.3389/fpsyg.2024.1465323): partial reads.
- [Dahiya et al., ICRA 2023](https://ece.uwaterloo.ca/~sl2smith/papers/2023ICRA-Impact_of_Interruptions.pdf): screened only.
- [Green and Chen](https://doi.org/10.1145/3359152): inaccessible.
- [Bansal et al.](https://arxiv.org/abs/2006.14779): pointer only.

Rejected:

- Cummings et al., multiple-UAV operator capacity: military application
  outside the civilian scope; public locator not retained.
- [Meta RADAR](https://arxiv.org/abs/2605.30208): automation telemetry, not
  human supervision.

## Knowledge changes

The [supervision synthesis](../syntheses/human-supervision.md) now compares
coding and robot evidence. The [judgment synthesis](../syntheses/human-judgment-with-agents.md)
and [proposal](../patterns/supervising-concurrent-agents.md) distinguish
interventions from established results. The [question register](../questions/questions.md)
and [glossary](../concepts/glossary.md) link the remaining questions and model
terms. Expert pattern recognition and intuition validity limits remain
uncurated; accepted-result cost remains unknown.
