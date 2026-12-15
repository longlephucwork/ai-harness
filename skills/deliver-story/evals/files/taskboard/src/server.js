import http from 'node:http';
import { createTask, completeTask, listTasks, deleteTask } from './store.js';

// Roles come from the x-role header (demo only): 'member' or 'lead'.
function send(res, status, body) {
  res.writeHead(status, { 'content-type': 'application/json' });
  res.end(JSON.stringify(body));
}

export const server = http.createServer(async (req, res) => {
  const role = req.headers['x-role'] ?? 'member';
  const url = new URL(req.url, 'http://localhost');
  const match = url.pathname.match(/^\/tasks\/(\d+)(\/complete)?$/);

  if (req.method === 'GET' && url.pathname === '/tasks') return send(res, 200, listTasks());
  if (req.method === 'POST' && url.pathname === '/tasks') {
    let raw = '';
    for await (const chunk of req) raw += chunk;
    try { return send(res, 201, createTask(JSON.parse(raw || '{}'))); }
    catch (e) { return send(res, 400, { error: e.message }); }
  }
  if (req.method === 'POST' && match?.[2]) {
    const task = completeTask(Number(match[1]));
    return task ? send(res, 200, task) : send(res, 404, { error: 'not found' });
  }
  if (req.method === 'DELETE' && match && !match[2]) {
    if (role !== 'lead') return send(res, 403, { error: 'leads only' });
    return deleteTask(Number(match[1])) ? send(res, 204, {}) : send(res, 404, { error: 'not found' });
  }
  send(res, 404, { error: 'not found' });
});

if (import.meta.url === `file://${process.argv[1]}`) server.listen(Number(process.env.PORT ?? 3000), () => console.log(`taskboard on :${process.env.PORT ?? 3000}`));
