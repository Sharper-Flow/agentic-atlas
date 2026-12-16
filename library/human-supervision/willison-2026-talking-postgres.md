+++
id = "willison-2026-talking-postgres"
title = "How AI is changing software development with Simon Willison"
source = "Giordano, C. How AI is changing software development with Simon Willison. Talking Postgres, episode 42, 2026-08-14. https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison"
kind = "practitioner interview"
date = "2026-08-14"
topics = ["human-supervision", "verification"]
related = []
+++

# How AI is changing software development with Simon Willison

## Scope and currency

Talking Postgres host Claire Giordano, of Microsoft, interviews Simon Willison, an independent developer and creator of Datasette. Microsoft sponsors the show; Willison has an interest in his projects. This record uses the [publisher transcript](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript), last checked 2026-12-15. Revisit after changes in agent capabilities or the developer's practices. Topics: [Human supervision](../../TOPICS.md#human-supervision) and [Verification](../../TOPICS.md#verification).

## Evidence

### Willison uses explainability as his personal shipping standard

At [22:51](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript#t=0h22m51s), Willison says his gold standard is “could I explain this to somebody else?” before shipping a change bearing his name. At 30:49–32:43 he describes actively requesting small changes as a way to engage with large generated changes. This is personal practice and judgment, not a test that explainability ensures correctness; independent reproduction and general applicability are unknown.

### Understanding and acceptance can lag code generation

At [34:21](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript#t=0h34m21s), Willison reports an unreviewed Datasette branch with a claimed 39% speed improvement. At 35:40–38:42 he estimates acceptance may require hours or days and says, “I don't have the cognitive capacity to stay on top of 100 times the amount of code” ([37:50](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript#t=0h37m50s)). The performance claim is not verified here, and the branch had not been landed. His capacity claim is opinion rather than a measured threshold; independent reproduction is unknown.

### Low construction cost does not decide whether a feature is worthwhile

At [51:57](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison#t=51m57s), Willison argues that cheap features should still be selected, not all shipped. This is prioritization advice, not a comparative experiment; applicability depends on maintenance obligations and user needs. Independent reproduction is not applicable to the advice.
