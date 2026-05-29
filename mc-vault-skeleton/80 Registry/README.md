---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-INIT-030
  - MC-REQ-193
tags:
  - sky-mc
  - registry
  - readme
  - navigation
  - control-plane
---

# 80 Registry

**Control-plane surface.** Entity registry — agents, owners, and assignees as first-class notes with stable IDs and dispatch bindings. Per `MC-INIT-030`, the registry is the missing primitive for the self-evolving PM substrate: today, `assigned: claude-code` resolves to nothing; in the registry world, it resolves to `MC-AGENT-001` with declared roles, capabilities, and a `workflow_trigger:` binding.

The `80` prefix places this below the active pipelines (`00`–`04`) but above archive (`90`) and media (`99`). The numbering reflects control-plane character — present and load-bearing, but not actively triaged day-to-day.

## Status

**Empty pending `MC-REQ-193` design lock** (Design And Stand Up Entity Registry, under `MC-INIT-030`). Subfolders (`Agents/`, `Owners/`, `Assignees/`) are created and ready to receive entity notes once the schema is locked.

## Planned ID namespaces

| Subfolder | ID format | Examples |
|-----------|-----------|----------|
| `Agents/` | `MC-AGENT-NNN` | Claude Code (Oppy), Wednesday, Skylab agent suite, Sky agents |
| `Owners/` | `MC-OWNER-NNN` | Samir, Rachel (when contributing), Amber (client) |
| `Assignees/` | `MC-ASSIGNEE-NNN` | May fold into Agents/Owners if the dual identity isn't needed |

## Cross-link contract

Per `MC-INIT-030` §4: MC fields (`assigned:`, `owner:`, `requester:`) resolve to a registry entity by `id` or `aliases`. Free-text values flag as unregistered via the resolver skill (`vault-cross-link-resolver` + future `vault-entity-resolver`).
