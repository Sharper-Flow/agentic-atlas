# Adoption batch 1

- Origin: supplied. Public sources cited in earlier research notes on
  bringing agents into existing repositories. Not a search for new sources.
  Each arXiv source was re-read on 2026-12-15 from its abstract page and
  HTML full text, fetched directly. One web search on 2026-12-15 located the
  Sadowski et al. article, with the public query
  `Sadowski "Lessons from building static analysis tools at Google" Communications of the ACM 2018`;
  that article and the Lutellier thesis were read through a fetch tool that
  returns a model-written summary of the page; the Sadowski quotations
  were then rechecked verbatim against the CACM page. The Advance
  brownfield research record on main is a secondary account of three of
  these sources; the records link to it.
- Selection: primary studies of what an existing repository already holds
  (configuration, owners), what can be recovered from it (use cases,
  business rules), and one large-scale practice report on adopting checks
  in existing code.

## Dispositions

- [Galster et al., "Harness Engineering for Agentic AI Coding Tools", arXiv 2602.14690](https://arxiv.org/abs/2602.14690):
  curated as [galster-2026-harness-engineering-configuration](../library/adoption/galster-2026-harness-engineering-configuration.md).
  Introduces a prevalence baseline; v5 counts differ from earlier versions.
- [Xiao et al., "UCRBench", arXiv 2512.13360](https://arxiv.org/abs/2512.13360):
  curated as [xiao-2025-ucrbench-use-case-recovery](../library/adoption/xiao-2025-ucrbench-use-case-recovery.md).
  Introduces omission rates for use-case recovery.
- [Agrawal et al., "From Code to Requirements", arXiv 2609.22719](https://arxiv.org/abs/2609.22719):
  curated as [agrawal-2026-business-rules-reverse-engineering](../library/adoption/agrawal-2026-business-rules-reverse-engineering.md).
  An industry case; its cost claim is a modeled comparison and is recorded
  as such.
- [Lulla, Kula and Treude, "Automated Code Review Assignments", arXiv 2512.05551](https://arxiv.org/abs/2512.05551):
  curated as [lulla-2025-codeowners-review-assignments](../library/adoption/lulla-2025-codeowners-review-assignments.md).
  v3 adherence figures replace those in earlier notes.
- [Sadowski et al., "Lessons from Building Static Analysis Tools at Google", CACM 61(4), DOI 10.1145/3188720](https://doi.org/10.1145/3188720):
  curated as [sadowski-2018-static-analysis-lessons](../library/adoption/sadowski-2018-static-analysis-lessons.md).
  Corrects earlier notes: 16% is the share of reviewed warnings fixed, not
  of all warnings. Distinct from the existing
  [code review case study](../library/code-review/sadowski-2018-code-review-at-google.md).
- [Vijayvergiya et al., AutoCommenter, AIware 2024](https://doi.org/10.1145/3664646.3665664):
  duplicate; already curated as
  [vijayvergiya-2024-autocommenter](../library/code-review/vijayvergiya-2024-autocommenter.md).
- [Gloaguen et al., "Evaluating AGENTS.md", arXiv 2602.11988](https://arxiv.org/abs/2602.11988):
  duplicate; already curated as
  [gloaguen-2026-evaluating-agents-md](../library/gloaguen-2026-evaluating-agents-md.md).
- [Chatlatanagulchai et al., "Agent READMEs", arXiv 2511.12884](https://arxiv.org/abs/2511.12884)
  and ["Context Engineering for AI Agents in Open-Source Software", arXiv 2510.21413](https://arxiv.org/abs/2510.21413):
  deferred; covered secondhand in
  [Charcoal's architecture-documentation chapter](../library/charcoal/06-architecture-documentation.md);
  to curate with a batch on context-file content.
- ["Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories", arXiv 2607.27250](https://arxiv.org/abs/2607.27250):
  deferred; covered secondhand in [the Advance context-files brief](../library/advance/briefs/context-files.md);
  belongs with the context-file evidence; earlier notes describe
  it as small and underpowered.
- ["When Instruction Files Go Stale", arXiv 2611.09802](https://arxiv.org/abs/2611.09802):
  duplicate avoided; being curated in the parallel Verification batch.
  Update: curated in the Decision governance batch as
  [mehtiyev-2026-stale-instruction-files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md).
- ["Reverse Engineering User Stories from Code using Large Language Models", arXiv 2509.19587](https://arxiv.org/abs/2509.19587):
  deferred; competitive-programming snippets scored by text similarity.
- [CodeWiki, arXiv 2510.24428](https://arxiv.org/abs/2510.24428):
  deferred; model-judged documentation rubric.
- [Allamanis et al., "Learning Natural Coding Conventions", arXiv 1402.4182](https://arxiv.org/abs/1402.4182):
  deferred; convention mining predating agents; earlier notes read the
  abstract only.
- ["Examining Ownership Models in Software Teams", arXiv 2405.15665](https://arxiv.org/abs/2405.15665):
  deferred; to curate with the CODEOWNERS record in a decision-governance
  batch.
- [Lutellier, "Measuring the Impact of Code Dependencies on Software Architecture Recovery Techniques", University of Waterloo thesis, 2015](https://core.ac.uk/download/144148508.pdf):
  deferred. Earlier notes cited this file as the ICSE 2015 and TSE 2017
  paper; it is the master's thesis. The thesis reports that "the overall
  accuracy is low for all recovery techniques" on five systems. The
  peer-reviewed papers were not reached and should be curated instead.
- [Spec Kit, "Adopting Spec Kit in an existing project"](https://github.github.com/spec-kit/guides/existing-projects.html)
  and [Kiro steering documentation](https://kiro.dev/docs/steering/):
  deferred; vendor guidance without measured outcomes.
- [Pillar Security, "Rules File Backdoor"](https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents):
  deferred to a later security batch on instruction-file poisoning.
- [Wikipedia, "Characterization test"](https://en.wikipedia.org/wiki/Characterization_test):
  rejected; a tertiary source.

## Knowledge changes

- New synthesis:
  [What can be recovered when agents join an existing project?](../syntheses/what-can-be-recovered-when-agents-join-an-existing-project.md)
- New question:
  [Should agent adoption on an existing project start with an inventory or per change?](../questions/questions.md#should-agent-adoption-on-an-existing-project-start-with-an-inventory-or-per-change)
- Existing records: the Sadowski static-analysis record extends a proposal
  in [Charcoal's static-checks chapter](../library/charcoal/13-static-checks.md#ratcheting-existing-debt-needs-exception-review);
  that chapter is unchanged.
- Glossary: no change needed.
- Remaining gaps: no curated source measures accepted agent changes on an
  existing repository, or compares inventory-first with per-change
  adoption.
