# What human judgment is needed when working with agents?

## Best-supported answer

Human involvement alone does not guarantee better results than either party
alone. In a [meta-analysis](../library/human-supervision/vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average),
combinations beat humans alone on average but not the better standalone
performer. Combinations [did better](../library/human-supervision/vaccaro-human-ai-combinations.md#task-and-standalone-performance-were-associated-with-different-synergy)
where humans outperformed AI alone, an observational association rather than an
allocation rule. Incorrect assisted output was
[rated more persuasive](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output),
and participants [often agreed](../library/human-supervision/bucinca-cognitive-forcing.md#forcing-conditions-reduced-agreement-with-wrong-suggestions-but-did-not-restore-unaided-accuracy)
with wrong suggestions. The [supervision proposal](../patterns/supervising-concurrent-agents.md)
assigns people framing, evaluation where AI is unreliable and final selection;
no cited study tests that allocation. [Jeffries](../library/human-supervision/jeffries-expert-novice-debugging.md#experts-used-layered-representations-and-familiar-patterns-when-debugging)
describes expert pattern recognition in a small study of human-written Pascal,
not agent output. [Kahneman and Klein](../library/human-supervision/kahneman-klein-intuitive-expertise.md#skilled-intuition-requires-valid-cues-and-opportunity-to-learn)
argue that skilled intuition requires valid cues and an opportunity to learn;
they do not measure agent supervision.

In a [controlled code review experiment](../library/code-review/tufano-2024-assisted-review.md#median-detection-was-50-with-or-without-upfront-chatgpt-comments),
professional developers found a median 50% of injected issues per review both
with upfront ChatGPT comments and without them. Equal medians do not establish
equivalence or show how well people supervise agents on larger changes.

## Scope and currency

Checked 2026-12-15. Evidence spans mixed human–AI experiments, generative AI,
novice code comprehension, assisted code review, expert debugging of human-written Pascal, a position
article on intuition, prescribed interruption tasks and simulated robots.
Models, populations and outcomes vary. Revisit for expert evaluations of agent output,
independent replication or changed models and interfaces. See
[Human supervision](../TOPICS.md#human-supervision) and the
[concurrency synthesis](human-supervision.md).

- Outcome measure: independently assessed quality of human judgment on agent
  output. Tufano measures detection of injected review issues; self-reported
  workload and persuasiveness are proxies, not judgment quality.

## Sources and dependencies

[Vaccaro et al. 2024](../library/human-supervision/vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average)
covered mostly traditional AI; the same authors'
[2026 analysis](../library/human-supervision/vaccaro-autoanalysis.md#augmentation-was-positive-while-synergy-was-negative-in-the-ai-alone-subset)
uses a mostly non-overlapping generative-AI corpus and an automated pipeline.
Shared authors and methods mean the latter is not an independent replication.
Its AI-alone subset may not represent the full corpus.

## Agreement and conflict

Both reviews report positive average [augmentation](../concepts/glossary.md#augmentation-and-synergy) against humans alone and
negative synergy against the better standalone performer, with heterogeneous
outcomes. In the 2024 review, [creation and decision tasks differed](../library/human-supervision/vaccaro-human-ai-combinations.md#task-and-standalone-performance-were-associated-with-different-synergy),
and pooled synergy was g=0.46 where humans performed better alone but −0.54
where AI did. These moderator comparisons do not establish causal assignments.
[Dell'Acqua et al.](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output)
report correct recommendations from 84.5% of consultants without AI and 70.6%
or 60% with GPT-4 on one preselected difficult task; graders rated assisted
recommendations more persuasive even when incorrect. On a different
[preselected innovation task](../library/human-supervision/dellacqua-jagged-frontier.md#gpt-4-assistance-improved-performance-on-preselected-product-innovation-tasks),
human graders rated assisted answers higher on average; this did not measure
accepted business outcomes. Neither task establishes where every model's frontier
lies.

The [2024 review](../library/human-supervision/vaccaro-human-ai-combinations.md#explanations-and-predetermined-division-of-labor-were-inconclusive-moderators)
found explanation an inconclusive moderator; the
[2026 review](../library/human-supervision/vaccaro-autoanalysis.md#division-of-labor-and-explanations-were-associated-with-augmentation)
associated explanations with higher augmentation, and division of labor with
higher augmentation and synergy, where the 2024 review had only four
predetermined division-of-labor effect sizes. Different corpora and
observational methods prevent a direct contradiction or causal conclusion.

In a simulated nutrition aid, [forcing conditions](../library/human-supervision/bucinca-cognitive-forcing.md#forcing-conditions-reduced-agreement-with-wrong-suggestions-but-did-not-restore-unaided-accuracy)
reduced agreement with wrong suggestions from 0.64 to 0.48 compared with simple
explanation conditions, as a category rather than one isolated intervention.
Accuracy on those items stayed below unaided accuracy (0.27 against 0.49), and
overall performance did not improve significantly.
[Zi et al.](../library/human-supervision/zi-beginners-llm-code.md#beginners-often-predicted-intended-rather-than-actual-code-behavior)
report that 29 of 32 beginning students at least once gave the intended rather
than the actual behavior of generated code; this does not prove automation
bias or generalize to experts.
[Jeffries](../library/human-supervision/jeffries-expert-novice-debugging.md#experts-missed-fewer-injected-bugs-and-found-more-before-symptoms)
reports fewer missed bugs and more bugs found before symptoms among six experts
than four novices debugging two human-written Pascal programs in 1982. The
descriptive comparison and Zi's generated-code output predictions measure
different tasks and do not establish an expert advantage on AI output.
[Kahneman and Klein](../library/human-supervision/kahneman-klein-intuitive-expertise.md#subjective-confidence-is-an-unreliable-indicator-of-validity)
argue that subjective confidence is unreliable and that
[expertise can be fractionated](../library/human-supervision/kahneman-klein-intuitive-expertise.md#expertise-is-fractionated-and-its-boundaries-can-be-hard-to-see);
their conceptual synthesis is not a direct test of either programming study.
[Wu et al.](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
report that 101 of 203 surveyed agent users reported reduced workload
alongside high mental demand in at least five of ten supervision activities.

In a simulated robot search-and-rescue task,
[Chien et al.](../library/human-supervision/chien-operator-attention-scheduling.md#queue-discipline-changed-missed-victims-and-false-positives-in-opposite-directions)
found that queue designs differed on missed victims and false positives in
different directions; identified victims did not differ significantly. In
prescribed tasks,
[Bailey and Iqbal](../library/human-supervision/bailey-iqbal-interruption-timing.md#lower-workload-boundaries-reduced-resumption-lag-in-three-prescribed-tasks)
found shorter resumption lag to the first goal-directed action at low-workload
boundaries identified in advance, not verified task completion or proof that
boundaries can be detected automatically in agent work.

## Interpretation and limits

Human judgment is particularly needed where correctness depends on context,
consequences or criteria not captured by an output's fluency. This is an
[inference](../concepts/glossary.md#atlas-inference), not a demonstrated uniquely human faculty. Expertise, capacity to
verify and attention may constrain that judgment. Robot-to-agent scheduling
transfer is also inference. Applying Kahneman and Klein's conditions to agent
supervision is inference: a supervisor's confidence alone is not evidence that
an agent's output is valid, and the task's cues and feedback must be examined
before trusting learned intuition. Neither Jeffries nor Kahneman and Klein
studies experts judging agent output. See the [supervision proposal](../patterns/supervising-concurrent-agents.md)
for candidate interventions and [counterevidence](../concepts/glossary.md#counterevidence).

## Open questions

The [judgment question](../questions/questions.md#which-parts-of-agent-work-most-need-human-judgment-and-how-should-they-be-presented-to-avoid-over-reliance)
needs direct comparisons of presentation and independently evaluated outcomes.
Matched expert and novice studies of agent-output judgment and its feedback
conditions remain missing; [Kahneman and Klein](../library/human-supervision/kahneman-klein-intuitive-expertise.md#skilled-intuition-requires-valid-cues-and-opportunity-to-learn)
propose conditions rather than measuring that setting.

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: Added [assisted review](../library/code-review/tufano-2024-assisted-review.md)
  to distinguish developer inspection from general human–AI comparisons.
- 2026-12-15: Added expert debugging and intuition evidence to clarify what
  transfers only by inference and what remains unknown about agent supervision.
- 2026-12-15: Initial comparison of judgment, assistance and attention evidence.
