---
id: US-507
title: "Propose wizard voice capture via tobor-kit voice components"
slug: "propose-wizard-voice-capture"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "L"
tags: [propose-wizard, tobor-kit, voice, frontend, lit]
---

# US-507: Propose wizard voice capture via tobor-kit voice components

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** pitch a new or changed NPL convention by voice inside the site — a push-to-talk wizard built on the tobor-kit `<tobor-voice-session>` / `<tobor-voice-agent>` browser components —
**So that** I can propose a convention the moment I notice the gap, speaking naturally instead of filling in a form, from any device with a browser.

## Acceptance Criteria

- [ ] Given the propose wizard page, when it loads, then it pulls the tobor-kit voice component from the CDN (`https://cdn.derobot.is/tobor-kit/latest/components/voice-session/voice-session.js`, or `voice-agent` for the full bubble) — matching the site's existing tobor-kit consumption pattern.
- [ ] Given a browser session, when Mika holds push-to-talk, then their spoken pitch is captured as a live transcript (surfaced via the component's `tobor-voice-state` / `tobor-voice-transcript` events) and shown back to them for confirmation.
- [ ] Given the UI-island charter (no secrets in components), when the wizard connects, then engine credentials are minted server-side (ephemeral creds via the backend voice-session flow) and never appear in the component or page.
- [ ] Given a user without microphone permission or on an unsupported browser, when the wizard opens, then a typed composer fallback offers the same proposal flow.
- [ ] Given the voice engine, when configured, then it is adapter-based (openai-realtime / qwen-realtime adapters) and switchable by config — no engine hardcoded in the page.

## Notes

- Decision Q1: wizard = tobor-kit browser component (Lit, mic+TTS); no desktop-harness dependency.
- `<tobor-voice-agent>` gives the richer surface (transcript, composer, attachments, avatars) — the wizard story in US-508 decides how much of it is used; assume voice-session (lighter) for v1 capture with the option to upgrade.

## Dependencies

- US-501 (shell); US-508 consumes the captured transcript.

## Open Questions

- Default engine: openai-realtime vs qwen-realtime — assumed adapter-configurable with openai-realtime default (coordinator to confirm).
