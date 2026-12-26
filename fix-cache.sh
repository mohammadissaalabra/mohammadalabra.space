#!/usr/bin/env bash
# Tells browsers to re-check the pages on every visit, and to keep the static
# assets for a week. Without this the server sends no Cache-Control at all and
# phones keep showing an old copy of the site after a change.
#
# Additive: edits one block in the Caddyfile, validates it, reloads Caddy live.
# Never stops or restarts any container. Restores the backup if anything fails.
set -uo pipefail
CADDYFILE="/opt/ai_ben/deploy/Caddyfile"
CADDY_CT="deploy-caddy-1"
die(){ echo "!! $*" >&2; exit 1; }

[ -f "$CADDYFILE" ] || die "$CADDYFILE not found."
docker inspect "$CADDY_CT" >/dev/null 2>&1 || die "container $CADDY_CT not found."

if grep -q 'Cache-Control' "$CADDYFILE"; then
  echo "==> Cache-Control is already in the Caddyfile - not adding it twice."
else
  BAK="${CADDYFILE}.bak.$(date +%Y%m%d-%H%M%S)"
  cp -a "$CADDYFILE" "$BAK" || die "could not back up the Caddyfile"
  echo "==> Backed up -> $BAK"

  python3 - "$CADDYFILE" <<'PY' || { cp -a "$BAK" "$CADDYFILE"; die "patch failed, Caddyfile restored"; }
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
old = "\treverse_proxy alabra-site:80\n"
new = ("\t@pages path / *.html *.xml *.txt\n"
       "\theader @pages Cache-Control \"no-cache\"\n"
       "\t@static path /assets/* /img/*\n"
       "\theader @static Cache-Control \"public, max-age=604800\"\n"
       "\treverse_proxy alabra-site:80\n")
if s.count(old) != 1:
    sys.exit("expected one 'reverse_proxy alabra-site:80' line, found %d" % s.count(old))
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print("    patched.")
PY

  echo "==> Validating (nothing applied yet)"
  if ! docker exec "$CADDY_CT" caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile; then
    cp -a "$BAK" "$CADDYFILE"
    die "validation FAILED. Caddyfile restored. Nothing changed."
  fi
  echo "    valid."
fi

echo "==> Reloading Caddy (live reload, no restart, no dropped connections)"
docker exec "$CADDY_CT" caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile \
  || die "reload failed - every site is untouched and still running."
echo "    reloaded."

echo
echo "==> Everything still up?"
docker ps --format '{{.Names}}' | grep -qx "$CADDY_CT"   && echo "    $CADDY_CT: up"
docker ps --format '{{.Names}}' | grep -qx "alabra-site" && echo "    alabra-site: up"

echo
echo "==> Cache-Control now says:"
for u in "" "blog.html" "assets/site.css"; do
  h="$(curl -sI --max-time 10 "https://www.mohammadalabra.space/$u" | tr -d '\r' | grep -i '^cache-control' || echo '(none)')"
  printf '    /%-18s %s\n' "$u" "$h"
done
