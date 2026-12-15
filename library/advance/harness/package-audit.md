+++
id = "advance-harness-package-audit"
title = "Pi package audit and omp load probe"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md"
kind = "research report"
date = "2026-12-12"
topics = ["cost-and-models", "security-and-trust", "the-landscape"]
related = ["advance-harness-baseline"]
+++

# Pi package audit and omp load probe

## Scope and currency

Last checked: 2026-12-14.

The report audits twelve packages as of 2026-12-12 and probes nine extensions using the omp 19.5.1 SDK. Package and harness updates may change compatibility or behavior. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Loading an extension did not demonstrate its task value

The author reports probing nine extensions and manually firing `before_agent_start`, without running a real repository or model task. `@dietrichgebert/ponytail` 5.4.0 loaded and added 4,723 prompt characters, while `pi-mcp-adapter` 7.0.1 failed to load because of a `pi-tui` import. The vendor's productivity figures for ponytail were not independently checked. [Method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L3-L9); [adapter](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L27-L36); [ponytail](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L59-L67).

The source identifies versions and method, but load and character counts are not accepted engineering outcomes or measured token savings. Independent reproduction, task acceptance, human effort and costs are unknown. These results **extend** the [base prompt measurement](baseline.md#restricting-tools-reduced-constructed-first-request-characters) to individual extensions under a different omp version; they should not be added as a controlled comparison.

### Graph retrieval can trade lower reported cost for retained context

The audit relays the CodeGraph vendor's claims of 62% lower tokens and 44% lower cost across seven repositories, alongside approximately 80% more retrieval context retained in multi-turn sessions. The audit did not measure graph builds or query quality. [Report and qualification](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L89-L98).

This is vendor-reported, not an independently reproduced comparison. Baseline, tasks, acceptance criteria, total cost and retry counts are unknown from this report. The retained-context result limits a general claim of uniformly lower context use.
