---
id: US-505
title: "Getting-started guide for NPL"
slug: "getting-started-guide"
personas: [P-008, P-010]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "M"
tags: [docs, onboarding, frontend]
---

# US-505: Getting-started guide for NPL

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008); Mika Osei, The Prompt Author (P-010)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** a plain-language getting-started page that explains what NPL is, shows one copy-pasteable `NPLLoad` expression, and points me to the conventions browser and examples,
**So that** I can go from "what is this?" to a working convention block in about ten minutes without a synchronous walkthrough.

## Acceptance Criteria

- [ ] Given the site, when a visitor looks for orientation, then a getting-started page exists and is reachable from the landing page and the conventions sidebar (US-501) within one click.
- [ ] Given the guide, when read, then it covers in order: what NPL is (one paragraph, low jargon), how an agent loads conventions (one `NPLLoad` expression example, copyable), what the conventions browser is for, and where to see examples that contrast NPL vs non-NPL.
- [ ] Given the guide's code snippets, when displayed, then each has a copy button and uses the real DSL (e.g. `syntax#placeholder:+2 directives -pumps`) exactly as the MCP accepts it.
- [ ] Given a non-native English reader, when the guide is written, then it avoids unexplained MCP/JWT jargon and links each term's first use to its reference page.
- [ ] Given the guide, when conventions YAML changes, then any convention-specific snippets in the guide trace to the source of truth (or are validated in CI) so the guide cannot silently rot.

## Notes

- Deliberately file-backed/static content (not DB-backed) to match the repo's docs posture; markdown pipeline (`marked` + DOMPurify) already exists in the frontend.

## Dependencies

- US-501 (sidebar placement); benefits from US-509/US-510 for the examples link target.
