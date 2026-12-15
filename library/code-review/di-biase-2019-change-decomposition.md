+++
id = "di-biase-2019-change-decomposition"
title = "The effects of change decomposition on code review"
source = "Marco di Biase, Magiel Bruntink, Arie van Deursen and Alberto Bacchelli, The effects of change decomposition on code review—a controlled experiment, PeerJ Computer Science 5:e193 (2019), https://doi.org/10.7717/peerj-cs.193"
kind = "peer-reviewed paper"
date = "2019-05-13"
topics = ["verification"]
related = ["baum-2019-working-memory-change-ordering"]
+++

# The effects of change decomposition on code review

## Scope and currency

The [paper](https://peerj.com/articles/cs-193/) reports an asynchronous controlled review experiment with 28 volunteer professionals and graduate students, using a Java game system and a refactoring plus feature change. Last checked: 2026-12-14. Reconsider with replication on other codebases, changes or agent workflows. Topic: [verification](../../TOPICS.md#verification).

## Evidence

### Decomposing one change reduced false positives but not detected defects

Di Biase and colleagues report that decomposition “leads to fewer wrongly reported issues” but affects neither “the number of found defects” nor understanding the change rationale (abstract, Results). Reviewers also sought more context. The control reviewed tangled changes; the treatment reviewed separated concerns. The peer-reviewed controlled comparison is informative but uses a convenience sample and one Java teaching system; a null result does not prove identical effectiveness. The authors say the experiment design is available for replication; artifact functionality and independent reproduction are unknown.

This measures human review outcomes, not agent review. Accepted software results, retries, total human effort and cost are unknown. **Qualifies** [Baum and colleagues' small-change finding](baum-2019-working-memory-change-ordering.md#small-changes-had-higher-defect-detection-in-the-experiment): decomposing the same review did not increase detected defects here, whereas Baum compared distinct small and larger, more complex changes with seeded defects. These are different interventions and do not directly contradict each other.
