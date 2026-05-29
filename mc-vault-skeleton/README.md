---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-INIT-029
  - MC-REQ-185
tags:
  - sky-mc
  - readme
  - navigation
  - vault-root
---

# Sky-MC

**Operational control plane vault.** Mission Control + project lanes + agent/skill harness — split out of Daily Driver per `MC-INIT-029` (canonical design: `MC-KB-039`). Daily Driver retains ACE (Atlas, Calendar, evergreen/personal Efforts).

## Folder map

The vault uses a **numbered-prefix scheme** that encodes a pipeline-stage architecture. Read top-to-bottom: active triage → active execution → active learning → durable outputs → control plane → archive → media → support.

| Folder | Role | Pipeline |
|--------|------|----------|
| `00 Mission Control/` | Active operational triage — Initiatives, Requests, Dashboards, Inbox, Drafts | Operations |
| `01 Projects/` | Active execution lanes — Wednesday, Natulique, Skylab, Oppy, Developer, Professional/Freelance, Agents (schema pending `MC-REQ-198` → `MC-KB-040`) | Operations (embedded) |
| `02 Research/` | Active learning — Research Queue + ongoing investigations | Learning |
| `03 Knowledge/` | Durable knowledge — `MC-KB-NNN` + canonical reference (Vault-Operations-Manual, etc.) | Learning (terminal) |
| `04 Reviews/` | Durable retrospectives — `MC-REVIEW-NNN`, closeout outputs | Operations (output) |
| `80 Registry/` | Control plane — entity identity (Agents, Owners, Assignees) per `MC-INIT-030` | (control) |
| `90 Archive/` | Terminal storage — archived INITs/REQs/KBs + archived projects | (all pipelines feed here) |
| `99 Attachments/` | Project-coupled and MC-coupled media | (media) |
| `.github/` | Agent + skill harness (vault-archivist, day-closer, oracle, strategist + skills) | (control) |
| `schema/` | Support layer — frontmatter contracts + validation manifests per `MC-INIT-030` | (support) |
| `templates/` | Support layer — Templater sources | (support) |

Lowercase folders (`schema/`, `templates/`) are the support layer — internal to the vault, not active surfaces. Numbered prefixes leave gaps (`05–79`, `81–89`) for future surfaces without restructuring.

## Cross-vault references

Sky-MC uses canonical-ID tokens for references to Daily Driver content (e.g. `Atlas://People/Network/Rachel`, `Calendar://2026-05-29`). Daily Driver uses the same convention to reference Sky-MC content (`MC-REQ-184`, `Sky-MC://01 Projects/Wednesday`). Both vaults rely on the `vault-cross-link-resolver` skill at `.github/skills/vault-cross-link-resolver/` for resolution. See `MC-KB-039` §3 for the full convention.

## Setup state

Skeleton stood up 2026-05-29 per `MC-REQ-185`. Currently:

- ✅ Folder structure in place (numbered-prefix scheme per founder rearrangement)
- ✅ Stub READMEs per top-level folder
- ✅ `vault-cross-link-resolver` SKILL.md spec filed (implementation deferred)
- ✅ Git repo initialized on `main`
- ✅ Obsidian Sync registered
- ⏳ Content migration — gated on `MC-REQ-186`
- ⏳ Agent/skill repointing — gated on `MC-REQ-188`
- ⏳ Per-project schema — gated on `MC-REQ-198`
- ⏳ Resolver script implementation — follow-up REQ when ready

## Sibling vault

[Daily Driver](file:///Users/labmobile/Obsidian/Daily%20driver/) — ACE-only post-split. Currently still holds the live MC content until `MC-REQ-186` migration runs.
