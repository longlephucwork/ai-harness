'use strict';
const test = require('node:test');
const assert = require('node:assert');
const db = require('../src/db');
const orders = require('../src/orders');

test.beforeEach(() => {
  db.reset();
  process.env.PRICING_URL = 'http://pricing.test';
  global.fetch = () => Promise.resolve({ ok: true, json: async () => ({ pen: 3 }) });
});

test('createOrder uses the service price, not the client price', async () => {
  const order = await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 2, price: 0 }] });
  assert.strictEqual(order.total, 6);
  const saved = await orders.getOrder(order.id);
  assert.strictEqual(saved.items[0].price, 3);
});

test('createOrder rejects an order with no items', async () => {
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [] }), { status: 400 });
});

test('createOrder rejects an unknown sku and stores nothing', async () => {
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [{ sku: 'cup', qty: 1 }] }), { status: 400 });
  assert.strictEqual(db.find('orders').length, 0);
});

test('createOrder answers 503 when the pricing service fails', async () => {
  global.fetch = () => Promise.resolve({ ok: false, status: 500 });
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1 }] }), { status: 503 });
  assert.strictEqual(db.find('orders').length, 0);
});

test('createOrder answers 503 when the pricing call times out', async () => {
  global.fetch = () => Promise.reject(new DOMException('timeout', 'TimeoutError'));
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1 }] }), { status: 503 });
});

test('createOrder answers 503 when the pricing body is not a JSON object', async () => {
  for (const json of [async () => { throw new SyntaxError('bad json'); }, async () => null]) {
    global.fetch = () => Promise.resolve({ ok: true, json });
    await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 1 }] }), { status: 503 });
  }
  assert.strictEqual(db.find('orders').length, 0);
});
