+++
id = "bravo-lillo-2014-pop-up-fatigue"
title = "Harder to Ignore? Revisiting Pop-Up Fatigue and Approaches to Prevent It"
source = "Cristian Bravo-Lillo, Lorrie Cranor, Saranga Komanduri, Stuart Schechter and Manya Sleeper, Harder to Ignore? Revisiting Pop-Up Fatigue and Approaches to Prevent It, SOUPS 2014, 105–111, https://www.usenix.org/conference/soups2014/proceedings/presentation/bravo-lillo"
kind = "research paper"
date = ""
topics = ["human-supervision", "verification"]
related = ["wu-action-approval"]
+++

# Harder to Ignore? Revisiting Pop-Up Fatigue

## Scope and currency

Checked 2026-12-15. [Bravo-Lillo et al.](https://files.usenix.org/s3fs-public/cdn/soups14-paper-bravo-lillo.pdf)
recruited 3,071 Mechanical Turk participants; 2,567 completed the artificial
dialog experiment (p. 108, §4). The experiment extended the authors' earlier
study by varying exposure; the two reports share a research program, not
the same sample. Revisit for independent replications and realistic
coding-agent warning studies. Topics:
[Human supervision](../../TOPICS.md#human-supervision) and
[Verification](../../TOPICS.md#verification).

## Evidence

### Repeated control dialogs reduced responses to a changed instruction

Participants were asked to dismiss dialogs and look for a chance to finish
early. A status field eventually instructed them to select the newly enabled
No option. The outcome was choosing No on the first test dialog, a proxy for
attention, not direct observation of reading (pp. 107–109, §§3–4). In the
control without an attention attractor, 50 of 106 complied after one
exposure and 7 of 106 after 150 seconds (p. 109, Table 1). The authors
describe the reduction as three-fold in the abstract; the actual comparison
depends on the exposure conditions.

The controlled comparisons support an effect in this task. Some participants
may have kept choosing Yes after reading the instruction, although the authors
found no response-time lag suggesting this, or may have assumed No remained
disabled (p. 110). Rapid exposure during a short artificial task differs from
real-world warnings (p. 109). Original data availability, functional status
and independent reproduction are unknown.

**Applicability — interpretation:** Repeated approval prompts for coding
agents may become easier to dismiss without attending, but this experiment
does not measure coding approvals or the effect of reducing prompt classes.
The finding **extends** [Wu et al.'s reported mental demand](wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
with an experimental warning-dialog mechanism in a different population and
task, not a replication of the survey.

### Forced interaction resisted the measured decline at a usability cost

In the same dialog experiment, Swipe required moving the pointer over the
status field, while Type required retyping the field. Neither showed a
decline in first-test compliance as exposure increased comparable to the
control; the high-contrast ANSI colour treatment did not significantly
outperform control (pp. 107, 109, Table 1). The authors note that Type's
growing compliance might reflect motivation to end a tedious task, not
attention alone (p. 109). Type imposed the greatest usability burden
(pp. 110–111). Because the attractors imposed different delays, the effects
of habituation time and exposure count could not be separated (p. 109).

The between-condition comparison is bounded by the artificial task and
short exposure; independent reproduction and artifact status are unknown.
The authors' earlier high-exposure experiment is not an independent
replication of the current exposure comparison (p. 106).

**Applicability — interpretation:** A salient confirmation may warrant
testing against habituation and operator burden. The results do not establish
that forced interaction or a fixed visual format improves coding-agent
supervision or prevents harm.
