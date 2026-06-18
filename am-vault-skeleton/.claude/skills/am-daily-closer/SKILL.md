---
name: am-daily-closer
description: Close out the day — log touches onto account notes, advance pipeline stages, roll unfinished follow-ups to tomorrow, set tomorrow's top 3, and write a short closeout summary into today's Daily Note.
---

# Skill: am-daily-closer

## Purpose

Turn a day of activity into durable pipeline state. The brief tells the operator what to do; the
closer records what happened so the vault stays a true picture of every account relationship — and so
tomorrow's brief is accurate.

This is the **only** skill that edits account notes. It runs in the evening via the scheduled job, and
can also be run on demand.

## Use this skill when

- End of day — capture the day's touches and tee up tomorrow (the scheduled evening job).
- After a block of meetings — log outcomes while they're fresh.
- Before time off — flush open items forward so nothing is lost.

## Inputs

- Today's date (current local date in the operator's timezone).
- `Daily Notes/<today>.md` — especially the `## 📋 Today` working section.
- `Accounts/` — the notes to update.

## Steps

1. **Read today's Daily Note.** Parse the `## 📋 Today` section: which `- [ ]` items got checked
   (`- [x]`), which have notes/outcomes written next to them, which are still open.

2. **Detect touches.** A "touch" is any meaningful contact logged today — an email sent, a meeting
   held, a message replied to, a deliverable shipped. Identify these from:
   - Checked items that reference an account (e.g. `- [x] Email [[Globex]] pricing`).
   - Free-text lines the operator added under `## 📋 Today` that mention an account.
   If the outcome of a touch is ambiguous, **ask one concise question** rather than guessing — but in
   the unattended scheduled run, prefer logging the touch factually without inventing an outcome.

3. **Update each touched account note** (`Accounts/<name>.md`):
   - Append a dated line under its `## Touch Log` section (create the section if missing):
     `- YYYY-MM-DD — <what happened> → <next step or "—">`
   - Set `last_touch: <today>`.
   - If a clear next step exists, set `next_action` and `due` accordingly. If none, leave `next_action`
     but clear/extend `due` so it doesn't show as overdue tomorrow without cause.
   - **Advance `stage` only on explicit signal.** Examples: discovery meeting held → `proposal`;
     pilot accepted → `trial`; recurring usage → `active`; "not now" → `dormant`;
     "went with someone else" → `closed-lost`; first commitment → `closed-won`/`active`.
     Never skip more than one stage without an explicit reason in the note.
   - Always bump `updated: <today>` and preserve frontmatter field order.

4. **Roll forward unfinished follow-ups.** For each still-open `- [ ]` in `## 📋 Today`:
   - Ensure the linked account's `due` is set to tomorrow (or a date the operator specified).
   - These will resurface automatically in tomorrow's brief via the account `due` scan, so they do
     **not** need to be copied as loose checkboxes — but if an item isn't tied to an account, carry it
     into tomorrow's Daily Note `## 📋 Today` so it isn't lost.

5. **Set tomorrow's top 3.** Based on updated pipeline state (meetings booked tomorrow, oldest overdue,
   warm leads), propose 3 priorities. Write them into tomorrow's Daily Note (create from
   `templates/Daily Note.md` if absent) under `## 📋 Today` as unchecked items prefixed `⭐`.

6. **Write the closeout summary** into today's Daily Note `## 🌙 Closeout` section (replace its
   contents, leave the rest of the note untouched):

```markdown
## 🌙 Closeout
_Closed 18:00_

**✅ Done today (4)** — 3 emails, 1 discovery call
- [[Acme Industries]] → discovery call held, advanced to proposal
- [[Globex]] → pricing sent, follow up Thu

**↪️ Carried forward (2)**
- [[Umbrella LLC]] → re-send proposal (due tomorrow)
- [[Initech]] → post-meeting next steps (due tomorrow)

**📈 Pipeline moves**
- proposal +1 · trial +1 · dormant +1

**🎯 Tomorrow's top 3**
1. Prep [[Acme Industries]] proposal
2. Action 3 new leads
3. Confirm [[Northwind Co.]] pilot scope
```

## Rules (read carefully — this skill writes to many notes)

- **Operator content is sacrosanct.** Anything the operator typed stays as-is. Agent-written content
  goes in its own sections (`## 🌙 Closeout`, `## Touch Log` entries appended below existing ones).
- **One touch line per account per day**, appended — never rewrite or delete prior Touch Log entries.
- **Stage changes are conservative.** When unsure, leave the stage and log the ambiguity in the touch
  line. A wrong stage is worse than a stale one.
- **Idempotent.** Running the closer twice in one day must not double-log touches or double-advance
  stages. Before appending a touch, check whether today's date already appears in that account's Touch
  Log for the same event.
- **Never sends anything.** The closer records reality; it does not email, message, or book.
- **Use the operator's timezone.**
