# am-vault-skeleton

**Single-vault Account Manager OS.** A self-contained Obsidian vault for an account manager —
relationship pipeline, daily brief, evening closeout, fast capture, and voice-aware drafting — driven
by four native Claude Code skills. No Mission Control, no cross-vault links, no external services.

This is the third skeleton in the template, a **sibling** to `mc-vault-skeleton` and
`ace-vault-skeleton` but standalone: it produces one `<name>-am` vault rather than a paired set. The
pattern was proven as the [`rachel-am-toolkit`](https://github.com/CarpentryNC/rachel-am-toolkit)
instance, then generalized here for reuse.

---

## What's in here

```
am-vault-skeleton/
├── README.md                ← this file
├── .gitignore               ← Obsidian per-device state, var/logs + var/state, generated run scripts, secrets
├── .obsidian/               ← per-vault Obsidian config (universal settings)
├── CLAUDE.md                ← operating manual (account model, rituals, house rules)
├── .claude/
│   ├── settings.json        ← permission scope for the scheduled jobs (no network/sends)
│   └── skills/              ← the four native Claude Code skills (NO GitHub/Copilot dep)
│       ├── am-daily-brief/  am-daily-closer/  am-intake/  am-draft-message/
├── Accounts/                ← one note per account (the pipeline) + an example
├── Leads/                   ← raw, un-triaged leads
├── Daily Notes/             ← per-day notes: brief ↑ / your work / closeout ↓
├── Library/                 ← Brand Voice + Messaging Library (generic; customize)
├── schema/                  ← account frontmatter contract + stage/segment vocabulary
├── templates/               ← Account + Daily Note starting points
└── automation/              ← optional launchd schedule installer (brief + closeout)
```

Every top-level *content* folder (Accounts, Leads, Daily Notes, Library, schema, templates, automation)
carries a stub `README.md` explaining its role; the `.claude/` and `.obsidian/` config folders don't.

## The four skills

| Skill | Does | Notes |
|-------|------|-------|
| `am-daily-brief` | Writes today's plan into the Daily Note (meetings, follow-ups due/overdue, dormant, new leads, top 3) | Read-only on accounts |
| `am-daily-closer` | Logs touches, advances stages conservatively, rolls follow-ups forward, sets tomorrow's 3, writes the closeout | The only skill that edits accounts |
| `am-intake` | Name / lead row / "follow up Tuesday" → structured account or task | Dry-run by default |
| `am-draft-message` | Outreach draft in the operator's voice, matched to stage + segment | Drafts only — never sends |

## Bootstrap

From the template repo root:

```bash
./scripts/bootstrap-am.sh <workspace-name> [<target-dir>]
# → <target-dir>/<workspace-name>-am   (default target-dir: ~/Obsidian)
```

Then, on the operator's Mac:

```bash
cd "<target-dir>/<workspace-name>-am"
claude                              # first run interactive: "run am-daily-brief"
automation/install-schedule.sh      # optional: brief 07:30, closer 18:00 (Mon–Fri)
```

## Requirements

- **macOS** (the optional scheduler uses launchd; the vault + skills work on any OS).
- **Obsidian** — installed, opened once.
- **Claude Code** — installed + logged in (a Claude subscription/API key). **No GitHub/Copilot.**

## Customize before relying on it

- `Library/Brand Voice.md` + `Library/Messaging Library.md` — the operator's real voice and copy.
- `schema/account.md` — stages and segments for the book of business (update the matching cues in the
  skills if you rename anything).
- Delete `Accounts/_EXAMPLE - Example Account.md` once real accounts exist.

## Safety

This skeleton only **reads, drafts, and records**. It never emails, messages, books, or sends — every
outbound action stays with the operator. The scheduled jobs are permission-scoped to the vault.
