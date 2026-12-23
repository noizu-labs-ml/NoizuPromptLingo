---
id: US-506
title: "DB-driver and VFS-mount integration instructions with download and view-source links"
slug: "db-driver-vfs-mount-instructions"
personas: [P-001, P-010]
epic: "Conventions Site Rework"
priority: "should-have"
complexity: "M"
tags: [docs, integrations, vfs, mcp-vfs, agent-kit]
---

# US-506: DB-driver and VFS-mount integration instructions with download and view-source links

**Persona(s)**: Jordan Vance, The Harness Operator (P-001); Mika Osei, The Prompt Author (P-010)
**Priority**: Should-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Jordan, the Harness Operator (P-001),
**I want to** an integration page that honestly explains how NPL convention data is stored and consumed today (file-backed YAML), how to mount it into an agent's workspace via VFS, and where to download or read the source of each piece,
**So that** I can wire NPL into my harness or a VFS mount without reverse-engineering repos, and without being sold a database driver that doesn't exist.

## Acceptance Criteria

- [ ] Given the integration doc, when read, then it describes the actual storage reality: definitions are file-backed YAML (`conventions/*.yaml` at repo root, byte-identical served copy at `backend/priv/conventions/*.yaml`) — with NO invented `db_driver` abstraction presented as existing.
- [ ] Given a reader who wants DB-backed storage, when the doc covers it, then it presents the house pattern honestly as a pattern to follow (per-slug Postgres schema + Redis keyspace, in the style of `domains/memory/{store.ex,weaviate_store.ex}` and `domains/mock_mcp/data_store.ex`) and labels it as not shipped for NPL definitions.
- [ ] Given a reader who wants to mount conventions into a tool workspace, when the doc covers it, then it documents the in-platform VFS plane: agent-kit-mcp mounts `/tobor/_npl/conventions/{section}.yaml` and `/tobor/_npl/spec.md`, with a link to `https://github.com/the-robot-lives/agent-kit-mcp`.
- [ ] Given a standalone (non-platform) user, when the doc covers it, then it documents the `mcp-vfs` route: the `mcp-mount` escript (auth → snapshot → change events → push-back with debounce, `.conflict-<ts>` files, `--ro` flag) with download and view-source links to `https://github.com/the-robot-lives/mcp-vfs`.
- [ ] Given any tooling mentioned, when referenced, then a download/view-source link block covers all three repos: mcp-vfs, agent-kit-mcp, and NoizuPromptLingo (`https://github.com/noizu-labs-ml/NoizuPromptLingo`).
- [ ] Given the doc, when rendered, then it lives inside the reference shell (US-501) with the standard sidebar and TOC treatment.

## Notes

- Honesty constraint from discovery: there is no `db_driver` abstraction anywhere in the codebase today. The doc must describe file-backed reality + VFS + the house driver pattern without claiming a shipped NPL DB driver.

## Dependencies

- US-501 (placement in the reference shell).

## Open Questions

- Placement: `reference/integrations` inside the conventions browser vs a top-level docs route — assumed reference section under the conventions browser (coordinator to confirm).
