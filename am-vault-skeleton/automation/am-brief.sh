#!/usr/bin/env bash
#
# am-brief.sh — generate the morning brief, headless.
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
  echo "[$STAMP] am-brief starting"
  "$CLAUDE" -p "Use the am-daily-brief skill to generate today's brief and write it into today's Daily Note. Follow the vault CLAUDE.md house rules. Do not send anything." \
    --permission-mode acceptEdits
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] am-brief done"
} >>"$LOG_DIR/am-brief.log" 2>&1
