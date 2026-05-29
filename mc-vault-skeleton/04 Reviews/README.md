---
type: reference
status: active
created: 2026-05-29
updated: 2026-05-29
source: obsidian
canonical: true
mc_refs:
  - MC-KB-039
  - MC-KB-005
tags:
  - sky-mc
  - reviews
  - readme
  - navigation
  - operations-pipeline
---

# 04 Reviews

**Durable retrospective surface.** Output of the operational pipeline — audit reports, closeout summaries, retrospectives, session post-mortems. Once a review is filed here, it's a durable record; it doesn't move through a lifecycle.

## Status

**Empty pending `MC-REQ-186` step 5c** (migrate Reviews from Daily Driver). 31 review files currently in `Daily Driver/00 Mission Control/Reviews/` migrate here.

## ID scheme

| ID prefix | Type | Source |
|-----------|------|--------|
| `MC-REVIEW-NNN` | Numbered audit/review artifact | Skylab MCP tools (e.g. `sky_vault_archivist_audit`) auto-publish here per `MC-KB-005` |
| (descriptive name) | Date-prefixed retrospective | Manual session retros, named like `2026-04-19 Skylab MCP Enhancement Proposals` |

## Auto-publish convention

Per `MC-KB-005` Skylab MCP Output Surfacing Strategy: vault audit/triage tool outputs land here as `MC-REVIEW-NNN` notes, not in artifact directories. The `sky_vault_archivist_audit` tool emits review notes directly on completion.

Open question (deferred to `MC-REQ-190` Skylab MCP scoping): some tools auto-publish to this folder, others return markdown without writing — see the asymmetric auto-write policy note in `MC-REQ-190` §Notes. Resolution lands as part of the post-split MCP refresh.

## Pipeline role

Per `MC-KB-039` §2:

```
00 Mission Control/ (active operations)
    ↓ audit + closeout
04 Reviews/MC-REVIEW-NNN  ← here
```

Reviews are terminal output, not lifecycle artifacts. They don't carry `status:` transitions. They reference the INIT/REQ/KB they audited via wikilinks and the canonical-token convention for cross-vault refs.
