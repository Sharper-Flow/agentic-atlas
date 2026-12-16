# When do length, position and surrounding material matter in a single input?

## Best-supported answer

Test the model and task rather than assuming that moving evidence to an edge
or shortening the input will help. Liu et al. report a position effect in
older models on question answering and retrieval; Hong et al. report no notable
position effect on one needle-in-a-haystack task, but find effects of length
and surrounding text. A needle-in-a-haystack task hides one relevant
statement, the needle, in a long body of other text, the haystack, and asks
the model to use it. Neither study establishes the best arrangement for a
coding agent.

Topics: [Context](../TOPICS.md#context) and
[Cost and models](../TOPICS.md#cost-and-models).

## Scope and currency

- Outcome measure: Independently accepted agent results and total cost judge
  input arrangement for coding agents. Liu and Hong measure question answering,
  retrieval and recall instead; neither measures accepted agent results.

## Position effects differ across tested tasks

[Liu et al.](../library/liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input)
report controlled movement of the relevant document or key in multi-document
question answering and key-value retrieval. Their abstract says performance
was often highest at the beginning or end and fell in the middle. The library
record checked the abstract, not the full text; model-specific effect sizes
and results for current agent harnesses remain unknown.

[Hong et al.](../library/hong-2025-context-rot.md#needle-position-showed-no-notable-effect-on-one-needle-task)
report no notable performance variation across 11 positions of the hidden
statement (the needle) in their needle-question similarity experiment. The
report evaluates 18 models overall but does not say how many were in that
experiment. Position was not analysed in their other experiments. This qualifies
any extension of Liu's result to newer models and this kind of task. Because
both the tasks and the models differ, Hong's experiment neither replicates nor
refutes Liu's finding.

## Length and surrounding text change the comparison

[Hong et al.](../library/hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks)
report uneven degradation as inputs grow. On LongMemEval, full inputs of about
113,000 tokens scored lower than focused inputs of about 300 tokens. This
comparison changes the material as well as length, so it does not isolate
length from task difficulty or establish a causal mechanism.

In a separate [haystack structure experiment](../library/hong-2025-context-rot.md#shuffled-haystacks-outperformed-coherent-ones),
Hong et al. placed the same needles in original, coherent surrounding text and
in shuffled surrounding text; they report that the shuffled versions gave
better results across the models in that experiment, whose number the report
does not give. The report offers no
mechanism. This does not establish that shuffling code or specifications helps
an agent, or that coherence is generally harmful.

Hong's public methods and artifacts support inspection, but Chroma sells
retrieval infrastructure; independent reproduction and artifact functionality
are unknown. The experiments measure retrieval and recall, not multi-step
coding. Liu's peer-reviewed controlled study uses older models; independent
reproduction is also unknown.

## Taxonomy is not an explanation or threshold

[Breunig's practitioner taxonomy](../library/breunig-2026-state-of-context-engineering.md#breunig-proposes-four-context-failure-modes)
names distraction, where a long context draws the model's focus away from its
base knowledge, and confusion, where extraneous facts influence the model in
ways not well understood, among possible context failures. It does not measure
those categories or show that distraction explains Hong's degradation.
The library record links the Hong result as an illustration, not an independent
test. Breunig's [rough 200,000-token warning](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
is personal practice, not a tested threshold for a single input.

## A discriminating test for an agent designer

For a proposed model, harness and task set, compare matched inputs containing
the same necessary evidence and instructions. First move that evidence among
beginning, middle and end while holding length and surrounding material fixed.
Separately vary surrounding material and length while preserving the evidence;
include both a focused input and a longer input, and test a controlled
reordering at equal length. Keep the task and acceptance criteria fixed, and
use multiple tasks and repeated trials. Check that reordering preserves meaning;
otherwise the comparison changes more than structure.

Measure independently accepted outcomes, failures, input and output tokens,
latency and total cost across all attempts, including checks and human review.
Compare moving evidence at fixed length with shortening at fixed evidence
position; interactions may make neither intervention consistently superior.
This is a proposed test, not a reported result. Selection can remove a necessary
constraint, and moving or duplicating material can change its interpretation.
Revisit the comparison when models, harnesses, tasks or acceptance standards
change.

The related [open question](../questions/questions.md#when-does-moving-evidence-help-more-than-shortening-the-input)
requires a matched comparison of these interventions.

## Scope and dependencies

Last checked: 2026-12-15 against the three linked library notes, not their
original full texts. Liu's source record uses the abstract; Hong's uses the
report; Breunig's uses the transcript without viewing slide images. Breunig's
taxonomy is an interpretation, not another run of either experiment.

Liu tested models available in 2023; Hong tested 18 models, including GPT-4.1,
Claude 4, Gemini 2.5 and Qwen3. Neither used an agent harness. This note covers
the arrangement of one input. Clearing or replacing history during a
long-running task is compared in
[Do context resets help long-running agents?](do-context-resets-help-long-running-agents.md#best-supported-answer).
New matched agent evaluations or newer model results could change the inference.

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
