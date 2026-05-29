---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-REQ-188
tags:
  - sky-mc
  - github
  - agents
  - skills
  - readme
  - navigation
---

# .github

Agent and skill harness for Sky-MC. Loaded by Claude Code sessions running against this vault.

## Status

**Mostly empty pending `MC-REQ-188` cascade.** Agents and skills currently live in `Daily Driver/.github/` and operate against the combined vault. The repointing pass moves the MC-coupled subset here and rewrites paths for the post-split topology.

## Expected contents (per `MC-KB-039` §6)

| Subfolder | Migrating from | Contents |
|-----------|---------------|----------|
| `agents/` | `Daily Driver/.github/agents/` | `@vault-archivist`, `@vault-day-closer`, `@vault-oracle`, `@vault-strategist` |
| `skills/` | `Daily Driver/.github/skills/` | `vault-request-intake`, `vault-implementation-tracker`, `vault-daily-brief`, `next-work-prioritizer`, `vault-knowledge-synthesizer`, `vault-flag-research-candidate`, `vault-deep-research`, `vault-stale-sweep`, `vault-context-*`, plus new `vault-cross-link-resolver` (shipped 2026-05-29 per `MC-REQ-185`) |
| `prompts/` | `Daily Driver/.github/prompts/` | Reusable prompt templates |
| `scripts/workflows/` | `Daily Driver/.github/scripts/workflows/` | Multi-agent workflow JSONs |

## Existing residents

- `skills/vault-cross-link-resolver/` — shipped 2026-05-29 with vault stand-up per `MC-REQ-185`. Implementation deferred; SKILL.md spec only.

## Cascade scope (per `MC-REQ-188`)

After migration, this `.github/` becomes the **primary** agent/skill surface. Daily Driver retains a minimal `.github/` for ACE-only skills (`calendar-scheduling`, `youtube-transcript-formatter`, link-doctor/canonical-audit variants).
