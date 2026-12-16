+++
id = "huntley-2026-loops-of-agony"
title = "automatically verifying software via loops of agony"
source = "Huntley, G. automatically verifying software via loops of agony. Geoffrey Huntley, 2026-12-14. https://ghuntley.com/agony/"
kind = "practitioner proposal"
date = "2026-12-14"
topics = ["verification"]
related = []
+++

# Automatically verifying software via loops of agony

## Scope and currency

- Last checked: 2026-12-15, against the original article.
- Geoffrey Huntley says he worked under Antithesis CEO Will Wilson for five
  months, left Antithesis the preceding week and joined Shopify. He recommends
  Antithesis products, so his recent affiliation is a material interest.
- Scope: proposed property-based testing and fault injection for existing
  software. Tool, model and skill revisions may stale the recommendations.
- Topics: [Verification](../../TOPICS.md#verification).

## Evidence

### Huntley proposes cataloging properties and reporting faults before fixing them

In [you need a property catalog](https://ghuntley.com/agony/#you-need-a-property-catalog)
and [verifying existing software](https://ghuntley.com/agony/#verifying-existing-software),
Huntley proposes using agents to develop a property catalog and property-based
tests, then inject faults such as dropped network connections and disk errors
to seek counterexamples. His suggested prompts ask agents to report issues
instead of fixing them immediately. This is a proposal, not an evaluation:
the article gives no measured detection rate, baseline, accepted fixes or
independent reproduction. Applicability depends on meaningful properties
and safe isolation; the proposed privileged fault injection can damage a
real environment.

### Huntley cautions against overpromising formal verification

In the [article introduction](https://ghuntley.com/agony/), Huntley warns
that formal verification can be overpromised and cites an outside argument
for using testing to find counterexamples. In the section on writing
properties, he argues domain expertise is needed to identify important
properties. These are practitioner judgments, not an empirical comparison of
formal methods and testing. Independent reproduction is not applicable to
the advice; its effectiveness and generality remain unmeasured.

## Proposals

- Generate a property catalog, exercise properties under fault injection, and
  report counterexamples for human triage. The article does not evaluate the
  proposal or establish that the resulting reports are correct.
