#!/usr/bin/env bash
# Install or refresh every M3ta skill for every AI agent on this machine.
# Skills land once in ~/.agents/skills (the shared skills brain) and are linked into
# each agent's own skills folder (Claude Code, Codex, Cursor, Cline, Gemini, Antigravity,
# Copilot, Windsurf, OpenClaw and ~70 more) by the skills CLI.
#
#   bash install-everywhere.sh            install or update everything
#   bash install-everywhere.sh --dry-run  show what would happen
set -euo pipefail
REPO="m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills"
DRY=""; [[ "${1:-}" == "--dry-run" ]] && DRY="echo [dry-run]"

command -v npx >/dev/null || { echo "Node.js (npx) is required: https://nodejs.org"; exit 1; }

echo "1/3  Installing all skills globally for every detected agent…"
$DRY npx -y skills add "$REPO" --skill '*' -g -a '*' -y

echo "2/3  Updating anything already installed from this repo…"
$DRY npx -y skills update -g -y --source "$REPO" || $DRY npx -y skills update -g -y || true

# Optional: if you keep your own wiring script (e.g. scripts/skills-wire-all.sh), run it so
# agents that the CLI doesn't know about also get links. Dry-run first, then --apply.
WIRE="${M3TA_WIRE_SCRIPT:-$HOME/MetaHu3manOS/scripts/skills-wire-all.sh}"
if [[ -x "$WIRE" ]]; then
  echo "3/3  Found $WIRE — showing planned links (add --apply yourself to write them):"
  $DRY "$WIRE"
else
  echo "3/3  No custom wiring script found (set M3TA_WIRE_SCRIPT to use one). Skipping."
fi

echo
echo "Done. Skills live in ~/.agents/skills. Check with:  npx skills list -g"
