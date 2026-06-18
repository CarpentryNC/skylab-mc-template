#!/usr/bin/env bash
#
# install-schedule.sh — turn on the morning brief + evening closeout (macOS launchd).
#
# Run this from inside a bootstrapped AM vault:
#   automation/install-schedule.sh [--brief-time HH:MM] [--close-time HH:MM] [--dry-run]
#
# It derives the vault path (the parent of this automation/ folder) and the launchd label
# (from the vault folder name, minus a trailing "-am"). Generates the run scripts into
# <vault>/bin/, installs two launchd jobs, and loads them.
#
# Defaults: --brief-time 07:30  --close-time 18:00  (Mon–Fri)
# Safe: writes only inside the vault + ~/Library/LaunchAgents. No network, no sends.

set -euo pipefail

BRIEF_TIME="07:30"
CLOSE_TIME="18:00"
DRY_RUN=0
while [ $# -gt 0 ]; do
  case "$1" in
    --brief-time) BRIEF_TIME="$2"; shift 2 ;;
    --close-time) CLOSE_TIME="$2"; shift 2 ;;
    --dry-run)    DRY_RUN=1; shift ;;
    -h|--help)    awk 'NR>1{ if(/^#/){sub(/^# ?/,"");print} else exit }' "${BASH_SOURCE[0]}"; exit 0 ;;
    *) echo "unknown arg: $1" >&2; exit 1 ;;
  esac
done

AUTO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT="$(cd "$AUTO/.." && pwd)"
WORKSPACE="$(basename "$VAULT")"; WORKSPACE="${WORKSPACE%-am}"
LA="$HOME/Library/LaunchAgents"

run() { if [ "$DRY_RUN" = 1 ]; then printf '   [dry-run] %s\n' "$*"; else eval "$*"; fi; }
parse_hm() { echo "$((10#${1%%:*}))" "$((10#${1##*:}))"; }

CLAUDE_BIN="$(command -v claude || true)"
if [ -z "$CLAUDE_BIN" ]; then
  echo "error: 'claude' (Claude Code CLI) not found on PATH." >&2
  echo "       Install Claude Code and log in, then re-run. No GitHub/Copilot needed." >&2
  exit 3
fi

read -r BH BM < <(parse_hm "$BRIEF_TIME")
read -r CH CM < <(parse_hm "$CLOSE_TIME")

echo "==> Installing schedule for '$WORKSPACE'"
echo "    Vault:      $VAULT"
echo "    Claude CLI: $CLAUDE_BIN"
echo "    Brief:      $BRIEF_TIME (Mon–Fri)  → com.$WORKSPACE.am.brief"
echo "    Closeout:   $CLOSE_TIME (Mon–Fri)  → com.$WORKSPACE.am.closer"
echo ""

run "mkdir -p '$VAULT/bin' '$VAULT/var/logs' '$LA'"

# run scripts (substitute vault path + claude bin)
for s in am-brief am-close; do
  run "sed -e 's|{{VAULT_PATH}}|$VAULT|g' -e 's|{{CLAUDE_BIN}}|$CLAUDE_BIN|g' '$AUTO/$s.sh' > '$VAULT/bin/$s.sh'"
  run "chmod +x '$VAULT/bin/$s.sh'"
done

# launchd jobs
install_job() {
  local tmpl="$1" label="$2" script="$3" hour="$4" min="$5"
  run "sed -e 's|{{LABEL}}|$label|g' -e 's|{{SCRIPT}}|$script|g' -e 's|{{VAULT_PATH}}|$VAULT|g' -e 's|{{HOUR}}|$hour|g' -e 's|{{MINUTE}}|$min|g' '$tmpl' > '$LA/$label.plist'"
  run "launchctl unload '$LA/$label.plist' 2>/dev/null || true"
  run "launchctl load -w '$LA/$label.plist'"
}
install_job "$AUTO/launchd/am-brief.plist.tmpl" "com.$WORKSPACE.am.brief"  "$VAULT/bin/am-brief.sh" "$BH" "$BM"
install_job "$AUTO/launchd/am-close.plist.tmpl" "com.$WORKSPACE.am.closer" "$VAULT/bin/am-close.sh" "$CH" "$CM"

echo ""
echo "==> Done. Verify:  launchctl list | grep com.$WORKSPACE.am"
echo "    Logs:          $VAULT/var/logs/"
echo "    Turn off:      automation/uninstall-schedule.sh"
echo ""
echo "Tip: run the first brief interactively to confirm file access —"
echo "     cd '$VAULT' && claude   then ask: \"run am-daily-brief\""
