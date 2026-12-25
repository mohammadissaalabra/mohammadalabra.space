#!/usr/bin/env bash
# mohammadalabra.space — nginx + Let's Encrypt. Run as root:  bash setup-server.sh
set -uo pipefail

DOMAIN="mohammadalabra.space"
ROOT="/var/www/${DOMAIN}"
EMAIL="mohammad@raiottech.com"

echo "==> What is on port 80?"
ss -tlnp 2>/dev/null | grep -E ':80\s' || echo "   (nothing)"
echo

if ss -tlnp 2>/dev/null | grep -qE ':80\s.*apache2'; then
  echo "==> Apache is on port 80. Stopping and disabling it."
  systemctl stop apache2 && systemctl disable apache2
fi

echo "==> Packages"
export DEBIAN_FRONTEND=noninteractive
apt-get install -y -qq nginx certbot python3-certbot-nginx >/dev/null

echo "==> nginx site"
cat > "/etc/nginx/sites-available/${DOMAIN}" <<NGINX
server {
    listen 80;
    listen [::]:80;
    server_name ${DOMAIN} www.${DOMAIN};
    root ${ROOT};
    index index.html;

    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header X-Frame-Options "SAMEORIGIN" always;

    gzip on;
    gzip_types text/plain text/css application/xml text/xml application/javascript image/svg+xml;
    gzip_min_length 512;

    location / { try_files \$uri \$uri/ =404; }
}
NGINX

ln -sfn "/etc/nginx/sites-available/${DOMAIN}" "/etc/nginx/sites-enabled/${DOMAIN}"
rm -f /etc/nginx/sites-enabled/default

echo "==> Testing config"
nginx -t || { echo "nginx config test FAILED"; exit 1; }

echo "==> Starting nginx"
systemctl enable nginx >/dev/null 2>&1
if ! systemctl restart nginx; then
  echo
  echo "!! nginx would not start. Almost always: something else holds port 80."
  echo "!! See what, then stop it and re-run this script:"
  echo "     ss -tlnp | grep :80"
  exit 1
fi
echo "   nginx is running."

if command -v ufw >/dev/null && ufw status 2>/dev/null | grep -q "Status: active"; then
  ufw allow 'Nginx Full' >/dev/null 2>&1
fi

echo
echo "==> Checking DNS before asking for a certificate"
IP_HERE="$(curl -s --max-time 10 https://api.ipify.org || echo '?')"
IP_DNS="$(getent hosts ${DOMAIN} | awk '{print $1}' | head -1)"
echo "   this server: ${IP_HERE}"
echo "   ${DOMAIN} -> ${IP_DNS:-not resolving}"

if [ -n "${IP_DNS}" ] && [ "${IP_DNS}" = "${IP_HERE}" ]; then
  echo "==> Requesting certificate"
  certbot --nginx -d "${DOMAIN}" -d "www.${DOMAIN}" \
          --non-interactive --agree-tos -m "${EMAIL}" --redirect \
    && echo && echo "DONE -> https://${DOMAIN}"
else
  echo
  echo "DNS does not point here yet, so no certificate was requested."
  echo "The site is live over plain HTTP at: http://${IP_HERE}/"
  echo "Point the domain's A records at ${IP_HERE}, then run:"
  echo "  certbot --nginx -d ${DOMAIN} -d www.${DOMAIN} --agree-tos -m ${EMAIL} --redirect"
fi
