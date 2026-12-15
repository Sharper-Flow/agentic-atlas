+++
id = "barber-2026-language-server-feedback"
title = "When Do Language Servers Help Coding Agents?"
source = "https://github.com/ianbarber/lsps-for-llms/blob/fba900d177249a98bd397bdbb6ed25685e1df553/REPORT.md"
kind = "practitioner experiment"
date = "2026-08-01"
topics = ["verification"]
related = ["charcoal-agent-tooling"]
+++

# When Do Language Servers Help Coding Agents?

## Scope and currency

Ian Barber's [pinned report](https://github.com/ianbarber/lsps-for-llms/blob/fba900d177249a98bd397bdbb6ed25685e1df553/REPORT.md) was last checked on 2026-12-14. The revision date is 2026-08-01. Recheck if the report, models, tasks or harness change. Topic: [Verification](../TOPICS.md#verification).

## Evidence

### A submission gate caught defects that edit-triggered feedback missed

In the [WHEN checker grid](https://github.com/ianbarber/lsps-for-llms/blob/fba900d177249a98bd397bdbb6ed25685e1df553/REPORT.md#when-does-the-moment-the-diagnostic-arrive-change-the-outcome), Barber reports 11/12 bad completions accepted both without checking and with diagnostics after every edit, versus 1/12 with a blocking type-checker submission gate. The supplied drafts already passed visible tests but failed held-out tests; the model rarely edited, so edit-triggered feedback fired for only one defect. The gate's one miss was type-clean but still failed the held-out test.

This is a practitioner self-report of a combined model and custom Python harness on 12 seeded defects, one seed and temperature zero, not a production acceptance rate. The held-out specification test evaluated resolution; human acceptance, total effort and cost per accepted outcome are unknown. The [repository](https://github.com/ianbarber/lsps-for-llms) contains reported artifacts; whether they function and independent reproduction are unknown. The small seeded task set limits transfer to other models and workflows.

extends: [A required check differed from unsolicited diagnostics](charcoal/10-agent-tooling.md#a-required-check-differed-from-unsolicited-diagnostics) — the same experiment, not independent corroboration; the primary report specifies why the edit-triggered channel rarely fired and records the gate miss.
