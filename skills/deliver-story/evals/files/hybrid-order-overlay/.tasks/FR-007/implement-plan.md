# FR-007 Implementation plan
- C-1 src/store.js: listTasks({ now = new Date(), all = false } = {}) hides done tasks whose completedAt is more than 30 days before now unless all. Done-check: unit tests for 29/30/31 days.
- C-2 src/server.js: GET /tasks passes all=true when ?all=true. Done-check: curl.
Self-checks: npm test.
