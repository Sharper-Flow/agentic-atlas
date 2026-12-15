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

Last checked: 2026-12-14, against the full pinned report.

The report audits twelve Pi packages as of 2026-12-12, reading each package's npm tarball and cloned source, and probes nine of them in the omp 19.5.1 SDK. Package and harness updates may change compatibility or behavior. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [security and trust](../../../TOPICS.md#security-and-trust), [the landscape](../../../TOPICS.md#the-landscape).

## Evidence

### Loading an extension did not demonstrate its task value

The author reports loading the nine packages that ship an extension into omp 19.5.1 and firing `before_agent_start` by hand to count what each adds to the system prompt; no package ran against a real repository or model. Four failed to load because they import `pi-tui`, including `pi-mcp-adapter` 7.0.1. Three loaded from the package; two loaded only when given a file path (Atlas's count from the per-package entries). `@dietrichgebert/ponytail` 5.4.0 loaded and added 4,723 prompt characters. [Method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L3-L9); [adapter](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L27-L36); [ponytail](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L59-L67); [load summaries](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L136-L158).

Ponytail's vendor claims 53% less code and 45% fewer tokens on 39 tasks run five times in Claude Code; the audit labels this one author's own benchmark and did not check it. Load results and character counts are not accepted engineering outcomes or measured token savings. Independent reproduction, task acceptance, human effort and costs are unknown. These results **extend** the [restricted-tool measurement](baseline.md#restricting-tools-reduced-constructed-first-request-characters) to individual extensions under a newer omp version; the two are not a controlled comparison.

### Graph retrieval can trade lower reported cost for retained context

The audit relays the CodeGraph vendor's claims of 62% fewer tokens and 44% lower cost across seven repositories, alongside about 80% more retrieval context left resident in multi-turn sessions. The audit did not measure graph builds or query quality. [Method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L7); [report and qualification](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/pi-package-audit/01-batch-1-2026-12-12.md#L89-L98).

These figures are vendor-reported, not an independently reproduced comparison. Baseline, tasks, acceptance criteria, total cost and retry counts are unknown from this report. The retained-context result undercuts any general claim that graph retrieval uniformly lowers context use.
