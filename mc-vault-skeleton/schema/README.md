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
  - MC-REQ-192
tags:
  - sky-mc
  - schema
  - readme
  - navigation
  - support-layer
---

# schema

**Support layer — frontmatter contracts + validation manifests.** Lowercase, no numbered prefix because this isn't an active triage or output surface; it's the machine-readable contract layer that lint runs against.

The human-readable canonical reference lives at `03 Knowledge/Vault-Operations-Manual` (post-migration). `schema/` holds the structured contracts that tooling (entity-resolver, link-doctor, canonical-audit, frontmatter-validator) consume programmatically.

## Status

**Empty pending `MC-REQ-192` design lock** (Write Canonical MC Frontmatter Contract Design Note, under `MC-INIT-030`). Contract files will land here once the per-type required/allowed enums and cross-field invariants are written.

## Expected contents (per MC-INIT-030)

| File | Purpose |
|------|---------|
| `initiative.yaml` (or `.md`) | Required vs optional fields, allowed enums (`status`, `phase`, `track`), cross-field rules |
| `request.yaml` | Same for `MC-REQ-NNN` |
| `knowledge.yaml` | Same for `MC-KB-NNN` |
| `project.yaml` | Project frontmatter contract per `MC-REQ-198` (lands as `MC-KB-040`) |
| `agent.yaml` | Registry agent contract per `MC-REQ-193` |
| `owner.yaml` | Registry owner contract per `MC-REQ-193` |
| `validation-manifest.jsonl` | Lint findings index — analog to the LLM Wiki's `Schema/source-manifest.jsonl` |
