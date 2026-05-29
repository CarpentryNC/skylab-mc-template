---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
tags:
  - sky-mc
  - research
  - readme
  - navigation
  - learning-pipeline
---

# 02 Research

**Active learning surface.** Start of the learning pipeline that ends at `03 Knowledge/`. Things being investigated, gaps being explored, candidates waiting to be triaged into either a knowledge note or an MC ticket.

## Subdirectories

| Folder | Purpose |
|--------|---------|
| `Research Queue/` | Pre-routing candidates flagged by the `vault-flag-research-candidate` skill — questions the vault can't answer yet, "I should look into…" notes, deep-unknowns surfaced during planning |

(Other research-stage subfolders — e.g. `Active/`, `Findings/` — may be added if/when the learning pipeline needs more granular stages. Not pre-defined.)

## Pipeline role

Per `MC-KB-039` §2 (pipeline-stage architecture):

```
Research Queue (candidate)
    ↓ investigated
research notes / findings
    ↓ distilled
03 Knowledge/ (durable MC-KB-NNN)
```

A research candidate either:
- Gets investigated and becomes a knowledge note in `03 Knowledge/` (most common — the candidate was a learning gap)
- Reveals scoped work and spawns an MC-REQ or MC-INIT in `00 Mission Control/` (less common — the candidate was a decision gap)
- Gets dismissed (turned out to be a non-question)

The triage decision happens here, not in `00 Mission Control/`. That's the principle that separates this surface from the operational triage at `00 MC`.

## When to flag a research candidate

From the cascaded `vault-flag-research-candidate` skill (currently in Daily Driver `.github/skills/`, moves here per `MC-REQ-188`):

- Topic appears repeatedly but has no vault knowledge note
- Question raised that the vault can't answer
- Planning hits a "deep unknown" — a gap that would change the decision
- "I've been wondering about…" / "I should look into…"

Do NOT flag if:
- Topic is already tracked in an active initiative or request (link to it instead)
- Question is answerable by reading existing vault notes
- Topic is already in the queue with `status: pending`
