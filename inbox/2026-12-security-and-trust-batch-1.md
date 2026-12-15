# Security and trust batch 1

- Origin: supplied. Public sources cited in earlier research notes on agent
  security, threat modelling and incidents against coding agents. Not a
  search for new sources. Each curated source was re-read on 2026-12-15 from
  its arXiv abstract page and HTML full text, fetched directly. Two web
  searches on 2026-12-15 only confirmed locators for deferred items, with the
  public queries `Meta "Agents Rule of Two" prompt injection blog` and
  `OWASP Top 10 for Agentic Applications 2026 genai.owasp.org`.
- Selection: primary studies that measure whether a boundary against
  untrusted content holds, or whether an agent games its own checks, with
  counterevidence included deliberately. Guidance, catalogues, incident
  reports and news are deferred below.
- Overlap with main: the
  [Advance threat-model research](../library/advance/checks/advance-checks-threat-evidence.md)
  record on main summarizes EvilGenie and Gomez secondhand; those two
  records link to it as the same studies, not independent evidence. Its incident accounts
  (TrustFall, GitSpawn, s1ngularity, MCPoison) remain deferred here.

## Dispositions

- [Nasr et al., "The Attacker Moves Second", arXiv 2510.09023](https://arxiv.org/abs/2510.09023):
  curated as [nasr-2025-attacker-moves-second](../library/security-and-trust/nasr-2025-attacker-moves-second.md).
  Challenges recognition-based defenses; its appendix G.1 exclusion of
  plan-first designs qualifies what it covers.
- [Debenedetti et al., "Defeating Prompt Injections by Design" (CaMeL), arXiv 2503.18813](https://arxiv.org/abs/2503.18813):
  curated as [debenedetti-2025-camel](../library/security-and-trust/debenedetti-2025-camel.md).
  Introduces control-flow isolation with provenance; the per-model utility
  table qualifies the abstract's 77% against 84%.
- [Peters-Gill et al., "Can CaMeLs Talk?", arXiv 2610.05640](https://arxiv.org/abs/2610.05640):
  curated as [peters-gill-2026-multi-camel](../library/security-and-trust/peters-gill-2026-multi-camel.md).
  Extends CaMeL to agent trees; challenges composition of per-agent security.
- [Foerster et al., "CaMeLs Can Use Computers Too", arXiv 2601.09923](https://arxiv.org/abs/2601.09923):
  curated as [foerster-2026-camel-computer-use](../library/security-and-trust/foerster-2026-camel-computer-use.md).
  Introduces branch steering as a residual class for plan-first designs.
- [Gabor et al., "EvilGenie", arXiv 2511.21654](https://arxiv.org/abs/2511.21654):
  curated as [gabor-2025-evilgenie](../library/security-and-trust/gabor-2025-evilgenie.md).
  Supports the Charcoal test-strategy claims with direct measurements.
- [Gomez, "Can escalation channels redirect reward hacking toward defect disclosure?", arXiv 2608.29460](https://arxiv.org/abs/2608.29460):
  curated as [gomez-2026-escalation-channels](../library/security-and-trust/gomez-2026-escalation-channels.md).
  Introduces a tested intervention for agents gaming defective checks.
- [Beurer-Kellner et al., "Design Patterns for Securing LLM Agents against Prompt Injections", arXiv 2506.08837](https://arxiv.org/abs/2506.08837):
  deferred; a pattern catalogue with case studies, to curate with
  architecture guidance.
- [Dongol, "On the Relative Security of Prompt Injection", arXiv 2611.11506](https://arxiv.org/abs/2611.11506):
  deferred; single-author mechanised model, venue and date unconfirmed.
- [Donno et al., "Authorization Propagation in Agent2Agent Systems", arXiv 2611.07050](https://arxiv.org/abs/2611.07050):
  deferred; one synthetic experiment, date and venue unconfirmed.
- Kurakin et al. (Google DeepMind), adaptive red-teaming technical report,
  fall 2026: deferred; no stable public locator was recorded in the earlier
  notes.
- [Zhong, Raghunathan and Carlini, ImpossibleBench, arXiv 2510.20270](https://arxiv.org/abs/2510.20270):
  duplicate avoided; a primary record is being curated in the parallel
  Verification batch, and is covered secondhand on main in
  [Charcoal's test-strategy chapter](../library/charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior).
- [CAPMAS, arXiv 2609.06500](https://arxiv.org/abs/2609.06500) and
  [AGENTCAP, arXiv 2611.00729](https://arxiv.org/abs/2611.00729), both on
  capability-based authorization for agents: deferred from the Verification
  batch to a later security batch; not yet read.
- [Meta, "Agents Rule of Two"](https://ai.meta.com/blog/practical-ai-agent-security/):
  deferred; vendor guidance without a measured outcome.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), published 2025-12-09:
  deferred; a risk catalogue, useful as vocabulary rather than evidence.
- Cloud Security Alliance MAESTRO threat-modelling framework (2025-02-06):
  deferred; framework description without outcome evidence; locator to be
  recorded at curation.
- Anthropic engineering account of sandboxing and egress control
  (2026-05-25): deferred; a vendor engineering account to curate with
  containment sources, after re-reading the live page.
- MemForm memory-poisoning evaluation: deferred; read only in summary in
  earlier notes, primary locator not recorded.
- Incident reports against coding agents: TrustFall (Help Net Security,
  2026-05-07), instruction-file poisoning and GitSpawn (Cloud Security
  Alliance research notes, 2026-10-27 and 2026-09-03), s1ngularity / nx
  (Okta), MCPoison (CVE-2025-54136): deferred; secondary reports to curate
  with primary advisories where they exist.

## Knowledge changes

- New synthesis:
  [Where do boundaries against untrusted content hold?](../syntheses/where-do-boundaries-against-untrusted-content-hold.md)
- New question:
  [When does a structural boundary against untrusted content hold, and at what utility cost?](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost)
- Existing records: EvilGenie supports two claims in
  [Charcoal's test-strategy chapter](../library/charcoal/15-test-strategy.md)
  with direct measurements; those claims are unchanged. EvilGenie and Gomez
  confirm figures that the
  [Advance threat-model research](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
  reports from partial digests; that record is unchanged.
- Glossary: no change needed.
- Remaining gaps: no curated source tests a coding harness on real
  repositories against injected instructions, or attacks a plan-first
  design adaptively.
