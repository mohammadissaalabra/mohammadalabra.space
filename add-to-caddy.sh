#!/usr/bin/env bash
# Adds mohammadalabra.space to the EXISTING Caddy.
# Additive only: starts one new container, appends one Caddyfile block, reloads Caddy.
# Never stops or restarts any running container. Rolls back the Caddyfile if it fails.
set -uo pipefail

DOMAIN="mohammadalabra.space"
SITE_DIR="/var/www/${DOMAIN}"
CADDY_CT="deploy-caddy-1"
CADDYFILE="/opt/ai_ben/deploy/Caddyfile"
SITE_CT="alabra-site"

die(){ echo "!! $*" >&2; exit 1; }

[ -f "${SITE_DIR}/index.html" ] || die "${SITE_DIR}/index.html not found."
[ -f "${CADDYFILE}" ]           || die "${CADDYFILE} not found."
docker inspect "${CADDY_CT}" >/dev/null 2>&1 || die "container ${CADDY_CT} not found."

echo "==> Caddy is on these networks:"
mapfile -t NETS < <(docker inspect "${CADDY_CT}" \
  --format '{{range $k,$v := .NetworkSettings.Networks}}{{$k}}{{"\n"}}{{end}}' | sed '/^$/d')
printf '    %s\n' "${NETS[@]}"
[ "${#NETS[@]}" -gt 0 ] || die "Caddy has no network."
NET="${NETS[0]}"
echo "    using: ${NET}"
echo

if docker inspect "${SITE_CT}" >/dev/null 2>&1; then
  echo "==> ${SITE_CT} already exists - leaving it as is."
else
  echo "==> Starting ${SITE_CT} (no host port, nothing can conflict)"
  docker run -d \
    --name "${SITE_CT}" \
    --restart unless-stopped \
    --network "${NET}" \
    -v "${SITE_DIR}:/usr/share/nginx/html:ro" \
    nginx:alpine >/dev/null || die "could not start ${SITE_CT}"
  echo "    started."
fi

for n in "${NETS[@]:1}"; do
  docker network connect "$n" "${SITE_CT}" 2>/dev/null && echo "    also joined ${n}"
done
echo

if grep -q "^${DOMAIN}" "${CADDYFILE}"; then
  echo "==> ${DOMAIN} is already in the Caddyfile - not adding it twice."
else
  BAK="${CADDYFILE}.bak.$(date +%Y%m%d-%H%M%S)"
  cp -a "${CADDYFILE}" "${BAK}"
  echo "==> Backed up Caddyfile -> ${BAK}"

  cat >> "${CADDYFILE}" <<BLOCK

${DOMAIN}, www.${DOMAIN} {
	encode zstd gzip
	reverse_proxy ${SITE_CT}:80
}
BLOCK
  echo "==> Appended the site block"

  echo "==> Validating (nothing applied yet)"
  if ! docker exec "${CADDY_CT}" caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile; then
    cp -a "${BAK}" "${CADDYFILE}"
    die "validation FAILED. Caddyfile restored from backup. Nothing changed."
  fi
  echo "    valid."
fi

echo
echo "==> Reloading Caddy (live reload, no restart, no dropped connections)"
docker exec "${CADDY_CT}" caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile \
  || die "reload failed - your existing sites are untouched and still running."
echo "    reloaded."

echo
echo "==> Checking everything still runs"
docker ps --format '{{.Names}}' | grep -qx "${CADDY_CT}" && echo "    ${CADDY_CT}: up"
docker ps --format '{{.Names}}' | grep -qx "${SITE_CT}"  && echo "    ${SITE_CT}: up"

echo
echo "==> Serving locally?"
docker exec "${CADDY_CT}" wget -qO- --header="Host: ${DOMAIN}" http://localhost/ 2>/dev/null \
  | grep -o '<title>[^<]*' | head -1 || echo "    (no answer yet - fine if DNS is not set)"

IP_HERE="$(curl -s --max-time 10 https://api.ipify.org || echo '?')"
IP_DNS="$(getent hosts ${DOMAIN} | awk '{print $1}' | head -1)"
echo
echo "    this server: ${IP_HERE}"
echo "    ${DOMAIN} -> ${IP_DNS:-not resolving yet}"
echo
if [ "${IP_DNS:-}" = "${IP_HERE}" ]; then
  echo "DNS points here. Caddy is getting the HTTPS certificate now."
  echo "Give it a minute, then open: https://${DOMAIN}"
else
  echo "Point the A records at ${IP_HERE}. Caddy issues the certificate by itself"
  echo "the moment DNS resolves - nothing more to run."
fi
