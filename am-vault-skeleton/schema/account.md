---
type: reference
status: active
created: 2026-06-17
updated: 2026-06-17
source: obsidian
tags:
  - am-vault
  - schema
  - reference
---

# Account schema

The "shape" of an `Accounts/*.md` note. Skills read these fields; keep them consistent and the brief
and closeout stay accurate. Nothing here is enforced by software — it's a shared contract. Customize
the stages and segments to fit your book of business (then update the matching cues in the four skills
under `.claude/skills/`).

## Frontmatter fields

| Field | Required | Values / format | Notes |
|-------|----------|-----------------|-------|
| `type` | yes | `account` | Distinguishes from `lead` stubs. |
| `name` | yes | text | Account/organization name. Matches the filename. |
| `contact` | no | text | Primary person you talk to. |
| `segment` | yes | `enterprise` \| `mid-market` \| `smb` \| `standard` | Drives message angle. Customize. |
| `stage` | yes | see pipeline below | Where they are in the funnel. |
| `next_action` | yes | text | The single next step. Keep it concrete. |
| `due` | no | `YYYY-MM-DD` | When `next_action` is due. **This is what surfaces items in the brief.** |
| `last_touch` | no | `YYYY-MM-DD` | Last real contact. Drives dormant/re-engage detection. |
| `location` | no | `City, ST` | |
| `phone` | no | text | |
| `email` | no | text | |
| `website` | no | url | |
| `source` | no | `lead-list` \| `referral` \| `inbound` \| `event` | How they entered the pipeline. |
| `created` | yes | `YYYY-MM-DD` | Set once. |
| `updated` | yes | `YYYY-MM-DD` | Bump on every edit. |
| `tags` | yes | list incl. `account` | |

## Pipeline stages (in order)

| Stage | Meaning | Typical next step |
|-------|---------|-------------------|
| `lead` | Identified, not yet contacted | First outreach |
| `contacted` | Reached out, awaiting reply | Follow-up |
| `meeting-booked` | Discovery meeting scheduled | Run / confirm the meeting |
| `proposal` | Discovery done, sharing fit + pricing | Send / discuss proposal |
| `trial` | Pilot / starter engagement in progress | Check in, support |
| `active` | Committed / recurring relationship | Nurture, expand |
| `dormant` | Went quiet (no activity ~21d+) | Re-engage |
| `closed-won` | Committed customer | Onboard / hand to account care |
| `closed-lost` | Declined / chose another path | Archive; revisit later |

## Conventions

- **Filename = `name`** in Title Case. No IDs, no slugs.
- **`due` drives the brief.** If you want something to show up tomorrow, set its `due`.
- **`stage` only moves forward on a real signal** — the closer is conservative on purpose.
- **Touch Log is append-only.** Newest entry at the bottom; never edit past lines.
