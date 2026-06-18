---
name: am-draft-message
description: Draft an outreach message in the operator's brand voice — picks the right template (initial, follow-up, meeting invite, post-meeting, objection, nurture, re-engagement) and tunes by account segment. Drafts only; never sends.
---

# Skill: am-draft-message

## Purpose

Produce a ready-to-send draft in the operator's established voice, tuned to where the account is in the
pipeline and what segment it's in. Reuses the canonical voice + templates in `Library/Brand Voice.md`
and `Library/Messaging Library.md` so every message sounds consistent.

**This skill drafts. It never sends, emails, books, or messages anyone.** Output is text the operator
copies, edits, and sends themselves.

## Use this skill when

- "Draft an initial outreach to [[Acme Industries]]."
- "Write the follow-up for the accounts I emailed Monday."
- "They pushed back on price — give me the objection reply."
- "Re-engage the accounts that have gone quiet."

## Inputs

- The target account (by `[[link]]` or name) — read its `stage`, `segment`, `contact`, and any Touch
  Log context. If no account is given, ask for the name + segment, or draft a generic version with
  `[Name]` / `[detail]` placeholders.
- The message intent (which template). If unstated, infer from `stage`:

  | Account `stage` | Default template |
  |---|---|
  | `lead` | Initial Outreach |
  | `contacted` | Follow-Up |
  | `meeting-booked` | Meeting Invite (confirm/prep) |
  | `proposal` / post-meeting | Post-Meeting Follow-Up |
  | objection raised | Objection Handling |
  | `trial` / `active` quiet | Nurture |
  | `dormant` | Re-Engagement |

## Voice (from `Library/Brand Voice.md` — apply these)

Read `Library/Brand Voice.md` and apply its tone, positioning, pillars, and language shifts. The
shipped default is a clear, confident, value-driven B2B voice that leads toward a next step — customize
it to the operator's real voice before relying on drafts.

## Segment by account type

Use the segment angles defined in `Library/Messaging Library.md` (default segmentation
`enterprise | mid-market | smb | standard`). Each segment leads with a different value emphasis — pull
the matching angle and layer it onto the chosen template.

## Steps

1. Resolve the account (read `Accounts/<name>.md`) — capture `contact`, `segment`, `stage`, last Touch
   Log entry (so the message references real context, not boilerplate).
2. Select the template (intent given, else inferred from stage table above).
3. Pull the matching template skeleton from `Library/Messaging Library.md` and rewrite it applying the
   voice + the segment angle. Fill `[Name]` with `contact`; weave in one specific, true detail if the
   account notes contain one (never fabricate a detail).
4. Keep it tight — most messages 3–6 sentences, one clear call to action.
5. Output the draft with a **Subject:** line and the body. Offer 2 quick variants on request
   (shorter / stronger CTA / different angle).

## Output shape

```markdown
**Draft — Initial Outreach · enterprise · [[Acme Industries]] (Jordan)**

Subject: Quick question about your <area>

Hi Jordan,

<2–4 sentences in the operator's voice, leading to a clear next step, tuned to the enterprise angle>

Open to a quick call this week?

— <Operator>

_Variants: [shorter] · [stronger CTA] · [mid-market angle]_
```

## Rules

- **Draft only — never send.** No email/message/booking actions, ever.
- **Don't fabricate specifics.** Use a real detail from the account notes or a clean placeholder
  `[detail]`. Don't invent a compliment or a fact about their business.
- **Stay in their voice.** When in doubt, shorter and more direct beats longer and softer.
- **Log nothing.** Drafting is not a touch — the touch is logged by the closer once the operator sends
  it.
