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
  - templates
  - readme
  - navigation
  - support-layer
---

# templates

**Support layer — Templater scaffolding.** Lowercase, no numbered prefix because this isn't an active triage or output surface; it's internal infrastructure.

## Status

**Empty pending `MC-REQ-186` step 5b** (migrate Templates from Daily Driver). 6 Templater source files currently in `Daily Driver/00 Mission Control/Templates/` migrate here:

- Daily Note Template
- Mission Control Initiative Template
- Mission Control Request Template
- Atlas templates (Family, Network, Friends, Luminaries)
- Project Scratch
- Template Workflow

## What lives here

- `*.md` Templater source files used by the Templater plugin to scaffold new notes
- `README.md` (this file)

Templater config lives in `.obsidian/plugins/templater-obsidian/` (per-device, git-ignored). The templates themselves are vault content and travel with Obsidian Sync.

## Convention

- Templates use the post-split MC-KB-039 frontmatter conventions (`type:`, `id:`, `mc_refs:`, etc.).
- Atlas-related templates that survived the split (Family, Network, Friends, Luminaries) target Daily Driver's `Atlas/` surface — they're used here in Sky-MC sessions only to seed new Atlas notes via cross-vault writes (rare; typically Atlas note creation happens in Daily Driver directly).

## Pipeline role

Not a pipeline stage. Support layer for scaffolding notes that *enter* the pipelines (`00 MC`, `01 Projects`, `02 Research`, etc.).
