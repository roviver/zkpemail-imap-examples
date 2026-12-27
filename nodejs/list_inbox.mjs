import { ImapFlow } from "imapflow";

const host = process.env.ZKPEMAIL_IMAP_HOST || "mail.zkpemail.com";
const port = Number(process.env.IMAP_PORT || 993);
const user = (process.env.ZKPEMAIL_USER || "").trim();
const pass = process.env.ZKPEMAIL_PASS || "";
const limit = Number(process.env.LIMIT || 10);

if (!user || !pass) {
  console.error("Set ZKPEMAIL_USER and ZKPEMAIL_PASS environment variables.");
  process.exit(1);
}

const client = new ImapFlow({
  host,
  port,
  secure: true,
  auth: { user, pass },
  logger: false,
});

try {
  await client.connect();
  const lock = await client.getMailboxLock("INBOX", { readOnly: true });
  try {
    const total = client.mailbox.exists || 0;
    if (total === 0) {
      console.log("INBOX is empty.");
    } else {
      const start = Math.max(1, total - limit + 1);
      const messages = [];
      for await (const msg of client.fetch(`${start}:${total}`, { envelope: true })) {
        const from = msg.envelope?.from?.map((a) => a.address).join(", ") || "";
        const subject = msg.envelope?.subject || "(no subject)";
        const date = msg.envelope?.date ? msg.envelope.date.toISOString() : "";
        messages.push(`[${msg.seq}] ${date} | ${from} | ${subject}`);
      }
      for (const line of messages.reverse()) console.log(line);
    }
  } finally {
    lock.release();
  }
} finally {
  await client.logout().catch(() => {});
}
