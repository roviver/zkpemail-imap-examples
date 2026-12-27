#!/usr/bin/env bash
set -euo pipefail

HOST="${ZKPEMAIL_IMAP_HOST:-mail.zkpemail.com}"
PORT="${IMAP_PORT:-993}"

echo "Checking TLS connection to ${HOST}:${PORT}..."
echo "Q" | openssl s_client -connect "${HOST}:${PORT}" -servername "${HOST}" -brief
