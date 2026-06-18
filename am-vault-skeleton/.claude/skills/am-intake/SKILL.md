---
name: am-intake
description: Turn loose input — an account name, a lead row, a business card, a "follow up with X Tuesday" note — into a structured Account note or a dated follow-up, with clean frontmatter. Dry-run by default; persists only on request.
---

# Skill: am-intake

## Purpose

Capture is where most pipelines leak. This skill makes adding a new account, lead, or follow-up a
one-liner. The operator pastes whatever they have — a name, a few details, a row from a leads
spreadsheet, a quick voice-memo transcript — and gets back a properly structured note ready to file.

## Use this skill when

- A new account or contact enters the picture (event, referral, inbound, cold list).
- Importing rows from a leads spreadsheet.
- Logging a follow-up commitment ("call Dee back Thursday", "send Jordan the proposal").
- Normalizing a messy note into the account schema.

## Persistence (important)

**Dry-run by default.** The skill returns the rendered note(s) and writes nothing. Confirm, then say
"persist" (or pass `persist: true`) to file into the vault. **Existing account notes are never
overwritten** — if an account by that name already exists, the skill updates it additively (new touch
line / changed `next_action`+`due`) instead of clobbering it, and says so.

## Classify the input first

1. **New account** — an organization/contact not yet in `Accounts/`. → render an `Accounts/<Name>.md`
   note.
2. **Follow-up / task** — an action against an existing (or new) account. → set that account's
   `next_action` + `due`, or add a checkbox to today's Daily Note `## 📋 Today` if not account-bound.
3. **Bulk leads** — multiple rows (e.g. pasted spreadsheet). → render one lightweight `Leads/` entry
   per row (or one account per row if enough detail), and report the count.

When unsure between account vs. lead: if you have a name + at least one of {contact, location,
segment}, make it an **account** at `stage: lead`. Otherwise drop it in `Leads/` for later enrichment.

## Account note template

File: `Accounts/<Account Name>.md` (filename = account name, Title Case, no IDs).

```markdown
---
type: account
name: <Account Name>
contact: <primary contact>
segment: enterprise | mid-market | smb | standard
stage: lead
next_action: <first outreach | confirm details | …>
due: <YYYY-MM-DD>
last_touch: <YYYY-MM-DD or blank>
location: <City, ST>
phone: <…>
email: <…>
website: <…>
source: lead-list | referral | inbound | event
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
tags: [account]
---

# <Account Name>

## Snapshot
- **Segment:** <segment> — <one line on the fit / opportunity>
- **Status:** <stage>

## Touch Log
- <YYYY-MM-DD> — Added to pipeline (source: <source>) → <next step>
```

### Field inference rules

- **segment** — infer from any signal (size, deal value, type); if none, `standard`. This drives which
  `am-draft-message` angle to use later.
- **stage** — new captures default to `lead`. If the input says a meeting is booked, use
  `meeting-booked` and set `due` to the meeting date.
- **due** — if a date is stated ("Thursday", "next week"), resolve it to `YYYY-MM-DD` (operator's
  timezone). If only an intent is given with no date, default `due` to **2 business days out** and note
  that it was assumed.
- **next_action** — always set something concrete (default: `first outreach`).
- Never fabricate phone/email/website. Leave blank if unknown.

## Follow-up (task) handling

If the input is an action against an existing account:
- Update that `Accounts/<name>.md`: set `next_action`, `due`, bump `updated`. Do **not** add a touch
  line (no contact happened yet — that's the closer's job once it's done).
- If the account doesn't exist yet, offer to create it (account path above) or, if too thin, add to
  today's Daily Note `## 📋 Today` as `- [ ] <action> (([[Account]] if known))`.

## Bulk leads handling

For pasted rows, map common columns: organization name, contact, city/state, phone, email, website,
source. Render either:
- one `Accounts/<Name>.md` at `stage: lead` per row when each row has enough detail, or
- one `Leads/<Name>.md` stub per row otherwise:

```markdown
---
type: lead
name: <Name>
location: <City, ST>
source: lead-list
created: <YYYY-MM-DD>
tags: [lead]
---
<any extra raw detail pasted>
```

Report: "Rendered N leads (M as accounts, K as lead stubs). Persist?"

## Rules

- **Dry-run first, always.** Show the rendered note(s); write only on explicit confirmation.
- **No overwrite.** Match by account name (case-insensitive); update additively if found.
- **No external lookups.** Don't enrich from the web — only structure what was given.
- **Clean filenames.** Title Case, strip a leading `TITLE:` label, never truncate with `…`.
- **Stamp dates in the operator's timezone.**
