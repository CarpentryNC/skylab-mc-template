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
  - archive
  - readme
  - navigation
---

# 90 Archive

Retired content — terminal initiatives, completed requests, finished knowledge, archived projects. Numbered prefix sorts to the bottom of active surfaces.

## Subdirectories

| Folder | Contents |
|--------|----------|
| `00 Mission Control/Initiatives/` | Terminal MC-INITs (status `complete`, `closed`, or `archived`) |
| `00 Mission Control/Requests/` | Terminal MC-REQs |
| `00 Mission Control/knowledge/` | Archived MC-KBs (rare — knowledge is typically updated in place) |
| `Projects/` | Terminal projects (lost prospects, retired Wednesday tenants, completed freelance engagements) |

## Archive flow

Per `MC-KB-039` §2 + the lifecycle rules in `03 Knowledge/Vault-Operations-Manual` (post-migration):

- `status: complete` (delivered) or `status: closed` (terminal without delivery) is set first.
- Physical move to `90 Archive/` happens during the Monday archive sweep.
- `date_archived:` is set at sweep time.
- `closed` initiatives require `date_closed:` + `closed_reason:`.

## Migration note

Currently empty. The Daily Driver `90 Archive/00 Mission Control/` content (15 archived INITs + 144 archived REQs) migrates here during `MC-REQ-186` step 3.

Folder structure note: archived MC content preserves the `00 Mission Control/` subtree shape it had pre-split (Initiatives, Requests, knowledge). Archived projects sit at `90 Archive/Projects/` directly — they don't get a `01 Projects/` prefix because archive isn't a numbered-pipeline surface.
