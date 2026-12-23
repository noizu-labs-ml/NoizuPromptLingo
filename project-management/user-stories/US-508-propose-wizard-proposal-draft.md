---
id: US-508
title: "Propose wizard turns capture into a reviewable convention proposal draft"
slug: "propose-wizard-proposal-draft"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "M"
tags: [propose-wizard, spec-preview, frontend]
---

# US-508: Propose wizard turns capture into a reviewable convention proposal draft

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** the propose wizard to turn my spoken/typed pitch into an editable draft proposal — suggested section, element name, and a spec preview rendered like a real convention page —
**So that** my pitch arrives as a reviewable artifact shaped like the thing I'm proposing, not a wall of transcript.

## Acceptance Criteria

- [ ] Given a confirmed transcript (from US-507) or typed pitch, when the wizard processes it, then it produces a structured draft: target section, proposed element name, description, and sketch attributes.
- [ ] Given the draft, when displayed, then a spec preview renders the proposal as it would look on a reference page (reusing the US-502/US-503 presentation) so the reviewer sees form, not raw text.
- [ ] Given the draft, when Mika edits it, then edits are preserved and the preview updates live.
- [ ] Given a finished draft, when submitted, then the wizard completes with clear confirmation and gives the author an exportable artifact (copyable markdown/YAML draft) — no silent dead end.
- [ ] Given the existing `POST /api/v1/npl/spec` SpecPanel, when the wizard renders previews, then it reuses that endpoint's rendering rather than a parallel implementation.

## Notes

- Proposal intake has no backend today; v1 scope is draft + export, not server-side proposal storage (see Open Questions).

## Dependencies

- US-507 (capture); US-502/US-503 (presentation components).

## Open Questions

- Proposal destination after draft: no propose-persistence API exists. Assumed v1 = exportable draft (copy/download) handed to the existing contribution path (GitHub on `noizu-labs-ml/NoizuPromptLingo`); persistent in-site proposal queue is future scope — coordinator to confirm.
