+++
id = "sacout-2026-spec-driven-coding"
title = "Specify First, Code Later: A Matched Comparison of Spec-Driven and Vibe Coding"
source = "Sacout, Sacout and Lang, Specify First, Code Later: A Matched Comparison of Spec-Driven and Vibe Coding, ISCAP 2026, https://iscap.us/proceedings/2026/pdf/6729.pdf"
kind = "conference paper"
date = ""
topics = ["intent", "verification", "cost-and-models"]
related = ["charcoal-greenfield-context"]
+++

# Specify First, Code Later: A Matched Comparison of Spec-Driven and Vibe Coding

## Scope and currency

The [conference paper](https://iscap.us/proceedings/2026/pdf/6729.pdf), by Sacout, Sacout and Lang, is dated November 2026; the exact day is unknown. Atlas checked pages 1 and 7–8 by extracting text from the publisher’s PDF on 2026-12-15. The publisher index uses a different title; the title above follows the PDF. Recheck if the paper or comparison changes. Artifact availability, independent reproduction and author interests are unknown.

Topics: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification), [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Staged specifications improved average exercise scores at substantial resource cost

Sacout, Sacout and Lang compared 296 matched Python exercise pairs using Spec Kit-style stages versus single-call free prompting, not a full agent workflow ([paper, pp. 1, 7–8](https://iscap.us/proceedings/2026/pdf/6729.pdf#page=7)). Weighted score rose 9.2 percentage points and full passes rose from 156 to 173. The staged condition used 28.0 times the tokens and 14.9 times the elapsed time. This paired design supports a comparison within these exercises, but task distribution and staging limit transfer to production work. Dollar cost, human acceptance, human effort and total cost are unknown; a full test pass is not human acceptance.

qualifies: [Charcoal's account of specification-first coding](charcoal/03-greenfield-context.md#partial-credit-can-hide-fewer-completions) — the same study compares staged generation with a single-call baseline, not complete human-agent workflows; the two records are not independent.

### Weighted score and full passes diverged for one model and difficulty

GPT-5.4-mini on hard exercises gained 8.1 percentage points in weighted score while its full-pass rate fell 8 points ([paper, pp. 7–8](https://iscap.us/proceedings/2026/pdf/6729.pdf#page=7)). The subgroup count and uncertainty are not established here. Partial correctness and complete passing are different outcomes, and neither measures human acceptance.
