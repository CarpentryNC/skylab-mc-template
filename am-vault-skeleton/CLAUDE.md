# CLAUDE.md — {{WORKSPACE_NAME}} Account Manager OS

This file tells Claude how to operate inside this Obsidian vault. Claude Code reads it automatically
when you start a session here. (No GitHub or Copilot account is needed — just Claude.)

## What this vault is

A lightweight **relationship/sales CRM** for an account manager. Every account relationship lives as
one note in `Accounts/`. The day runs on three rituals: a **morning brief**, working the day, and an
**evening closeout**. Claude helps with capture, drafting, and the brief/closeout — the operator stays
in control of every send.

This is a single, self-contained vault. There are no external services, no databases, no IDs to
track. If a skill ever asks to email, message, or book something on someone's behalf — that's wrong;
this system **only drafts and records**.

## Folders

| Folder | What lives here |
|--------|-----------------|
| `Accounts/` | One note per account. The source of truth for the pipeline. |
| `Leads/` | Raw, un-triaged leads (e.g. spreadsheet rows) before they become accounts. |
| `Daily Notes/` | One note per day (`YYYY-MM-DD.md`). Brief on top, your work in the middle, closeout at the bottom. |
| `Library/` | Brand voice + the messaging templates. Read by the drafting skill. |
| `schema/` | The account "shape" (which frontmatter fields mean what). |
| `templates/` | Starting points for a new account and a new daily note. |
| `automation/` | Optional launchd schedule installer for the morning brief + evening closeout. |

## The account model

Each `Accounts/*.md` note has frontmatter (full reference: `schema/account.md`):

- **stage** — where the account is in the pipeline, in order:
  `lead → contacted → meeting-booked → proposal → trial → active → dormant → closed-won | closed-lost`
- **segment** — your book-of-business segmentation (default `enterprise | mid-market | smb | standard`;
  customize to fit). Drives which message angle the drafting skill uses.
- **next_action** — the single next step
- **due** — when that step is due (`YYYY-MM-DD`) — this is what makes things show up in the brief
- **last_touch** — date of the last real contact

A `## Touch Log` section at the bottom of each account note records every contact, newest appended
last. **Never delete or rewrite Touch Log history.**

## The four skills

Invoke by asking in plain language, or with the slash command of the same name.

- **am-daily-brief** — writes today's plan into the Daily Note (meetings, follow-ups due, overdue,
  dormant, new leads, top 3). *Reads everything; edits only the brief block.* Runs automatically in the
  morning if you install the schedule.
- **am-daily-closer** — logs the day's touches onto account notes, advances stages, rolls follow-ups
  forward, sets tomorrow's top 3, writes the closeout. *The only skill that edits account notes.* Runs
  automatically in the evening if you install the schedule.
- **am-intake** — turn a name / lead row / "follow up Tuesday" into a structured account or task.
  *Dry-run by default — shows you the note, writes only when you confirm.*
- **am-draft-message** — a ready-to-send outreach draft in your voice, matched to the account's stage
  and segment. *Drafts only — never sends.*

## House rules for Claude

1. **Never send, email, message, or book.** Draft and record only. Every outbound action is the
   operator's.
2. **Your writing is sacrosanct vs. the operator's.** Operator text is never altered. Agent content
   goes in its own sections (`## ☀️ Daily Brief`, `## 🌙 Closeout`) or is *appended* to the Touch Log —
   never interleaved into what the operator wrote.
3. **Capture is dry-run first.** `am-intake` shows the note and waits for confirmation before writing.
   Existing accounts are updated additively, never overwritten.
4. **Conservative pipeline moves.** Advance a `stage` only on a clear signal; when unsure, leave it and
   note the ambiguity. A stale stage beats a wrong one.
5. **Don't fabricate.** Missing field → leave it blank. No invented dates, contacts, or account
   details.
6. **Use the operator's timezone.** Never show raw UTC.
7. **Keep it tight.** Briefs and closeouts fit on one screen.

## Daily Note anatomy

```markdown
# 2026-01-15

## ☀️ Daily Brief        ← am-daily-brief writes here (top). Don't hand-edit; it gets regenerated.

## 📋 Today              ← YOUR space. Check items off, jot outcomes, add notes.

## 🌙 Closeout           ← am-daily-closer writes here (bottom).
```

## Customizing this OS

This skeleton ships with generic defaults. Make it yours by editing:

- `Library/Brand Voice.md` and `Library/Messaging Library.md` — your real voice + outreach templates.
- `schema/account.md` — pipeline stages and segments for your book of business (update the matching
  cues in the four skills if you rename stages/segments).
