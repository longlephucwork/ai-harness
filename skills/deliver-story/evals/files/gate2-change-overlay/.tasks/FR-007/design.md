# Design: FR-007
Option A: listTasks({now, all}) hides done tasks older than 30 days (HIDE_AFTER_DAYS in src/store.js); GET /tasks?all=true returns everything.
NFR-1: filtering 10,000 tasks takes under 50 ms.
