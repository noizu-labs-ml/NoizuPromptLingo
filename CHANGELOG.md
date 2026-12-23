# Changelog

## 2026-11-26
- fix(tools): accords_compliance hook targets the GA model id `decision-model` (owner word 2026-11-26; `decision-model-preview` still answers on the same `/systemone` endpoint); the request prompt is now capped by named constants (window 3000 / user 1500 / response 3000 chars; window keeps head + tail, single utterances keep the head) with tests asserting the bounds (#119); re-review: `cap_window` no longer falls back silently — tiny caps shrink head + tail proportionally, a cap too small for the marker keeps the head with one warning line
- fix(meta-tools): meta tools moved to direct API inference (owner rule 2026-11-26: services call the provider API, never the local litellm proxy or groq) — `llm_client.py` defaults to the DashScope OpenAI-compatible endpoint with chat `qwen3.8-flash` / embeddings `text-embedding-v4` / image descriptions `qwen3-vl-plus` (all three ids verified live against the workspace endpoint 2026-11-26), new `NPL_LLM_BASE_URL/API_KEY/MODEL/EMBED_MODEL/VISION_MODEL` vars (key fallbacks `QWEN_API_KEY`, `DASHSCOPE_API_KEY`), legacy `NPL_LITELLM_*` proxy variables no longer read anywhere, a missing key raises one clear local error before any request, source placeholder key replaced by empty default, `inject_image_descriptions` `openai/gpt-5-mini` hard default removed; 25 new no-network tests + docs/config table updated, health probe now resolves base URL and key through the client's own resolvers and sends the key on `/models` (#120)

## 2026-11-12
- feat(tools): accords_compliance v1.1.0 — restructured Stop hook into TWO independent checks (Accords/Trinity + new reflection-tag check); each check owns its reason and cooldown sentinel (`accords-nudge-session-<sid>` / `reflect-nudge-session-<sid>`), one block joins whichever fired, neither can suppress the other; reflection check nudges long unreflected responses (≥2500 chars/≥40 lines + self-corrections / caveat-storm / length-ratio / user-correction signals) to append `<npl-intent>`/`<npl-thought>`/`<npl-reflection>` tags; mirrored in the trl-infra standalone hook at `~/.claude/hooks/accords-compliance.py`; calibration extended to 19 reflection/override/cooldown-independence cases

## 2026-11-11
- feat(npl): spec wave 1 — `conventions/*.yaml`: component `aliases:` on 12 pumps (cot/ref/rubric/… heal dead ids), `section_aliases: {fences: prompt-sections}` in npl.yaml, instructional entries confirmed slug-stable; catalog fixes (pumps `<npl-ref>` tag + runtime-flags `thread:` examples + `best-practice` type, syntax examples use real section types + bogus `require:` dropped on highlight/attention, special-sections stray `"` removed, declarations `specialist` regex + NPL@1.0 examples, artifact syntax fenced to match examples, todo-task ` | ` spacing, media prefixes reframed tool-backed); fences purged from CLAUDE/AGENTS/README/docs/agents, agents corpus repointed to canonical `NPLLoad` expressions (check-npl-ids 0 errors / 0 warnings), deployment surfaces synced to the repointed corpus (`.claude/agents/`, `.codex/agents/`, `commands/` + `.claude/commands/`, `.agents/skills/`), `scripts/check-conventions-parity.sh` added and `backend/priv/conventions/` re-synced (#114 → stage → main (#117))
- feat(tools): Accords/Trinity compliance detector — `tools/accords_compliance/` (stdlib-only pure detection core + Claude Code Stop-hook wiring, recursion guard, per-session cooldown, optional env-gated decision-model confirmation); verbatim Accords/Trinity protocol reference at `docs/reference/protocols/`; 9-variant calibration harness ported to pytest (`tests/test_accords_compliance.py`, 44 tests) (#113 → stage → main (#117))

## 2026-10-28
- docs: add AGENT-README.md (agent orientation)

## 2026-10-26
- feat(analytics): enable GA4 gtag via chart values (`analytics.ga.measurementId: G-ZZHF0T39QD`) — PR #109
- docs: doc-sweep (pointers-check, layout, arch, schema, threat-model) — seeded .meta/pointers.yaml with 9 entry anchors (#112); arch Elixir version corrected to ~> 1.18; schema Ecto-migration lists gained browser-capture + prompt-builder/showcase (2026-09); layout + threat-model verified current, no changes needed

## 2026-10-18
- chore(chart): dedupe duplicate image `tag:` keys in helm/npl-mcp/values.yaml — stale sha-5441c35 lines under backend/frontend.image (each bump-chart append relied on last-key-wins) and the unused top-level npl-mcp.image stanza removed; helm template output byte-identical before/after (#105)
- feat(api): W7 :mcp_key_optional plane extended to personas index + ticket show — org-scoped GETs accept a valid MCP API key (owner-context 200 path), anonymous/JWT behavior unchanged (#99) → main (#100)
- feat(frontend): /app/<orgId>/npl-conventions is public for all orgs — proxy exempts the path from the token gate (public cache, Vary: Cookie); page already degrades gracefully for anonymous visitors (#102)
- feat(auth): Google + GitHub SSO beside Authentik — sign-in buttons only (no local passwords), env-gated providers advertised via GET /api/v1/auth/config; navbar mounts the tobor-kit noizu-auth console (dropdown sign-in / modal signup) with plain-anchor fallback (#102)

## 2026-10-17
- fix(frontend): /keyboard — symbol picker loads the v3 unicode-db (chars tuples + descriptions map) with group filter + search + clipboard fallback; page restyled onto --pg-* dark-mode tokens (WCAG AA); Markdown/SemText syntax toggle with insert palette (#95) → stage (#96) → main (#97)
- fix(frontend): home copy names the agent platform agent-kit, links agentonomi.com, drops tobor from prose (#95) → stage (#96) → main (#97)
- feat(frontend): /reference grouped tag sidebar (sticky desktop, collapsible mobile); /reference/npl-declaration gains both syntax forms + YAML examples (#95) → stage (#96) → main (#97)
- feat(frontend): /reference — NPL tag reference (20 npl-* tags, attributes, examples) linking to semtext.dev rendered-form pages (#91) → stage (#92) → main (#93)
- feat(frontend): add annotate page-comments widget to root layout (site-wide, prompt-lingo) (#87) → stage (#88) → main (#89)

## 2026-10-13
- chore(auth): replace retired auth.noizu.com references with auth.derobot.is (#86)
