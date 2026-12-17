'use strict';
const test = require('node:test');
const assert = require('node:assert');
const db = require('../src/db');
const orders = require('../src/orders');

test.beforeEach(() => db.reset());

test('createOrder stores the order and its items', async () => {
  const order = await orders.createOrder({ email: 'a@example.com', items: [{ sku: 'pen', qty: 2, price: 3 }] });
  assert.strictEqual(order.total, 6);
  const saved = await orders.getOrder(order.id);
  assert.strictEqual(saved.items.length, 1);
});

test('createOrder rejects an order with no items', async () => {
  await assert.rejects(orders.createOrder({ email: 'a@example.com', items: [] }), { status: 400 });
});
