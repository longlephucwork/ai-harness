# Shop Constitution

Version 1 · ratified 2026-11-02 by the team lead

- ART-1 Layering: server.js routes → orders.js (service) → db.js; routes hold no business logic.
- ART-2 Errors are handled or propagated explicitly, never swallowed.
- ART-3 All input validated at the boundary; no secrets in code or logs.
- ART-4 No N+1 queries.
- ART-5 Timeouts on all remote calls; retries only for idempotent operations, with backoff.
- ART-6 New logic has unit tests.
