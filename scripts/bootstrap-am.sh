#!/usr/bin/env bash
#
# skylab-mc-template — AM single-vault bootstrap
#
# Usage:
#   ./scripts/bootstrap-am.sh <workspace-name> [<target-dir>]
#
# Creates one Account Manager vault at <target-dir>/<workspace-name>-am from
# am-vault-skeleton/, substitutes {{WORKSPACE_NAME}} placeholders, and runs `git init`.
# Default <target-dir> = ~/Obsidian.
#
# Idempotent — re-running on an existing vault skips the copy + git init.
# Sibling to bootstrap.sh (which creates the paired -mc / -ace vaults). This one is
# standalone: a single AM vault, no Mission Control half.

set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: $0 <workspace-name> [<target-dir>]" >&2
  echo "Example: $0 acme ~/Obsidian   # → ~/Obsidian/acme-am" >&2
  exit 1
fi

WORKSPACE_NAME="$1"
TARGET_DIR="${2:-$HOME/Obsidian}"

TEMPLATE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AM_SKELETON="$TEMPLATE_DIR/am-vault-skeleton"
AM_VAULT="$TARGET_DIR/$WORKSPACE_NAME-am"

echo "==> Bootstrapping AM workspace '$WORKSPACE_NAME'"
echo "    Template:  $TEMPLATE_DIR"
echo "    AM vault:  $AM_VAULT"
echo ""

if [ ! -d "$AM_SKELETON" ]; then
  echo "error: am-vault-skeleton not found at $AM_SKELETON" >&2
  exit 2
fi
mkdir -p "$TARGET_DIR"

# Copy skeleton
if [ -d "$AM_VAULT" ]; then
  echo "==> $AM_VAULT exists — skipping copy"
else
  echo "==> Copying am-vault-skeleton → $AM_VAULT"
  rsync -a "$AM_SKELETON/" "$AM_VAULT/"
fi

# Relative dates for the example account so the day-one brief looks live (portable BSD/GNU date)
if date -v-1d +%F >/dev/null 2>&1; then
  reldate() { date -v"$1"d +%F; }            # BSD/macOS:  reldate -7 / reldate -0
else
  reldate() { date -d "$1 day" +%F; }        # GNU:        reldate -7 / reldate -0
fi
EX_CREATED="$(reldate -7)"     # account created a week ago
EX_OUTREACH="$(reldate -4)"    # first outreach
EX_TOUCH="$(reldate -2)"       # reply + booking
EX_MEETING="$(reldate -0)"     # discovery meeting = install day → shows in today's brief

# Placeholder substitution: {{WORKSPACE_NAME}} + example-account date tokens
echo "==> Substituting placeholders ({{WORKSPACE_NAME}} + example dates)"
if sed --version >/dev/null 2>&1; then
  SED_INPLACE=("sed" "-i")          # GNU
else
  SED_INPLACE=("sed" "-i" "")       # BSD/macOS
fi
SUBST="s/{{WORKSPACE_NAME}}/$WORKSPACE_NAME/g"
SUBST="$SUBST; s/{{EX_CREATED}}/$EX_CREATED/g; s/{{EX_OUTREACH}}/$EX_OUTREACH/g"
SUBST="$SUBST; s/{{EX_TOUCH}}/$EX_TOUCH/g; s/{{EX_MEETING}}/$EX_MEETING/g"
find "$AM_VAULT" \
  -type f \
  \( -name "*.md" -o -name "*.json" -o -name "*.yaml" -o -name "*.yml" -o -name "*.toml" \) \
  -not -path "*/.git/*" \
  -exec "${SED_INPLACE[@]}" "$SUBST" {} \;

# Make the automation scripts executable (rsync -a preserves modes, but be explicit)
chmod +x "$AM_VAULT/automation/install-schedule.sh" "$AM_VAULT/automation/uninstall-schedule.sh" 2>/dev/null || true

# git init
if [ -d "$AM_VAULT/.git" ]; then
  echo "==> $AM_VAULT already has a git repo — skipping git init"
else
  echo "==> git init $AM_VAULT"
  git -C "$AM_VAULT" init -q -b main
fi

echo ""
echo "==> Done."
cat <<EOF

Next steps
  1. Open the vault in Obsidian:
       File → Open another vault → Open folder as vault → $AM_VAULT
  2. First run interactive (confirms Claude's file access):
       cd "$AM_VAULT" && claude
       then ask: "run am-daily-brief"
  3. (Optional) Turn on the schedule (morning brief + evening closeout):
       cd "$AM_VAULT" && automation/install-schedule.sh
  4. Make it yours: edit Library/Brand Voice.md + Library/Messaging Library.md,
     adjust schema/account.md stages/segments, delete the example account.

Prerequisite: Claude Code installed + logged in (a Claude subscription/API key).
No GitHub or Copilot account is required.
EOF
