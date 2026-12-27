#!/usr/bin/env python3
"""List the latest message headers from an zkpemail IMAP mailbox over TLS."""

import email
import imaplib
import os
import ssl
import sys
from email.header import decode_header


def decode_mime(value: str) -> str:
    if not value:
        return ""
    parts = []
    for chunk, charset in decode_header(value):
        if isinstance(chunk, bytes):
            parts.append(chunk.decode(charset or "utf-8", errors="replace"))
        else:
            parts.append(chunk)
    return "".join(parts)


def main() -> int:
    host = os.environ.get("ZKPEMAIL_IMAP_HOST", "mail.zkpemail.com")
    port = int(os.environ.get("IMAP_PORT", "993"))
    user = os.environ.get("ZKPEMAIL_USER", "").strip()
    password = os.environ.get("ZKPEMAIL_PASS", "")
    limit = int(os.environ.get("LIMIT", "10"))

    if not user or not password:
        print("Set ZKPEMAIL_USER and ZKPEMAIL_PASS environment variables.", file=sys.stderr)
        return 1

    context = ssl.create_default_context()
    with imaplib.IMAP4_SSL(host, port, ssl_context=context, timeout=15) as imap:
        imap.login(user, password)
        status, _ = imap.select("INBOX", readonly=True)
        if status != "OK":
            print("Failed to open INBOX.", file=sys.stderr)
            return 2

        status, data = imap.search(None, "ALL")
        if status != "OK" or not data or not data[0]:
            print("INBOX is empty.")
            return 0

        ids = data[0].split()[-limit:]
        for msg_id in reversed(ids):
            status, fetched = imap.fetch(msg_id, "(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])")
            if status != "OK" or not fetched or not isinstance(fetched[0], tuple):
                continue
            msg = email.message_from_bytes(fetched[0][1])
            sender = decode_mime(msg.get("From", ""))
            subject = decode_mime(msg.get("Subject", "(no subject)"))
            date = msg.get("Date", "")
            print(f"[{msg_id.decode()}] {date} | {sender} | {subject}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
