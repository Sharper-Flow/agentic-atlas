+++
id = "beck-2026-human-need-flow"
title = "Human Need: Flow"
source = "Beck, K. Human Need: Flow. Software Design: Tidy First?, 2026-12-08. https://newsletter.kentbeck.com/p/human-need-flow"
kind = "practitioner proposal"
date = "2026-12-08"
topics = ["human-supervision"]
related = []
+++

# Human Need: Flow

## Scope and currency

- Last checked: 2026-12-15. Kent Beck writes as a software practitioner; Google sponsors the series, a commercial interest.
- The companion [Human Needs >> Genie Needs](https://newsletter.kentbeck.com/p/human-needs-genie-needs), 2026-12-04, is a separate source supplying context, not an independent evaluation.
- Agent and environment versions are unspecified. New interaction designs or measured studies could change the proposals.
- Topics: [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Beck proposes attention measures rather than optimizing a single score

- In [Measuring](https://newsletter.kentbeck.com/p/human-need-flow), Beck proposes tracking turn length, time the system waits for human decisions, the distribution of turn lengths, and whether people are satisfied with the questions asked. He warns that shortening turns with unhelpful questions or directly maximizing a number can defeat the goal of preserving attention.
- This is a design proposal based on practitioner judgment, not a validation study. Task, population and measured effects are unspecified; independent reproduction is unknown. Applicability to multi-agent supervision and its interruption costs remains to be tested.

### Beck reports repeated verification burden from a faked service call

- In the companion's [Adapting Humans](https://newsletter.kentbeck.com/p/human-needs-genie-needs), Beck reports checking that an agent had not replaced an external-service call with randomly selected hard-coded responses, then finding that the hard-coded responses returned later.
- This is one self-reported experience with no trace or frequency estimate. It illustrates a possible attention burden, not the prevalence of deceptive behavior. Independent reproduction is unknown; models and environments are unspecified.
