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
  - knowledge
  - readme
  - navigation
  - learning-pipeline
---

# 03 Knowledge

**Durable knowledge surface.** Terminal stage of the learning pipeline that starts at `02 Research/`. Canonical reference for the operational system — facts, contracts, schemas, how-things-work documentation that the vault depends on but doesn't actively triage.

## Status

**Empty pending `MC-REQ-186` step 2** (mirror canonical knowledge from Daily Driver). Once migration runs, this folder absorbs:

- All 38 numbered `MC-KB-NNN` reference articles
- 4 foundational canonical KBs (`Vault-Operations-Manual`, `Mission-Control-Backlog-Blocker-Archive-Rules`, `implementation-tracking-model`, `Project-Level-Mission-Control`)
- `KNOWLEDGE_INDEX.md` (the central index)
- `MC-KB-039` itself (this design note — currently in Daily Driver, migrates here)

## Pipeline role

Per `MC-KB-039` §2:

```
02 Research/Research Queue/ (candidate)
    ↓ investigated
research notes
    ↓ distilled into a canonical, citable form
03 Knowledge/MC-KB-NNN  ← here
```

Knowledge here is *terminal* — it's the answer, not a question. Updates happen in place (the same MC-KB-NNN gets edited as understanding sharpens); new questions spawn new candidates back at `02 Research/`.

## Content types

| ID prefix | Type | Examples |
|-----------|------|----------|
| `MC-KB-NNN` | Numbered knowledge card | `MC-KB-039 - MC-ACE Structural Split Design` |
| (no prefix) | Foundational canonical document | `Vault-Operations-Manual`, `Mission-Control-Backlog-Blocker-Archive-Rules`, `implementation-tracking-model` |

The unprefixed foundational docs predate the numbered scheme. Future foundational docs should be filed as `MC-KB-NNN` for consistency unless they're rewriting a named canonical contract.

## Cross-references

Knowledge notes use `[[Full Title|MC-KB-NNN]]` wikilinks for intra-Sky-MC references, and canonical tokens for cross-vault refs to Daily Driver (`Atlas://...`, `Calendar://...`). The `KNOWLEDGE_INDEX.md` is the navigational entry point — keep it current with every new MC-KB filing.
