# Contributing

This template is a living artifact of the Skylab methodology. Improvements are welcome.

## What kinds of changes fit

- **Bootstrap-script improvements** — Windows support (PowerShell variant), better placeholder handling, Obsidian Sync detection.
- **Skill additions** — new files under `mc-vault-skeleton/.github/skills/<skill-name>/SKILL.md`. Follow the convention in `vault-cross-link-resolver/` for shape.
- **Schema enhancements** — cross-field invariants, canonical-type taxonomy, frontmatter contract refinements. Land under `mc-vault-skeleton/schema/` with a `README.md` explaining the contract.
- **README sharpening** — every stub README in `mc-vault-skeleton/` describes its folder's pipeline role; if a folder's role evolves, update its README first.
- **Documentation** — top-level docs (this file, README, CHANGELOG), bootstrap walkthroughs.

## What doesn't fit here

- **Workspace-specific content** — actual MC-INIT-NNN files, project lanes, etc. Those live in your derived workspace, not in the template.
- **Vendor-locked tooling** — keep skills toolchain-portable (Python + uv matches the existing convention; if adding another language, document the bootstrap step).
- **Sky-MC-specific identifiers** — the template is generic; references to `proj:wednesday`, `MC-REVIEW-024`, etc. belong in derived workspaces.

## Process

1. Fork.
2. Branch off `main`.
3. Make your change.
4. If touching the bootstrap flow: run `./scripts/bootstrap.sh test-workspace` in a clean directory and verify the resulting vaults open cleanly in Obsidian.
5. Add an entry to `CHANGELOG.md` under the next dated release section.
6. Open a PR.

## Style

- Match the existing markdown structure in stub READMEs (frontmatter with `type: reference`, `mc_refs:`, etc.).
- For multi-table READMEs, lead with purpose, then status, then pipeline role.
- Keep MC-style alias-form wikilinks (`[[Full Title|MC-XXX-NNN]]`) — they survive the resolver and Obsidian both.
