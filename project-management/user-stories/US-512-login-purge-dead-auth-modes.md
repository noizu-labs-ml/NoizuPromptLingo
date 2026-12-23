---
id: US-512
title: "Login page purge of dead auth modes and fake provider buttons"
slug: "login-purge-dead-auth-modes"
personas: [P-008, P-001]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "S"
tags: [login, auth, cleanup, trust]
---

# US-512: Login page purge of dead auth modes and fake provider buttons

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008); Jordan Vance, The Harness Operator (P-001)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** the login page to offer only the auth modes that actually work — password and Authentik SSO —
**So that** I never waste a login attempt on a magic-link form or a social button that goes nowhere, and the product reads as maintained rather than abandoned.

## Acceptance Criteria

- [ ] Given the login page (`frontend/src/app/login/page.tsx` + `components/auth-card.tsx`), when rendered, then only two auth options are present: password login and Authentik SSO.
- [ ] Given the dead modes, when the cleanup ships, then the magic-link and OTP UI flows are deleted from the login surface (consistent with the backend's intentionally-disabled state at `router.ex` L213-218 — frontend purge, no backend resurrection).
- [ ] Given the provider row, when the cleanup ships, then the Google / GitHub / Facebook / LinkedIn / SAML provider buttons are removed entirely — no hidden/disabled buttons.
- [ ] Given a returning user who previously saw the removed modes, when they load the login page, then nothing references the removed flows (no dead links, no orphaned copy or help text).
- [ ] Given the freed card space, when the purge ships, then it is left clean for the reference-links block (US-513) rather than filled with new clutter.

## Notes

- Decision Q3. Deletion is the feature — acceptance is the absence, verified by rendering the page and by grepping the auth components for the removed modes.

## Dependencies

- None; US-513 fills the space this frees.
