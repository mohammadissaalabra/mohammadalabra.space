#!/usr/bin/env bash
# Auto-deploy for mohammadalabra.space
# Pulls the latest commit from GitHub and makes sure the images are present.
# Additive only: starts nothing, stops nothing, restarts nothing.
set -uo pipefail
cd "$(dirname "$0")" || exit 0

git pull --quiet 2>/dev/null || true

mkdir -p img
SRC="https://raiottech.com"
get() {  # get <remote path> <local name>
  [ -s "img/$2" ] && return 0
  curl -fsSL --max-time 40 "${SRC}$1" -o "img/$2.part" 2>/dev/null \
    && mv "img/$2.part" "img/$2" \
    || rm -f "img/$2.part"
}
get /media/2026/11/founder.webp             portrait.webp
get /media/2026/11/ai-guard-poster.webp     ai-guard.webp
get /media/2026/11/bayan-tasks.webp         bayan-tasks.webp
get /media/2026/11/raiot-agentic-poster.webp raiot-agentic.webp

exit 0
