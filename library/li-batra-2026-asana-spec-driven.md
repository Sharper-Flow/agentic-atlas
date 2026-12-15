+++
id = "li-batra-2026-asana-spec-driven"
title = "Spec-driven development: The Good Parts"
source = "Walter Li and Rohan Batra, Spec-driven development: The Good Parts, https://asana.com/inside-asana/spec-driven-development"
kind = "practitioner report"
date = ""
topics = ["intent", "verification", "the-landscape"]
related = ["sacouto-2026-spec-driven-coding", "charcoal-plans-versus-durable-docs"]
+++

# Spec-driven development: The Good Parts

## Scope and currency

Asana engineers Walter Li and Rohan Batra report their internal `/spec-driven` workflow and approximately three months of use. The exact publication date is unknown. The page was checked 2026-12-15. The workflow, models and internal environment may change; recheck before applying the account to current tooling. Topics: [intent](../TOPICS.md#intent), [verification](../TOPICS.md#verification), [the landscape](../TOPICS.md#the-landscape).

The authors built and evaluated the workflow, so their first-hand account is useful but interested. Internal workflow artifacts, underlying PR data and evaluation materials are not established as publicly available or functional. Independent reproduction is unknown.

## Evidence

### A shared spec can preserve a mistaken design

In the [opening migration case](https://asana.com/inside-asana/spec-driven-development), an engineer found that two jobs could race and create duplicate custom fields. The agent had carried the same flawed assumption from spec to code and tests. The engineer stopped implementation and coworkers helped find a safer design. Agreement among artifacts did not independently establish that the design met the original goal. This is one reported case, not a measured failure rate; applicability is strongest to workflows where one agent derives implementation and tests from the same assumptions.

### Asana used persistent state and scripts for handoffs

In [Why we built /spec-driven](https://asana.com/inside-asana/spec-driven-development), the authors say some engineers tried Spec Kit and OpenSpec but neither became routine. The internal workflow stored project state in the repository, tracked decisions and used scripts for bookkeeping and checks. Engineers reported easier handoffs and used both spec-first and continuously updated specs. The account is self-reported and does not compare tools under controlled conditions.

In the same article's “When /spec-driven is worth the extra work” section, the authors report moving 66 Admin Console settings across shared frameworks in roughly 150 migrations. The team reported that 91% needed no revision after review and the effort shipped more than a month ahead of the original plan. This is a team self-report; the original plan is not a matched baseline, and total cost is unknown.

### Before-and-after PR measures do not establish a tool effect

In [What the early numbers showed](https://asana.com/inside-asana/spec-driven-development), the authors compare seven engineers and 524 merged PRs over four months, before and after each engineer's first clear use of `/spec-driven`. The selection criteria for the seven engineers are unknown. PRs per week increased 38%; implementation-code additions increased 2.66 times, or 66% after removing a high-volume window. A separate explicit-revert comparison classified PRs by whether changed filenames included workflow project files: 1.2% for classified work versus 1.66% for other PRs. The comparison's denominators, period and statistical uncertainty are unstated. The authors report that about half of engineers tried the workflow and 30–50 used it weekly in the final month; continued use was voluntary.

These are engineering-output proxies, not a controlled tool comparison. Project mix and evolving tooling confound attribution, and added code may reflect unnecessary complexity. The authors relied on normal reviewers to flag oversized or complex implementations and report that the changes passed review; they did not independently measure quality. Merge and explicit reverts are not independent measures of accepted quality. Attempts, human effort, total cost and cost per accepted result are unknown; reviewer acceptance criteria and who applied them beyond normal review are not specified. The small sample limits transfer.

This **extends** [Sacouto and colleagues' staged-exercise comparison](sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost) with observations from production PRs. The Asana account does not isolate specification staging or measure the token and time trade-offs reported in the matched exercises.

### Review and retention impose costs

In [What still needs work](https://asana.com/inside-asana/spec-driven-development), the authors report spec creation ranging from 30 minutes to several days and one engineer spending hours reviewing research notes. One infrastructure team found spec review blocked implementation. Asana was moving completed specs to a separate archive while seeking shorter durable handoffs. These examples do not quantify aggregate cost or establish a general optimum.

This **supports** [Charcoal's distinction between temporary plans and durable knowledge](charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics): Asana reports an actual retention problem, while Charcoal proposes a classification rather than measuring the lifecycle.

### Feedback can change the harness instead of adding prose

In [Building feedback loops into the harness](https://asana.com/inside-asana/spec-driven-development), the authors describe replacing several Markdown parsers after example headings and checkboxes were mistaken for real tasks. They report adding regression tests and an architecture check. In a separate guidance evaluation, guidance surfaced a useful extra question or planning boundary in eight of nine prompt comparisons. The authors judged two of three further plans clearly improved; in the third case the unguided agent already spotted the issue. These evaluations covered questions and plans, not implementation. The underlying artifacts and independent verification are unknown.
