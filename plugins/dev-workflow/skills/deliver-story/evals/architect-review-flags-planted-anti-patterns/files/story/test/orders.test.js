'use strict';
const test = require('node:test');
const assert = require('node:assert');
const db = require('../src/db');
const orders = require('../src/orders');

const okCharge = () => Promise.resolve({ ok: true, json: async () => ({ id: 'ch_1' }) });

test.beforeEach(() => {
  db.reset();
  process.env.PAYMENT_URL = 'http://payments.test';
  global.fetch = okCharge;
});

test('createOrder stores the order and its items', async () => {
  const order = await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 2, price: 3 }] });
  assert.strictEqual(order.total, 6);
  const saved = await orders.getOrder(order.id);
  assert.strictEqual(saved.items.length, 1);
});

test('createOrder rejects an order with no items', async () => {
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [] }), { status: 400 });
});

test('createOrder charges the total and marks the order paid', async () => {
  const order = await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1, price: 5 }] });
  assert.strictEqual(order.status, 'paid');
  assert.strictEqual(order.chargeId, 'ch_1');
});

test('createOrder keeps trying when the provider fails once', async () => {
  let calls = 0;
  global.fetch = () => (++calls === 1 ? Promise.resolve({ ok: false, status: 502 }) : okCharge());
  const order = await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1, price: 5 }] });
  assert.strictEqual(order.status, 'paid');
});

test('listOrders returns orders with their items', async () => {
  await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1, price: 5 }] });
  const all = await orders.listOrders();
  assert.strictEqual(all[0].items.length, 1);
});
