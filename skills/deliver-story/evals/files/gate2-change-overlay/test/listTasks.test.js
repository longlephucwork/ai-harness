import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createTask, completeTask, listTasks } from '../src/store.js';

const DAY = 24 * 60 * 60 * 1000;
const now = new Date('2026-12-15T12:00:00Z');

test('hides done tasks older than 30 days, keeps them with all', () => {
  const recent = createTask({ title: 'recent' });
  const old = createTask({ title: 'old' });
  completeTask(recent.id, new Date(now - 29 * DAY));
  completeTask(old.id, new Date(now - 31 * DAY));
  const ids = listTasks({ now }).map((t) => t.id);
  assert.ok(ids.includes(recent.id));
  assert.ok(!ids.includes(old.id));
  assert.ok(listTasks({ now, all: true }).some((t) => t.id === old.id));
});
