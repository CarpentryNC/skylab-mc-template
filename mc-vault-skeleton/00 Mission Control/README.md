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
tags:
  - sky-mc
  - mission-control
  - readme
  - navigation
---

# 00 Mission Control

**Active operational triage surface.** Things you look at to decide what to route. Items here are either in a lifecycle (`MC-INIT`, `MC-REQ`) or upstream of one (Inbox, Drafts). Items in the learning pipeline (Research Queue) live at `02 Research/` instead.

## Subdirectories

| Folder | Purpose |
|--------|---------|
| `Initiatives/` | Multi-request strategic tracks (`MC-INIT-NNN`) |
| `Requests/` | Atomic work items (`MC-REQ-NNN`) |
| `Dashboards/` | Aggregated views of initiative/request status (Global-Phase-Board, Request-Intake-Board, etc.) |
| `Inbox/` | Work-queue entry point |
| `Drafts/` | Pending/WIP notes awaiting formalization |

## What lives elsewhere

These used to live under `00 Mission Control/` in Daily Driver. Sky-MC promotes them to top-level surfaces because each plays a distinct pipeline role:

| Surface | Lives at | Why moved out |
|---------|----------|---------------|
| Knowledge / canonical reference | `03 Knowledge/` | Durable output, not active triage |
| Templater sources | `templates/` | Scaffolding, not active triage |
| Reviews / retrospectives | `04 Reviews/` | Durable output, not active triage |
| Research Queue | `02 Research/Research Queue/` | Learning pipeline (research → knowledge), not operations pipeline |
| Entity registry | `80 Registry/` | Control plane, not active triage |

See `MC-KB-039` §2 for the full pipeline-stage architecture.

## Schema

Canonical design: `MC-KB-039` (split design) + `MC-KB-003` Vault-Operations-Manual (migrated to `03 Knowledge/` during `MC-REQ-186`).

Lifecycle:
- Requests: `intake` → `scope-lock` → `in-progress` → `review` → `complete`
- Initiatives: `intake` → `scope-lock` → `build` → `validate` → `closing` (standard) or `discovery` → `proposal` → `contracted` → `build` → `validate` → `delivered` (freelance)
- Overlays: `queue: now | backlog | parked`, `blocked_on: <dep>`

## ID discipline

- IDs are sequential and never reused. Check existing files before assigning a new ID.
- MC wikilink alias form: `[[Full Title|MC-XXX-NNN]]`.
- Cross-vault refs to Daily Driver use canonical tokens (`Atlas://...`, `Calendar://...`), not wikilinks.
