#!/usr/bin/env bash
# Auto-deploy for mohammadalabra.space
# 1. pull the repo  2. regenerate the pages  3. make sure the images are there
# Additive only: starts nothing, stops nothing, restarts nothing.
set -uo pipefail
cd "$(dirname "$0")" || exit 0

# generated pages are tracked, so reset them before pulling
git checkout -- . 2>/dev/null || true
git pull --quiet 2>/dev/null || true

# generate.py is the single source of truth for every page
if [ -s generate.py ]; then
  python3 generate.py >/dev/null 2>&1 || true
fi

mkdir -p img
SRC="https://raiottech.com"
get() {  # get <remote path> <local name> - only if missing
  [ -s "img/$2" ] && return 0
  curl -fsSL --max-time 40 "${SRC}$1" -o "img/$2.part" 2>/dev/null \
    && mv "img/$2.part" "img/$2" \
    || rm -f "img/$2.part"
}
get /media/2026/11/ai-guard-poster.webp      ai-guard.webp
get /media/2026/11/bayan-tasks.webp          bayan-tasks.webp
get /media/2026/11/raiot-agentic-poster.webp raiot-agentic.webp

# portrait ships in the repo as base64 text; decode it whenever it changes
if [ -s img/portrait.b64 ]; then
  if [ ! -s img/portrait.webp ] || [ img/portrait.b64 -nt img/portrait.webp ]; then
    base64 -d img/portrait.b64 > img/portrait.webp.part 2>/dev/null \
      && mv img/portrait.webp.part img/portrait.webp \
      || rm -f img/portrait.webp.part
  fi
fi

exit 0
