# Design: FR-007
Option A: filter completed tasks older than 30 days in listTasks({now, all}) (src/store.js); GET /tasks?all=true returns everything; GET /tasks/:id is unfiltered.
NFR-1: filtering 10,000 tasks takes under 50 ms.
