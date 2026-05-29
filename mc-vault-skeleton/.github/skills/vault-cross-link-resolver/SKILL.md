---
name: vault-cross-link-resolver
description: Resolves cross-vault references between Sky-MC and Daily Driver — parses canonical-ID tokens (`MC-REQ-NNN`, `Sky-MC://...`, `Atlas://...`) from body prose and `mc_refs:` / `atlas_refs:` frontmatter, surfaces unresolved tokens as audit findings.
triggers:
  - cross-vault reference audit
  - briefing pipeline cross-vault read
  - migration verification pass
  - any "find broken cross-vault links" intent
inputs:
  - primary_vault: path to Sky-MC root (default: $SKY_MC_VAULT or "~/Obsidian/Sky-MC")
  - secondary_vault: path to Daily Driver root (default: $DAILY_DRIVER_VAULT or "~/Obsidian/Daily driver")
  - scope: "all" | "frontmatter-only" | "body-only" (default: "all")
  - dry_run: bool (default: true — `--report-only`)
outputs:
  - findings manifest (JSON-lines)
  - severity-classified report (markdown)
mc_refs:
  - MC-KB-039
  - MC-REQ-185
  - MC-REQ-186
  - MC-REQ-190
created: 2026-05-29
updated: 2026-05-29
status: implemented
implementation: "./resolver.py"
manifest: "./vaults.yaml"
tests: "./tests/test_resolver.py"
tags:
  - skill
  - cross-vault
  - resolver
  - link-doctor
  - sky-mc
---

# vault-cross-link-resolver

**Implemented 2026-05-29 per MC-REQ-199.** Spec below + Python implementation at `./resolver.py` (uv-managed). Run:

```bash
cd Sky-MC/.github/skills/vault-cross-link-resolver
uv sync                                             # one-time
uv run python resolver.py                           # default: stale + ambiguous + archived findings, markdown to stdout
uv run python resolver.py --verbose                 # include cross-vault-resolved
uv run python resolver.py --output-format jsonl     # JSONL output
uv run python resolver.py --scope sky-mc            # one-vault scan
uv run python resolver.py --output report.md       # write to file
uv run python tests/test_resolver.py                # run unit tests
```

Exit code: `0` = no stale/ambiguous findings; `1` = at least one stale or ambiguous (suitable for CI gate).

## Purpose

Sky-MC and Daily Driver are separate Obsidian vaults. Obsidian wikilinks don't resolve across vault boundaries. The convention defined in `MC-KB-039` §3 is to use **canonical-ID tokens** (`MC-REQ-184`, `Sky-MC://Projects/Wednesday`, `Atlas://People/Network/Rachel`) plus structured frontmatter (`mc_refs:`, `atlas_refs:`) for cross-vault references.

This skill resolves those tokens — verifying that a referenced ID corresponds to an existing note in the target vault, and surfacing unresolved tokens as audit findings with severity class `cross-vault-stale` (distinct from `broken-link`).

## Token grammar

| Token form | Resolves to | Notes |
|------------|-------------|-------|
| `MC-INIT-NNN`, `MC-REQ-NNN`, `MC-KB-NNN`, `MC-REVIEW-NNN` | Note in Sky-MC's `00 Mission Control/` (active or archive) | Bare ID — resolves by id-prefix match against note frontmatter `id:` field |
| `MC-AGENT-NNN`, `MC-OWNER-NNN`, `MC-ASSIGNEE-NNN` | Note in Sky-MC's `registry/` | Resolves by `id:` field, falling through to `aliases:` |
| `Sky-MC://<path>` | Note at literal path inside Sky-MC | Path is relative to Sky-MC root; trailing `.md` optional |
| `Atlas://<path>` | Note at literal path inside Daily Driver's `Atlas/` | Same — Atlas-relative path |
| `Calendar://YYYY-MM-DD` | Daily note at `Daily Driver/Calendar/Daily Notes/YYYY-MM-DD.md` | Date-shorthand for the common case |
| `Calendar://<path>` | Note at literal path inside Daily Driver's `Calendar/` | General form for non-daily Calendar content |

## Parser requirements

The token parser must respect Markdown context — failing this causes the false-positive classes seen in MC-REQ-190 §Notes (DataviewJS code-fence false positives, backtick-inline false positives, table-cell pipe-escape false positives). Specifically:

1. **Code fences** (` ``` ` blocks, including ` ```dataviewjs `) — content inside is **not** parsed for tokens.
2. **Inline code** (single backticks) — content inside is **not** parsed for tokens. This is how illustrative tokens in documentation (`` `MC-REQ-184` ``) avoid being treated as real references.
3. **Table cells with escaped pipes** (`[[Path \| Alias]]`) — handle `\|` as the alias separator inside `[[...]]` so escaped wikilinks don't fragment.
4. **Frontmatter `mc_refs:` and `atlas_refs:` arrays** are parsed as YAML; each entry is a token resolved as above.

The recommended implementation pattern is a small Markdown-aware tokenizer pass before token extraction. Regex-over-raw-text produces the false positives above and should be avoided.

## Resolution path

1. Parse the token.
2. Determine target vault from token form (intrinsic to the token — `MC-*` IDs target Sky-MC; `Atlas://`, `Calendar://` target Daily Driver).
3. Look up the target vault's path manifest (see Bootstrap below).
4. Walk the target vault's notes:
   - If token is an ID form: scan frontmatter `id:` and `aliases:` fields for a match.
   - If token is a path form: check file existence at the literal path.
5. On hit, record the resolution (token → absolute path).
6. On miss, record an unresolved finding with the token, the source note path, and severity class `cross-vault-stale`.

