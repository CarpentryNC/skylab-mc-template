# Changelog

All structural changes to the template are recorded here, newest first.

The template uses dated release tags (`vYYYY.MM.DD`) rather than semver — it's a structural snapshot, not a semantic-versioned API.

---

## v2026.06.17 — am-vault-skeleton (single-vault Account Manager OS)

Adds a third, standalone skeleton alongside the paired `mc` / `ace` vaults. Generalized from the
[`rachel-am-toolkit`](https://github.com/CarpentryNC/rachel-am-toolkit) instance into a reusable,
workspace-neutral template (no Rachel/Natulique specifics — those stay in the derived workspace per
CONTRIBUTING).

### Captured

- **`am-vault-skeleton/`** — a single Obsidian vault for account-manager / client-relationship work:
  - **`.claude/skills/`** — four native Claude Code skills (no GitHub/Copilot dependency):
    `am-daily-brief`, `am-daily-closer`, `am-intake`, `am-draft-message`.
  - **Account pipeline** — `Accounts/` (one note per account; stage/segment/next_action/due/last_touch),
    `Leads/`, `Daily Notes/` (brief ↑ / work / closeout ↓), `Library/` (generic Brand Voice + Messaging
    Library), `schema/account.md`, `templates/`.
  - **`automation/`** — optional launchd schedule installer (morning brief + evening closeout),
    permission-scoped to the vault via `.claude/settings.json` (no network, no shell, no sends).
  - Top-level stub READMEs per folder; reuses the universal `.obsidian/` config.
- **`scripts/bootstrap-am.sh`** — single-vault bootstrap (`<name>-am`), mirrors `bootstrap.sh`'s
  contract + `{{WORKSPACE_NAME}}` substitution + `git init`.

### Architectural note

- New topology: **standalone single vault** (no MC/ACE pair). `am-vault-skeleton` is the first
  externalized client-facing OS pattern — distinct from the control-plane two-vault architecture.

---

## v2026.05.29 — Initial extraction

First public version. Extracted from the Daily Driver Sky-MC vault under [[MC-INIT-029 - Mission Control Structural Split And Template Repo Extraction]] + [[MC-REQ-187 - Extract Daily-Driver Structure To Template Repo]].

### Captured

- **`mc-vault-skeleton/`** — full Mission Control vault skeleton with numbered-prefix pipeline-stage architecture:
  - `00 Mission Control/` (Initiatives, Requests, Dashboards, Inbox, Drafts)
  - `01 Projects/`
  - `02 Research/` (Research Queue/)
  - `03 Knowledge/`
  - `04 Reviews/`
  - `80 Registry/` (Agents/, Owners/, Assignees/)
  - `90 Archive/` (00 Mission Control/, Projects/)
  - `99 Attachments/`
  - `schema/`, `templates/`
- **11 stub READMEs** describing each folder's purpose, pipeline role, and ID-namespace conventions.
- **`.github/skills/vault-cross-link-resolver/`** — Python+uv cross-vault canonical-token resolver (Markdown-context-aware parser, frontmatter scanner, 18 unit tests).
- **`.obsidian/`** — per-vault Obsidian config (app.json, appearance.json, core-plugins.json — universal settings, no per-device state).
- **`.gitignore`** — Obsidian per-device caches, Python venv, secrets.
- **`vaults.yaml`** with `{{WORKSPACE_NAME}}` placeholders for the bootstrap script.

### Not yet captured

- **`ace-vault-skeleton/`** — currently a stub. The full ACE skeleton (Atlas/, Calendar/, Efforts/Personal/, etc.) lands after MC-INIT-035 migration completes in the source workspace and the resulting empty ACE vault gets extracted as the template's ACE half.

### Architectural anchor

- Numbered-prefix pipeline-stage architecture (`00 MC` → `04 Reviews` operations pipeline; `02 Research` → `03 Knowledge` learning pipeline; `80 Registry` control plane).
- Cross-vault canonical-ID tokens (`MC-REQ-NNN`, `Sky-MC://path`, `Atlas://path`) with resolver fallback for malformed legacy frontmatter.
- Fractal mini-MC pattern (projects with their own `Initiatives/`/`Knowledge/` subfolders).
