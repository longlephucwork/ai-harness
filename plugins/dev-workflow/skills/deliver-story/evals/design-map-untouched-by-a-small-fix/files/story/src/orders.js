'use strict';
const db = require('./db');

const MAX_ITEMS = 50;

function bad(message) {
  return Object.assign(new Error(message), { status: 400 });
}

function validate(input) {
  if (!input || typeof input.email !== 'string' || !input.email.includes('@')) throw bad('email is required');
  if (!Array.isArray(input.items) || input.items.length === 0) throw bad('items are required');
  if (input.items.length > MAX_ITEMS) throw bad(`at most ${MAX_ITEMS} items`);
  for (const it of input.items) {
    if (typeof it.sku !== 'string' || !Number.isInteger(it.qty) || it.qty < 1 || !(it.price >= 0)) throw bad('invalid item');
  }
}

async function createOrder(input) {
  validate(input);
  return db.transaction(async (tx) => {
    const sum = input.items.reduce((acc, it) => acc + it.price * it.qty, 0);
    // toFixed, not Math.round(sum * 100) / 100: that one changes some large whole-cent totals.
    const total = Number(sum.toFixed(2));
    const order = tx.insert('orders', { email: input.email, total, status: 'new', createdAt: new Date().toISOString() });
    for (const it of input.items) {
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
