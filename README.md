# zkpemail-imap-examples

Minimal working examples for connecting to zkpemail IMAP mailboxes over SSL/TLS (port 993) using Python, Node.js, OpenSSL, and PowerShell.

## Connection Settings

| Setting | Value |
| --- | --- |
| Protocol | IMAP |
| Server | `mail.zkpemail.com` |
| Port | `993` |
| Encryption | SSL/TLS |
| Username | Full email address |
| Password | Mailbox password |

## Quick Start

### Python (standard library only)

```bash
export ZKPEMAIL_USER="user@example.com"
export ZKPEMAIL_PASS="your-password"
python3 python/list_inbox.py
```

### Node.js (`imapflow`)

```bash
cd nodejs
npm install
export ZKPEMAIL_USER="user@example.com"
export ZKPEMAIL_PASS="your-password"
node list_inbox.mjs
```

### TLS Check

Linux / macOS:

```bash
bash scripts/check_tls.sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File scripts/check_tls.ps1
```

## Links

- [Website](https://zkpemail.com/)
- [Mailbox packs](https://zkpemail.com/?page=shop)
- [IMAP setup guide](https://zkpemail.com/?page=imap)
- [Service status](https://zkpemail.com/?page=status)
- [FAQ](https://zkpemail.com/?page=faq)
- [Support tickets](https://zkpemail.com/?page=ticket)

## Security Notes

- Always connect over TLS on port `993` with certificate verification enabled.
- Never commit real mailbox passwords or `.env` files to source control.
- Contact: `postmaster@zkpemail.com`

## License

MIT — see [LICENSE](LICENSE).
