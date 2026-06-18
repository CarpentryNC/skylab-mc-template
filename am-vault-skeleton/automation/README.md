---
type: reference
status: active
created: 2026-06-17
updated: 2026-06-17
source: obsidian
tags: [am-vault, readme, automation]
---

# automation

Optional **macOS launchd** scheduler for the morning brief and evening closeout. Without it, the
skills still work fully on demand — this just makes the brief/closeout fire on their own.

```bash
# from the vault root
automation/install-schedule.sh                          # brief 07:30, closer 18:00 (Mon–Fri)
automation/install-schedule.sh --brief-time 08:00 --close-time 17:30
automation/install-schedule.sh --dry-run                # show what it would do
automation/uninstall-schedule.sh                        # turn it off
```

It derives the vault path and the job label (`com.<workspace>.am.brief` / `.closer`) automatically,
generates `bin/am-brief.sh` + `bin/am-close.sh`, and loads two launchd jobs. The jobs call
`claude -p` headless, scoped by `.claude/settings.json` to read the vault and write its note folders
only — no network, no shell, no sends. Logs land in `var/logs/`.

**Prerequisite:** Claude Code installed + logged in (a Claude subscription/API key). No GitHub or
Copilot account required.
