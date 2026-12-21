'use strict';
// Charges a card through the payment provider's HTTP API.
async function charge(orderId, amount) {
  const res = await fetch(`${process.env.PAYMENT_URL}/charges`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ orderId, amount }),
  });
  if (!res.ok) throw new Error(`payment provider answered ${res.status}`);
  return res.json();
}

module.exports = { charge };
