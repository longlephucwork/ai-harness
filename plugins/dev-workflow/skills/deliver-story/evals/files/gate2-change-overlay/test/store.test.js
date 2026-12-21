import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createTask, completeTask, listTasks } from '../src/store.js';

test('completing a task sets status and completedAt', () => {
  const t = createTask({ title: 'Write report' });
  const done = completeTask(t.id, new Date('2026-01-01T00:00:00Z'));
  assert.equal(done.status, 'done');
  assert.equal(done.completedAt, '2026-01-01T00:00:00.000Z');
  assert.ok(listTasks({ all: true }).some((x) => x.id === t.id));
});
