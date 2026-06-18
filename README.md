# skylab-mc-template

**Template repository for the Skylab ACE + Mission Control vault architecture.** Bootstrap a fresh two-vault workspace — one for evergreen / personal content (ACE: Atlas, Calendar, Efforts), one for operational control plane (MC: Initiatives, Requests, Projects, Knowledge, Reviews, Registry, Agents).

First externalization of internal Skylab methodology — sibling to [skylab-ai](https://github.com/) (the agent framework). The pattern this template encodes was developed and proven inside the Daily Driver vault before this extraction. See `mc-vault-skeleton/03 Knowledge/MC-KB-039 - MC-ACE Structural Split Design.md` once you've adopted the template for the canonical design rationale (the design note ships with the skeleton).

---

## What's in here

```
skylab-mc-template/
├── README.md                    ← this file
├── LICENSE                      ← MIT
├── CONTRIBUTING.md              ← contribution model
├── CHANGELOG.md                 ← versioning ledger
├── scripts/
│   ├── bootstrap.sh             ← one-shot setup script (paired -mc / -ace vaults)
│   └── bootstrap-am.sh          ← single-vault Account Manager OS setup
├── mc-vault-skeleton/           ← FULL Mission Control vault skeleton (empty content)
│   ├── .github/                 ← agents, skills, prompts, scripts/workflows
│   │   └── skills/vault-cross-link-resolver/   ← Python+uv cross-vault resolver
│   ├── .obsidian/               ← per-vault Obsidian config
│   ├── .gitignore               ← excludes per-device caches + Python venv + secrets
│   ├── 00 Mission Control/      ← active operational triage
│   ├── 01 Projects/             ← active execution lanes
│   ├── 02 Research/             ← active learning pipeline (incl. Research Queue/)
│   ├── 03 Knowledge/            ← durable knowledge output
│   ├── 04 Reviews/              ← durable audit/retro output
│   ├── 80 Registry/             ← control plane (Agents/Owners/Assignees)
│   ├── 90 Archive/              ← terminal storage
│   ├── 99 Attachments/          ← media
│   ├── schema/                  ← support layer (frontmatter contracts)
│   ├── templates/               ← support layer (Templater sources)
│   └── README.md
├── ace-vault-skeleton/          ← ACE vault stub (populated post-Daily-Driver migration)
│   └── README.md                ← see note on timing
└── am-vault-skeleton/           ← single-vault Account Manager OS (standalone, no MC half)
    ├── .claude/skills/          ← 4 native Claude Code skills (brief, closer, intake, draft)
    ├── Accounts/ Leads/ "Daily Notes/" Library/ schema/ templates/ automation/
    └── README.md
```

Every top-level folder in `mc-vault-skeleton/` carries a stub `README.md` that explains its purpose, its pipeline-stage role (active triage → durable output → control plane → archive), and how it binds to the MC ID namespaces (MC-INIT, MC-REQ, MC-KB, MC-REVIEW, MC-AGENT, MC-OWNER). The standalone `am-vault-skeleton/` likewise ships per-folder stub READMEs, but scoped to its account pipeline — it uses **no MC IDs** (see `am-vault-skeleton/README.md`).

> **Three skeletons, two topologies.** `mc-vault-skeleton` + `ace-vault-skeleton` form the paired two-vault control-plane workspace (`bootstrap.sh`). `am-vault-skeleton` is a standalone single-vault **Account Manager OS** for client/relationship-management work (`bootstrap-am.sh`) — proven as the `rachel-am-toolkit` instance, then generalized here. See the **single-vault AM workspace** section below.

---

## Bootstrap a new workspace

### Prerequisites

- **macOS or Linux** (Windows via WSL works; native Windows PowerShell port is on the contribution wishlist)
- **`bash`**, **`rsync`**, **`sed`**, **`git`** — all standard on macOS/Linux
- **[Obsidian](https://obsidian.md)** — installed and opened at least once (so `~/Obsidian/` exists, or whatever target directory you pick)
- **[`uv`](https://github.com/astral-sh/uv)** (optional, recommended) — only needed if you want to run the cross-vault resolver skill that ships in the skeleton

### Usage

```bash
git clone https://github.com/<your-fork>/skylab-mc-template.git
cd skylab-mc-template
./scripts/bootstrap.sh <workspace-name> [<target-dir>]
```

**Arguments:**
- `<workspace-name>` — short kebab-case slug. Becomes the prefix for both vault folder names. **Required.**
- `<target-dir>` — parent directory for the new vaults. **Optional**, defaults to `~/Obsidian/`.

**Examples:**

```bash
./scripts/bootstrap.sh acme                      # → ~/Obsidian/acme-mc + ~/Obsidian/acme-ace
./scripts/bootstrap.sh my-workspace ~/Vaults     # → ~/Vaults/my-workspace-mc + ~/Vaults/my-workspace-ace
./scripts/bootstrap.sh client-name ~/Dev/vaults  # → ~/Dev/vaults/client-name-mc + ~/Dev/vaults/client-name-ace
```

### What the script does

1. **Copies skeletons** to the target paths via `rsync -a` (preserves permissions, file modes, the `bootstrap.sh` script's executable bit on the skill scripts).
2. **Substitutes `{{WORKSPACE_NAME}}` placeholders** in every text file (`.md`, `.yaml`, `.yml`, `.toml`, `.json`) under both new vaults. Only file affected by substitution today is `mc-vault-skeleton/.github/skills/vault-cross-link-resolver/vaults.yaml`, which carries `{{WORKSPACE_NAME}}-mc` and `{{WORKSPACE_NAME}}-ace` paths for the resolver to find your vaults.
3. **Runs `git init -b main`** in each new vault. (The template repo's `.git/` does NOT get carried over — each new vault starts with a fresh, empty git history.)
4. **Prints next-step instructions** for opening the vaults in Obsidian, registering with Obsidian Sync if desired, and installing the resolver dependencies via `uv sync`.

The script is **idempotent**: re-running on an existing workspace skips the copy + git init for vaults that already exist. Safe to run twice.

### What you get

Two ready-to-use Obsidian vaults at `<target-dir>/<workspace-name>-{mc,ace}/`:

**`<workspace-name>-mc/`** — full Mission Control skeleton:
- All 11 top-level folders (per the pipeline-stage architecture below) with stub `README.md` files explaining purpose + pipeline role
- `.github/` with agent and skill directories ready for content; `vault-cross-link-resolver` skill pre-installed
- `.obsidian/` with universal per-vault config (app, appearance, core-plugins); per-device state generated on first Obsidian open
- `.gitignore` excluding per-device Obsidian caches, Python venv, secrets
- Empty git repo on `main` branch

**`<workspace-name>-ace/`** — currently a stub (full ACE skeleton lands post-migration). See `ace-vault-skeleton/README.md` for the timing rationale.

### Verifying the bootstrap

```bash
# Verify both vault folders exist
ls -la "$HOME/Obsidian/<workspace-name>-mc"
ls -la "$HOME/Obsidian/<workspace-name>-ace"

# Confirm placeholder substitution
grep "root:" "$HOME/Obsidian/<workspace-name>-mc/.github/skills/vault-cross-link-resolver/vaults.yaml"
# Expected output:
#     root: ~/Obsidian/<workspace-name>-mc
#     root: ~/Obsidian/<workspace-name>-ace

# Confirm git is initialized
git -C "$HOME/Obsidian/<workspace-name>-mc" status
git -C "$HOME/Obsidian/<workspace-name>-ace" status

# (Optional) Run the resolver skill's tests
cd "$HOME/Obsidian/<workspace-name>-mc/.github/skills/vault-cross-link-resolver"
uv sync
uv run python tests/test_resolver.py
# Expected: PASS lines for all unit tests
```

### Next steps after bootstrap

1. **Open each vault in Obsidian** (`File → Open another vault → Open folder as vault → <vault path>`). Obsidian will create per-device `.obsidian/workspace.json` etc.; these are git-ignored.
2. **(Optional) Register with Obsidian Sync** (`Settings → Sync → Choose remote vault → Create new remote vault`). Note: each synced vault counts against your plan limit (10 vaults on the standard plan as of 2026).
3. **(Optional) Install resolver dependencies** for the cross-vault canonical-token resolver:
   ```bash
   cd <vault path>/.github/skills/vault-cross-link-resolver
   uv sync
   ```
4. **File your first MC-INIT**: open `<workspace-name>-mc/00 Mission Control/Initiatives/` and create `MC-INIT-001 - <Your First Initiative>.md` with frontmatter from `templates/` (once those templates land post-migration; in the meantime, use the existing INIT files from the source workspace as reference).
5. **Set up the agent harness**: populate `.github/agents/` and `.github/skills/` per your tooling preferences. The Sky-MC source workspace had four vault agents (`vault-archivist`, `vault-day-closer`, `vault-oracle`, `vault-strategist`) and ~10 skills.

### Troubleshooting

**"Permission denied" running bootstrap.sh** → ensure the script is executable: `chmod +x scripts/bootstrap.sh`.

**`sed: command not found` or "extra characters at the end of g command"** → BSD sed (macOS) vs GNU sed (Linux) syntax differs. The script auto-detects which variant is installed. If it fails, check your `sed --version` and report at the issue tracker.

**Target directory doesn't exist** → bootstrap creates parent directories via `mkdir -p`. If you see a permission error, ensure you can write to the parent path.

**Workspace exists but bootstrap was interrupted** → the script is idempotent; just re-run. Existing vault folders are detected and the copy step is skipped. To fully restart, `rm -rf <vault path>` first.

**`uv: command not found` when running resolver tests** → install `uv` from <https://github.com/astral-sh/uv>. The resolver is optional — Obsidian works fine without it; the resolver is for cross-vault audit gates.

**Cross-vault references don't resolve** → confirm `vaults.yaml` has correct paths (`grep root:` per the verification command above). The placeholder substitution might have been skipped if the vault was created before the bootstrap script — re-run bootstrap with the same args.

---

## Bootstrap a single-vault AM workspace

For account-manager / client-relationship work that doesn't need the full Mission Control control
plane, `am-vault-skeleton/` is a **standalone single vault** with four Claude Code skills: a morning
**brief**, an evening **closeout**, fast lead/account **intake**, and voice-aware **drafting**.

```bash
./scripts/bootstrap-am.sh <workspace-name> [<target-dir>]
# → <target-dir>/<workspace-name>-am   (default target-dir: ~/Obsidian)

./scripts/bootstrap-am.sh rachel              # → ~/Obsidian/rachel-am
./scripts/bootstrap-am.sh acme ~/Vaults       # → ~/Vaults/acme-am
```

What it does (mirrors `bootstrap.sh`): copies the skeleton, substitutes `{{WORKSPACE_NAME}}`, runs
`git init -b main`. Then, on the operator's Mac:

```bash
cd "<target-dir>/<workspace-name>-am"
claude                              # first run interactive: "run am-daily-brief"
automation/install-schedule.sh      # optional: brief 07:30 + closer 18:00, Mon–Fri (launchd)
```

**No GitHub or Copilot account is required** — the skills live in `.claude/skills/` (Claude Code's
native home), and the only prerequisite is Claude Code installed + logged in. The skills only read,
draft, and record — they never email, message, or send. See `am-vault-skeleton/README.md` for the
full layout and customization points (`Library/` voice + templates, `schema/account.md` stages).

---

## The architecture this template encodes

### Two-vault topology

| Vault | Role | Cadence |
|-------|------|---------|
| **`<name>-ace`** (Daily Driver) | Evergreen knowledge + personal/family content | Stable, low-churn |
| **`<name>-mc`** (Sky-MC) | Operational control plane + project execution lanes + agents/skills | Active, high-churn |

Each vault has its own schema, its own agent harness, its own lifecycle. They reference each other through stable canonical-ID tokens (`MC-REQ-NNN`, `Sky-MC://path`, `Atlas://path`) — not Obsidian wikilinks (which don't cross vault boundaries).

### Pipeline-stage architecture inside the MC vault

Numbered-prefix scheme encodes pipeline stages:

| Surface | Role | Pipeline |
|---------|------|----------|
| `00 Mission Control/` | Active operational triage | Operations |
| `01 Projects/` | Active execution lanes | Operations (embedded) |
| `02 Research/` | Active learning (Research Queue) | Learning |
| `03 Knowledge/` | Durable knowledge (MC-KB-NNN, canonical refs) | Learning (terminal) |
| `04 Reviews/` | Durable retrospectives (MC-REVIEW-NNN) | Operations (output) |
| `80 Registry/` | Control plane (Agents, Owners, Assignees) | — |
| `90 Archive/` | Terminal storage | — |
| `99 Attachments/` | Media | — |
| `schema/`, `templates/` | Support layer (lowercase: not active surfaces) | — |

Gaps in the numbering (`05–79`, `81–89`) leave room for future surfaces without restructuring.

### MC lifecycle

- **Requests** (`MC-REQ-NNN`): `intake` → `scope-lock` → `in-progress` → `review` → `complete`
- **Initiatives** (`MC-INIT-NNN`): `intake` → `scope-lock` → `build` → `validate` → `closing`
- **Overlays** (not statuses): `queue: now | backlog | parked`, `blocked_on: <dep>`
- **INIT-vs-REQ test**: does landing the work require follow-up REQs to execute? Yes → INIT (planning umbrella). No → REQ (atomic execution unit).

See `mc-vault-skeleton/00 Mission Control/knowledge/Vault-Operations-Manual.md` (ships with the skeleton post-migration) for the canonical reference.

---

## Versioning

- **Rolling `main`** as the public surface.
- **Dated release tags** (`v2026.05.29`) on every structural change to the skeleton.
- No semver — the template isn't semantic; it's a structural snapshot.

---

## License

MIT. See [LICENSE](LICENSE). Methodology, not product — permissive licensing maximizes adoption.

---

## Contribution

PRs welcome, especially:
- Bootstrap script improvements (Windows support, additional language toolchain integrations)
- Schema enhancements (cross-field invariants, additional canonical types)
- New skills under `mc-vault-skeleton/.github/skills/`
- Documentation refinements

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.
