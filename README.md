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
│   └── bootstrap.sh             ← one-shot setup script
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
└── ace-vault-skeleton/          ← ACE vault stub (populated post-Daily-Driver migration)
    └── README.md                ← see note on timing
```

Every top-level folder in `mc-vault-skeleton/` carries a stub `README.md` that explains its purpose, its pipeline-stage role (active triage → durable output → control plane → archive), and how it binds to the MC ID namespaces (MC-INIT, MC-REQ, MC-KB, MC-REVIEW, MC-AGENT, MC-OWNER).

---

## Bootstrap a new workspace

```bash
git clone https://github.com/<your-fork>/skylab-mc-template.git my-workspace-bootstrap
cd my-workspace-bootstrap
./scripts/bootstrap.sh my-workspace
```

The bootstrap script:

1. Copies `mc-vault-skeleton/` → `~/Obsidian/my-workspace-mc/`
2. Copies `ace-vault-skeleton/` → `~/Obsidian/my-workspace-ace/` (currently a stub; full ACE skeleton lands post-migration)
3. Substitutes `{{WORKSPACE_NAME}}` placeholders in `vaults.yaml`
4. Runs `git init` in each new vault
5. Prints next-step instructions for Obsidian Sync registration

You end up with two ready-to-use vaults. Open each in Obsidian (`File → Open another vault → Open folder as vault`), register Sync if desired, and start filing your first INIT.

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
