---
id: US-503
title: "Attributes table on every reference page"
slug: "reference-attributes-table"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "M"
tags: [conventions-browser, reference-pages, frontend]
---

# US-503: Attributes table on every reference page

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** read each convention's attributes in a structured table — Name, Type, Required, Default, Values, Description —
**So that** I can see a convention's exact parameter surface at a glance instead of inferring it from prose or raw YAML.

## Acceptance Criteria

- [ ] Given a convention element with attributes, when its reference page renders, then an Attributes table renders with the columns Name, Type, Required, Default, Values, Description in that order.
- [ ] Given an attribute with no default or no enumerated values, when the table renders, then the cell shows an explicit empty marker (e.g. "—") rather than a blank or the string "undefined".
- [ ] Given every element in the 8 source files (`conventions/*.yaml`), when its page renders, then the table renders without error — elements with no attributes show a "no attributes" state rather than an empty table skeleton.
- [ ] Given a wide table on a narrow viewport, when it renders, then it scrolls horizontally within the content column without breaking the shell layout.
- [ ] Given the attribute data, when rendered, then it comes from the conventions YAML via the API, so a YAML edit and docs regen update the table without frontend changes.

## Notes

- Data shape risk: the current `/api/v1/npl/conventions` payload may not surface all six fields (e.g. Required/Default); if the YAML carries them but the API drops them, extend the serializer rather than hardcoding in the frontend.

## Dependencies

- US-501, US-502 (page shell and header).
