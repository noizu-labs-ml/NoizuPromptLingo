---
id: US-504
title: "Source and rendered example panes with source-provenance footer"
slug: "reference-source-render-panes"
personas: [P-010, P-001]
epic: "Conventions Site Rework"
priority: "must-have"
complexity: "M"
tags: [conventions-browser, reference-pages, examples, provenance]
---

# US-504: Source and rendered example panes with source-provenance footer

**Persona(s)**: Mika Osei, The Prompt Author (P-010); Jordan Vance, The Harness Operator (P-001)
**Priority**: Must-have · **Status**: Draft · **Created**: 2026-10-21

## User Story

**As** Mika, the Prompt Author (P-010),
**I want to** see each convention's example as two panes — the raw NPL source next to its rendered form — with a provenance footer naming the exact source file it came from,
**So that** I can see both how to write the syntax and what it produces, and trace any example back to the YAML that defines it.

## Acceptance Criteria

- [ ] Given a convention with an example, when its reference page renders, then the Example section shows a source pane (read-only code view with copy button) and a rendered pane side by side, stacking vertically on narrow viewports.
- [ ] Given the rendered pane, when the example renders, then it shows the NPL output as the agent/framework would consume it — not just re-rendered source text.
- [ ] Given any reference page, when it renders, then a source-provenance footer names the originating YAML file (e.g. `conventions/directives.yaml`) and links to it in the public repo (`https://github.com/noizu-labs-ml/NoizuPromptLingo`).
- [ ] Given the repo's served copy (`backend/priv/conventions/*.yaml`), when provenance is shown, then the page reflects the same source of truth the API serves (repo-root `conventions/*.yaml`).
- [ ] Given the existing Monaco read-only `CodeBlock`, when panes render, then reuse it for the source pane rather than introducing a second code-viewer component.

## Notes

- The provenance footer is the honesty mechanism tying site content to `conventions/*.yaml` as single source of truth; keep it on every page even when the example is synthetic.

## Dependencies

- US-501, US-502.
