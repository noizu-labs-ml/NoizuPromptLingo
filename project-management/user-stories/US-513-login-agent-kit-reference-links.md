---
id: US-513
title: "Login page agent-kit reference-links block pointing to agentonomi.com"
slug: "login-agent-kit-reference-links"
personas: [P-008]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "S"
tags: [login, auth, agent-kit, content]
---

# US-513: Login page agent-kit reference-links block pointing to agentonomi.com

**Persona(s)**: Tomás Lindqvist, The Evaluating Newcomer (P-008)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Tomás, the Evaluating Newcomer (P-008),
**I want to** the space on the login card freed by the removed provider buttons to carry a small block of reference links into the agent-kit ecosystem (agentonomi.com),
**So that** while logging in I can orient to where the tools, docs, and related products live instead of staring at filler.

## Acceptance Criteria

- [ ] Given the login page after the US-512 purge, when rendered, then the freed card space holds a compact reference-links block (not a new marketing panel) with links to agentonomi.com.
- [ ] Given the block, when rendered, then it is visually secondary to the primary auth actions (password / Authentik SSO) — no layout competition with the login form.
- [ ] Given every link in the block, when clicked, then it targets a real public surface (agentonomi.com and its documented entry points) and opens safely (noopener).
- [ ] Given the block content, when maintained, then link labels and targets are data-driven (a small constants/content file) so adding or repointing a link is a content change.
- [ ] Given the block, when rendered on narrow viewports, then it reflows without pushing the login form below the fold.

## Notes

- Decision Q3: freed card space → agent-kit reference-links block → agentonomi.com. Scope is links, not embedded widgets — nothing that loads remote scripts on the login page beyond what the site already loads.

## Dependencies

- US-512 (frees the space; ships after or with it).
