# ADLC modes

Status: proposal

A mode sets which zones exist and how heavy promotion is. Part of the
[agentic development lifecycle](README.md); nouns and verbs are defined in
the [model](model.md).

## Summary

| Mode | Use when | Planning zone | Promotion | Exit |
| --- | --- | --- | --- | --- |
| Foundation | Greenfield product or a major rewrite | In the repository, large and fenced | Batch, at the planning cut | Planning cut, then Build |
| Feature | A large or uncertain feature in a working product | Short-lived folder per feature, or outside the repository | Per feature, before merge | Feature merged; its planning discarded |
| Maintenance | Small changes to a product that works | None in the repository | Direct edits to the spec in the same change as the code | Not applicable |

## Foundation mode

The repository starts with `spec/` and `planning/`. Requirements, domain
rules, data model and contracts are drafted before implementation, and the
data model is tested early against real data with a walking skeleton or
disposable prototype rather than planned in isolation.

Deliberation is allowed to be broad in `planning/`, but each open choice is
tracked as a question with an owner, so it is not decided by default.
Speculative detail that binds nothing (future phases, framework comparisons,
scale guesses) stays out of the spec.

**The planning cut** ends the mode. Decided content is promoted into `spec/`,
the repository is tagged, and `planning/` is deleted from the working tree.
History keeps it. Implementation then proceeds in Build, which behaves like
Feature or Maintenance mode.

## Feature mode

A product already has a spec. A large feature gets a short-lived planning
folder named for the feature, or a planning space outside the repository
such as an issue tracker. Before the feature merges, its decisions and new
rules are promoted into `spec/` in the same reviewed change, and its planning
folder is removed.

## Maintenance mode

No planning zone exists in the repository. Ideas, notes and options live in
the issue tracker or a scratch space outside version control. A change that
alters behavior updates the affected rule or decision in `spec/` in the same
change as the code. Nothing else about planning is committed.

## Choosing a mode

Choose by the cost of a wrong guess, not by project size alone. Foundation
mode suits work where the data model or contracts will be expensive to change
once code or customers depend on them. Maintenance mode suits work where the
spec already answers the binding questions. When unsure between Feature and
Maintenance, start in Maintenance and open a feature folder only when an open
question would otherwise be decided inside code.
