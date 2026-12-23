---
id: P-010
name: "Mika Osei"
slug: "prompt-author"
archetype: "The Prompt Author"
segment: "primary"
tags: [prompt-engineer, content-author, contributor, voice-first, daily-reference]
---

# Mika Osei — The Prompt Author

## Demographics

| Field | Value |
|-------|-------|
| **Age** | 34 |
| **Role** | Prompt engineer / AI lead, consultancy building agent products for clients |
| **Technical Level** | Advanced (prompts and tooling; not a systems engineer) |
| **Industry** | AI consulting |
| **Location** | Accra, Ghana (works across time zones) |

## Bio

Mika writes agent system prompts and agent definitions for a living. NPL conventions are their daily vocabulary: they load convention blocks with `NPLLoad` expressions, hand-tune sections for client harnesses, and hit the conventions reference surface several times a day to check exact syntax. When a client engagement needs a convention that doesn't exist yet, Mika wants to propose it on the spot — ideally by talking it through instead of filling in a form.

## Goals

1. Find the exact syntax, attributes, and semantics of any NPL convention in under a minute, with the page staying put while they read.
2. Learn or teach a new convention from a concrete before/after: the same prompt without NPL versus with NPL.
3. Verify that a convention actually improves a prompt by looking at a public eval run, not marketing copy.
4. Pitch a new or changed convention the moment they notice the gap, without leaving the browser.

## Frustrations

1. The current conventions page is a flat catalog with a detail modal — no persistent navigation, so deep-diving loses your place in the catalog.
2. The showcase examples are a hardcoded handful with no non-NPL baseline to contrast against, so the value argument is invisible to their clients.
3. Attribute semantics (required? default? allowed values?) must be inferred from prose or raw YAML.
4. Login screens with dead buttons (magic link, OTP, a row of social providers that go nowhere) read as abandoned product and erode trust.

## Behaviors

- Keeps a conventions reference tab open all day; navigates by sidebar, not search.
- Copies the source YAML of a convention when a client asks "where is this defined?"
- Uses voice input heavily on mobile and while pair-reviewing; prefers push-to-talk over dictation.
- Links clients to eval runs as evidence; forwards URLs more often than screenshots.

## Job to Be Done

> "When I'm mid-engagement and need a convention's exact shape, want to show a client what NPL buys them, or have spotted a missing convention, I want a docs-grade reference site with honest examples and a way to pitch the gap immediately, so the site is my daily workbench instead of a brochure."

## Relationship to Product

promptlingo.dev is Mika's reference surface; the NPLLoad/NPLSpec MCP is what their agents consume. The two stay trustworthy together: the site documents the same `conventions/*.yaml` source of truth the API serves, with provenance shown. Mika churns from the site if navigation loses their place, if examples can't answer "versus what?", or if the propose path dead-ends. A clean, honest login (password + Authentik SSO, nothing fake) is the first credibility signal.

## Scenarios

1. **Mid-review syntax check** — Mika jumps from the sidebar to `directives#scope` in the conventions browser, reads the attributes table, checks the rendered example, and copies the source link into a client PR comment.
2. **Client demo** — Mika opens the examples carousel, toggles an example from non-NPL to NPL, and sends the client the evalonomi.com run link showing the measured difference.
3. **Gap pitch** — While reviewing, Mika realizes there's no convention for their use case; they hit the propose wizard, dictate the idea by voice, review the generated draft, and submit it before the call ends.
