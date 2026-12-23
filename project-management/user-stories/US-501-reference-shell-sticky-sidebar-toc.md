---
id: US-501
title: "Conventions browser reference shell with sticky grouped sidebar and on-this-page TOC"
slug: "reference-shell-sticky-sidebar-toc"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "M"
tags: [conventions-browser, navigation, frontend, semtext-layout]
---

# US-501: Conventions browser reference shell with sticky grouped sidebar and on-this-page TOC

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** browse the NPL conventions in a docs-grade shell — a sticky left sidebar with grouped section navigation plus an "on this page" anchor TOC beside the content column,
**So that** I can hold my place in the catalog while deep-diving a single convention and jump within long reference pages without losing context.

## Acceptance Criteria

- [ ] Given the conventions browser at `frontend/src/app/app/[orgId]/npl-conventions`, when it renders, then a sticky left sidebar (semtext.dev-style, ~`w-52`) shows navigation grouped by convention section (npl, syntax, declarations, directives, prefixes, prompt-sections, special-sections, pumps) sourced from the section/tag registry — not hardcoded strings.
- [ ] Given a reference page with multiple headings, when the user scrolls, then the "on this page" anchor TOC highlights the current heading and clicking an anchor scrolls to it without a full page reload.
- [ ] Given any reference page, when it renders, then there are NO prev/next pagination links anywhere in the shell (sidebar-only navigation, per the semtext.dev pattern).
- [ ] Given the sidebar, when the user selects a different convention/section, then the selection is reflected in the URL so the state is shareable and survives reload.
- [ ] Given keyboard-only use, when tabbing through the shell, then focus moves sensibly through sidebar → content → TOC with no traps.

## Notes

- This is the structural port of the semtext.dev reference layout (Next + Tailwind + Lit there; promptlingo.dev is Next 15 + Tailwind, so the pattern ports directly).
- Replaces the navigation portion of the ~530-line client component `npl-conventions/page.tsx`; the existing `CodeBlock`/`SpecPanel` capabilities stay.

## Dependencies

- None (foundational for US-502–US-506).
