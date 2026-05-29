---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-REQ-198
tags:
  - sky-mc
  - projects
  - readme
  - navigation
---

# 01 Projects

**Active execution lanes** — operational surfaces that absorb the project-coupled portions of the old `Daily Driver/Efforts/` tree (Wednesday, Natulique, Skylab, Oppy, Agents, Developer, Professional/Freelance).

## Status

**Empty pending `MC-REQ-198` design lock.** Per-project schema (folder shape, frontmatter, lifecycle, tenant axis, agent bindings) is being designed and will land as **MC-KB-040**. Subfolders will be created during migration (`MC-REQ-186` step 6) once `MC-REQ-198` is approved.

## Boundary rule

From `MC-KB-039` §2: everything in `Daily Driver/Efforts/` moves to `Sky-MC/01 Projects/`, **except** `Efforts/Personal/` (Family, Admin, Finance) which stays in Daily Driver as evergreen.

## Expected lanes (pending MC-REQ-198)

| Lane | Source | Notes |
|------|--------|-------|
| `Wednesday/` | `Daily Driver/Efforts/Wednesday/` | Multi-tenant — preserves `Tenants/<tenant>/` axis |
| `Natulique/` | `Daily Driver/Efforts/Natulique/` | Single canonical tenant (Rachel) per `project_natulique_canonical_lane` memory |
| `Skylab/` | `Daily Driver/Efforts/Skylab/` | Skylab Innovations + methodology |
| `Oppy/` | `Daily Driver/Efforts/Oppy/` | Oppy bot — operational |
| `Agents/` | `Daily Driver/Efforts/Agents/` | Agent outputs — operational artifacts |
| `Developer/` | `Daily Driver/Efforts/Developer/` | Implementations + per-project dev artifacts; subtree dissolve under consideration in `MC-REQ-198` |
| `Professional/Freelance/` | `Daily Driver/Efforts/Professional/Freelance/` | Freelance engagements — Amber R&B, Rachel-Natulique, etc.; preserves freelance-track phase convention |

## Pipeline role

Per `MC-KB-039` §2: execution lanes embedded in the operations pipeline. MC tickets (`MC-INIT-NNN`, `MC-REQ-NNN`) reference project folders here; project folders reference back to their parent INIT/REQ via the canonical-token convention (`MC-INIT-029`, `MC-REQ-185`).