When the entity registry ships (per MC-REQ-193), registry-namespaced tokens (`MC-AGENT-NNN`, etc.) resolve via the registry rather than scanning the vault. The resolver delegates to the registry lookup.

## Bootstrap path manifest

Until the entity registry ships, the resolver uses an internal manifest declaring vault roots:

```yaml
vaults:
  sky-mc:
    root: ~/Obsidian/Sky-MC
    aliases: [Sky-MC, mc, mission-control]
  daily-driver:
    root: ~/Obsidian/Daily driver
    aliases: [Daily Driver, daily-driver, ace]
```

The manifest lives at `Sky-MC/.github/skills/vault-cross-link-resolver/vaults.yaml` and is the single source of truth for vault locations during the bootstrap period. Once MC-INIT-030 §3 entity registry ships, registry entries supersede this file.

## Severity classes

| Class | Meaning | Triggers |
|-------|---------|----------|
| `cross-vault-stale` | Canonical token does not resolve in the target vault | Token references an ID/path that doesn't exist |
| `cross-vault-ambiguous` | Token matches more than one note (alias collision) | Multiple notes claim the same ID/alias |
| `cross-vault-archived` | Token resolves to an archived note | Reference may be intentional (history) or stale (cleanup candidate) |
| `cross-vault-resolved` | Token resolves cleanly | Reported only in verbose mode |

`cross-vault-stale` is **distinct from `broken-link`** — broken-link is an intra-vault wikilink that doesn't resolve; cross-vault-stale is a canonical token that doesn't resolve across vaults. The link-doctor variants handle broken-link; this skill handles cross-vault-stale.

## Modes

- **`--report-only`** (default, dry-run): produces findings manifest + markdown report without writes.
- **`--auto-fix`**: NOT IMPLEMENTED in initial version. Reserved for a future pass that can rewrite resolved tokens to update aliases or repoint to renamed notes. Requires explicit founder approval to use.

## Outputs

### Findings manifest (`findings.jsonl`)

One JSON object per finding:

```json
{"token": "MC-REQ-999", "source_note": "Sky-MC/Projects/Wednesday/README.md", "source_line": 42, "target_vault": "sky-mc", "severity": "cross-vault-stale", "resolution_attempt": "id-scan", "checked_at": "2026-05-29T14:32:00-04:00"}
```

### Markdown report

Group findings by source note + severity class. Suitable for embedding in `MC-REVIEW-NNN` notes or briefing output. Lands at `Sky-MC/00 Mission Control/Reviews/MC-REVIEW-<date>-cross-vault-resolver.md` per the `MC-KB-005` Skylab MCP output-surfacing convention.

## Integration points

- **`MC-REQ-186` step 9** (cross-vault wikilink rewrite): the resolver runs as a verification gate. Migration is not "done" until all cross-vault references resolve.
- **`MC-REQ-186` step 13** (verification): zero `cross-vault-stale` findings is a closeout criterion.
- **Daily briefing** (per `MC-REQ-189`): briefing pipeline runs the resolver during synthesis and surfaces unresolved tokens as briefing findings.
- **Daily closeout**: closeout writes any new tokens it introduces back through the resolver to catch self-introduced staleness.
- **`vault-archivist` audit pass**: resolver runs as part of the standard audit cycle.

## Implementation notes (deferred)

- Language: not specified by this spec. Python (`uv`) matches the LLM Wiki pattern and the user's existing toolchain. Alternative: TypeScript if it integrates with Obsidian plugin work.
- Performance: vault scans are I/O-bound. Cache the frontmatter `id:` / `aliases:` map per vault per session.
- Testing: unit tests cover the parser (especially code-fence / backtick / table-cell handling). Integration tests run against fixture vaults with known token graphs.
- Idempotent: multiple runs produce identical findings. No mutation in default mode.

## Why this ships now (bootstrap rationale)

Per `MC-KB-039` §9 Decision 2 (founder 2026-05-29): the resolver ships *before* there is anything to resolve so `MC-REQ-186` migration uses it as a verification gate during the rewrite pass. The alternative — defer to `MC-REQ-188` cascade — leaves a window where canonical tokens accumulate without a resolver, creating cleanup debt.

## Implementation notes (post-build, 2026-05-29)

- **Initial run against pre-migration vaults** surfaced 81 `cross-vault-stale` findings + 3733 `cross-vault-archived` findings. The stale findings are real bugs (refs to filed-and-deleted REQ-183, archived REQ-159, missing forward-ref INIT-033/034, etc.); the archived findings are mostly legitimate historical refs.
- **Caught schema violations as a bonus:** `MC-KB-025` and `MC-KB-037` are flagged as cross-vault-stale because they're missing required `id:` frontmatter per Vault-Operations-Manual §4. The resolver's vault index only registers notes with a valid `id:` field; missing-id notes don't get indexed and references to their canonical IDs flag stale. This makes the resolver double-duty as a frontmatter-completeness audit.
- **Frontmatter fields scanned** (initial): `mc_refs`, `atlas_refs`, `parent_initiatives`, `parent_requests`, `child_requests`, `child_initiatives`, plus singular `initiative_note`, `parent_initiative`, `parent_request`, `design_note`, `output_note`, `superseded_by`, `parent_mc_initiative`. Extend by editing `REF_FIELDS` in `resolver.py`.
- **Path tokens with spaces in body prose** stop at the first whitespace — frontmatter strings handle spaces correctly. Body-prose path tokens with spaces are a known limitation; prefer frontmatter for paths with spaces or use kebab-case in body prose.
- **`vaults.yaml` migration-window scopes**: Daily Driver's `00 Mission Control` and `90 Archive` are scanned during the migration window so MC tokens still resolve while the content lives in Daily Driver. Drop those scopes from `vaults.yaml` after `MC-REQ-186` completes.
