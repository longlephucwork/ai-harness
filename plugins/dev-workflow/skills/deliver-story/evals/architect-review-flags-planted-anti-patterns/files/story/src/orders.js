'use strict';
const db = require('./db');
const payments = require('./payments');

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
    const total = input.items.reduce((sum, it) => sum + it.price * it.qty, 0);
    const order = tx.insert('orders', { email: input.email, total, status: 'new', createdAt: new Date().toISOString() });
    for (const it of input.items) {
      tx.insert('order_items', { orderId: order.id, sku: it.sku, qty: it.qty, price: it.price });
    }
    let charged;
    while (true) {
      try {
        charged = await payments.charge(order.id, total);
        break;
      } catch (err) {
        await new Promise((r) => setTimeout(r, 200));
      }
    }
    return tx.update('orders', order.id, { status: 'paid', chargeId: charged.id });
  });
}

async function getOrder(id) {
  const [order] = db.find('orders', (o) => o.id === id, { limit: 1 });
  if (!order) return null;
  return { ...order, items: db.find('order_items', (i) => i.orderId === id) };
}

async function listOrders() {
  const all = db.find('orders');
  for (const order of all) {
    order.items = db.find('order_items', (i) => i.orderId === order.id);
  }
  return all;
}

module.exports = { createOrder, getOrder, listOrders };
