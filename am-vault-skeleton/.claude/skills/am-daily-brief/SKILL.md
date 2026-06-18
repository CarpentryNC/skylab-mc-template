---
name: am-daily-brief
description: Synthesize the account vault into a short morning brief — meetings today, follow-ups due, overdue touches, accounts to re-engage, new leads, and a suggested top 3 — and write it into today's Daily Note.
---

# Skill: am-daily-brief

## Purpose

Give the account manager a 30-second read of "what matters today" the moment they open Obsidian.
Pull the live state of the pipeline and write a clean, actionable brief into the top of today's
Daily Note.

This is a **single-vault** skill. There are no external services and no cross-vault links — everything
it needs is in this vault.

## Use this skill when

- Morning routine — generate today's plan (this is what the scheduled morning job runs).
- Mid-day reset — regenerate to fold in new leads or just-booked meetings.
- Returning after time away — surface what slipped.

## Inputs

- Today's date (assume current local date in the operator's timezone).
- The vault folders: `Accounts/`, `Leads/`, `Daily Notes/`.

## Account model (read-only here)

Each `Accounts/*.md` note carries frontmatter (see `schema/account.md`):

- `stage`: `lead → contacted → meeting-booked → proposal → trial → active → dormant → closed-won | closed-lost`
- `segment`: your book-of-business segmentation (default `enterprise | mid-market | smb | standard`)
- `next_action`: short text of the next step
- `due`: date the next action is due (`YYYY-MM-DD`)
- `last_touch`: date of last meaningful contact

## Steps

1. **Resolve dates.** `today` = current date. `yesterday` = today − 1 day. Daily Notes live at
   `Daily Notes/YYYY-MM-DD.md`.

2. **Carry-over from yesterday.** If `Daily Notes/<yesterday>.md` exists, collect its unchecked
   `- [ ]` items from the `## 📋 Today` section. (The closer normally rolls these forward; this is a
   safety net in case the closer didn't run.) Limit to the top 5.

3. **Meetings today.** Scan `Accounts/` for `stage: meeting-booked` whose `due` equals today, plus any
   account whose `next_action` text mentions a call/meeting today. List each as
   `[[Account]] — <contact>, <segment> — <next_action>`.

4. **Follow-ups due today or overdue.** Scan `Accounts/` for notes where `due` ≤ today and `stage` is
   not `closed-won`/`closed-lost`. Split into:
   - **Due today** (`due` == today)
   - **Overdue** (`due` < today) — sort oldest-`due` first; these are the ones leaking pipeline.

5. **Dormant re-engagement.** Flag up to 5 accounts with `stage: active` or `trial` whose `last_touch`
   is more than 21 days ago and that are not already covered above. These are re-engagement candidates
   (see `am-draft-message`, template "Re-Engagement").

6. **New leads to action.** List untriaged items in `Leads/` (any `.md` not yet converted to an
   `Accounts/` note, i.e. no matching account by name). Cap at 5; note the total count.

7. **Suggest today's top 3.** From the above, propose 3 highest-leverage moves, biased toward:
   (1) booked meetings, (2) oldest overdue follow-ups, (3) warm leads. Keep each to one line with the
   account linked. These are *suggestions* — the operator edits freely.

8. **Write the brief into today's Daily Note.**
   - If `Daily Notes/<today>.md` does not exist, create it from `templates/Daily Note.md` (substitute
     the date).
   - Replace the contents of the `## ☀️ Daily Brief` section (between that heading and the next `##`
     heading) with the freshly generated brief. **Never touch** the `## 📋 Today` or `## 🌙 Closeout`
     sections — those are the operator's working space and the closer's space.
   - Stamp the brief with a `_Generated HH:MM_` line so a re-run is obviously a refresh.

## Output shape (what gets written under `## ☀️ Daily Brief`)

```markdown
## ☀️ Daily Brief
_Generated 07:30_

**📞 Meetings today (2)**
- [[Acme Industries]] — Jordan, enterprise — Discovery call 10:00
- [[Northwind Co.]] — Dee, smb — Confirm pilot scope

**⏰ Follow-ups due (3)**
- Due today: [[Globex]] — send pricing breakdown
- Overdue 4d: [[Initech]] — post-meeting next steps
- Overdue 9d: [[Umbrella LLC]] — re-send proposal

**💤 Re-engage (last touch >21d)**
- [[Soylent Corp]] — active, 28d quiet

**🌱 New leads (5 — showing 3)**
- Stark Co. · Wayne Holdings · Tyrell Group

**🎯 Suggested top 3**
1. Run the [[Acme Industries]] discovery call (10:00)
2. Clear the [[Umbrella LLC]] overdue proposal (9d)
3. Action 2 new leads → first outreach
```

## Rules

- **Read-only on accounts.** This skill never edits account notes or advances stages — that's the
  closer's job. It only *writes the brief block* in the Daily Note.
- **Don't invent data.** If a field is missing, omit the line rather than guess a date or contact.
- **Be terse.** The whole brief should fit on one screen. Cap each section as noted above.
- **Use the operator's timezone.** Never show raw UTC.
