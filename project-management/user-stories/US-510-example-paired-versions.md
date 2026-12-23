---
id: US-510
title: "Every carousel example shows paired non-lingo and lingo versions"
slug: "example-paired-versions"
personas: [P-008, P-010]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "S"
tags: [examples, carousel, content, comparison]
---

# US-510: Every carousel example shows paired non-lingo and lingo versions

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008); Mika Osei, The Prompt Author (P-010)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** see every example prompt in two versions — the same prompt without NPL and with NPL, side by side or toggleable —
**So that** I can judge what NPL actually changes for a prompt I recognize, without taking the improvement on faith.

## Acceptance Criteria

- [ ] Given any example in the carousel (US-509), when displayed, then both a non-NPL baseline version and the NPL version of that prompt are present — an example without both is a content defect, not a display option.
- [ ] Given the pair, when displayed, then the reader can view them side by side (wide) or toggle between them (narrow) with consistent framing ("same prompt, without and with NPL").
- [ ] Given either version, when the reader wants it, then each pane has a copy button.
- [ ] Given the NPL version, when displayed, then the conventions it uses are identifiable (linked tags or a short "uses:" line) so the reader can jump to their reference pages.

## Notes

- This is the core persuasion mechanism of the site rework for evaluators; it must hold for every example, including ones added later — enforce in content review, not just UI.

## Dependencies

- US-509 (carousel surface).
