---
id: US-502
title: "Reference detail page header with breadcrumb, element badge, description, tag chips, and children"
slug: "reference-detail-page-header"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "S"
tags: [conventions-browser, reference-pages, frontend]
---

# US-502: Reference detail page header with breadcrumb, element badge, description, tag chips, and children

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** open a convention as a full reference page that opens with a breadcrumb line, the element's H1 name, an element badge, its description, and tag chips, with its child elements listed,
**So that** every convention reads like a proper doc page instead of a modal popup I can't link into cleanly.

## Acceptance Criteria

- [ ] Given a convention element, when its reference page renders, then the header shows: a plain-text breadcrumb (section › element), the element name as H1, a badge distinguishing its kind/section, and the description text.
- [ ] Given the element's tag metadata in `conventions/*.yaml`, when the page renders, then tags render as chips that link to a filtered view of elements sharing that tag.
- [ ] Given an element that declares children, when the page renders, then a Children section lists child elements with links to their reference pages.
- [ ] Given all header content, when rendered, then it is derived from the conventions YAML source of truth (served via `/api/v1/npl/*`) — no hardcoded per-element copy in the frontend.
- [ ] Given the old `ConventionDetail` modal, when reference pages exist, then element links open the full page (URL-addressable) rather than the modal.

## Notes

- Replaces the `ConventionDetail` modal as the primary drill-in surface; the modal may remain as a quick-peek fallback but reference links must be page-based.

## Dependencies

- US-501 (renders inside the reference shell).
