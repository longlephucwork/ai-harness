'use strict';
// Reads current prices from the pricing service: one batched call, 2 s timeout, no retry.
const unavailable = () => Object.assign(new Error('pricing service unavailable'), { status: 503 });

async function getPrices(skus) {
  let prices;
  try {
    const query = new URLSearchParams({ skus: skus.join(',') });
    // the timeout signal also aborts a body that stalls after the headers
    const res = await fetch(`${process.env.PRICING_URL}/prices?${query}`, { signal: AbortSignal.timeout(2000) });
    if (!res.ok) throw unavailable();
    prices = await res.json(); // { sku: price }
  } catch {
    throw unavailable();
  }
  if (prices === null || typeof prices !== 'object' || Array.isArray(prices)) throw unavailable();
  return prices;
}

module.exports = { getPrices };
