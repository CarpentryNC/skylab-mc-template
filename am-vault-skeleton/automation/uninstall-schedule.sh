#!/usr/bin/env bash
#
# uninstall-schedule.sh — turn off the morning brief + evening closeout.
# Leaves the vault, notes, skills, and CLAUDE.md fully intact; only stops the schedule.
#
# Run from inside the AM vault:  automation/uninstall-schedule.sh [--dry-run]

set -euo pipefail

DRY_RUN=0
[ "${1:-}" = "--dry-run" ] && DRY_RUN=1

AUTO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT="$(cd "$AUTO/.." && pwd)"
WORKSPACE="$(basename "$VAULT")"; WORKSPACE="${WORKSPACE%-am}"
LA="$HOME/Library/LaunchAgents"

# No eval: run executes its argv directly (paths-with-spaces safe, no injection surface).
run() { if [ "$DRY_RUN" = 1 ]; then printf '   [dry-run] %s\n' "$*"; else "$@"; fi; }

for label in "com.$WORKSPACE.am.brief" "com.$WORKSPACE.am.closer"; do
  if [ -f "$LA/$label.plist" ]; then
    echo "==> Unloading + removing $label"
    run launchctl unload "$LA/$label.plist" 2>/dev/null || true
    run rm -f "$LA/$label.plist"
  fi
done

echo "==> Removing run scripts"
run rm -f "$VAULT/bin/am-brief.sh" "$VAULT/bin/am-close.sh"

echo "==> Done. Schedule off. Vault, notes, and skills untouched (skills still work on demand)."
