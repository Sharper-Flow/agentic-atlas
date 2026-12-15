+++
id = "bainbridge-1983-ironies-of-automation"
title = "Ironies of Automation"
source = "Lisanne Bainbridge, Ironies of Automation, Automatica 19(6), 775–779 (1983), https://doi.org/10.1016/0005-1098(83)90046-8"
kind = "research paper"
date = ""
topics = ["human-supervision", "verification"]
related = ["wu-action-approval"]
+++

# Ironies of Automation

## Scope and currency

Checked 2026-12-15. [Bainbridge's paper](https://tc.ifac-control.org/4/1/newsletter/ironies-of-automation/%40%40download/file/Bainbridge1983_Automatica_Ironies%20of%20automation.pdf)
discusses industrial process control and flight-deck examples. It is a
conceptual discussion drawing on prior work, not a new experiment; it has no
new study sample. Revisit the interpretations for new empirical evidence or
changed coding-agent supervision. Topics:
[Human supervision](../../TOPICS.md#human-supervision) and
[Verification](../../TOPICS.md#verification).

## Evidence

### Automation can leave difficult residual tasks without adequate support

Bainbridge argues that designers who automate may leave operators the tasks
they cannot automate, without adequate support (p. 775, §1). In §3, p. 777,
she writes: “By taking away the easy parts of his task, automation can make
the difficult parts of the human operator's task more difficult”. This is an
argument about task allocation, not a measured effect size. The paper cites
prior literature but does not test this general claim in a new sample.
Artifacts and independent reproduction are unknown.

**Applicability — interpretation:** Coding-agent supervisors may similarly
retain demanding review and intervention work. This process-control argument
does not measure coding-agent approvals. It **extends**
[Wu et al.'s reported workload and mental demand](wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand):
Bainbridge offers a possible allocation mechanism, while Wu et al. report
survey perceptions in a different setting.

### Rare intervention can weaken skills and situational knowledge

In the process-control takeover scenario, Bainbridge argues that physical
skills deteriorate without use and that knowledge of the current process
state takes time to build (pp. 775–776, §§1.1.1–1.1.2). The paper cites
earlier work and offers a causal account rather than a new controlled test.
How much skill decays, and under which coding tasks, remains unknown;
artifact status and independent reproduction are unknown.

**Applicability — interpretation:** A supervisor who rarely intervenes in
agent work may lack current context or practice when intervention is needed.
The paper does not establish that outcome for coding agents.

### Monitoring a reliable automated process can miss abnormal events

Bainbridge cites vigilance research and argues that sustained monitoring of
rare abnormalities is difficult (p. 776, §1.1.3). She also argues that a human
cannot check rapid, complex automated decisions against rules in real time;
her “impossible task” describes that particular mismatch, not every human
review. She recommends that “automatic systems should fail obviously” to
make failure observable (p. 777, §2.1). These are a literature-based argument
and design proposal, not an evaluation of a specific alarm design. The
underlying studies were not independently assessed here; reproduction and
artifact status are unknown.

**Applicability — interpretation:** Visible agent failures may help a
supervisor decide when to inspect, but the paper does not establish a
particular notification or approval policy for coding agents.
