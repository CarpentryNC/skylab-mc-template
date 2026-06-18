#!/usr/bin/env bash
#
# am-close.sh — run the evening closeout, headless.
# Generated into <vault>/bin/ by automation/install-schedule.sh
# ({{VAULT_PATH}} and {{CLAUDE_BIN}} are substituted at install time).

set -euo pipefail

VAULT="{{VAULT_PATH}}"
CLAUDE="{{CLAUDE_BIN}}"
LOG_DIR="$VAULT/var/logs"
mkdir -p "$LOG_DIR"
STAMP="$(date '+%Y-%m-%d %H:%M:%S')"

cd "$VAULT"

{
  echo "[$STAMP] am-close starting"
  "$CLAUDE" -p "Use the am-daily-closer skill to close out today: log touches onto account notes, advance stages only on clear signals, roll unfinished follow-ups forward, set tomorrow's top 3, and write the closeout summary. Follow the vault CLAUDE.md house rules. Be conservative on stage changes. Do not send anything." \
    --permission-mode acceptEdits
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] am-close done"
} >>"$LOG_DIR/am-close.log" 2>&1
