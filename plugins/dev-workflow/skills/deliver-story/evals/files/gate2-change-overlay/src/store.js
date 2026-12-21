// In-memory task store. Each task: { id, title, status: 'open' | 'done', assignee, completedAt: ISO string | null }
const tasks = new Map();
let nextId = 1;

export function createTask({ title, assignee }) {
  if (!title || typeof title !== 'string') throw new Error('title is required');
  const task = { id: nextId++, title, status: 'open', assignee: assignee ?? null, completedAt: null };
  tasks.set(task.id, task);
  return task;
}

export function completeTask(id, now = new Date()) {
  const task = tasks.get(id);
  if (!task) return null;
  task.status = 'done';
  task.completedAt = now.toISOString();
  return task;
}

const HIDE_AFTER_DAYS = 30;
const DAY_MS = 24 * 60 * 60 * 1000;

export function listTasks({ now = new Date(), all = false } = {}) {
  const cutoff = now.getTime() - HIDE_AFTER_DAYS * DAY_MS;
  return [...tasks.values()].filter((t) => all || t.status !== 'done' || Date.parse(t.completedAt) >= cutoff);
}

export function deleteTask(id) {
  return tasks.delete(id);
}
