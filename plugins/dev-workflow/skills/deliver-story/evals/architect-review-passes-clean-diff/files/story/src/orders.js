'use strict';
const db = require('./db');
const pricing = require('./pricing');

const MAX_ITEMS = 50;

function bad(message) {
  return Object.assign(new Error(message), { status: 400 });
}

function validate(input) {
  if (!input || typeof input.email !== 'string' || !input.email.includes('@')) throw bad('email is required');
  if (!Array.isArray(input.items) || input.items.length === 0) throw bad('items are required');
  if (input.items.length > MAX_ITEMS) throw bad(`at most ${MAX_ITEMS} items`);
  for (const it of input.items) {
    if (typeof it.sku !== 'string' || !it.sku || !Number.isInteger(it.qty) || it.qty < 1) throw bad('invalid item');
  }
}

async function createOrder(input) {
  validate(input);
  const prices = await pricing.getPrices([...new Set(input.items.map((it) => it.sku))]);
  const items = input.items.map((it) => {
    const price = prices[it.sku];
    if (typeof price !== 'number' || !(price >= 0)) throw bad(`unknown sku ${it.sku}`);
    return { sku: it.sku, qty: it.qty, price };
  });
  return db.transaction(async (tx) => {
    const total = items.reduce((sum, it) => sum + it.price * it.qty, 0);
    const order = tx.insert('orders', { email: input.email, total, status: 'new', createdAt: new Date().toISOString() });
    for (const it of items) {
      tx.insert('order_items', { orderId: order.id, sku: it.sku, qty: it.qty, price: it.price });
    }
    return order;
  });
}

async function getOrder(id) {
  const [order] = db.find('orders', (o) => o.id === id, { limit: 1 });
  if (!order) return null;
  return { ...order, items: db.find('order_items', (i) => i.orderId === id) };
}

module.exports = { createOrder, getOrder };
