'use strict';
// Sends mail through the mail provider's HTTP API (a remote call).
async function send(to, subject, text) {
  const res = await fetch(process.env.MAIL_URL, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ to, subject, text }),
    signal: AbortSignal.timeout(3000),
  });
  if (!res.ok) throw new Error(`mail provider answered ${res.status}`);
}

module.exports = { send };
