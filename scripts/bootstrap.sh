#!/usr/bin/env bash
#
# skylab-mc-template bootstrap script
#
# Usage:
#   ./scripts/bootstrap.sh <workspace-name> [<target-dir>]
#
# Creates two vaults at <target-dir>/<workspace-name>-mc and -ace
# (default <target-dir> = ~/Obsidian), substitutes {{WORKSPACE_NAME}} in
# template files, runs `git init` in each.
#
# Idempotent — second run on the same workspace exits cleanly if vaults exist.

set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: $0 <workspace-name> [<target-dir>]" >&2
  echo "Example: $0 acme-corp ~/Obsidian" >&2
  exit 1
fi

WORKSPACE_NAME="$1"
TARGET_DIR="${2:-$HOME/Obsidian}"

TEMPLATE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MC_SKELETON="$TEMPLATE_DIR/mc-vault-skeleton"
ACE_SKELETON="$TEMPLATE_DIR/ace-vault-skeleton"

MC_VAULT="$TARGET_DIR/$WORKSPACE_NAME-mc"
ACE_VAULT="$TARGET_DIR/$WORKSPACE_NAME-ace"

echo "==> Bootstrapping workspace '$WORKSPACE_NAME'"
echo "    Template:   $TEMPLATE_DIR"
echo "    MC vault:   $MC_VAULT"
echo "    ACE vault:  $ACE_VAULT"
echo ""

# Sanity checks
if [ ! -d "$MC_SKELETON" ]; then
  echo "error: mc-vault-skeleton not found at $MC_SKELETON" >&2
  exit 2
fi
if [ ! -d "$ACE_SKELETON" ]; then
  echo "error: ace-vault-skeleton not found at $ACE_SKELETON" >&2
  exit 2
fi
mkdir -p "$TARGET_DIR"

# Bootstrap MC vault
if [ -d "$MC_VAULT" ]; then
  echo "==> $MC_VAULT exists — skipping copy"
else
  echo "==> Copying mc-vault-skeleton → $MC_VAULT"
  rsync -a "$MC_SKELETON/" "$MC_VAULT/"
fi

# Bootstrap ACE vault
if [ -d "$ACE_VAULT" ]; then
  echo "==> $ACE_VAULT exists — skipping copy"
else
  echo "==> Copying ace-vault-skeleton → $ACE_VAULT"
  rsync -a "$ACE_SKELETON/" "$ACE_VAULT/"
fi

# Placeholder substitution: {{WORKSPACE_NAME}} → $WORKSPACE_NAME
echo "==> Substituting {{WORKSPACE_NAME}} placeholders"
# macOS sed needs -i ''; GNU sed accepts -i without arg. Detect.
if sed --version >/dev/null 2>&1; then
  SED_INPLACE=("sed" "-i")
else
  SED_INPLACE=("sed" "-i" "")
fi

# Substitute in all text files inside the new vaults
find "$MC_VAULT" "$ACE_VAULT" \
  -type f \
  \( -name "*.md" -o -name "*.yaml" -o -name "*.yml" -o -name "*.toml" -o -name "*.json" -o -name "SKILL.md" -o -name "README.md" \) \
  -not -path "*/.git/*" \
  -not -path "*/.venv/*" \
  -exec "${SED_INPLACE[@]}" "s/{{WORKSPACE_NAME}}/$WORKSPACE_NAME/g" {} \;

# Initialize git repos
for vault in "$MC_VAULT" "$ACE_VAULT"; do
  if [ -d "$vault/.git" ]; then
    echo "==> $vault already has a git repo — skipping git init"
  else
    echo "==> git init $vault"
    git -C "$vault" init -q -b main
  fi
done

echo ""
echo "==> Done."
echo ""
echo "Next steps:"
echo "  1. Open each vault in Obsidian:"
echo "     - File → Open another vault → Open folder as vault → $MC_VAULT"
echo "     - File → Open another vault → Open folder as vault → $ACE_VAULT"
echo ""
echo "  2. (Optional) Register each vault with Obsidian Sync:"
echo "     Settings → Sync → Choose remote vault (or Create new remote vault)"
echo ""
echo "  3. (Optional) Install the cross-vault resolver dependencies:"
echo "     cd '$MC_VAULT/.github/skills/vault-cross-link-resolver' && uv sync"
echo ""
echo "  4. (Optional) Set up your initial Mission Control:"
echo "     - File your first MC-INIT in $MC_VAULT/00 Mission Control/Initiatives/"
echo "     - See $MC_VAULT/00 Mission Control/README.md for the lifecycle"
echo ""
