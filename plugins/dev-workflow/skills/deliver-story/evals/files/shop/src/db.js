'use strict';
// In-memory stand-in for the SQL database.
// transaction(fn) commits when fn resolves and rolls back when it throws.
const empty = () => ({ orders: [], order_items: [] });
let tables = empty();
let nextId = 1;

function api(getTables) {
  return {
    insert(table, row) {
      const r = { id: nextId++, ...row };
      getTables()[table].push(r);
      return { ...r };
    },
    find(table, where = () => true, { limit } = {}) {
      const rows = getTables()[table].filter(where);
      return (limit ? rows.slice(0, limit) : rows).map((r) => ({ ...r }));
    },
    update(table, id, patch) {
      const r = getTables()[table].find((x) => x.id === id);
      if (!r) throw new Error(`${table} ${id} not found`);
      Object.assign(r, patch);
      return { ...r };
    },
  };
}

async function transaction(fn) {
  const work = structuredClone(tables);
  const result = await fn(api(() => work));
  tables = work;
  return result;
}

function reset() {
  tables = empty();
  nextId = 1;
}

module.exports = { transaction, reset, ...api(() => tables) };
