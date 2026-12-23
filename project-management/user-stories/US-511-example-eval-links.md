---
id: US-511
title: "Every carousel example links to its public eval run on evalonomi.com"
slug: "example-eval-links"
personas: [P-008, P-010]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "S"
tags: [examples, evals, evalonomi, external-dependency]
---

# US-511: Every carousel example links to its public eval run on evalonomi.com

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008); Mika Osei, The Prompt Author (P-010)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** every example to link to a public, multi-turn eval run on evalonomi.com that measures the lingo-vs-non-lingo difference for that example,
**So that** my judgment rests on visible evidence rather than the site's own claim.

## Acceptance Criteria

- [ ] Given any example in the carousel (US-509), when displayed, then it carries an eval-link slot pointing at evalonomi.com (public project, multi-turn grading visible).
- [ ] Given an eval run that does not exist yet, when the example renders, then the slot renders an honest forward-reference state ("eval coming soon" / disabled link) — never a broken 404 link.
- [ ] Given promptlingo.dev, when examples are served, then no grader or eval logic runs on promptlingo.dev itself — the site only links out (decision Q4).
- [ ] Given eval runs go public later, when a link target becomes real, then updating the example is a content-data change (URL field), not a code change.

## Notes

- External dependency: evalonomi.com currently gates evals by org role; public run-sharing does not exist there yet and is tracked as its own work (ledger Q4). This story only owns the link surface + honest pending state; links may be forward-referenced.

## Dependencies

- US-509, US-510 (carousel and paired versions).

## Open Questions

- Granularity: one eval run per example vs per example-suite — assumed per-example run links (coordinator to confirm with the evalonomi.com workstream).
