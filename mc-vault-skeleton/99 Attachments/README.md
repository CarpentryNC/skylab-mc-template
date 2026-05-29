---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-REQ-186
tags:
  - sky-mc
  - attachments
  - readme
  - navigation
---

# 99 Attachments

Media and file assets referenced by Sky-MC notes — images, PDFs, HTML deliverables, exports. Numbered prefix sorts last.

## Status

**Empty.** Attachments split happens during `MC-REQ-186` step 7 — the migration script computes the reference graph and routes attachments by which vault references them:

- Referenced from Sky-MC notes (`00 Mission Control/`, `01 Projects/`, `04 Reviews/`, etc.) → land here.
- Referenced only from Daily Driver notes (Atlas, Calendar, `Efforts/Personal/`) → stay in `Daily Driver/99 Attachments/`.
- Referenced from both vaults → live here in Sky-MC, with a stub note in Daily Driver pointing across via canonical token.

## Convention

- Attachment filenames preserve original names where possible.
- No subfolder enforcement — flat structure unless attachment count makes it unworkable.
- Wikilinks from notes use the bare attachment filename (`![[screenshot.png]]`).
