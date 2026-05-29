# ace-vault-skeleton

**Stub — full skeleton lands post-migration.**

## Why this is a stub

The ACE half of the template can only be captured *after* the source Daily Driver vault completes its MC↔ACE split migration (per [[MC-INIT-035 - Mission Control Migration Execution]]). Until then, Daily Driver still holds both ACE content (Atlas/, Calendar/, Efforts/Personal/) and pre-split MC content. Extracting now would either:

- (a) capture content that doesn't belong in a template (live Daily Driver state), or
- (b) capture an inaccurate skeleton (guessing at the post-split shape).

After [[MC-INIT-035]] reaches `validate` and the old MC folder is deleted from Daily Driver (slice 12), the remaining Daily Driver state IS the empty ACE skeleton. That gets copied into this folder at that point, replacing this stub.

## Expected contents (post-migration)

```
ace-vault-skeleton/
├── .github/                    ← minimal — ACE-touching agents/skills only
│   ├── agents/                 ← (mostly empty — agents are MC-side)
│   ├── skills/                 ← calendar-scheduling, youtube-transcript-formatter,
│   │                              vault-link-doctor (ACE variant), vault-canonical-audit (ACE variant)
│   ├── copilot-instructions.md ← ACE-scoped, points cross-vault to MC vault for operational work
│   └── soul.md                 ← ACE-scoped subset
├── .obsidian/                  ← per-vault config
├── .gitignore
├── Atlas/                      ← evergreen knowledge — People, Concepts, Infrastructure
│   ├── People/
│   ├── Concepts/
│   └── Infrastructure/
├── Calendar/                   ← time-anchored
│   ├── Daily Notes/
│   ├── Events/                 ← reserved
│   ├── Retros/                 ← reserved
│   └── Planning/               ← reserved
├── Efforts/                    ← personal/evergreen domain work
│   └── Personal/
│       ├── Family/
│       ├── Admin/
│       └── Finance/
├── 90 Archive/                 ← Atlas/Calendar/Personal-Efforts archived content
└── 99 Attachments/             ← evergreen attachments
```

## Tracking

The ACE-half extraction lands when these gates clear:

1. [[MC-INIT-035 - Mission Control Migration Execution]] reaches `validate`
2. Slice 12 (delete old MC folder from Daily Driver) completes
3. The resulting empty ACE state is `rsync`'d into this folder
4. CHANGELOG.md gets a new dated release section recording the ACE addition

Until then, `scripts/bootstrap.sh` copies this stub for the ACE vault — workspace authors can manually populate the ACE folders they need before the official skeleton lands.
