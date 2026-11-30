#!/usr/bin/env bash
# Upload dist/ to the web host over SFTP. Used by .github/workflows/deploy.yml (can also be run by hand).
#
# Environment:
#   SFTP_HOST, SFTP_USER          server and account
#   SFTP_PORT                     default 22 (some cPanel hosts use another port, e.g. 2222)
#   SFTP_REMOTE_DIR               web root, e.g. public_html
#   SFTP_KNOWN_HOSTS              the server's host key line(s) (ssh-keyscan): protects against impostor servers
#   SFTP_KEY                      private key (recommended), or
#   SFTP_PASSWORD                 the account password
#
# Order: assets first (so a page never references a file that isn't there yet), pages last.
# Only the site's own files are touched: nothing else in the web root is deleted. Inside /assets (which belongs
# entirely to the site) files that are no longer part of the build are removed.
set -euo pipefail
cd "$(dirname "$0")/.."

: "${SFTP_HOST:?}" "${SFTP_USER:?}" "${SFTP_REMOTE_DIR:?}" "${SFTP_KNOWN_HOSTS:?set SFTP_KNOWN_HOSTS (ssh-keyscan output)}"
PORT="${SFTP_PORT:-22}"
[ -f dist/index.html ] || { echo "dist/ is empty: run python3 build.py first"; exit 1; }

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
printf '%s\n' "$SFTP_KNOWN_HOSTS" > "$TMP/known_hosts"
SSH="ssh -a -x -p $PORT -o UserKnownHostsFile=$TMP/known_hosts -o StrictHostKeyChecking=yes -o BatchMode=no"
if [ -n "${SFTP_KEY:-}" ]; then
  printf '%s\n' "$SFTP_KEY" > "$TMP/key"; chmod 600 "$TMP/key"
  SSH="$SSH -i $TMP/key -o IdentitiesOnly=yes -o PasswordAuthentication=no"
  CRED="$SFTP_USER,"
else
  : "${SFTP_PASSWORD:?set SFTP_KEY or SFTP_PASSWORD}"
  CRED="$SFTP_USER,$SFTP_PASSWORD"
fi

lftp <<EOF
set cmd:fail-exit yes
set net:max-retries 3
set net:reconnect-interval-base 5
set net:timeout 30
set sftp:auto-confirm no
set sftp:connect-program "$SSH"
open --user "${CRED%%,*}" --password "${CRED#*,}" "sftp://$SFTP_HOST:$PORT"
cd "$SFTP_REMOTE_DIR"
mirror --reverse --delete --no-perms --parallel=4 --verbose=1 dist/assets assets
mirror --reverse --no-perms --parallel=4 --verbose=1 --exclude ^assets/ --exclude-glob *.html dist .
mput dist/*.html
bye
EOF
echo "uploaded dist/ to $SFTP_HOST:$SFTP_REMOTE_DIR"
