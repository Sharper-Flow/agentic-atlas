+++
id = "bucinca-cognitive-forcing"
title = "To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making"
source = "Zana Buçinca, Maja Barbara Malaya and Krzysztof Z. Gajos, To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making, Proceedings of the ACM on Human-Computer Interaction 5, CSCW1, 2021, https://doi.org/10.1145/3449287"
kind = "research paper"
date = ""
topics = ["human-supervision", "verification"]
related = ["zi-beginners-llm-code"]
+++

# To Trust or to Think

## Scope and currency

Checked 2026-12-14 against the [paper](https://ar5iv.labs.arxiv.org/html/2102.09692).
The study used a simulated decision aid, not a trained model. Revisit for
independent replications or materially different tasks and interfaces. Topics:
[Human supervision](../../TOPICS.md#human-supervision) and
[Verification](../../TOPICS.md#verification).

## Evidence

### Forcing conditions reduced agreement with wrong suggestions but did not restore unaided accuracy

[Buçinca et al. §§3–4, Tables 1–2](https://ar5iv.labs.arxiv.org/html/2102.09692#S4)
studied 199 retained US Mechanical Turk participants choosing a meal's
highest-carbohydrate ingredient and a replacement. A simulated aid identified
the ingredient correctly 75% of the time. On items with wrong suggestions,
adjusted mean ingredient-detection accuracy was 0.49 with no AI, 0.08 across
two simple explainable-AI conditions and 0.27 across three cognitive-forcing
conditions. Agreement with the incorrect suggestion fell from 0.64 to 0.48
between those two assisted categories. These are category-level estimates, not
the effect of making an initial decision before seeing AI alone.

Across all items, forcing did not significantly improve overall performance
over the simple explanation conditions; both assisted categories exceeded the
no-AI baseline. The mixed randomized design and measured correct answers
support the comparison, but one contrived task and known simulated error types
limit applicability to expert review or current generative models. The target is
the combined decision system, not engineering outcomes. Each participant
completed two blocks of 12 analyzed questions; researchers scored selections
against the task's defined optimum. Independent acceptance, retries, total
human effort and cost per accepted result are unknown. Artifact availability,
functional status and independent reproduction are unknown.

### More complex interfaces were not significantly less preferred as a category

In the same nutrition experiment, [Table 3 and §4.3](https://ar5iv.labs.arxiv.org/html/2102.09692#S4)
report higher perceived complexity for forcing than simple explainable-AI
conditions, but no significant difference in preference between those
categories. Across observations, preference and trust were negatively
correlated with performance on incorrect predictions. Correlations do not
establish that preference caused mistakes. Ratings are self-reports; the
small artificial task limits transfer, and artifact status and independent
reproduction are unknown.

### Forcing benefits varied with cognitive motivation and outcome

[Buçinca et al. §5 and Table 4](https://ar5iv.labs.arxiv.org/html/2102.09692#S5)
split the nutrition-task participants at the median of a four-item need for
cognition score, a measure of motivation for effortful thought. On incorrect
AI suggestions, cognitive-forcing conditions significantly improved the overall
replacement outcome over simple explanation conditions only for the higher
group (0.02 to 0.11); the lower group's change (0.03 to 0.06) was not
significant. Both groups improved significantly on ingredient detection. Subgroup estimates in a single study
do not establish a general inequality or prove the mechanism. The brief
questionnaire and small task constrain application; artifacts and independent
reproduction are unknown.

The nutrition result **extends** [Zi et al.'s novice code-comprehension
finding](zi-beginners-llm-code.md#beginners-often-predicted-intended-rather-than-actual-code-behavior):
both expose difficulty checking AI output, but different populations and
tasks cannot establish a shared mechanism.
