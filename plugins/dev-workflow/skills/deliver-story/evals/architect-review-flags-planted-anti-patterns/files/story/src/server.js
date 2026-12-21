'use strict';
const http = require('node:http');
const orders = require('./orders');

const MAX_BODY = 100 * 1024;

function readJson(req) {
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on('data', (c) => {
      size += c.length;
      if (size > MAX_BODY) {
        reject(Object.assign(new Error('body too large'), { status: 413 }));
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on('end', () => {
      try {
        resolve(JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}'));
      } catch {
        reject(Object.assign(new Error('invalid JSON'), { status: 400 }));
      }
    });
    req.on('error', reject);
  });
}

function send(res, status, body) {
  res.writeHead(status, { 'content-type': 'application/json' });
  res.end(JSON.stringify(body));
}

const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, 'http://localhost');
    if (req.method === 'POST' && url.pathname === '/orders') {
      return send(res, 201, await orders.createOrder(await readJson(req)));
    }
    if (req.method === 'GET' && url.pathname === '/orders') {
      return send(res, 200, await orders.listOrders());
    }
    const m = url.pathname.match(/^\/orders\/(\d+)$/);
    if (req.method === 'GET' && m) {
      const order = await orders.getOrder(Number(m[1]));
      return order ? send(res, 200, order) : send(res, 404, { error: 'not found' });
    }
    send(res, 404, { error: 'not found' });
  } catch (err) {
    const status = err.status || 500;
    send(res, status, { error: status === 500 ? 'internal error' : err.message });
  }
});

if (require.main === module) server.listen(process.env.PORT || 3000);
module.exports = { server };
