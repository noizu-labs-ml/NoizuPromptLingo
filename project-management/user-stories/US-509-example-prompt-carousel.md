---
id: US-509
title: "Data-driven example-prompt carousel on the public site"
slug: "example-prompt-carousel"
personas: [P-008, P-010]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "M"
tags: [examples, carousel, frontend, landing]
---

# US-509: Data-driven example-prompt carousel on the public site

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008); Mika Osei, The Prompt Author (P-010)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** browse a larger, navigable carousel of real prompt examples on the public site,
**So that** I can see the breadth of what NPL does across many scenarios instead of the same four hardcoded snippets.

## Acceptance Criteria

- [ ] Given the site today, when the carousel ships, then the hardcoded `EXAMPLES` array (4 entries in `frontend/src/app/page.tsx`) is replaced by a data-driven example collection supporting notably more entries.
- [ ] Given the carousel, when browsing, then it supports keyboard, pointer, and touch navigation with visible position state, and examples are individually linkable (URL/addressable) so Mika can send one to a client.
- [ ] Given an example card, when rendered, then it links to the relevant conventions reference pages so a curious reader can go from "what is this example doing?" to the exact syntax involved.
- [ ] Given example content, when curated, then it is maintainable as data (content file or existing showcase API source) rather than JSX constants, so adding an example is a content change, not a code change.
- [ ] Given the landing page, when the carousel renders, then it does not regress existing landing content or the DB-backed `/showcase` surface.

## Notes

- Every example must additionally carry the paired lingo/non-lingo versions (US-510) and an eval link (US-511) — those are the substance requirements; this story is the browsing surface.

## Dependencies

- US-510, US-511 supply per-example content; ships with at least the content available at build time.
