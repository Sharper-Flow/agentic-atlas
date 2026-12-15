+++
id = "luitel-2024-requirements-completeness"
title = "Improving Requirements Completeness: Automated Assistance through Large Language Models"
source = "Luitel, D., Hassani, S., Sabetzadeh, M. Improving Requirements Completeness: Automated Assistance through Large Language Models. arXiv:2308.03784v2, 2024. https://arxiv.org/abs/2308.03784"
kind = "preprint"
date = "2024-02-14"
topics = ["intent"]
related = []
+++

# Improving Requirements Completeness with Large Language Models

## Scope and currency

- Source date: arXiv v2, 2024-02-14, extending a REFSQ 2023 paper. The arXiv
  comment says it was accepted at the Requirements Engineering Journal
  (REFSQ'23 special issue); the published version was not checked.
- Last checked: 2026-12-15, HTML full text including the limitations
  section.
- Stale triggers: tests with generative models or with real, expert-judged
  omissions.
- Topic: [Intent](../../TOPICS.md#intent).

## Evidence

### Masked-word prediction recovered about 38% of withheld terms at about 12% precision

- Author's claim, source and locator: on 40 documents from the PURE
  requirements dataset (15 domains), the authors mask one noun or verb at a
  time and ask BERT for 15 predictions per mask; a prediction counts as
  relevant if its GloVe cosine similarity to a withheld term is at least 0.85
  (sections 4.2, 5.4 and 5.5). At 15 predictions, about 38% of withheld terms
  were hinted at ("coverage") and about 12% of predictions were relevant
  ("accuracy") (section 5.6, figure 6), beating three simple baselines,
  including WordNet synonyms (figure 7, table 4). A learned filter traded
  coverage for accuracy. When half of each document was withheld, the
  moderate setting raised accuracy by
  about 21 points and lowered coverage by about 12. When only 10% was
  withheld, closer to a nearly complete document, unfiltered accuracy was
  about 2%, and the filters raised it by only about 2 to 6 points (section
  5.6, tables 6 and 7).
- Evidence and conditions: simulated omissions by withholding content, with no
  domain experts (section 7.1).
- Source quality and rationale: limited. Methods are public; the authors are
  at the University of Ottawa with no product interest stated. The authors
  name the simulated omissions and the size and diversity of the dataset as
  limitations.
- Independent reproduction: unknown. The authors cite a replication package
  at [bit.ly/REJ-BERT-2023](https://bit.ly/REJ-BERT-2023); its contents were
  not checked.
- Applicability: suggesting missing terminology to an analyst, not deciding
  completeness; an encoder model, not a current generative one.
- Limitations and unknowns: no user study; at low levels of missing content,
  false positives dominate.
- Relations: none.

## Findings

A language model can surface some missing terms in requirements, but most
suggestions are noise, so it supports an analyst's review rather than
replacing it.
